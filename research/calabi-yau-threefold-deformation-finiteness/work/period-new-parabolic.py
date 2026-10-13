"""Exact parabolic pairing for the new ten-puncture transvection word.

Run: uv run --with sympy python work/period-new-parabolic.py
"""

from functools import reduce

import sympy as sp


n = sp.symbols("n", positive=True, integer=True)
identity = sp.eye(4)
j = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1],
               [-1, 0, 0, 0], [0, -1, 0, 0]])
e1, e2, f1, f2 = [identity[:, i] for i in range(4)]


def transvection(vector):
    return identity + vector * vector.T * j


def compute():
    punctures = 10
    a, b, d, r = e1 + n * e2, e1 - n * e2, f2, f1
    w, s = e2 + 3 * f1, -3 * e1 + e2
    vectors = [a, w, b + w, 2 * b + w, d, r, s, r + s, 2 * r + s]
    conifolds = list(map(transvection, vectors))
    product = sp.simplify(reduce(lambda x, y: x * y, conifolds, identity))
    expected_product = transvection(a) * transvection(b).inv() * transvection(d)
    assert product == expected_product
    assert sp.Matrix.hstack(a, w, d, r).det() == -1
    assert sp.Matrix.hstack(a, b, w, d).det() == -6 * n
    assert sp.simplify(conifolds[1] * conifolds[2] * conifolds[3]) == transvection(b).inv()
    assert transvection(a) * transvection(b) == transvection(b) * transvection(a)
    column_tuple = [product.inv()] + conifolds
    row_tuple = [matrix.inv().T for matrix in column_tuple]
    form = -j
    assert all(sp.simplify(matrix * form * matrix.T - form) == sp.zeros(4)
               for matrix in row_tuple)
    print(f"Computing {punctures} punctures", flush=True)

    local_image, local_preimage, offset = [], [], [0]
    for matrix in row_tuple:
        pivots = (matrix - identity).T.rref()[1]
        local_image.append(sp.Matrix.vstack(*[(matrix - identity)[i, :] for i in pivots]))
        local_preimage.append(sp.Matrix.vstack(*[identity[i, :] for i in pivots]))
        offset.append(offset[-1] + len(pivots))
    relation = sp.zeros(offset[-1], 4)
    suffix = identity
    for i in reversed(range(len(row_tuple))):
        relation[offset[i]:offset[i + 1], :] = sp.simplify(local_image[i] * suffix)
        suffix = sp.simplify(row_tuple[i] * suffix)
    assert suffix == identity
    cocycles = sp.Matrix.hstack(*relation.T.nullspace()).applyfunc(sp.factor)
    assert offset[-1] == punctures + 2 and relation.rank() == 4
    assert cocycles.shape == (punctures + 2, punctures - 2)
    print("Cocycle basis ready", flush=True)

    increments, preimages = [], []
    for column in range(cocycles.cols):
        previous = sp.zeros(1, 4)
        differences, lifts = [], []
        for i, matrix in enumerate(row_tuple):
            coefficient = cocycles[offset[i]:offset[i + 1], column].T
            value = coefficient * local_image[i]
            current = sp.simplify(value + previous * matrix)
            differences.append(sp.simplify(current - previous))
            lifts.append(coefficient * local_preimage[i])
            previous = current
        assert previous == sp.zeros(1, 4)
        increments.append(differences)
        preimages.append(lifts)
    pairing = sp.Matrix(
        cocycles.cols, cocycles.cols,
        lambda x, y: sp.factor(sum(
            (increments[x][i] * form * preimages[y][i].T)[0]
            for i in range(len(row_tuple))
        )),
    )
    assert pairing == pairing.T
    pivots = pairing.rref()[1]
    assert len(pivots) == punctures - 6
    print("Pairing rank:", len(pivots), "pivots:", pivots, flush=True)

    coboundary = sp.zeros(offset[-1], 4)
    for i, matrix in enumerate(row_tuple):
        for k in range(4):
            target = (matrix - identity)[k, :].T
            coefficient = local_image[i].T.gauss_jordan_solve(target)[0]
            coboundary[offset[i]:offset[i + 1], k] = coefficient
    coordinates = cocycles.gauss_jordan_solve(coboundary)[0]
    assert coordinates.rank() == 4
    assert sp.simplify(pairing * coordinates) == sp.zeros(cocycles.cols, 4)
    gram = pairing.extract(pivots, pivots)
    print("Gram matrix:", gram, flush=True)
    assert gram[:2, :2] == sp.zeros(2)
    cross, bottom = gram[:2, 2:], gram[2:, 2:]
    assert sp.factor(cross.det() + 3 * (6 * n - 5) / (2 * n)) == 0
    # n >= 1, so the cross block is invertible in every specialization.
    inverse_transpose = cross.inv().T
    change = sp.BlockMatrix([
        [inverse_transpose, -inverse_transpose * bottom / 2],
        [sp.zeros(2), sp.eye(2)],
    ]).as_explicit()
    hyperbolic = sp.BlockMatrix([
        [sp.zeros(2), sp.eye(2)], [sp.eye(2), sp.zeros(2)]
    ]).as_explicit()
    assert sp.simplify(change.T * gram * change) == hyperbolic
    diagonal_change = sp.BlockMatrix([
        [sp.eye(2), sp.eye(2)], [sp.eye(2), -sp.eye(2)]
    ]).as_explicit()
    diagonal = sp.diag(2, 2, -2, -2)
    assert diagonal_change.T * hyperbolic * diagonal_change == diagonal
    assert reduce(lambda x, y: x * y, conifolds[-4:], identity) == identity
    print("Rationally congruent to two hyperbolic planes; signature (2, 2).", flush=True)
    print("Determinant:", sp.factor(gram.det()), flush=True)
    print("Cocycle denominator:", sorted({str(sp.factor(sp.denom(x))) for x in cocycles}), flush=True)
    print("All symbolic assertions passed.", flush=True)
    return gram, diagonal


if __name__ == "__main__":
    compute()
