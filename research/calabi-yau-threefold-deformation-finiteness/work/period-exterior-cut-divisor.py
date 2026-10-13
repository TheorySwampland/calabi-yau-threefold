"""Exact certificate for the exterior cut determinant divisor."""

from functools import reduce
from itertools import combinations

import sympy as sp


def main():
    n = sp.Symbol("n", integer=True, positive=True)
    x = sp.Symbol("x")
    identity = sp.eye(4)
    j = sp.Matrix(
        [[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]]
    )
    e1, e2, f1, f2 = [identity[:, i] for i in range(4)]
    h = e2 + f2

    def equal(left, right):
        assert (left - right).applyfunc(sp.simplify) == sp.zeros(*left.shape)

    def transvection(vector):
        return identity + vector * vector.T * j

    a = e1 + (n + 3) * h + 8 * f1
    c = e1 + (1 - n) * h + 2 * f1
    e = 2 * e1 + (1 - 2 * n) * h + f1
    r = f1
    vectors = [a, c, e, r]
    matrices = [transvection(vector) for vector in vectors]
    finite = transvection(e2 + 3 * f1) * transvection(f2)
    k = finite * matrices[3].inv()
    p = reduce(lambda left, right: left * right, matrices[:3], identity).applyfunc(sp.factor)
    b = (p * matrices[3]).applyfunc(sp.factor)
    t = (b * k).inv().applyfunc(sp.factor)

    equal(t * p, finite.inv())
    equal(t * b * k, identity)
    equal((p - identity) ** 3, 36 * n**2 * h * h.T * j)
    equal((b - identity) ** 3, 32 * n**2 * h * h.T * j)
    u = k.inv() * e1
    equal((t - identity) ** 3, 4 * n**2 * u * u.T * j)
    equal(finite**6, identity)
    equal(k**6, identity - 6 * r * r.T * j)
    for matrix in matrices:
        equal(matrix * h, h)

    equal(p[0, :] - identity[0, :], sp.Matrix([[0, -2 * n, 0, 2 * n]]))
    equal(p[:, 2] - identity[:, 2], sp.Matrix([0, 2 * n, 0, 2 * n]))
    for matrix in [finite, matrices[3]]:
        equal(matrix[0, :], identity[0, :])
        equal(matrix[:, 2], identity[:, 2])
    assert p[0, 2] == 0
    assert sp.factor((t * matrices[3] - identity).det()) == 4 * n**2
    assert sp.factor((b * k**2 - identity).det()) == -68 * n**2
    assert sp.factor((b**2 * k - identity).det()) == 128 * n**2
    assert sp.gcd(68, 128) == 4
    print("PASS: both exterior cut groups have determinant divisor 4*n**2.")

    expected_pair_trace = {
        (0, 1): -34, (0, 2): -223, (0, 3): 1,
        (1, 2): -7, (1, 3): 1, (2, 3): -2,
    }
    expected_triple_trace = {
        (0, 1, 2): 2, (0, 1, 3): -30,
        (0, 2, 3): -198, (1, 2, 3): -6,
    }
    for size, expected in [(2, expected_pair_trace), (3, expected_triple_trace)]:
        for indices in combinations(range(4), size):
            product = reduce(lambda left, i: left * matrices[i], indices, identity)
            polynomial = (x - 1) ** 2 * (x**2 - expected[indices] * x + 1)
            assert sp.factor(product.charpoly(x).as_expr() - polynomial) == 0
    equal((matrices[2] * matrices[3]) ** 2,
          identity - 2 * (e + r) * (e + r).T * j)
    assert sp.factor(sp.trace(matrices[0] * k)) == -n**2 - 3 * n - 5
    assert sp.factor(sp.trace(t * p * t.inv() * p.inv())) == 36 * n**2 + 5
    assert sp.factor(sp.trace(t * k * t.inv() * k.inv())) == 28 * n**2 + 5
    print("PASS: fixed conifold subset spectra and exterior word traces.")


if __name__ == "__main__":
    main()
