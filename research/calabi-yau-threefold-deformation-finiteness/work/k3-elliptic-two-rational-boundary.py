"""Exact boundary certificate for one elliptic and two rational centers.

Run with: uv run <path-to-this-file>

The geometric Q_D argument is an input. This script excludes all 28 remaining
P^3 candidates with 0 < p < 1 by rigorous rational interval arithmetic.
"""

from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


@dataclass(frozen=True, order=True)
class Datum:
    k: int
    q: int
    heavy: int
    light: int


def sqrt_interval(value, bits=80):
    """Closed rational interval containing sqrt(value), of width <= 2^-bits."""
    assert value >= 0
    scale = 1 << bits
    floor_scaled_square = value.numerator * scale * scale // value.denominator
    lower_integer = isqrt(floor_scaled_square)
    lower = F(lower_integer, scale)
    if lower * lower == value:
        return lower, lower
    upper = F(lower_integer + 1, scale)
    assert lower * lower < value < upper * upper
    return lower, upper


def coefficient_interval(p, heavy, light):
    """Enclose x=-u_heavy>0 and y=u_light>=0 at the rational point p."""
    assert 0 <= p <= 1 and heavy > 2 and light > 0
    z = p * p
    base = 1 + z
    rx = base * base + (heavy * heavy - 4) * z
    ry = base * base + (light * light - 4) * z
    sx_low, sx_high = sqrt_interval(rx)
    sy_low, sy_high = sqrt_interval(ry)
    x_low = (base + sx_low) / (heavy - 2)
    x_high = (base + sx_high) / (heavy - 2)
    # Rationalized positive root, valid also for light=1 or light=2.
    y_low = (light + 2) * z / (base + sy_high)
    y_high = (light + 2) * z / (base + sy_low)
    return (x_low, x_high), (y_low, y_high)


def norm_interval(p, datum):
    (x_low, x_high), (y_low, y_high) = coefficient_interval(
        p, datum.heavy, datum.light
    )
    return (
        2 * (x_low * x_low + y_low * y_low),
        2 * (x_high * x_high + y_high * y_high),
    )


def bracket_normal_square(datum, steps=30):
    """Bracket the unique p in (0,1) with 2*(x(p)^2+y(p)^2)=k."""
    lower, upper = F(0), F(1)
    assert norm_interval(lower, datum)[1] < datum.k
    assert norm_interval(upper, datum)[0] > datum.k
    for _ in range(steps):
        midpoint = (lower + upper) / 2
        norm_low, norm_high = norm_interval(midpoint, datum)
        if norm_high < datum.k:
            lower = midpoint
        elif norm_low > datum.k:
            upper = midpoint
        else:
            # Covers the possibility that the exact root is a dyadic midpoint.
            # The neighboring quarter points still give a rigorously checked
            # bracket; no equality decision is based on a floating-point value.
            new_lower = (lower + midpoint) / 2
            new_upper = (midpoint + upper) / 2
            assert norm_interval(new_lower, datum)[1] < datum.k
            assert norm_interval(new_upper, datum)[0] > datum.k
            lower, upper = new_lower, new_upper
    assert norm_interval(lower, datum)[1] < datum.k
    assert norm_interval(upper, datum)[0] > datum.k
    return lower, upper


def normal_pairing_interval(datum, p_low, p_high):
    """Enclose q*p-(heavy+2)*x+(light+2)*y-k over the bracket."""
    x_at_low, y_at_low = coefficient_interval(p_low, datum.heavy, datum.light)
    x_at_high, y_at_high = coefficient_interval(p_high, datum.heavy, datum.light)
    lower = (
        datum.q * p_low
        - (datum.heavy + 2) * x_at_high[1]
        + (datum.light + 2) * y_at_low[0]
        - datum.k
    )
    upper = (
        datum.q * p_high
        - (datum.heavy + 2) * x_at_low[0]
        + (datum.light + 2) * y_at_high[1]
        - datum.k
    )
    assert lower <= upper
    return lower, upper


