# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13,<2"]
# ///
"""Certify the conditional C4--C5 chain exclusion.

Run with uv run period-c4-c5-chain-exclusion.py. The central common
complete symplectic flag is a mathematical premise, not proved here.
The main sign contradiction needs no bound on cubic content. The accepted
C4 bound mu <= 1152 supplies the optional quantitative dichotomy only.
No earlier certificate is run.
"""

from sympy import Matrix, Symbol, eye, expand, simplify, zeros


I = eye(4)
J_STANDARD = Matrix([[0, 0, 1, 0], [0, 0, 0, 1],
                     [-1, 0, 0, 0], [0, -1, 0, 0]])
FLAG_BASIS = Matrix.hstack(I[:, 0], I[:, 3], I[:, 1], I[:, 2])
J = FLAG_BASIS.T * J_STANDARD * FLAG_BASIS
E14 = zeros(4)
E14[0, 3] = 1


def assert_matrix_equal(left, right):
    difference = (left - right).applyfunc(simplify)
    assert difference == zeros(*difference.shape), difference


def upper_unipotent(a, d, b, c):
    return Matrix([[1, a, b, c], [0, 1, d, a*d-b],
                   [0, 0, 1, a], [0, 0, 0, 1]])


def transvection(vector):
    return I + vector * vector.T * J


def check_normal_form():
    a, d, b, c = (Symbol(name, real=True) for name in ("a", "d", "b", "c"))
    A, D, B, C = (Symbol(name, real=True) for name in ("A", "D", "B", "C"))
    U = upper_unipotent(a, d, b, c)
    assert_matrix_equal(U.T * J * U, J)
    assert_matrix_equal((U-I)**3, a*a*d*E14)
    assert_matrix_equal((U-I)**4, zeros(4))
    assert_matrix_equal((U**2-I)**3, 8*a*a*d*E14)
    assert_matrix_equal(
        U * upper_unipotent(A, D, B, C),
        upper_unipotent(a+A, d+D, b+B+a*D, c+C+a*A*D-a*B+b*A),
    )
    assert_matrix_equal(U.inv(), upper_unipotent(-a, -d, a*d-b, -c))

    # E14 = e1 Q(e1, -); hence the primitive cubic sign is the sign of d.
    assert_matrix_equal(E14, I[:, 0] * I[:, 0].T * J)

    # Every symplectic upper unitriangular matrix has this form.
    e, f = Symbol("e", real=True), Symbol("f", real=True)
    general = Matrix([[1, a, b, c], [0, 1, d, e],
                      [0, 0, 1, f], [0, 0, 0, 1]])
    defect = general.T * J * general - J
    assert simplify(defect[1, 3] - (a-f)) == 0
    assert simplify(defect[2, 3] - (b-d*f+e)) == 0
    assert_matrix_equal(defect.subs({f: a, e: a*d-b}), zeros(4))
    print("PASS full-flag form, product, inverse, and cubic sign")


def check_central_relation():
    n = Symbol("n", integer=True, positive=True)
    a = Symbol("a", integer=True, nonzero=True)
    h = Symbol("h", integer=True, positive=True)
    b, c = Symbol("b", integer=True), Symbol("c", integer=True)
    T_standard = Matrix([[1, 0, 0, -2*n], [0, 1, -2*n, 0],
                         [0, 0, 1, 0], [0, 1, -2*n, 1]])
    T = upper_unipotent(-2*n, 1, 0, 0)
    assert FLAG_BASIS.det() in (-1, 1)
    assert_matrix_equal(FLAG_BASIS.inv() * T_standard * FLAG_BASIS, T)
    assert_matrix_equal(T_standard.T * J_STANDARD * T_standard, J_STANDARD)

    U4 = upper_unipotent(a, -h, b, c)
    U5 = (T * U4).inv()
    expected = upper_unipotent(
        2*n-a, h-1, a*(1-h)-2*n-b, -c-2*n*a*h-2*n*b
    )
    assert_matrix_equal(U5, expected)
    B4, B5 = -U4, -U5
    assert_matrix_equal(T * B4 * B5, I)
    assert_matrix_equal((B4**2-I)**3, -8*a*a*h*E14)
    assert_matrix_equal((B5**2-I)**3, 8*(2*n-a)**2*(h-1)*E14)

    # If h=1 and 2n-a != 0, the second node is indefinite square-zero.
    N5 = (U5-I).subs(h, 1)
    assert_matrix_equal(N5**2, zeros(4))
    primitive = -J * N5
    assert_matrix_equal(primitive, primitive.T)
    minor = primitive.extract([1, 3], [1, 3]).det()
    assert simplify(minor + (2*n-a)**2) == 0

    # Optional arithmetic consequence of the accepted mu(B4^2) <= 1152.
    # Since mu(B4^2)=8*a^2*h, |a|<=12. For n>=7, 2n-a>0.
    possible = [(aa, hh) for aa in range(-12, 13) if aa
                for hh in range(1, 145) if aa*aa*hh <= 144]
    assert possible
    assert all(abs(aa) <= 12 and 14-aa > 0 for aa, _ in possible)
    assert all(hh == 1 or 8*(14-aa)**2*(hh-1) >= 8*(14-12)**2
               for aa, hh in possible)
    print("PASS central roots a5=2n-a4, d5=h-1 and optional content dichotomy")


