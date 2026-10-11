"""Exact Hilbert-numerator constraints on the low-Chern numerical ray.

Run with: uv run research/calabi-yau-threefold-deformation-finiteness/work/low-chern-syzygy-calculation.py
"""

from math import comb


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def forced_linear_betti(n, k):
    """The forced beta_(k-1,k) if property N_(k-2) holds."""
    b = 4 * n + 16
    return (
        n * choose(n, k - 1)
        - choose(n, k)
        - b * choose(n, k - 2)
        + n * choose(n, k - 3)
        - choose(n, k - 4)
    )


def main():
    print("n  quadrics  first_negative_k  forced_value  maximal_possible_p")
    for n in (29, 32, 39, 46, 53, 60, 102, 1000):
        first = next(k for k in range(2, n + 3) if forced_linear_betti(n, k) < 0)
        print(n, forced_linear_betti(n, 2), first, forced_linear_betti(n, first), first - 3)

    # Check the factored closed expression without floating-point arithmetic.
    for n in (29, 32, 39, 46, 1000):
        denominator = (n + 1) * (n + 2) * (n + 3) * (n + 4)
        for k in range(2, n + 3):
            numerator = (
                comb(n + 4, k)
                * (k - 1)
                * (n + 3 - k)
                * (
                    (n + 1) * (n + 2) * (n + 4)
                    - 6 * (n + 3) * k * (n + 4 - k)
                )
            )
            assert numerator == denominator * forced_linear_betti(n, k)


if __name__ == "__main__":
    main()
