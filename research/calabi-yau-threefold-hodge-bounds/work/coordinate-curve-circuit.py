#!/usr/bin/env python3
"""Enumerate exposed circuits in the accepted 27-coordinate-curve configuration.

Run with:
    uv run --with numpy python coordinate-curve-circuit.py
    uv run --with numpy python coordinate-curve-circuit.py --json /tmp/circuit.json

The relation space is the image of the injective 27-by-6 integer matrix G:
    a_jk = u_j + v_k, b_ik = w_i - v_k, c_ij = -w_i - u_j,
    sum(u) + sum(v) = 0, sum(w) - sum(v) = 0,
modulo (u, v, w) -> (u+t, v-t, w-t). Set w3=0 and use coordinates
p=(u1,u2,v1,v2,w1,w2). Then u3=-u1-u2-w1-w2 and v3=w1+w2-v1-v2.

Why the enumeration is complete: for a nonzero q=Gp, let J be its zero
coordinates. Relations supported inside supp(q) are exactly G(ker(G_J)).
Thus q is a circuit iff dim ker(G_J)=1, equivalently rank(G_J)=5. In that
case J contains five independent rows. Conversely the nullvector of any
five independent rows, after including all its zero rows, defines a circuit:
their rank is at least five and at most five. Enumerating all C(27,5)=80730
row subsets therefore finds every circuit, with primitive normalization
removing scalar duplicates.

Arithmetic is exact despite the use of NumPy int64. Each initial matrix
entry has absolute value at most one. For a 5-by-5 determinant, Bareiss has
four elimination steps. If entries are bounded by B, each numerator is
bounded by 2*B**2; its nonzero integer denominator has absolute value at
least one. Hence the bounds are 1, 2, 8, 128, 32768. Every intermediate is
far below 2**63. Exact divisibility and the cofactor nullvector identities
are checked. Primitive coordinates are at most 32768, so subsequent six-
term matrix products are also safe. Certificate validation uses Python
integers independently of NumPy arithmetic.

Exposure uses the supplied criterion: positive lambda on J with
G_J.T @ lambda = 0. A complement of five independent rows has no nonzero
such vector, an exact infeasibility certificate. For every other circuit
in this configuration, either all weights one, or all weights one except
one weight four, supplies an exact positive certificate. Failure to find
such a certificate raises an error; it is never treated as infeasibility.
No floating-point rank calculation or linear programming is used.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
from collections import Counter
from pathlib import Path

import numpy as np


def relation_matrix() -> tuple[np.ndarray, list[str]]:
    basis = np.eye(6, dtype=np.int64)
    u = [basis[0], basis[1], -basis[0] - basis[1] - basis[4] - basis[5]]
    v = [basis[2], basis[3], basis[4] + basis[5] - basis[2] - basis[3]]
    w = [basis[4], basis[5], np.zeros(6, dtype=np.int64)]
    rows = []
    names = []
    for family in ("a", "b", "c"):
        for i in range(3):
            for j in range(3):
                if family == "a":
                    row = u[i] + v[j]
                elif family == "b":
                    row = w[i] - v[j]
                else:
                    row = -w[i] - u[j]
                rows.append(row)
                names.append(f"{family}{i + 1}{j + 1}")
    matrix = np.array(rows, dtype=np.int64)
    if matrix.shape != (27, 6) or np.max(np.abs(matrix)) > 1:
        raise ArithmeticError("The documented int64 bound requires entries in {-1,0,1}.")
    return matrix, names


def bareiss_determinant_batch(matrices: np.ndarray) -> np.ndarray:
    """Return exact 5-by-5 determinants, with row pivoting and checked division."""
    if matrices.shape[1:] != (5, 5) or np.max(np.abs(matrices)) > 1:
        raise ValueError("The audited bound applies to 5-by-5 matrices with |entry|<=1.")
    work = matrices.copy()
    signs = np.ones(len(work), dtype=np.int64)
    previous = np.ones(len(work), dtype=np.int64)
    active = np.ones(len(work), dtype=bool)
    bound = 1
    for column in range(4):
        for lower in range(column + 1, 5):
            swap = active & (work[:, column, column] == 0) & (work[:, lower, column] != 0)
            saved = work[swap, column, :].copy()
            work[swap, column, :] = work[swap, lower, :]
            work[swap, lower, :] = saved
            signs[swap] *= -1
        active &= work[:, column, column] != 0
        ids = np.flatnonzero(active)
        pivot = work[ids, column, column].copy()
        numerator = (
            work[ids, column + 1 :, column + 1 :] * pivot[:, None, None]
            - work[ids, column + 1 :, column, None] * work[ids, None, column, column + 1 :]
        )
        bound = 2 * bound**2
        if np.any(np.abs(numerator) > bound):
            raise ArithmeticError("An integer intermediate exceeded the proved bound.")
        denominator = previous[ids, None, None]
        if np.any(numerator % denominator):
            raise ArithmeticError("Bareiss encountered an inexact division.")
        work[ids, column + 1 :, column + 1 :] = numerator // denominator
        work[ids, column + 1 :, column] = 0
        previous[ids] = pivot
    return np.where(active, signs * work[:, -1, -1], 0)


def positive_certificate(rows: list[list[int]], zero: list[int]) -> list[int]:
    """Construct and verify a positive integer certificate, or stop without a claim."""
    residual = [sum(rows[j][k] for j in zero) for k in range(6)]
    weights = [1] * len(zero)
    if any(residual):
        for position, j in enumerate(zero):
            if all(residual[k] + 3 * rows[j][k] == 0 for k in range(6)):
                weights[position] = 4
                break
        else:
            raise ArithmeticError(f"No exact positive certificate found for zero set {zero}.")
    if min(weights) <= 0 or any(
        sum(weight * rows[j][k] for j, weight in zip(zero, weights))
        for k in range(6)
    ):
        raise ArithmeticError("Positive certificate failed Python-integer verification.")
    return weights


def component_signature(parameters: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    """Equal-potential block counts, invariant under permutations of the three colors."""
    u1, u2, v1, v2, w1, w2 = parameters
    colors = [
        [u1, u2, -u1 - u2 - w1 - w2],
        [-v1, -v2, v1 + v2 - w1 - w2],
        [-w1, -w2, 0],
    ]
    values = set(itertools.chain.from_iterable(colors))
    counts = [tuple(color.count(value) for color in colors) for value in values]
    return min(
        tuple(sorted(tuple(count[i] for i in permutation) for count in counts))
        for permutation in itertools.permutations(range(3))
    )


def enumerate_circuits() -> dict:
    matrix, names = relation_matrix()
    rows = matrix.tolist()
    subsets = np.array(list(itertools.combinations(range(27), 5)), dtype=np.int64)
    selected = matrix[subsets]
    cofactors = np.stack(
        [
            (-1) ** omitted
            * bareiss_determinant_batch(selected[:, :, [j for j in range(6) if j != omitted]])
            for omitted in range(6)
        ],
        axis=1,
    )
    if np.any(np.einsum("nij,nj->ni", selected, cofactors)):
        raise ArithmeticError("Cofactor nullvector identity failed.")

    directions = {}
    for subset, cofactor in zip(subsets, cofactors):
        divisor = math.gcd(*map(int, cofactor))
        if not divisor:
            continue
        primitive = cofactor // divisor
        first = int(np.flatnonzero(primitive)[0])
        if primitive[first] < 0:
            primitive = -primitive
        key = tuple(map(int, primitive))
        # The nonzero signed minor proves that these five zero rows have rank five.
        directions.setdefault(
            key,
            {
                "zero_row_basis": list(map(int, subset)),
                "minor_omitted_column": first,
                "minor_determinant": int((-1) ** first * cofactor[first]),
            },
        )

    circuits = []
    for parameters, witness in directions.items():
        # Also evaluate all 27 coefficients with arbitrary-precision Python integers.
        coefficients = [sum(x * y for x, y in zip(row, parameters)) for row in rows]
        zero = [j for j, coefficient in enumerate(coefficients) if coefficient == 0]
        support = [j for j, coefficient in enumerate(coefficients) if coefficient != 0]
        if not all(j in zero for j in witness["zero_row_basis"]):
            raise ArithmeticError("A rank-five witness contains a nonzero coordinate.")
        record = {
            "parameters": parameters,
            "coefficients": coefficients,
            "support": support,
            "zero": zero,
            **witness,
        }
        if len(zero) == 5:
            record.update(exposed=False, certificate="five independent complementary rows")
        else:
            record.update(exposed=True, positive_weights=positive_certificate(rows, zero))
        circuits.append(record)
    circuits.sort(key=lambda item: (-len(item["support"]), item["parameters"]))

    total = Counter(len(item["support"]) for item in circuits)
    exposed = Counter(len(item["support"]) for item in circuits if item["exposed"])
    maximum = max(exposed, default=None)
    signatures = Counter(
        component_signature(item["parameters"])
        for item in circuits
        if item["exposed"] and len(item["support"]) == maximum
    )
    summary = {
        "row_subsets": len(subsets),
        "circuit_count": len(circuits),
        "circuit_count_by_support": dict(sorted(total.items(), reverse=True)),
        "exposed_count_by_support": dict(sorted(exposed.items(), reverse=True)),
        "largest_exposed_support": maximum,
        "largest_support_block_signatures": [
            {"blocks": signature, "count": count} for signature, count in sorted(signatures.items())
        ],
        "arithmetic": "exact integer; all exposure decisions certified",
    }
    return {"summary": summary, "coordinate_names": names, "relation_matrix": rows, "circuits": circuits}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--json", type=Path, metavar="PATH", help="write all circuits and exact certificates to PATH")
    args = parser.parse_args()
    result = enumerate_circuits()
    summary = result["summary"]
    print(f"{summary['row_subsets']} five-row subsets; {summary['circuit_count']} circuit supports")
    print("support  circuits  exposed")
    for size, count in summary["circuit_count_by_support"].items():
        exposed = summary["exposed_count_by_support"].get(size, 0)
        print(f"{size:7d}  {count:8d}  {exposed:7d}")
    print(f"Largest exposed support: {summary['largest_exposed_support']}")
    print(summary["arithmetic"])
    if args.json is not None:
        args.json.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
