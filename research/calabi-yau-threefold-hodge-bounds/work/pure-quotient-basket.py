"""Exact necessary baskets for a purely nonsymplectic CY3 quotient.

Run with: uv run python research/calabi-yau-threefold-hodge-bounds/work/pure-quotient-basket.py
The geometric hypotheses and derivation are in pure-nonsymplectic-quotient-residual.md.
This enumerates necessary numerical data; it does not establish realizability.
"""

from fractions import Fraction
from math import lcm


def enumerate_baskets(index=2, remaining=Fraction(24), basket=()):
    """Enumerate every multiset with sum (r - 1/r) = 24."""
    if remaining == 0:
        yield basket
        return
    if index > 24 or remaining < Fraction(3, 2):
        return
    charge = Fraction(index * index - 1, index)
    for count in range(int(remaining // charge) + 1):
        new_basket = basket + (((index, count),) if count else ())
        yield from enumerate_baskets(
            index + 1, remaining - count * charge, new_basket
        )


def fixed_count(basket, group_order, subgroup_order):
    """Count upstairs points fixed by a generator of the specified subgroup."""
    return sum(
        count * (group_order // index)
        for index, count in basket
        if index % subgroup_order == 0
    )


def main():
    baskets = list(enumerate_baskets())
    assert len(baskets) == 11
    residual = {}
    rejected = []
    for basket in baskets:
        assert sum(Fraction(r * r - 1, r) * c for r, c in basket) == 24
        order = max(r for r, _ in basket)
        # The generator has a fixed point, so some stabilizer equals the group.
        if any(order % r for r, _ in basket):
            rejected.append((basket, "no full stabilizer for the required order"))
            continue
        assert lcm(*(r for r, _ in basket)) == order
        if order % 2 == 0 and fixed_count(basket, order, 2) != 16:
            rejected.append((basket, "involution does not have sixteen fixed points"))
            continue
        assert order not in residual
        residual[order] = basket

    expected = {
        2: ((2, 16),),
        3: ((3, 9),),
        4: ((2, 6), (4, 4)),
        5: ((5, 5),),
        6: ((2, 5), (3, 4), (6, 1)),
        8: ((2, 3), (4, 1), (8, 2)),
        10: ((2, 3), (5, 2), (10, 1)),
        12: ((2, 2), (3, 2), (4, 1), (12, 1)),
    }
    assert residual == expected
    for order, basket in sorted(residual.items()):
        for prime, number in ((2, 16), (3, 9), (5, 5)):
            if order % prime == 0:
                assert fixed_count(basket, order, prime) == number
        correction = order * sum(Fraction(r - 1, r) * c for r, c in basket)
        assert correction.denominator == 1
        rank_one_offset = 1 - 2 * order + correction / 2
        assert rank_one_offset.denominator == 1
        print(
            f"n={order:2d}; basket={basket}; "
            f"Fix(generator)={fixed_count(basket, order, order)}; "
            f"C_n={int(correction)}; rank-one offset={int(rank_one_offset)}"
        )
    print(f"Exact exhaustive check: {len(baskets)} baskets, {len(rejected)} rejected, "
          f"{len(residual)} necessary residual baskets.")


if __name__ == "__main__":
    main()
