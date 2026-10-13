"""Exact plane and lattice defect for the constant-side zero-outer tree."""

import sympy as sp


def main():
    identity = sp.eye(4)
    j = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
    e1, e2, f1, f2 = [identity[:, i] for i in range(4)]
    w, d, r, c, s = e2 + 3*f1, f2, f1, e1 + 3*f2, -3*e1 + e2
    basis = sp.Matrix.hstack(w, d, r, c)
    a, b = e2, r + 3*d
    epsilon = sp.Symbol("epsilon", positive=True)
    G = basis * sp.diag(1, 1, epsilon, 1/epsilon) * basis.inv()

    def equal(left, right):
        assert (left - right).applyfunc(sp.simplify) == sp.zeros(*left.shape)

    def transvection(vector):
        return identity + vector * vector.T * j

    W, D, R = map(transvection, [w, d, r])
    A = W * D
    assert basis.det() == 1
    equal(G.T*j*G, j)
    equal(sp.Matrix.hstack(r, s).T*j*sp.Matrix.hstack(a, b), sp.zeros(2))
    equal(G*a, w-3*epsilon*r)
    equal(G*b, 3*d+epsilon*r)
    x, y = sp.symbols("x y")
    equal(G*(x*a+y*b/3), x*w+y*d+epsilon*(-3*x+y/3)*r)
    # Bivectors are represented by their skew matrices.
    actual_wedge = (G*a)*(G*b).T - (G*b)*(G*a).T
    expected_wedge = 3*(w*d.T-d*w.T) + epsilon*(w*r.T-r*w.T) - 9*epsilon*(r*d.T-d*r.T)
    equal(actual_wedge, expected_wedge)
    equal(actual_wedge.subs(epsilon, 0), 3*(w*d.T-d*w.T))
    print("PASS: every transported leaf outer line approaches the root finite plane, with the exact Pluecker limit.")

    finite_projector = 2*identity-A-A.inv()
    equal(finite_projector, basis*sp.diag(1, 1, 0, 0)*basis.inv())
    equal(A*w, -d)
    equal(A*d, w+d)
    equal(G*A*G.inv(), A)
    equal(G*R*G.inv(), identity+epsilon**2*(R-identity))
    v0, v1, v2, v3 = sp.symbols("v0 v1 v2 v3", real=True)
    v = sp.Matrix([v0, v1, v2, v3])
    N = v*v.T*j
    assert sp.expand(sum(entry**2 for entry in N) - (v.T*v)[0]**2) == 0
    assert (sp.Matrix.hstack(a, b).T*j*sp.Matrix.hstack(a, b))[0, 1] == 3
    print("PASS: the finite spectral projector, compact-plane action, and square-root contraction identity hold.")

    m = sp.Symbol("m", integer=True, positive=True)
    L0 = basis
    Lm = basis*sp.diag(1, 1, 1/m, m)
    intersection = basis*sp.diag(1, 1, 1, m)
    equal(L0.inv()*intersection, sp.diag(1, 1, 1, m))
    equal(Lm.inv()*intersection, sp.diag(1, 1, m, 1))
    assert (L0.inv()*intersection).det() == m
    assert (Lm.inv()*intersection).det() == m
    equal(Lm.T*j*Lm, basis.T*j*basis)
    root_R = (G*R*G.inv()).subs(epsilon, 1/m)
    equal(Lm.inv()*root_R*Lm, basis.inv()*R*basis)
    equal(Lm.inv()*A*Lm, basis.inv()*A*basis)
    print("PASS: the two transported lattices meet with index m on each side and retain the original integral node action.")

    t = sp.Symbol("t")
    Rt = (G*R*G.inv()).subs(epsilon, t)
    transported_basis = basis*sp.diag(1, 1, t, 1/t)
    coordinate_reduction = (basis.inv()*Rt*basis).applyfunc(sp.simplify).subs(t, 0)
    transported_matrix = (transported_basis.inv()*Rt*transported_basis).applyfunc(sp.simplify)
    equal(coordinate_reduction, identity)
    equal(transported_matrix, basis.inv()*R*basis)
    assert (transported_matrix-identity).rank() == 1
    equal(G*R.inv()*G.inv()*G, G*R.inv())
    print("PASS: flat edge gluing is exact, while the fixed and transported formal lattices have different node reductions.")


if __name__ == "__main__":
    main()
