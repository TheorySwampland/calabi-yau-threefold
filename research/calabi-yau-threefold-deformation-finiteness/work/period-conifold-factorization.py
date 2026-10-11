"""Exact symbolic certificate for the fixed-local-type symplectic family."""

import sympy as sp


def main() -> None:
    n = sp.symbols("n", integer=True, positive=True)
    identity = sp.eye(4)
    zero = sp.zeros(2)
    j = zero.row_join(sp.eye(2)).col_join((-sp.eye(2)).row_join(zero))
    e1, e2, f1, f2 = [identity[:, i] for i in range(4)]
    a, b, c, d = e1 + n * e2, e1 - n * e2, f1, f2

    def nilpotent(v: sp.Matrix) -> sp.Matrix:
        return v * v.T * j

    def transvection(v: sp.Matrix) -> sp.Matrix:
        return identity + nilpotent(v)

    def cross(v: sp.Matrix, w: sp.Matrix) -> sp.Matrix:
        return (v * w.T + w * v.T) * j

    def bracket(x: sp.Matrix, y: sp.Matrix) -> sp.Matrix:
        return x * y - y * x

    def check_zero(matrix: sp.Matrix) -> None:
        assert matrix.applyfunc(sp.simplify) == sp.zeros(*matrix.shape)

    ta, tb, tc, td = [transvection(v) for v in (a, b, c, d)]
    p = ta * tb.inv() * td
    expected = sp.Matrix([[1, -2*n, 0, 2*n],
                          [0, 1, 2*n, 0],
                          [0, 0, 1, 0],
                          [0, -1, 0, 1]])
    check_zero(p - expected)
    check_zero((tb * tc)**6 - identity)
    check_zero(tb.inv() - (tc * tb)**5 * tc)
    factors = [ta] + [x for _ in range(5) for x in (tc, tb)] + [tc, td]
    assert len(factors) == 13
    product = identity
    for factor in factors:
        check_zero(factor.T * j * factor - j)
        check_zero((factor - identity)**2)
        assert (factor - identity).rank() == 1
        product *= factor
    check_zero(product - p)
    n_matrix = p - identity
    check_zero(n_matrix**4)
    check_zero(n_matrix**3 + 4*n**2 * e1 * f1.T)
    check_zero((p.inv() - identity)**3 - 4*n**2 * e1 * f1.T)
    diagonal = sp.diag(n, 1, 1/n, 1)
    check_zero(diagonal.T * j * diagonal - j)
    check_zero(p - diagonal * p.subs(n, 1) * diagonal.inv())
    check_zero(bracket(cross(a, c), nilpotent(b)) + cross(a, b))
    check_zero(bracket(cross(a, c), nilpotent(d)) - n * cross(c, d))
    vectors = (a, b, c, d)
    lie_basis = [nilpotent(v) for v in vectors]
    lie_basis += [cross(vectors[i], vectors[k])
                  for i in range(4) for k in range(i + 1, 4)]
    assert sp.Matrix.hstack(*(x.reshape(16, 1) for x in lie_basis)).rank() == 10
    assert sp.simplify(sp.trace(ta * td) - (4 - n**2)) == 0
    print("PASS: 13 positive primitive transvections, fixed rational local types.")
    print("PASS: regular unipotent inverse has mu = 4*n**2 on the fixed self-dual lattice.")
    print("PASS: the generated rational Lie algebra has dimension 10 = dim sp4.")


if __name__ == "__main__":
    main()
