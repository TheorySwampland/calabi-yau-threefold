"""New exact identities for the zero-outer root and null branch target."""

from functools import reduce
from itertools import combinations, product
from math import gcd

import sympy as s

I = s.eye(4)
J2 = s.Matrix([[0, 1], [-1, 0]])
J = s.diag(J2, J2)
p, r, w, d = [I[:, i] for i in range(4)]


def tau(v):
    return I + v * v.T * J


Q = s.diag(s.Matrix([[1, 0], [-1, 1]]), s.Matrix([[1, -1], [1, 0]]))
z, y, h = s.symbols("z y h")
a = z * r + y * w + h * d
assert s.expand(s.trace(Q * tau(a))) == 3 + y**2 - y * h + h**2
assert s.simplify((Q * tau(z * r + w) - I)**3 + z**2 * r * p.T) == s.zeros(4)
units = {(yy, hh) for yy, hh in product(range(-1, 2), repeat=2) if yy**2 - yy * hh + hh**2 == 1}
orbit = {tuple((Q**i * w)[2:4, 0]) for i in range(6)}
assert units == orbit and len(units) == 6
P = tau(d) * tau(r).inv()
assert Q * tau(w) * P == I
assert P == I + d * d.T * J - r * r.T * J
assert (P - I)**2 == s.zeros(4) and (P - I).rank() == 2

k = r + d
f = p - w
vectors = [3 * f + 2 * k, -d, 3 * f - d, 6 * f - d - k]
B = s.Matrix.hstack(*vectors)
assert B.rank() == 3 and k.T * J * B == s.zeros(1, 4)
node = I
for v in vectors:
    assert reduce(gcd, map(abs, map(int, v))) == 1
    xx, zz, yy, hh = map(int, v)
    assert xx % 3 == 0
    assert (xx * zz + yy * hh + zz + yy + hh) % 2 == 1
    node = node * tau(v)
assert node == P
full = s.Matrix.hstack(w, *vectors)
minor_gcd = reduce(gcd, (abs(int(full[:, cols].det())) for cols in combinations(range(5), 4)))
assert minor_gcd == 3
child = tau(vectors[1]) * tau(vectors[2]) * tau(vectors[3])
assert (child - I).rank() == 3
assert (child - I)**4 == s.zeros(4)
assert (child - I)**3 == 9 * k * k.T * J
print("PASS: unique residual root, integral null factorization, lattice span, and MUM child.")
