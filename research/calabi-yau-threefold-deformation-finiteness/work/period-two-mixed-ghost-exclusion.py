"""New Batch 34 identities for the two mixed-node MUM ghost exclusion."""

import sympy as sp


def assert_zero(matrix):
    assert all(sp.expand(entry) == 0 for entry in matrix)


J = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1],
               [-1, 0, 0, 0], [0, -1, 0, 0]])
J2 = sp.Matrix([[0, 1], [-1, 0]])
I4 = sp.eye(4)
I2 = sp.eye(2)


def rank_one(vector, form):
    return vector * vector.T * form


n = sp.symbols("n", nonzero=True, real=True)
T = sp.Matrix([[1, 0, 0, -2*n], [0, 1, -2*n, 0],
               [0, 0, 1, 0], [0, 1, -2*n, 1]])
e1 = sp.Matrix([1, 0, 0, 0])
f2 = sp.Matrix([0, 0, 0, 1])
N = T-I4
assert_zero(T.T*J*T-J)
assert_zero(N**3-4*n**2*rank_one(e1, J))
assert_zero(N**2*sp.Matrix.hstack(e1, f2))
assert (N**2).rank() == 2
assert T.extract([1, 3], [1, 3]) == sp.Matrix([[1, 0], [1, 1]])
assert T.extract([0, 3], [0, 3]) == sp.Matrix([[1, -2*n], [0, 1]])
print("PASS: original MUM canonical plane and negative unit quotient")

u1, u2, v1, v2, a, b, t = sp.symbols("u1 u2 v1 v2 a b t", real=True)
u = sp.Matrix([u1, u2])
v = sp.Matrix([v1, v2])
Nu = rank_one(u, J2)
Nv = rank_one(v, J2)
U = I2-a*Nu
V = I2-b*Nv
pairing = (u.T*J2*v)[0]
assert sp.expand(sp.trace(U*V)-2+a*b*pairing**2) == 0
assert_zero(U*(I2-b*rank_one(t*u, J2))
            -(I2-(a+b*t**2)*Nu))
print("PASS: two negative unipotents force a negative parallel product")

p, q, r = sp.symbols("p q r", real=True)
A = sp.diag(1, -1)
C = sp.Matrix([[p, q], [r, -p]])
U = A*C
assert_zero(C*C-(p**2+q*r)*I2)
assert_zero(A*U*A-U.adjugate())
assert sp.trace(U) == 2*p
assert sp.expand(U.det()-p**2-q*r) == 0
print("PASS: two involutions conjugate their product to its inverse")

x, y, t = sp.symbols("x y t", real=True)
pvec = e1
qvec = sp.Matrix([x, y, 2, t])
k = pvec+qvec
X = (I4+rank_one(pvec, J))*(I4+rank_one(qvec, J))
assert (pvec.T*J*qvec)[0] == 2
assert_zero(X.T*J*X-J)
assert_zero(X**2-I4+2*rank_one(k, J))
assert sp.factor(X.charpoly().as_expr()) == (sp.Symbol("lambda")-1)**2*(sp.Symbol("lambda")+1)**2
print("PASS: the actual two-conifold product has negative square logarithm")

w = sp.Matrix([0, 1, 3, 0])
d = f2
K = (I4+rank_one(w, J))*(I4+rank_one(d, J))
C = I4+rank_one(w-d, J)
B = K*C
assert_zero(K**6-I4)
assert_zero(B**2-I4+6*rank_one(d, J))
projector = (B+I4)**2/4
assert_zero(projector**2-projector)
assert projector.rank() == 2
assert_zero((B-I4)*projector)
print("PASS: the norm-three triangle gives the other negative mixed node")
