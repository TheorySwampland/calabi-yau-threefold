"""Exact normalization certificate for the constant-side zero-outer pattern."""

import sympy as sp


def main():
    identity = sp.eye(4)
    j = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
    e1, e2, f1, f2 = [identity[:, i] for i in range(4)]
    w, d, r, s, c = e2 + 3*f1, f2, f1, -3*e1 + e2, e1 + 3*f2

    def transvection(vector):
        return identity + vector * vector.T * j

    def equal(left, right):
        assert (left - right).applyfunc(sp.simplify) == sp.zeros(*left.shape)

    W, D, R, S, U, V = map(transvection, [w, d, r, s, r+s, 2*r+s])
    A = W * D
    Q = (A * R.inv()).inv()
    equal(A * R.inv() * Q, identity)
    equal(W * D * A.inv(), identity)
    equal(S * U * V * R, identity)
    equal(A * R, R * A)
    equal(A**6, identity)
    assert sp.Matrix.hstack(w, d, r, c).det() == 1
    print("PASS: the three component tuples have product one and the indicated commuting root factors.")

    epsilon = sp.Symbol("epsilon", positive=True)
    G = sp.Matrix([[1/epsilon, 0, 0, 0], [0, 1, 0, 0], [0, 3*(1-epsilon), epsilon, 0], [3*(1/epsilon-1), 0, 0, 1]])
    equal(G.T * j * G, j)
    equal(G*w, w)
    equal(G*d, d)
    equal(G*r, epsilon*r)
    equal(G*c, c/epsilon)
    equal(G*A*G.inv(), A)
    equal(G*R*G.inv(), identity + epsilon**2*(R-identity))
    equal(G*Q*G.inv(), A.inv() * (identity + epsilon**2*(R-identity)))
    assert sp.Matrix.vstack(A-identity, R-identity, Q-identity).rank() == 3
    assert sp.Matrix.vstack(A-identity, A.inv()-identity).rank() == 2
    assert (Q-identity).rank() == 3
    assert (A.inv()-identity).rank() == 2
    print("PASS: symplectic normalization contracts both root unipotent factors and increases its fixed space from one to two.")

    tail_basis = sp.Matrix.hstack(r, s)
    plane_form = sp.Matrix([[0, 3], [-3, 0]])
    tail_vectors = [sp.Matrix(v) for v in [(1, 0), (0, 1), (1, 1), (2, 1)]]
    plane_matrices = [sp.eye(2) + vector*vector.T*plane_form for vector in tail_vectors]
    for ambient, plane in zip([R, S, U, V], plane_matrices):
        equal(ambient*tail_basis, tail_basis*plane)
    assert plane_matrices == [sp.Matrix([[1, 3], [0, 1]]), sp.Matrix([[1, 0], [-3, 1]]), sp.Matrix([[-2, 3], [-3, 4]]), sp.Matrix([[-5, 12], [-3, 7]])]
    print("PASS: the tail restriction is exactly the level-three elliptic monodromy tuple.")

    z = sp.Symbol("z")
    a, b = -3, 2-4*z
    discriminant = -16*(4*a**3 + 27*b**2)
    j_invariant = 1728*4*a**3/(4*a**3+27*b**2)
    assert sp.expand(discriminant - 6912*z*(1-z)) == 0
    assert sp.simplify(j_invariant - 432/(z*(1-z))) == 0
    t = sp.Symbol("t")
    infinity_a = -3*t**4
    infinity_b = 2*t**6 - 4*t**5
    infinity_discriminant = sp.factor(-16*(4*infinity_a**3 + 27*infinity_b**2))
    assert sp.Poly(infinity_discriminant, t).terms()[-1][0][0] == 10
    print("PASS: the pair-leaf elliptic equation has two simple finite discriminant zeros and orders (4,5,10) at infinity.")


if __name__ == "__main__":
    main()
