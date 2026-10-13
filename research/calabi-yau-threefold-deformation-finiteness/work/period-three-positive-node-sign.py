"""Exact identities for period-three-positive-node-sign.md.

Run with: uv run --with sympy python <this-file>
"""

import sympy as sp


def equal(left, right):
    difference = left - right
    if isinstance(difference, sp.MatrixBase):
        assert difference.applyfunc(sp.factor).is_zero_matrix
    else:
        assert sp.factor(difference) == 0


a, b, c, x = sp.symbols("a b c x", real=True)
D = a**2 + b**2 + c**2 + a * b * c
G = sp.Matrix([[0, a, c], [-a, 0, b], [-c, -b, 0]])
C = sp.Matrix([[1, a, c + a * b], [0, 1, b], [0, 0, 1]])
rho = sp.Matrix([b, -c, a])
R = sp.eye(3) + C * G

equal(G * rho, sp.zeros(3, 1))
equal((rho.T * C.inv() * rho)[0], D)
equal((x * sp.eye(3) - R).det(), (x - 1) * (x**2 - (2 - D) * x + 1))
equal(C * G * C * G * C + D * C * G * C + D * C, rho * rho.T)

H = -(G * R + (G * R).T) / 2
equal(H * rho, sp.zeros(3, 1))
equal(H[0, 0], D - b**2)
equal(H[2, 2], D - a**2)
for indices, pairing in [([0, 1], a), ([0, 2], c), ([1, 2], b)]:
    equal(H.extract(indices, indices).det(), pairing**2 * D * (4 - D) / 4)

Q4 = sp.Matrix(
    [
        [b**2 - 2, -a - b * c, -c],
        [-a - b * c, c**2 - 2, -a * c - b],
        [-c, -a * c - b, a**2 - 2],
    ]
)


def reduce_at_four(expression):
    return sp.factor(sp.rem(sp.expand(expression), D - 4, a))


assert (C * G * C + 2 * C - Q4).applyfunc(reduce_at_four).is_zero_matrix
for indices, expected in [
    ([0, 1], a**2 - 4),
    ([1, 2], b**2 - 4),
    ([0, 2], (a * b + c)**2 - 4),
]:
    assert reduce_at_four(Q4.extract(indices, indices).det() - expected) == 0

print("Symbolic product, radical, cubic, rotation, and D=4 identities: exact.")

J = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
I4 = sp.eye(4)


def nilpotent(vector):
    return vector * vector.T * J


for name, av, bv, cv, exponent, coefficient in [
    ("D=0 positive MUM", 3, 3, -3, None, None),
    ("D=2 positive mixed node", 1, 1, 0, 4, sp.Integer(2)),
    ("D=4 positive mixed node", 2, 2, -2, 2, sp.Rational(1, 2)),
]:
    u = sp.Matrix([1, 0, 0, 0])
    v = sp.Matrix([0, 1, av, 0])
    w = sp.Matrix([0, 1, cv, bv])
    basis = sp.Matrix.hstack(u, v, w)
    assert basis.rank() == 3
    assert all(sp.gcd_list(list(vector)) == 1 for vector in [u, v, w])
    equal(basis.T * J * basis, G.subs({a: av, b: bv, c: cv}))
    P = (I4 + nilpotent(u)) * (I4 + nilpotent(v)) * (I4 + nilpotent(w))
    radical = bv * u - cv * v + av * w
    A = P - I4
    assert A.rank() == 3
    equal(P.T * J * P, J)
    if exponent is None:
        equal(A**4, sp.zeros(4))
        logarithm = A - A**2 / 2 + A**3 / 3
        equal(logarithm**3, nilpotent(radical))
        equal(-J * logarithm**3, (radical.T * J).T * (radical.T * J))
    else:
        equal(P**exponent - I4, coefficient * nilpotent(radical))
        equal(
            -J * (P**exponent - I4),
            coefficient * (radical.T * J).T * (radical.T * J),
        )
    print(f"{name}: primitive independent integral representative certified.")
