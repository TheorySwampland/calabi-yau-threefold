"""Exact alpha-character deformation slice of the integrated projective fiber.

Run: uv run --no-project --with sympy python <path-to-this-file>
Only one first-order character and its double occur. The finite E-grading
makes the seven branch tests exhaustive at every parameter order.
"""

import importlib.util
from collections import defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement, product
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

alpha = (-1, 1, 0, 0, 0)
first_rows = [[['a3*a6', 'a5*a6', '1'], ['a3*a5', 'a5*a5', '1']],
 [['a7*p', 'a6*b1', '1'],
  ['a7*b22', 'a6*q', '1'],
  ['a1*q', 'a6*b22', '1'],
  ['a1*a7', 'a6*b1', '1'],
  ['a1*a7', 'a6*b0', '-1'],
  ['a0*b0', 'a6*b0', '-1'],
  ['a0*a6', 'a6*a6', '-1'],
  ['a0*a5', 'a5*a6', '-1'],
  ['a0*a4', 'a5*a5', '-1'],
  ['a0*a3', 'a5*b1', '-1'],
  ['a0*a3', 'a5*b0', '1']],
 [['b2*b22', 'a5*b1', '1'],
  ['b1*b22', 'a6*b0', '-1'],
  ['b0*b2', 'a5*b1', '-1'],
  ['a7*b22', 'a6*q', '-1'],
  ['a1*q', 'a6*b0', '1'],
  ['a0*a3', 'a5*b1', '-1/2']]]

first = [s.decode(rows) for rows in first_rows]


def add(*polynomials):
    result = defaultdict(dict)
    for polynomial in polynomials:
        for head, terms in polynomial.items():
            for monomial, coefficient in terms.items():
                result[head][monomial] = result[head].get(monomial, 0) + coefficient
    return {head: {monomial: coefficient for monomial, coefficient in terms.items()
                   if coefficient}
            for head, terms in result.items() if any(terms.values())}


def scale(polynomial, coefficient):
    return {g: {m: coefficient * c for m, c in terms.items()}
            for g, terms in polynomial.items()}


# Verify the stated quotient basis within this one character.
unknowns, rows = s.rowsfor(alpha)
index = {key: i for i, key in enumerate(unknowns)}
n = len(unknowns)
pivots, kernel = s.base.row_reduce(list(rows.values()), n)
derivatives = [s.derivation(a, b, index)
               for a, b in product(s.base.vertices, repeat=2)
               if s.base.add(s.newdegree[b], s.base.negative(s.newdegree[a])) == alpha]
assert (n, len(kernel), len(s.base.row_reduce(derivatives, n)[0])) == (231, 13, 10)
first_vectors = [{index[g, m]: c for g, terms in f.items() for m, c in terms.items()}
                 for f in first]
assert len(s.base.row_reduce(derivatives + first_vectors, n)[0]) == 13
assert all(not s.remainders({1: f}, 1) for f in first)

# The doubled character has no homogeneous tangent freedom.
double = tuple(2 * v for v in alpha)
unknowns, rows = s.rowsfor(double)
n = len(unknowns)
assert n == 22
assert len(s.base.row_reduce(list(rows.values()), n)[0]) == n

# Project the six quadratic residuals modulo all doubled-character companions.
pairs = list(combinations_with_replacement(range(3), 2))


def residual(f):
    return {(i, m): c for (i, power, m), c in s.remainders({1: f}, 2).items()
            if power == 2}


pure = [residual(f) for f in first]
quadratic = []
for i, j in pairs:
    if i == j:
        quadratic.append(pure[i])
    else:
        together = residual(add(first[i], first[j]))
        keys = together.keys() | pure[i].keys() | pure[j].keys()
        quadratic.append({key: together.get(key, 0) - pure[i].get(key, 0) - pure[j].get(key, 0)
                          for key in keys
                          if together.get(key, 0) - pure[i].get(key, 0) - pure[j].get(key, 0)})
augmented = {key: dict(row) for key, row in rows.items()}
for j, remainder in enumerate(quadratic):
    for key, coefficient in remainder.items():
        augmented.setdefault(key, {})[n + j] = -coefficient
pivots, _ = s.base.row_reduce(list(augmented.values()), n + len(pairs))
obstructions = [{pairs[j - n]: c for j, c in row.items()}
                for i, row in sorted(pivots.items()) if i >= n]
assert obstructions == [{(0, 2): 1, (2, 2): 1}], obstructions

# Grading bounds every quadratic correction by parameter degree 2 and every
# cubic S-pair term by degree 3. Thus the following are all-order tests.
assert {z for z in s.base.vertices if s.newdegree[z][1]} == {s.B, s.C, s.E}
assert all(s.newdegree[z][1] in (0, 1) for z in s.base.vertices)
assert not s.groups.get(tuple(3 * v for v in alpha))
ac, ua = s.mon(s.a, s.c), s.mon(s.u, s.A)
ee, ce = s.mon(s.E, s.E), s.mon(s.C, s.E)


def second(a0, a1, a2):
    return {ac: {ee: Fraction(-a1 * a1)}, ua: {ce: Fraction(-a0 * a1)}}


# Four homogeneous cubic evaluations on each plane; the common axis is shared.
for coefficients in [(1, 0, 0), (0, 1, 0), (1, 1, 0), (1, -1, 0),
                     (-1, 0, 1), (-1, 1, 1), (-1, -1, 1)]:
    a0, a1, a2 = coefficients
    assert a2 * (a0 + a2) == 0
    linear = add(*(scale(f, c) for f, c in zip(first, coefficients)))
    assert not s.remainders({1: linear, 2: second(*coefficients)}, 3), coefficients

# The exact global equations needed for the constant local germ.
ca, cy = s.mon(s.c, s.A), s.mon(s.c, s.y)
for f in first + [second(0, 1, 0), second(1, 1, 0)]:
    left, right = f.get(ca, {}), f.get(cy, {})
    assert all(left.get(m, 0) + right.get(m, 0) / 2 == 0
               for m in left.keys() | right.keys())
    assert not f.get(s.mon(s.p, s.E))
    assert not f.get(s.mon(s.y, s.E))
assert first[0][s.mon(s.A, s.E)] == {ce: 1}
assert first[2][s.mon(s.v, s.x)] == {s.mon(s.b, s.C): -1}
assert not any(f.get(s.mon(s.v, s.x)) for f in first[:2])

print("The exact normalized alpha base is eta2*(eta0+eta2)=0.")
print("Both parameter planes give flat global families at every order.")
print("The retained global identities give a formally constant local germ.")
