"""Full ac tangent image and simultaneous exterior integration at the Tp fiber.

Run with uv run <path-to-this-file>. Only the standard library is used.
The two computations were run in the temporary copy before promotion.
This targets one relation of the deformed fiber, not the old tangent list.
"""

import importlib.util
import json
from collections import defaultdict
from pathlib import Path


unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "merger", unit / "work/flag-nonbinomial-direction-calculation.py"
)
merger = importlib.util.module_from_spec(spec)
spec.loader.exec_module(merger)
u, v, a, b, d, x, y, p, q, t = (
    merger.u, merger.v, merger.a, merger.b, merger.d,
    merger.x, merger.y, merger.p, merger.q, merger.t,
)
c = 7
relation = (a, c)
merger.changed.update({
    tuple(sorted((u, y))): tuple(sorted((a, p))),
    tuple(sorted((u, v))): tuple(sorted((p, t))),
    tuple(sorted((v, x))): (p, p),
    tuple(sorted((b, d))): tuple(sorted((p, t))),
    tuple(sorted((x, d))): tuple(sorted((a, p))),
})
merger.weight_order = {i: 1 for i in merger.vertices}
merger.weight_order.update({u: 2, v: 2, b: 3, d: 3, x: 3, y: 3})
independent = [i for i in merger.vertices if i not in (b, d, x, y, t)]
degree = {i: tuple(int(i == j) for j in independent) for i in independent}
add, negative = merger.add, merger.negative
degree[b] = add(degree[u], degree[p], negative(degree[a]))
degree[d] = add(degree[v], degree[a], negative(degree[p]))
degree[t] = add(degree[u], degree[v], negative(degree[p]))
degree[x] = add(degree[p], degree[p], negative(degree[v]))
degree[y] = add(degree[a], degree[p], negative(degree[u]))
merger.degree = degree
merger.by_degree = defaultdict(list)
for monomial in merger.standard2:
    merger.by_degree[merger.monomial_degree(monomial)].append(monomial)

ideal_basis = {
    merger.normal_form(tuple(sorted((endpoint, variable))))
    for endpoint in (a, c) for variable in merger.vertices
}
targets = [m for m in merger.standard2 if m not in ideal_basis]
target_by_weight = defaultdict(list)
for target in targets:
    weight = add(merger.monomial_degree(target), negative(merger.monomial_degree(relation)))
    target_by_weight[weight].append(target)


def choices_for_weight(weight):
    unknowns = []
    choices = defaultdict(list)
    for generator in merger.generators:
        for monomial in merger.by_degree.get(add(merger.monomial_degree(generator), weight), []):
            choices[generator].append((len(unknowns), monomial))
            unknowns.append((generator, monomial))
    return unknowns, choices


def solve_image():
    syzygy_list = list(merger.syzygies())
    syzygy_by_generator = defaultdict(set)
    for index, syzygy in enumerate(syzygy_list):
        for _, _, generator in syzygy:
            syzygy_by_generator[generator].add(index)
    normal_cache = {}

    def normal(monomial):
        if monomial not in normal_cache:
            normal_cache[monomial] = merger.normal_form(monomial)
        return normal_cache[monomial]

    result = []
    for weight, weight_targets in target_by_weight.items():
        unknowns, choices = choices_for_weight(weight)
        indices = set().union(*(syzygy_by_generator[g] for g in choices))
        rows = []
        for index in sorted(indices):
            components = defaultdict(lambda: defaultdict(int))
            for coefficient, multiplier, generator in syzygy_list[index]:
                for variable, monomial in choices[generator]:
                    product = normal(merger.multiply(multiplier, monomial))
                    if product is not None:
                        components[product][variable] += coefficient
            for row in components.values():
                row = {i: value for i, value in row.items() if value}
                if row:
                    rows.append(row)
        pivots, solutions = merger.row_reduce(rows, len(unknowns))
        projected = []
        for solution in solutions:
            image = [
                (i, coefficient)
                for i, coefficient in solution.items()
                if unknowns[i][0] == relation and unknowns[i][1] not in ideal_basis
            ]
            if image:
                projected.append({
                    "image": [[merger.monomial_name(unknowns[i][1]), str(value)] for i, value in image],
                    "lift": [[merger.monomial_name(unknowns[i][0]), merger.monomial_name(unknowns[i][1]), str(value)] for i, value in sorted(solution.items())],
                })
        result.append({
            "target": [merger.monomial_name(m) for m in weight_targets],
            "unknown_count": len(unknowns),
            "row_count": len(rows),
            "rank": len(pivots),
            "projected_solution": projected,
        })
    return result


