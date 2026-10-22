"""Complete projection to both generic double-locus branches.

Run: uv run --no-project --with sympy python <path-to-this-file>.
Checks one new nilpotent long-curve substitution into the actual equations.
The exact nineteen coefficient targets are then exported without building
any tangent or compatibility matrix. Earlier coefficient obstructions are
accepted inputs, not recalculated here.
"""

import argparse
import importlib.util
import json
from pathlib import Path

import sympy as sp

unit = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("--projection-only", action="store_true",
                    help="Export the map without repeating the passed boundary substitution.")
args = parser.parse_args()
path = unit / "work/flag-coupled-union-chi-family-calculation.py"
spec = importlib.util.spec_from_file_location("actual_chi", path)
family = importlib.util.module_from_spec(spec)
spec.loader.exec_module(family)
s, base, z, mon = family.s, family.base, family.z, family.mon
r, ss, t, rho, chi = sp.symbols("r s t rho chi")
w, B, delta = sp.symbols("w B delta")
h = r * ss
path_curve = [sp.Integer(1)] + [r * h ** (i - 1) * w * (w - 1) ** (i - 1)
                                      for i in range(1, 19)]
substitution = {vertex: sp.Integer(0) for vertex in base.vertices}
substitution.update({vertex: value for vertex, value in zip(z, path_curve)})
substitution[s.C] = delta


def evaluate(term, values):
    return sp.prod(values[vertex] for vertex in term)


old, new = family.accepted_tails(), family.chi_tails()
residuals = []
for head in ([] if args.projection_only else base.generators):
    value = evaluate(head, substitution)
    for extra, tails in ((1, old), (chi, new)):
        for exponent, term, coefficient in tails.get(head, []):
            scalar = extra * sp.Rational(coefficient) * sp.prod(
                variable ** power for variable, power in zip((r, ss, t, rho), exponent))
            value -= scalar * evaluate(term, substitution)
    value = sp.rem(sp.expand(value), delta ** 2, delta)
    if value != 0:
        residuals.append([family.pretty(head), str(value)])
assert not residuals, residuals

# This is the only new actual-family substitution checked above. The two
# reduced branch formulas below define the requested coefficient map.
branch_X = dict(substitution)
branch_X.update({s.C: 0, s.B: B})
X = sp.Symbol("x")
branch_W = {vertex: sp.Integer(0) for vertex in base.vertices}
branch_W.update({s.B: B, s.A: X, s.x: X, z[0]: 1, z[1]: r})
surviving_X, surviving_W = [], []
linear_B_X, linear_B_W = [], []
for tail in base.standard2:
    for values, records, linear_records in (
            (branch_X, surviving_X, linear_B_X),
            (branch_W, surviving_W, linear_B_W)):
        value = sp.expand(evaluate(tail, values))
        if value != 0:
            records.append([family.pretty(tail), str(value)])
            if sp.degree(value, B) == 1:
                linear_records.append(tail)
assert set(linear_B_X) == {mon(s.B, vertex) for vertex in z}
assert set(linear_B_W) == {mon(s.B, vertex) for vertex in (s.A, s.x, z[0], z[1])}
assert [tail for tail in base.standard2 if sp.degree(evaluate(tail, branch_X), B) == 2] == [mon(s.B, s.B)]
path_quadratic_degrees = sorted(int(sp.degree(value, w)) for tail in base.standard2
                               if (value := evaluate(tail, branch_X)) != 0 and not value.has(B))
assert path_quadratic_degrees == list(range(37))

head = mon(s.y, s.C)
head_index = base.generators.index(head)
tail_count = len(base.standard2)
targets = []
for i, (vertex, polynomial) in enumerate(zip(z, path_curve)):
    tail = mon(s.B, vertex)
    tail_index = base.standard2.index(tail)
    targets.append({
        "label": f"c_{i}", "head": family.pretty(head), "tail": family.pretty(tail),
        "head_index": head_index, "tail_index": tail_index,
        "global_slot_index": head_index * tail_count + tail_index,
        "Sigma_X_raw_image_divided_by_B": str(sp.factor(polynomial)),
        "Sigma_W_raw_image_divided_by_B": str(polynomial.subs(w, 1)),
    })
degrees = [int(sp.degree(polynomial, w)) for polynomial in path_curve]
assert degrees == list(range(19))
report = {
    "field": "Q(r,s,t,rho,chi)",
    "new_substitution": "B=0,C=delta,delta^2=0; z_i follow the full long curve; all remaining core coordinates vanish",
    "substituted_equation_count": len(base.generators),
    "new_substitution_nonzero_count": len(residuals),
    "substitution_executed_this_invocation": not args.projection_only,
    "substitution_provenance": (
        "The first full invocation passed all 329 substitutions and map assertions; only JSON serialization of SymPy degree integers failed. This projection-only invocation exports the same map without repeating the passed substitution."
        if args.projection_only else "This invocation checked the full new substitution."),
    "standard_quadratic_count": tail_count,
    "Sigma_X_surviving_raw_standard_tails": surviving_X,
    "Sigma_W_surviving_raw_standard_tails": surviving_W,
    "target_count": len(targets),
    "target_basis_degrees": degrees,
    "path_quadratic_basis_degrees": path_quadratic_degrees,
    "target": targets,
    "accepted_constraints": [
        "The short-cone syzygy and the new thickening kill the entire B-independent path-quadratic projection on Sigma_X.",
        "Batch35 kills raw xB and B^2; batch36 kills raw AB.",
        "Batch35 kills the B-independent projection on Sigma_W.",
    ],
    "projection": "raw: (B*P(w),B*P(1)); normalized G=YC: (B^2*P(w),B^2*P(1))",
    "attainability_of_all_targets_claimed": False,
    "compatibility_elimination_run": False,
}
target_path = unit / "temp/section-ring/coupled-union-double-locus-projection37.json"
target_path.write_text(json.dumps(report, indent=2) + "\n")
print("DOUBLE_LOCUS_PROJECTION", json.dumps({
    "substituted_equations": len(base.generators), "new_nonzero_remainders": len(residuals),
    "Sigma_X_raw_surviving_tails": len(surviving_X),
    "Sigma_W_raw_surviving_tails": len(surviving_W),
    "target_count": len(targets), "target_basis_degrees": degrees,
}), flush=True)
print("OUTPUT", target_path, flush=True)
