"""Exact merger-endpoint compatibility and the sharp product obstruction.

Run: uv run --with sympy python <path-to-this-file>
Only the new merger-times-chi companion system is solved. The other branch
is verified by exact polynomial critical-pair reduction, without truncation.
"""

import importlib.util
import json
from collections import defaultdict
from fractions import Fraction
from functools import cache
from pathlib import Path

from sympy import Matrix
from sympy.polys.domains import QQ
from sympy.polys.fields import field

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "family", unit / "work/flag-coupled-rational-integration-calculation.py")
family = importlib.util.module_from_spec(spec)
spec.loader.exec_module(family)
s = family.stratum
specialized = {
    g: [(Fraction(str(c.as_expr().subs(family.t.as_expr(), 1))), m)
        for m, c in polynomial.items() if c.as_expr().subs(family.t.as_expr(), 1)]
    for g, polynomial in family.tails.items()}
s.boundary.tail = specialized
s.scroll.tail = {g: [(c, 0, m) for c, m in terms] for g, terms in specialized.items()}
s.scroll.weight = family.weights
s.syz = list(s.boundary.syzygies())
s.bygen = defaultdict(set)
s.normalcache = {}
for i, syzygy in enumerate(s.syz):
    for coefficient, multiplier, generator in syzygy:
        s.bygen[generator].add(i)

merger = s.decode([
    ["b3*b22", "a5*b1", "1"], ["b3*b22", "a5*b0", "-1"],
    ["b1*b3", "a5*b1", "1"], ["b1*b3", "a6*b2", "-1"],
    ["b0*b3", "a5*b1", "1"]])
r0 = s.decode([["a2*a4", "a3*b3", "1"], ["a2*a4", "b2*b3", "-1"],
               ["a2*a4", "a2*b3", "1/2"]])
t0 = s.decode([["a4*a6", "a5*b3", "1"]])
s18 = s.decode([["a1*a6", "a0*b21", "1"], ["a0*a6", "a7*b21", "1"]])
chi = s.decode([["b2*b4", "a6*b3", "1"]])


def combine(*polynomials):
    out = defaultdict(lambda: defaultdict(Fraction))
    for polynomial in polynomials:
        for g, terms in polynomial.items():
            for m, c in terms.items():
                out[g][m] += c
    return {g: {m: c for m, c in terms.items() if c}
            for g, terms in out.items() if any(terms.values())}


w = (-1, 1, -1, 0, 1)
q = (17, 1, -16, -1, -1)
residual = s.remainders({1: combine(merger, chi)}, 2)
assert len(residual) == 11
unknowns, rows = s.rowsfor(s.base.add(w, q))
n = len(unknowns)
augmented = {key: dict(row) for key, row in rows.items()}
for (pair, order, m), c in residual.items():
    assert order == 2
    augmented.setdefault((pair, m), {})[n] = -c
assert n in s.base.row_reduce(list(augmented.values()), n + 1)[0]

# Character independence gives the exact monomial classification used in
# the all-order obstruction: weight w+q occurs only as M*Q*(M*T)^k.
t = (1, -1, 1, 0, -1)
delta = (1, 0, 0, 0, -1)
e = (1, -1, 0, 1, -1)
assert tuple(-a for a in t) == w
assert Matrix.hstack(*(Matrix(a) for a in [t, delta, e, q])).rank() == 4

# On Q=0, the only additional companions needed are M*R and M*T.
K, M, R, T, S = field("M,R,T,S", QQ)


def scalar(value):
    value = Fraction(value)
    return K(value.numerator) / K(value.denominator)


tails = {g: {m: scalar(c) for c, m in terms} for g, terms in specialized.items()}
for coefficient, polynomial in [
    (M, merger), (R, r0), (T, t0), (S, s18),
    (M * R, s.decode([["a2*a4", "a5*b2", "1"]])),
    (M * T, s.decode([["a3*a5", "a5*b2", "1"]]))]:
    for g, terms in polynomial.items():
        for m, c in terms.items():
            tails.setdefault(g, {})[m] = tails.get(g, {}).get(m, K.zero) + coefficient * scalar(c)

active = set()


@cache
def normal(m):
    assert m not in active, ("cubic rewrite cycle", m)
    g = next((g for g in s.base.generators if s.base.quotient(m, g) is not None), None)
    if g is None:
        return {m: K.one}
    active.add(m)
    out = defaultdict(lambda: K.zero)
    multiplier = s.base.quotient(m, g)
    for term, coefficient in tails.get(g, {}).items():
        for standard, value in normal(s.base.multiply(multiplier, term)).items():
            out[standard] += coefficient * value
    active.remove(m)
    return {standard: value for standard, value in out.items() if value}


maximum_parameter_degree = 0
for f, g in s.pairs:
    common = set(f) & set(g)
    left = tuple(z for z in g if z not in common)
    right = tuple(z for z in f if z not in common)
    out = defaultdict(lambda: K.zero)
    for head, multiplier, sign in [(f, left, -1), (g, right, 1)]:
        for term, coefficient in tails.get(head, {}).items():
            for standard, value in normal(s.base.multiply(multiplier, term)).items():
                contribution = sign * coefficient * value
                out[standard] += contribution
                if contribution:
                    maximum_parameter_degree = max(
                        maximum_parameter_degree,
                        max(sum(exponent) for exponent in contribution.numer))
    assert not any(out.values()), (f, g, out)

report = {
    "merger_chi_residual_count": len(residual),
    "merger_chi_companion_slot_count": n,
    "merger_chi_liftable": False,
    "character_basis_rank": 4,
    "Q_zero_branch_shared_pair_count": len(s.pairs),
    "Q_zero_branch_failure_count": 0,
    "Q_zero_branch_maximum_parameter_degree_seen": maximum_parameter_degree,
    "parameter_relation": "M*Q=0"}
destination = unit / "temp/transverse-local/merger-endpoint-certificate.json"
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
