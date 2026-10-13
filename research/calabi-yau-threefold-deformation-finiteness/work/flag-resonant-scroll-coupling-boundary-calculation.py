"""Complete attachment image on the new three-parameter coupled fiber.

Run with uv run python <path-to-this-file> [--opposite] [--count].
The fiber uses r=s=t=1. Standard library only.
"""

import importlib.util
import json
import sys
from collections import defaultdict
from pathlib import Path


unit = Path(__file__).resolve().parents[1]


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, unit / "work" / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


coupling = load("coupling", "flag-resonant-scroll-coupling-calculation.py")
solver = load("solver", "flag-resonant-bilateral-calculation.py")
base = solver.base
tail = {g: [(value, target) for value, _, target in terms] for g, terms in coupling.tail.items()}


def normal_form(monomial):
    poly = {monomial: 1}
    out = defaultdict(int)
    while poly:
        monomial = max(poly, key=lambda m: (sum(coupling.weight[v] for v in m), m))
        coefficient = poly.pop(monomial)
        generator = next((g for g in base.generators if base.quotient(monomial, g) is not None), None)
        if generator is None:
            out[monomial] += coefficient
            continue
        multiplier = base.quotient(monomial, generator)
        for value, target in tail.get(generator, []):
            key = base.multiply(multiplier, target)
            poly[key] = poly.get(key, 0) + coefficient * value
            if not poly[key]:
                del poly[key]
    return {m: value for m, value in out.items() if value}


solver.scroll.normal_form = normal_form
solver.scroll.weight = coupling.weight
solver.boundary.tail = tail
# Independent degree coordinates: u,a,a3,a4,a5,a6.
independent = [coupling.u, coupling.a, 3, 4, 5, 6]
degree = {i: tuple(int(i == j) for j in independent) for i in independent}
add, negative = base.add, base.negative
for variable in (coupling.v, coupling.b, coupling.d, coupling.T, coupling.path[-1]):
    degree[variable] = degree[coupling.u]
for variable in (coupling.p, coupling.x, coupling.y, coupling.path[0]):
    degree[variable] = degree[coupling.a]
for variable in (coupling.c, coupling.q):
    degree[variable] = add(degree[coupling.u], degree[coupling.u], negative(degree[coupling.a]))
for i in range(1, 18):
    degree[coupling.path[i]] = add(degree[coupling.u],
                                 tuple((18 - i) * (a - b) for a, b in zip(degree[coupling.a], degree[coupling.u])))
solver.boundary.degree = degree
for generator, terms in tail.items():
    assert all(solver.boundary.monomial_degree(generator) == solver.boundary.monomial_degree(target)
               for _, target in terms)
solver.relation = tuple(sorted((coupling.x, coupling.path[-1]) if "--opposite" in sys.argv
                               else (coupling.q, coupling.path[0])))
solver.boundary.relation = solver.relation
ideal_rows = [{solver.monomial_index[m]: value for m, value in normal_form(tuple(sorted((endpoint, variable)))).items()}
             for endpoint in solver.relation for variable in base.vertices]
solver.ideal_pivots, _ = base.row_reduce(ideal_rows, len(base.standard2))
solver.boundary.targets = [m for i, m in enumerate(base.standard2) if i not in solver.ideal_pivots]
solver.boundary.groups = defaultdict(list)
for target in solver.boundary.targets:
    solver.boundary.groups[add(solver.boundary.monomial_degree(target),
                              negative(solver.boundary.monomial_degree(solver.relation)))].append(target)
solver.boundary.by_degree = defaultdict(list)
for monomial in base.standard2:
    solver.boundary.by_degree[solver.boundary.monomial_degree(monomial)].append(monomial)


if __name__ == "__main__":
    maximum = max(sum(len(solver.boundary.by_degree.get(add(solver.boundary.monomial_degree(g), weight), []))
                      for g in base.generators) for weight in solver.boundary.groups)
    summary = {"relation": base.monomial_name(solver.relation), "character_count": len(solver.boundary.groups),
               "quotient_target_count": len(solver.boundary.targets), "maximum_unknown_count": maximum}
    if "--count" not in sys.argv:
        result, maximum, syzygy_count = solver.solve_image()
        summary.update({"syzygy_count": syzygy_count, "surviving_character": result})
        target_name = "opposite" if "--opposite" in sys.argv else "boundary"
        output = unit / f"temp/section-ring/resonant-scroll-coupling-{target_name}.json"
        output.write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
