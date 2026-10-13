"""Exact certificate for the retained-pair root kernel and one genuine braid."""

import sympy as s


J = s.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
I = s.eye(4)


def omega(v, w):
    return (v.T * J * w)[0]


def nilpotent(v):
    return v * v.T * J


def transvection(v):
    return I + nilpotent(v)


def product(vectors):
    value = I
    for v in vectors:
        value = value * transvection(v)
    return value


def normalize(v):
    for entry in v:
        if entry:
            return -v if entry < 0 else v
    raise AssertionError("A vanishing vector became zero")


def move(vectors, index, direction):
    x, y = vectors[index : index + 2]
    pairing = omega(x, y)
    if direction == 1:
        pair = y, x + pairing * y
    else:
        pair = y + pairing * x, x
    vectors[index : index + 2] = [normalize(v) for v in pair]


r = s.Matrix([0, 0, 1, 0])
w = s.Matrix([0, 1, 3, 0])
d = s.Matrix([0, 0, 0, 1])
tail = s.Matrix([-3, 1, 0, 0])
initial = [w, d, tail, r + tail, 2 * r + tail]
initial_product = product(initial)
Q = initial_product.inv()
assert Q**6 == I + 6 * nilpotent(r)

word = [(1, -1), (2, 1)] + [(1, -1)] * 5 + [(2, 1)] + [(3, 1)] * 2 + [(2, 1)]
assert len(word) == 11
vectors = [normalize(v) for v in initial]
for index, direction in word:
    move(vectors, index, direction)
    assert product(vectors) == initial_product

expected = [
    s.Matrix([0, 1, 3, 0]),
    s.Matrix([3, -1, 5, 6]),
    s.Matrix([3, -1, 3, 6]),
    s.Matrix([24, -8, 20, 43]),
    s.Matrix([30, -10, 25, 54]),
]
assert vectors == expected
assert s.Matrix.hstack(*vectors[:3]).rank() == 3
assert [omega(vectors[0], vectors[1]), omega(vectors[1], vectors[2]), omega(vectors[0], vectors[2])] == [-3, -6, -3]

P = product(vectors[:3])
z = s.Symbol("z")
assert s.expand(P.charpoly(z).as_expr() - (z - 1) ** 4) == 0
assert (P - I).rank() == 3
assert (P - I) ** 3 == 36 * nilpotent(s.Matrix([0, 1, 2, 0]))
assert (P - I) ** 4 == s.zeros(4)

v, w_prime = vectors[3:]
A, B, D = transvection(v), transvection(w_prime), transvection(d)
assert P * A * B * Q == I
assert omega(v, w_prime) == -2
assert v[0] and w_prime[0]
assert 5 * v - 4 * w_prime == -d
G = (A * B) ** 2
assert G * v == -d
assert G * A * G.inv() == D
assert Q**6 * D == D * Q**6

U2 = s.Matrix([[1, 2], [0, 1]])
V2 = s.Matrix([[1, 0], [-2, 1]])
assert (U2 * V2) ** 2 == s.Matrix([[5, -4], [4, -3]])
assert ((U2 * V2) ** 2 - s.eye(2)).rank() == 1
assert ((U2 * V2) ** 2 - s.eye(2)) ** 2 == s.zeros(2)

print("PASS: 11 Hurwitz moves, positive MUM node, explicit root kernel, level-two cusp matrix")
