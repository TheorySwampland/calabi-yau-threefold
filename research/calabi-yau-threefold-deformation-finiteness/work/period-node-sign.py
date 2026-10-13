"""Exact certificate for period-node-sign.md; run with uv and SymPy."""

import sympy as sp

n = sp.symbols("n", positive=True, integer=True)
x = sp.symbols("x")
I = sp.eye(4)
J = sp.zeros(4)
J[:2, 2:] = sp.eye(2)
J[2:, :2] = -sp.eye(2)
S = -J


def equal(left, right):
    assert sp.simplify(left - right) == sp.zeros(*left.shape)


def nilpotent(v):
    return v * v.T * J


def product(word):
    result = I
    for factor in word:
        result = result * factor
    return sp.simplify(result)


def log_unipotent(matrix):
    delta = matrix - I
    equal(delta**4, sp.zeros(4))
    return sp.simplify(delta - delta**2 / 2 + delta**3 / 3)


def log_cover(matrix):
    return log_unipotent(matrix**12)


a, b, c, d = I[:, 0] + n * I[:, 1], I[:, 0] - n * I[:, 1], I[:, 2], I[:, 3]
A, B, C, D = [I + nilpotent(v) for v in (a, b, c, d)]
W = [C, B] * 5 + [C]
U = A * B.inv()
T = (U * D).inv()
equal(D * T, U.inv())
equal(T * A, D.inv() * B)
assert sp.factor((T * A).charpoly(x).as_expr() - (x - 1) ** 2 * (x**2 - (n**2 + 2) * x + 1)) == 0

# Both choices of starting letter give the stated internal-block type.
finite_internal = {2, 3, 4, 6, 8, 9, 10}
for first, second in [(C, B), (B, C)]:
    alternating = [first, second] * 6
    for length in range(2, 12):
        N = log_cover(product(alternating[:length]))
        if length in finite_internal:
            equal(N, sp.zeros(4))
        elif length in {5, 11}:
            equal(N, -12 * (second - I))
        else:
            assert length == 7
            equal(N, 12 * (first - I))

prefix_coefficient = {3: 24, 4: 32, 6: 48, 8: 64, 9: 72, 10: 96}
prefix_restriction = {
    5: ([0, 3], sp.Matrix([[-12, 12 * n], [12 * n, 24 * n**2]])),
    7: ([2, 3], sp.Matrix([[12, -12 * n], [-12 * n, 60 * n**2]])),
    12: ([2, 3], sp.Matrix([[0, 24 * n], [24 * n, 0]])),
}
for length in range(2, 13):
    P = product([A] + W[: length - 1])
    N = log_cover(P)
    if length == 2:
        equal(N, sp.zeros(4))
    elif length in prefix_coefficient:
        expected = sp.zeros(4)
        expected[1, 3] = prefix_coefficient[length] * n**2
        equal(N, expected)
    elif length in prefix_restriction:
        equal(N**2, sp.zeros(4))
        assert N.rank() == 2
        indices, expected = prefix_restriction[length]
        equal((S * N).extract(indices, indices), expected)
    else:
        assert length == 11
        assert [N.rank(), (N**2).rank(), (N**3).rank()] == [3, 2, 1]
        expected = sp.zeros(4)
        expected[3, 3] = 4 * n**2
        equal(S * log_unipotent(P) ** 3, expected)

suffix_quadratic = [-2, n**2 - 1, n**2, n**2 + 1, n**2 + 2, 2, 2,
                    1 - n**2, -n**2, -1 - n**2, -2 - n**2]
suffix_restriction = {
    2: 12 * sp.eye(2),
    7: 12 * sp.Matrix([[2 * n**2, n], [n, 1]]),
    8: 12 * sp.Matrix([[2 * n**2 + 1, n], [n, 1]]),
}
exceptional_trace = {3: 12, 4: 16, 9: 36, 10: 48}
for length, q in enumerate(suffix_quadratic, 2):
    P = product(W[-(length - 1):] + [D])
    assert sp.factor(P.charpoly(x).as_expr() - (x - 1) ** 2 * (x**2 + q * x + 1)) == 0
    if length in suffix_restriction:
        N = log_cover(P)
        equal(N**2, sp.zeros(4))
        assert N.rank() == 2
        equal((S * N).extract([0, 1], [0, 1]), suffix_restriction[length])
    elif length in exceptional_trace:
        N = log_cover(P.subs(n, 1))
        equal(N**2, sp.zeros(4))
        assert N.rank() == 1
        assert sp.trace(S * N) == exceptional_trace[length]
    elif length == 5:
        N = log_cover(P.subs(n, 1))
        equal(N**2, sp.zeros(4))
        assert N.rank() == 2
        assert sp.factor((S * N).charpoly(x).as_expr()) == x**2 * (x - 18) * (x + 30)
    elif length == 11:
        N = log_cover(P.subs(n, 1))
        assert [N.rank(), (N**2).rank(), (N**3).rank()] == [3, 2, 1]
        assert sp.trace(S * N**3) == 3456

print("All standard interval characteristic polynomials, nilpotent ranks, and primitive signs certified.")
