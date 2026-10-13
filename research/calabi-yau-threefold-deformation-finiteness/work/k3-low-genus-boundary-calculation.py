"""Exact arithmetic for k3-low-genus-boundary.md.

Run with: uv run <path-to-this-file>
"""

from fractions import Fraction


FANO_DEGREE = (2, 4, 6, 8, 10, 12, 14, 16, 18, 22)
ROOT = {
    (4, 9, 1): (12, -11, 17),
    (4, 11, 1): (12, -9, 17),
    (4, 10, 2): (2, -2, 3),
    (6, 12, 1): (1, -1, 2),
}


def pairing(x, y, k, q, r):
    a, b, c = x
    d, e, f = y
    s = r + 2
    return -k * a * d - q * (a * e + b * d) - s * (a * f + c * d) - 2 * c * f


def pell_isometry(k, q, r):
    """Find a positive Pell power integral in the original lattice basis."""
    s = r + 2
    initial_u, initial_v = (17, 3) if k == 4 else (7, 1)
    u, v = 1, 0
    for exponent in range(1, 101):
        u, v = u * initial_u + 8 * k * v * initial_v, u * initial_v + v * initial_u
        assert u * u - 8 * k * v * v == 1
        column = (
            (1, 0, 0),
            (Fraction(q * (1 - u), k), u + 2 * s * v, -2 * q * v),
            (Fraction(s * (1 - u), k) + 4 * v, Fraction((2 * s * s - 4 * k) * v, q), u - 2 * s * v),
        )
        if all(Fraction(value).denominator == 1 for vector in column for value in vector):
            for i in range(3):
                for j in range(3):
                    basis_i = tuple(int(a == i) for a in range(3))
                    basis_j = tuple(int(a == j) for a in range(3))
                    assert pairing(column[i], column[j], k, q, r) == pairing(basis_i, basis_j, k, q, r)
            return exponent, u, v
    raise AssertionError("No integral Pell power found in the certificate range")


escape = set()
for k in range(4, 21, 2):
    for h in FANO_DEGREE:
        total_degree = (h + k - 2) // 2
        for r in range(1, total_degree):
            q = total_degree - r
            s = r + 2
            # Equivalent to q >= k + s * sqrt(k / 2), without floating point.
            if q >= k and 2 * (q - k) ** 2 >= s * s * k:
                escape.add((k, q, r))

assert escape == set(ROOT)
for datum in sorted(escape):
    k, q, r = datum
    root = ROOT[datum]
    assert pairing(root, root, k, q, r) == -2
    assert pairing((1, 0, 0), root, k, q, r) == 0
    h = pairing((-1, 1, 1), (-1, 1, 1), k, q, r)
    assert h == 2 * q + 2 * r + 2 - k and h in FANO_DEGREE
    print(f"{datum}: h2={h}, root={root}, integral Pell power={pell_isometry(k, q, r)}")

print("Exactly four allowed escape types; every perpendicular root and Pell isometry verified.")
