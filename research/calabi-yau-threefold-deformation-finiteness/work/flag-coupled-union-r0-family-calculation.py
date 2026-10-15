"""Only the new r0 extension of the accepted three-parameter family.

Run with uv run --no-project --with sympy python <path>.
A recursive reduction-dependency calculation selects all critical pairs
that can encounter the new yB tail, including indirect encounters.
Only those pairs are reduced. The accepted old family is an input.
"""

import importlib.util
import json
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "direct", unit / "work/flag-coupled-union-cubic-direct-calculation.py"
)
direct = importlib.util.module_from_spec(spec)
spec.loader.exec_module(direct)
engine = direct.Engine()
base, s = engine.base, engine.s
zero = (0, 0, 0, 0)
tails = {g: [(zero, m, c) for c, m in terms] for g, terms in engine.tail.items()}
family_spec = importlib.util.spec_from_file_location(
    "closed_family", unit / "work/flag-coupled-union-unsquared-family-calculation.py"
)
family = importlib.util.module_from_spec(family_spec)
family_spec.loader.exec_module(family)
accepted = {"lifts": family.encode(family.closed_family())}
for row in accepted["lifts"]:
    exponent = (*row["exponent"], 0)
    for head, monomial, coefficient in row["correction"]:
        tails.setdefault(engine.decode(head), []).append(
            (exponent, engine.decode(monomial), Fraction(coefficient))
        )
changed = engine.mon(s.y, s.B)
new_terms = [
    (engine.mon(s.A, engine.z[0]), Fraction(1)),
    (engine.mon(s.x, engine.z[0]), Fraction(-1)),
    (engine.mon(s.y, engine.z[0]), Fraction(1, 2)),
]
assert not tails.get(changed)
tails[changed] = [((0, 0, 0, 1), m, c) for m, c in new_terms]

# This extends the accepted positive order. A new rho insertion lowers
# variable weight by 62; each old noncentral insertion lowers it by its
# positive parameter degree. Central steps decrease the old tie-breaker.
ell = (0, 0, -2, 33, 30)
variable_weight = {v: 31 + sum(a * b for a, b in zip(ell, s.newdegree[v]))
                   for v in base.vertices}
for monomial, coefficient in new_terms:
    assert sum(variable_weight[v] for v in changed) == 62 + sum(variable_weight[v] for v in monomial)


@lru_cache(None)
def head_of(monomial):
    return next((g for g in base.generators if base.quotient(monomial, g) is not None), None)


@lru_cache(None)
def rho_bound(monomial):
    """Maximum number of rho insertions on any possible reduction branch."""
    head = head_of(monomial)
    if head is None:
        return 0
    multiplier = base.quotient(monomial, head)
    return max((exponent[3] + rho_bound(base.multiply(multiplier, tail))
                for exponent, tail, coefficient in tails.get(head, [])), default=0)


def pair_terms(first, second):
    common = set(first) & set(second)
    left = tuple(v for v in second if v not in common)
    right = tuple(v for v in first if v not in common)
    return [(head, multiplier, sign) for head, multiplier, sign in
            [(first, left, -1), (second, right, 1)]]


selected = []
maximum_rho_degree = 0
for index, pair in enumerate(s.pairs):
    bound = max((exponent[3] + rho_bound(base.multiply(multiplier, monomial))
                 for head, multiplier, sign in pair_terms(*pair)
                 for exponent, monomial, coefficient in tails.get(head, [])), default=0)
    if bound:
        selected.append(index)
        maximum_rho_degree = max(maximum_rho_degree, bound)
print("NEW_DEPENDENCY", len(selected), "MAXIMUM_RHO_DEGREE", maximum_rho_degree, flush=True)
# The authorized linear-rho check is already an exact check in this case.
assert maximum_rho_degree <= 1


def append(polynomial, exponent, multiplier, head, coefficient):
    for added, monomial, value in tails.get(head, []):
        new_exponent = tuple(a + b for a, b in zip(exponent, added))
        assert new_exponent[3] <= 1
        key = new_exponent, base.multiply(multiplier, monomial)
        polynomial[key] = polynomial.get(key, 0) + coefficient * value
        if not polynomial[key]:
            del polynomial[key]


residual = {}
for index in selected:
    polynomial = {}
    for head, multiplier, sign in pair_terms(*s.pairs[index]):
        append(polynomial, zero, multiplier, head, Fraction(sign))
    remainder = defaultdict(Fraction)
    while polynomial:
        key = max(polynomial, key=lambda item: (
            sum(variable_weight[v] for v in item[1]),
            sum(engine.weights[v] for v in item[1]), item,
        ))
        coefficient = polynomial.pop(key)
        exponent, monomial = key
        head = head_of(monomial)
        if head is None:
            remainder[exponent, monomial] += coefficient
        else:
            append(polynomial, exponent, base.quotient(monomial, head), head, coefficient)
    for (exponent, monomial), coefficient in remainder.items():
        if coefficient:
            residual[index, exponent, monomial] = coefficient

report = {
    "base": "Q[r,s,t,rho]",
    "added_tail": [[engine.pretty(changed), engine.pretty(m), str(c)] for m, c in new_terms],
    "accepted_old_family": "coupled-union-ordinary-exact.json",
    "selected_pair_count": len(selected),
    "direct_head_pair_count": sum(changed in s.pairs[i] for i in selected),
    "unchanged_pair_count": len(s.pairs) - len(selected),
    "dependency_monomial_count": rho_bound.cache_info().currsize,
    "maximum_possible_rho_degree": maximum_rho_degree,
    "rho_weight": 62,
    "new_remainder_count": len(residual),
    "selected_pair": [[engine.pretty(g) for g in s.pairs[i]] for i in selected],
    "residual": [{"pair_index": i, "exponent": exponent, "monomial": engine.pretty(m),
                  "coefficient": str(c)} for (i, exponent, m), c in residual.items()],
}
(unit / "temp/section-ring/coupled-union-r0-family.json").write_text(json.dumps(report, indent=2) + "\n")
print("R0_EXTENSION", json.dumps({k: v for k, v in report.items() if k not in ("selected_pair", "residual")}), flush=True)
assert not residual
