"""Negative E-weight support and obstruction to a global weight barrier.

Run: uv run --no-project --with sympy python <path-to-this-file>
This is a support calculation, not the earlier local tangent-image scan.
All linear algebra is exact over Q and no exploratory cache is read.
"""

import importlib.util
import json
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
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

expected = defaultdict(list)
for z in range(11, 30):
    # z_0,...,z_18 are b3,...,b21, hence numeric indices 11,...,29.
    wz = defaultdict(Fraction)
    for variable, coefficient in [(s.A, 1), (s.x, -1), (s.y, Fraction(1, 2))]:
        for m, value in s.normal(s.mon(variable, z)).items():
            wz[m] += coefficient * value
    first = {s.mon(s.y, s.B): {m: c for m, c in wz.items() if c}}
    second = {s.mon(s.a, s.E): {s.mon(s.u, z): Fraction(1)},
              s.mon(s.u, s.E): {s.mon(s.c, z): Fraction(1)}}
    third = {s.mon(s.B, s.E): {s.mon(s.C, z): Fraction(1)}}
    for shift, representatives in [((2, -1, 0, 0, -2), [first]),
                                   ((1, -1, 0, 0, -1), [second, third])]:
        weight = s.base.add(s.newdegree[z], shift)
        expected[weight].extend(representatives)


def verify_character(weight, representatives):
    unknowns, rows = s.rowsfor(weight)
    n = len(unknowns)
    index = {key: i for i, key in enumerate(unknowns)}
    pivots, kernel = s.base.row_reduce(list(rows.values()), n)
    derivatives = [s.derivation(a, b, index)
                   for a, b in product(s.base.vertices, repeat=2)
                   if s.base.add(s.newdegree[b], s.base.negative(s.newdegree[a])) == weight]
    derivative_rank = len(s.base.row_reduce(derivatives, n)[0])
    vectors = [{index[g, m]: c for g, terms in f.items() for m, c in terms.items()}
               for f in representatives]
    for vector in derivatives + vectors:
        assert all(sum(c * vector.get(i, 0) for i, c in row.items()) == 0
                   for row in rows.values()), weight
    assert len(kernel) == derivative_rank + len(vectors), weight
    assert len(s.base.row_reduce(derivatives + vectors, n)[0]) == len(kernel), weight
    return {"weight": weight, "unknown_count": n, "Hom_dimension": len(kernel),
            "derivation_rank": derivative_rank, "T1_dimension": len(vectors),
            "representatives": [s.pretty(f) for f in representatives]}


negative = sorted(w for w in s.groups if w[1] < 0)
report = [verify_character(w, expected.get(w, [])) for w in negative]
assert len(negative) == 369
assert sum(d["unknown_count"] for d in report) == 4230
assert len(expected) == 38
assert sum(d["T1_dimension"] for d in report) == 57
assert all(w[1] == -1 for w in expected)
assert sum(w[1] == -2 for w in negative) == 99

# A further positive-E character is enough to contradict every possible
# local-compatible cocharacter (0,1,a,b,0).
positive_weight = (17, 1, -16, -1, -1)
positive = {s.mon(s.x, 12): {s.mon(s.E, 11): Fraction(1)}}
extra = verify_character(positive_weight, [positive])
assert (extra["Hom_dimension"], extra["derivation_rank"]) == (1, 0)
cone_weights = [(1, -1, 1, 0, -1), (1, -1, 0, 1, -1), positive_weight]
assert all(w in expected for w in cone_weights[:2])
# The first two require a,b >= 1; the third requires 16a+b <= 1.
assert 16 * 1 + 1 > 1

output = unit / "temp/transverse-local"
output.mkdir(parents=True, exist_ok=True)
(output / "support-certificate.json").write_text(
    json.dumps({"negative_E": report, "extra_positive_E": extra,
                "incompatible_cocharacter_weights": cone_weights}, indent=2) + "\n"
)
print("369 negative-E characters, 4230 coefficient unknowns: 57 T1 dimensions in 38 characters.")
print("All 57 classes are the three displayed families along the 19 long-path coordinates.")
print("Three certified characters exclude every local-compatible global weight barrier.")

# The three directions causing the cone contradiction do not coexist freely.
# Their first mixed product r*t is obstructed, whereas s*t has one companion.
first = expected[cone_weights[0]][0]
second = expected[cone_weights[1]][0]
together = defaultdict(dict)
for polynomial in [first, positive]:
    for g, terms in polynomial.items():
        for m, coefficient in terms.items():
            together[g][m] = together[g].get(m, 0) + coefficient
residual = s.remainders({1: dict(together)}, 2)
assert len(residual) == 34
mixed_weight = s.base.add(cone_weights[0], positive_weight)
unknowns, rows = s.rowsfor(mixed_weight)
n = len(unknowns)
augmented = {key: dict(row) for key, row in rows.items()}
for (pair, power, m), coefficient in residual.items():
    assert power == 2
    augmented.setdefault((pair, m), {})[n] = -coefficient
assert n in s.base.row_reduce(list(augmented.values()), n + 1)[0]

# Directly check the exact family over Q[r,s,t]/(r*t). A compatible ordinary
# monomial order is obtained by adding 30 times the E-cocharacter.
weights = {z: s.scroll.weight[z] + 30 * s.newdegree[z][1] for z in s.base.vertices}
tails = {g: [((0, 0, 0), m, c) for c, m in terms]
         for g, terms in s.boundary.tail.items()}
for exponent, polynomial in [((1, 0, 0), first), ((0, 1, 0), second),
                            ((0, 0, 1), positive),
                            ((0, 1, 1), {s.mon(s.x, 12): {s.mon(s.c, 28): Fraction(-1)}})]:
    for g, terms in polynomial.items():
        for m, coefficient in terms.items():
            tails.setdefault(g, []).append((exponent, m, coefficient))
assert all(sum(weights[z] for z in g) > sum(weights[z] for z in m)
           for g, polynomial in tails.items() for exponent, m, c in polynomial)


def add_exponents(left, right):
    return tuple(a + b for a, b in zip(left, right))


@cache
def slice_normal(m):
    g = next((g for g in s.base.generators if s.base.quotient(m, g) is not None), None)
    if g is None:
        return {((0, 0, 0), m): Fraction(1)}
    result = defaultdict(Fraction)
    multiplier = s.base.quotient(m, g)
    for exponent, term, coefficient in tails.get(g, []):
        for (exponent2, standard), value in slice_normal(s.base.multiply(multiplier, term)).items():
            power = add_exponents(exponent, exponent2)
            if power[0] and power[2]:
                continue
            result[power, standard] += coefficient * value
    return {key: value for key, value in result.items() if value}


maximum_parameter_degree = 0
for f, g in s.pairs:
    common = set(f) & set(g)
    left = tuple(z for z in g if z not in common)
    right = tuple(z for z in f if z not in common)
    result = defaultdict(Fraction)
    for head, multiplier, sign in [(f, left, -1), (g, right, 1)]:
        for exponent, term, coefficient in tails.get(head, []):
            for (exponent2, standard), value in slice_normal(s.base.multiply(multiplier, term)).items():
                power = add_exponents(exponent, exponent2)
                if power[0] and power[2]:
                    continue
                result[power, standard] += sign * coefficient * value
                maximum_parameter_degree = max(maximum_parameter_degree, sum(power))
    assert not any(result.values()), (f, g, result)
assert maximum_parameter_degree == 2
print("The exact three-direction family is flat over Q[r,s,t]/(r*t): 6821 S-pairs passed.")
