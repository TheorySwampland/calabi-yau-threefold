"""Exact algebra for period-mixed-four-cluster.md; no global realization claim."""

from itertools import combinations_with_replacement

import sympy as sp


def transvection(vector, pairing):
    return sp.eye(4) + vector * vector.T * pairing


def product(matrix_list):
    answer = sp.eye(4)
    for matrix in matrix_list:
        answer = answer * matrix
    return answer


x = sp.symbols("x")
standard_basis = [sp.eye(4)[:, i] for i in range(4)]
B = sp.Matrix([[0, -3, -3, -2], [3, 0, -2, -3],
               [3, 2, 0, -2], [2, 3, 2, 0]])
assert B.det() == 1
factor = [transvection(vector, B) for vector in standard_basis]
assert all(matrix.T * B * matrix == B for matrix in factor)
Q = product(factor)
expected_Q = sp.Matrix([[3, 6, 5, 1], [-1, 0, 0, 1],
                        [-1, -4, -3, -2], [2, 3, 2, 1]])
assert Q == expected_Q
R = Q.inv()
assert R == sp.Matrix([[1, 3, 3, 2], [-3, -8, -7, -3],
                       [3, 7, 6, 2], [1, 4, 3, 2]])
p = sp.cyclotomic_poly(10, x)
assert Q.charpoly(x).as_expr() == p == R.charpoly(x).as_expr()
assert Q**5 == -sp.eye(4)
assert sp.Matrix.vstack(*[matrix - sp.eye(4) for matrix in factor]).rank() == 4

H = sp.Matrix([[2, 3, 3, 2], [3, 2, 2, 3],
               [3, 2, 2, 2], [2, 3, 2, 2]])
assert sp.expand(H.charpoly(x).as_expr()
                 - (x**2 - 9*x - 5) * (x**2 + x - 1)) == 0

z = sp.Matrix([-x**3 - 3*x + 3, 3*x**2 - 1,
               -3*x**2 + x - 1, -x**2 + x + 2])
assert all(sp.rem(entry, p, x) == 0 for entry in (R - x*sp.eye(4))*z)
pairing = sp.factor((z.T * (-B) * z.subs(x, 1/x))[0])
numerator, denominator = sp.fraction(pairing)
reduced_pairing = sp.rem(
    sp.rem(numerator, p, x) * sp.invert(denominator, p, x), p, x
)
assert reduced_pairing == x**3 - 17*x**2 + 18*x - 9
negative_phase_sign_value = {
    sp.Rational(1, 10): sp.sqrt(2)*sp.sqrt(5-sp.sqrt(5))*(5-4*sp.sqrt(5))/2,
    sp.Rational(3, 10): sp.sqrt(2)*sp.sqrt(5+sp.sqrt(5))*(5+4*sp.sqrt(5))/2,
}
# These are negative-phase angles, not positive parabolic weights.
# For period action, eigenvalue = exp(+2*pi*i*parabolic_weight).
for angle, expected in negative_phase_sign_value.items():
    eigenvalue = sp.exp(-2*sp.pi*sp.I*angle).expand(complex=True)
    actual = (sp.I*reduced_pairing).subs(x, eigenvalue).expand(complex=True)
    assert sp.simplify(actual - expected) == 0
assert negative_phase_sign_value[sp.Rational(1, 10)].is_negative
assert negative_phase_sign_value[sp.Rational(3, 10)].is_positive

# Cyclotomic factors of degree at most four: these are all possible m >= 2.
cyclotomic = {m: sp.Poly(sp.cyclotomic_poly(m, x), x)
              for m in [2, 3, 4, 5, 6, 8, 10, 12]}
candidate = set()
for count in range(1, 5):
    for indices in combinations_with_replacement(cyclotomic, count):
        if sum(cyclotomic[m].degree() for m in indices) != 4:
            continue
        polynomial = sp.Poly(sp.prod(cyclotomic[m].as_expr() for m in indices), x)
        coefficient = polynomial.all_coeffs()
        if coefficient != coefficient[::-1]:
            continue
        if polynomial.eval(1) in {1, 4, 9, 16}:
            candidate.add(indices)
assert candidate == {(10,), (12,), (3, 3), (4, 4), (6, 6),
                     (2, 2, 6), (2, 2, 2, 2)}

n = sp.symbols("n", positive=True, integer=True)
J = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1],
               [-1, 0, 0, 0], [0, -1, 0, 0]])
e1, e2, f1, f2 = standard_basis
a = e1 + n*e2
b = e1 - n*e2
w = e2 + 3*f1
d, r, s = f2, f1, -3*e1 + e2
u, c = b+w, 2*b+w
cluster = [
    ([d, r], (x-1)**4),
    ([c, d, r], (x-1)**2*(x**2 + (4*n**2-4*n+3)*x + 1)),
    ([d, r, s], (x-1)**2*(x**2+8*x+1)),
    ([u, c, d, r], x**4-(n**2-3*n-3)*x**3+(2*n**2-6*n-7)*x**2
     -(n**2-3*n-3)*x+1),
    ([c, d, r, s], x**4+(4*n**2+14*n+137)*x**3
     +(28*n**2-88*n-251)*x**2+(4*n**2+14*n+137)*x+1),
    ([d, r, s, r+s], (x-1)**2*(x**2-3*x+1)),
]
for vectors, expected in cluster:
    matrix = product([transvection(vector, J) for vector in vectors])
    assert sp.expand(matrix.charpoly(x).as_expr() - expected) == 0
assert sp.Matrix.hstack(u, c, d, r).det() == 1
assert sp.expand(cluster[3][1].subs(n, 4) - p) == 0
assert sp.trace(transvection(a, J)*transvection(d, J)) == 4-n**2
assert product([transvection(vector, J) for vector in [r, s, r+s, 2*r+s]]) == sp.eye(4)

print("PASS: finite integral tuple, exact negative-phase pairings, cyclotomic list, six crossing clusters")
