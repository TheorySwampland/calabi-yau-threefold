"""Fresh exact identities for the six-constant side and periodic image group."""

import sympy as s

n = s.symbols("n", integer=True, positive=True)
J = s.zeros(4)
J[:2, 2:] = s.eye(2)
J[2:, :2] = -s.eye(2)
I = s.eye(4)
e1, e2, r, d = [I[:, i] for i in range(4)]
w = e2 + 3*r
sv = -3*e1 + e2


def tau(v):
    return I + v*v.T*J


def simp(m):
    return m.applyfunc(s.factor)


def equal(a, b):
    assert simp(a-b) == s.zeros(*a.shape)


def prod(ms):
    z = I
    for m in ms:
        z = z*m
    return simp(z)


a = e1 + n*e2
b = e1 - n*e2
A, W, C, E, D, R, S, U, V = map(
    tau, (a, w, b+w, 2*b+w, d, r, sv, sv+r, sv+2*r)
)
T = simp(prod([A, W, C, E, D]).inv())
original = [T, A, W, C, E, D, R, S, U, V]
word = [2, 1, 5, 4, 3, 2, 6, 5, 4, 3, 7, 6, 5, 4,
        8, 7, 6, 5, 9, 8, 7, 6]
moved = original[:]
for index in word:
    i = index-1
    X, Y = moved[i:i+2]
    moved[i:i+2] = [Y, simp(Y.inv()*X*Y)]
K = W*D
expected = [W, D, R, S, U, V,
            K.inv()*T*K, K.inv()*A*K, D.inv()*C*D, D.inv()*E*D]
for X, Y in zip(moved, expected):
    equal(X, Y)
equal(prod(moved), I)
equal(prod([R, S, U, V]), I)
equal(prod([W, D, R, S, U, V]), K)
F = K.inv()
equal(F**6, I)
assert (F-I).rank() == 2
assert s.factor(F.charpoly().as_expr()) == (
    s.Symbol("lambda")-1)**2*(s.Symbol("lambda")**2-s.Symbol("lambda")+1)

# All variable generators shift by conjugation with words in the constant group.
g = R**9*W.inv()
equal(g*w, w)
equal(g*a, a.subs(n, n+3))
equal(g.inv()*(b+w), (b+w).subs(n, n+3))
equal(g.inv()*(2*b+w), (2*b+w).subs(n, n+3))
equal(g*A*g.inv(), A.subs(n, n+3))
equal(g.inv()*C*g, C.subs(n, n+3))
equal(g.inv()*E*g, E.subs(n, n+3))

# Five-branch boundary after retaining one conifold at the finite root.
change = s.Matrix.hstack(e1+3*d, r, w, d)
J2 = s.Matrix([[0, 1], [-1, 0]])
equal(change.T*J*change, s.diag(J2, J2))
Fs = s.diag(s.eye(2), s.Matrix([[1, -1], [1, 0]]))
equal(change.inv()*F*change, Fs)
x, z, y, h, X = s.symbols("x z y h X")
av = s.Matrix([x, z, y, h])
Js = s.diag(J2, J2)
Q = Fs*(I+av*av.T*Js)
norm = y*y-y*h+h*h
assert s.factor(Q.charpoly(X).as_expr() -
                (X-1)**2*(X**2-(1+norm)*X+1)) == 0
aE = s.Matrix([x, z, 0, 0])
NE = aE*aE.T*Js
equal(Q.subs({y: 0, h: 0})**6, I+6*NE)
units = [(1, 0), (0, 1), (1, 1), (-1, 0), (0, -1), (-1, -1)]
assert {(i, j) for i in range(-2, 3) for j in range(-2, 3)
        if i*i-i*j+j*j == 1} == set(units)
for yy, hh in units:
    N = Q.subs({y: yy, h: hh})-I
    equal(N**4, s.zeros(4))
    equal(N**3, NE)
    N0 = N.subs({x: 0, z: 0})
    assert N0.rank() == 1
    assert (-Js*N0).is_negative_semidefinite

print("PASS: actual six-constant braid, periodic image generators, five-branch boundary filter")
