"""Two bounded tangent solves and exact Tp integration at the merger fiber.

Run with uv run <path-to-this-file>. Only the standard library is used.
The algorithms were run in the temporary working copy before promotion;
this file does not repeat the old monomial tangent enumeration.
"""

import importlib.util
import json
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from pathlib import Path


unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "flag", unit / "work/low-chern-flag-calculation.py"
)
flag = importlib.util.module_from_spec(spec)
spec.loader.exec_module(flag)
facets = flag.join_cycles(8, 23)
for edge, vertex in [((1, 9), 31), ((7, 30), 32), ((0, 8), 33)]:
    facets = flag.subdivide_edge(facets, frozenset(edge), vertex)
faces = flag.all_faces(facets)
vertices = sorted(set().union(*facets))
generators = [g for g in combinations(vertices, 2) if frozenset(g) not in faces]
u, v, a, b, d, x, y, p, q, t = 0, 8, 1, 9, 30, 10, 2, 31, 32, 33
changed = {
    tuple(sorted((a, b))): tuple(sorted((u, p))),
    tuple(sorted((d, p))): tuple(sorted((v, a))),
    tuple(sorted((t, x))): tuple(sorted((u, p))),
    tuple(sorted((t, y))): tuple(sorted((v, a))),
}
genset = set(generators)
standard2 = [m for m in combinations_with_replacement(vertices, 2) if m not in genset]


def variable_name(i):
    return f"a{i}" if i < 8 else f"b{i-8}" if i < 31 else {31: "p", 32: "q", 33: "T"}[i]


def monomial_name(m):
    return "*".join(variable_name(i) for i in m)


# The binomial relations eliminate the four degree coordinates b,d,x,y.
independent = [i for i in vertices if i not in (b, d, x, y)]
degree = {i: tuple(int(i == j) for j in independent) for i in independent}


def add(*vectors):
    return tuple(map(sum, zip(*vectors)))


def negative(vector):
    return tuple(-entry for entry in vector)


degree[b] = add(degree[u], degree[p], negative(degree[a]))
degree[d] = add(degree[v], degree[a], negative(degree[p]))
degree[x] = add(degree[u], degree[p], negative(degree[t]))
degree[y] = add(degree[v], degree[a], negative(degree[t]))


def monomial_degree(m):
    return add(*(degree[i] for i in m))


by_degree = defaultdict(list)
for monomial in standard2:
    by_degree[monomial_degree(monomial)].append(monomial)

weight_order = {i: 1 for i in vertices}
weight_order.update({a: 2, b: 2, p: 2, d: 3, t: 4})


def order(m):
    return (sum(weight_order[i] for i in m), m)


def quotient(m, g):
    remaining = list(m)
    for i in g:
        if i not in remaining:
            return None
        remaining.remove(i)
    return tuple(remaining)


def multiply(m, n):
    return tuple(sorted(m + n))


def reduce_polynomial(poly, record=False):
    poly = {m: c for m, c in poly.items() if c}
    remainder = defaultdict(int)
    steps = []
    while poly:
        monomial = max(poly, key=order)
        coefficient = poly.pop(monomial)
        divisor = next((g for g in generators if quotient(monomial, g) is not None), None)
        if divisor is None:
            remainder[monomial] += coefficient
            continue
        multiplier = quotient(monomial, divisor)
        if record:
            steps.append((coefficient, multiplier, divisor))
        if divisor in changed:
            target = multiply(multiplier, changed[divisor])
            poly[target] = poly.get(target, 0) + coefficient
            if not poly[target]:
                del poly[target]
    return {m: c for m, c in remainder.items() if c}, steps


def normal_form(m):
    remainder, _ = reduce_polynomial({m: 1})
    assert len(remainder) <= 1
    return next(iter(remainder), None)


def syzygies():
    for first, second in combinations(generators, 2):
        common = set(first) & set(second)
        if not common:
            continue
        left = tuple(i for i in second if i not in common)
        right = tuple(i for i in first if i not in common)
        poly = defaultdict(int)
        if first in changed:
            poly[multiply(left, changed[first])] -= 1
        if second in changed:
            poly[multiply(right, changed[second])] += 1
        remainder, steps = reduce_polynomial(poly, record=True)
        assert not remainder
        yield [(1, left, first), (-1, right, second)] + [
            (-coefficient, multiplier, generator)
            for coefficient, multiplier, generator in steps
        ]


