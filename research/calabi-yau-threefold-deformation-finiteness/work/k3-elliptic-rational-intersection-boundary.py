"""Exact new boundary calculation for an elliptic and a rational center.

Only the two orders (E,R) and (R,E), with E.R=1, are enumerated.
The adjacent rational-pair certificate is loaded for arithmetic definitions;
its main calculation is not executed.
Run: uv run python work/k3-elliptic-rational-intersection-boundary.py
"""

from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path

helper = run_path(str(Path(__file__).with_name("k3-two-rational-intersection-boundary.py")))
Quadratic = helper["Quadratic"]
FANO_VOLUME = helper["FANO_VOLUME"]


def rational_pair(b1, b2):
    return Quadratic(Q(b1), Q(0), 0), Quadratic(Q(b2), Q(0), 0)


def main():
    survivor = {}
    coarse_rows = boundary_points = 0
    for index, volumes in FANO_VOLUME.items():
        for h in volumes:
            for c1, c2 in ((0, -2), (-2, 0)):
                for d1 in range(index, h, index):
                    for d2 in range(index, h-d1+1, index):
                        total = d1+d2
                        depth = 2*total-h
                        if depth < 4:
                            continue
                        coarse_rows += 1
                        p, q, r = d1-c1-1, d2-c2-1, h-total
                        pair = []
                        if p == 0:
                            # Necessarily E first with d_E=1. Here q>0.
                            b2 = Q(r, q)
                            denominator = 2*(d1-b2)
                            # depth>=4 implies b2<1=d1, so no zero divisor is lost.
                            assert denominator > 0
                            b1 = (h-2*d2*b2+c2*b2*b2)/denominator
                            pair.append(rational_pair(b1, b2))
                        else:
                            aa = c1*q*q+c2*p*p-2*q*p
                            bb = 2*d1*q*p-2*d2*p*p-2*c1*r*q+2*r*p
                            cc = h*p*p-2*d1*r*p+c1*r*r
                            if aa == 0:
                                assert bb != 0
                                b2 = Q(-cc, bb)
                                pair.append(rational_pair((r-q*b2)/p, b2))
                            else:
                                discriminant = bb*bb-4*aa*cc
                                if discriminant < 0:
                                    continue
                                for root_sign in ((1,) if discriminant == 0 else (-1, 1)):
                                    b2 = Quadratic(Q(-bb, 2*aa), Q(root_sign, 2*aa), discriminant)
                                    pair.append(((r-q*b2)/p, b2))
                        for b1, b2 in pair:
                            if min(b2.sign(), (b1-b2).sign()) < 0:
                                continue
                            if (d1-c1*b1-b2).sign() < 0 or (d2-b1-c2*b2).sign() < 0:
                                continue
                            boundary_points += 1
                            cube = (
                                h-3*d1*b1**2-3*d2*b2**2
                                +(d1+c1)*b1**3+(d2+c2)*b2**3
                                +b2**2*(3*b1-b2)
                            )
                            # A perpendicular null limit of actual ample classes has D^3=0.
                            if cube.sign() != 0:
                                continue
                            mixed = (
                                2*d1*b1-(d1+c1)*b1**2-b2**2,
                                2*b2*(d2-b1)-(d2+c2-1)*b2**2,
                                h-d1*b1**2-d2*b2**2,
                            )
                            if min(value.sign() for value in mixed) < 0:
                                continue
                            row = index, h, c1, c2, d1, d2, depth
                            survivor[row] = b1.rational(), b2.rational()

    expected = {}
    for index, volumes in FANO_VOLUME.items():
        for h in volumes:
            if h % 4 == 0:
                degree = h//4
                if degree % index == 0 and (degree+2) % index == 0:
                    expected[(index, h, 0, -2, degree, degree+2, 4)] = (Q(2), Q(0))
    expected[(3, 54, -2, 0, 6, 27, 12)] = (Q(3), Q(0))
    expected[(4, 64, -2, 0, 4, 40, 24)] = (Q(4), Q(0))
    assert survivor == expected
    print("coarse rows", coarse_rows, "boundary points", boundary_points)
    for row, coefficients in survivor.items():
        print("integral null endpoint", row, "(b1,b2)", coefficients)
    print("PASS:", len(survivor), "integral endpoints; no interior endpoint survives")


if __name__ == "__main__":
    main()
