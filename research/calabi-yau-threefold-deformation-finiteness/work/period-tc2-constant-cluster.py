"""Exact algebra for the orthogonal two-conifold constant-cluster argument.

Run with:
    uv run --no-project --with sympy python <this-file>

The geometric premise that the three factors tend to identity in a common
frame is external.  It forces omega(v,w)=0 by the integral trace identity
checked below.  No compactness or sign-retention assertion is tested here.
"""

import sympy as sp


def zero(matrix):
    assert matrix.applyfunc(sp.expand) == sp.zeros(*matrix.shape)


def tau(vector, form):
    return sp.eye(vector.rows) + vector * vector.T * form


n = sp.symbols("n", nonzero=True, real=True)
x, y, z, t, p, q, r, s = sp.symbols("x y z t p q r s", real=True)
J = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
S = -J
I = sp.eye(4)
T = sp.Matrix([[1, 0, 0, -2*n], [0, 1, -2*n, 0], [0, 0, 1, 0], [0, 1, -2*n, 1]])
e1 = sp.Matrix([1, 0, 0, 0])
v = sp.Matrix([x, y, z, t])
w = sp.Matrix([p, q, r, s])
omega = (v.T * J * w)[0]

zero(T.T * J * T - J)
zero((T - I)**3 - 4*n**2 * e1 * e1.T * J)
assert sp.expand(sp.trace(tau(v, J) * tau(w, J)) - 4 + omega**2) == 0
assert sp.factor((T * tau(v, J) - I).det()) == 4*n**2*z**2

# The preceding determinant is the left side of the sandwich.  If B is
# unipotent with rank(B-I)<=2, then adj(B-I)=0 and the rank-one update
# B tau_w^{-1}-I has determinant zero.  Hence z=0; exchanging the two
# positive transvections by the Hurwitz identity gives r=0 as well.
tau_w_inverse = I - w*w.T*J
zero(tau(v, J) * tau(w, J) - tau(w, J) * tau(tau_w_inverse*v, J))

# On e1-perp/e1 the negative unit transvection is followed by the two
# projected positive transvections.  Orthogonality m=0 and unipotence
# therefore force y=q=0 over the reals.
J2 = sp.Matrix([[0, 1], [-1, 0]])
Q0 = sp.Matrix([[1, 0], [1, 1]])
u = sp.Matrix([y, t])
k = sp.Matrix([q, s])
m = y*s - t*q
Q = Q0 * tau(u, J2) * tau(k, J2)
assert sp.expand(sp.trace(Q) - 2 - (y*y + q*q - m*m + m*y*q)) == 0

# Both vectors now lie in span(e1,f2).  Keeping A,H,C formal makes the
# nonregular specialization C=1 independent of a choice of square root.
A, H, C = sp.symbols("A H C", real=True)
model = sp.Matrix([
    [1, 2*n*C-H, A-2*n*H, -2*n],
    [0, 1, -2*n, 0],
    [0, 0, 1, 0],
    [0, 1-C, H-2*n, 1],
])
v0 = sp.Matrix([x, 0, 0, t])
w0 = sp.Matrix([p, 0, 0, s])
zero(T * tau(v0, J) * tau(w0, J) - model.subs({A: x*x+p*p, H: x*t+p*s, C: t*t+s*s}))
R = model - I
zero(R**4)
zero(R**3 - 4*n**2*(1-C)*e1*e1.T*J)

# Nonregular unipotence implies C=1.  The resulting displacement is
# square zero, so it equals its logarithm.  A negative principal minor
# gives one sign of each kind and rank exactly two; neither allowed
# positive rank one nor allowed negative [2,2] is possible.
R1 = R.subs(C, 1)
zero(R1**2)
primitive = S * R1
zero(primitive - primitive.T)
assert sp.factor(primitive.extract([2, 3], [2, 3]).det()) == -4*n**2
assert R1.rank() == 2

# This exact unrestricted rank-one example records why omega(v,w)=0
# must be supplied by the constant-cluster geometry.
v_example = sp.Matrix([n, 1, 0, 0])
w_example = sp.Matrix([-n, 1, 0, -1])
a_example = sp.Matrix([-n, 1, 0, 0])
assert (v_example.T * J * w_example)[0] == -1
zero(T * tau(v_example, J) * tau(w_example, J) - tau(a_example, J))

print("PASS: integral trace, determinant sandwich, quotient trace, cubic,")
print("      square-zero indefinite minor, and unrestricted rank-one example.")
