"""Exhaustive finite-field certificate for the new exterior quadratic filter."""

from itertools import product


def quadratic(vector):
    x, y, z, t = vector
    return (x * z + y * t + x + z + t) % 2


def pairing(left, right):
    x, y, z, t = left
    a, b, c, d = right
    return (x * c + y * d - z * a - t * b) % 2


def transvection(vector, argument):
    coefficient = pairing(vector, argument)
    return tuple((a + coefficient * v) % 2 for a, v in zip(argument, vector))


def main():
    vectors = list(product(range(2), repeat=4))
    for vector, argument in product(vectors, repeat=2):
        actual = (quadratic(transvection(vector, argument))
                  - quadratic(argument)) % 2
        expected = pairing(vector, argument) * (quadratic(vector) + 1) % 2
        assert actual == expected

    r, w, d = (0, 0, 1, 0), (0, 1, 3, 0), (0, 0, 0, 1)
    for n in range(2):
        generators = [
            (1, n + 3, 8, n + 3),
            (1, 1 - n, 2, 1 - n),
            (2, 1 - 2 * n, 1, 1 - 2 * n),
            r, w, d,
        ]
        assert all(quadratic(vector) == 1 for vector in generators)
        for vector, argument in product(generators, vectors):
            assert quadratic(transvection(vector, argument)) == quadratic(argument)

    candidates = [r, w, (0, 1, 4, 0), (0, 1, 5, -1)]
    assert [quadratic(vector) for vector in candidates] == [1, 1, 0, 1]
    for p in range(2):
        assert quadratic((0, 1, 3 + p, 0)) == (1 + p) % 2
    print("PASS: all quadratic identities, both parameter parities, and candidate filter.")


if __name__ == "__main__":
    main()
