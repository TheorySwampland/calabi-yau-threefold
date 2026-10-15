"""Exact certificate for the new 8|2 and crossing 2|8 cuts; no braid search."""

import sympy as sp

n = sp.symbols("n", integer=True, positive=True)
I = sp.eye(4)
J = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1],
               [-1, 0, 0, 0], [0, -1, 0, 0]])
e1, e2, f1, f2 = [I[:, k] for k in range(4)]


def clean(M):
    return M.applyfunc(sp.expand)


def tau(v):
    return I + v * (v.T * J)


def inv(M):
    return -J * M.T * J


def product(ms):
    out = I
    for M in ms:
        out = clean(out * M)
    return out


def hurwitz(ms, indices):
    out = list(ms)
    for index in indices:
        i = index - 1
        X, Y = out[i], out[i + 1]
        out[i], out[i + 1] = Y, clean(inv(Y) * X * Y)
    return out


a, b = e1 + n * e2, e1 - n * e2
w, d, r, s = e2 + 3 * f1, f2, f1, -3 * e1 + e2
A, B, W, C, E, D, R, S, U, V = [
    tau(v) for v in (a, b, w, b + w, 2 * b + w,
                     d, r, s, r + s, 2 * r + s)
]
T = clean(inv(product([A, W, C, E, D])))
original = [T, A, W, C, E, D, R, S, U, V]
assert product([R, S, U, V]) == I
assert product(original) == I

# Exact representation stabilization by the full twist about the identity tail.
assert hurwitz(original, [7, 8, 9] * 4) == original

# Move D through the whole identity tail. It returns unchanged.
moved = hurwitz(original, [6, 7, 8, 9])
assert moved == [T, A, W, C, E, R, S, U, V, D]
eight = moved[1:9]
H = product(eight)
N = 2 * n * (e1 * e2.T + e2 * e1.T) * J
assert H == I + N == clean(A * inv(B))
assert N * N == sp.zeros(4)
assert N.rank() == 2
primitive = clean((-J * N).extract([2, 3], [2, 3]))
assert primitive == sp.Matrix([[0, 2*n], [2*n, 0]])
assert primitive.det() == -4 * n**2
assert product([T, H, D]) == I

# Eight-side filtration 1 -> rank-two n-independent quotient -> 1.
for M in eight:
    assert M * e2 == e2
    assert list(M[3, :]) == [0, 0, 0, 1]
    quotient = M.extract([0, 2], [0, 2])
    assert quotient.diff(n) == sp.zeros(2)
    assert quotient.det() == 1

# Complement preserves a complete flag with trivial graded action.
F = sp.Matrix.hstack(e1, f2, e2, f1)
for M in [T, H, D]:
    assert M * e1 == e1
    upper = clean(F.inv() * M * F)
    assert all(upper[i, i] == 1 for i in range(4))
    assert all(upper[i, j] == 0 for i in range(4) for j in range(i))

# Actual crossing curve selecting A and R.
pair_moved = hurwitz(original, [6, 5, 4, 3])
assert pair_moved[1:3] == [A, R]
G = sp.Matrix([[1, 0, 0, 0], [n, 1, 0, 0],
               [0, 0, 1, -n], [0, 0, 0, 1]])
assert G.T * J * G == J
assert clean(G * tau(e1) * inv(G)) == A
assert clean(G * tau(f1) * inv(G)) == R
pair_node = clean(A * R)
assert pair_node**6 == I
X = sp.symbols("X")
assert sp.factor(pair_node.charpoly(X).as_expr()) == (X - 1)**2 * (X**2 - X + 1)
assert pair_node**3 != I

# Puncture partitions: no mapping class can change these cardinalities.
marks = {"T", "A", "W", "C", "E", "D", "R", "S", "U", "V"}
kappa = {"R", "S", "U", "V"}
delta = {"W", "D", "S", "U", "V"}
eight_marks = marks - {"T", "D"}
pair_marks = {"A", "R"}
assert kappa < eight_marks
assert all([kappa & pair_marks, kappa - pair_marks,
            pair_marks - kappa, marks - (kappa | pair_marks)])
assert sorted([len(delta), len(marks - delta)]) == [5, 5]
assert sorted([len(eight_marks), len(marks - eight_marks)]) == [2, 8]
assert sorted([len(pair_marks), len(marks - pair_marks)]) == [2, 8]

print("PASS: exact tail stabilizer; 8|2 cut and both character filtrations;")
print("      infinite-order node with indefinite primitive form;")
print("      actual A,R crossing, integral normalization, order-six node;")
print("      partition obstruction to every mapping-class orbit of delta.")
