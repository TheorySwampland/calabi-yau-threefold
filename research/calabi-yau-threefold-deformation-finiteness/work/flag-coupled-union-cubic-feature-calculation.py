"""Project the 70 remaining cubic features to the normalized global tangent space.

Run: uv run --with sympy python <path-to-this-file> <pruned-support.json>
The input carries the feature IDs used by the cubic source computation.
Only its 48 requested characters are solved. Full representatives are retained
for the quotient feature image; directions with zero complete feature image
are unnecessary. No S-pairs or previously completed broad scans are run.
"""

import json
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
bootstrap = unit / "work/flag-coupled-union-zero-head-image-calculation.py"
scope = {"__file__": str(bootstrap), "__name__": "image_definitions"}
exec(bootstrap.read_text().split('\nif "--basis-plan-only"')[0], scope)
s, base = scope["s"], scope["base"]
outer, heads, pretty = scope["outer"], scope["heads"], scope["pretty"]
intersection, add_scaled = scope["intersection"], scope["add_scaled"]
byweight, names = scope["byweight"], scope["names"]
itertools = scope["itertools"]

source_file = Path(sys.argv[1])
source = json.loads(source_file.read_text())
metadata = source["feature"]
records, substitutions, exported = [], {}, {}


def evaluate(rows, vector):
    return {j: value for j, row in enumerate(rows)
            if (value := sum(c * vector.get(i, 0) for i, c in row.items()))}


def map_kernel(vectors, rows, dimension):
    """Intersect a span with a linear-map kernel while keeping full lifts."""
    extended = []
    for vector in vectors:
        augmented = dict(vector)
        augmented.update({dimension + j: c for j, c in evaluate(rows, vector).items()})
        extended.append(augmented)
    result, _ = intersection(extended, set(range(dimension, dimension + len(rows))))
    assert all(all(i < dimension for i in vector) for vector in result)
    return result


for weight_list, feature_ids in source["unknown_character_features"]:
    weight = tuple(weight_list)
    unknowns = s.groups[weight]
    index = {slot: i for i, slot in enumerate(unknowns)}
    feature_indices = [metadata[key]["slot_index"] for key in feature_ids]
    for key, i in zip(feature_ids, feature_indices):
        g, m = unknowns[i]
        assert pretty(g) == metadata[key]["head"]
        assert pretty(m) == metadata[key]["tail"]
    allowed = {i for i, (g, m) in enumerate(unknowns)
               if g not in heads and (not outer.intersection(g) or outer.intersection(m))}
    kept = sorted(allowed)
    local = {full: i for i, full in enumerate(kept)}
    phi_rows = [{index[names[g], names[m]]: Fraction(c)
                 for g, m, c in row["functional"]} for row in byweight[weight]]
    _, hom_rows = s.rowsfor(weight)
    restricted_rows = [{local[i]: Fraction(c) for i, c in row.items() if i in allowed}
                       for row in [*hom_rows.values(), *phi_rows]]
    _, local_kernel = base.row_reduce(restricted_rows, len(kept))
    kernel = [{kept[i]: Fraction(c) for i, c in vector.items()}
              for vector in local_kernel]

    derivatives = [s.derivation(a, b, index)
                   for a, b in itertools.product(base.vertices, repeat=2)
                   if (a not in outer or b in outer)
                   and base.add(s.newdegree[b], base.negative(s.newdegree[a])) == weight]
    gauges, _ = intersection(derivatives,
                             {i for i, (g, _) in enumerate(unknowns) if g in heads})
    gauges = map_kernel(gauges, phi_rows, len(unknowns))
    assert all(set(vector) <= allowed for vector in gauges)
    assert all(not evaluate(list(hom_rows.values()), vector) for vector in gauges)
    assert all(not evaluate(phi_rows, vector) for vector in [*gauges, *kernel])

    pivots = {}

    def insert(vector):
        full = dict(vector)
        projected = {j: full[i] for j, i in enumerate(feature_indices) if full.get(i)}
        for pivot, (row, lift) in sorted(pivots.items()):
            coefficient = projected.get(pivot, 0)
            if coefficient:
                add_scaled(projected, row, -coefficient)
                add_scaled(full, lift, -coefficient)
        if not projected:
            return None
        pivot = min(projected)
        coefficient = projected[pivot]
        projected = {i: c / coefficient for i, c in projected.items()}
        full = {i: c / coefficient for i, c in full.items()}
        pivots[pivot] = projected, full
        return projected, full

    for vector in gauges:
        insert(vector)
    gauge_rank = len(pivots)
    quotient = [result for vector in kernel if (result := insert(vector)) is not None]
    for key in feature_ids:
        substitutions[key] = []
    representatives = []
    for j, (projected, vector) in enumerate(quotient):
        parameter = "zero-extra:" + json.dumps(weight_list, separators=(",", ":")) + f":{j}"
        encoded = [[pretty(g), pretty(m), str(c)]
                   for i, c in sorted(vector.items()) for g, m in [unknowns[i]]]
        coordinates = [[feature_ids[i], str(c)] for i, c in sorted(projected.items())]
        for key, coefficient in coordinates:
            substitutions[key].append([parameter, coefficient])
        representatives.append({"parameter": parameter, "feature_coordinates": coordinates,
                                "full_representative": encoded})
        exported[parameter] = {"weight": weight_list, "representative": encoded}
    result = {"weight": weight_list, "feature_ids": feature_ids,
              "full_coefficient_count": len(unknowns),
              "allowed_coefficient_count": len(allowed),
              "phi_functional_count": len(phi_rows),
              "normalized_kernel_dimension": len(kernel),
              "feature_gauge_rank": gauge_rank,
              "quotient_feature_dimension": len(quotient),
              "representatives": representatives}
    records.append(result)
    print("FEATURE", weight, "kernel", len(kernel), "gauge", gauge_rank,
          "quotient", len(quotient), flush=True)

summary = {"character_count": len(records), "feature_count": len(substitutions),
           "full_coefficient_count": sum(r["full_coefficient_count"] for r in records),
           "nonzero_character_count": sum(bool(r["quotient_feature_dimension"]) for r in records),
           "quotient_feature_dimension": len(exported)}
output = {"source": str(source_file), "summary": summary, "character": records,
          "feature_substitution": substitutions, "new_parameters": exported}
output_file = unit / "temp/section-ring/coupled-union-cubic-feature-image.json"
output_file.write_text(json.dumps(output, indent=2) + "\n")
print("SUMMARY", json.dumps(summary), flush=True)

remainders = []
for target in source["combined"]:
    coefficients = defaultdict(Fraction)
    for variables, coefficient in target["polynomial"]:
        forms = [substitutions.get(key, [[key, "1"]]) for key in variables]
        for choices in itertools.product(*forms):
            monomial = tuple(sorted(choice[0] for choice in choices))
            value = Fraction(coefficient)
            for _, factor in choices:
                value *= Fraction(factor)
            coefficients[monomial] += value
    remainders.append({"target": target["target"],
                       "polynomial": [[list(m), str(c)]
                                      for m, c in sorted(coefficients.items()) if c]})
remainder_file = unit / "temp/section-ring/coupled-union-cubic-feature-remainder.json"
remainder_file.write_text(json.dumps(remainders, indent=2) + "\n")
print("CUBIC_REMAINDER", json.dumps(remainders), flush=True)
