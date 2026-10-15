"""Exact identities for a finite regular-MUM collar with polynomial contraction."""

import sympy as sp


eps, y = sp.symbols("eps y", positive=True, real=True)
length = sp.symbols("length", positive=True, real=True)
ii = sp.I
eye = sp.eye(4)
zero = sp.zeros(4)
j2 = sp.Matrix([[0, 1], [-1, 0]])
j = sp.diag(j2, j2)
k = sp.Matrix([1, 0, 0, 0])
n = sp.Matrix(
    [[0, eps**2, eps, 0], [0, 0, 0, 0], [0, 0, 0, 1], [0, -eps, 0, 0]]
)
omega0 = sp.Matrix([1, ii, 0, eps])

assert n.T * j + j * n == zero
assert n**3 == -eps**2 * k * k.T * j
assert n**4 == zero
assert (omega0.T * j * n * omega0)[0] == 0

orbit = eye + ii * y * n - y**2 * n**2 / 2 - ii * y**3 * n**3 / 6
omega = sp.simplify(orbit * omega0)
velocity = sp.simplify(n * omega)
frame = sp.Matrix.hstack(omega, velocity)
hermitian = sp.simplify(ii * frame.T * j * sp.conjugate(frame))
t = y + 1
hermitian_expected = sp.Matrix(
    [
        [2 * (1 - 2 * eps**2 * (t**3 - 1) / 3), -2 * ii * eps**2 * t**2],
        [2 * ii * eps**2 * t**2, -2 * eps**2 * t],
    ]
)
assert sp.simplify(hermitian - hermitian_expected) == sp.zeros(2)
det_expected = -4 * eps**2 * t * (eps**2 * (t**3 + 2) + 3) / 3
assert sp.simplify(hermitian.det() - det_expected) == 0

speed_squared = -det_expected / hermitian_expected[0, 0] ** 2
center_speed = speed_squared.subs({eps**2: (length + 1) ** -3, y: length / 2})
assert sp.limit(length**2 * center_speed, length, sp.oo) == sp.Rational(75, 121)

g = sp.diag(eps, 1 / eps, 1, 1)
n1 = n.subs(eps, 1)
assert g * n1 * g.inv() == n

far_scale = sp.diag(1, 1, 1 / sp.sqrt(length), sp.sqrt(length))
far_substitution = {eps: (length + 1) ** -sp.Rational(3, 2), y: length - 1}
omega_far = far_scale * omega.subs(far_substitution)
velocity_far = length * far_scale * velocity.subs(far_substitution)
omega_limit = omega_far.applyfunc(lambda term: sp.limit(term, length, sp.oo))
velocity_limit = velocity_far.applyfunc(lambda term: sp.limit(term, length, sp.oo))
assert omega_limit == sp.Matrix([sp.Rational(5, 6), ii, ii / 2, 1])
assert velocity_limit == sp.Matrix([ii / 2, 0, 1, -ii])
far_n = far_scale * n.subs(far_substitution) * far_scale.inv()
assert far_n.applyfunc(lambda term: sp.limit(term, length, sp.oo)) == zero
assert (k.T * j * omega_limit)[0] == ii

c = sp.Matrix([[4, -9, -6, 9], [5, -11, -8, 12], [-3, 9, 7, -9], [1, -3, -3, 4]])
delta = c - eye
minus_log_c = -(delta - delta**2 / 2 + delta**3 / 3)
change = sp.Matrix(
    [
        [0, -sp.Rational(3, 4), -3, -sp.Rational(5, 2)],
        [3, 0, 0, sp.Rational(5, 12)],
        [0, sp.Rational(5, 12), 3, sp.Rational(5, 2)],
        [3, sp.Rational(5, 12), 3, sp.Rational(13, 4)],
    ]
)
assert change.T * j * change == j
assert change * n1 * change.inv() == minus_log_c
assert change * k == sp.Matrix([0, 3, 0, 3])
assert eye + minus_log_c + minus_log_c**2 / 2 + minus_log_c**3 / 6 == c.inv()

print("PASS: horizontal regular-MUM model, positivity formulas, polynomial central speed,")
print("both endpoint limits, and fixed exact terminal integral monodromy C^-1.")
