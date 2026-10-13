#!/usr/bin/env python3
"""Enumerate the double-ruling lattice of a smooth del Pezzo surface.

Run from the repository root:
    uv run python research/calabi-yau-threefold-hodge-bounds/work/double-ruling-lattice.py

The model is Pic(S) = Z H + sum Z E_i with diagonal form (1,-1,...,-1),
r = 9-k, K = -3H + sum E_i, F = H-E_1, G = -(4/k)K-F.

The exceptional classes other than E_i have the form dH-sum m_i E_i,
m_i >= 0, sum m_i=3d-1, sum m_i^2=d^2+1. Cauchy bounds d <= 7
for r <= 8; d=7 has no integral solution. On a smooth del Pezzo these
classes are exactly the (-1)-curves. This computation concerns their
lattice and does not assert existence of an ambient Calabi--Yau threefold.

Put m=r-1 and v_i=E_i-F/2 for i=2,...,r. The integral kernel of the
surjective map q(C)=(-K.C,F.C) is
    D_m = {sum a_i v_i : a_i in Z, sum a_i even},
with v_i.v_j=-delta_ij. It is primitive because it is the kernel of q;
surjectivity follows from q(E_2)=(1,0), q(E_1)=(1,1).
The F-fibre differences 2E_i-F=2v_i span 2Z^m, whose saturation in
Pic(S) is D_m. To compute the index after adding G-fibre differences,
reduce their v-coordinates modulo 2. If their rank is t, the index
in D_m is 2^(m-1-t). No external algebra package is needed.
"""

from collections import Counter
from itertools import combinations_with_replacement


def dot(left, right):
    return left[0] * right[0] - sum(a * b for a, b in zip(left[1:], right[1:]))


def add(left, right):
    return tuple(a + b for a, b in zip(left, right))


def scale(coefficient, vector):
    return tuple(coefficient * value for value in vector)


def unique_permutation(values):
    count = Counter(values)
    result = []

    def visit():
        if len(result) == len(values):
            yield tuple(result)
            return
        for value in count:
            if count[value]:
                count[value] -= 1
                result.append(value)
                yield from visit()
                result.pop()
                count[value] += 1

    yield from visit()


def exceptional_class(r):
    curve = {
        tuple(int(j == i) for j in range(r + 1))
        for i in range(1, r + 1)
    }
    for degree in range(1, 8):
        for multiplicity in combinations_with_replacement(range(degree + 1), r):
            if sum(multiplicity) != 3 * degree - 1:
                continue
            if sum(value * value for value in multiplicity) != degree * degree + 1:
                continue
            for ordered in unique_permutation(multiplicity):
                curve.add((degree,) + tuple(-value for value in ordered))
    return curve


def fibre_difference(fibre, curve):
    difference = []
    for component in sorted(curve):
        if dot(fibre, component) != 0:
            continue
        partner = add(fibre, scale(-1, component))
        assert partner in curve
        if component < partner:
            difference.append(add(component, scale(-1, partner)))
    return difference


def kernel_coordinate(vector):
    coordinate = vector[2:]
    total = sum(coordinate)
    assert total % 2 == 0
    assert vector[0] == -total // 2 and vector[1] == total // 2
    return coordinate


def rank_mod_two(vector):
    pivot = {}
    for row in vector:
        bits = sum((value % 2) << i for i, value in enumerate(row))
        while bits:
            leading = bits.bit_length() - 1
            if leading not in pivot:
                pivot[leading] = bits
                break
            bits ^= pivot[leading]
    return len(pivot)


def main():
    for k in (1, 2, 4):
        r = 9 - k
        m = r - 1
        n = 4 // k
        canonical = (-3,) + (1,) * r
        fibre = (1, -1) + (0,) * m
        complement = add(scale(-n, canonical), scale(-1, fibre))
        curve = exceptional_class(r)
        assert dot(fibre, fibre) == dot(complement, complement) == 0
        assert dot(canonical, fibre) == dot(canonical, complement) == -2
        assert all(dot(c, c) == dot(canonical, c) == -1 for c in curve)
        distribution = Counter((dot(fibre, c), dot(complement, c)) for c in curve)
        assert all(a >= 0 and b >= 0 and a + b == n for a, b in distribution)

        first = [kernel_coordinate(c) for c in fibre_difference(fibre, curve)]
        second = [kernel_coordinate(c) for c in fibre_difference(complement, curve)]
        assert len(first) == len(second) == m
        assert sorted(tuple(abs(x) for x in c) for c in first) == sorted(
            tuple(2 * int(i == j) for i in range(m)) for j in range(m)
        )
        rank = rank_mod_two(first + second)
        if k in (1, 2):
            assert sorted(tuple(abs(x) for x in c) for c in second) == sorted(
                tuple(abs(x) for x in c) for c in first
            )
            shape = "the same signed 2e_i vectors as F"
        else:
            assert all(abs(x) == 1 for c in second for x in c)
            shape = "vectors with all coordinates +/-1"

        print(f"k={k}: {len(curve)} exceptional curves; {m} singular fibres per ruling")
        print("  (F.C,G.C): " + ", ".join(f"{pair}: {count}" for pair, count in sorted(distribution.items())))
        print(f"  kernel/saturation: D_{m}; F-difference index: {2 ** (m - 1)}")
        print(f"  G differences: {shape}")
        print(f"  combined-difference index in D_{m}: {2 ** (m - 1 - rank)}")
        print(f"  quotient Z^2; primitive ray generators (1,0),(1,{n}); ray index {n}")


if __name__ == "__main__":
    main()
