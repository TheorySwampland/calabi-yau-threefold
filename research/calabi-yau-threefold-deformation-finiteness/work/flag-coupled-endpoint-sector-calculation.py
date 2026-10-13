"""Exact endpoint sector with an actual conflict of local-compatible weights.

Run: uv run --no-project --with sympy python <path-to-this-file>
The earlier 369-character support scan is not imported or rerun.
"""

import importlib.util
from collections import defaultdict
from fractions import Fraction
from functools import cache
from pathlib import Path

unit = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "closed_family", unit / "work/flag-coupled-rational-integration-calculation.py"
)
family = importlib.util.module_from_spec(spec)
spec.loader.exec_module(family)
s = family.stratum
specialized = {
    g: [(Fraction(str(coefficient.as_expr().subs(family.t.as_expr(), 1))), m)
        for m, coefficient in polynomial.items()
        if coefficient.as_expr().subs(family.t.as_expr(), 1)]
    for g, polynomial in family.tails.items()
}
s.boundary.tail = specialized
s.scroll.tail = {g: [(coefficient, 0, m) for coefficient, m in terms]
                 for g, terms in specialized.items()}
s.scroll.weight = family.weights
s.syz = list(s.boundary.syzygies())
s.bygen = defaultdict(set)
s.normalcache = {}
for index, syzygy in enumerate(s.syz):
    for coefficient, multiplier, generator in syzygy:
        s.bygen[generator].add(index)

z0, z1, z17, z18 = 11, 12, 28, 29


def endpoint(z):
    wz = defaultdict(Fraction)
    for variable, coefficient in [(s.A, 1), (s.x, -1), (s.y, Fraction(1, 2))]:
        for m, value in s.normal(s.mon(variable, z)).items():
            wz[m] += coefficient * value
    r = {s.mon(s.y, s.B): {m: c for m, c in wz.items() if c}}
    a = {s.mon(s.a, s.E): {s.mon(s.u, z): Fraction(1)},
         s.mon(s.u, s.E): {s.mon(s.c, z): Fraction(1)}}
    t = {s.mon(s.B, s.E): {s.mon(s.C, z): Fraction(1)}}
    return r, a, t


r0, a0, t0 = endpoint(z0)
r18, a18, t18 = endpoint(z18)
chi = {s.mon(s.x, z1): {s.mon(s.E, z0): Fraction(1)}}
companion = {s.mon(s.x, z1): {s.mon(s.c, z17): Fraction(-1)}}
wr0 = (2, -1, 1, 0, -2)
wa0 = (1, -1, 1, 0, -1)
wchi = (17, 1, -16, -1, -1)


def add(*polynomials):
    out = defaultdict(dict)
    for polynomial in polynomials:
        for g, terms in polynomial.items():
            for m, c in terms.items():
                out[g][m] = out[g].get(m, 0) + c
    return {g: {m: c for m, c in terms.items() if c}
            for g, terms in out.items() if any(terms.values())}


def quadratic(polynomial):
    remainder = s.remainders({1: polynomial}, 2)
    assert all(power == 2 for _, power, _ in remainder)
    return {(pair, m): c for (pair, power, m), c in remainder.items()}


# The new endpoint obstruction matrix, not a new scan of tangent characters.
for polynomial in [r0, a0, t0, chi]:
    assert not quadratic(polynomial)
qr, qa, qt = [quadratic(add(f, chi)) for f in [r0, a0, t0]]
assert not qr and not qt and len(qa) == 34
unknowns_r, rows_r = s.rowsfor(s.base.add(wr0, wchi))
assert len(unknowns_r) == 6
assert len(s.base.row_reduce(list(rows_r.values()), 6)[0]) == 6
unknowns, rows = s.rowsfor(s.base.add(wa0, wchi))
n = len(unknowns)
assert n == 33
assert len(s.base.row_reduce(list(rows.values()), n)[0]) == n
augmented = {key: dict(row) for key, row in rows.items()}
for j, remainder in enumerate([qa, qt]):
    for key, c in remainder.items():
        augmented.setdefault(key, {})[n + j] = -c
pivots, _ = s.base.row_reduce(list(augmented.values()), n + 2)
assert [row for pivot, row in sorted(pivots.items()) if pivot >= n] == [{n: Fraction(1)}]

# Simultaneous family over
# Q[R0,S0,T0,R18,S18,T18,Q]/(S0*Q).
# Its S0=R18=T18=0 specialization is the stated free four-parameter family.
zero = (0,) * 7
tails = {g: [(zero, m, c) for c, m in terms]
         for g, terms in specialized.items()}
new = []
for i, polynomial in enumerate([r0, a0, t0, r18, a18, t18, chi]):
    exponent = list(zero)
    exponent[i] = 1
    new.append((tuple(exponent), polynomial))
