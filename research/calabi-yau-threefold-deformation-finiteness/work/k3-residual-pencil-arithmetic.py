"""Exact residual single-center endpoint arithmetic.

The coarse equation is 4*d**3 = h*(d+c)**2, with r=2*d/(d+c)>1.
The new weighted-genus argument additionally forces F*C2=d*(r-1)**2/9.
Since denominator(r)*F is integral, denominator(r)*(F*C2) is integral.
No existence assertion is made for the coarse numerical rows.
"""

from fractions import Fraction


FANO_VOLUME = {
    1: (2, 4, 6, 8, 10, 12, 14, 16, 18, 22),
    2: (8, 16, 24, 32, 40),
    3: (54,),
    4: (64,),
}


def endpoint():
    for index, volume in FANO_VOLUME.items():
        for h in volume:
            for d in range(index, h, index):
                for c in range(-2, d, 2):
                    if d + c <= 0 or 4 * d**3 != h * (d + c) ** 2:
                        continue
                    r = Fraction(2 * d, d + c)
                    pairing = d * (r - 1) ** 2 / 9
                    yield index, h, d, c, r, pairing


if __name__ == "__main__":
    row = tuple(endpoint())
    survivor = tuple(
        datum for datum in row
        if (datum[4].denominator * datum[5]).denominator == 1
    )
    for datum in row:
        print(datum, "integral compatible:", datum in survivor)
    assert len(row) == 14
    assert survivor == ((4, 64, 4, -2, Fraction(4), Fraction(4)),)
    print("PASS: 14 coarse endpoints; only the P3 line endpoint survives")
