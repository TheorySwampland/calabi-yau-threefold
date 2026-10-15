"""New R18 extension of the accepted three-parameter squarefree jet.

Run: uv run --with sympy python <path-to-this-file>.
Parameters r,s,t,rho square to zero. The accepted r,s,t companions are
read from their retained certificate; only seven new rho-containing
residual columns, with 344 possible companion coefficients, are tested.
"""

import json
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

unit = Path(__file__).resolve().parents[1]


def record_lower_freedom(output):
    """Use accepted caches; no tangent systems or mixed pairs are rerun."""
    accepted_support = json.loads((unit / "temp/transverse-local/support-certificate.json").read_text())
    wanted = {(-16, -1, 17, 2, -2): (10, []),
              (1, -1, 1, 1, -2): (11, ["R17"]),
              (-15, -1, 16, 1, -1): (14, ["S2", "T2"])}
    freedom = []
    for row in accepted_support["negative_E"]:
        weight = tuple(row["weight"])
        if weight in wanted:
            mask, classes = wanted[weight]
            freedom.append({"mask": mask, "weight": weight,
                            "coefficient_count": row["unknown_count"],
                            "Hom_dimension": row["Hom_dimension"],
                            "derivation_rank": row["derivation_rank"],
                            "T1_dimension": row["T1_dimension"], "T1_classes": classes})
    secondary = json.loads((unit / "temp/section-ring/coupled-union-negative-secondary.json").read_text())
    needed = {("zeta_W", "negative_r17"), ("kappa_A", "negative_s2"),
              ("kappa_A", "negative_t2")}
    cancellations = [row for row in secondary["pair"] if tuple(row["pair"]) in needed]
    assert len(freedom) == len(cancellations) == 3
    assert all(row["mixed_scalar_residual_count"] == 0 for row in cancellations)
    output["lower_companion_freedom"] = sorted(freedom, key=lambda row: row["mask"])
    output["zero_quartic_variation_pairs"] = [row["pair"] for row in cancellations]
    output["lower_choice_scope"] = (
        "Every rho-containing lower companion extending the fixed accepted r,s,t jet: "
        "quadratic companions are unique; cubic freedom is R17,S2,T2 plus ambient "
        "derivations; the three displayed mixed residuals vanish, and derivations "
        "change the quartic residual only by a linear ambient coboundary.")
    return output


if "--scope-only" in sys.argv:
    path = unit / "temp/section-ring/coupled-union-r18-extension.json"
    output = record_lower_freedom(json.loads(path.read_text()))
    path.write_text(json.dumps(output, indent=2) + "\n")
    print("LOWER_FREEDOM", json.dumps(output["lower_companion_freedom"]), flush=True)
    raise SystemExit(0)

definitions = unit / "work/flag-coupled-union-cubic-candidate-calculation.py"
scope = {"__file__": str(definitions), "__name__": "candidate_definitions"}
exec(definitions.read_text().split('\ntriple = (')[0], scope)
s, base, pretty = scope["s"], scope["base"], scope["pretty_new"]
mon, z = s.mon, s.scroll.path
remainder = scope["rem"]
names = {pretty(m): m for m in [*base.generators, *base.standard2]}
accepted = json.loads((unit / "temp/section-ring/coupled-union-cubic-departure.json").read_text())
lifts = {}
for encoded_mask, encoded in accepted["lifts"].items():
    lift = defaultdict(dict)
    for g, m, c in encoded:
        lift[names[g]][names[m]] = Fraction(c)
    if lift:
        lifts[int(encoded_mask)] = dict(lift)
tail = defaultdict(Fraction)
for variable, coefficient in [(s.A, 1), (s.x, -1), (s.y, Fraction(1, 2))]:
    for m, c in s.normal(mon(variable, z[18])).items():
        tail[m] += coefficient * c
lifts[8] = {mon(s.y, s.B): {m: c for m, c in tail.items() if c}}
weights = [(17, 0, -16, -1, 0), (-18, 0, 17, 1, 0),
           (1, 0, -1, -1, 1), (2, -1, 0, 1, -2)]


def add_scaled(target, source, scale):
    for i, value in source.items():
        target[i] = target.get(i, 0) + scale * value
        if not target[i]:
            del target[i]


def encode(lift):
    return [[pretty(g), pretty(m), str(c)]
            for g, terms in lift.items() for m, c in terms.items() if c]


def solve(weight, residual):
    unknowns, rows = s.rowsfor(weight)
    n = len(unknowns)
    result = {"weight": weight, "coefficient_count": n,
              "scalar_residual_count": len(residual)}
    if not residual:
        result.update(liftable=True, companion=[])
        return result, {}
    pivots = {}
    for key in sorted(set(rows) | set(residual)):
        row = {i: Fraction(c) for i, c in rows.get(key, {}).items()}
        if key in residual:
            row[n] = -residual[key]
        witness = {key: Fraction(1)}
        for i, (pivot, lift) in sorted(pivots.items()):
            coefficient = row.get(i, 0)
            if coefficient:
                add_scaled(row, pivot, -coefficient)
                add_scaled(witness, lift, -coefficient)
        coefficient_columns = [i for i in row if i < n]
        if not coefficient_columns:
            if row.get(n):
                result.update(liftable=False, obstruction_pairing=str(-row[n]),
                              left_annihilator=[{"pair_index": i,
                                                 "pair": [pretty(g) for g in s.pairs[i]],
                                                 "output": pretty(m), "coefficient": str(c)}
                                                for (i, m), c in sorted(witness.items())])
                return result, None
            continue
        i = min(coefficient_columns)
        coefficient = row[i]
        pivots[i] = ({j: c / coefficient for j, c in row.items()},
                     {j: c / coefficient for j, c in witness.items()})
    values = {n: Fraction(1)}
    for i in sorted(pivots, reverse=True):
        coefficient = -sum(c * values.get(j, 0) for j, c in pivots[i][0].items() if j != i)
        if coefficient:
            values[i] = coefficient
    lift = defaultdict(dict)
    for i, c in values.items():
        if i < n and c:
            g, m = unknowns[i]
            lift[g][m] = c
    result.update(liftable=True, companion=encode(lift))
    return result, dict(lift)


records = []
for order in (2, 3, 4):
    raw = remainder(lifts)
    masks = [mask for mask in range(9, 16) if mask.bit_count() == order]
    level = []
    for mask in masks:
        weight = tuple(sum(weights[j][i] for j in range(4) if mask & (1 << j))
                       for i in range(5))
        residual = {(i, m): c for (i, exponent, m), c in raw.items() if exponent == mask}
        result, companion = solve(weight, residual)
        result.update(mask=mask, parameters=[name for j, name in enumerate(["r", "s", "t", "rho"])
                                            if mask & (1 << j)])
        level.append(result)
        records.append(result)
        print("R18_EXTENSION", json.dumps(result), flush=True)
        if companion:
            lifts[mask] = companion
    if any(not result["liftable"] for result in level):
        break
output = {"base": "Q[r,s,t,rho]/(r^2,s^2,t^2,rho^2)",
          "new_direction": "R18: yB -> NF((A-x+y/2)*z18)",
          "stage": records,
          "new_companions": {str(mask): encode(lift) for mask, lift in lifts.items() if mask > 8}}
output = record_lower_freedom(output)
(unit / "temp/section-ring/coupled-union-r18-extension.json").write_text(
    json.dumps(output, indent=2) + "\n")