def p3_interior_datum():
    """All P^3 tuples compatible with an interior heavy/light branch."""
    answer = []
    # heavy is a positive multiple of four, so x(p)<=3 and y(p)<=1.
    # Therefore k<=20; equality forces p=1 and is omitted below.
    for k in range(4, 21, 2):
        total = (64 + k - 4) // 2
        for heavy in range(4, total, 4):
            minimum_k = F(8, (heavy - 2) ** 2)
            maximum_k = 2 * F((heavy + 2) ** 2, (heavy - 2) ** 2) + 2
            if not minimum_k < k < maximum_k:
                continue
            for light in range(4, total - heavy, 4):
                q = total - heavy - light
                if q > 0 and q % 4 == 0:
                    answer.append(Datum(k, q, heavy, light))
    return sorted(answer)


def check_boundary(index, volume, k, q, r1, r2, p, u, w):
    """Check the original boundary equations and the stronger Q_D equation."""
    assert q > 0 and r1 > 0 and r2 > 0
    assert all(a % index == 0 for a in (q, r1, r2))
    assert volume == 2 * q + 2 * r1 + 2 * r2 + 4 - k
    assert p <= 1 and u <= 1 and w <= 1
    assert u * u + w * w == F(k, 2)
    assert q * p + (r1 + 2) * u + (r2 + 2) * w == k
    assert -k - q * p**3 - (r1 - 2) * u**3 - (r2 - 2) * w**3 == 0
    for r, coefficient in ((r1, u), (r2, w)):
        assert (
            (r - 2) * coefficient**2
            + 2 * (1 + p * p) * coefficient
            - (r + 2) * p * p
            == 0
        )


def polynomial_add(*polynomials):
    result = [F(0)] * max(map(len, polynomials))
    for polynomial in polynomials:
        for degree, coefficient in enumerate(polynomial):
            result[degree] += coefficient
    return result


def polynomial_square(polynomial):
    result = [F(0)] * (2 * len(polynomial) - 1)
    for a, x in enumerate(polynomial):
        for b, y in enumerate(polynomial):
            result[a + b] += x * y
    return result


def verify_optional_cube_factor():
    # For the root-free P^3 universal datum q=16,r=(4,12), the cubic is
    # -2*t^2*P(t)/(1+t^2)^3. The following exact positive decomposition
    # proves P(t)>0 on the real line.
    first = [23 * x for x in polynomial_square([F(-5, 3), F(-15, 23), F(1)])]
    second = [F(61, 69) * x for x in polynomial_square([F(-69, 61), F(1)])]
    assert polynomial_add(first, second, [F(3832, 549)]) == [
        F(72), F(48), F(-66), F(-30), F(23)
    ]
    assert F(3832, 549) > 0


def main():
    datum_list = p3_interior_datum()
    assert len(datum_list) == 28
    assert sum(d.heavy == 4 for d in datum_list) == 13
    assert sum(d.heavy >= 8 for d in datum_list) == 15
    sign_count = {-1: 0, 1: 0}
    for datum in datum_list:
        p_low, p_high = bracket_normal_square(datum)
        residual_low, residual_high = normal_pairing_interval(datum, p_low, p_high)
        assert residual_high < 0 or residual_low > 0, (
            datum, p_low, p_high, residual_low, residual_high
        )
        sign = 1 if residual_low > 0 else -1
        sign_count[sign] += 1
        print(f"{datum}: exact normal-pairing residual sign {sign:+d}")
    assert sign_count == {-1: 23, 1: 5}

    # Representative endpoint rays, all satisfying the full boundary system.
    check_boundary(4, 64, 4, 16, 4, 12, F(-1), F(1), F(1))
    for r2 in range(3, 22, 3):
        check_boundary(3, 54, 10, 24 - r2, 6, r2, F(1), F(-2), F(1))
    for r2 in range(4, 33, 4):
        check_boundary(4, 64, 20, 36 - r2, 4, r2, F(1), F(-3), F(1))
    verify_optional_cube_factor()
    print("All 28 P^3 candidates with 0<p<1 are excluded by exact rational intervals.")
    print("Endpoint pencil families and the optional positive quartic identity verified.")


if __name__ == "__main__":
    main()
