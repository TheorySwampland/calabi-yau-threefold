"""Exact identities for the double four-conifold bridge exclusion.

This checks the new two-dimensional identities, the canonical quotient of the
original MUM matrix, and the cubic/quotient sign reversal. It does not classify
degenerations or replace the invariant-subspace argument in the companion note.
"""

import sympy as sp


def zero(matrix):
    return all(sp.expand(entry) == 0 for entry in matrix)


def transvection(vector, form):
    return sp.eye(vector.rows) + vector * vector.T * form


J2 = sp.Matrix([[0, 1], [-1, 0]])
J4 = sp.Matrix(
    [[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]]
)
S4 = -J4
I2 = sp.eye(2)
I4 = sp.eye(4)

# The three-positive-factor trace and primitive-form identities.
u1, u2, v1, v2, w1, w2 = sp.symbols("u1 u2 v1 v2 w1 w2", real=True)
u = sp.Matrix([u1, u2])
v = sp.Matrix([v1, v2])
w = sp.Matrix([w1, w2])
a = (u.T * J2 * v)[0]
b = (u.T * J2 * w)[0]
c = (v.T * J2 * w)[0]
A = transvection(u, J2) * transvection(v, J2) * transvection(w, J2)
assert sp.expand(sp.trace(A) - (2 - a**2 - b**2 - c**2 - a * b * c)) == 0
primitive_at_u = (-u.T * J2 * (A - I2) * u)[0]
assert sp.expand(primitive_at_u - (a**2 + b**2 + a * b * c)) == 0
assert sp.expand(primitive_at_u + c**2 + sp.trace(A) - 2) == 0

# Two nonzero rank-one nilpotents in dimension two share their kernel
# whenever the product of their exponentials has trace two.
k1, k2 = sp.symbols("k1 k2", real=True)
N1 = k1 * u * u.T * J2
N2 = k2 * v * v.T * J2
assert zero(N1**2)
assert zero(N2**2)
assert sp.expand(sp.trace((I2 + N1) * (I2 + N2)) - (2 - k1 * k2 * a**2)) == 0

# Original positive MUM and its canonical invariant flag.
n = sp.symbols("n", integer=True, positive=True)
T = sp.Matrix(
    [[1, 0, 0, -2 * n], [0, 1, -2 * n, 0], [0, 0, 1, 0],
     [0, 1, -2 * n, 1]]
)
e1, e2, f1, f2 = [I4[:, index] for index in range(4)]
D = T - I4
assert zero(T.T * J4 * T - J4)
assert zero(D**4)
assert zero(D**3 - 4 * n**2 * e1 * e1.T * J4)
assert D.rank() == 3
assert (D**2).rank() == 2
assert (D**3).rank() == 1

P = sp.Matrix.hstack(e1, f2)
T_on_P = sp.Matrix([[1, -2 * n], [0, 1]])
assert zero(D**2 * P)
assert zero(T * P - P * T_on_P)

# Quotient e1-perp / e1 in the integral symplectic basis (e2, f2).
quotient_lift = sp.Matrix.hstack(e2, f2)
quotient_rows = [1, 3]
T_bar = (T * quotient_lift).extract(quotient_rows, [0, 1])
f = sp.Matrix([0, 1])
tau_f = transvection(f, J2)
assert zero(T_bar - tau_f.inv())

# Cubic/quotient sign reversal, checked on the exact original regular logarithm.
N = D - D**2 / 2 + D**3 / 3
assert zero(N.T * S4 + S4 * N)
assert zero(N**3 - D**3)
assert zero(N.T * S4 * N**2 + S4 * N**3)
assert (f1.T * S4 * N**3 * f1)[0] == 4 * n**2

negative_MUM = -N
negative_quotient = (negative_MUM * quotient_lift).extract(quotient_rows, [0, 1])
assert zero(negative_quotient - f * f.T * J2)
x = negative_MUM * f1
x_bar = x.extract(quotient_rows, [0])
assert sp.expand((f1.T * S4 * negative_MUM**3 * f1)[0] + 4 * n**2) == 0
assert sp.expand((-x_bar.T * J2 * negative_quotient * x_bar)[0] - 4 * n**2) == 0

print("PASS: three-positive trace/form identities; two-factor kernel criterion;")
print("      canonical MUM flag; negative unit quotient; cubic/quotient sign reversal.")
