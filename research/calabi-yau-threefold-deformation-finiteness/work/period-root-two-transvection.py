"""Exact algebra and an actual braid for a four-puncture root candidate."""

import sympy as s


def check(condition, label):
    if not condition:
        raise AssertionError(label)
    print(label)


I = s.eye(4)
J = s.diag(s.Matrix([[0, 1], [-1, 0]]), s.Matrix([[0, 1], [-1, 0]]))
S = -J
Q = s.diag(s.Matrix([[1, 0], [-1, 1]]), s.Matrix([[1, -1], [1, 0]]))


def tau(v):
    return I + v * v.T * J


def omega(a, b):
    return (a.T * J * b)[0]


def eisenstein(y, h):
    return y**2 - y * h + h**2


# Basis columns are p=e1+3f2, r=f1, w=e2+3f1, d=f2.
B = s.Matrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 3, 0], [3, 0, 0, 1]])
J_original = s.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
K_original = s.Matrix([[1, 0, 0, 0], [-3, 0, 0, 1], [-8, -3, 1, 3], [0, -1, 0, 1]])
check(B.T * J_original * B == J, "integral symplectic basis")
check(B * Q * B.inv() == K_original.inv(), "fixed mixed matrix")

x, z, y, h, u, v, k, ell = s.symbols("x z y h u v k ell")
a = s.Matrix([x, z, y, h])
b = s.Matrix([u, v, k, ell])
delta = x * v - z * u
m = omega(a, b)
C = y * k - y * ell + h * ell
T = Q * tau(a) * tau(b)
det_formula = x**2 + u**2 + delta**2 + x * u * m - eisenstein(u * y - x * k, u * h - x * ell)
trace_formula = 3 - x**2 - u**2 + eisenstein(y, h) + eisenstein(k, ell) + m * (C - delta - x * u)
check(s.expand((T - I).det(method="domain-ge") - det_formula) == 0, "general determinant identity")
check(s.expand(s.trace(T) - trace_formula) == 0, "general trace identity")

# The explicit family; original coordinates are (3,1,z+3,9), (3,1,z+2,9).
n = s.symbols("n", integer=True)
a = s.Matrix([3, n, 1, 0])
b = s.Matrix([3, n - 1, 1, 0])
A, BB = tau(a), tau(b)
P = s.simplify((Q * A * BB).inv())
P_expected = s.Matrix([
    [7 - 3 * n, 9, -3, 3],
    [-n**2 + 4 * n - 4, 3 * n - 5, 2 - n, n - 2],
    [2 - n, 3, -1, 2],
    [0, 0, -1, 1],
])
check(P == P_expected, "explicit inverse root node")
lam = s.symbols("lam")
check(s.factor(P.charpoly(lam).as_expr()) == (lam - 1)**2 * (lam**2 + 1), "mixed fourth-order spectrum")
check(s.simplify((P - I).extract([0, 2, 3], [1, 2, 3]).det()) == 9, "nonzero rank-three minor")
c = s.Matrix([3, n - 2, 0, 0])
check(s.simplify(P**4 - I - 2 * c * c.T * J) == s.zeros(4), "positive root conifold: P^4=I+2N_c")
eig_i = s.Matrix([s.Rational(3, 2) * (1 - s.I), (n - 2) * (1 - s.I) / 2, 1 - s.I, 1])
check(s.simplify(P * eig_i - s.I * eig_i) == s.zeros(4, 1), "eigenvector at i")
check(s.simplify((s.I * eig_i.T * S * s.conjugate(eig_i))[0]) == -2, "outer finite weight 1/4")
check(s.factor(s.Matrix.hstack(a, Q * a, Q**2 * a, Q**3 * a).det()) == -9, "cyclic vector implies absolute irreducibility")
check(omega(a, b) == -3, "pair intersection minus three")
check([s.expand(omega(a, Q**j * b)) for j in range(6)] == [-3, -11, -20, -30, -40, -49], "all six direct conjugate-pair residues")
check(all(min(value % 54, 54 - value % 54) > 2 for value in [-3, -11, -20, -30, -40, -49]), "Q-conjugate pairs avoid every pairing of absolute value at most two")
r = s.Matrix([0, 1, 0, 0])
check(Q**6 == tau(r)**6, "sixth power at original mixed puncture")

# The z=0 pair lies in simultaneous H-orbit of the original S,U pair.
w = s.Matrix([0, 0, 1, 0])
d = s.Matrix([0, 0, 0, 1])
old_s = s.Matrix([-3, -3, 1, 9])
old_u = old_s + r
old_v = old_s + 2 * r
W, D, R = tau(w), tau(d), tau(r)
M = R * (W * D)**3 * D**9
check(tau(old_s) * tau(old_u) * tau(old_v) == R.inv(), "R belongs to the original image H")
check(M * old_s == -a.subs(n, 0) and M * old_u == -b.subs(n, 0), "simultaneous H-orbit membership")


def hurwitz(vectors, signed_index):
    index = abs(signed_index) - 1
    left, right = vectors[index:index + 2]
    if signed_index > 0:
        vectors[index:index + 2] = [right, left - omega(right, left) * right]
    else:
        vectors[index:index + 2] = [right + omega(left, right) * left, left]


vectors = [w, d, old_s, old_u, old_v]
# Z4^-9, Z3^7, Z5^3, read chronologically.
word = [-4, -3, -2] * 36 + [3, 4] * 21 + [1, 2, 3, 4] * 15
for move in word:
    hurwitz(vectors, move)
a0, b0, c0 = a.subs(n, 0), b.subs(n, 0), s.Matrix([3, -2, 1, 0])
check([tau(vv) for vv in vectors] == [W, D, tau(a0), tau(b0), tau(c0)], "actual 210-move braid gives the specified pair")
for move in [-4, -3]:
    hurwitz(vectors, move)
AB = tau(a0) * tau(b0)
check([tau(vv) for vv in vectors] == [W, D, AB * tau(c0) * AB.inv(), tau(a0), tau(b0)], "last two moves exhibit the complementary triple")
product = I
for vv in vectors:
    product *= tau(vv)
check(product * Q == I, "actual full product and Q preserved")
branch = W * D * AB * tau(c0) * AB.inv()
check(branch == Q.inv() * AB.inv(), "three-conifold branch product")
check(Q * branch * Q.inv() == P.subs(n, 0), "actual root node is conjugate to the calculated P")

print("All exact identities and 212 Hurwitz moves passed. VHS realization is not asserted.")
