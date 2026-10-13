"""Exact identities for integral node frames modulo branch marking."""

import itertools

import sympy as s


I = s.eye(4)
J = s.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
e1, e2, f1, f2 = [I[:, i] for i in range(4)]


def tau(v):
    return I + v * v.T * J


def symplectic(g):
    assert s.simplify(g.T * J * g - J) == s.zeros(4)


R = s.Matrix([[1, 0], [-1, 1]])
F = s.Matrix([[1, -1], [1, 0]])
assert F**6 == s.eye(2)
elliptic = {
    tuple(s.Matrix([[c, d], [-d, c + d]]))
    for c, d in itertools.product(range(-1, 2), repeat=2)
    if c * c + c * d + d * d == 1
}
assert elliptic == {tuple(F**j) for j in range(6)}
representatives = [s.diag(eps * s.eye(2), F**j) for eps in (-1, 1) for j in range(6)]
assert len({tuple(g) for g in representatives}) == 12
x, y, c, d = s.symbols("x y c d")
XR = s.Matrix([[x, 0], [y, x]])
XF = s.Matrix([[c, d], [-d, c + d]])
assert XR * R == R * XR
assert XF * F == F * XF
assert XR.det() == x**2
assert XF.det() == c**2 + c * d + d**2

# A regular-unipotent positive triple. The text proves the general statement.
u = e1
v = e2 + 3 * f1
w = e2 - 3 * f1 + 3 * f2
P = tau(u) * tau(v) * tau(w)
A = P - I
assert A.rank() == 3 and A**4 == s.zeros(4) and A**3 != s.zeros(4)
N = A - A**2 / 2 + A**3 / 3
assert N**3 * s.Matrix.hstack(u, v, w) == s.zeros(4, 3)
a, b = s.symbols("a b")
G = I + a * N + a**2 * N**2 / 2 + (b + a**3 / 6) * N**3
symplectic(G)
assert s.simplify(G * P - P * G) == s.zeros(4)
cubic = I + b * N**3
for z in (u, v, w):
    assert cubic * z == z
    assert s.simplify(cubic * tau(z) - tau(z) * cubic) == s.zeros(4)

# The negative-one case has canonical pairings (2, 2, -2).
u = e1
v = e2 + 2 * f1
w = e2 - 2 * f1 + 2 * f2
assert (u.T * J * v)[0] == (v.T * J * w)[0] == 2
assert (u.T * J * w)[0] == -2
P = tau(u) * tau(v) * tau(w)
h = u + v + w
f = u - h
g = v + h
B = s.Matrix.hstack(f, g)
C = s.Matrix.vstack(-g.T * J / 2, f.T * J / 2)
projection = B * C
assert C * B == s.eye(2)
assert projection == (P - I)**2 / 4
assert P * f == -f and P * g == -g and P * h == h
assert P**2 == I + 2 * h * h.T * J
assert P == -projection + tau(h) * (I - projection)
M1 = s.Matrix([[0, 1], [-1, 2]])
M2 = s.Matrix([[1, 1], [0, 1]])
S = s.Matrix([[0, -1], [1, 0]])
assert M1 * M2**2 == S.inv()
assert M1 * M2 * M1 == M2 * M1 * M2
G1 = I - projection + B * M1 * C
G2 = I - projection + B * M2 * C
for lift in (G1, G2):
    symplectic(lift)
    assert lift * P == P * lift
    assert lift * h == h
assert G1 * u == -v
assert G1 * v == u + 2 * v
assert G1 * w == w
assert G2 * u == u
assert G2 * v == -w
assert G2 * w == v + 2 * w
assert tau(v).inv() * u == u + 2 * v
assert tau(w).inv() * v == v + 2 * w
print("PASS: mixed-node centralizer, MUM branch automorphism, and negative-one branch braid.")
