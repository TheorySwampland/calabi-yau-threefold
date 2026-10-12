"""Full uv and pq tangent images over Q(eta) at the generic tau fiber.

Run with uv run --with sympy python <path-to-this-file>.
The exact calculation was run in the temporary working copy before
promotion. No specialization or old tangent enumeration is performed.
Pass --count to display only the size of the targeted systems.
"""

import importlib.util
import json
import sys
from collections import defaultdict
from itertools import combinations
from pathlib import Path

from sympy.polys.domains import QQ
from sympy.polys.fields import field


unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "base", unit / "work/flag-nonbinomial-direction-calculation.py"
)
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
coefficient_field, eta = field("eta", QQ)
u, v, a, b, d, x, y, p, q, t = (
    base.u, base.v, base.a, base.b, base.d,
    base.x, base.y, base.p, base.q, base.t,
)
c = 7
vertices, generators, standard2 = base.vertices, base.generators, base.standard2
multiply, quotient = base.multiply, base.quotient


def mono(*variables):
    return tuple(sorted(variables))


def poly(*terms):
    return {monomial: coefficient_field(coefficient) for coefficient, monomial in terms}


tails = {
    mono(a, c): poly((-eta, mono(u, u))),
    mono(p, c): poly((-eta, mono(u, b))),
    mono(a, b): poly((1, mono(u, p)), (-1, mono(v, p))),
    mono(a, q): poly((1, mono(u, d))),
    mono(p, d): poly((1, mono(v, a))),
    mono(c, d): poly((-eta, mono(u, q)), (-1, mono(v, q))),
    mono(b, q): poly((1, mono(v, c))),
    mono(b, d): poly((-1, mono(v, v))),
    mono(t, x): poly((1, mono(u, p))),
    mono(t, y): poly((1, mono(v, a))),
}
weights = {i: 1 for i in vertices}
weights.update({i: 2 for i in (a, b, c, d, p, q)})
weights[t] = 4


def add_polynomial(target, source, multiplier=(), coefficient=1):
    for monomial, value in source.items():
        key = multiply(multiplier, monomial)
        target[key] = target.get(key, 0) + coefficient * value
        if not target[key]:
            del target[key]


def normal_form(polynomial, record=False):
    polynomial = {m: value for m, value in polynomial.items() if value}
    remainder = {}
    steps = []
    while polynomial:
        monomial = max(polynomial, key=lambda m: (sum(weights[i] for i in m), m))
        coefficient = polynomial.pop(monomial)
        divisor = next((g for g in generators if quotient(monomial, g) is not None), None)
        if divisor is None:
            remainder[monomial] = remainder.get(monomial, 0) + coefficient
            continue
        multiplier = quotient(monomial, divisor)
        if record:
            steps.append((coefficient, multiplier, divisor))
        add_polynomial(polynomial, tails.get(divisor, {}), multiplier, coefficient)
    return {m: value for m, value in remainder.items() if value}, steps


def syzygies():
    for first, second in combinations(generators, 2):
        common = set(first) & set(second)
        if not common:
            continue
        left = tuple(i for i in second if i not in common)
        right = tuple(i for i in first if i not in common)
        pair = {}
        add_polynomial(pair, tails.get(first, {}), left, -1)
        add_polynomial(pair, tails.get(second, {}), right, 1)
        remainder, steps = normal_form(pair, record=True)
        assert not remainder, (first, second, remainder)
        yield [(coefficient_field(1), left, first), (coefficient_field(-1), right, second)] + [
            (-coefficient, multiplier, generator)
            for coefficient, multiplier, generator in steps
        ]


independent = [i for i in vertices if i not in (v, b, c, d, q, x, y)]
degree = {i: tuple(int(i == j) for j in independent) for i in independent}
add, negative = base.add, base.negative
degree[v] = degree[u]
degree[b] = add(degree[u], degree[p], negative(degree[a]))
degree[c] = add(degree[u], degree[u], negative(degree[a]))
degree[d] = add(degree[u], degree[a], negative(degree[p]))
degree[q] = add(degree[u], degree[u], negative(degree[p]))
degree[x] = add(degree[u], degree[p], negative(degree[t]))
degree[y] = add(degree[u], degree[a], negative(degree[t]))


def monomial_degree(monomial):
    return add(*(degree[i] for i in monomial))


by_degree = defaultdict(list)
for monomial in standard2:
    by_degree[monomial_degree(monomial)].append(monomial)


