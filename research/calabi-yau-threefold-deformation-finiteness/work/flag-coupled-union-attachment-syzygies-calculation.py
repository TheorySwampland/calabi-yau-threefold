"""New finite attachment constraints on the actual five-parameter family.

Run: uv run --no-project --with sympy python <path-to-this-file>.
Only the two new boundary slices, displayed polynomial identities, and
displayed finite companion relations are checked. No tangent kernel,
evaluation-neighborhood expansion, or critical-pair certificate is run.
"""

import importlib.util
import json
from functools import cache
from pathlib import Path

import sympy as sp

unit = Path(__file__).resolve().parents[1]
source = unit / "work/flag-coupled-union-chi-family-calculation.py"
spec = importlib.util.spec_from_file_location("accepted_chi", source)
chi = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chi)
s, base, z, mon = chi.s, chi.base, chi.z, chi.mon
r, ss, t, rho, kappa = sp.symbols("r s t rho chi")
parameters = (r, ss, t, rho)
variables = {v: sp.Symbol(chi.pretty((v,))) for v in base.vertices}
symbols = tuple(variables.values())
by_symbol = {symbol: v for v, symbol in variables.items()}


def product(term):
    return sp.prod(variables[v] for v in term)


tails = {}
for multiplier, data in ((1, chi.accepted_tails()), (kappa, chi.chi_tails())):
    for head, terms in data.items():
        for powers, term, coefficient in terms:
            value = multiplier * sp.Rational(coefficient) * sp.prod(
                p ** n for p, n in zip(parameters, powers))
            row = tails.setdefault(head, {})
            row[term] = row.get(term, 0) + value
equations = {head: sp.expand(product(head) - sum(
    coefficient * product(term) for term, coefficient in terms.items()))
    for head, terms in tails.items()}
for head in base.generators:
    equations.setdefault(head, product(head))

u, a, y, A, B, C, E, c, v, b, x, d, p, q, T = [
    variables[getattr(s, name)]
    for name in ("u", "a", "y", "A", "B", "C", "E", "c", "v", "b", "x", "d", "p", "q", "T")]
Z, Z1, Z18 = variables[z[0]], variables[z[1]], variables[z[18]]
L, D = A - x + y / 2, B - rho * Z / 2


def equation(first, second):
    return equations[mon(by_symbol[first], by_symbol[second])]


fB, fC, fE, Q = equation(y, B), equation(y, C), equation(y, E), equation(B, E)
P_AC, P_AE = equation(A, C), equation(A, E)
f_b0, f_v0, f_d0 = equation(b, Z), equation(v, Z), equation(d, Z)
f_vx, f_T0 = equation(v, x), equation(T, Z)
identities = {
    "short_cone": B * fE - C * fC - y * Q,
    "two_head_boundary": b * B * fC - b * C * fB - rho * C * L * f_b0,
    "attachment": C * fB - D * fC + rho * Z * P_AC + rho * B * (f_b0 - f_v0),
    "proportional_bv": b * f_v0 - v * f_b0,
    "vx_z0": Z * f_vx - x * f_v0 - (A - x) * f_b0 + p * f_T0 / 2,
    "core_cone": B * P_AE - C * P_AC - (A - x) * Q,
}
assert all(sp.expand(value) == 0 for value in identities.values())

XX, ZZ, BB, beta, delta = sp.symbols("X Z BB beta delta")
slice_S = {symbol: 0 for symbol in symbols}
slice_S.update({A: XX, x: XX, B: BB, Z: ZZ, Z1: r * ZZ})
slice_nil = dict(slice_S)
slice_nil.update({B: 0, C: delta})
slice_T = {symbol: 0 for symbol in symbols}
slice_T.update({b: beta, v: beta, u: beta / 2, x: XX, B: BB})
slice_records = {}
for name, substitution, nilpotent in (
        ("S", slice_S, False), ("S_at_B0_with_C_squared_zero", slice_nil, True),
        ("T", slice_T, False)):
    nonzero = []
    for head, polynomial in equations.items():
        value = sp.expand(polynomial.subs(substitution, simultaneous=True))
        if nilpotent:
            value = sp.rem(value, delta ** 2, delta)
        if value != 0:
            nonzero.append([chi.pretty(head), str(value)])
    assert not nonzero, (name, nonzero)
    slice_records[name] = {"substituted_equation_count": len(equations), "nonzero_count": 0}


@cache
def normal_monomial(term):
    head = next((head for head in base.generators
                 if base.quotient(term, head) is not None), None)
    if head is None:
        return {term: sp.Integer(1)}
    multiplier = base.quotient(term, head)
    result = {}
    for tail, coefficient in tails.get(head, {}).items():
        for output, value in normal_monomial(base.multiply(multiplier, tail)).items():
            result[output] = result.get(output, 0) + coefficient * value
    return {output: value for output, coefficient in result.items()
            if (value := sp.expand(coefficient)) != 0}


def normal(polynomial):
    result = {}
    for powers, coefficient in sp.Poly(sp.expand(polynomial), *symbols).terms():
        term = tuple(sorted(v for variable, n in zip(symbols, powers)
                            for v in [by_symbol[variable]] * n))
        for output, value in normal_monomial(term).items():
            result[output] = result.get(output, 0) + coefficient * value
    return {chi.pretty(output): str(value) for output, coefficient in result.items()
            if (value := sp.cancel(coefficient)) != 0}


hB, hC, hE = C * Z, A * B, A * C
hAC, hAE = -C ** 2 / rho, -C * E / rho
alpha, eta = x * D / rho, (x - A) * D / rho
gamma = -B * Z18 / (rho * r * ss * t) + kappa * C ** 2 / (rho * r)
companion_relations = {
    "short_cone": B * hE - C * hC,
    "attachment": C * hB - D * hC + rho * Z * hAC + rho * B * (alpha - eta),
    "core_cone": B * hAE - C * hAC,
    "proportional_bv": b * eta - v * alpha,
    "proportional_bd": d * alpha - b * gamma,
    "proportional_vd": v * gamma - d * eta,
    "vx_z0": -x * eta - (A - x) * alpha,
    "b_AB": b * A * B - x * C * L,
    "b_AC": b * A * C - x * E * L,
    "b_opposite_endpoint": b * B * Z18 + r * ss * t * A * B * v - ss * t * kappa * b * C ** 2,
    "v_opposite_endpoint": v * B * Z18 - r * ss * t * A * B * (d - v) - ss * t * kappa * v * C ** 2,
}
residuals = {name: normal(polynomial) for name, polynomial in companion_relations.items()}
assert not any(residuals.values()), residuals
report = {
    "scope": "New boundary substitutions and eleven displayed finite relations only; no full tangent or flatness calculation.",
    "polynomial_identity_count": len(identities),
    "boundary_slices": slice_records,
    "finite_companion_relation_count": len(companion_relations),
    "finite_companion_nonzero_remainders": 0,
    "global_lift_certified": False,
    "companion": {name: str(value) for name, value in {
        "yB": hB, "yC": hC, "yE": hE, "AC": hAC, "AE": hAE,
        "bz0": alpha, "vz0": eta, "dz0": gamma}.items()},
}
target = unit / "temp/section-ring/coupled-union-attachment-syzygies35.json"
target.write_text(json.dumps(report, indent=2) + "\n")
print("ATTACHMENT_SYZYGIES", json.dumps(report), flush=True)
