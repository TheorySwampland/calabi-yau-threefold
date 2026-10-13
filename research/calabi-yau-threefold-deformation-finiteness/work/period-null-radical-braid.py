"""Exact certificate for the actual null-radical cut and its nested collar."""

from functools import reduce

import sympy as sp


IDENTITY = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
J = sp.diag(sp.Matrix([[0, 1], [-1, 0]]), sp.Matrix([[0, 1], [-1, 0]]))
w = (0, 0, 1, 0)
d = (0, 0, 0, 1)
r = (0, 1, 0, 0)
s = (-3, -3, 1, 9)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scale(t, v):
    return tuple(t * x for x in v)


def omega(a, b):
    return a[0] * b[1] - a[1] * b[0] + a[2] * b[3] - a[3] * b[2]


def transvection(v, exponent=1):
    row = (-v[1], v[0], -v[3], v[2])
    return tuple(
        tuple(IDENTITY[i][j] + exponent * v[i] * row[j] for j in range(4))
        for i in range(4)
    )


def multiply(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4))
        for i in range(4)
    )


def product(vectors):
    return reduce(multiply, map(transvection, vectors), IDENTITY)


def hurwitz(vectors, move):
    result = list(vectors)
    index = abs(move) - 1
    u, v = result[index : index + 2]
    pairing = omega(u, v)
    if move > 0:
        result[index : index + 2] = [v, add(u, scale(pairing, v))]
    else:
        result[index : index + 2] = [add(v, scale(pairing, u)), u]
    return tuple(result)


initial = (w, d, s, add(s, r), add(s, scale(2, r)))
initial_product = product(initial)
assert product(initial[2:]) == transvection(r, -1)

# Each list is chronological. Positive indices mean H_i and negative ones H_i^-1.
segments = [
    [-4, -3, -2] * 28,
    [3, 4] * 21,
    [2, 3, 4],
    [-3, -2, -1] * 4,
    [2, 3] * 3,
    [-4, -3, -2],
]
moves = [move for segment in segments for move in segment]
assert len(moves) == 150
state = initial
for move in moves:
    state = hurwitz(state, move)
    assert product(state) == initial_product

t = (-3, -3, 3, 2)
expected = (w, d, t, add(t, r), add(t, scale(2, r)))
assert state == expected
transport = sp.Matrix(transvection(w)) * sp.Matrix(transvection(d, 7))
assert transport * sp.Matrix(s) == sp.Matrix(t)
assert transport * sp.Matrix(r) == sp.Matrix(r)

k = add(r, d)
branch = state[1:]
branch_matrix = sp.Matrix.hstack(*(sp.Matrix(v) for v in branch))
assert branch_matrix.rank() == 3
assert all(omega(v, k) == 0 for v in branch)
assert (branch_matrix.T * J * branch_matrix).rank() == 2

P = sp.Matrix(multiply(transvection(d), transvection(r, -1)))
assert sp.Matrix(product(branch)) == P
assert (P - sp.eye(4)).rank() == 2
assert (P - sp.eye(4)) ** 2 == sp.zeros(4)
for v in branch:
    assert (P - sp.eye(4)) * sp.Matrix(v) == v[0] * sp.Matrix(k)

C = sp.Matrix(product(branch[:3]))
U = C - sp.eye(4)
X = sp.Symbol("X")
assert C.charpoly(X).as_expr() == sp.expand((X - 1) ** 4)
assert [(U**j).rank() for j in range(1, 5)] == [3, 2, 1, 0]
assert U**3 == 9 * sp.Matrix(k) * sp.Matrix(k).T * J

# Quotient basis is (d, t); k = 0 makes r = -d.
quotient_form = sp.Matrix([[0, -3], [3, 0]])
directions = [sp.Matrix(v) for v in [(1, 0), (0, 1), (-1, 1), (-2, 1)]]
quotient_factors = [sp.eye(2) + v * v.T * quotient_form for v in directions]
assert reduce(lambda a, b: a * b, quotient_factors, sp.eye(2)) == sp.eye(2)
assert all(all(int(entry) % 3 == 0 for entry in factor - sp.eye(2)) for factor in quotient_factors)
for i, u in enumerate(directions):
    for v in directions[i + 1 :]:
        assert int(sp.Matrix.hstack(u, v).det()) % 3 != 0

print("Verified 150 adjacent Hurwitz moves with fixed full product.")
print("Final tuple:", state)
print("Verified null radical r + d and identity quotient boundary.")
print("Verified regular-unipotent nested collar, rank sequence (3, 2, 1, 0).")
print("Verified positive quotient boundary and distinct residue lines modulo 3.")
