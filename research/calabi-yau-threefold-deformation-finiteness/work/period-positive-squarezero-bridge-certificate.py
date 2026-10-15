#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13,<2"]
# ///
"""Exact certificate for a positive rank-two square-zero symplectic bridge.

Convention: omega(v,w) = v.T * J * w and polarization S = -J.  Positivity
therefore means H = S*N = -J*N is positive semidefinite, not J*N >= 0.

Reduction to the normal form used here is elementary.  For N in sp(4),
N**2 = 0, and rank(N) = 2, im(N) = ker(N) is a Lagrangian plane K:
omega(Nu,Nv) = -omega(u,N**2*v) = 0.  A Darboux basis with K = <e1,e2>
puts N in the form [[0,D],[0,0]].  The Hamiltonian identity makes D
symmetric, and H >= 0 together with rank(N) = 2 makes D positive definite.
Every such D is represented exactly by

    D = [[a,b],[b,b**2/a+h]], with a > 0 and h > 0.

The certificate verifies exact polynomial/rational identities.  Positivity
and the implication that a sum of positive squares can vanish only termwise
are mathematical arguments stated below; numerical sampling is not used.

An invariant real line for N is contained in K because its eigenvalue lambda
satisfies lambda**2 = 0.  Choosing e1 on that line gives the quotient in this
file.  For an invariant Lagrangian plane P, the identity in the third block
proves H|P = 0 and hence P = K.  Consequently a flag ell < P invariant under
such N necessarily has P = K, while ell can be any line in K.

The final block records the supplied central comparison matrix and its
negative unit quotient.  That matrix is not assumed to be square-zero or
positive; it is included solely to fix the quotient sign convention.
"""

from __future__ import annotations

import sympy as sp


def equal(actual: sp.MatrixBase, expected: sp.MatrixBase) -> None:
    """Require an exact matrix identity after entrywise simplification."""
    assert actual.shape == expected.shape
    difference = (actual - expected).applyfunc(sp.simplify)
    assert difference == sp.zeros(*actual.shape), difference


