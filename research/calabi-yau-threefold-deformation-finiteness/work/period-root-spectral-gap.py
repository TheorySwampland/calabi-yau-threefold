"""Exact spectral witness excluding the actual mixed order-four CY root."""

import sympy as sp

x, z = sp.symbols("x z")
I = sp.eye(4)
J2 = sp.Matrix([[0, 1], [-1, 0]])
J = sp.diag(J2, J2)
Q = sp.diag(sp.Matrix([[1, 0], [-1, 1]]),
            sp.Matrix([[1, -1], [1, 0]]))
a = sp.Matrix([3, 0, 1, 0])
b = sp.Matrix([3, -1, 1, 0])


def transvection(v):
    return I + v * v.T * J


A, B = transvection(a), transvection(b)
P = (Q * A * B).inv()
N = Q * P**3
expected = sp.Matrix([
    [7, 9, 0, -3],
    [-11, -14, 0, 5],
    [0, 0, 0, -1],
    [-2, -3, 1, -2],
])
assert N == expected
polynomial = x**4 + 9*x**3 + 25*x**2 + 9*x + 1
assert N.charpoly(x).as_expr() == polynomial
assert sp.gcd(polynomial, sp.diff(polynomial, x)) == 1
assert sp.expand(x**2*((x + 1/x)**2 + 9*(x + 1/x) + 23)) == polynomial
assert 9**2 - 4*23 == -11

long_word = Q * A * B * Q * A * B * A * B
assert long_word == sp.Matrix([
    [40, 72, -3, 27],
    [-31, -56, 2, -21],
    [2, 3, -1, 1],
    [13, 24, 0, 8],
])
assert long_word == P * N.inv() * P.inv()

C = I.copy()
C[1, 0] = z / 3
assert C.T * J * C == J
assert C * Q == Q * C
assert C * a == sp.Matrix([3, z, 1, 0])
assert C * b == sp.Matrix([3, z - 1, 1, 0])
Pz = (Q * transvection(C*a) * transvection(C*b)).inv()
assert (Pz - C * P * C.inv()).applyfunc(sp.simplify) == sp.zeros(4)
assert (Q * Pz**3 - C * N * C.inv()).applyfunc(sp.simplify) == sp.zeros(4)

print("Short word Q P^3 and characteristic polynomial: passed")
print("Reciprocal discriminant -11 and simple spectrum: passed")
print("Long-word conjugacy and full parameter conjugation: passed")
