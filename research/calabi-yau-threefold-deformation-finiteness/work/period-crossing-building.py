"""Exact certificate for a constant dense crossing component."""

from functools import reduce
from itertools import combinations

import sympy as sp


def main():
    n = sp.Symbol("n", integer=True, positive=True)
    x = sp.Symbol("x")
    identity = sp.eye(4)
    j = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
    e1, e2, f1, f2 = [identity[:, i] for i in range(4)]

    def equal(left, right):
        assert (left - right).applyfunc(sp.expand) == sp.zeros(*left.shape)

    def inverse(matrix):
        return -j * matrix.T * j

    def transvection(vector):
        return identity + vector * vector.T * j

    def product(matrices):
        return reduce(lambda left, right: left * right, matrices, identity)

    a, b, w, d, r, s = e1 + n * e2, e1 - n * e2, e2 + 3 * f1, f2, f1, -3 * e1 + e2
    A, W, C, E, D, R, S, U, V = map(transvection, [a, w, b + w, 2 * b + w, d, r, s, r + s, 2 * r + s])
    T = inverse(A * inverse(transvection(b)) * D)
    original = [T, A, W, C, E, D, R, S, U, V]
    equal(product(original), identity)
    K = W * D * inverse(R)
    L = D * inverse(R)
    equal(S * U * V, inverse(R))

    # H_i acts in positions i and i+1, with positions numbered from one.
    transformed = list(original)
    for block in [(2, 1), (5, 4, 3, 2), (7, 6, 5, 4, 3), (8, 7, 6, 5, 4), (9, 8, 7, 6, 5)]:
        for index in block:
            left, right = transformed[index - 1 : index + 1]
            transformed[index - 1 : index + 1] = [right, (inverse(right) * left * right).applyfunc(sp.expand)]
    expected = [W, D, S, U, V, inverse(K) * T * K, inverse(K) * A * K, inverse(L) * C * L, inverse(L) * E * L, R]
    for actual, wanted in zip(transformed, expected):
        equal(actual, wanted)
    equal(product(transformed[:5]), K)
    equal(product(transformed[5:]), inverse(K))
    print("PASS: parameter-independent Hurwitz moves give the exact constant crossing block.")

    equal(K**6, inverse(R)**6)
    assert sp.factor(K.charpoly(x).as_expr()) == (x - 1)**2 * (x**2 - x + 1)
    assert (K - identity).rank() == 3
    equal(inverse(K)**6 - identity, 6 * r * r.T * j)
    assert sp.Matrix.vstack(*[matrix - identity for matrix in [W, D, S, U, V]]).rank() == 4
    assert sp.Matrix.hstack(w, d, r, s).det() == -3
    print("PASS: the node is quasi-unipotent, has rank(K-I)=3, and its sixth power is positive rank one.")

    def bracket(left, right):
        return left * right - right * left

    Nw, Nd, Nr, Ns = [vector * vector.T * j for vector in [w, d, r, s]]
    cross = [bracket(Nw, Nd), bracket(Nw, Ns), bracket(Nd, Ns), bracket(Nr, Ns)]
    mixed = [bracket(cross[1], Nr), bracket(cross[2], Nr)]
    lie = [Nw, Nd, Nr, Ns] + cross + mixed
    assert sp.Matrix.hstack(*[matrix.reshape(16, 1) for matrix in lie]).rank() == 10
    for matrix in lie:
        equal(matrix.T * j + j * matrix, sp.zeros(4))
    assert 5 + (K - identity).rank() - 2 * 4 == 0
    print("PASS: the constant group has ten-dimensional Lie algebra and zero standard parabolic H1.")

    constant_vectors = [w, d, r, s, r + s, 2 * r + s]
    constant_matrices = [W, D, R, S, U, V]
    traces = []
    for size in [4, 5]:
        for indices in combinations(range(6), size):
            vectors = sp.Matrix.hstack(*[constant_vectors[index] for index in indices])
            if vectors.rank() != 4:
                continue
            boundary = product([constant_matrices[index] for index in indices])
            trace = sp.trace(boundary)
            traces.append((indices, trace))
            if indices != (0, 1, 3, 4, 5):
                assert abs(trace) > 4
    assert len(traces) == 10
    assert [trace for _, trace in traces] == [-79, -79, -79, 67, 259, 67, 76, 295, 76, 3]
    print("PASS: among ten spanning proper constant blocks, exactly this block survives the node trace bound.")

    assert sp.expand(sp.trace(A * D)) == 4 - n**2
    assert sp.expand((A * D).charpoly(x).as_expr() - (x - 1)**2 * (x**2 + (n**2 - 2) * x + 1)) == 0
    print("PASS: the global family has a pole of order two in a fixed trace word.")


if __name__ == "__main__":
    main()
