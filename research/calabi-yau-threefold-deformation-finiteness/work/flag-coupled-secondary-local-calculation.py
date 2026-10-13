"""The zero-character second-order global-to-local map at the integrated fiber.

Run: uv run --no-project --with sympy python <path-to-this-file>
The fixed representatives and companions below are retained from the exact
single-character solve and all six pair lifts. This script checks their
quadratic flatness certificates and the unchanged local CI relations.
It does not rerun the 343-character global tangent computation.
"""

import importlib.util
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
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

first_rows = [[['a3*a6', 'a5*b0', '1'], ['a3*a5', 'a4*b0', '1']],
 [['a3*a6', 'a5*b22', '1'], ['a3*a5', 'a4*b22', '1']],
 [['b0*b2', 'p*T', '1'],
  ['a7*p', 'b0*b1', '-1'],
  ['a7*b22', 'b0*q', '-1'],
  ['a3*T', 'b0*p', '-1'],
  ['a3*T', 'a1*b0', '1'],
  ['a3*q', 'b22*T', '1'],
  ['a3*q', 'b0*T', '-1'],
  ['a3*a7', 'b1*T', '-1'],
  ['a3*a7', 'a0*T', '1'],
  ['a2*T', 'b0*p', '2'],
  ['a2*T', 'a1*b0', '-2'],
  ['a2*q', 'b22*T', '-2'],
  ['a2*q', 'b0*T', '2'],
  ['a2*a7', 'b1*T', '2'],
  ['a2*a7', 'a0*T', '-2'],
  ['a1*q', 'b0*b22', '-1'],
  ['a1*b1', 'b0*p', '-1'],
  ['a1*a7', 'T*T', '-2'],
  ['a1*a7', 'b0*b1', '-1'],
  ['a1*a7', 'b0*b0', '1'],
  ['a0*b0', 'b0*b0', '1'],
  ['a0*a6', 'a6*b0', '1'],
  ['a0*a5', 'a5*b0', '1'],
  ['a0*a4', 'a4*b0', '1'],
  ['a0*a3', 'p*T', '-1'],
  ['a0*a3', 'b1*b2', '-1'],
  ['a0*a3', 'a3*b1', '1'],
  ['a0*a3', 'a3*b0', '1'],
  ['a0*a3', 'a1*T', '1'],
  ['a0*a2', 'p*T', '2'],
  ['a0*a2', 'a2*b0', '1'],
  ['a0*a2', 'a1*T', '-2']],
 [['b1*b22', 'b0*T', '1'],
  ['b0*b2', 'a0*p', '1'],
  ['a7*p', 'b1*T', '-1'],
  ['a3*T', 'a1*T', '1'],
  ['a3*q', 'T*T', '-1'],
  ['a3*q', 'b0*b22', '1/2'],
  ['a3*q', 'b0*b1', '-1'],
  ['a3*q', 'b0*b0', '1'],
  ['a3*q', 'a0*b22', '1'],
  ['a3*a7', 'b0*b1', '1/2'],
  ['a3*a7', 'b0*b0', '-1/4'],
  ['a3*a7', 'a0*b1', '-1'],
  ['a3*a7', 'a0*a0', '1'],
  ['a2*T', 'a1*T', '-2'],
  ['a2*q', 'T*T', '2'],
  ['a2*q', 'b0*b22', '-1'],
  ['a2*q', 'b0*b1', '2'],
  ['a2*q', 'b0*b0', '-2'],
  ['a2*q', 'a0*b22', '-2'],
  ['a2*a7', 'b0*b1', '-1'],
  ['a2*a7', 'b0*b0', '1/2'],
  ['a2*a7', 'a0*b1', '2'],
  ['a2*a7', 'a0*a0', '-2'],
  ['a1*q', 'b22*T', '-1'],
  ['a1*q', 'b0*T', '-1'],
  ['a1*a7', 'b0*T', '1/2'],
  ['a1*a7', 'a0*T', '-1'],
  ['a0*b0', 'b0*T', '1'],
  ['a0*a3', 'a0*p', '-1/2'],
  ['a0*a3', 'a0*a1', '1'],
  ['a0*a2', 'a0*p', '2'],
  ['a0*a2', 'a0*a1', '-2']]]

square_2_rows = [['a3*a7', 'b0*T', '-1'], ['a2*a7', 'b0*T', '2'], ['a1*a7', 'b0*b0', '-1'], ['a0*a3', 'p*T', '-1']]

square_3_rows = [['a3*q', 'b22*T', '-1'],
 ['a3*q', 'b0*T', '-1'],
 ['a3*a7', 'b0*T', '1/2'],
 ['a3*a7', 'a0*T', '-1'],
 ['a2*q', 'b22*T', '2'],
 ['a2*q', 'b0*T', '2'],
 ['a2*a7', 'b0*T', '-1'],
 ['a2*a7', 'a0*T', '2']]

mixed_23_rows = [['a0*a3', 'a0*p', '-1'],
 ['a1*a7', 'b0*T', '-1'],
 ['a2*a7', 'T*T', '4'],
 ['a2*a7', 'b0*b0', '-2'],
 ['a2*a7', 'b0*b1', '2'],
 ['a2*q', 'b0*b22', '2'],
 ['a3*a7', 'T*T', '-2'],
 ['a3*a7', 'b0*b0', '1'],
 ['a3*a7', 'b0*b1', '-1'],
 ['a3*q', 'b0*b22', '-1']]

first = [s.decode(rows) for rows in first_rows]
square = [{}, {}, s.decode(square_2_rows), s.decode(square_3_rows)]
mixed = s.decode(mixed_23_rows)


def add(*polynomials):
    result = defaultdict(dict)
    for polynomial in polynomials:
        for head, terms in polynomial.items():
            for monomial, coefficient in terms.items():
                result[head][monomial] = result[head].get(monomial, 0) + coefficient
    return {head: {monomial: coefficient for monomial, coefficient in terms.items()
                   if coefficient}
            for head, terms in result.items() if any(terms.values())}


def fixed_relations(polynomial, first_order=False):
    ca, cy = s.mon(s.c, s.A), s.mon(s.c, s.y)
    left, right = polynomial.get(ca, {}), polynomial.get(cy, {})
    assert all(left.get(m, 0) + right.get(m, 0) / 2 == 0
               for m in left.keys() | right.keys())
    assert not polynomial.get(s.mon(s.p, s.E), {})
    assert not polynomial.get(s.mon(s.y, s.E), {})
    gamma = polynomial.get(s.mon(s.v, s.x), {})
    if first_order:
        assert set(gamma) <= {s.mon(s.p, s.T), s.mon(s.p, s.u)}
    else:
        assert not gamma


# Each one-parameter test controls its square coefficient; the pair tests
# control every mixed coefficient by polarization. Consequently these are
# certificates for one family over Q[a,b,c,d]/(a,b,c,d)^3.
for i in range(4):
    assert not s.remainders({1: first[i], 2: square[i]}, 2), ("square", i)
    fixed_relations(first[i], first_order=True)
    fixed_relations(square[i])
for i, j in combinations(range(4), 2):
    cross = mixed if (i, j) == (2, 3) else {}
    assert not s.remainders({1: add(first[i], first[j]),
                            2: add(square[i], square[j], cross)}, 2), ("pair", i, j)
    fixed_relations(cross)

print("All four square and six mixed second-order lifts are flat.")
print("Every retained coefficient preserves the fixed local complete intersection.")
