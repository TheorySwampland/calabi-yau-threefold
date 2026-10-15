# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13,<2"]
# ///
"""Certify the adjacent-conifold minor for both null radical signs.

Run with ``uv run period-adjacent-conifold-minor.py``. This certificate
checks only the new local identities; it does not replay any braid or any
earlier certificate. Coordinates are (p, r, w, d), with Q(p, r) = Q(w, d) = 1.
"""

from sympy import Matrix, Symbol, eye, simplify, zeros


J = Matrix([[0, 1, 0, 0], [-1, 0, 0, 0],
            [0, 0, 0, 1], [0, 0, -1, 0]])
I = eye(4)
r = Matrix([0, 1, 0, 0])
w = Matrix([0, 0, 1, 0])
d = Matrix([0, 0, 0, 1])


def pairing(left, right):
    return (left.T * J * right)[0]


def rank_one(vector):
    return vector * vector.T * J


def assert_matrix_equal(left, right):
    difference = (left - right).applyfunc(simplify)
    assert difference == zeros(*difference.shape), difference


def minor_form(left, right, operator):
    columns = Matrix.hstack(left, right)
    return columns.T * J * operator * columns


def main():
    a = Symbol("a", real=True)
    c = Symbol("c", real=True)
    z = Symbol("z", real=True)
    h = Symbol("h", real=True)
    m = Symbol("m", integer=True)
    n = Symbol("n", integer=True)

    N = rank_one(d) - rank_one(r)
    P = I + N
    assert_matrix_equal(N**2, zeros(4))
    assert N.rank() == 2
    assert_matrix_equal(P.T * J * P, J)

    general_x = Matrix([a, z, c, h])
    general_B = minor_form(w, general_x, N)
    assert_matrix_equal(
        general_B, Matrix([[-1, -c], [-c, a**2 - c**2]])
    )
    assert simplify(general_B.det() + a**2) == 0
    assert simplify(
        ((I + rank_one(w)) * P).trace() - 4 - general_B[0, 0]
    ) == 0
    assert simplify(
        (P * (I - rank_one(general_x))).trace() - 4 + general_B[1, 1]
    ) == 0
    print("PASS general x: determinant = -a^2 and both trace identities")

    for sigma in (-1, 1):
        k = r + sigma * d
        x = Matrix([a, z, -sigma * a, h])
        assert simplify(pairing(k, x)) == 0
        assert_matrix_equal(N * x, a * k)

        B = minor_form(w, x, N)
        expected = Matrix([[-1, sigma * a], [sigma * a, 0]])
        assert_matrix_equal(B, expected)
        assert simplify(B.det() + a**2) == 0

        X_inverse = I - rank_one(x)
        assert_matrix_equal((I + rank_one(x)) * X_inverse, I)
        for C in (P * X_inverse, X_inverse * P):
            K = C - I
            assert_matrix_equal(K**3, a**2 * rank_one(k))
            assert_matrix_equal(K**3, rank_one(N * x))
            assert_matrix_equal(K**4, zeros(4))
            assert simplify(C.trace() - 4) == 0

        # P^j = I + jN for every integer j, including negative j.
        w_twisted = (I + m * N) * w
        x_twisted = (I + n * N) * x
        assert_matrix_equal(minor_form(w_twisted, x_twisted, N), B)

        # Either orientation of the MUM boundary shifts x only along k.
        for C in (P * X_inverse, X_inverse * P):
            assert_matrix_equal(C * x, x + a * k)
            assert_matrix_equal(C * k, k)

        print(f"PASS sigma={sigma:+d}: minor, cubic, fourth power, twist")

    actual_x = Matrix([-3, -1, 3, 2])
    actual_B = minor_form(w, actual_x, N)
    assert_matrix_equal(actual_B, Matrix([[-1, -3], [-3, 0]]))
    assert actual_B.det() == -9
    print("PASS actual retained conifold: determinant = -9")


if __name__ == "__main__":
    main()