def row_reduce(rows, count):
    pivots = {}
    for original in rows:
        row = {i: coefficient_field(value) for i, value in original.items() if value}
        while row:
            pivot = min(row)
            if pivot not in pivots:
                scalar = row[pivot]
                pivots[pivot] = {i: value / scalar for i, value in row.items()}
                break
            scalar = row[pivot]
            for i, value in pivots[pivot].items():
                row[i] = row.get(i, 0) - scalar * value
                if not row[i]:
                    del row[i]
    solutions = []
    for coordinate in sorted(set(range(count)) - set(pivots)):
        solution = {coordinate: coefficient_field(1)}
        for pivot in sorted(pivots, reverse=True):
            value = -sum(scalar * solution.get(i, 0) for i, scalar in pivots[pivot].items() if i != pivot)
            if value:
                solution[pivot] = value
        solutions.append(solution)
    return pivots, solutions


def quotient_projection(endpoints):
    index = {m: i for i, m in enumerate(standard2)}
    rows = []
    for endpoint in endpoints:
        for variable in vertices:
            remainder, _ = normal_form({mono(endpoint, variable): coefficient_field(1)})
            rows.append({index[m]: value for m, value in remainder.items()})
    pivots, _ = row_reduce(rows, len(standard2))

    def project(polynomial):
        vector = {index[m]: value for m, value in polynomial.items() if value}
        for pivot in sorted(pivots):
            if pivot in vector:
                scalar = vector[pivot]
                for i, value in pivots[pivot].items():
                    vector[i] = vector.get(i, 0) - scalar * value
                    if not vector[i]:
                        del vector[i]
        return {standard2[i]: value for i, value in vector.items()}

    basis = [m for i, m in enumerate(standard2) if i not in pivots]
    return basis, project


relations = {"uv": mono(u, v), "pq": mono(p, q)}
quotients = {name: quotient_projection(relation) for name, relation in relations.items()}
target_by_weight = defaultdict(lambda: defaultdict(list))
for name, (basis, _) in quotients.items():
    for target in basis:
        weight = add(monomial_degree(target), negative(monomial_degree(relations[name])))
        target_by_weight[weight][name].append(target)


def choices_for_weight(weight):
    unknowns = []
    choices = defaultdict(list)
    for generator in generators:
        for monomial in by_degree.get(add(monomial_degree(generator), weight), []):
            choices[generator].append((len(unknowns), monomial))
            unknowns.append((generator, monomial))
    return unknowns, choices


def solve_images(selected_weights=None):
    syzygy_list = list(syzygies())
    by_generator = defaultdict(set)
    for index, syzygy in enumerate(syzygy_list):
        for _, _, generator in syzygy:
            by_generator[generator].add(index)
    cache = {}
    result = []
    for weight, named_targets in target_by_weight.items():
        if selected_weights is not None and weight not in selected_weights:
            continue
        unknowns, choices = choices_for_weight(weight)
        rows = []
        indices = set().union(*(by_generator[g] for g in choices))
        for index in sorted(indices):
            components = defaultdict(lambda: defaultdict(lambda: coefficient_field(0)))
            for coefficient, multiplier, generator in syzygy_list[index]:
                for variable, monomial in choices[generator]:
                    key = multiply(multiplier, monomial)
                    if key not in cache:
                        cache[key] = normal_form({key: coefficient_field(1)})[0]
                    for target, value in cache[key].items():
                        components[target][variable] += coefficient * value
            for row in components.values():
                row = {i: value for i, value in row.items() if value}
                if row:
                    rows.append(row)
        pivots, solutions = row_reduce(rows, len(unknowns))
        projected = []
        for solution in solutions:
            image = {}
            for name, (_, project) in quotients.items():
                polynomial = {
                    unknowns[i][1]: value
                    for i, value in solution.items() if unknowns[i][0] == relations[name]
                }
                value = project(polynomial)
                if value:
                    image[name] = [[base.monomial_name(m), str(coefficient)] for m, coefficient in value.items()]
            if image:
                projected.append({
                    "image": image,
                    "lift": [[base.monomial_name(unknowns[i][0]), base.monomial_name(unknowns[i][1]), str(value)] for i, value in sorted(solution.items())],
                })
        result.append({
            "target": {name: [base.monomial_name(m) for m in targets] for name, targets in named_targets.items()},
            "unknown_count": len(unknowns), "row_count": len(rows), "rank": len(pivots),
            "projected_solution": projected,
        })
    return result


if __name__ == "__main__":
    distribution = defaultdict(int)
    for weight in target_by_weight:
        unknowns, _ = choices_for_weight(weight)
        distribution[len(unknowns)] += 1
    summary = {
        "eta": str(eta),
        "quotient_dimension": {name: len(basis) for name, (basis, _) in quotients.items()},
        "character_count": len(target_by_weight),
        "character_size_distribution": dict(sorted(distribution.items())),
    }
    if "--count" not in sys.argv:
        result = solve_images()
        surviving = [entry for entry in result if entry["projected_solution"]]
        summary["surviving_character_count"] = len(surviving)
        summary["surviving_character"] = surviving
    print(json.dumps(summary, indent=2))
