"""Exact exclusion of the K=2 positive-square heavy-center interior.

Local data: J^2=h, C^2=c>0, JC=d, A_j^2=-2, JA_j=r_j, with
pairwise disjoint centers C,A_j.  Write R=sum(r_j), l=len(r_j),
n=J-C-sum(A_j).  This certificate uses the necessary conditions

    d+R<h, c positive and even,
    K=-n^2=2*d+2*R-h-c+2*l=2,
    2*d^2 > c*(2*h+sum(r_j^2)),

and the Picard-rank bound l<=18.  On the high-C-heavy interior,
write y=b-1>0, u_j=1-a_j, and sigma=1-lambda, with

    0<sigma<1, sigma<u_j<sqrt(sigma),
    2=sum((r_j+2)*u_j)-(d-c)*y,
    2=2*sum(u_j^2)-c*y^2,
    sigma=y*((d+c)*y+c)/(d-c-c*y),
    sigma=u_j*((r_j-2)*u_j+2)/(r_j+2-2*u_j).

The norm implies l>=2.  The Gram inequality and d<h imply c<d.
Thus the coarse enumeration below is finite and contains 25 rows.

For fixed r and sigma, the rational scalar polynomial is

    (r-2)*u^2+2*(1+sigma)*u-(r+2)*sigma.

Its derivative is positive for 0<u<1 and r>=1.  Equal rational
degrees therefore have equal light coefficients.  Every coarse
row has either a single rational degree or two distinct degrees,
the latter with exactly two rational centers.

In a uniform row, eliminate y using the normal equation, and set

    T(u)=(r-2)*u^2+2*u, V(u)=r+2-2*u, sigma=T/V.

The norm and high-C scalar become a quadratic N(u) and a cubic
G(u), after clearing constant denominators and V.  Since V>0 on
0<u<1, every admissible solution is a common zero of N,G.

In a mixed row, let u,w correspond to r_1,r_2.  Eliminate y from
the normal equation and sigma from the r_1 scalar.  This leaves
the norm N(u,w), the high-C scalar G(u,w), and the r_2 scalar
A(u,w).  Their Groebner basis over QQ is [1] in all seven rows.

Seventeen uniform rows have gcd(N,G)=1.  The sole nonconstant gcd
is u-1, at (index,h,d,c,r_j)=(3,54,24,8,(3,3)).  This forces
sigma=1, lambda=0, y=1/2, outside the requested open interior.
It is the parameter-zero quadric genus-five pencil datum.  The
associated pencil geometry is established separately; existence
of the entire two-line center configuration is not asserted.

Run with:
    uv run --with sympy <path-to-this-file>

All computations use exact integers and rational numbers.  No
root approximation or geometric realizability assumption is used
to discard the 24 inconsistent scalar systems.
"""

from collections import Counter

import sympy as sp


FANO_VOLUME = {
    1: (*range(2, 20, 2), 22),
    2: tuple(range(8, 41, 8)),
    3: (54,),
    4: (64,),
}


def partition(total, minimum=1, prefix=()):
    """Nondecreasing positive partitions with two to eighteen parts."""
    if total == 0:
        if len(prefix) >= 2:
            yield prefix
        return
    if len(prefix) == 18:
        return
    for first in range(minimum, total + 1):
        yield from partition(total - first, first, prefix + (first,))


def coarse_list():
    result = []
    for index, volumes in FANO_VOLUME.items():
        for h in volumes:
            for d in range(index, h, index):
                for R in range(2 * index, h - d, index):
                    for parts in partition(R // index):
                        degrees = tuple(index * part for part in parts)
                        c = 2 * d + 2 * R - h + 2 * len(degrees) - 2
                        if c < 2 or c >= d or c % 2:
                            continue
                        if 2 * d * d <= c * (2 * h + sum(r * r for r in degrees)):
                            continue
                        result.append((index, h, d, c, degrees))
    return result


def primitive(expression, *variables):
    numerator = sp.together(expression).as_numer_denom()[0]
    polynomial = sp.Poly(numerator, *variables, domain=sp.QQ)
    return polynomial.primitive()[1].as_expr()


def classify():
    u, w = sp.symbols("u w")
    rows = coarse_list()
    assert len(rows) == 25, rows
    assert Counter(row[0] for row in rows) == {1: 6, 2: 10, 3: 6, 4: 3}
    count = Counter()
    survivor = []
    print("Coarse K=2 high-C-heavy list: 25 rows.")
    print("Columns: index, h, d, c, rational degrees; exact scalar result")

    for row in rows:
        index, h, d, c, degrees = row
        r = degrees[0]
        T = (r - 2) * u * u + 2 * u
        V = r + 2 - 2 * u

        if len(set(degrees)) == 1:
            length = len(degrees)
            y = (length * (r + 2) * u - 2) / (d - c)
            N = primitive(2 * length * u * u - c * y * y - 2, u)
            G = primitive(
                ((d + c) * y * y + c * y) * V
                - (d - c - c * y) * T,
                u,
            )
            common = sp.Poly(sp.gcd(N, G), u, domain=sp.QQ).monic()
            if common.degree() == 0:
                count["uniform constant gcd"] += 1
                print(f"{row}; gcd=1")
            else:
                assert row == (3, 54, 24, 8, (3, 3)), (row, common)
                assert common.as_expr() == u - 1, common
                sigma = sp.cancel(T / V).subs(u, 1)
                heavy_shift = y.subs(u, 1)
                assert sigma == 1 and heavy_shift == sp.Rational(1, 2)
                survivor.append((row, sigma, heavy_shift))
                print(f"{row}; gcd=u-1, sigma=1, lambda=0, y=1/2")
        else:
            assert len(degrees) == 2, row
            r2 = degrees[1]
            y = ((r + 2) * u + (r2 + 2) * w - 2) / (d - c)
            N = primitive(2 * u * u + 2 * w * w - c * y * y - 2, u, w)
            G = primitive(
                ((d + c) * y * y + c * y) * V
                - (d - c - c * y) * T,
                u, w,
            )
            A = primitive(
                ((r2 - 2) * w * w + 2 * w) * V
                - (r2 + 2 - 2 * w) * T,
                u, w,
            )
            basis = sp.groebner([N, G, A], w, u, domain=sp.QQ)
            assert list(basis) == [1], (row, basis)
            count["mixed unit ideal"] += 1
            print(f"{row}; Groebner basis=[1]")

    assert count == {"uniform constant gcd": 17, "mixed unit ideal": 7}, count
    assert survivor == [((3, 54, 24, 8, (3, 3)), 1, sp.Rational(1, 2))]
    print("Uniform constant gcd: 17; mixed unit ideal: 7; endpoint: 1.")
    print("Survivors with 0<lambda<1: 0.")


if __name__ == "__main__":
    classify()
