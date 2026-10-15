"""New algebraic checks for the three-cusp Eisenstein leaf construction."""

import sympy as s

J2 = s.Matrix([[0, 1], [-1, 0]])
J = s.zeros(4)
J[0, 3], J[3, 0] = 1, -1
J[1:3, 1:3] = J2


def transvection(v, form):
    v = s.Matrix(v)
    return s.eye(len(v)) + v * v.T * form


vectors = [(0, 1, 0, 0), (-3, 5, -3, 0), (-2, 4, -3, 0)]
factors = [transvection(v, J) for v in vectors]
C = factors[0] * factors[1] * factors[2]
k = s.Matrix([1, 0, 0, 0])
Nk = k * k.T * J
assert (C - s.eye(4)) ** 3 == 9 * Nk
assert (C.inv() - s.eye(4)) ** 3 == -9 * Nk

quotients = [
    transvection(v, J2)
    for v in [(1, 0), (5, -3), (4, -3), (3, -3)]
]
assert quotients[0] * quotients[1] * quotients[2] * quotients[3] == s.eye(2)
K = s.Matrix([[3, 5], [0, 1]])
targets = [
    s.Matrix([[1, 3], [0, 1]]),
    s.Matrix([[1, 0], [-3, 1]]),
    s.Matrix([[-2, 3], [-3, 4]]),
    s.Matrix([[-5, 12], [-3, 7]]),
]
assert [K * A * K.inv() for A in quotients] == targets

# The parabolic formula (6) is symplectic.
b1, b2, c, q = s.symbols("b1 b2 c q", real=True)
A = s.Matrix([[1, q], [0, 1]])
b = s.Matrix([b1, b2])
M = s.eye(4)
M[1:3, 1:3] = A
M[1:3, 3] = b
M[0, 1:3] = b.T * J2 * A
M[0, 3] = c
assert s.simplify(M.T * J * M - J) == s.zeros(4)

# Contact and affine periods for the nonzero constant term at a cusp.
tau, a, h = s.symbols("tau a h")
xi = a * s.Matrix([tau**2 / 2, tau])
z = -a**2 * tau**3 / 6
assert s.expand(s.diff(z, tau) - (xi.T * J2 * xi.diff(tau))[0]) == 0
period = s.simplify(
    xi.subs(tau, tau + h) - s.Matrix([[1, h], [0, 1]]) * xi
)
assert period == a * s.Matrix([h**2 / 2, h])

# Direct cubic asymptotic of the top metric on the imaginary axis.
y = s.symbols("y", positive=True, real=True)
ar = s.symbols("ar", real=True)
xiy = xi.subs({tau: s.I * y, a: ar})
zy = z.subs({tau: s.I * y, a: ar})
top_metric = s.simplify(-2 * s.im(zy) + s.I * (xiy.T * J2 * s.conjugate(xiy))[0])
assert top_metric == -s.Rational(4, 3) * ar**2 * y**3

R = s.symbols("R", positive=True)
g = s.diag(R ** s.Rational(-1, 2), 1, 1, R ** s.Rational(1, 2))
assert s.simplify((g * (C.inv() - s.eye(4)) * g.inv()) ** 3 + 9 * Nk / R) == s.zeros(4)

print("PASS: exact triple, quotient conjugacy, parabolic action, contact periods, cubic metric, and contraction.")
