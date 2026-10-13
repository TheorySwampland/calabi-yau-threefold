"""Mixed second-order hull at the generic q*b3 attachment.

Run with uv run python <path-to-this-file>. Standard library only.
Uses the previously computed full T1 support to exhaust all quadratic
weight contributions to this generic node. No old target solve is rerun.
"""

import importlib.util
import json
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from pathlib import Path


unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "weight_data", unit / "work/flag-resonant-scroll-weight-calculation.py"
)
data = importlib.util.module_from_spec(spec)
spec.loader.exec_module(data)
base, boundary, scroll = data.base, data.boundary, data.scroll
add, negative = base.add, base.negative
relation = tuple(sorted((boundary.q, scroll.path[0])))
pairs = [(f, g) for f, g in combinations(base.generators, 2) if set(f) & set(g)]
assert len(pairs) == len(data.syzygy_list)
alpha_weight = (0, 0, 0, 0, 0, 0, -1, 0, 1)
node_variables = {boundary.u, boundary.a, boundary.c, boundary.x}


def linear_rows(weight):
    unknowns = data.groups[weight]
    choices = defaultdict(list)
    for i, (g, target) in enumerate(unknowns):
        choices[g].append((i, target))
    rows = {}
    indices = set().union(*(data.by_generator[g] for g in choices))
    for index in sorted(indices):
        components = defaultdict(lambda: defaultdict(int))
        for coefficient, multiplier, generator in data.syzygy_list[index]:
            for variable, monomial in choices[generator]:
                for target, value in data.normal(base.multiply(multiplier, monomial)).items():
                    components[target][variable] += coefficient * value
        for monomial, row in components.items():
            row = {i: value for i, value in row.items() if value}
            if row:
                rows[index, monomial] = row
    return unknowns, rows


def affine_solution(rows, dimension):
    pivots, _ = base.row_reduce(rows, dimension + 1)
    if dimension in pivots:
        return None
    value = {dimension: Fraction(1)}
    for pivot in sorted(pivots, reverse=True):
        coefficient = -sum(c * value.get(i, 0) for i, c in pivots[pivot].items() if i != pivot)
        if coefficient:
            value[pivot] = coefficient
    return {i: c for i, c in value.items() if i != dimension}


def lift_basis(weight):
    unknowns, rows = linear_rows(weight)
    _, solutions = base.row_reduce(list(rows.values()), len(unknowns))
    index = {key: i for i, key in enumerate(unknowns)}
    derivative = [data.derivation_vector(source, target, index)
                  for source, target in data.derivations.get(weight, [])]
    span = list(derivative)
    pivots, _ = base.row_reduce(span, len(unknowns))
    chosen = []
    for solution in solutions:
        row = dict(solution)
        for pivot in sorted(pivots):
            coefficient = row.get(pivot, 0)
            if coefficient:
                for i, value in pivots[pivot].items():
                    row[i] = row.get(i, 0) - coefficient * value
                    if not row[i]:
                        del row[i]
        if not row:
            continue
        span.append(solution)
        pivots, _ = base.row_reduce(span, len(unknowns))
        # Normalize the first-order q*b3 equation to remain exactly q*b3.
        normalization_rows = []
        for i, (generator, _) in enumerate(unknowns):
            if generator != relation:
                continue
            constraint = {j: D[i] for j, D in enumerate(derivative) if i in D}
            if solution.get(i, 0):
                constraint[len(derivative)] = -solution[i]
            if constraint:
                normalization_rows.append(constraint)
        correction = affine_solution(normalization_rows, len(derivative))
        assert correction is not None
        normalized = defaultdict(Fraction, solution)
        for j, coefficient in correction.items():
            for i, value in derivative[j].items():
                normalized[i] -= coefficient * value
        polynomial = defaultdict(dict)
        for i, coefficient in normalized.items():
            if coefficient:
                generator, target = unknowns[i]
                polynomial[generator][target] = coefficient
        assert not polynomial.get(relation)
        chosen.append(dict(polynomial))
    return chosen


