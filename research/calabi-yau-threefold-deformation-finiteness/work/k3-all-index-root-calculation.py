"""Exact certificates for the all-index three-center arithmetic.

Run with: uv run <path-to-this-file>
"""

from dataclasses import dataclass
from fractions import Fraction
from itertools import count
from math import isqrt


FANO_VOLUME = {
    1: (2, 4, 6, 8, 10, 12, 14, 16, 18, 22),
    2: (8, 16, 24, 32, 40),
    3: (54,),
    4: (64,),
}


@dataclass(frozen=True, order=True)
class Datum:
    index: int
    volume: int
    k: int
    q: int
    r: int


EXPECTED = {
    Datum(1, 18, 4, 9, 1),
    Datum(1, 22, 4, 10, 2),
    Datum(1, 22, 4, 11, 1),
    Datum(1, 22, 6, 12, 1),
    Datum(2, 32, 6, 16, 2),
    Datum(2, 40, 6, 18, 4),
    Datum(2, 40, 6, 20, 2),
    Datum(2, 40, 10, 22, 2),
    Datum(3, 54, 8, 24, 6),
    Datum(3, 54, 8, 27, 3),
    Datum(3, 54, 14, 30, 3),
    Datum(4, 64, 10, 32, 4),
    Datum(4, 64, 18, 36, 4),
}

# Coordinates in the integral basis (H_2, E, R), with J_2 = index * H_2.
ROOT = {
    Datum(1, 18, 4, 9, 1): (-12, 1, 29),
    Datum(1, 22, 4, 10, 2): (-2, 0, 5),
    Datum(1, 22, 4, 11, 1): (1, 0, -3),
    Datum(1, 22, 6, 12, 1): (0, 0, 1),
    Datum(2, 40, 6, 18, 4): (-2, 0, 3),
    Datum(2, 40, 6, 20, 2): (1, 0, -2),
    Datum(2, 40, 10, 22, 2): (1, 0, -2),
    Datum(3, 54, 14, 30, 3): (0, 0, 1),
}
GAP = {
    Datum(2, 32, 6, 16, 2): (4, 16),
    Datum(4, 64, 10, 32, 4): (6, 64),
}
CUBE_ZERO = {
    Datum(3, 54, 8, 24, 6),
    Datum(4, 64, 18, 36, 4),
}


def escape_inequality(k, q, r):
    """q >= k + (r+2)*sqrt(k/2), using integer arithmetic."""
    return q >= k and 2 * (q - k) ** 2 >= (r + 2) ** 2 * k


def enumerate_datum():
    answer = set()
    for index, volumes in FANO_VOLUME.items():
        # At k=20, use the maximal volume and the smallest r. The left
        # side q-k decreases with k, while (r+2)*sqrt(k/2) increases.
        max_q_at_20 = (max(volumes) + 20 - 2) // 2 - index
        assert not escape_inequality(20, max_q_at_20, index)
        for volume in volumes:
            for k in range(4, 20, 2):
                total = (volume + k - 2) // 2
                for r in range(index, total, index):
                    q = total - r
                    if q % index == 0 and escape_inequality(k, q, r):
                        answer.add(Datum(index, volume, k, q, r))
    return answer


def pairing(x, y, datum):
    a, b, c = x
    d, e, f = y
    h = Fraction(datum.volume, datum.index**2)
    e_degree = datum.q // datum.index
    r_degree = datum.r // datum.index
    return (
        h * a * d
        + e_degree * (a * e + b * d)
        + r_degree * (a * f + c * d)
        - 2 * c * f
    )


def isometry_column(datum, u, v):
    """Pell map in (H_2,E,R), computed first in (n,E,R)."""
    i, k, q, s = datum.index, datum.k, datum.q, datum.r + 2
    n = (Fraction(1), Fraction(0), Fraction(0))
    e = (
        Fraction(q * (1 - u), k),
        Fraction(u + 2 * s * v),
        Fraction(-2 * q * v),
    )
    r = (
        Fraction(s * (1 - u), k) + 4 * v,
        Fraction((2 * s * s - 4 * k) * v, q),
        Fraction(u - 2 * s * v),
    )
    h = tuple((-n[j] + e[j] + r[j]) / i for j in range(3))
    return tuple((-i * a, a + b, a + c) for a, b, c in (h, e, r))