def exact_ac_family():
    """All-order simultaneous integration over Z[lambda_3,...,lambda_20]."""
    replacements = {g: [(m, ())] for g, m in merger.changed.items()}
    replacements[relation] = [
        (tuple(sorted((u, 8 + j))), (j,)) for j in range(3, 21)
    ]
    weights = {i: 1 for i in merger.vertices}
    weights.update({a: 4, c: 4, u: 2, v: 2, b: 3, d: 6, x: 3, y: 6})
    for generator, terms in replacements.items():
        for monomial, _ in terms:
            assert sum(weights[i] for i in generator) > sum(weights[i] for i in monomial)

    def normal_form(poly):
        poly = {key: value for key, value in poly.items() if value}
        remainder = defaultdict(int)
        while poly:
            key = max(poly, key=lambda key: (sum(weights[i] for i in key[0]), key))
            coefficient = poly.pop(key)
            monomial, parameter = key
            divisor = next((g for g in merger.generators if merger.quotient(monomial, g) is not None), None)
            if divisor is None:
                remainder[key] += coefficient
                continue
            multiplier = merger.quotient(monomial, divisor)
            for target, extra_parameter in replacements.get(divisor, []):
                target_key = (
                    merger.multiply(multiplier, target),
                    tuple(sorted(parameter + extra_parameter)),
                )
                poly[target_key] = poly.get(target_key, 0) + coefficient
                if not poly[target_key]:
                    del poly[target_key]
        return {key: value for key, value in remainder.items() if value}

    count = 0
    for first_index, first in enumerate(merger.generators):
        for second in merger.generators[first_index + 1:]:
            common = set(first) & set(second)
            if not common or (first not in replacements and second not in replacements):
                continue
            left = tuple(i for i in second if i not in common)
            right = tuple(i for i in first if i not in common)
            polynomial = defaultdict(int)
            for monomial, parameter in replacements.get(first, []):
                polynomial[(merger.multiply(left, monomial), parameter)] -= 1
            for monomial, parameter in replacements.get(second, []):
                polynomial[(merger.multiply(right, monomial), parameter)] += 1
            remainder = normal_form(polynomial)
            assert not remainder, (first, second, remainder)
            count += 1
    return {
        "parameter_count": 18,
        "changed_equation_count": len(replacements),
        "shared_factor_pair_count": count,
        "nonzero_remainder_count": 0,
    }


if __name__ == "__main__":
    distribution = defaultdict(int)
    maximum = 0
    for weight in target_by_weight:
        unknowns, choices = choices_for_weight(weight)
        distribution[len(unknowns)] += 1
        maximum = max(maximum, len(unknowns))
    summary = {
        "quotient_target_count": len(targets),
        "character_count": len(target_by_weight),
        "maximum_unknown_count": maximum,
        "character_size_distribution": dict(sorted(distribution.items())),
    }
    result = solve_image()
    surviving = [entry for entry in result if entry["projected_solution"]]
    summary["surviving_character_count"] = len(surviving)
    summary["image_basis"] = [entry["target"] for entry in surviving]
    summary["exact_integration"] = exact_ac_family()
    print(json.dumps(summary, indent=2))
