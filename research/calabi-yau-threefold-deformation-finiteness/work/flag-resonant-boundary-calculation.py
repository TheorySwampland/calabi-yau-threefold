"""Full tangent target q*b3 at the resonant s=1 fiber.

Run with uv run python <path-to-this-file>. Standard library only.
The temporary copy completed this new-fiber calculation in about 0.4s.
Pass --count to display only sizes; no old flatness certificate is rerun.
"""

import importlib.util
import json
import sys
from collections import defaultdict
from itertools import combinations
from pathlib import Path


spec = importlib.util.spec_from_file_location("exterior", Path(__file__).with_name("flag-resonant-exterior-calculation.py"))
exterior = importlib.util.module_from_spec(spec)
spec.loader.exec_module(exterior)
base, ring = exterior.base, exterior.resonant
q, boundary = exterior.q, 11
relation = tuple(sorted((q, boundary)))
degree = exterior.monomial_degree
multiply, quotient = base.multiply, base.quotient
ideal_basis = {
    monomial for endpoint in relation for variable in base.vertices
    for monomial in exterior.normal_form(tuple(sorted((endpoint, variable))))
}
targets = [m for m in base.standard2 if m not in ideal_basis]
groups = defaultdict(list)
for target in targets:
    weight = base.add(degree(target), base.negative(degree(relation)))
    groups[weight].append(target)
by_degree = defaultdict(list)
for monomial in base.standard2:
    by_degree[degree(monomial)].append(monomial)


def choices_for_weight(weight):
    unknowns = []
    choices = defaultdict(list)
    for generator in base.generators:
        for target in by_degree.get(base.add(degree(generator), weight), []):
            choices[generator].append((len(unknowns), target))
            unknowns.append((generator, target))
    # This follows from the independent b3 degree; it ensures the
    # restricted syzygy list below is the complete relevant list.
    assert all(boundary in g for g, _ in unknowns)
    return unknowns, choices


def add_polynomial(poly, terms, multiplier, coefficient):
    for value, monomial in terms:
        key = multiply(multiplier, monomial)
        poly[key] = poly.get(key, 0) + coefficient * value
        if not poly[key]:
            del poly[key]


def syzygies():
    for first, second in combinations(base.generators, 2):
        if boundary not in first and boundary not in second:
            continue
        common = set(first) & set(second)
        if not common:
            continue
        left = tuple(i for i in second if i not in common)
        right = tuple(i for i in first if i not in common)
        polynomial = {}
        add_polynomial(polynomial, exterior.tails.get(first, []), left, -1)
        add_polynomial(polynomial, exterior.tails.get(second, []), right, 1)
        steps = []
        while polynomial:
            monomial = max(polynomial, key=lambda m: (sum(ring.weight[i] for i in m), m))
            coefficient = polynomial.pop(monomial)
            divisor = next((g for g in base.generators if quotient(monomial, g) is not None), None)
            assert divisor is not None, (first, second, monomial)
            multiplier = quotient(monomial, divisor)
            steps.append((-coefficient, multiplier, divisor))
            add_polynomial(polynomial, exterior.tails.get(divisor, []), multiplier, coefficient)
        yield [(1, left, first), (-1, right, second)] + steps


def solve_image():
    syzygy_list = list(syzygies())
    by_generator = defaultdict(set)
    for index, syzygy in enumerate(syzygy_list):
        for _, _, generator in syzygy:
            by_generator[generator].add(index)
    normal_cache = {}
    result = []
    for weight, weight_targets in groups.items():
        unknowns, choices = choices_for_weight(weight)
        rows = []
        indices = set().union(*(by_generator[g] for g in choices))
        for index in sorted(indices):
            components = defaultdict(lambda: defaultdict(int))
            for coefficient, multiplier, generator in syzygy_list[index]:
                for variable, monomial in choices[generator]:
                    key = multiply(multiplier, monomial)
                    if key not in normal_cache:
                        normal_cache[key] = exterior.normal_form(key)
                    for target, value in normal_cache[key].items():
                        components[target][variable] += coefficient * value
            for row in components.values():
                row = {i: value for i, value in row.items() if value}
                if row:
                    rows.append(row)
        pivots, solutions = base.row_reduce(rows, len(unknowns))
        projected = []
        for solution in solutions:
            image = [(i, value) for i, value in solution.items() if unknowns[i][0] == relation and unknowns[i][1] not in ideal_basis]
            if image:
                projected.append({
                    "image": [[base.monomial_name(unknowns[i][1]), str(value)] for i, value in image],
                    "lift": [[base.monomial_name(unknowns[i][0]), base.monomial_name(unknowns[i][1]), str(value)] for i, value in sorted(solution.items())],
                })
        result.append({"target": [base.monomial_name(m) for m in weight_targets], "unknown_count": len(unknowns), "rank": len(pivots), "projected_solution": projected})
    return result


if __name__ == "__main__":
    distribution = defaultdict(int)
    for weight in groups:
        unknowns, _ = choices_for_weight(weight)
        distribution[len(unknowns)] += 1
    summary = {"relation": "q*b3", "quotient_target_count": len(targets), "character_count": len(groups), "character_size_distribution": dict(sorted(distribution.items()))}
    if "--count" not in sys.argv:
        result = solve_image()
        summary["surviving_character"] = [entry for entry in result if entry["projected_solution"]]
        output = exterior.unit / "temp/section-ring/resonant-boundary-image.json"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps({"summary": summary, "character": result}, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
