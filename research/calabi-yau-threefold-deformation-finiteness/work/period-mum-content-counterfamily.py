"""Exact certificate for the primitive positive MUM counterfamily."""

from functools import reduce
from math import gcd

import sympy as sp


def main():
    n = sp.Symbol("n", integer=True, positive=True)
    identity = sp.eye(4)
    zero = sp.zeros(4)
    j = sp.Matrix(
        [[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]]
    )
    e1, e2, f1, f2 = [identity[:, i] for i in range(4)]

    def equal(left, right):
        assert (left - right).applyfunc(sp.simplify) == sp.zeros(*left.shape)

    def transvection(vector):
        return identity + vector * vector.T * j

    def product(vectors):
        return reduce(lambda matrix, vector: matrix * transvection(vector), vectors, identity)

    def primitive_for_every_n(vector):
        # Coprime constant coordinates prove primitivity for every integer n.
        constant_coordinates = [int(x) for x in vector if not x.has(n)]
        assert reduce(gcd, constant_coordinates, 0) == 1

    # The pairing-three identity on the ordered plane basis (u, v).
    plane_form = sp.Matrix([[0, 3], [-3, 0]])

    def plane_transvection(vector):
        return sp.eye(2) + vector * vector.T * plane_form

    plane_vectors = [sp.Matrix(x) for x in [(1, 0), (0, 1), (1, 1), (2, 1)]]
    plane_product = reduce(
        lambda matrix, vector: matrix * plane_transvection(vector),
        plane_vectors,
        sp.eye(2),
    )
    equal(plane_product, sp.eye(2))

    # The pairing-two identity on the same plane basis.
    plane_form = sp.Matrix([[0, 2], [-2, 0]])
    plane_triple = reduce(
        lambda matrix, vector: matrix * plane_transvection(vector),
        plane_vectors[:3],
        sp.eye(2),
    )
    equal(plane_triple, -sp.eye(2))

    a, b, d, r = e1 + n * e2, e1 - n * e2, f2, f1
    expected = sp.Matrix(
        [[1, -2 * n, 0, 2 * n], [0, 1, 2 * n, 0], [0, 0, 1, 0], [0, -1, 0, 1]]
    )
    equal(transvection(a) * transvection(b).inv() * transvection(d), expected)

    for pairing, factor_count in [(3, 9), (2, 13)]:
        w, s = e2 + pairing * f1, -pairing * e1 + e2
        assert (b.T * j * w)[0] == pairing
        assert (r.T * j * s)[0] == pairing
        if pairing == 3:
            inverse_factors = [w, b + w, 2 * b + w]
            identity_factors = [r, s, r + s, 2 * r + s]
        else:
            inverse_factors = [w, b + w, b, w, b + w]
            identity_factors = [r, s, r + s] * 2
        factors = [a] + inverse_factors + [d] + identity_factors
        assert len(factors) == factor_count
        equal(product(inverse_factors), transvection(b).inv())
        equal(product(identity_factors), identity)
        equal(product(factors), expected)
        for vector in factors:
            primitive_for_every_n(vector)
            matrix = transvection(vector)
            equal(matrix.T * j * matrix, j)
        basis = sp.Matrix.hstack(a, w, r, d)
        assert basis.det() == 1
        witness = product([a, w, r, d])
        assert sp.factor((witness - identity).det()) == 1
        exterior_trace = (sp.trace(witness) ** 2 - sp.trace(witness * witness)) / 2
        assert sp.simplify(exterior_trace - 2 * sp.trace(witness) + 2) == 1
        print(f"PASS: {factor_count} primitive positive factors, full vanishing lattice, q = 1.")

    displacement = expected - identity
    equal(displacement**4, zero)
    equal(displacement**3, -4 * n**2 * e1 * f1.T)
    equal((expected.inv() - identity) ** 3, 4 * n**2 * e1 * f1.T)
    conjugator = sp.diag(n, 1, 1 / n, 1)
    equal(conjugator.T * j * conjugator, j)
    equal(conjugator * expected.subs(n, 1) * conjugator.inv(), expected)
    print("PASS: regular-unipotent inverse has mu = 4*n**2 and fixed rational local type.")
    print("Density follows from the recovered original generators, as proved in the note.")


if __name__ == "__main__":
    main()
