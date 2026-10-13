"""Exact arithmetic for a second Fano block with two rational centers.

Write J = i H = -n + R_1 + R_2, n^2 = -K, q = J R_1,
r = J R_2, and B = J^2 = i^3 P^3.  Order q >= r.
The safe bound K <= 66 follows from the low-genus degree bound.

An escaping common ample restriction would have a normalized limit
x = -n + u R_1 + v R_2, where n x = x^2 = 0 and u,v <= 1.
The second-block limiting cubic must vanish by the Hodge-index limit
argument.  This file checks those numerical conditions over the full
rank-one Fano list, without floating-point comparisons.
"""

from collections import Counter
from math import isqrt


FANO_CUBE = {
    1: (*range(2, 20, 2), 22),
    2: tuple(range(8, 41, 8)),
    3: (54,),
    4: (64,),
}


def check_escape() -> None:
    candidate_count = Counter()
    split_count = 0
    zero_cube = []
    nonsplit_zero_cube = []

    for index, cubes in FANO_CUBE.items():
        for cube in cubes:
            for K in range(4, 68, 2):
                # B = 2(q+r)+4-K, with q and r positive multiples of i.
                total = (cube + K - 4) // 2
                for q in range(index, total, index):
                    r = total - q
                    if r < index or r % index or q < r:
                        continue

                    s, t = q + 2, r + 2
                    M = s * s + t * t
                    if M <= 2 * K:
                        continue  # The restriction lattice is not (1,2).

                    # On u^2+v^2=K/2 with u,v<=1, the positive maximum
                    # of su+tv is s-t*sqrt(K/2-1).  Thus this is the
                    # exact escape-feasibility condition, with s>=t.
                    if s < K or 2 * (s - K) ** 2 < t * t * (K - 2):
                        continue

                    delta = (K // 2) * (M - 2 * K)
                    root_delta = isqrt(delta)
                    split = root_delta * root_delta == delta

                    # The only admissible ray is
                    # u=(Ks+t*sqrt(delta))/M,
                    # v=(Kt-s*sqrt(delta))/M.
                    # Check u<=1 and v<=1 again by exact squaring.
                    assert M - K * s >= 0
                    assert (M - K * s) ** 2 >= t * t * delta
                    assert K * t <= M or (K * t - M) ** 2 <= s * s * delta

                    # Its limiting cubic is
                    # F=-K-(q-2)u^3-(r-2)v^3=(A+Z*sqrt(delta))/M^3.
                    A = (
                        -K * M**3
                        - (q - 2) * (K**3 * s**3 + 3 * K * s * t * t * delta)
                        - (r - 2) * (K**3 * t**3 + 3 * K * t * s * s * delta)
                    )
                    Z = (
                        -(q - 2) * (3 * K * K * s * s * t + t**3 * delta)
                        + (r - 2) * (3 * K * K * t * t * s + s**3 * delta)
                    )
                    is_zero = A + Z * root_delta == 0 if split else A == Z == 0
                    norm = A * A - Z * Z * delta
                    datum = (index, cube, K, q, r)
                    candidate_count[index] += 1
                    split_count += split
                    if is_zero:
                        zero_cube.append((datum, delta))
                        if not split:
                            nonsplit_zero_cube.append(datum)
                    else:
                        # Stronger certificate: even the conjugate is nonzero.
                        assert norm != 0, datum

    assert zero_cube == [
        ((3, 54, 10, 24, 6), 3600),
        ((4, 64, 20, 36, 4), 14400),
    ]
    assert not nonsplit_zero_cube
    print(f"Escape candidate count: {sum(candidate_count.values())}")
    print(f"Count by Fano index: {dict(candidate_count)}")
    print(f"Split/nonsplit count: {split_count}/{sum(candidate_count.values()) - split_count}")
    print(f"Zero-cubic datum ((i,B,K,q,r), delta): {zero_cube}")
    print("Every zero-cubic datum has split n-perpendicular lattice.")


if __name__ == "__main__":
    check_escape()
