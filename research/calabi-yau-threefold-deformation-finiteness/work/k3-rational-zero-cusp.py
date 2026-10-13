"""Exact certificate for ten rational centers on the Fermat quartic.

Run with: uv run python <path-to-this-file>
"""

from itertools import combinations


LINES = [
    (p, a, b)
    for p in range(3)
    for a in (1, 3, 5, 7)
    for b in (1, 3, 5, 7)
]
CENTERS = [
    (0, 1, 1), (0, 5, 5), (0, 3, 3), (0, 7, 7),
    (1, 1, 3), (1, 5, 7),
    (2, 1, 1), (2, 5, 5), (2, 7, 3), (2, 3, 7),
]


def meets(x, y):
    p, a, b = x
    q, c, d = y
    if p > q:
        return meets(y, x)
    if p == q:
        return a == c or b == d
    if (p, q) == (0, 1):
        return (a + d - c - b) % 8 == 0
    if (p, q) == (0, 2):
        return (c - a - b - d) % 8 == 0
    return (c + d - a - b) % 8 == 0


def pairing(x, y):
    return sum(
        a * b * (-2 if l == m else int(meets(l, m)))
        for l, a in x.items()
        for m, b in y.items()
    )


def add(x, y, factor=1):
    ans = dict(x)
    for line, coefficient in y.items():
        ans[line] = ans.get(line, 0) + factor * coefficient
    return ans


def main():
    assert all(not meets(x, y) for x, y in combinations(CENTERS, 2))
    h = {(0, 1, b): 1 for b in (1, 3, 5, 7)}
    f = add(h, {CENTERS[0]: 1}, -1)
    n = {line: 4 * coefficient for line, coefficient in h.items()}
    n = add(n, {line: 1 for line in CENTERS}, -1)
    witness = {
        (0, 1, 3): 1, (0, 1, 5): -1, (0, 3, 1): -1,
        (0, 3, 5): -3, (0, 5, 1): 1, (0, 5, 3): 3,
    }
    vertical = [
        line for line in LINES
        if line != CENTERS[0] and meets(line, CENTERS[0])
    ]
    assert len(vertical) == 14
    assert all(pairing(witness, {line: 1}) == 0 for line in vertical)
    assert pairing(witness, f) == 0
    assert pairing(witness, n) == 4
    assert pairing(h, h) == 4
    assert pairing(f, f) == pairing(n, f) == 0
    assert pairing(n, n) == -36
    print("PASS: 45 disjoint pairs; 14 vertical lines; integral witness nW=4.")
    print("f^2=0, nf=0, n^2=-36.")


if __name__ == "__main__":
    main()
