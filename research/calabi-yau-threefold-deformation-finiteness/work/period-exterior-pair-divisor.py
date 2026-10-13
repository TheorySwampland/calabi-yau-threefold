"""Exact determinant witness for the actual finite-pair exterior roots."""

import sympy as sp


def main():
    n = sp.Symbol("n", integer=True, positive=True)
    x, y, z, t = sp.symbols("x y z t")
    lam = sp.Symbol("lambda")
    identity = sp.eye(4)
    j = sp.Matrix(
        [[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]]
    )
    e1, e2, f1, f2 = [identity[:, i] for i in range(4)]
    h = e2 + f2

    def simplify(matrix):
        return matrix.applyfunc(sp.factor)

    def equal(left, right):
        assert simplify(left - right) == sp.zeros(*left.shape)

    def transvection(vector):
        return identity + vector * vector.T * j

    def hurwitz(tuple_, index):
        output = list(tuple_)
        left, right = output[index - 1:index + 1]
        output[index - 1:index + 1] = [right, simplify(right.inv() * left * right)]
        return output

    a = e1 + (n + 3) * h + 8 * f1
    c = e1 + (1 - n) * h + 2 * f1
    e = 2 * e1 + (1 - 2 * n) * h + f1
    a_matrix, c_matrix, e_matrix, r = map(transvection, [a, c, e, f1])
    k = transvection(e2 + 3 * f1) * transvection(f2) * r.inv()
    mum = simplify((a_matrix * c_matrix * e_matrix * r * k).inv())
    original = [mum, a_matrix, c_matrix, e_matrix, r, k]
    c_bar = simplify(r.inv() * c_matrix * r)
    e_bar = simplify(r.inv() * e_matrix * r)
    selected_a = hurwitz(hurwitz(original, 4), 3)
    selected_c = hurwitz(original, 4)
    for actual, expected in zip(selected_a, [mum, a_matrix, r, c_bar, e_bar, k]):
        equal(actual, expected)
    for actual, expected in zip(selected_c, [mum, a_matrix, c_matrix, r, e_bar, k]):
        equal(actual, expected)
    equal(mum * (a_matrix * r) * c_bar * e_bar * k, identity)
    equal(mum * a_matrix * (c_matrix * r) * e_bar * k, identity)
    for pair_node in [a_matrix * r, c_matrix * r]:
        assert sp.factor(sp.trace((k**6 - identity) * pair_node)) == 6

    general = transvection(sp.Matrix([x, y, z, t])) * k
    assert sp.factor((general - identity).det()) == -x**2
    expected_trace = 3 + x**2 - (t - 3 * x)**2 + (t - 3 * x) * y - y**2
    assert sp.factor(sp.trace(general) - expected_trace) == 0
    for witness, expected_trace in [
        (c_bar * k, -n**2 - n - 3),
        (a_matrix * k, -n**2 - 3 * n - 5),
    ]:
        assert sp.factor((witness - identity).det()) == -1
        assert sp.factor(sp.trace(witness) - expected_trace) == 0
        expected_char = (lam**4 - expected_trace * lam**3
                         + (2 * expected_trace - 3) * lam**2
                         - expected_trace * lam + 1)
        assert sp.factor(witness.charpoly(lam).as_expr() - expected_char) == 0
    print("PASS: fixed Hurwitz selections and both actual root determinant divisors q=1.")
    print("PASS: exact short-word characteristic polynomials.")
    print("PASS: the two fixed pair nodes have ghost trace 6.")


if __name__ == "__main__":
    main()
