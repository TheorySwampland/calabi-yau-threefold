"""New exact calculation for MUM branches and their complementary pair."""

import sympy as sp


def main():
    n = sp.Symbol("n", integer=True, positive=True)
    p = sp.Symbol("p", integer=True)
    x, y, z, t = sp.symbols("x y z t")
    identity = sp.eye(4)
    j = sp.Matrix(
        [[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]]
    )
    e1, e2, r, d = [identity[:, i] for i in range(4)]
    h, w = e2 + d, e2 + 3 * r

    def simple(matrix):
        return matrix.applyfunc(sp.factor)

    def equal(left, right):
        assert simple(left - right) == sp.zeros(*left.shape)

    def transvection(vector):
        return identity + vector * vector.T * j

    a = e1 + 8 * r + (n + 3) * h
    c = e1 + 2 * r + (1 - n) * h
    e = 2 * e1 + r + (1 - 2 * n) * h
    finite = transvection(w) * transvection(d)
    k = finite * transvection(r).inv()
    mum = simple((transvection(a) * transvection(c) * transvection(e)
                  * transvection(r) * k).inv())
    quotient = simple((mum - transvection(w).inv()) / (2 * n))
    for entry in quotient:
        assert all(coefficient.is_Integer for coefficient in sp.Poly(entry, n).all_coeffs())
    u = k.inv() * e1
    v = sp.Matrix([x, y, z, t])
    assert sp.factor((mum * transvection(v) - identity).det()
                     - 4 * n**2 * (u.T * j * v)[0]**2) == 0
    assert sp.factor((k * transvection(v) - identity).det()) == -x**2
    assert sp.factor(sp.trace(k * transvection(v.subs(x, 0)))
                     - (3 - y**2 + y * t - t**2)) == 0
    print("PASS: MUM reduction modulo 2*n and both determinant identities.")

    pairs = {(yy, tt) for yy in range(-2, 3) for tt in range(-2, 3)
             if yy**2 - yy * tt + tt**2 <= 3}
    assert {yy**2 - yy * tt + tt**2 for yy, tt in pairs} == {0, 1, 3}
    rotation = sp.Matrix([[0, 1], [-1, 1]])
    for start, norm in [(sp.Matrix([1, 0]), 1), (sp.Matrix([1, -1]), 3)]:
        orbit = {tuple(rotation**i * start) for i in range(6)}
        assert orbit == {(yy, tt) for yy, tt in pairs
                         if yy**2 - yy * tt + tt**2 == norm}

    unit_product = k * transvection(w + p * r)
    equal(unit_product**4 - identity, (2 * p**2 - 4) * r * r.T * j)
    long_product = k * transvection(w - d + p * r)
    expected = sp.zeros(4)
    expected[2:4, 0:2] = sp.Matrix([[p**2 + 2, -3 * p], [-3 * p, 6]])
    equal(long_product**2 - identity, expected)
    assert sp.factor(expected[2:4, 0:2].det() - 3 * (4 - p**2)) == 0
    plus_projection = simple((long_product + identity) * expected)
    minus_projection = simple((long_product - identity) * expected)
    equal(plus_projection, (p**2 - 4) * r * r.T * j)
    assert minus_projection[3, 1] == -12
    equal((long_product.subs(p, 2).inv())**2 - identity,
          6 * (r - d) * (r - d).T * j)
    print("PASS: the finite complementary normal forms and their nilpotent powers.")


if __name__ == "__main__":
    main()