def tangent_system(target):
    w = add(monomial_degree(target), negative(monomial_degree((u, v))))
    unknowns = []
    choices = defaultdict(list)
    for g in generators:
        for m in by_degree.get(add(monomial_degree(g), w), []):
            choices[g].append((len(unknowns), m))
            unknowns.append((g, m))
    rows = []
    provenance = []
    for syzygy in syzygies():
        components = defaultdict(lambda: defaultdict(int))
        for coefficient, multiplier, generator in syzygy:
            for index, monomial in choices[generator]:
                result = normal_form(multiply(multiplier, monomial))
                if result is not None:
                    components[result][index] += coefficient
        for monomial, row in components.items():
            row = {index: coefficient for index, coefficient in row.items() if coefficient}
            if row:
                rows.append(row)
                provenance.append((syzygy, monomial))
    return unknowns, rows, provenance


def row_reduce(rows, n):
    pivot_rows = {}
    for initial in rows:
        row = {i: Fraction(c) for i, c in initial.items() if c}
        while row:
            pivot = min(row)
            if pivot not in pivot_rows:
                scale = row[pivot]
                pivot_rows[pivot] = {i: c / scale for i, c in row.items()}
                break
            scale = row[pivot]
            for i, c in pivot_rows[pivot].items():
                row[i] = row.get(i, 0) - scale * c
                if not row[i]:
                    del row[i]
    free = set(range(n)) - set(pivot_rows)
    solutions = []
    for coordinate in sorted(free):
        solution = {coordinate: Fraction(1)}
        for pivot in sorted(pivot_rows, reverse=True):
            c = -sum(value * solution.get(i, 0) for i, value in pivot_rows[pivot].items() if i != pivot)
            if c:
                solution[pivot] = c
        solutions.append(solution)
    return pivot_rows, solutions


def exact_tp_family():
    """Check the new Tp integration over Z[s], keeping parameter powers exact."""
    replacements = {g: (m, 0) for g, m in changed.items()}
    replacements.update({
        tuple(sorted((u, y))): (tuple(sorted((a, p))), 1),
        tuple(sorted((u, v))): (tuple(sorted((p, t))), 1),
        tuple(sorted((v, x))): ((p, p), 1),
        tuple(sorted((b, d))): (tuple(sorted((p, t))), 1),
        tuple(sorted((x, d))): (tuple(sorted((a, p))), 1),
    })
    weights = {i: 1 for i in vertices}
    weights.update({u: 2, v: 2, b: 3, d: 3, x: 3, y: 3})
    for g, (m, _) in replacements.items():
        assert sum(weights[i] for i in g) > sum(weights[i] for i in m)

    def parameter_normal_form(monomial, parameter_power=0):
        while True:
            divisor = next((g for g in generators if quotient(monomial, g) is not None), None)
            if divisor is None:
                return monomial, parameter_power
            if divisor not in replacements:
                return None
            target, extra_power = replacements[divisor]
            monomial = multiply(quotient(monomial, divisor), target)
            parameter_power += extra_power

    checked = 0
    max_parameter_power = 0
    for first, second in combinations(generators, 2):
        common = set(first) & set(second)
        if not common or (first not in replacements and second not in replacements):
            continue
        left = tuple(i for i in second if i not in common)
        right = tuple(i for i in first if i not in common)
        first_normal = None
        second_normal = None
        if first in replacements:
            monomial, power = replacements[first]
            first_normal = parameter_normal_form(multiply(left, monomial), power)
        if second in replacements:
            monomial, power = replacements[second]
            second_normal = parameter_normal_form(multiply(right, monomial), power)
        assert first_normal == second_normal, (first, second, first_normal, second_normal)
        if first_normal is not None:
            max_parameter_power = max(max_parameter_power, first_normal[1])
        checked += 1
    return {
        "parameter_ring": "Z[s]",
        "changed_equation_count": len(replacements),
        "new_shared_factor_pair_count": checked,
        "nonzero_remainder_count": 0,
        "maximum_surviving_parameter_power": max_parameter_power,
    }


if __name__ == "__main__":
    result = []
    for target in ((a, t), (p, t)):
        unknowns, rows, provenance = tangent_system(target)
        pivots, solutions = row_reduce(rows, len(unknowns))
        entry = {
            "target": monomial_name(target),
            "unknown_count": len(unknowns),
            "row_count": len(rows),
            "rank": len(pivots),
            "unknown": [[monomial_name(g), monomial_name(m)] for g, m in unknowns],
            "solution": [
                [[monomial_name(unknowns[i][0]), monomial_name(unknowns[i][1]), str(c)] for i, c in sorted(solution.items())]
                for solution in solutions
            ],
        }
        result.append(entry)
    output = json.dumps({"tangent_character": result, "exact_tp_family": exact_tp_family()}, indent=2)
    print(output)
