"""Batch 37: full nine-factor Seifert kernel and the candidate cut relation."""
import sympy as sp

n = sp.symbols("n", integer=True, positive=True)
J = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1],
               [-1, 0, 0, 0], [0, -1, 0, 0]])
I4 = sp.eye(4)
a = sp.Matrix([1, n, 0, 0])
w = sp.Matrix([0, 1, 3, 0])
b = sp.Matrix([1, -n, 0, 0])
d = sp.Matrix([0, 0, 0, 1])
r = sp.Matrix([0, 0, 1, 0])
s = sp.Matrix([-3, 1, 0, 0])
V = sp.Matrix.hstack(a, w, b + w, 2*b + w, d, r, s, s+r, s+2*r)


def clean(matrix):
    return matrix.applyfunc(sp.expand)


def same(left, right):
    assert clean(left-right) == sp.zeros(*left.shape)


def seifert(vectors):
    gram = vectors.T * J * vectors
    L = sp.eye(vectors.cols)
    for i in range(vectors.cols):
        for j in range(i+1, vectors.cols):
            L[i, j] = -gram[i, j]
    return L


L = seifert(V)
base = [0, 1, 5, 4]
other = [2, 3, 6, 7, 8]
B = V[:, base]
assert abs(B.det()) == 1
K = sp.zeros(9, 5)
for column, index in enumerate(other):
    K[index, column] = 1
    for base_index, coefficient in zip(base, B.inv()*V[:, index]):
        K[base_index, column] -= coefficient
same(V*K, sp.zeros(4, 5))

# A unimodular basis of the entire relation lattice.
v = sp.Matrix([0, 0, 1, -2, 1])
u = sp.Matrix([-2, 1, 0, 0, 0])
x = sp.eye(5)[:, 2] - (45*n**2 + 30*n + 10)*v
p = u + (3*n+1)*v
z = sp.eye(5)[:, 0] + (60*n**2+26*n+5)*v - (10*n+2)*p
delta_coordinates = sp.Matrix([-6, 3, 3, -5, 2])
M = sp.Matrix.hstack(v, x, p, z, delta_coordinates)
assert sp.expand(M.det()) == 1
hyperbolic = sp.Matrix([[0, 1], [1, 0]])
expected = sp.diag(hyperbolic, 2*n*hyperbolic, sp.zeros(1))
same(M.T*K.T*L*K*M, expected)

delta = K*delta_coordinates
assert delta == sp.Matrix([0, 3, -6, 3, 0, 1, 3, -5, 2])
e1 = sp.Matrix([1, 0, 0, 0])
same(L*delta, -V.T*J*e1)

# Elementary Hurwitz covariance, including all off-block entries.
for index in range(8):
    pairing = (V[:, index].T*J*V[:, index+1])[0]
    mutation = sp.eye(9)
    mutation[index:index+2, index:index+2] = sp.Matrix([[0, 1], [1, pairing]])
    transformed = clean(V*mutation)
    same(seifert(transformed), mutation.T*L*mutation)
    same(seifert(transformed)*mutation.inv()*delta, -transformed.T*J*e1)

# Batch36 target, expressed in standard (e1,e2,f1,f2) coordinates.
target = sp.Matrix.hstack(
    sp.Matrix([0, 0, 0, 1]),
    sp.Matrix([-3, 1, 0, 18]),
    sp.Matrix([-1, 1, 0, 15]),
    sp.Matrix([2*n-1, 1, 0, 12]),
)
L4 = seifert(target)
assert L4 == sp.Matrix([[1, 1, 1, 1], [0, 1, 3, 6],
                       [0, 0, 1, 3], [0, 0, 0, 1]])
same(L4, L.extract([4, 6, 7, 8], [4, 6, 7, 8]))
relation = sp.Matrix([3*(n-1), -n, n+1, -1])
same(target*relation, sp.zeros(4, 1))
assert sp.expand((relation.T*L4*relation)[0] - 8*(n-1)**2) == 0
# This square has a primitive representative in the U summand:
test = sp.Matrix([1, 4*(n-1)**2, 0, 0, 0])
assert sp.expand((test.T*expected*test)[0] - 8*(n-1)**2) == 0

# New normalization comparison for the standard five-factor prefix.
V5 = V[:, :5]
L5 = L[:5, :5]
prefix_relation = sp.Matrix([0, 1, -2, 1, 0])
same(V5*prefix_relation, sp.zeros(4, 1))
same(L5*prefix_relation, -V5.T*J*(e1/3))
minors = [sp.expand(V5[:, [j for j in range(5) if j != i]].det())
          for i in range(5)]
assert minors == [0, 6*n, 12*n, 6*n, 0]
P5 = I4
for index in range(5):
    vector = V5[:, index]
    P5 = clean(P5*(I4+vector*vector.T*J))
same((P5-I4)**3, -(6*n)**2*(e1/3)*(e1/3).T*J)

print("PASS: full relation lattice U + U(2n) + 0 and primitive boundary normalization")
print("PASS: Hurwitz covariance and the candidate's primitive four-factor relation")
print("PASS: prefix index 6n and boundary coefficient 1/3 comparison")

