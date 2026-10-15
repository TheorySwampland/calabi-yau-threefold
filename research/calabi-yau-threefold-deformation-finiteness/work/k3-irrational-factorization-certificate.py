"""Exact finite certificate for the negative-normal rank-three branch.

Run with: uv run work/k3-irrational-factorization-certificate.py
All arithmetic is integral.  The companion Markdown note proves the finite
range and the coefficient identities used here.
"""

from __future__ import annotations

import json
from math import isqrt


FIRST_TRIPLES = (
    (8, 2, 0), (16, 4, 0), (64, 36, 18), (24, 6, 0),
    (54, 24, 8), (64, 28, 8), (32, 8, 0), (24, 2, -2),
    (64, 24, 4), (54, 18, 2), (40, 10, 0), (64, 24, 6),
    (32, 4, -2), (54, 15, 0), (32, 2, -2), (40, 6, -2),
    (54, 12, -2), (40, 4, -2), (54, 12, 0), (64, 16, 0),
    (40, 2, -2), (64, 12, -2), (64, 12, 0), (54, 6, -2),
    (64, 8, -2), (54, 3, -2), (64, 4, -2),
    # Additional smooth-curve blowdown markings of the same rank-two Fanos.
    (64, 20, 0), (64, 20, 2), (64, 16, -2), (54, 9, -2),
)


def multiply(left: list[int], right: list[int]) -> list[int]:
    product = [0] * (len(left) + len(right) - 1)
    for i, value in enumerate(left):
        for j, other in enumerate(right):
            product[i + j] += value * other
    return product


def cubic_coefficient(
    j: int, b: int, c1: int, a: int, kappa: int, c2: int,
    first: tuple[int, int, int], second: tuple[int, int, int],
) -> list[int]:
    """Coefficients of T(first*X + second*Y), in X^3,...,Y^3 order."""
    u, v, w = ([first[i], second[i]] for i in range(3))
    result = [0, 0, 0, 0]
    terms = (
        (j, u, u, u), (3 * b, u, u, v), (3 * c1, u, v, v),
        (-(b + 2 * c1), v, v, v), (-3 * a, u, w, w),
        (-3 * kappa, v, w, w), (-(a + c2), w, w, w),
    )
    for scalar, left, middle, right in terms:
        coefficients = multiply(multiply(left, middle), right)
        result = [old + scalar * new for old, new in zip(result, coefficients)]
    return result


def direct_remainder(
    j: int, b: int, c1: int, a: int, kappa: int, c2: int, k: int,
) -> tuple[int, int, int]:
    """Full cubic/quadratic divisibility test in an explicit basis of n-perp."""
    t = a - j
    q0 = k * (t * t + j * k)
    q1 = k * (k * b - t * (b - kappa))
    q2 = k * (k * c1 + (b - kappa) ** 2)
    first = (k - t, 0, t)
    second = (b - kappa, k, -(b - kappa))
    aa, bb, cc, dd = cubic_coefficient(j, b, c1, a, kappa, c2, first, second)
    remainder1 = cc * q0 * q0 - aa * q0 * q2 - 2 * q1 * (bb * q0 - 2 * aa * q1)
    remainder2 = dd * q0 * q0 - q2 * (bb * q0 - 2 * aa * q1)
    return remainder1, remainder2, q1 * q1 - q0 * q2


def certificate() -> dict:
    assert len(FIRST_TRIPLES) == len(set(FIRST_TRIPLES)) == 31
    total = {
        "first_triple_count": 31,
        "k_count_per_triple": 32,
        "degree_values": 0,
        "p_zero_values": 0,
        "square_values": 0,
        "integral_center_candidates": 0,
        "rational_factorizations": [],
        "irrational_factorizations": [],
        "row": [],
    }
    for h, d1, c1 in FIRST_TRIPLES:
        j = h - 2 * d1 + c1
        b = d1 - c1
        g = b * b - j * c1
        assert j > 0 and g > 0
        w = b * (b + j) ** 2 - g * (3 * b + 2 * j)
        row = {"first_triple": [h, d1, c1], "degree_values": 0, "center_candidates": 0}
        for k in range(2, 65, 2):
            for a in range(j + k + 1, (27 * k + 11 * j) // 9 + 1):
                total["degree_values"] += 1
                row["degree_values"] += 1
                t = a - j
                ss = t * t + j * k
                pp = t**3 - 3 * k * t * t - 3 * j * k * t + j * k * k
                rr = t**3 - 3 * k * t * t - 2 * j * k * k
                if pp == 0:
                    total["p_zero_values"] += 1
                    assert rr != 0  # H2=-g*S*R cannot vanish in this branch.
                    continue
                if pp > 0 or rr > 0:
                    continue
                numerator = g * ss * rr
                if numerator % pp:
                    continue
                y_squared = numerator // pp
                if y_squared < 0:
                    continue
                root = isqrt(y_squared)
                if root * root != y_squared:
                    continue
                total["square_values"] += 1
                for y in ({root, -root} if root else {0}):
                    if g * ss - y * y <= 0:
                        continue
                    if (a * b + y) % j:
                        continue
                    kappa = (a * b + y) // j
                    if kappa <= 0:
                        continue
                    c2 = 2 * a - j - k
                    d2 = a + kappa
                    assert c2 >= -2 and c2 % 2 == 0 and d2 > 0
                    total["integral_center_candidates"] += 1
                    row["center_candidates"] += 1
                    h2 = pp * y * y - g * ss * rr
                    j3 = (
                        (t * t - 2 * k * t - j * k) * y**3 + b * h2
                        - g * t * (t**3 + 3 * j * k * t - 2 * j * k * k) * y
                        + k * ss * ss * w
                    )
                    remainder1, remainder2, discriminant = direct_remainder(
                        j, b, c1, a, kappa, c2, k,
                    )
                    # Independently expand the original intersection cubic at
                    # every integral candidate; no resultant sufficiency assumed.
                    assert remainder1 * j == -(k**4) * h2
                    assert remainder2 * j * j == -(k**4) * j3
                    if remainder1 or remainder2:
                        continue
                    assert discriminant > 0
                    record = {
                        "first_triple": [h, d1, c1], "k": k,
                        "a": a, "kappa": kappa, "d2": d2, "c2": c2,
                        "quadratic_discriminant": discriminant,
                    }
                    square = isqrt(discriminant)
                    key = "rational_factorizations" if square * square == discriminant else "irrational_factorizations"
                    total[key].append(record)
        total["row"].append(row)
    return total


if __name__ == "__main__":
    result = certificate()
    print(json.dumps(result, indent=2))
    raise SystemExit(bool(result["irrational_factorizations"]))
