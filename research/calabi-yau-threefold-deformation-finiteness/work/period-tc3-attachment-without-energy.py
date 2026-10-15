"""Batch 35: new algebra used by the energy-independent TC3 attachment lemma."""
import sympy as sp

I2 = sp.eye(2)
J2 = sp.Matrix([[0, 1], [-1, 0]])
S2 = -J2
K = sp.Matrix([[0, 1], [-1, 1]])
F = K.inv()
zeta_inverse = (1 - sp.I * sp.sqrt(3)) / 2
z = sp.Matrix([1, zeta_inverse])


def zero_matrix(matrix):
    assert all(sp.simplify(entry) == 0 for entry in matrix)


zero_matrix(K * z - zeta_inverse * z)
zero_matrix(F * z - sp.conjugate(zeta_inverse) * z)
assert sp.simplify(sp.I * (z.T * S2 * sp.conjugate(z))[0]) == sp.sqrt(3)

p, q = sp.symbols("p q", real=True)
v = sp.Matrix([p, q])
C = I2 + v * v.T * J2
assert sp.expand(C.det()) == 1
assert sp.trace(C) == 2
zero_matrix((C - I2) ** 2)
negative_inverse = -C.inv()
assert sp.simplify(sp.trace(negative_inverse)) == -2
zero_matrix(C * negative_inverse + I2)

# On the (B, C) component, B = -I forces the other node to have
# eigenvalue -1 twice, even when C becomes the identity.
other_node = (-C).inv()
assert other_node.charpoly().all_coeffs() == [1, 2, 1]
full_other_node = sp.diag(I2, other_node)
assert full_other_node.charpoly().all_coeffs() == [1, 0, -2, 0, 1]

# A regular Higgs block has no nontrivial reducing idempotent.
N = sp.zeros(4)
for index in range(3):
    N[index, index + 1] = 1
a, b, c, d = sp.symbols("a b c d")
E = a * sp.eye(4) + b * N + c * N**2 + d * N**3
defect = E**2 - E
coefficients = [defect[0, index] for index in range(4)]
expected = [
    a**2 - a,
    (2 * a - 1) * b,
    (2 * a - 1) * c + b**2,
    (2 * a - 1) * d + 2 * b * c,
]
assert all(sp.expand(actual - desired) == 0 for actual, desired in zip(coefficients, expected))
solutions = sp.solve(coefficients, (a, b, c, d), dict=True)
assert solutions == [
    {a: 0, b: 0, c: 0, d: 0},
    {a: 1, b: 0, c: 0, d: 0},
]
print("PASS: signed finite weight, scalar-negative obstruction, and Higgs idempotent exclusion")