def mixed_obstruction(alpha, beta):
    changed = set(alpha) | set(beta)
    indices = set().union(*(data.by_generator[g] for g in changed))
    tails = {}
    for generator in base.generators:
        terms = [(0, 0, m, Fraction(c)) for c, m in boundary.tail.get(generator, [])]
        terms += [(1, 0, m, c) for m, c in alpha.get(generator, {}).items()]
        terms += [(0, 1, m, c) for m, c in beta.get(generator, {}).items()]
        if terms:
            tails[generator] = terms

    def append(poly, sa, sb, multiplier, generator, coefficient):
        for a, b, target, value in tails.get(generator, []):
            if sa + a > 1 or sb + b > 1:
                continue
            key = sa + a, sb + b, base.multiply(multiplier, target)
            poly[key] = poly.get(key, 0) + coefficient * value
            if not poly[key]:
                del poly[key]

    out = {}
    for index in sorted(indices):
        first, second = pairs[index]
        common = set(first) & set(second)
        left = tuple(i for i in second if i not in common)
        right = tuple(i for i in first if i not in common)
        poly = {}
        append(poly, 0, 0, left, first, -1)
        append(poly, 0, 0, right, second, 1)
        remainder = defaultdict(Fraction)
        while poly:
            key = max(poly, key=lambda key: (-key[0] - key[1], sum(scroll.weight[i] for i in key[2]), key))
            sa, sb, monomial = key
            coefficient = poly.pop(key)
            generator = next((g for g in base.generators if base.quotient(monomial, g) is not None), None)
            if generator is None:
                remainder[key] += coefficient
                continue
            append(poly, sa, sb, base.quotient(monomial, generator), generator, coefficient)
        for (sa, sb, monomial), coefficient in remainder.items():
            if not coefficient:
                continue
            assert (sa, sb) == (1, 1), (index, sa, sb, monomial, coefficient)
            out[index, monomial] = coefficient
    return out


def pretty_lift(lift):
    return [[base.monomial_name(g), base.monomial_name(m), str(c)]
            for g, polynomial in lift.items() for m, c in polynomial.items()]


if __name__ == "__main__":
    support_data = json.loads((unit / "temp/section-ring/resonant-scroll-weight.json").read_text())
    support = {tuple(entry["weight"]): entry["dimension"] for entry in support_data["support"]}
    target_monomial = [(boundary.u, boundary.u), (boundary.u, boundary.a), (boundary.u, boundary.c),
                       (boundary.u, boundary.x), (boundary.a, boundary.a), (boundary.a, boundary.x),
                       (boundary.c, boundary.c), (boundary.c, boundary.x), (boundary.x, boundary.x)]
    target_weight = {base.monomial_name(tuple(sorted(m))): add(data.degree(m), negative(data.degree(relation)))
                     for m in target_monomial}
    pair_by_weight = {}
    for name, weight in target_weight.items():
        pairs_for_target = []
        for first in support:
            second = add(weight, negative(first))
            if second in support and first <= second:
                pairs_for_target.append((first, second))
        pair_by_weight[name] = pairs_for_target
        assert all(alpha_weight in pair for pair in pairs_for_target)
    alpha_basis = lift_basis(alpha_weight)
    assert len(alpha_basis) == 1
    alpha = alpha_basis[0]
    report = {"alpha_lift": pretty_lift(alpha), "target": []}
    for name, weight in target_weight.items():
        pairs_for_target = pair_by_weight[name]
        if not pairs_for_target:
            report["target"].append({"monomial": name, "pair_count": 0, "node_image": []})
            continue
        beta_weight = add(weight, negative(alpha_weight))
        beta_basis = lift_basis(beta_weight)
        obstruction = [mixed_obstruction(alpha, beta) for beta in beta_basis]
        unknowns, rows = linear_rows(weight)
        n = len(unknowns)
        combined = {key: dict(row) for key, row in rows.items()}
        for j, ob in enumerate(obstruction):
            for key, coefficient in ob.items():
                combined.setdefault(key, {})[n + j] = -coefficient
        _, solutions = base.row_reduce(list(combined.values()), n + len(beta_basis))
        node_image = []
        parameter_image = []
        for solution in solutions:
            parameter = {j: solution[n + j] for j in range(len(beta_basis)) if solution.get(n + j, 0)}
            if parameter:
                parameter_image.append(parameter)
            node = {base.monomial_name(target): str(solution[i])
                    for i, (generator, target) in enumerate(unknowns)
                    if generator == relation and set(target) <= node_variables and solution.get(i, 0)}
            if node:
                node_image.append({"parameter": {str(j): str(v) for j, v in parameter.items()}, "image": node})
        parameter_pivots, _ = base.row_reduce(parameter_image, len(beta_basis))
        report["target"].append({"monomial": name, "pair_count": len(pairs_for_target),
                                 "beta_dimension": len(beta_basis), "beta_lift": [pretty_lift(B) for B in beta_basis],
                                 "mixed_obstruction_term_count": [len(ob) for ob in obstruction],
                                 "allowed_parameter_rank": len(parameter_pivots), "node_image": node_image})
    destination = unit / "temp/section-ring/resonant-scroll-second-order.json"
    destination.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"target": [{key: value for key, value in row.items() if key != "beta_lift"}
                                  for row in report["target"]]}, indent=2))
