"""Batch 34 exact certificate for the positive two-conifold MUM classification."""

import sympy as sp


n = sp.Symbol("n", positive=True)
x, y, z, t, p, q, s = sp.symbols("x y z t p q s", real=True)
I4 = sp.eye(4)
J = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
e1 = sp.Matrix([1, 0, 0, 0])
T = sp.Matrix([[1, 0, 0, -2*n], [0, 1, -2*n, 0], [0, 0, 1, 0], [0, 1, -2*n, 1]])


def tau4(vector):
    return I4 + vector * vector.T * J


v_general = sp.Matrix([x, y, z, t])
assert sp.expand((T*tau4(v_general)-I4).det() - 4*n**2*z**2) == 0
assert (T-I4)**3 == 4*n**2*e1*e1.T*J

J2 = sp.Matrix([[0, 1], [-1, 0]])
I2 = sp.eye(2)


def tau2(vector):
    return I2 + vector * vector.T * J2


d2 = sp.Matrix([0, 1])
v2 = sp.Matrix([y, t])
w2 = sp.Matrix([q, s])
Q = (I2-d2*d2.T*J2) * tau2(v2) * tau2(w2)
m = y*s-t*q
f = y**2+q**2-m**2+m*y*q
assert sp.expand(sp.trace(Q)-2-f) == 0
assert sp.expand(Q[0, 1]-m**2-f) == 0
assert Q.subs({y: 0, q: 0}) == sp.Matrix([[1, 0], [1-t**2-s**2, 1]])

v = sp.Matrix([x, 0, 0, t])
w = sp.Matrix([p, 0, 0, s])
A, H, C = x**2+p**2, x*t+p*s, t**2+s**2
B = T*tau4(v)*tau4(w)
expected = sp.Matrix([
    [1, 2*n*C-H, A-2*n*H, -2*n],
    [0, 1, -2*n, 0],
    [0, 0, 1, 0],
    [0, 1-C, H-2*n, 1],
])
assert sp.simplify(B-expected) == sp.zeros(4)
R = B-I4
assert sp.simplify(R**4) == sp.zeros(4)
assert sp.simplify(R**3-4*n**2*(1-C)*e1*e1.T*J) == sp.zeros(4)
assert B.subs({x: 1, p: 1, t: 0, s: 0}) == T*tau4(e1)**2

print("Determinant sandwich input, negative quotient identity, and cubic-content formula verified.")
