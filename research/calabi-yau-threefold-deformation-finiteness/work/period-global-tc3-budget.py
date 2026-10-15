"""Exact new TC calculation for Batch 33; no earlier certificate is imported."""

import sympy as sp

n, x, y, z, t = sp.symbols("n x y z t", real=True)
X = sp.Symbol("X")
I = sp.eye(4)
J = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
T = sp.Matrix([[1, 0, 0, -2*n], [0, 1, -2*n, 0], [0, 0, 1, 0], [0, 1, -2*n, 1]])
v = sp.Matrix([x, y, z, t])
B = T * (I + v*v.T*J)
assert sp.expand((B-I).det() - 4*n**2*z**2) == 0
expected_char = (X-1)**2 * (X**2 - (2+y**2)*X + 1)
assert sp.expand(B.subs(z, 0).charpoly(X).as_expr() - expected_char) == 0

B = B.subs({y: 0, z: 0})
R = B-I
e1 = sp.Matrix([1, 0, 0, 0])
assert sp.simplify(R**3 - 4*n**2*(1-t**2)*e1*e1.T*J) == sp.zeros(4)
assert sp.simplify(R**4) == sp.zeros(4)
N = sp.expand(R - R**2/2 + R**3/3)
H = sp.Matrix([
    [t**2-1, n*(t**2+1)-t*x, 0],
    [n*(t**2+1)-t*x, sp.Rational(2, 3)*n**2*(t**2-1)-2*n*t*x+x**2, -2*n],
    [0, -2*n, 0],
])
SN = sp.zeros(4)
SN[1:4, 1:4] = H
assert sp.simplify(-J*N - SN) == sp.zeros(4)
assert sp.expand(H[1:3, 1:3].det() + 4*n**2) == 0
for sign in (-1, 1):
    assert R.subs(t, sign)**2 == sp.zeros(4)
    assert sp.simplify(H.subs(t, sign).det()) == 0

u0 = sp.Matrix([1, 0, 0, 0])
v0 = sp.Matrix([0, 1, 1, 0])
w0 = sp.Matrix([0, 0, 1, 2])
M = (I-u0*u0.T*J) * (I+v0*v0.T*J) * (I+w0*w0.T*J)
k0 = sp.Matrix([2, -1, 0, 2])
assert M == sp.Matrix([[5, 6, -1, -1], [-3, -3, 0, 1], [-4, -6, 1, 1], [-2, -4, 0, 1]])
assert sp.expand(M.charpoly(X).as_expr() - (X-1)**4) == 0
assert (M-I)**3 == -k0*k0.T*J
assert sp.gcd_list(list((M-I)**3)) == 1

print("TC identity, indefinite form, and signed-triple cubic-content-one example verified.")
