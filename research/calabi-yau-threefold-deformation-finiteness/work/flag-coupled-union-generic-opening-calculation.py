"""Sparse dual neighborhoods for constant openings at the actual generic fiber.

Run: uv run --with sympy python <path-to-this-file>.
The accepted four-parameter family is specialized at (1,1,1,1).
Only scalar compatibility rows neighboring the two requested evaluations
are formed. Every selected row retains its full non-target support.
No full tangent kernel or unchanged critical-pair certificate is computed.
"""

import importlib.util
import json
import pickle
from collections import defaultdict
from fractions import Fraction
from functools import cache
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
path = unit / "work/flag-coupled-union-unsquared-family-calculation.py"
spec = importlib.util.spec_from_file_location("closed_family", path)
family = importlib.util.module_from_spec(spec)
spec.loader.exec_module(family)
s, base, z, mon = family.s, family.base, family.z, family.mon
pretty = family.pretty
tails = {g: defaultdict(Fraction, {m: Fraction(c) for c, m in terms})
         for g, terms in s.boundary.tail.items()}
for lift in family.closed_family().values():
    for g, terms in lift.items():
        for m, c in terms.items():
            tails.setdefault(g, defaultdict(Fraction))[m] += c
g_yB, g_yC, g_xz1 = mon(s.y, s.B), mon(s.y, s.C), mon(s.x, z[1])
for m, c in [(mon(s.A, z[0]), 1), (mon(s.x, z[0]), -1),
             (mon(s.y, z[0]), Fraction(1, 2))]:
    tails.setdefault(g_yB, defaultdict(Fraction))[m] += c
tails = {g: {m: c for m, c in terms.items() if c} for g, terms in tails.items()}


def add_scaled(target, source, scale):
    for key, coefficient in source.items():
        target[key] = target.get(key, 0) + scale * coefficient
        if not target[key]:
            del target[key]


@cache
def head_of(m):
    return next((g for g in base.generators if base.quotient(m, g) is not None), None)


@cache
def reduce_monomial(m):
    """Return its normal form and full reduction trace; no pair is checked."""
    head = head_of(m)
    if head is None:
        return {m: Fraction(1)}, {}
    multiplier = base.quotient(m, head)
    result, trace = {}, {(head, multiplier): Fraction(1)}
    for tail, coefficient in tails.get(head, {}).items():
        child, steps = reduce_monomial(base.multiply(multiplier, tail))
        add_scaled(result, child, coefficient)
        add_scaled(trace, steps, coefficient)
    return result, trace


target_heads = {g_yB, g_yC, g_xz1}


@cache
def touches_target(m):
    head = head_of(m)
    if head is None:
        return False
    if head in target_heads:
        return True
    multiplier = base.quotient(m, head)
    return any(touches_target(base.multiply(multiplier, tail))
               for tail in tails.get(head, {}))


def pair_terms(f, g):
    common = set(f) & set(g)
    left = tuple(v for v in g if v not in common)
    right = tuple(v for v in f if v not in common)
    return [(f, left, Fraction(-1)), (g, right, Fraction(1))]


def pair_syzygy(index):
    result = defaultdict(Fraction)
    for head, multiplier, sign in pair_terms(*s.pairs[index]):
        result[head, multiplier] += sign
        for tail, coefficient in tails.get(head, {}).items():
            add_scaled(result, reduce_monomial(base.multiply(multiplier, tail))[1], sign * coefficient)
    return {key: c for key, c in result.items() if c}


point = {z[0]: Fraction(1), z[1]: Fraction(1), s.B: Fraction(1, 2)}
point_tails = {m: point.get(m[0], 0) * point.get(m[1], 0)
               for m in base.standard2 if all(v in point for v in m)}
head_index = {g: i for i, g in enumerate(base.generators)}
tail_index = {m: i for i, m in enumerate(base.standard2)}
tail_count = len(tail_index)
slot_index = lambda g, m: head_index[g] * tail_count + tail_index[m]
slot_decode = lambda i: (base.generators[i // tail_count], base.standard2[i % tail_count])
targets = {
    "q_constant": {slot_index(g, m): sign * c
                   for g, sign in [(g_yB, 1), (g_xz1, -1)] for m, c in point_tails.items()},
    "yC_constant": {slot_index(g_yC, m): c for m, c in point_tails.items()},
}
target_slots = set().union(*(set(row) for row in targets.values()))

candidate_pairs = []
for index, pair in enumerate(s.pairs):
    terms = pair_terms(*pair)
    if any(head in target_heads or any(touches_target(base.multiply(multiplier, tail))
                                      for tail in tails.get(head, {}))
           for head, multiplier, _ in terms):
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


@cache
def multiplication_inverse(multiplier):
    result = defaultdict(dict)
    for tail in base.standard2:
        for output, coefficient in reduce_monomial(base.multiply(multiplier, tail))[0].items():
            result[output][tail] = coefficient
    return result


def compatibility_row(key):
    index, output = key
    result = defaultdict(Fraction)
    for (head, multiplier), coefficient in syzygies[index].items():
        for tail, value in multiplication_inverse(multiplier).get(output, {}).items():
            result[slot_index(head, tail)] += coefficient * value
    return {i: c for i, c in result.items() if c}


rows = {key: compatibility_row(key) for key in sorted(row_keys)}
rows = {key: row for key, row in rows.items() if row}
columns = set().union(*(set(row) for row in rows.values())) if rows else set()
metadata = {"actual_parameter_values": [1, 1, 1, 1],
            "global_head_count": len(base.generators), "standard_quadratic_count": tail_count,
            "point_nonzero_coordinates": {pretty((v,)): str(c) for v, c in point.items()},
            "evaluation_tail_count_per_head": len(point_tails),
            "target_coefficient_slots": len(target_slots),
            "dependency_candidate_pair_count": len(candidate_pairs),
            "actual_target_syzygy_count": len(syzygies),
            "selected_scalar_rows": len(rows), "full_row_support_columns": len(columns),
            "nonzero_matrix_entries": sum(map(len, rows.values()))}
print("NEIGHBORHOOD", json.dumps(metadata), flush=True)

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

report = []
for label, original in targets.items():
    row, witness = dict(original), {}
    for i, (pivot, lift) in sorted(pivots.items()):
        coefficient = row.get(i, 0)
        if coefficient:
            add_scaled(row, pivot, -coefficient)
            add_scaled(witness, lift, coefficient)
    result = {"target": label, "in_selected_row_span": not row,
              "remaining_coefficient_count": len(row),
              "remainder": [[pretty(g), pretty(m), str(c)]
                            for i, c in sorted(row.items()) for g, m in [slot_decode(i)]]}
    result["partial_witness"] = [{"pair_index": i, "pair": [pretty(g) for g in s.pairs[i]],
                                  "output": pretty(m), "coefficient": str(c)}
                                 for (i, m), c in sorted(witness.items())]
    report.append(result)
    print("DUAL_TARGET", json.dumps({key: value for key, value in result.items()
                                    if key not in {"remainder", "partial_witness"}}), flush=True)
metadata["selected_row_rank"] = len(pivots)
output = {"metadata": metadata, "target": report}
(unit / "temp/section-ring/coupled-union-generic-opening.json").write_text(
    json.dumps(output, indent=2) + "\n")
with (unit / "temp/section-ring/coupled-union-generic-opening.pickle").open("wb") as handle:
    pickle.dump({"metadata": metadata, "rows": rows, "syzygies": syzygies,
                 "pivots": pivots, "targets": targets}, handle)
