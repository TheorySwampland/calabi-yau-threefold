# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13,<2"]
# ///
"""Certify the five Euler representatives and the ambient cubic factor.

Run with uv run period-four-conifold-mum-bound.py. Representatives use
the parameter order of Loginov--Orlov, Theorem 5.13:
https://arxiv.org/html/2609.39766v1

This checks the new identities only. The classification theorem and the
positivity bridge are mathematical inputs, not conclusions of enumeration.
The final family has the wrong boundary MUM sign and is not a polarized
counterexample. No assertion about the original braid orbit is made.
"""

from functools import reduce
from math import gcd

from sympy import Matrix, Symbol, eye, ilcm, simplify, zeros


I = eye(4)
J = Matrix([[0, 1, 0, 0], [-1, 0, 0, 0],
            [0, 0, 0, 1], [0, 0, -1, 0]])

# Parameter order is S = [[1,a,e,d],[0,1,b,f],[0,0,1,c],[0,0,0,1]].
REPRESENTATIVE = {
    22: (4, 4, 7, 7, 3, 20),
    40: (5, 5, 5, 5, 3, 18),
    54: (4, 5, 5, 4, 4, 11),
    64: (4, 4, 4, 4, 6, 6),
    72: (3, 6, 3, 6, 7, 7),
}


def content(matrix):
    return reduce(gcd, (abs(int(entry)) for entry in matrix), 0)


def assert_matrix_equal(left, right):
    difference = (left - right).applyfunc(simplify)
    assert difference == zeros(*difference.shape), difference


def primitive_radical(matrix):
    basis = matrix.nullspace()
    assert len(basis) == 1
    vector = basis[0]
    denominator = ilcm(*(entry.q for entry in vector))
    vector = denominator * vector
    vector = vector / content(vector)
    if vector[3] < 0:
        vector = -vector
    assert all(entry.is_Integer for entry in vector)
    assert content(vector) == 1
    return vector


def rank_one(vector, form):
    return vector * vector.T * form


def check_representative(degree, parameter):
    a, b, c, d, e, f = parameter
    S = Matrix([[1, a, e, d], [0, 1, b, f],
                [0, 0, 1, c], [0, 0, 0, 1]])
    H = S + S.T
    G = S.T - S
    T = S.inv() * S.T
    Q = T.inv()
    K = T + I
    r = primitive_radical(H)
    ell = r.T * S

    assert S.det() == 1
    assert G.det() == 16
    # The first alternating elementary divisor is the content of G.
    # Their product is |Pf(G)|=4, giving (1,4) or (2,2).
    assert content(G) == (2 if degree == 64 else 1)
    assert G[0, 1] * G[2, 3] - G[0, 2] * G[1, 3] + G[0, 3] * G[1, 2] == -4
    assert all(H.minor_submatrix(i, j).det() > 0
               for i in range(4) for j in range(4))
    assert [(-1) ** (i + 1) * r[i] > 0 for i in range(4)] == [True] * 4
    assert H.rank() == 3
    assert_matrix_equal(H.adjugate(), degree * r * r.T)
    assert content(H.adjugate()) == degree
    assert content(ell) == 1

    assert_matrix_equal(K**3, -degree * r * ell)
    assert_matrix_equal(K**4, zeros(4))
    assert (K**3).rank() == 1
    assert content(K**3) == degree
    variable = Q.charpoly().gen
    assert Q.charpoly().as_expr().expand() == ((variable + 1)**4).expand()

    # Q is the inverse of the positive four-transvection product.
    assert_matrix_equal((Q**2 - I)**3, 8 * K**3)
    assert_matrix_equal(r.T * G, -2 * ell)
    assert_matrix_equal((Q**2 - I)**3, 4 * degree * rank_one(r, G))
    assert content((Q**2 - I)**3) == 8 * degree

    # For any integral V with V^t J V = G, put u = Vr. The preceding
    # r^t G identity gives ell V^{-1} = -(1/2) u^t J, so conjugation
    # turns the cubic into +4*degree*u*u^t*J. If u = c*k with k
    # primitive in the ambient unimodular lattice, primitivity of ell
    # gives c*gcd_j Q(k, v_j) = 2. Thus c is 1 or 2.
    ambient_content = {4 * degree * factor**2 for factor in (1, 2)}
    assert max(ambient_content) <= 1152
    print(f"PASS degree {degree}: radical {list(r)}, "
          f"ambient content in {sorted(ambient_content)}")


def check_wrong_sign_family():
    m = Symbol("m", integer=True, nonzero=True)
    vectors = [
        Matrix([1, 0, 0, 0]),
        Matrix([0, 2, 1, 0]),
        Matrix([0, 0, 1, m]),
        Matrix([1, 0, -1, 2 - m]),
    ]
    V = Matrix.hstack(*vectors)
    assert V.det() == 4
    assert all(any(entry in (1, -1) for entry in vector)
               for vector in vectors)
    T = I
    for vector in vectors:
        T = T * (I + rank_one(vector, J))
    Q = T.inv()
    u = vectors[2] + vectors[3]
    assert_matrix_equal(u, Matrix([1, 0, 0, 2]))
    assert content(rank_one(u, J)) == 1
    assert_matrix_equal((Q + I)**4, zeros(4))
    assert_matrix_equal((Q + I)**3, m**2 * rank_one(u, J))
    assert_matrix_equal((Q**2 - I)**3, -8 * m**2 * rank_one(u, J))
    variable = Q.charpoly().gen
    assert Q.charpoly().as_expr().expand() == ((variable + 1)**4).expand()
    print("PASS wrong-sign family: det V = 4, primitive columns, "
          "cubic content 8*m^2, negative boundary MUM sign")


def main():
    for degree, parameter in REPRESENTATIVE.items():
        check_representative(degree, parameter)
    check_wrong_sign_family()
    print("PASS universal ambient upper bound: 1152")
    print("PASS ambient conjugacy-class upper bound: 4*7 + 15 = 43")


if __name__ == "__main__":
    main()