exponent = list(zero)
exponent[4] = exponent[6] = 1
new.append((tuple(exponent), companion))
for exponent, polynomial in new:
    for g, terms in polynomial.items():
        for m, c in terms.items():
            tails.setdefault(g, []).append((exponent, m, c))

weights = {z: s.scroll.weight[z] + 30 * s.newdegree[z][1]
           for z in s.base.vertices}
assert all(sum(weights[z] for z in g) > sum(weights[z] for z in m)
           for g, terms in tails.items() for exponent, m, c in terms)


def plus(left, right):
    return tuple(a + b for a, b in zip(left, right))


def killed(exponent):
    return bool(exponent[1] and exponent[6])


@cache
def normal(m):
    g = next((g for g in s.base.generators if s.base.quotient(m, g) is not None), None)
    if g is None:
        return {(zero, m): Fraction(1)}
    out = defaultdict(Fraction)
    multiplier = s.base.quotient(m, g)
    for exponent, term, coefficient in tails.get(g, []):
        for (exponent2, standard), value in normal(s.base.multiply(multiplier, term)).items():
            power = plus(exponent, exponent2)
            if not killed(power):
                out[power, standard] += coefficient * value
    return {key: value for key, value in out.items() if value}


maximum_parameter_degree = 0
for first, second in s.pairs:
    common = set(first) & set(second)
    left = tuple(z for z in second if z not in common)
    right = tuple(z for z in first if z not in common)
    out = defaultdict(Fraction)
    for head, multiplier, sign in [(first, left, -1), (second, right, 1)]:
        for exponent, term, coefficient in tails.get(head, []):
            for (exponent2, standard), value in normal(s.base.multiply(multiplier, term)).items():
                power = plus(exponent, exponent2)
                if not killed(power):
                    out[power, standard] += sign * coefficient * value
                    maximum_parameter_degree = max(maximum_parameter_degree, sum(power))
    assert not any(out.values()), (first, second, out)
assert maximum_parameter_degree == 2

# All new equations vanish after the unchanged equations b*z_j=0.
path = set(range(z0, z18 + 1))
for z in path:
    assert not specialized.get(s.mon(s.b, z))
    assert all(s.mon(s.b, z) not in polynomial for _, polynomial in new)
assert all(path.intersection(m)
           for _, polynomial in new for terms in polynomial.values() for m in terms)

print("Endpoint q-obstruction has kernel span(r0,t0); only S0*Q is required.")
print("The full endpoint family over Q[R0,S0,T0,R18,S18,T18,Q]/(S0*Q) is exactly flat.")
print("All 6821 S-pairs pass with no parameter truncation; maximum encountered degree is 2.")
print("Its free four-parameter specialization has incompatible tangent weights and a constant b-chart.")

# Exhaust every possible higher tail in the R,T,S,Q character cone by solving
# the four independent character equations, rather than sampling degrees.
cone_slots = {}
for weight, choices in s.groups.items():
    total_zero_endpoint = -weight[1] - weight[3]
    nq = Fraction(total_zero_endpoint - weight[2], 16)
    nsigma = weight[3] + nq
    nr = -weight[4] - total_zero_endpoint - nsigma - nq
    nt = total_zero_endpoint - nr
    exponent = (nr, nt, nsigma, nq)
    if any(value < 0 or Fraction(value).denominator != 1 for value in exponent):
        continue
    exponent = tuple(int(value) for value in exponent)
    if sum(exponent) >= 2:
        cone_slots[exponent] = (weight, len(choices))
assert {e: count for e, (weight, count) in cone_slots.items()} == {
    (0, 0, 1, 1): 6,
    (0, 0, 2, 0): 1,
    (0, 1, 0, 1): 33,
    (0, 1, 1, 0): 1,
    (0, 2, 0, 0): 1,
    (1, 0, 0, 1): 6,
    (1, 0, 1, 0): 1,
}
assert all(sum(exponent) == 2 for exponent in cone_slots)
# The RQ and TQ full ranks were already checked above. The SQ rank comes from
# this batch's opposite-endpoint calculation. Each remaining one-slot system
# is visibly nonzero, so has zero kernel; no support scan is repeated.
for exponent, (weight, count) in cone_slots.items():
    if exponent in {(1, 0, 0, 1), (0, 1, 0, 1)}:
        continue
    if count == 1:
        g, m = s.groups[weight][0]
        assert s.remainders({1: {g: {m: Fraction(1)}}}, 1)
    else:
        assert exponent == (0, 0, 1, 1) and count == 6
        _, compatibility = s.rowsfor(weight)
        assert len(s.base.row_reduce(list(compatibility.values()), count)[0]) == count
print("The four-generator cone has 49 higher slots, all quadratic, with zero companion freedom.")
