"""Exact section-ring generation certificate for the order-32 quotient.

Run from the repository root with:
    uv run research/calabi-yau-threefold-deformation-finiteness/work/rank-one-quotient-calculation.py

No third-party dependency is needed. All arithmetic is in F_101. A full-rank
result proves the corresponding characteristic-zero rank: the coordinate ring
and its invariant summands are flat over Z[1/2], and 101 does not divide |Gamma|.

The accompanying rank-one-quotient.md explains the geometry, the reduction
basis, the lifting argument, and why checking degrees 2, 3, 4 suffices.
"""

from functools import lru_cache

PRIME = 101
HADAMARD = (
    (1, 1, 1, 1),
    (1, -1, -1, 1),
    (1, 1, -1, -1),
    (1, -1, 1, -1),
)
PARAMETER = (1, 2, 3, 5)

# A generator sends x_i to sign[i] * x_perm[i].
GENERATOR = (
    ((1, 0, 3, 2, 5, 4, 7, 6), (-1, 1, -1, 1, 1, 1, 1, 1)),
    ((2, 3, 0, 1, 6, 7, 4, 5), (1, -1, 1, 1, 1, -1, 1, 1)),
)

# Write y_j = x_{j+4}^2. The four equations eliminate x_0^2,...,x_3^2.
# SQUARE[i] is the coefficient row expressing x_i^2 in terms of y_0,...,y_3.
SQUARE = [
    [
        -sum(
            HADAMARD[k][i] * PARAMETER[k] * HADAMARD[k][j]
            for k in range(4)
        ) * pow(4, -1, PRIME) % PRIME
        for j in range(4)
    ]
    for i in range(4)
]
SQUARE += [[int(i == j) for j in range(4)] for i in range(4)]


def monomial(n, degree):
    """Enumerate exponent vectors of the given degree in n variables."""
    if n == 1:
        yield (degree,)
        return
    for a in range(degree + 1):
        for rest in monomial(n - 1, degree - a):
            yield (a,) + rest


def act(exponent, generator):
    permutation, sign = generator
    result = [0] * 8
    coefficient = 1
    for i, power in enumerate(exponent):
        result[permutation[i]] += power
        coefficient *= sign[i] ** power
    return tuple(result), coefficient


def invariant_orbit_sum(degree):
    """A basis of ambient invariants for this signed-permutation action.

    An orbit contributes one invariant exactly when its stabilizer acts
    trivially on its monomials. A sign conflict detects the other case.
    """
    unseen = set(monomial(8, degree))
    result = []
    while unseen:
        start = min(unseen)
        orbit = {start: 1}
        pending = [start]
        compatible = True
        while pending:
            current = pending.pop()
            for generator in GENERATOR:
                image, sign = act(current, generator)
                sign *= orbit[current]
                if image in orbit:
                    if orbit[image] != sign:
                        compatible = False
                else:
                    orbit[image] = sign
                    pending.append(image)
        unseen.difference_update(orbit)
        if compatible:
            result.append(orbit)
    return result


def reduce_monomial(exponent):
    """Return a normal form in x^epsilon * y^gamma, epsilon in {0,1}^8."""
    parity = tuple(power % 2 for power in exponent)
    polynomial = {(0, 0, 0, 0): 1}
    for i, power in enumerate(exponent):
        for _ in range(power // 2):
            following = {}
            for gamma, coefficient in polynomial.items():
                for j, scalar in enumerate(SQUARE[i]):
                    if scalar:
                        image = list(gamma)
                        image[j] += 1
                        image = tuple(image)
                        following[image] = (
                            following.get(image, 0) + coefficient * scalar
                        ) % PRIME
            polynomial = following
    return {
        (parity, gamma): coefficient
        for gamma, coefficient in polynomial.items()
        if coefficient
    }


def reduce_polynomial(polynomial):
    result = {}
    for exponent, coefficient in polynomial.items():
        for key, scalar in reduce_monomial(exponent).items():
            result[key] = (result.get(key, 0) + coefficient * scalar) % PRIME
    return {key: coefficient for key, coefficient in result.items() if coefficient}


def echelon_basis(row):
    """Sparse Gaussian elimination, with deterministic lexicographic pivots."""
    pivot = {}
    for vector in row:
        vector = dict(vector)
        while vector:
            column = min(vector)
            if column in pivot:
                coefficient = vector[column]
                for key, scalar in pivot[column].items():
                    vector[key] = (
                        vector.get(key, 0) - coefficient * scalar
                    ) % PRIME
                    if not vector[key]:
                        vector.pop(key, None)
            else:
                inverse = pow(vector[column], -1, PRIME)
                pivot[column] = {
                    key: inverse * scalar % PRIME
                    for key, scalar in vector.items()
                }
                break
    return list(pivot.values())


@lru_cache(maxsize=None)
def multiply_key(left, right):
    left_parity, left_gamma = left
    right_parity, right_gamma = right
    exponent = tuple(
        left_parity[i] + right_parity[i]
        + (2 * (left_gamma[i - 4] + right_gamma[i - 4]) if i >= 4 else 0)
        for i in range(8)
    )
    return reduce_monomial(exponent)


def multiply(left, right):
    result = {}
    for left_key, left_coefficient in left.items():
        for right_key, right_coefficient in right.items():
            for key, scalar in multiply_key(left_key, right_key).items():
                result[key] = (
                    result.get(key, 0)
                    + left_coefficient * right_coefficient * scalar
                ) % PRIME
    return {key: coefficient for key, coefficient in result.items() if coefficient}


def main():
    ambient = invariant_orbit_sum(6)
    first = echelon_basis(reduce_polynomial(f) for f in ambient)
    assert len(ambient) == 58
    assert len(first) == 19
    print(f"Field: F_{PRIME}", flush=True)
    print(f"Ambient degree-6 invariant orbit sums: {len(ambient)}", flush=True)
    print(f"Degree-6 quotient invariant dimension: {len(first)}", flush=True)

    current = first
    for degree in (2, 3, 4):
        pair = (
            (f, g)
            for i, f in enumerate(first)
            for j, g in enumerate(current)
            if degree != 2 or i <= j
        )
        current = echelon_basis(multiply(f, g) for f, g in pair)
        expected = 18 * degree**3 + degree
        print(
            f"Products in section-ring degree {degree}: "
            f"rank {len(current)}, expected {expected}",
            flush=True,
        )
        assert len(current) == expected

    print("PASS: multiplication is surjective through section-ring degree 4.")


if __name__ == "__main__":
    main()
