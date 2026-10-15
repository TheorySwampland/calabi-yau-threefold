"""Six new transverse secondary-local tests along the polynomial union family.

Run: uv run --with sympy python <path-to-this-file>.
Accepted negative-E representatives and the full local restriction formula
are reused. Character support removes 165 of the 171 seed/direction pairs;
only six new mixed compatibility problems are solved, in three characters.
"""

import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
candidate_file = unit / "work/flag-coupled-union-cubic-candidate-calculation.py"
candidate = {"__file__": str(candidate_file), "__name__": "candidate_definitions"}
exec(candidate_file.read_text().split('\ntriple = (')[0], candidate)
s, base = candidate["s"], candidate["base"]
mon, z, pretty = s.mon, s.scroll.path, candidate["pretty_new"]
mixed_remainder = candidate["rem"]

local_file = unit / "work/flag-coupled-local-global-image.py"
local = {"__file__": str(local_file), "__name__": "restriction_definitions"}
exec(local_file.read_text().split('\nweights=sorted')[0], local)
image_column, vector_image = local["image_column"], local["vector_image"]

seeds = {"kappa_A": candidate["first"]["kA"], "eta": candidate["first"]["eta"],
         "zeta_W": {mon(z[i], z[18]): {mon(s.A, z[i + 1]): Fraction(1),
                                             mon(s.y, z[i + 1]): Fraction(1, 2)}
                    for i in range(1, 17)}}
seed_weights = {"kappa_A": (17, 0, -16, -1, 0), "eta": (-18, 0, 17, 1, 0),
                "zeta_W": (1, 0, -1, -1, 1)}
negative = []
for j, variable in enumerate(z):
    wz = defaultdict(Fraction)
    for coordinate, coefficient in [(s.A, 1), (s.x, -1), (s.y, Fraction(1, 2))]:
        for m, c in s.normal(mon(coordinate, variable)).items():
            wz[m] += coefficient * c
    representatives = {
        "r": {mon(s.y, s.B): {m: c for m, c in wz.items() if c}},
        "s": {mon(s.a, s.E): {mon(s.u, variable): Fraction(1)},
              mon(s.u, s.E): {mon(s.c, variable): Fraction(1)}},
        "t": {mon(s.B, s.E): {mon(s.C, variable): Fraction(1)}},
    }
    for kind, representative in representatives.items():
        shift = (2, -1, 0, 0, -2) if kind == "r" else (1, -1, 0, 0, -1)
        negative.append({"label": f"negative_{kind}{j}",
                         "weight": base.add(s.newdegree[variable], shift),
                         "representative": representative})

supported, excluded = [], []
for seed_label, seed in seeds.items():
    for direction in negative:
        weight = base.add(seed_weights[seed_label], direction["weight"])
        unknowns = s.groups[weight]
        active = [i for i, (g, m) in enumerate(unknowns) if image_column(g, m)]
        row = {"pair": [seed_label, direction["label"]], "weight": weight,
               "full_coefficient_count": len(unknowns), "active_restriction_slots": len(active)}
        if not active:
            excluded.append(row)
            continue
        residual = mixed_remainder({1: seed, 2: direction["representative"]})
        assert all(mask == 3 for _, mask, _ in residual)
        row["residual"] = {(i, m): c for (i, _, m), c in residual.items()}
        supported.append(row)


def add_scaled(target, source, scale):
    for i, value in source.items():
        target[i] = target.get(i, 0) + scale * value
        if not target[i]:
            del target[i]


byweight = defaultdict(list)
for record in supported:
    byweight[tuple(record["weight"])].append(record)
report = []
for weight, records in sorted(byweight.items()):
    unknowns, hom_rows = s.rowsfor(weight)
    n = len(unknowns)
    keys = set(hom_rows).union(*(set(record["residual"]) for record in records))
    pivots, contradictions = {}, []
    for key in sorted(keys):
        row = {i: Fraction(c) for i, c in hom_rows.get(key, {}).items()}
        row.update({n + j: -record["residual"][key]
                    for j, record in enumerate(records) if key in record["residual"]})
        for i, pivot in sorted(pivots.items()):
            coefficient = row.get(i, 0)
            if coefficient:
                add_scaled(row, pivot, -coefficient)
        columns = [i for i in row if i < n]
        if not columns:
            if row:
                contradictions.append(row)
            continue
        i = min(columns)
        coefficient = row[i]
        pivots[i] = {j: c / coefficient for j, c in row.items()}

    for j, record in enumerate(records):
        result = {key: value for key, value in record.items() if key != "residual"}
        result.update(mixed_scalar_residual_count=len(record["residual"]),
                      ambient_linear_rank=len(pivots))
        obstructed = any(row.get(n + j) for row in contradictions)
        result["ambient_liftable"] = not obstructed
        if obstructed:
            result["local_secondary_image"] = None
        else:
            values = {n + j: Fraction(1)}
            for i in sorted(pivots, reverse=True):
                coefficient = -sum(c * values.get(k, 0) for k, c in pivots[i].items() if k != i)
                if coefficient:
                    values[i] = coefficient
            vector = {i: c for i, c in values.items() if i < n and c}
            assert all(sum(c * vector.get(i, 0) for i, c in hom_rows.get(key, {}).items())
                       == record["residual"].get(key, 0) for key in keys)
            image = vector_image(unknowns, vector)
            result["companion"] = [[pretty(g), pretty(m), str(c)]
                                   for i, c in sorted(vector.items()) for g, m in [unknowns[i]]]
            result["local_secondary_image"] = [[key[0], key[1], str(c)]
                                               for key, c in sorted(image.items())]
        report.append(result)
        print("TRANSVERSE_PAIR", json.dumps(result), flush=True)

summary = {"seed_count": len(seeds), "negative_tangent_dimension": len(negative),
           "pair_count": len(seeds) * len(negative), "support_excluded_count": len(excluded),
           "new_mixed_pair_count": len(supported), "companion_character_count": len(byweight),
           "unique_companion_coefficient_count": sum(len(s.groups[w]) for w in byweight),
           "ambient_liftable_pair_count": sum(r["ambient_liftable"] for r in report),
           "nonzero_local_secondary_count": sum(bool(r["local_secondary_image"]) for r in report)}
output = {"summary": summary, "pair": report, "support_excluded": excluded}
(unit / "temp/section-ring/coupled-union-negative-secondary.json").write_text(
    json.dumps(output, indent=2) + "\n")
print("SUMMARY", json.dumps(summary), flush=True)
