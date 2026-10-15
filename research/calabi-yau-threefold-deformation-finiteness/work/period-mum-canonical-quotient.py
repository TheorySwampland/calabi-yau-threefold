"""Canonical symplectic quotient sign of the original positive MUM."""

import sympy as sp

n = sp.symbols("n", positive=True)
eye = sp.eye(4)
j = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
t = sp.Matrix([[1, 0, 0, -2*n], [0, 1, -2*n, 0], [0, 0, 1, 0], [0, 1, -2*n, 1]])
u = sp.Matrix([1, 0, 0, 0])
assert (t - eye)**3 == 4*n**2*u*u.T*j
quotient = t.extract([1, 3], [1, 3])
j2 = sp.Matrix([[0, 1], [-1, 0]])
assert quotient == sp.Matrix([[1, 0], [1, 1]])
assert -j2*(quotient - sp.eye(2)) == sp.diag(-1, 0)

a, b, c, d = sp.symbols("a b c d", real=True)
js = sp.diag(j2, j2)
nilpotent = sp.Matrix([[0, d, a, b], [0, 0, 0, 0], [0, b, 0, c], [0, -a, 0, 0]])
k = sp.Matrix([1, 0, 0, 0])
assert nilpotent.T*js + js*nilpotent == sp.zeros(4)
assert nilpotent**3 == -a**2*c*k*k.T*js
assert nilpotent**4 == sp.zeros(4)
assert nilpotent.extract([2, 3], [2, 3]) == sp.Matrix([[0, c], [0, 0]])
assert -j2*nilpotent.extract([2, 3], [2, 3]) == sp.diag(0, c)
print("PASS: positive original MUM has a negative canonical rank-two quotient;")
print("the symbolic cubic and quotient signs are opposite.")
