"""Batch 34: exact middle-triangle profile; no search or old certificate."""

import sympy as sp

I2 = sp.eye(2)
J2 = sp.Matrix([[0, 1], [-1, 0]])
S2 = -J2
p, q = sp.symbols("p q", real=True)


def tau2(v):
    v = sp.Matrix(v)
    return I2 + v * (v.T * J2)


K = sp.Matrix([[0, 1], [-1, 1]])
C = tau2([p, q])
norm = p**2 - p*q + q**2
assert sp.expand(sp.trace(K * C)) == 1 - norm
assert K**6 == I2

# Norm <= 3 implies |p|,|q| <= 2; this finite enumeration is exhaustive.
norm_shell = {}
for value in (1, 2, 3):
    norm_shell[value] = {
        (a, b) for a in range(-2, 3) for b in range(-2, 3)
        if a*a - a*b + b*b == value
    }
assert norm_shell[2] == set()
assert norm_shell[1] == {
    (1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1)
}
assert norm_shell[3] == {
    (1, -1), (-1, 1), (1, 2), (-1, -2), (2, 1), (-2, -1)
}
for value, vector in [(1, sp.Matrix([1, 0])), (3, sp.Matrix([1, -1]))]:
    orbit = {tuple(K**j * vector) for j in range(6)}
    assert orbit == norm_shell[value]

C1 = tau2([1, 0])
L1 = (K * C1).inv()
assert L1 == sp.Matrix([[0, -1], [1, 0]])
assert L1**4 == I2 and L1**2 == -I2
C3 = tau2([1, -1])
L3 = (K * C3).inv()
assert L3 == sp.Matrix([[-1, 0], [3, -1]])
Nd = tau2([0, 1]) - I2
assert L3 == -(I2 + 3*Nd)
assert L3**2 == I2 + 6*Nd
assert L3.inv()**2 == I2 - 6*Nd
assert S2 * (L3**2 - I2) == sp.diag(6, 0)
assert S2 * (L3.inv()**2 - I2) == sp.diag(-6, 0)

# Signed finite Hodge weights, using i*S(z,conjugate(z)) > 0 in E^{2,1}.
zK = sp.Matrix([1, (1-sp.sqrt(3)*sp.I)/2])
zL1 = sp.Matrix([1, -sp.I])
assert sp.simplify(K*zK - ((1-sp.sqrt(3)*sp.I)/2)*zK) == sp.zeros(2, 1)
assert L1*zL1 == sp.I*zL1
assert sp.simplify((sp.I*zK.T*S2*sp.conjugate(zK))[0]) == sp.sqrt(3)
assert (sp.I*zL1.T*S2*sp.conjugate(zL1))[0] == 2

# The rank-four projection onto the canonical unimodular finite plane.
I4 = sp.eye(4)
J4 = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1],
                [-1, 0, 0, 0], [0, -1, 0, 0]])
e1, e2, f1, f2 = [I4[:, j] for j in range(4)]
w, d = e2 + 3*f1, f2
x, y, z, t = sp.symbols("x y z t")
u = sp.Matrix([x, y, z, t])
uF = y*w + (t-3*x)*d
uE = u-uF


def tau4(v):
    return I4 + v*(v.T*J4)


K4 = tau4(w)*tau4(d)
assert K4*uE == uE
assert sp.simplify(tau4(u)*uE-uE) == sp.zeros(4, 1)
for v in (w, d):
    difference = tau4(u)*v-tau4(uF)*v
    assert sp.simplify(difference-uE*(uF.T*J4*v)[0]) == sp.zeros(4, 1)
assert sp.expand(sp.trace(K4*tau4(u)) - (3-(y*y-y*(t-3*x)+(t-3*x)**2))) == 0

# Parabolic degree and local zero arithmetic.
a = sp.Rational(5, 6)
for eta, b, node_zero, remaining in [
    (sp.Rational(1, 4), sp.Rational(1, 12), sp.Rational(1, 2), sp.Rational(3, 4)),
    (sp.Rational(1, 2), sp.Rational(1, 3), sp.Integer(0), sp.Rational(1, 2)),
]:
    assert b-a-eta == -1
    assert 1-2*b == sp.Rational(1, 3)+node_zero
    assert sp.Rational(5, 6)-b == remaining

print("PASS: integral finite-plane quotient; exact norm 1/3 classification;")
print("      finite Hodge weights 5/6 and 1/4; negative-unipotent sign reversal;")
print("      sharp middle degrees 1/12 and 1/3 and TC2 energy remainders.")
