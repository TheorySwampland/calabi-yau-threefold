"""Full multigraded degree-zero T1 support of the scroll resonant fiber.

Run with uv run python <path-to-this-file>. Standard library only.
This computes new full support, not the previously known target images.
"""

import importlib.util
import json
from collections import defaultdict
from itertools import product
from pathlib import Path


unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "boundary", unit / "work/flag-resonant-scroll-boundary-calculation.py"
)
boundary = importlib.util.module_from_spec(spec)
spec.loader.exec_module(boundary)
base, scroll = boundary.base, boundary.scroll
add, negative = base.add, base.negative
degree = boundary.monomial_degree
groups = defaultdict(list)
for generator, target in product(base.generators, base.standard2):
    groups[add(degree(target), negative(degree(generator)))].append((generator, target))
syzygy_list = list(boundary.syzygies())
by_generator = defaultdict(set)
for index, syzygy in enumerate(syzygy_list):
    for _, _, generator in syzygy:
        by_generator[generator].add(index)
derivations = defaultdict(list)
for source, target in product(base.vertices, repeat=2):
    weight = add(boundary.degree[target], negative(boundary.degree[source]))
    derivations[weight].append((source, target))
cache = {}


def normal(monomial):
    if monomial not in cache:
        cache[monomial] = scroll.normal_form(monomial)
    return cache[monomial]


def derivation_vector(source, target, index):
    row = defaultdict(int)
    for generator in base.generators:
        polynomial = [(1, generator)] + [(-value, monomial) for value, monomial in boundary.tail.get(generator, [])]
        for coefficient, monomial in polynomial:
            for position, variable in enumerate(monomial):
                if variable != source:
                    continue
                remaining = monomial[:position] + monomial[position + 1:]
                for output, value in normal(base.multiply(remaining, (target,))).items():
                    row[index[generator, output]] += coefficient * value
    return {i: value for i, value in row.items() if value}


if __name__ == "__main__":
    support = []
    for count, (weight, unknowns) in enumerate(groups.items()):
        choices = defaultdict(list)
        for i, (generator, target) in enumerate(unknowns):
            choices[generator].append((i, target))
        rows = []
        indices = set().union(*(by_generator[g] for g in choices))
        for i in sorted(indices):
            components = defaultdict(lambda: defaultdict(int))
            for coefficient, multiplier, generator in syzygy_list[i]:
                for variable, monomial in choices[generator]:
                    for target, value in normal(base.multiply(multiplier, monomial)).items():
                        components[target][variable] += coefficient * value
            rows.extend({i: value for i, value in row.items() if value}
                        for row in components.values() if any(row.values()))
        pivots, solutions = base.row_reduce(rows, len(unknowns))
        hom_dimension = len(unknowns) - len(pivots)
        if not hom_dimension:
            continue
        index = {key: i for i, key in enumerate(unknowns)}
        derivative_rows = [derivation_vector(source, target, index)
                           for source, target in derivations.get(weight, [])]
        derivative_pivots, _ = base.row_reduce(derivative_rows, len(unknowns))
        dimension = hom_dimension - len(derivative_pivots)
        assert dimension >= 0
        if dimension:
            support.append({"weight": weight, "dimension": dimension,
                            "hom_dimension": hom_dimension, "derivation_rank": len(derivative_pivots)})
    output = {"independent_variable": [base.variable_name(v) for v in boundary.independent],
              "tested_character_count": len(groups), "T1_dimension": sum(row["dimension"] for row in support),
              "support_count": len(support), "support": support}
    destination = unit / "temp/section-ring/resonant-scroll-weight.json"
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({key: value for key, value in output.items() if key != "support"}, indent=2))
