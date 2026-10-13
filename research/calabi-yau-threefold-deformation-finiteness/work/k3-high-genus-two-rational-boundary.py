"""Exclude the remaining heavy-conic boundary with two rational centers.

Run: uv run --with sympy work/k3-high-genus-two-rational-boundary.py

Input from the structural volume reduction: J^2=64, JC=d, C^2=c>0,
JA_H=8, JA_L=r, and the three centers are pairwise disjoint.  Here
x denotes the FULL heavy exceptional coefficient a_H, not a_H-1.
Write f=J-bC-xA_H-yA_L and n=J-C-A_H-A_L.  With
T=d-c, B=56-d-r, W=B-10x-(r+2)y, the equation nf=0 gives b=W/T.
The polynomials below are P=T^2 f^2 and Q=T^3 D^3.

At a boundary satisfying D^2=lambda*DS, differentiation on nf=0 gives
grad(Q)=(3*lambda*T/2)*grad(P).  Thus P=Q=0 is a tangency.  The
projective conic P=0 is smooth because n-perpendicular has nondegenerate
signature (1,2).  A tangency has local intersection multiplicity at
least two, so its x-coordinate is a repeated root of Res_y(P,Q).

For all quadratic-in-y cases the leading coefficient of P is a nonzero
constant, so the usual resultant intersection-multiplicity formula has
no leading-coefficient exception.  In the single linear-in-y case,
its two coefficients are coprime in Q[x], so P_y is nonzero at every
finite point of P=0; direct substitution proves the same assertion.

Every repeated resultant root found here is x=0, whereas the required
heavy coefficient is x>1.  No floating-point approximation is used.
"""

from sympy import Poly, QQ, expand, gcd, resultant, symbols


def classify():
    x, y = symbols("x y")
    count = 0
    exceptional = []
    linear_case = []
    for d in range(4, 64, 4):
        for r in range(4, 56 - d, 4):
            # Gram positivity: 2d^2>c(128+8^2+r^2).
            # K=2(d+8+r)-64-c+4 >= 4.
            c_max = min((2 * d * d - 1) // (192 + r * r), 2 * d + 2 * r - 48)
            for c in range(2, c_max + 1, 2):
                count += 1
                T, B = d - c, 56 - d - r
                assert T > 0 and B > 0
                W = B - 10 * x - (r + 2) * y
                P = Poly(expand(
                    T**2 * (64 - 16 * x - 2 * r * y - 2 * x**2 - 2 * y**2)
                    - 2 * d * T * W + c * W**2
                ), y)
                Q = Poly(expand(
                    T**3 * (64 - 24 * x**2 + 6 * x**3 - 3 * r * y**2 + (r - 2) * y**3)
                    - 3 * d * T * W**2 + (d + c) * W**3
                ), y)

                assert Q.degree() == 3 and not Q.LC().has(x)
                if P.degree() == 2:
                    assert not P.LC().has(x) and P.LC() != 0
                else:
                    assert P.degree() == 1
                    leading, constant = [Poly(value, x, domain=QQ) for value in P.all_coeffs()]
                    assert gcd(leading, constant).degree() == 0
                    linear_case.append((d, c, r))

                R = Poly(resultant(P, Q, y), x, domain=QQ)
                assert not R.is_zero
                repeated = gcd(R, R.diff()).monic()
                if repeated.degree() > 0:
                    exceptional.append((d, c, r, repeated.as_expr()))
                    assert repeated.as_expr() == x

    assert count == 92
    assert linear_case == [(28, 2, 24)]
    assert exceptional == [(28, 2, 4, x), (28, 4, 4, x), (28, 6, 4, x)]
    print(f"Local datum count: {count}")
    print(f"Linear-in-y null conic: {linear_case}; coefficient gcd is constant")
    print("Nonconstant monic gcd of resultant and its derivative:")
    for d, c, r, repeated in exceptional:
        print(f"d={d}, c={c}, r_light={r}: {repeated}")
    print("Every possible tangency has x=0, contradicting heavy coefficient x>1.")


if __name__ == "__main__":
    classify()
