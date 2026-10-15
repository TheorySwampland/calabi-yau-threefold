"""Batch 35 signed rank-one insertion and cubic-content calculation."""

import sympy as sp


def assert_zero(matrix):
    assert all(sp.expand(entry) == 0 for entry in matrix)


n, c = sp.symbols("n c", nonzero=True, real=True)
x, y, z, t = sp.symbols("x y z t", real=True)
J = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1],
               [-1, 0, 0, 0], [0, -1, 0, 0]])
I = sp.eye(4)
T = sp.Matrix([[1, 0, 0, -2*n], [0, 1, -2*n, 0],
               [0, 0, 1, 0], [0, 1, -2*n, 1]])
v = sp.Matrix([x, y, z, t])
Nv = v*v.T*J
C = I+c*Nv
P = T*C
assert_zero(C.T*J*C-J)
assert_zero(Nv*Nv)
assert sp.factor((P-I).det()-4*c*n**2*z**2) == 0
print("PASS: signed insertion determinant is 4 c n^2 z^2")

Pz = P.subs(z, 0)
assert sp.expand(sp.trace(Pz)-4-c*y**2) == 0
print("PASS: unipotent trace forces y=0 after z=0")

P0 = P.subs({y: 0, z: 0})
e1 = sp.Matrix([1, 0, 0, 0])
assert_zero((P0-I)**4)
assert_zero((P0-I)**3-4*n**2*(1-c*t**2)*(e1*e1.T*J))
assert sp.factor(P0.charpoly().as_expr()) == (sp.Symbol("lambda")-1)**4
print("PASS: cubic coefficient is exactly 4 n^2 (1-c t^2)")

C0 = C.subs({y: 0, z: 0})
assert_zero(C0*P0*(I-c*Nv.subs({y: 0, z: 0}))-C0*T)
assert_zero((T-I)**3-4*n**2*(e1*e1.T*J))
print("PASS: reversed product is integrally conjugate; finite case keeps content 4 n^2")
