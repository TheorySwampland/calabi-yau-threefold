"""New exact algebra for the four-conifold double-pole model."""

import sympy as s

J2 = s.Matrix([[0, 1], [-1, 0]])
J = s.zeros(4)
J[0, 3], J[3, 0] = 1, -1
J[1:3, 1:3] = J2
vectors = [
    s.Matrix(v)
    for v in [(0, 1, 0, 0), (-3, 5, -3, 0), (-2, 4, -3, 0), (-1, 3, -3, 0)]
]
factors = [s.eye(4) + v * v.T * J for v in vectors]
P = s.eye(4)
for M in factors:
    P *= M
expected = s.Matrix([[1, 0, 1, -1], [0, 1, 0, 1], [0, 0, 1, 0], [0, 0, 0, 1]])
assert P == expected
assert (P - s.eye(4)) ** 2 == s.zeros(4)
assert (P - s.eye(4)).rank() == 2
B = P.inv()
assert B[1:3, 1:3] == s.eye(2)
assert B[1:3, 3] == s.Matrix([-1, 0])
assert B[0, 3] == 1

# At an ordinary elliptic point, eta=(tau(s),1).
a, tau0, tau1, x, y = s.symbols("a tau0 tau1 x y")
eta0 = s.Matrix([tau0, 1])
eta1 = s.Matrix([tau1, 0])
residue_matrix = s.Matrix.hstack(eta0, eta1)
assert residue_matrix.det() == -tau1
c_minus1 = y
c_minus2 = (x - y * tau0) / tau1
assert s.simplify(c_minus1 * eta0 + c_minus2 * eta1) == s.Matrix([x, y])

# The independent generator of F^2 remains valid when dxi vanishes.
z, R, q1, q2, h1, h2 = s.symbols("z R q1 q2 h1 h2")
xi = s.Matrix([q1, q2])
eta = s.Matrix([h1, h2])
Omega = s.Matrix([z - s.I * R, q1, q2, 1])
V = s.Matrix([(xi.T * J2 * eta)[0], h1, h2, 0])
assert (Omega.T * J * V)[0] == 0

# Principal part of the contact differential has no order-three pole:
# omega(u/s, -u/s^2) is identically zero.
u1, u2, v1, v2, w1, w2, q = s.symbols("u1 u2 v1 v2 w1 w2 q")
u = s.Matrix([u1, u2])
v = s.Matrix([v1, v2])
w = s.Matrix([w1, w2])
xi_principal = u / q + v * s.log(q) + w
contact = s.expand((xi_principal.T * J2 * xi_principal.diff(q))[0])
omega_uv = (u.T * J2 * v)[0]
omega_uw = (u.T * J2 * w)[0]
omega_wv = (w.T * J2 * v)[0]
expected_contact = (omega_uv * (1 + s.log(q)) + omega_uw) / q**2 + omega_wv / q
assert s.expand(contact - expected_contact) == 0

print("PASS: actual four-branch product, real affine boundary, double-pole residue, contact flag, and pole order.")
