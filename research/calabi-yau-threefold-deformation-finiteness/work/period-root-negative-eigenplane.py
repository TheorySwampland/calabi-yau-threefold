"""Exact certificate for the new negative-eigenplane obstruction."""

import sympy as sp


J2 = sp.Matrix([[0, 1], [-1, 0]])
J = sp.diag(J2, J2)
I = sp.eye(4)
Q = sp.diag(sp.Matrix([[1, 0], [-1, 1]]), sp.Matrix([[1, -1], [1, 0]]))
x, z, y, h, u, v, k, ell = sp.symbols("x z y h u v k ell")
a = sp.Matrix([x, z, y, h])
b = sp.Matrix([u, v, k, ell])
V = a.row_join(b)
m = (a.T * J * b)[0]
C = sp.Matrix([[1, m], [0, 1]])
tau_a = I + a * a.T * J
tau_b = I + b * b.T * J

assert (Q * tau_a * tau_b + I - (Q + I + Q * V * C * V.T * J)).applyfunc(sp.expand) == sp.zeros(4)
K = (Q + I).inv() * Q
assert K == sp.diag(
    sp.Matrix([[sp.Rational(1, 2), 0], [-sp.Rational(1, 4), sp.Rational(1, 2)]]),
    sp.Matrix([[2, -1], [1, 1]]) / 3,
)
E = y * y - y * h + h * h
assert sp.expand((a.T * J * K * a)[0] + x * x / 4 - E / 3) == 0
assert J * (Q - I) * (Q + I).inv() == sp.diag(
    sp.Matrix([[-sp.Rational(1, 2), 0], [0, 0]]),
    sp.Matrix([[2, -1], [-1, 2]]) / 3,
)

norm_residue = {(yy * yy - yy * hh + hh * hh) % 9 for yy in range(9) for hh in range(9)}
assert 6 not in norm_residue
assert {residue for residue in norm_residue if residue % 3 == 0} == {0, 3}
print("PASS: rank-two update, rational quadratic form, Cayley form, and modulo-nine obstruction")
