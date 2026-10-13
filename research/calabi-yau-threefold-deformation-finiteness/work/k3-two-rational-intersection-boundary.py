"""Exact boundary certificate for two intersecting rational K3 centers.

This is a new sequential-center calculation.  The inputs are the Picard-one
Fano index/volume list, C_1^2=C_2^2=-2, C_1.C_2 in {1,2}, n^2<=-4,
and the closure b_1>=b_2>=0 of the actual proximity chamber.

Every arithmetic operation and sign decision uses integers and Fractions.
Run: uv run python work/k3-two-rational-intersection-boundary.py
"""

from dataclasses import dataclass
from fractions import Fraction as Q
from math import isqrt


@dataclass(frozen=True)
class Quadratic:
    """The real number a+b*sqrt(rad), with exact sign comparison."""

    a: Q
    b: Q
    rad: int

    def _coerce(self, value):
        return value if isinstance(value, Quadratic) else Quadratic(Q(value), Q(0), self.rad)

    def __add__(self, other):
        other = self._coerce(other)
        assert self.rad == other.rad
        return Quadratic(self.a + other.a, self.b + other.b, self.rad)

    __radd__ = __add__

    def __neg__(self):
        return Quadratic(-self.a, -self.b, self.rad)

    def __sub__(self, other):
        return self + (-self._coerce(other))

    def __rsub__(self, other):
        return self._coerce(other) - self

    def __mul__(self, other):
        other = self._coerce(other)
        assert self.rad == other.rad
        return Quadratic(
            self.a * other.a + self.b * other.b * self.rad,
            self.a * other.b + self.b * other.a,
            self.rad,
        )

    __rmul__ = __mul__

    def __truediv__(self, other):
        return self * Q(1, other)

    def __pow__(self, exponent):
        assert exponent >= 0
        answer = self._coerce(1)
        for _ in range(exponent):
            answer = answer * self
        return answer

    def sign(self):
        def sign(value):
            return (value > 0) - (value < 0)

        if self.b == 0 or self.rad == 0:
            return sign(self.a)
        if self.a == 0:
            return sign(self.b)
        if sign(self.a) == sign(self.b):
            return sign(self.a)
        return sign(self.a) * sign(self.a**2 - self.b**2 * self.rad)

    def rational(self):
        root = isqrt(self.rad)
        if root * root == self.rad:
            return self.a + self.b * root
        return self.a if self.b == 0 else None


FANO_VOLUME = {
    1: (*range(2, 20, 2), 22),
    2: tuple(range(8, 41, 8)),
    3: (54,),
    4: (64,),
}


def main():
    interior = {}
    endpoint = {}
    coarse_rows = 0
    boundary_points = 0
    for index, volumes in FANO_VOLUME.items():
        for h in volumes:
            for incidence in (1, 2):
                for d1 in range(index, h, index):
                    for d2 in range(index, h - d1, index):
                        total = d1 + d2
                        normal_depth = 2 * total + 4 - 2 * incidence - h
                        if normal_depth < 4:
                            continue
                        coarse_rows += 1
                        p, q, r = d1 + 2 - incidence, d2 + 2 - incidence, h - total
                        # n.f=0 gives b1=(r-q*b2)/p.  The following is p^2*f^2.
                        aa = -2 * (q*q + p*p + incidence*q*p)
                        bb = 2*d1*q*p - 2*d2*p*p + 4*r*q + 2*incidence*r*p
                        cc = h*p*p - 2*d1*r*p - 2*r*r
                        discriminant = bb*bb - 4*aa*cc
                        if discriminant < 0:
                            continue
                        for root_sign in ((1,) if discriminant == 0 else (-1, 1)):
                            b2 = Quadratic(Q(-bb, 2*aa), Q(root_sign, 2*aa), discriminant)
                            b1 = (r - q*b2) / p
                            if min(b2.sign(), (b1-b2).sign()) < 0:
                                continue
                            if (d1 + 2*b1 - incidence*b2).sign() < 0:
                                continue
                            if (d2 + 2*b2 - incidence*b1).sign() < 0:
                                continue
                            boundary_points += 1
                            cube = (
                                h - 3*d1*b1**2 - 3*d2*b2**2
                                + (d1-2)*b1**3 + (d2-2)*b2**3
                                + incidence*b2**2*(3*b1-b2)
                            )
                            if cube.sign() < 0:
                                continue
                            row = index, h, incidence, d1, d2, normal_depth
                            mixed = (
                                2*d1*b1 - (d1-2)*b1**2 - incidence*b2**2,
                                2*b2*(d2-incidence*b1) - (d2-2-incidence)*b2**2,
                                h - d1*b1**2 - d2*b2**2,
                            )
                            if b2.sign() == 0:
                                endpoint[row] = (b1.rational(), cube.rational())
                            else:
                                interior[row] = (b1, b2, cube, mixed)

    expected_interior = {
        (4, 64, 1, 8, 28, 10),
        (4, 64, 2, 8, 28, 8),
        (4, 64, 2, 8, 32, 16),
    }
    assert set(interior) == expected_interior
    mixed_survivor = []
    for row, (b1, b2, cube, mixed) in interior.items():
        signs = tuple(value.sign() for value in mixed)
        print("interior", row, "mixed signs", signs)
        if min(signs) >= 0:
            mixed_survivor.append(row)
            assert b1.rational() == Q(7, 3) and b2.rational() == Q(1, 3)
            assert cube.rational() == Q(8, 3)
            _, h, incidence, d1, d2, _ = row
            # Here C1 is a plane conic in P3, so H-C1 is an effective residual conic.
            residual_pairing = (h-d1*b1-d2*b2)/4 - (d1+2*b1-incidence*b2)
            assert residual_pairing.rational() == -3
            print("residual conic pairing", residual_pairing.rational())
    assert mixed_survivor == [(4, 64, 2, 8, 28, 8)]
    expected_endpoint = {
        (3, 54, 1, 6, 27, 14): (Q(3), Q(0)),
        (3, 54, 2, 6, 30, 18): (Q(3), Q(0)),
        (4, 64, 1, 4, 40, 26): (Q(4), Q(0)),
        (4, 64, 2, 4, 44, 32): (Q(4), Q(0)),
    }
    assert endpoint == expected_endpoint
    print("coarse rows", coarse_rows, "boundary points", boundary_points)
    for row, values in endpoint.items():
        print("pencil endpoint", row, "(b1,cube)", values)
    print("PASS: no interior nef boundary survives; precisely four integral pencil endpoints")


if __name__ == "__main__":
    main()
