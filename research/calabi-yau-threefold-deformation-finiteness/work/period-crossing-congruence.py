"""Exact finite certificates for the crossing-group congruence obstruction."""

from itertools import permutations, product

import sympy as sp


def main():
    identity = sp.eye(4)
    j = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
    e1, e2, f1, f2 = [identity[:, i] for i in range(4)]
    w, d, r, s = e2 + 3 * f1, f2, f1, -3 * e1 + e2
    vectors = [w, d, s, r + s, 2 * r + s]
    matrices = [identity + v * v.T * j for v in vectors]

    def q(vector):
        x, y, z, t = vector
        return int(x * z + y * t + x + z + t) % 2

    points = [sp.Matrix(v) for v in product([0, 1], repeat=4)]
    for vector, matrix in zip(vectors, matrices):
        assert vector[0] % 3 == 0
        assert q(vector) == 1
        assert all(q(matrix * point) == q(point) for point in points)
        for sign in [1, -1]:
            displacement = sign * (matrix - identity)
            assert all(entry % 3 == 0 for entry in displacement[0, :])
            assert all(entry % 3 == 0 for entry in displacement[:, 2])
            assert displacement[0, 2] % 9 == 0
    assert sp.Matrix.hstack(w, d, r, s).det() == -3
    print("PASS: the index-three lattice and odd quadratic form are preserved by every generator and inverse.")

    isotropic = [point for point in points if point != sp.zeros(4, 1) and q(point) == 0]
    assert len(isotropic) == 5
    assert all(entry % 2 == 0 for entry in sum(isotropic, sp.zeros(4, 1)))
    assert sp.Matrix.hstack(*isotropic[:4]).det() % 2 == 1
    x = sp.Symbol("x")
    polynomials = set()
    for permutation in permutations(range(5)):
        remaining = set(range(5))
        permutation_characteristic = sp.Integer(1)
        while remaining:
            start = next(iter(remaining))
            vertex = start
            length = 0
            while vertex in remaining:
                remaining.remove(vertex)
                length += 1
                vertex = permutation[vertex]
            permutation_characteristic *= x**length - 1
        quotient, remainder = sp.div(permutation_characteristic, x - 1, domain=sp.ZZ)
        assert remainder == 0
        polynomials.add(tuple(int(c) % 2 for c in sp.Poly(quotient, x).all_coeffs()))
    expected = {(1, 0, 0, 0, 1), (1, 1, 0, 1, 1), (1, 1, 1, 1, 1)}
    assert polynomials == expected
    forbidden = tuple(int(c) % 2 for c in sp.Poly((x*x + x + 1)**2, x).all_coeffs())
    assert forbidden not in polynomials
    print("PASS: the five-point permutation representation excludes Phi_3 squared modulo two.")

    # An independent exact complement calculation provides a second certificate.
    a, b, c, d0, eigenvalue = sp.symbols("a b c d0 eigenvalue")
    vector = sp.Matrix([a, b, c, d0])
    boundary = matrices[0] * matrices[1] * matrices[2] * matrices[3] * matrices[4]
    node = -j * boundary.T * j
    two_factor = node * (identity + vector * vector.T * j)
    trace = 3 - a*a + (d0 - 3*a)**2 - (d0 - 3*a)*b + b*b
    polynomial = eigenvalue**4 - trace*eigenvalue**3 + (a*a + 2*trace - 2)*eigenvalue**2 - trace*eigenvalue + 1
    assert sp.expand(two_factor.charpoly(eigenvalue).as_expr() - polynomial) == 0
    assert sp.expand((two_factor - identity).det() - a*a) == 0
    print("PASS: the complementary Q-plus-conifold characteristic polynomial has the stated Eisenstein norm.")

    # H_i^{-1}(v,w)=(w+omega(v,w)*v,v), numbered from one.
    braided = list(vectors)
    for _ in range(36):
        for index in [4, 3, 2]:
            left, right = braided[index - 1 : index + 1]
            pairing = (left.T * j * right)[0]
            braided[index - 1 : index + 1] = [right + pairing * left, left]
    left, right = braided[1:3]
    braided[1:3] = [right, left + (left.T * j * right)[0] * right]
    expected = [w, s - 9*d - 27*r, -s + 10*d + 27*r, s - 9*d - 26*r, s - 9*d - 25*r]
    assert braided == expected
    transformed_product = identity
    for vector in braided:
        transformed_product *= identity + vector * vector.T * j
    assert transformed_product == boundary
    first, second = braided[:2]
    assert (first.T * j * second)[0] == 0
    nilpotent = first * first.T * j + second * second.T * j
    assert nilpotent.rank() == 2
    assert nilpotent**2 == sp.zeros(4)
    assert -j * nilpotent == (j * first) * (j * first).T + (j * second) * (j * second).T
    print("PASS: an explicit 109-move braid produces an independent orthogonal pair with positive rank-two primitive form.")


if __name__ == "__main__":
    main()
