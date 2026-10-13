"""Coupled A- and B-path scroll fibers and their full attachment image.

Run with uv run python <path-to-this-file> [--couple-b=<integer>]
[--couple-a=<integer>] [--opposite] [--count]. Standard library only.
The old boundary solver is reused on newly supplied fiber data.
"""

import importlib.util
import json
import sys
from collections import defaultdict
from pathlib import Path


unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "boundary", unit / "work/flag-resonant-scroll-boundary-calculation.py"
)
boundary = importlib.util.module_from_spec(spec)
spec.loader.exec_module(boundary)
scroll, base = boundary.scroll, boundary.base
u, a, b, p = boundary.u, boundary.a, boundary.b, boundary.p
path = scroll.path
add, negative = base.add, base.negative


def option(name, default):
    return int(next((arg.split("=", 1)[1] for arg in sys.argv if arg.startswith(name + "=")), default))


couple_b = option("--couple-b", "0")
couple_a = option("--couple-a", "0")
A, B, C, E = 3, 4, 5, 6
for i, variable in enumerate((A, B, C, E)):
    scroll.weight[variable] = 100 * i * i + scroll.resonant.weight[variable]

# The two apices are u + couple_b*A and b + couple_a*z_0.
for j in range(2, len(path)):
    generator = tuple(sorted((path[0], path[j])))
    if couple_b:
        scroll.tail[generator].append((couple_b, 2 * j - 1, tuple(sorted((A, path[j - 1])))))
new_a = {
    (A, C): [(1, 3, tuple(sorted((b, B))))],
    (A, E): [(1, 5, tuple(sorted((b, C))))],
    (B, E): [(1, 2, (C, C))],
}
if couple_a:
    new_a[(A, C)].append((couple_a, 3, tuple(sorted((path[0], B)))))
    new_a[(A, E)].append((couple_a, 5, tuple(sorted((path[0], C)))))
scroll.tail.update(new_a)
boundary.tail = {g: [(value, target) for value, _, target in terms]
                 for g, terms in scroll.tail.items()}
for generator, terms in boundary.tail.items():
    assert all(sum(scroll.weight[i] for i in generator) > sum(scroll.weight[i] for i in target)
               for _, target in terms)

eliminate = {boundary.v, b, boundary.c, boundary.d, boundary.q, boundary.x, boundary.y, boundary.T,
             *path[1:-1], B, C}
if couple_b:
    eliminate.add(A)
if couple_a:
    eliminate.add(path[0])
independent = [v for v in base.vertices if v not in eliminate]
degree = {i: tuple(int(i == j) for j in independent) for i in independent}
degree[boundary.v] = degree[boundary.T] = degree[u]
degree[b] = add(degree[u], degree[p], negative(degree[a]))
degree[boundary.c] = add(degree[u], degree[u], negative(degree[a]))
degree[boundary.d] = add(degree[u], degree[a], negative(degree[p]))
degree[boundary.q] = add(degree[u], degree[u], negative(degree[p]))
degree[boundary.x], degree[boundary.y] = degree[p], degree[a]
if couple_b:
    degree[A] = degree[u]
if couple_a:
    degree[path[0]] = degree[b]
degree[C] = add(degree[A], degree[E], negative(degree[b]))
degree[B] = add(degree[A], degree[A], degree[E], negative(degree[b]), negative(degree[b]))
for i in range(1, len(path) - 1):
    degree[path[i]] = add(degree[path[-1]],
                         tuple((18 - i) * (r - s) for r, s in zip(degree[path[0]], degree[u])))
boundary.degree = degree
for generator, terms in boundary.tail.items():
    assert all(boundary.monomial_degree(generator) == boundary.monomial_degree(target)
               for _, target in terms)

if "--a-boundary" in sys.argv:
    boundary.relation = tuple(sorted((boundary.T, A)))
relation = boundary.relation
monomial_index = {m: i for i, m in enumerate(base.standard2)}
ideal_rows = [{monomial_index[m]: value for m, value in scroll.normal_form(tuple(sorted((endpoint, variable)))).items()}
             for endpoint in relation for variable in base.vertices]
ideal_pivots, _ = base.row_reduce(ideal_rows, len(base.standard2))


def project(poly):
    row = {monomial_index[m]: value for m, value in poly.items() if value}
    for pivot in sorted(ideal_pivots):
        value = row.get(pivot, 0)
        if value:
            for i, coefficient in ideal_pivots[pivot].items():
                row[i] = row.get(i, 0) - value * coefficient
                if not row[i]:
                    del row[i]
    return {base.standard2[i]: value for i, value in row.items() if value}


boundary.targets = [m for i, m in enumerate(base.standard2) if i not in ideal_pivots]
boundary.groups = defaultdict(list)
for target in boundary.targets:
    boundary.groups[add(boundary.monomial_degree(target), negative(boundary.monomial_degree(relation)))].append(target)
boundary.by_degree = defaultdict(list)
for monomial in base.standard2:
    boundary.by_degree[boundary.monomial_degree(monomial)].append(monomial)


def solve_image():
    syzygy_list = list(boundary.syzygies())
    by_generator = defaultdict(set)
    for index, syzygy in enumerate(syzygy_list):
        for _, _, generator in syzygy:
            by_generator[generator].add(index)
    cache = {}
    result = []
    max_unknown = 0
    for weight, weight_targets in boundary.groups.items():
        unknowns = []
        choices = defaultdict(list)
        for generator in base.generators:
            for target in boundary.by_degree.get(add(boundary.monomial_degree(generator), weight), []):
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
            polynomial = defaultdict(int)
            for i, value in solution.items():
                if unknowns[i][0] == relation:
                    polynomial[unknowns[i][1]] += value
            image = project(polynomial)
            if image:
                images.append({"image": [[base.monomial_name(m), str(value)] for m, value in image.items()],
                               "lift": [[base.monomial_name(unknowns[i][0]), base.monomial_name(unknowns[i][1]), str(value)]
                                        for i, value in sorted(solution.items())]})
        if images:
            result.append({"target": [base.monomial_name(m) for m in weight_targets],
                           "unknown_count": len(unknowns), "image": images})
    return result, max_unknown, len(syzygy_list)


if __name__ == "__main__":
    maximum = 0
    for weight in boundary.groups:
        count = sum(len(boundary.by_degree.get(add(boundary.monomial_degree(g), weight), [])) for g in base.generators)
        maximum = max(maximum, count)
    summary = {"couple_b": couple_b, "couple_a": couple_a,
               "relation": base.monomial_name(relation), "character_count": len(boundary.groups),
               "quotient_target_count": len(boundary.targets), "maximum_unknown_count": maximum}
    if "--count" not in sys.argv:
        result, maximum, syzygy_count = solve_image()
        summary.update({"syzygy_count": syzygy_count, "surviving_character": result})
        target_name = "opposite" if "--opposite" in sys.argv else ("a-boundary" if "--a-boundary" in sys.argv else "boundary")
        output = unit / f"temp/section-ring/resonant-bilateral-{couple_b}-{couple_a}-{target_name}.json"
        output.write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
