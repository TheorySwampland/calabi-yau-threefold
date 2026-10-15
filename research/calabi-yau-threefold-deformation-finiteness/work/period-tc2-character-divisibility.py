#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13,<2"]
# ///
"""Batch 36: exact characteristic divisibility for T_n times two transvections.

Theorem.  Let n be a positive integer, let v,w be any integral vectors, and
let B = T_n*tau_v*tau_w, where tau_v = I + v*v.T*J.  Then

    det(B-I) is divisible by 4*n.

Structural proof of divisibility.  Set T0 = I+E42, H = -E14-E23, and
Q = tau_v*tau_w, so T_n = T0*(I+2*n*H).  Since rank(H)=2, the integral
polynomial D(s)=det(T0*(I+s*H)*Q-I) has degree at most two.  Its constant
coefficient vanishes because T0*Q is a product of three transvections.
For v=(a,b,c,d), w=(e,f,g,h), put

    A=ag-ce, P=bg-cf, u=(af-eb,0,-P,A).

Cauchy-Binet applied to the three rank-one factors gives
adj(T0*Q-I)=u*u.T*J, including rank-degenerate cases.  Moreover Q*u=T0*u=u.
Consequently D'(0)=u.T*J*H*u=-2*A*P is even.  Evaluating at s=2*n proves
the divisibility.  The identity below also displays the quadratic
coefficient explicitly.  These arguments do not bound the sizes of v,w.

If B is quasiunipotent and n >= 5, it follows that det(B-I) = 0 and

    charpoly(B) = (z-1)**2 * (z**2-k*z+1),  k in {-2,-1,0,1,2}.

Indeed all four eigenvalues have absolute value one, so |det(B-I)| <= 16.
The nonzero multiples of 4*n exceed this bound when n >= 5.  A symplectic
quartic is reciprocal.  Thus a root at 1 has even multiplicity, and the
remaining integral reciprocal quadratic has unit-circle roots.  Its
coefficient k is an integer in [-2,2].  In particular

    tr(B) in {0,1,2,3,4},  det(B+I) = 4*tr(B).

For the scalar semisimple part -I, charpoly(B) = (z+1)**4 and det(B-I)=16.
Hence n divides 4: only n in {1,2,4} can occur.  This excludes all scalar
-I types asymptotically, including those for which -B is positive regular
unipotent.  The statement does not assert realizability or classify signs
at those three exceptional n.  Primitivity and polarization positivity
are unnecessary for the arithmetic obstruction.

This NEW certificate checks the exact characteristic identities, not the
already established unipotent or square-zero classifications.
"""

from __future__ import annotations

import sympy as sp


def main() -> None:
    n = sp.symbols("n", integer=True, positive=True)
    a, b, c, d, e, f, g, h = sp.symbols("a b c d e f g h", integer=True)
    z = sp.symbols("z")
    J = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
    I = sp.eye(4)
    T = sp.Matrix([[1, 0, 0, -2*n], [0, 1, -2*n, 0], [0, 0, 1, 0], [0, 1, -2*n, 1]])
    v, w = sp.Matrix([a, b, c, d]), sp.Matrix([e, f, g, h])
    tau_v, tau_w = I + v*v.T*J, I + w*w.T*J
    B = T*tau_v*tau_w
    assert T.T*J*T == J
    assert (tau_v.T*J*tau_v - J).applyfunc(sp.expand) == sp.zeros(4)
    assert (tau_w.T*J*tau_w - J).applyfunc(sp.expand) == sp.zeros(4)

    # The four integral quantities needed for the short determinant formula.
    pairing = (v.T*J*w)[0]
    minor13 = a*g - c*e
    minor23 = b*g - c*f
    minor34 = c*h - d*g
    T0 = I.copy()
    T0[3, 1] = 1
    H = sp.zeros(4)
    H[0, 3] = H[1, 2] = -1
    Q = tau_v*tau_w
    u = sp.Matrix([a*f-e*b, 0, -minor23, minor13])
    assert T0*(I+2*n*H) == T
    assert H.rank() == 2
    assert H**2 == sp.zeros(4)
    assert (Q*u-u).applyfunc(sp.expand) == sp.zeros(4, 1)
    assert T0*u == u
    assert ((T0*Q-I).adjugate() - u*u.T*J).applyfunc(sp.expand) == sp.zeros(4)
    assert sp.expand((u.T*J*H*u)[0] + 2*minor13*minor23) == 0
    print("PASS: rank-two perturbation and even first determinant coefficient")

    determinant_quotient = (
        n*(c**2 + g**2 + pairing*c*g - minor34**2 - minor23*minor34)
        - minor13*minor23
    )
    determinant_minus = 4*n*determinant_quotient
    trace = (
        4 + b**2 + f**2 - pairing**2 + pairing*b*f
        + 2*n*(c*(2*d-b) + g*(2*h-f) + pairing*(c*(h-f) + d*g))
    )
    assert sp.expand(sp.trace(B) - trace) == 0
    characteristic = B.charpoly(z).as_expr()
    expected_characteristic = (
        z**4 - trace*z**3 + (determinant_minus + 2*trace - 2)*z**2 - trace*z + 1
    )
    assert sp.expand(characteristic - expected_characteristic) == 0
    assert sp.expand(characteristic.subs(z, 1) - determinant_minus) == 0
    assert sp.expand(characteristic.subs(z, -1) - determinant_minus - 4*trace) == 0
    assert sp.Poly(determinant_quotient, a, b, c, d, e, f, g, h, n).domain == sp.ZZ
    print("PASS: exact trace and reciprocal characteristic polynomial")
    print("PASS: det(B-I) = 4*n times an integral polynomial")
    print("PASS: det(B+I) = det(B-I) + 4*tr(B)")

    # These are the five possible characters after divisibility forces 1
    # into the spectrum.  This finite list follows algebraically; it is not
    # a finite sample of v,w or a claim that each character is realizable.
    for k in range(-2, 3):
        allowed = sp.expand((z-1)**2*(z**2-k*z+1))
        reciprocal_form = z**4-(k+2)*z**3+(2*k+2)*z**2-(k+2)*z+1
        assert sp.expand(allowed - reciprocal_form) == 0
        assert allowed.subs(z, -1) == 4*(k+2)
    exceptional_n = [candidate for candidate in range(1, 5) if 4 % candidate == 0]
    assert exceptional_n == [1, 2, 4]
    print("PASS: five retained quasiunipotent characters for n >= 5")
    print("Scalar -I semisimple part requires n in {1,2,4}; all asymptotic cases excluded.")


if __name__ == "__main__":
    main()
