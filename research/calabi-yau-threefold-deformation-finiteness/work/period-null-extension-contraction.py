"""Exact extension residue and contraction for the terminal null-branch triple."""

from functools import reduce

import sympy as sp


J2 = sp.Matrix([[0, 1], [-1, 0]])
J = sp.diag(J2, J2)
k = sp.Matrix([0, 1, 0, 1])
e = sp.Matrix([0, 0, 0, 1])
f = sp.Matrix([1, 0, -1, 0])
ell = sp.Matrix([-1, 0, 0, 0])
basis = sp.Matrix.hstack(k, e, f, ell)
omega = sp.Matrix([[0, 0, 0, 1], [0, 0, 1, 0], [0, -1, 0, 0], [-1, 0, 0, 0]])
assert basis.T * J * basis == omega
assert abs(basis.det()) == 1

v = [sp.Matrix([1, 0]), sp.Matrix([5, -3]), sp.Matrix([4, -3])]
actual_a = [0, -3, -2]
actual_vectors = [e, sp.Matrix([-3, -3, 3, 2]), sp.Matrix([-3, -2, 3, 2])]
assert v[0] - v[1] + v[2] == sp.zeros(2, 1)


def lift(a, vector):
    z = sp.Matrix([a, *vector, 0])
    return sp.eye(4) + z * z.T * omega


for ai, vi, original in zip(actual_a, v, actual_vectors):
    assert basis.inv() * original == sp.Matrix([ai, *vi, 0])
    assert basis.inv() * (sp.eye(4) + original * original.T * J) * basis == lift(ai, vi)

a0, a1, a2 = sp.symbols("a0 a1 a2", real=True)
parameters = [a0, a1, a2]
eta = a0 - a1 + a2
factors = [lift(ai, vi) for ai, vi in zip(parameters, v)]
for factor in factors:
    assert sp.simplify(factor.T * omega * factor - omega) == sp.zeros(4)

# The space of coboundaries is exactly the kernel of eta.
coboundaries = sp.Matrix.vstack(*(vi.T for vi in v))
eta_row = sp.Matrix([[1, -1, 1]])
assert coboundaries.rank() == 2
assert eta_row * coboundaries == sp.zeros(1, 2)
h = sp.Matrix([[a0, (5 * a0 - a1) / 3]])
assert [sp.simplify(ai - (h * vi)[0]) for ai, vi in zip(parameters, v)] == [0, 0, eta]

C = reduce(lambda left, right: left * right, factors, sp.eye(4))
D = sp.simplify(C.inv())
q = sp.Matrix([1, -1])
A = sp.eye(2) + 9 * q * q.T * J2
assert D[1:3, 1:3] == A
assert D[0:1, 1:3] == sp.Matrix([[-3 * a1 + 6 * a2, -a0 - 2 * a1 + 5 * a2]])
assert sp.simplify((D[0:1, 1:3] * q)[0]) == eta
Nk = sp.zeros(4)
Nk[0, 3] = 1
assert sp.simplify((D - sp.eye(4)) ** 3 + 9 * eta**2 * Nk) == sp.zeros(4)

# General line-parabolic identity, including arbitrary central entry beta.
mu, q1, q2, alpha1, alpha2, beta = sp.symbols("mu q1 q2 alpha1 alpha2 beta", real=True)
general_q = sp.Matrix([q1, q2])
alpha = sp.Matrix([[alpha1, alpha2]])
general_A = sp.eye(2) + mu * general_q * general_q.T * J2
gamma = general_A * J2 * alpha.T
M = sp.eye(4)
M[0:1, 1:3] = alpha
M[0, 3] = beta
M[1:3, 1:3] = general_A
M[1:3, 3:4] = gamma
delta = (alpha * general_q)[0]
assert sp.simplify(M.T * omega * M - omega) == sp.zeros(4)
assert sp.simplify((M - sp.eye(4)) ** 3 + mu * delta**2 * Nk) == sp.zeros(4)
expected_square = sp.zeros(4)
expected_square[0:1, 1:3] = mu * delta * general_q.T * J2
expected_square[0, 3] = -mu * delta**2
expected_square[1:3, 3:4] = -mu * delta * general_q
assert sp.simplify((M - sp.eye(4)) ** 2 - expected_square) == sp.zeros(4)

epsilon = sp.symbols("epsilon", positive=True)
G = sp.diag(epsilon, 1, 1, 1 / epsilon)
assert G.T * omega * G == omega
for ai, vi in zip(parameters, v):
    assert sp.simplify(G * lift(ai, vi) * G.inv() - lift(epsilon * ai, vi)) == sp.zeros(4)

actual_D = D.subs(dict(zip(parameters, actual_a)))
D_epsilon = sp.simplify(G * actual_D * G.inv())
assert D_epsilon == sp.Matrix(
    [[1, -3 * epsilon, -4 * epsilon, 5 * epsilon**2],
     [0, 10, 9, -13 * epsilon],
     [0, -9, -8, 12 * epsilon],
     [0, 0, 0, 1]]
)
assert (D_epsilon - sp.eye(4)) ** 3 == -9 * epsilon**2 * Nk
limit = D_epsilon.subs(epsilon, 0)
positive_vector = sp.Matrix([0, 3, -3, 0])
assert limit == sp.eye(4) + positive_vector * positive_vector.T * omega
assert (limit - sp.eye(4)).rank() == 1
assert (limit - sp.eye(4)) ** 2 == sp.zeros(4)

print("Verified adapted integral symplectic basis and exact parabolic lifts.")
print("Verified the unique real extension parameter eta = a0 - a1 + a2 and its boundary residue.")
print("Verified general cubic identity (M-I)^3 = -mu delta^2 N_k.")
print("Verified fixed-character symplectic contraction and positive rank-one quotient boundary.")
