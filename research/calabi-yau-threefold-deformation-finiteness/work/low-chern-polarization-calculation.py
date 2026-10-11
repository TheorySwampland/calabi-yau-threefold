"""Exact exponent-mod-3 calculation for the Z7 polarization linearization."""

from itertools import product


basis = tuple(product(range(3), repeat=3))


def compose(left, right):
    return {
        i: (left[right[i][0]][0], (right[i][1] + left[right[i][0]][1]) % 3)
        for i in basis
    }


def power(operator, n):
    result = identity
    for _ in range(n):
        result = compose(operator, result)
    return result


identity = {i: (i, 0) for i in basis}
q = {i: (i, 2 * sum(i) % 3) for i in basis}
g = {(a, b, c): ((c, a, b), 2 * c % 3) for a, b, c in basis}
h = {
    (a, b, c): (((a + 2) % 3, (b + 2) % 3, (c + 2) % 3), (2 * (b == 0) + (c == 0)) % 3)
    for a, b, c in basis
}
k = {i: (i, (1 + sum(j == 0 for j in i)) % 3) for i in basis}

assert power(q, 3) == identity
assert power(g, 3) == q
assert power(h, 3) == identity
assert power(k, 3) == identity
assert compose(q, g) == compose(g, q)
assert compose(q, h) == compose(h, q)
assert compose(q, k) == compose(k, q)
assert compose(k, g) == compose(g, k)
assert compose(k, h) == compose(q, compose(h, k))
assert compose(g, h) == compose(k, compose(power(q, 2), compose(h, g)))

invariant_basis = tuple(i for i in basis if sum(i) % 3 == 0)
assert len(invariant_basis) == 9
assert all(g[i][0] in invariant_basis and h[i][0] in invariant_basis for i in invariant_basis)
print("All full 27-dimensional monomial relations hold exactly.")
print("After Q descent, the nine-dimensional space is an exact He(3) representation.")
print("Central eigenvalue multiplicities on point-coordinate space:", {
    e: sum(k[i][1] == e for i in invariant_basis) for e in range(3)
})
