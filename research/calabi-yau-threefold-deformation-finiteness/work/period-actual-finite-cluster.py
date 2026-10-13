"""Exact certificate for a finite-node block and its internal Hurwitz translation."""

import sympy as sp

n, x = sp.symbols("n x")
I = sp.eye(4)
J = sp.zeros(4)
J[:2, 2:] = sp.eye(2)
J[2:, :2] = -sp.eye(2)
e1, e2, f1, f2 = (I[:, i] for i in range(4))
a = e1 + n * e2
b = e1 - n * e2
w = e2 + 3 * f1
d = f2
r = f1
s = -3 * e1 + e2


def transvection(v, form=J):
    return I + v * v.T * form


def product(vectors, form=J):
    out = I
    for v in vectors:
        out = out * transvection(v, form)
    return out.applyfunc(sp.expand)


def zero(matrix):
    assert matrix.applyfunc(sp.expand) == sp.zeros(*matrix.shape)


def braid(vectors, moves):
    result = vectors.copy()
    for index, sign in moves:
        v, u = result[index:index + 2]
        p = (v.T * J * u)[0]
        result[index:index + 2] = (
            [u, v + p * u] if sign == 1 else [u + p * v, v]
        )
    return result


original = [a, w, b + w, 2 * b + w, d, r, s, r + s, 2 * r + s]
braided = braid(original, [(2, -1), (3, 1), (4, -1)])
h = b + w + (1 - n) * d
expected = [a, w, -b - 2 * w, d, h + r, h, s, r + s, 2 * r + s]
for obtained, target in zip(braided, expected):
    zero(obtained - target)

P = transvection(a) * transvection(b).inv() * transvection(d)
zero(product(original) - P)
zero(product(braided) - P)
block = braided[1:5]
V = sp.Matrix.hstack(*block)
assert sp.expand(V.det()) == -1
B = V.T * J * V
expected_B = sp.Matrix([
    [0, 3, 1, -n - 2],
    [-3, 0, n - 2, n * (3 - n)],
    [-1, 2 - n, 0, n - 1],
    [n + 2, n * (n - 3), 1 - n, 0],
])
zero(B - expected_B)
Q = product(block)
QB = product([I[:, i] for i in range(4)], B)
zero(Q * V - V * QB)
phi = sp.cyclotomic_poly(10, x)
assert sp.expand(QB.charpoly(x).as_expr() - phi) == 0
zero(QB**5 + I)
zero(QB**10 - I)
RB = QB.inv().applyfunc(sp.expand)

z = sp.Matrix([
    -x**3 - 3 * x + 3,
    -2 * n * x + n - 3 * x**2 + x + 3,
    -2 * n**2 * x + n**2 - 3 * n * x**2 + 5 * n * x
    + n + 5 * x**2 - 2 * x - 3,
    -2 * n * x + n - 3 * x**2 + 3 * x + 2,
])
for entry in RB * z - x * z:
    assert sp.rem(sp.expand(entry), phi, x) == 0
assert sp.gcd(z[0], phi) == 1
xinv = sp.invert(x, phi, x)
zbar = z.applyfunc(
    lambda entry: sp.rem(sp.expand(entry.subs(x, xinv)), phi, x)
)
pairing = sp.rem(sp.expand((z.T * (-B) * zbar)[0]), phi, x)
assert sp.expand(pairing - (x**3 - 17 * x**2 + 18 * x - 9)) == 0

sqrt5 = sp.sqrt(5)
for real_part, imag_part, answer in (
    ((sqrt5 + 1) / 4, -sp.sqrt(10 - 2 * sqrt5) / 4,
     sp.sqrt(2) * sp.sqrt(5 - sqrt5) * (5 - 4 * sqrt5) / 2),
    ((1 - sqrt5) / 4, -sp.sqrt(10 + 2 * sqrt5) / 4,
     sp.sqrt(2) * sp.sqrt(5 + sqrt5) * (5 + 4 * sqrt5) / 2),
):
    value = real_part + sp.I * imag_part
    actual = sp.simplify(sp.expand_complex(sp.I * pairing.subs(x, value)))
    assert sp.simplify(actual - answer) == 0

zero(transvection(a) * Q * product([h, s, r + s, 2 * r + s]) - P)
assert sp.expand(sp.trace(transvection(block[0]) * transvection(block[3]))
                 - (4 - (n + 2)**2)) == 0
assert sp.expand(sp.trace(transvection(a) * transvection(h))
                 - (4 - (3 + n - n**2)**2)) == 0

translated = braid(block, [(1, 1), (2, 1), (1, -1)])
W = sp.Matrix.hstack(*translated)
expected_W = sp.Matrix([
    [0, 1, 0, 1],
    [1, 1 - n, 0, -n],
    [3, 4, 0, 2],
    [0, 0, 1, -n],
])
zero(W - expected_W)
G = transvection(r)**2
zero(G.T * J * G - J)
zero(W * sp.diag(1, -1, 1, 1) - G * V.subs(n, n + 1))
zero(Q - G * Q.subs(n, n + 1) * G.inv())

print("Fixed outer braid and preserved full product: passed")
print("Unimodular mixed block and symbolic Gram matrix: passed")
print("Finite node Phi_10 and parameter-independent exact Krein signs: passed")
print("Complement product and marked trace formulas: passed")
print("Internal three-move n -> n+1 translation with constant conjugation: passed")