def check_isospectral_insertion():
    a = Symbol("a", real=True, nonzero=True)
    d = Symbol("d", real=True, nonzero=True)
    b, c = Symbol("b", real=True), Symbol("c", real=True)
    x, y, z, t = (Symbol(name, real=True) for name in ("x", "y", "z", "t"))
    lam = Symbol("lam")
    U = upper_unipotent(a, d, b, c)
    N = U-I
    v = Matrix([x, y, z, t])
    q = [(v.T * J * N**j * v)[0] for j in (1, 2, 3)]
    expected_difference = -lam * (q[0]*(lam-1)**2 + q[1]*(lam-1) + q[2])
    for product in (transvection(v) * U, U * transvection(v)):
        difference = (lam*I-product).det() - (lam-1)**4
        assert simplify(difference-expected_difference) == 0

    # Equal characteristic polynomials force q1=q2=q3=0: the map
    # to the coefficients of lam^3, lam^2, lam is unimodular.
    coefficient_map = Matrix([[-1, 0, 0], [2, -1, 0], [-1, 1, -1]])
    assert coefficient_map.det() == -1
    assert_matrix_equal(
        Matrix([expand(expected_difference).coeff(lam, power)
                for power in (3, 2, 1)]),
        coefficient_map * Matrix(q),
    )
    assert simplify(q[2] + a*a*d*t*t) == 0
    assert simplify(q[0].subs(t, 0) - d*z*z) == 0
    # As a,d are nonzero and coordinates are real, q3=0 forces t=0;
    # q1=0 then forces z=0. Thus v lies in the canonical Lagrangian.

    restricted = Matrix([x, y, 0, 0])
    left = transvection(restricted) * U
    right = U * transvection(restricted)
    assert_matrix_equal(
        left, upper_unipotent(a, d-y*y, b-x*y, c+x*x-a*x*y)
    )
    assert_matrix_equal(
        right, upper_unipotent(a, d-y*y, b-x*y-a*y*y, c+x*x+a*x*y)
    )
    for product in (left, right):
        assert_matrix_equal((product-I)**3, a*a*(d-y*y)*E14)
        assert_matrix_equal((product**2-I)**3, 8*a*a*(d-y*y)*E14)
        # The actual eigen-minus-one node is A=-U and B=-product.
        # This is the coordinate-free cubic insertion identity.
        image = (-U+I) * restricted
        correction = image * image.T * J
        assert_matrix_equal(
            (product**2-I)**3, (U**2-I)**3 - 8*correction
        )

    h = Symbol("h", real=True, positive=True)
    assert simplify((d-y*y).subs(d, -h) + h+y*y) == 0
    print("PASS isospectral insertion forces v4=v3=0 and d -> d-v2^2")
    print("PASS negative MUM remains negative regular with the same canonical flag")


def main():
    check_normal_form()
    check_central_relation()
    check_isospectral_insertion()
    print("PASS chain sign contradiction: central d5>=0, inserted negative MUM d5<0")


if __name__ == "__main__":
    main()
