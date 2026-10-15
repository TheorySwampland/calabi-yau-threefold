"""One bounded second dual neighborhood at the actual generic fiber.

Run: uv run --with sympy python <path-to-this-file>.
The twelve saved q-constant remainder slots determine this neighborhood.
Both saved functional remainders are reduced against its complete rows.
The preceding neighborhood is not rebuilt. Exact rows, pivots, and partial
witnesses are retained for a subsequent calculation if one is authorized.
"""

import json
import pickle
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
source_path = unit / "work/flag-coupled-union-generic-opening-calculation.py"
source = source_path.read_text()
namespace = {"__file__": str(source_path), "__name__": "opening_definitions"}
exec(compile(source.split("\ncandidate_pairs =", 1)[0], str(source_path), "exec"), namespace)
globals().update({key: value for key, value in namespace.items() if not key.startswith("__")})
exec(compile(source[source.index("\n@cache\ndef multiplication_inverse"):
                    source.index("\nrows =")], str(source_path), "exec"), globals())

previous_path = unit / "temp/section-ring/coupled-union-generic-opening.json"
previous = json.loads(previous_path.read_text())
heads_by_name = {pretty(g): g for g in base.generators}
tails_by_name = {pretty(m): m for m in base.standard2}
targets = {
    record["target"]: {slot_index(heads_by_name[g], tails_by_name[m]): Fraction(c)
                       for g, m, c in record["remainder"]}
    for record in previous["target"]
}
target_slots = set(targets["q_constant"])
assert len(target_slots) == 12
targets["q_C_linear_direct"] = {
    slot_index(g, m): sign * coefficient
    for g, sign in [(g_yB, 1), (g_xz1, -1)]
    for m, coefficient in [(mon(s.C, z[0]), Fraction(1)),
                           (mon(s.C, z[1]), Fraction(1)),
                           (mon(s.B, s.C), Fraction(1, 2))]
    if m in tail_index
}
targets["yC_x_linear_direct"] = {
    slot_index(g_yC, m): coefficient
    for m, coefficient in [(mon(s.x, z[0]), Fraction(1)),
                           (mon(s.A, z[0]), Fraction(1)),
                           (mon(s.A, z[1]), Fraction(1)),
                           (mon(s.x, s.B), Fraction(1, 2)),
                           (mon(s.A, s.B), Fraction(1, 2))]
    if m in tail_index
}
target_heads = {slot_decode(i)[0] for i in target_slots}
# The imported helper functions retain their definition namespace.
namespace["target_heads"] = target_heads
touches_target.cache_clear()

candidate_pairs = []
for index, pair in enumerate(s.pairs):
    if any(head in target_heads or any(touches_target(base.multiply(multiplier, tail))
                                      for tail in tails.get(head, {}))
           for head, multiplier, _ in pair_terms(*pair)):
        candidate_pairs.append(index)
syzygies = {index: pair_syzygy(index) for index in candidate_pairs}
syzygies = {index: row for index, row in syzygies.items()
            if any(head in target_heads for head, multiplier in row)}

row_keys = set()
for index, syzygy in syzygies.items():
    for slot in target_slots:
        head, tail = slot_decode(slot)
        column = {}
        for (generator, multiplier), coefficient in syzygy.items():
            if generator == head:
                add_scaled(column, reduce_monomial(base.multiply(multiplier, tail))[0], coefficient)
        row_keys.update((index, m) for m in column)

assert len(row_keys) <= 4000, "The authorized bounded neighborhood exceeds 4000 rows."
rows = {key: compatibility_row(key) for key in sorted(row_keys)}
rows = {key: row for key, row in rows.items() if row}
columns = set().union(*(set(row) for row in rows.values())) if rows else set()
assert len(columns) <= 10000, "The authorized bounded neighborhood exceeds 10000 columns."
metadata = {
    "actual_parameter_values": [1, 1, 1, 1],
    "predecessor": str(previous_path.relative_to(unit)),
    "predecessor_rows_recomputed": False,
    "neighborhood_seed": "The twelve saved q_constant remainder slots only",
    "target_coefficient_slots": len(target_slots),
    "target_heads": sorted(pretty(g) for g in target_heads),
    "dependency_candidate_pair_count": len(candidate_pairs),
    "actual_target_syzygy_count": len(syzygies),
    "selected_scalar_rows": len(rows),
    "full_row_support_columns": len(columns),
    "nonzero_matrix_entries": sum(map(len, rows.values())),
}
print("SECOND_NEIGHBORHOOD", json.dumps(metadata), flush=True)

pivots = {}
for key, original in rows.items():
    row, witness = dict(original), {key: Fraction(1)}
    for i, (pivot, lift) in sorted(pivots.items()):
        coefficient = row.get(i, 0)
        if coefficient:
            add_scaled(row, pivot, -coefficient)
            add_scaled(witness, lift, -coefficient)
    if not row:
        continue
    i = min(row)
    coefficient = row[i]
    pivots[i] = ({j: c / coefficient for j, c in row.items()},
                 {j: c / coefficient for j, c in witness.items()})

report, exact_targets = [], {}
for label, original in targets.items():
    row, witness = dict(original), {}
    for i, (pivot, lift) in sorted(pivots.items()):
        coefficient = row.get(i, 0)
        if coefficient:
            add_scaled(row, pivot, -coefficient)
            add_scaled(witness, lift, coefficient)
    exact_targets[label] = {"original": original, "remainder": row, "witness": witness}
    result = {
        "target": label,
        "input_remainder_coefficient_count": len(original),
        "in_second_selected_row_span": not row,
        "remaining_coefficient_count": len(row),
        "partial_witness_row_count": len(witness),
        "remainder": [[pretty(g), pretty(m), str(c)]
                      for i, c in sorted(row.items()) for g, m in [slot_decode(i)]],
        "partial_witness": [{"pair_index": i, "pair": [pretty(g) for g in s.pairs[i]],
                             "output": pretty(m), "coefficient": str(c)}
                            for (i, m), c in sorted(witness.items())],
    }
    report.append(result)
    print("SECOND_DUAL_TARGET", json.dumps({key: value for key, value in result.items()
                                           if key not in {"remainder", "partial_witness"}}), flush=True)

metadata["selected_row_rank"] = len(pivots)
output_path = unit / "temp/section-ring/coupled-union-generic-opening-second.json"
output_path.write_text(json.dumps({"metadata": metadata, "target": report}, indent=2) + "\n")
cache_path = output_path.with_suffix(".pickle")
with cache_path.open("wb") as handle:
    pickle.dump({"metadata": metadata, "rows": rows, "syzygies": syzygies,
                 "pivots": pivots, "targets": exact_targets}, handle)
print("SAVED", str(output_path.relative_to(unit)), str(cache_path.relative_to(unit)), flush=True)
