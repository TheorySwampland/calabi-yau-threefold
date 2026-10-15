"""Only the three new ambient mixed pairs r0 with kappa_A, eta, zeta_W.

Run with uv run --no-project --with sympy python <path>.
The accepted r0 is y*B -> (A-x+y/2)*z0. Prior secondary-local support
exclusion is not interpreted as ambient compatibility. Each new pair uses
Q[e,f]/(e^2,f^2), and only critical pairs incident to changed heads are
reduced. No old family certificate, tangent scan, or higher jet is run.
"""

import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
candidate_file = unit / "work/flag-coupled-union-cubic-candidate-calculation.py"
definitions = {"__file__": str(candidate_file), "__name__": "mixed_definitions"}
exec(candidate_file.read_text().split("\ntriple = (")[0], definitions)
s, base = definitions["s"], definitions["base"]
mon, z, pretty = s.mon, s.scroll.path, definitions["pretty_new"]
remainder = definitions["rem"]

seeds = {
    "kappa_A": definitions["first"]["kA"],
    "eta": definitions["first"]["eta"],
    "zeta_W": {
        mon(z[i], z[18]): {
            mon(s.A, z[i + 1]): Fraction(1),
            mon(s.y, z[i + 1]): Fraction(1, 2),
        }
        for i in range(1, 17)
    },
}
weights = {
    "kappa_A": (17, 0, -16, -1, 0),
    "eta": (-18, 0, 17, 1, 0),
    "zeta_W": (1, 0, -1, -1, 1),
}
r0 = {
    mon(s.y, s.B): {
        mon(s.A, z[0]): Fraction(1),
        mon(s.x, z[0]): Fraction(-1),
        mon(s.y, z[0]): Fraction(1, 2),
    }
}
r0_weight = (2, -1, 1, 0, -2)


def add_scaled(target, source, coefficient):
    for key, value in source.items():
        target[key] = target.get(key, 0) + coefficient * value
        if not target[key]:
            del target[key]


def serialize_row(key, coefficient):
    pair_index, output = key
    return {
        "pair_index": pair_index,
        "pair": [pretty(g) for g in s.pairs[pair_index]],
        "output": pretty(output),
        "coefficient": str(coefficient),
    }


def solve_with_witness(weight, source):
    unknowns, rows = s.rowsfor(weight)
    count = len(unknowns)
    keys = sorted(set(rows).union(source))
    pivots = {}
    witness = None
    for key in keys:
        row = {i: Fraction(c) for i, c in rows.get(key, {}).items()}
        if source.get(key):
            row[count] = -source[key]
        origin = {key: Fraction(1)}
        for i, (pivot, provenance) in sorted(pivots.items()):
            coefficient = row.get(i, 0)
            if coefficient:
                add_scaled(row, pivot, -coefficient)
                add_scaled(origin, provenance, -coefficient)
        positions = [i for i in row if i < count]
        if not positions:
            if row and witness is None:
                witness = {
                    "functional": [serialize_row(k, c) for k, c in sorted(origin.items())],
                    "source_value": str(-row[count]),
                }
            continue
        i = min(positions)
        scale = row[i]
        pivots[i] = (
            {j: c / scale for j, c in row.items()},
            {k: c / scale for k, c in origin.items()},
        )
    report = {
        "coefficient_count": count,
        "ambient_linear_rank": len(pivots),
        "liftable": witness is None,
        "obstruction": witness,
    }
    if witness is not None:
        return report
    values = {count: Fraction(1)}
    for i, (row, _) in sorted(pivots.items(), reverse=True):
        value = -sum(c * values.get(j, 0) for j, c in row.items() if j != i)
        if value:
            values[i] = value
    correction = {i: c for i, c in values.items() if i < count}
    assert all(
        sum(c * correction.get(i, 0) for i, c in rows.get(key, {}).items())
        == source.get(key, 0)
        for key in keys
    )
    report["correction"] = [
        [pretty(g), pretty(m), str(c)]
        for i, c in sorted(correction.items())
        for g, m in [unknowns[i]]
    ]
    return report


# Prior secondary-local support exclusion was inspected separately; it is not
# a mathematical input to these three ambient compatibility checks.
records = []
for label, seed in seeds.items():
    weight = base.add(r0_weight, weights[label])
    changed = set(r0).union(seed)
    pair_indices = set().union(*(s.bygen[g] for g in changed))
    residual = remainder({1: r0, 2: seed})
    assert all(mask == 3 for _, mask, _ in residual)
    source = {(i, m): c for (i, _, m), c in residual.items()}
    result = {
        "pair": ["r0", label],
        "weight": weight,
        "base": "Q[e,f]/(e^2,f^2)",
        "incident_critical_pair_count": len(pair_indices),
        "mixed_residual_count": len(source),
        "mixed_residual": [serialize_row(key, c) for key, c in sorted(source.items())],
        **solve_with_witness(weight, source),
    }
    if not result["liftable"]:
        result["necessary_quadratic_base_equation"] = "rho*" + label + "=0"
    records.append(result)
    print("R0_MIXED_PAIR", json.dumps(result), flush=True)

output = {
    "scope": "Exactly three new ambient mixed pairs; no higher-order calculation.",
    "r0": [[pretty(g), pretty(m), str(c)] for g, terms in r0.items() for m, c in terms.items()],
    "prior_support_exclusion": "Inspected separately; not needed to reproduce these pairs.",
    "prior_other_pair_cache": "temp/transverse-local/merger-mixed.json (different merger seed)",
    "pair": records,
}
destination = unit / "temp/section-ring/coupled-union-r0-mixed.json"
destination.write_text(json.dumps(output, indent=2) + "\n")
print("OUTPUT", destination, flush=True)
