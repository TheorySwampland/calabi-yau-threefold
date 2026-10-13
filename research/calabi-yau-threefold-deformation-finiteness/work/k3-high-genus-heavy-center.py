"""Exact arithmetic certificate for the positive-square heavy-center sector.

Let J^2=h, C^2=c>0, JC=d, A_j^2=-2, JA_j=r_j, with disjoint
centers C,A_j.  Set R=sum(r_j), n=J-C-sum(A_j), and -n^2=K.
The sector treated here has d+R<h, K>=4, 0<lambda<1, and C is
the unique heavy center.  Write t=1-lambda, y=b-1>0, u_j=1-a_j.
Its necessary equations and inequalities are

    0<t<1, 0<y<sqrt(t), t<u_j<sqrt(t),
    -(d-c)*y + sum((r_j+2)*u_j) = K,
    2*sum(u_j^2) - c*y^2 = K.

In particular K<2*l.  The strict Gram condition is

    2*d^2 > c*(2*h + sum(r_j^2)).

The Picard rank bound gives l<=18.  The first part of this script
enumerates precisely the twelve numerical data satisfying these
coarse necessary conditions, over the rank-one Fano volume list.

All twelve have c=2.  For this value, the exceptional equations give

    t = y*((d+2)*y+2)/(d-2-2*y),
    t = u*((r-2)*u+2)/(r+2-2*u).

The light root u is unique; equal degrees therefore have equal u.
It is increasing in r and t, and u_2(t)=2*t/(1+t).  The heavy root
satisfies y<(d-2)/(d+2).  Consequently, for the three mixed-degree
rows (l=3,K=4,r_j>=2), the norm forces t>2/3 and hence u_j>4/5.
The normal equation is then strictly greater than

    (4/5)*sum(r_j+2) - (d-2)^2/(d+2),

which exceeds 4 in each row.

For the two uniform l=4 rows, substitute the normal equation for
y into the norm.  The resulting increasing quadratics on 0<u<1
have value below K at u=1.

The rows (h,d,r,l,K)=(40,14,2,3,4), (54,18,3,3,4), and
(64,20,4,3,4) use the following comparison.
With q=(d-2)/(d+2), the two displayed scalar functions satisfy
sigma_r(u)>sigma_C(q*u) for d>r and 0<u<1; clearing positive
denominators makes their difference a positive multiple of
u*(d-r)*(1-u)^2.  Thus y>q*u, and the normal equation is less than
3*(r+2)-(d-2)^2/(d+2), respectively 3, 11/5, and 36/11, all <4.

The row (22,8,1,3,4) uses the effective K3 root B=J-2*C.  The
normal equation gives f.B=1/3-2*y, so nefness forces y<=1/6 and
u=(4+6*y)/9<=5/9.  The norm is then at most 50/27<4.

Three rows previously excluded by effective K3 roots or the
normal/norm equations are labeled, without redoing those proofs.
The accompanying mathematical note supplies those geometric
arguments.  This script enumerates the coarse list and evaluates
the exact rational constants in the nine direct exclusions.
It uses only the Python standard library; no numerical root
approximation or computer algebra dependency is needed.
"""

from fractions import Fraction


FANO_VOLUME = {
    1: (*range(2, 20, 2), 22),
    2: tuple(range(8, 41, 8)),
    3: (54,),
    4: (64,),
}


def partition(total, minimum=1, prefix=()):
    """Nondecreasing positive partitions with at most eighteen parts."""
    if total == 0:
        if len(prefix) >= 3:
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
                for R in range(3 * index, h - d, index):
                    for parts in partition(R // index):
                        degrees = tuple(index * part for part in parts)
                        length = len(degrees)
                        for c in range(2, d, 2):
                            K = 2 * d + 2 * R - h - c + 2 * length
                            if not 4 <= K < 2 * length:
                                continue
                            if 2 * d * d <= c * (2 * h + sum(r * r for r in degrees)):
                                continue
                            result.append((index, h, d, c, degrees, K))
    return result


def main():
    closed = {
        (1, 22, 7, 2, (1, 1, 1, 1), 6): "effective root J-3C",
        (2, 32, 10, 2, (2, 2, 2), 4): "normal/norm force u=y=1",
        (2, 40, 12, 2, (2, 2, 2, 2), 6): "normal/norm force u=y=1",
    }
    root_row = (1, 22, 8, 2, (1, 1, 1), 4)
    scalar = {
        (2, 40, 14, 2, (2, 2, 2), 4): Fraction(3),
        (3, 54, 18, 2, (3, 3, 3), 4): Fraction(11, 5),
        (4, 64, 20, 2, (4, 4, 4), 4): Fraction(36, 11),
    }
    uniform = {
        (3, 54, 15, 2, (3, 3, 3, 3), 6),
        (4, 64, 16, 2, (4, 4, 4, 4), 6),
    }
    mixed = {
        (2, 40, 12, 2, (2, 2, 4), 4),
        (3, 54, 15, 2, (3, 3, 6), 4),
        (4, 64, 16, 2, (4, 4, 8), 4),
    }
    expected = set(closed) | {root_row} | set(scalar) | uniform | mixed
    rows = coarse_list()
    assert len(rows) == 12 and set(rows) == expected, rows
    print("Coarse necessary list: 12 rows; all c=2.")
    print("Columns: index, h, d, c, rational degrees, K; exclusion")

    for row in rows:
        index, h, d, c, degrees, K = row
        if row in closed:
            label = "previously closed: " + closed[row]
        elif row == root_row:
            y_max = Fraction(1, 6)
            u_max = (4 + 6 * y_max) / 9
            norm_max = 6 * u_max * u_max
            assert norm_max == Fraction(50, 27) < K
            label = f"effective root J-2C gives norm <= {norm_max} < {K}"
        elif row in scalar:
            r = degrees[0]
            upper = 3 * (r + 2) - Fraction((d - 2) ** 2, d + 2)
            assert upper == scalar[row] < K
            label = f"scalar comparison gives normal < {upper} < {K}"
        elif row in uniform:
            length, r = len(degrees), degrees[0]
            # y=A*u-B; norm=2*l*u^2-2*y^2 is increasing on [0,1].
            A = Fraction(length * (r + 2), d - 2)
            B = Fraction(K, d - 2)
            quadratic = 2 * length - 2 * A * A
            linear = 4 * A * B
            assert quadratic > 0 and linear > 0
            norm_at_one = quadratic + linear - 2 * B * B
            assert norm_at_one < K
            label = f"normal/norm give norm < {norm_at_one} < {K}"
        else:
            assert row in mixed and len(degrees) == 3 and min(degrees) >= 2
            lower = Fraction(4, 5) * sum(r + 2 for r in degrees)
            lower -= Fraction((d - 2) ** 2, d + 2)
            assert lower > K
            label = f"light-root bound gives normal > {lower} > {K}"
        print(f"{row}; {label}")

    print("Nine direct exclusions: exact rational constants all strict.")
    print("Remaining rows after the stated geometric/scalar arguments: 0.")


if __name__ == "__main__":
    main()
