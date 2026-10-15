"""Batch 36: a q-compatible C4 factorization with fixed opposite MUM content."""
import sympy as sp

n = sp.symbols("n", integer=True, positive=True)
k = 2 * n
I4 = sp.eye(4)
J = sp.Matrix([[0, 0, 0, 1], [0, 0, 1, 0],
               [0, -1, 0, 0], [-1, 0, 0, 0]])
e1 = sp.Matrix([1, 0, 0, 0])
Nk = e1 * e1.T * J


def clean(matrix):
    return matrix.applyfunc(sp.expand)


def same(left, right):
    assert clean(left - right) == sp.zeros(*left.shape)


def U(a, p, q, z):
    return sp.Matrix([[1, -a * p - q, p, z],
                      [0, 1, 0, p],
                      [0, -a, 1, q],
                      [0, 0, 0, 1]])


def tau(vector):
    return I4 + vector * vector.T * J


vectors = [
    sp.Matrix([0, 0, 1, 0]),
    sp.Matrix([-3, 1, 18, 0]),
    sp.Matrix([-1, 1, 15, 0]),
    sp.Matrix([k - 1, 1, 12, 0]),
]
# Each vector has a coordinate equal to one, so every factor is primitive.
assert all(1 in vector for vector in vectors)
coordinates = sp.symbols("x1 x2 x3 x4")
x = sp.Matrix(coordinates)


def quadratic(vector):
    a, b, c, d = vector
    return a * d + b * c + a + d + c


def even_polynomial(expression):
    # A quadratic refinement is a function over F2, so x**2 = x.
    residues = {}
    for exponents, coefficient in sp.Poly(sp.expand(expression), n, *coordinates).terms():
        monomial = tuple(min(exponent, 1) for exponent in exponents)
        residues[monomial] = (residues.get(monomial, 0) + int(coefficient)) % 2
    assert not any(residues.values())


B4 = I4
for vector in vectors:
    factor = tau(vector)
    same(factor.T * J * factor, J)
    same((factor - I4) ** 2, sp.zeros(4))
    even_polynomial(quadratic(vector) - 1)
    even_polynomial(quadratic(factor * x) - quadratic(x))
    B4 = clean(B4 * factor)

expected4 = U(-8, k - 2, 20 * k - 34, k**2 - 8 * k + 8)
same(B4, expected4)
assert B4.charpoly().all_coeffs() == [1, -4, 6, -4, 1]
same((B4 - I4) ** 3, 8 * (k - 2) ** 2 * Nk)
same((B4 - I4) ** 4, sp.zeros(4))

T_inverse = U(1, k, 0, 0)
T = T_inverse.inv()
same((T - I4) ** 3, k**2 * Nk)
even_polynomial(quadratic(T * x) - quadratic(x))

q5 = -11 * k + 16
z5 = -12 * k**2 + 24 * k - 8
B5 = U(9, 2, q5, z5)
same(T * B5 * B4, I4)
same((B5 - I4) ** 3, -36 * Nk)
same((B5.inv() - I4) ** 3, 36 * Nk)
assert B5.charpoly().all_coeffs() == [1, -4, 6, -4, 1]
even_polynomial(quadratic(B5 * x) - quadratic(x))

G = U(-11 * n + 8, 0, -12 * n**2 + 12 * n - 2, 0)
same(G.T * J * G, J)
same(G * B5 * G.inv(), U(9, 2, 0, 0))

# The quotient on e1-perp/e1 is independent of n.
quotient = B4.extract([1, 2], [1, 2])
assert quotient == sp.Matrix([[1, 0], [8, 1]])
J2 = sp.Matrix([[0, 1], [-1, 0]])
product2 = sp.eye(2)
for vector in vectors:
    projected = vector.extract([1, 2], [0])
    product2 *= sp.eye(2) + projected * projected.T * J2
same(product2, quotient)

# The integral vanishing span has index exactly two in e1-perp:
# one 3x3 minor is -2 and all such minors are even.
V = sp.Matrix.hstack(*vectors)
minors = []
for omitted in range(4):
    columns = [index for index in range(4) if index != omitted]
    minor = sp.expand(V.extract([0, 1, 2], columns).det())
    even_polynomial(minor)
    minors.append(minor)
assert -2 in minors or 2 in minors

print("PASS: four primitive q=1 factors, exact central relation, positive C4 MUM")
print("PASS: opposite MUM cubic content 36 and explicit fixed integral conjugate")
print("PASS: quotient width 8 and vanishing-lattice index 2")
