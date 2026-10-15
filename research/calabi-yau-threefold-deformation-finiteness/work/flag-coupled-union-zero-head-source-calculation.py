"""Finite source map from zero-head tangents and quadratic detecting-head slots.

Run: uv run --with sympy python <path-to-this-file>.
This only traces central cubic polynomials and builds coefficient functionals.
It does not solve any global Hom system or test an S-pair family.
"""

import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
# Reuse only the accepted central ring and reduction definitions. The marker
# precedes both old calculation stages, so neither is executed here.
source_file = unit / "work/flag-coupled-union-cubic-source-calculation.py"
definitions = source_file.read_text().split("\ndef adjoint_witnesses():")[0]
scope = {"__file__": str(source_file), "__name__": "central_definitions"}
exec(definitions, scope)
s, base = scope["s"], scope["base"]
outer, normal, trace = scope["outer"], scope["normal"], scope["trace"]
pretty, z, h1, h18 = scope["pretty"], scope["z"], scope["h1"], scope["h18"]
target_rows = scope["targets"]
mon = scope["mon"]
head_slots = [(g, m) for g in (h1, h18) for m in base.standard2 if outer.intersection(m)]
degree = s.boundary.monomial_degree

# Only linear multipliers occur in these cubic traces. Cache their three
# selected central multiplication coefficients once.
multiplication = {}
for variable in base.vertices:
    for target_name, target_weight, output, normalization in target_rows:
        values = {}
        for m in base.standard2:
            value = normal(base.multiply((variable,), m)).get(output, 0)
            if value:
                values[m] = normalization * value
        multiplication[variable, target_name] = values

rows = []
for head, quadratic in head_slots:
    polynomial = scope["source"]({head: {quadratic: Fraction(1)}})
    _, steps = trace(polynomial)
    second_weight = base.add(degree(quadratic), base.negative(degree(head)))
    for target_name, target_weight, output, normalization in target_rows:
        functional = defaultdict(Fraction)
        for (generator, multiplier), coefficient in steps.items():
            if generator in (h1, h18):
                continue
            assert len(multiplier) == 1
            for m, value in multiplication[multiplier[0], target_name].items():
                if outer.intersection(generator) and not outer.intersection(m):
                    continue
                functional[generator, m] += coefficient * value
        functional = {slot: c for slot, c in functional.items() if c}
        if not functional:
            continue
        first_weight = base.add(target_weight, base.negative(second_weight))
        assert all(base.add(degree(m), base.negative(degree(g))) == first_weight
                   for g, m in functional)
        rows.append({
            "target": target_name, "first_weight": first_weight,
            "second_weight": second_weight,
            "second_head": pretty(head), "second_tail": pretty(quadratic),
            "functional": [[pretty(g), pretty(m), str(c)]
                           for (g, m), c in sorted(functional.items())],
        })

groups = defaultdict(list)
for row in rows:
    groups[tuple(row["first_weight"])].append(row)
weight_report = []
for weight, functionals in sorted(groups.items()):
    slots = sorted({(g, m) for row in functionals for g, m, c in row["functional"]})
    indices = {slot: i for i, slot in enumerate(slots)}
    vectors = [{indices[g, m]: Fraction(c) for g, m, c in row["functional"]}
               for row in functionals]
    pivots, _ = base.row_reduce(vectors, len(slots))
    weight_report.append({
        "weight": weight, "functional_count": len(functionals),
        "functional_rank": len(pivots), "first_slot_count": len(slots),
        "global_coefficient_count": len(s.groups.get(weight, [])),
        "first_slot": [[g, m] for g, m in slots],
    })

summary = {
    "quadratic_head_slot_count": len(head_slots),
    "active_second_head_slot_count": len({(r["second_head"], r["second_tail"]) for r in rows}),
    "scalar_functional_count": len(rows),
    "first_character_count": len(groups),
    "first_slot_count": len({(g, m) for r in rows for g, m, c in r["functional"]}),
    "sum_raw_functional_rank": sum(r["functional_rank"] for r in weight_report),
    "global_coefficient_count": sum(r["global_coefficient_count"] for r in weight_report),
    "maximum_global_coefficient_count": max(r["global_coefficient_count"] for r in weight_report),
}
output = {"summary": summary, "character": weight_report, "source_map": rows}
(unit / "temp/section-ring/coupled-union-zero-head-source.json").write_text(
    json.dumps(output, indent=2) + "\n")
print("SUMMARY", json.dumps(summary), flush=True)
