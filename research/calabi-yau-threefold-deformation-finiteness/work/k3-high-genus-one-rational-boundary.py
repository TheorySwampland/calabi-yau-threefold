"""Exact classification with one positive-square and one rational center.

Let J be the Fano anticanonical polarization, C^2=c>0, A^2=-2,
CA=0, J^2=h, JC=d, JA=r, and n=J-C-A.  This certificate treats
the residual range d+r<h and n^2=-K with K>=4.  The rank-three
restriction lattice has signature (1,2), so

    2*d^2 > c*(r^2+2*h).

For f=J-b*C-a*A, the perpendicular equation gives

    b=(h-d-r-(r+2)*a)/(d-c).

The denominator is positive: the Gram inequality and d<h imply
c<d^2/h<d.  Substitution turns f^2=0 and the blowup cubic D^3=0
into explicit polynomials P(a), Q(a) of degrees at most two and
three.  Exact polynomial division leaves a nonzero remainder in
every quadratic case.  Thus every common root is rational and can
be found by a linear equation.  No numerical root approximation is
used, and no Hodge-index condition on the limiting cubic form is
needed beyond the necessary cubic vanishing itself.

The only survivors are the ordinary rational pencil rays:
quadric: h=54,d=24,r=6,c=2 or 4,a=3,b=0;
projective space: h=64,d=36,r=4,c=2,4,...,14,a=4,b=0.
This is a necessary local numerical classification, not an existence
claim for every listed marked block.
"""

from collections import Counter
from fractions import Fraction


FANO_VOLUME = {
    1: (*range(2, 20, 2), 22),
    2: tuple(range(8, 41, 8)),
    3: (54,),
    4: (64,),
}


def trim(polynomial):
    """Remove zero leading coefficients; coefficients have ascending order."""
    polynomial = list(polynomial)
    while len(polynomial) > 1 and polynomial[-1] == 0:
        polynomial.pop()
    return polynomial


def remainder(dividend, divisor):
    dividend = trim(list(map(Fraction, dividend)))
    divisor = trim(list(map(Fraction, divisor)))
    if not any(divisor):
        raise ValueError("Zero polynomial divisor")
    while len(dividend) >= len(divisor) and any(dividend):
        factor = dividend[-1] / divisor[-1]
        shift = len(dividend) - len(divisor)
        for exponent, coefficient in enumerate(divisor):
            dividend[exponent + shift] -= factor * coefficient
        dividend = trim(dividend)
    return dividend


def evaluate(polynomial, value):
    return sum(coefficient * value**exponent for exponent, coefficient in enumerate(polynomial))


def classify():
    count = Counter()
    survivor = []
    unresolved = []

    for index, volumes in FANO_VOLUME.items():
        for h in volumes:
            for d in range(index, h, index):
                for r in range(index, h - d, index):
                    # c is positive and even.  Both bounds are necessary:
                    # strict Gram positivity, and K=2d+2r-h-c+2 >= 4.
                    c_max = min(
                        (2 * d * d - 1) // (r * r + 2 * h),
                        2 * d + 2 * r - h - 2,
                    )
                    for c in range(2, c_max + 1, 2):
                        K = 2 * d + 2 * r - h - c + 2
                        B, T, z = h - d - r, d - c, r + 2
                        count[index] += 1
                        assert B > 0 and T > 0 and K >= 4

                        # P=T^2*f^2, with b=(B-z*a)/T.
                        P = trim([
                            h * T**2 - 2 * d * B * T + c * B**2,
                            2 * d * z * T - 2 * c * B * z - 2 * r * T**2,
                            c * z**2 - 2 * T**2,
                        ])
                        # Q=T^3*D^3, using E_C^3=-(d+c), E_A^3=-(r-2).
                        Q = trim([
                            h * T**3 - 3 * d * B**2 * T + (d + c) * B**3,
                            6 * d * B * z * T - 3 * (d + c) * B**2 * z,
                            -3 * d * z**2 * T + 3 * (d + c) * B * z**2 - 3 * r * T**3,
                            -(d + c) * z**3 + (r - 2) * T**3,
                        ])
                        if not any(P):
                            unresolved.append((index, h, d, c, r, "zero null polynomial"))
                            continue
                        if len(P) == 1:
                            continue
                        if len(P) == 2:
                            a = -Fraction(P[0], P[1])
                        else:
                            R = remainder(Q, P)
                            if not any(R):
                                unresolved.append((index, h, d, c, r, "quadratic common factor"))
                                continue
                            if len(R) == 1:
                                continue
                            a = -R[0] / R[1]

                        if evaluate(P, a) != 0 or evaluate(Q, a) != 0:
                            continue
                        b = (B - z * a) / T
                        if a < 0 or b < 0 or d - c * b <= 0:
                            continue
                        survivor.append((index, h, d, c, r, K, a, b))

    assert not unresolved, unresolved
    expected = [
        (3, 54, 24, c, 6, 8 - c, Fraction(3), Fraction(0))
        for c in (2, 4)
    ] + [
        (4, 64, 36, c, 4, 18 - c, Fraction(4), Fraction(0))
        for c in range(2, 16, 2)
    ]
    assert survivor == expected, survivor
    print(f"Local datum count: {sum(count.values())}; by index: {dict(count)}")
    print("Quadratic common factors or unresolved cases: 0")
    print(f"Surviving rays: {len(survivor)}")
    print("Columns: index, h, d, c, r, K, a, b")
    for row in survivor:
        print(", ".join(str(value) for value in row))
    print("Every survivor is rational and has b=0, hence lambda=0.")


if __name__ == "__main__":
    classify()
