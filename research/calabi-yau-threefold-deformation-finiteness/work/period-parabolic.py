"""Exact parabolic pairing for the fourteen-puncture representation.

Run: uv run --with sympy python work/period-parabolic.py
The parameter is symbolic. No floating-point signature calculation is used.
"""

from functools import reduce

import sympy as sp


n = sp.symbols("n", positive=True)
identity = sp.eye(4)
symplectic = sp.Matrix(
    [[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]]
)
e1, e2, f1, f2 = [identity[:, i] for i in range(4)]


def transvection(vector):
    return identity + vector * vector.T * symplectic


a, b, c, d = e1 + n * e2, e1 - n * e2, f1, f2
ta, tb, tc, td = map(transvection, [a, b, c, d])
product = ta * tb.inv() * td
column_tuple = [product.inv(), ta] + [tc, tb] * 5 + [tc, td]
assert reduce(lambda x, y: x * y, column_tuple, identity) == identity
row_tuple = [matrix.inv().T for matrix in column_tuple]
form = -symplectic
assert all(matrix * form * matrix.T == form for matrix in row_tuple)

# Local cocycles are parametrized by an independent selection of the rows of
# g_i-I. The same rows of I provide a prescribed local preimage.
local_image, local_preimage, offset = [], [], [0]
for matrix in row_tuple:
    pivots = (matrix - identity).T.rref()[1]
    local_image.append(sp.Matrix.vstack(*[(matrix - identity)[i, :] for i in pivots]))
    local_preimage.append(sp.Matrix.vstack(*[identity[i, :] for i in pivots]))
    offset.append(offset[-1] + len(pivots))

relation = sp.zeros(offset[-1], 4)
suffix = identity
for i in reversed(range(len(row_tuple))):
    relation[offset[i]:offset[i + 1], :] = local_image[i] * suffix
    suffix = row_tuple[i] * suffix
cocycles = sp.Matrix.hstack(*relation.T.nullspace())
assert offset[-1] == 16 and relation.rank() == 4
assert cocycles.shape == (16, 12)
assert {sp.factor(sp.denom(x)) for x in cocycles} <= {sp.Integer(1), sp.Integer(2), 2 * n}

# Dettweiler--Wewers Theorem 2.5: sum_i S(w_i-w_{i-1}, v'_i).
# Here w_i=v_i+w_{i-1}g_i and v'_i(g_i-I)=v_i.
increments, preimages = [], []
for column in range(cocycles.cols):
    previous = sp.zeros(1, 4)
    differences, lifts = [], []
    for i, matrix in enumerate(row_tuple):
        coefficient = cocycles[offset[i]:offset[i + 1], column].T
        value = coefficient * local_image[i]
        current = value + previous * matrix
        differences.append(sp.simplify(current - previous))
        lifts.append(coefficient * local_preimage[i])
        previous = current
    assert previous == sp.zeros(1, 4)
    increments.append(differences)
    preimages.append(lifts)

pairing = sp.Matrix(
    cocycles.cols,
    cocycles.cols,
    lambda x, y: sp.factor(sum(
        (increments[x][i] * form * preimages[y][i].T)[0]
        for i in range(len(row_tuple))
    )),
)
assert pairing == pairing.T and pairing.rank() == 8

# The four-dimensional coboundary space equals the radical. Verify this
# directly, so choosing a nonsingular complement computes H^1, not just Z^1.
coboundary = sp.zeros(16, 4)
for i, matrix in enumerate(row_tuple):
    for k in range(4):
        target = (matrix - identity)[k, :].T
        coefficient = local_image[i].T.gauss_jordan_solve(target)[0]
        coboundary[offset[i]:offset[i + 1], k] = coefficient
coordinates = cocycles.gauss_jordan_solve(coboundary)[0]
assert coordinates.rank() == 4
assert pairing * coordinates == sp.zeros(12, 4)

complement = (1, 2, 3, 4, 5, 6, 7, 8)
gram = pairing.extract(complement, complement)
assert not gram.has(n) and gram.det() == 1
lower, diagonal = gram.LDLdecomposition(hermitian=False)
expected = [2, sp.Rational(3, 2), sp.Rational(4, 3), 1, 1,
            sp.Rational(3, 4), sp.Rational(2, 3), sp.Rational(1, 2)]
assert [diagonal[i, i] for i in range(8)] == expected
assert lower * diagonal * lower.T == gram
print("Local image dimension 16; cocycle dimension 12; coboundary dimension 4.")
print("Parabolic Gram matrix:")
print(gram)
print("Determinant 1; positive LDL diagonal:", expected)
print("All assertions hold over Q(n), with denominators only 1, 2, and 2n.")
