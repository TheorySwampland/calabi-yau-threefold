"""Full target q*b3 image on the new scroll-continued resonant fiber.

Run with uv run python <path-to-this-file>. Standard library only.
All degree-zero companions are allowed, grouped by the residual grading.
"""

import importlib.util
import json
import sys
from collections import defaultdict
from itertools import combinations
from pathlib import Path


unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "scroll", unit / "work/flag-resonant-scroll-calculation.py"
)
scroll = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scroll)
base, resonant = scroll.base, scroll.resonant
u, v, a, b, c, d, q, p, x, y, T = (
    resonant.u, resonant.v, resonant.a, resonant.b, resonant.c,
    resonant.d, resonant.q, resonant.p, resonant.x, resonant.y, resonant.T,
)
path = scroll.path
relation = tuple(sorted((x, path[-1]) if "--opposite" in sys.argv else (q, path[0])))
tail = {g: [(value, target) for value, _, target in terms]
        for g, terms in scroll.tail.items()}
independent = [i for i in base.vertices
               if i not in (v, b, c, d, q, x, y, T) and i not in path[1:-1]]
degree = {i: tuple(int(i == j) for j in independent) for i in independent}
add, negative = base.add, base.negative
degree[v] = degree[T] = degree[u]
degree[b] = add(degree[u], degree[p], negative(degree[a]))
degree[c] = add(degree[u], degree[u], negative(degree[a]))
degree[d] = add(degree[u], degree[a], negative(degree[p]))
degree[q] = add(degree[u], degree[u], negative(degree[p]))
degree[x], degree[y] = degree[p], degree[a]
for i in range(1, len(path) - 1):
    degree[path[i]] = add(degree[path[-1]],
                         tuple((18 - i) * (r - s) for r, s in zip(degree[path[0]], degree[scroll.apex])))


def monomial_degree(monomial):
    return add(*(degree[i] for i in monomial))


for generator, terms in tail.items():
    assert all(monomial_degree(generator) == monomial_degree(target) for _, target in terms)

ideal_basis = {monomial for endpoint in relation for variable in base.vertices
               for monomial in scroll.normal_form(tuple(sorted((endpoint, variable))))}
targets = [m for m in base.standard2 if m not in ideal_basis]
groups = defaultdict(list)
for target in targets:
    groups[add(monomial_degree(target), negative(monomial_degree(relation)))].append(target)
by_degree = defaultdict(list)
for monomial in base.standard2:
    by_degree[monomial_degree(monomial)].append(monomial)


def add_polynomial(poly, terms, multiplier, coefficient):
    for value, monomial in terms:
        key = base.multiply(multiplier, monomial)
        poly[key] = poly.get(key, 0) + coefficient * value
        if not poly[key]:
            del poly[key]


def syzygies():
    for first, second in combinations(base.generators, 2):
        common = set(first) & set(second)
        if not common:
            continue
        left = tuple(i for i in second if i not in common)
        right = tuple(i for i in first if i not in common)
        poly = {}
        add_polynomial(poly, tail.get(first, []), left, -1)
        add_polynomial(poly, tail.get(second, []), right, 1)
        steps = []
        while poly:
            monomial = max(poly, key=lambda m: (sum(scroll.weight[i] for i in m), m))
            coefficient = poly.pop(monomial)
            divisor = next((g for g in base.generators if base.quotient(monomial, g) is not None), None)
            assert divisor is not None
            multiplier = base.quotient(monomial, divisor)
            steps.append((-coefficient, multiplier, divisor))
            add_polynomial(poly, tail.get(divisor, []), multiplier, coefficient)
        yield [(1, left, first), (-1, right, second)] + steps


def solve_image():
    syzygy_list = list(syzygies())
    by_generator = defaultdict(set)
    for i, syzygy in enumerate(syzygy_list):
        for _, _, generator in syzygy:
            by_generator[generator].add(i)
    cache = {}
    result = []
    max_unknown = 0
    for weight, weight_targets in groups.items():
        unknowns = []
        choices = defaultdict(list)
        for generator in base.generators:
            for target in by_degree.get(add(monomial_degree(generator), weight), []):
                choices[generator].append((len(unknowns), target))
                unknowns.append((generator, target))
        max_unknown = max(max_unknown, len(unknowns))
        rows = []
        indices = set().union(*(by_generator[g] for g in choices))
        for index in sorted(indices):
            components = defaultdict(lambda: defaultdict(int))
            for coefficient, multiplier, generator in syzygy_list[index]:
                for variable, monomial in choices[generator]:
                    key = base.multiply(multiplier, monomial)
                    if key not in cache:
                        cache[key] = scroll.normal_form(key)
                    for target, value in cache[key].items():
                        components[target][variable] += coefficient * value
            rows.extend({i: value for i, value in row.items() if value}
                        for row in components.values() if any(row.values()))
        pivots, solutions = base.row_reduce(rows, len(unknowns))
        images = []
        for solution in solutions:
            image = [(i, value) for i, value in solution.items()
                     if unknowns[i][0] == relation and unknowns[i][1] not in ideal_basis]
            if image:
                images.append({
                    "image": [[base.monomial_name(unknowns[i][1]), str(value)] for i, value in image],
                    "lift": [[base.monomial_name(unknowns[i][0]), base.monomial_name(unknowns[i][1]), str(value)]
                             for i, value in sorted(solution.items())],
                })
        if images:
            result.append({"target": [base.monomial_name(m) for m in weight_targets],
                           "unknown_count": len(unknowns), "image": images})
    return result, max_unknown, len(syzygy_list)


if __name__ == "__main__":
    result, maximum, syzygy_count = solve_image()
    summary = {"apex": scroll.apex_name, "target_relation": base.monomial_name(relation),
               "quotient_target_count": len(targets), "character_count": len(groups),
               "maximum_unknown_count": maximum, "syzygy_count": syzygy_count,
               "surviving_character": result}
    print(json.dumps(summary, indent=2))
    target_name = "opposite" if "--opposite" in sys.argv else "boundary"
    output = unit / f"temp/section-ring/resonant-scroll-{scroll.apex_name}-{target_name}-image.json"
    output.write_text(json.dumps(summary, indent=2) + "\n")