def main() -> None:
    a, h = sp.symbols("a h", positive=True)
    b = sp.symbols("b", real=True)
    d22 = b**2 / a + h
    zero = sp.zeros(2)
    identity = sp.eye(2)
    J = zero.row_join(identity).col_join((-identity).row_join(zero))
    S = -J
    J2 = sp.Matrix([[0, 1], [-1, 0]])
    D = sp.Matrix([[a, b], [b, d22]])
    N = zero.row_join(D).col_join(zero.row_join(zero))
    H = S * N
    e1, e2, f1, f2 = (sp.eye(4)[:, index] for index in range(4))

    # Every positive definite symmetric 2-by-2 D has this parametrization:
    # a = D[0,0] > 0 and h = det(D)/a > 0.
    factor = sp.Matrix([[1, b / a], [0, 1]])
    equal(D, factor.T * sp.diag(a, h) * factor)
    assert sp.simplify(D.det() - a * h) == 0
    assert d22.is_positive is True
    equal(N**2, sp.zeros(4))
    equal(N.T * J + J * N, sp.zeros(4))
    equal(N.T * J * N, sp.zeros(4))
    equal(H, zero.row_join(zero).col_join(zero.row_join(D)))
    equal((sp.eye(4) + N).T * J * (sp.eye(4) + N), J)
    assert N.rank() == 2
    K = e1.row_join(e2)
    equal(N * K, sp.zeros(4, 2))
    equal(K.T * J * K, sp.zeros(2))
    # rank(N) = 2 and the two independent columns of K are in ker(N),
    # so ker(N) = im(N) = K.  H has the same kernel because S is invertible.
    print("PASS: rank-two square-zero Darboux form and polarization S = -J")

    # ell = <e1>; ell-perp = <e1,e2,f2>.  F supplies quotient representatives
    # (e2,f2), and R reads their coordinates modulo ell.
    F = e2.row_join(f2)
    R = sp.Matrix([[0, 1, 0, 0], [0, 0, 0, 1]])
    E = e1.row_join(F)
    equal(e1.T * J * E, sp.zeros(1, 3))
    equal(N * e1, sp.zeros(4, 1))
    equal(F.T * J * F, J2)
    equal(R * F, identity)
    Nbar = R * N * F
    equal(Nbar, sp.Matrix([[0, d22], [0, 0]]))
    equal(N * F - F * Nbar, e1 * sp.Matrix([[0, b]]))
    Hbar = -J2 * Nbar
    equal(Hbar, sp.diag(0, d22))
    equal(F.T * H * F, Hbar)
    assert Hbar.rank() == 1
    assert Hbar[1, 1].is_positive is True
    print("PASS: invariant-line quotient has strictly positive rank-one form")

    # P has full-rank column basis W = [X;Y].  Lagrangian means W.T*J*W = 0;
    # invariance means N*W = W*A for some A.  The residual identity below
    # implies W.T*H*W = 0 whenever these two hypotheses hold.
    X = sp.Matrix(2, 2, sp.symbols("x11 x12 x21 x22", real=True))
    Y = sp.Matrix(2, 2, sp.symbols("y11 y12 y21 y22", real=True))
    A = sp.Matrix(2, 2, sp.symbols("a11 a12 a21 a22", real=True))
    W = X.col_join(Y)
    invariant_residual = N * W - W * A
    equal(
        W.T * H * W + (W.T * J * W) * A,
        -W.T * J * invariant_residual,
    )
    equal(W.T * H * W, Y.T * D * Y)
    for column in range(2):
        y1, y2 = Y[:, column]
        diagonal = (Y.T * D * Y)[column, column]
        squares = a * (y1 + b * y2 / a) ** 2 + h * y2**2
        assert sp.simplify(diagonal - squares) == 0
    # Since a,h > 0, a zero diagonal forces y2 = 0 and then y1 = 0 in
    # each column.  Thus Y = 0, P is contained in K, and dim(P)=dim(K)=2
    # gives P = K.  This is a proof by strict positivity, not a rank test
    # on a sampled plane or an unproved use of symbolic inequalities.
    print("PASS: invariant Lagrangian rigidity reduces to positive squares")

    # The supplied exact central matrix provides a separate quotient sign
    # check.  In this convention tau_v = I + v*v.T*J2 is positive, since
    # -J2*(tau_v-I) = (J2*v)*(J2*v).T is positive semidefinite.
    n = sp.symbols("n", real=True)
    T = sp.Matrix(
        [
            [1, 0, 0, -2 * n],
            [0, 1, -2 * n, 0],
            [0, 0, 1, 0],
            [0, 1, -2 * n, 1],
        ]
    )
    equal(T.T * J * T, J)
    equal(T * e1, e1)
    P0 = e1.row_join(f2)
    equal(P0.T * J * P0, sp.zeros(2))
    equal(T * P0, P0 * sp.Matrix([[1, -2 * n], [0, 1]]))
    Tbar = R * T * F
    equal(Tbar, sp.Matrix([[1, 0], [1, 1]]))
    equal(T * F - F * Tbar, e1 * sp.Matrix([[0, -2 * n]]))
    v = sp.Matrix([0, 1])
    tau_v = identity + v * v.T * J2
    equal(-J2 * (tau_v - identity), (J2 * v) * (J2 * v).T)
    equal(Tbar * tau_v, identity)
    equal(-J2 * (Tbar - identity), sp.diag(-1, 0))
    print("PASS: supplied central quotient is the negative unit tau_f2^(-1)")

    # Two positive rank-one factors have trace two only when their
    # symplectic pairing vanishes.  In dimension two, two nonzero vectors
    # with zero pairing are collinear.  Their widths then add positively.
    alpha, beta = sp.symbols("alpha beta", positive=True)
    u1, u2, w1, w2, scale = sp.symbols("u1 u2 w1 w2 scale", real=True)
    u, w = sp.Matrix([u1, u2]), sp.Matrix([w1, w2])

    def transvection(vector: sp.MatrixBase, width: sp.Expr) -> sp.MatrixBase:
        return identity + width * vector * vector.T * J2

    pairing = (u.T * J2 * w)[0]
    product = transvection(u, alpha) * transvection(w, beta)
    assert sp.simplify(sp.trace(product) - (2 - alpha * beta * pairing**2)) == 0
    equal(
        transvection(u, alpha) * transvection(scale * u, beta),
        transvection(u, alpha + beta * scale**2),
    )
    assert (alpha + beta * scale**2).is_positive is True
    equal(
        transvection(v, alpha) * transvection(v, beta),
        transvection(v, alpha + beta),
    )
    # In the common f2 direction, matching the negative unit would require
    # alpha + beta = -1, contradicted by alpha,beta > 0.
    equal(transvection(v, alpha + beta), sp.Matrix([[1, 0], [-alpha - beta, 1]]))
    assert (1 + alpha + beta).is_positive is True
    print("PASS: two-positive trace formula and collinear width addition")
    print("All exact identities passed; strict positivity supplies both implications.")


if __name__ == "__main__":
    main()