def pell_isometry(datum):
    """Find and verify an integral nontrivial Pell power on <H_2,E,R>."""
    for initial_v in count(1):
        initial_u = isqrt(1 + 8 * datum.k * initial_v**2)
        if initial_u**2 - 8 * datum.k * initial_v**2 == 1:
            break
    u, v = 1, 0
    for exponent in range(1, 1001):
        u, v = (
            u * initial_u + 8 * datum.k * v * initial_v,
            u * initial_v + v * initial_u,
        )
        assert u * u - 8 * datum.k * v * v == 1
        column = isometry_column(datum, u, v)
        inverse = isometry_column(datum, u, -v)
        if not all(z.denominator == 1 for c in column + inverse for z in c):
            continue
        for a in range(3):
            for b in range(3):
                e_a = tuple(int(j == a) for j in range(3))
                e_b = tuple(int(j == b) for j in range(3))
                assert pairing(column[a], column[b], datum) == pairing(e_a, e_b, datum)
                assert sum(column[j][a] * inverse[b][j] for j in range(3)) == int(a == b)
        normal = (-datum.index, 1, 1)
        assert tuple(sum(column[j][a] * normal[j] for j in range(3)) for a in range(3)) == normal
        return exponent, u, v
    raise AssertionError("No integral Pell power in the certificate range")


def certify_root_gap(datum, gap, modulus):
    """An exact residue obstruction, not a bounded search for roots."""
    i, q, s = datum.index, datum.q, datum.r + 2
    assert (datum.k - 2) == 2 * i
    assert pairing((-i, 1, 1), (1, 0, 0), datum) == -7
    # D=x*H_2+y*E+z*R, m=n.D. Eliminate y from m=-7x-qy-sz:
    # x^2-2xz-i*z^2-m*x+i=0, and 7x+s*z+m=0 modulo q.
    assert modulus % q == 0
    for m in range(1 - gap, gap):
        for x in range(modulus):
            for z in range(modulus):
                if (7 * x + s * z + m) % q:
                    continue
                polynomial = x * x - 2 * x * z - i * z * z - m * x + i
                assert polynomial % modulus != 0, (datum, m, x, z)
    assert pairing((0, 0, 1), (0, 0, 1), datum) == -2
    assert abs(pairing((-i, 1, 1), (0, 0, 1), datum)) == gap


def limiting_cube(datum):
    """Return A,B for C=A+B*sqrt(k/2), with exact rational coefficients."""
    k, q, r = datum.k, datum.q, datum.r
    d, s = k // 2, r + 2
    a = -k - Fraction(k**3 + 3 * k * s * s * d, q * q)
    b = (r - 2) * d - Fraction(3 * k * k * s + s**3 * d, q * q)
    return a, b


def quadratic_sign(a, b, d):
    """Sign of a+b*sqrt(d); no floating-point comparison."""
    if isqrt(d) ** 2 == d:
        value = a + b * isqrt(d)
        return (value > 0) - (value < 0)
    if a == 0:
        return (b > 0) - (b < 0)
    if b == 0 or (a > 0) == (b > 0):
        return (a > 0) - (a < 0)
    difference = a * a - b * b * d
    if difference == 0:
        return 0
    return ((a > 0) - (a < 0)) * ((difference > 0) - (difference < 0))


def main():
    datum_set = enumerate_datum()
    assert datum_set == EXPECTED
    split = {d for d in datum_set if isqrt(d.k // 2) ** 2 == d.k // 2}
    assert len(split) == 3
    assert set(ROOT) | set(GAP) | split == datum_set
    zeros = set()
    for datum in sorted(datum_set):
        normal = (-datum.index, 1, 1)
        assert pairing(normal, normal, datum) == -datum.k
        if datum in ROOT:
            root = ROOT[datum]
            assert pairing(root, root, datum) == -2
            m = pairing(normal, root, datum)
            assert m * m < 2 * datum.k
            status = f"root={root}, m={m}, Pell={pell_isometry(datum)}"
        elif datum in GAP:
            gap, modulus = GAP[datum]
            certify_root_gap(datum, gap, modulus)
            status = f"exact root gap={gap}, residue modulus={modulus}"
        else:
            status = "split normal complement"
        a, b = limiting_cube(datum)
        sign = quadratic_sign(a, b, datum.k // 2)
        assert sign <= 0
        if sign == 0:
            zeros.add(datum)
        print(f"{datum}: {status}; cube=({a})+({b})*sqrt({datum.k // 2}), sign={sign}")
    assert zeros == CUBE_ZERO and zeros <= split
    print("13 candidates: 8 with small-pairing roots, 3 split, 2 exact root gaps.")
    print("Limiting cube: 11 strictly negative; both zero cases have split normal complement.")


if __name__ == "__main__":
    main()
