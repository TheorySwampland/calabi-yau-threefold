# Positive normal square for rank-one Fano blowups

Date: 2026-10-12. Scope: projective normal-matched K3 gluings of two single smooth-curve blowups of smooth Picard-one Fano threefolds, with a semistable smoothing of Picard number one. This extends the positive-square argument of [k3-positive-normal.md](k3-positive-normal.md) to every smooth Picard-one Fano type. It supplies the positive-square input to [k3-fano-gluing.md](k3-fano-gluing.md).

## Result

Let

\[
Y_i=\operatorname{Bl}_{C_i}V_i,
\]

where \(V_i\) is a smooth projective Fano threefold of Picard number one and \(C_i\) is a nonempty smooth connected curve contained in a smooth anticanonical K3 surface. Suppose the two strict-transform K3 boundaries are identified with matched normal bundles, the resulting two-component gluing is projective, and a semistable smoothing has smooth strict Calabi–Yau fiber of Picard number one.

If the normal class has positive square, then both curve genera and their degrees with respect to the primitive Fano polarizations are uniformly bounded. The genera, Fano types, curves, K3 surfaces, and gluing maps may all vary.

The proof below gives boundedness, not an explicit numerical upper bound. Combined with the nonpositive-square and finite-type arguments in [k3-fano-gluing.md](k3-fano-gluing.md), it gives finiteness of smooth projective deformation classes in the full stated format. It makes no claim for arbitrary building blocks or nonprojective central gluings.

## Numerical datum

Write

\[
-K_{V_i}=\iota_i P_i,\qquad d_i=P_i^3,
\qquad H_i=P_i|_S,\qquad h_i=H_i^2=\iota_i d_i.
\]

Here \(P_i\) is the primitive ample generator. No very-ampleness assumption on \(P_i\) or \(H_i\) is used.

There are seventeen possible index-degree pairs:

| Index \(\iota\) | Degree \(d\) |
| --- | --- |
| 1 | \(2,4,6,8,10,12,14,16,18,22\) |
| 2 | \(1,2,3,4,5\) |
| 3 | \(2\) |
| 4 | \(1\) |

This is the smooth Picard-one Fano classification recalled in [Kuznetsov–Prokhorov, introduction after equation (1.2)](https://arxiv.org/html/2312.13782v2#S1).

On the common K3 surface, normal matching gives

\[
n=\iota_1H_1-C_1=-\iota_2H_2+C_2.
\tag{1}
\]

Suppose \(k=n^2>0\), and exchange the two blocks if needed so that \(n\) belongs to the positive-cone component containing the ample classes. For the first block abbreviate

\[
\iota=\iota_1,\quad d=d_1,\quad h=h_1,\quad H=H_1,
\quad A=Hn,\quad c=C_1^2.
\]

Then

\[
1\le A<\iota h,\qquad
k\in2\mathbf Z_{>0},\qquad
hk\le A^2,\qquad
c=\iota^2h+k-2\iota A\ge-2.
\tag{2}
\]

The degree of the first curve is \(HC_1=\iota h-A>0\), the K3 lattice is even, and \(c=2g(C_1)-2\). Thus \((\iota,d,A,k)\) belongs to a finite list.

Put

\[
\delta=A^2-hk.
\]

The combined restriction image of the two blocks in \(H^2(S,\mathbf Q)\) has rank two, by the Picard-one semistable formula used in [k3-fano-gluing.md](k3-fano-gluing.md). It follows that \(\delta>0\). Indeed, if \(\delta=0\), Hodge index makes \(H\) and \(n\) proportional, so the first restriction image and its common ample class \(\ell\) lie on that line. On the second block,

\[
\ell=\beta H_2-b'n,\qquad b'>0.
\]

As \(\ell+b'n\) and \(H_2\) are in the same positive component, \(\beta>0\). Hence \(H_2\) is proportional to \(n\) as well, contradicting the combined rank two.

## Cubic inequality

Let \(P\) denote the pullback of the primitive polarization to the first blowup, \(E\) its exceptional divisor, and \(S=\iota P-E\) its anticanonical boundary. An ample line bundle has the form

\[
L=aP-bE=\alpha P+bS,
\qquad b>0,\qquad \alpha=a-\iota b.
\]

Its boundary restriction is the common ample class

\[
\ell=\alpha H+bn=b(xH+n),\qquad x=\alpha/b.
\]

The intersection numbers are

\[
P^3=d,\qquad P^2S=h,\qquad PS^2=A,\qquad S^3=k.
\]

Thus

\[
\ell^2/b^2=hx^2+2Ax+k>0,
\qquad
L^3/b^3=f(x):=dx^3+3hx^2+3Ax+k>0.
\tag{3}
\]

The positive-component condition \(n\ell>0\) selects

\[
x>r:=\frac{-A+\sqrt\delta}{h}.
\tag{4}
\]

At the isotropic endpoint,

\[
f(r)=r\bigl(dr^2+2hr+A\bigr).
\tag{5}
\]

If \(f(r)<0\), positivity in (3) excludes a fixed interval immediately to the right of \(r\). Therefore the rays of \(\ell\) lie in a closed angular interval strictly inside the positive cone, with the ray of \(H\) as the other limiting endpoint when \(x\to+\infty\).

The second-block relation gives

\[
H_2=\frac{\ell+b'n}{\beta},\qquad \beta>0.
\tag{6}
\]

Its ray lies between those of \(\ell\) and \(n\), and hence in another closed angular interval strictly inside the positive cone. Since \(H_2^2=h_2\), the pairing

\[
B=nH_2
\]

is bounded on this interval. Explicitly, normalize rays by \(nv=1\). The compact interval has \(v^2\ge\eta>0\), so \(H_2=Bv\) gives \(B=\sqrt{h_2/v^2}\le\sqrt{h_2/\eta}\). The constant depends only on the numerical first-block data and the second Fano type, all chosen from finite lists.

## Root certificate

Suppose \(\delta\) is not a square. Among the data in (2) with \(\delta>0\), there are 168 such cases. Exactly sixteen satisfy \(f(r)\ge0\). Every one admits the following integral root \(e\in\mathbf ZH+\mathbf Zn\).

| \(\iota\) | \(d\) | \(A\) | \(k\) | Root \(e\) | \(He\) | \(ne\) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 14 | 8 | 4 | \(2n-H\) | 2 | 0 |
| 1 | 18 | 11 | 6 | \(2n-H\) | 4 | 1 |
| 1 | 22 | 7 | 2 | \(4n-H\) | 6 | 1 |
| 1 | 22 | 10 | 4 | \(3n-H\) | 8 | 2 |
| 1 | 22 | 12 | 6 | \(2n-H\) | 2 | 0 |
| 1 | 22 | 14 | 8 | \(2n-H\) | 6 | 2 |
| 1 | 22 | 15 | 10 | \(3n-2H\) | 1 | 0 |
| 2 | 5 | 5 | 2 | \(2n-H\) | 0 | \(-1\) |
| 2 | 5 | 15 | 22 | \(2n-3H\) | 0 | \(-1\) |
| 3 | 2 | 11 | 18 | \(4n-5H\) | 14 | 17 |
| 3 | 2 | 12 | 22 | \(n-2H\) | 0 | \(-2\) |
| 3 | 2 | 13 | 26 | \(n-2H\) | 1 | 0 |
| 4 | 1 | 8 | 14 | \(n-2H\) | 0 | \(-2\) |
| 4 | 1 | 10 | 22 | \(n-2H\) | 2 | 2 |
| 4 | 1 | 12 | 34 | \(n-3H\) | 0 | \(-2\) |
| 4 | 1 | 14 | 46 | \(n-3H\) | 2 | 4 |

Each row has \(e^2=-2\). When \(He=0\), K3 Riemann–Roch makes one of \(e,-e\) effective, contradicting ampleness of \(H\). These five rows cannot occur.

In the remaining rows \(He>0\), so Riemann–Roch makes \(e\) effective. Write \(e=uH+vn\) and \(p=He\); all the listed coefficients \(v\) are positive. The root identity gives

\[
p^2+2h=v^2\delta.
\]

Consequently

\[
(n+rH)e
=\frac{\sqrt\delta}{h}\bigl(p-v\sqrt\delta\bigr)<0.
\tag{7}
\]

On the other hand, ampleness requires \(\ell e=b(px+ne)>0\). Since \(p>0\), this imposes

\[
x>-\frac{ne}{p}>r.
\tag{8}
\]

It supplies precisely the angular gap needed above, even though the endpoint cubic did not. Thus every nonsquare case bounds \(B\).

Here is the complete integer arithmetic certificate for the finite list and its roots. Set

\[
U=2(h^2-dA)>0,
\qquad
R=hdk+Ah^2-2dA^2.
\]

Substitution in (5) gives

\[
h^2\bigl(dr^2+2hr+A\bigr)=U\sqrt\delta-R.
\]

Because \(r<0\), the condition \(f(r)\ge0\) is equivalent to \(R\ge0\) and \(U^2\delta\le R^2\). The following code tests these integer inequalities and the root identities; it makes no numerical approximation to \(r\).

```python
from math import isqrt

fano = (
    [(1, d) for d in (2, 4, 6, 8, 10, 12, 14, 16, 18, 22)]
    + [(2, d) for d in range(1, 6)]
    + [(3, 2), (4, 1)]
)
# A root is u*H + v*n.
root = {
    (1, 14, 8, 4): (-1, 2),
    (1, 18, 11, 6): (-1, 2),
    (1, 22, 7, 2): (-1, 4),
    (1, 22, 10, 4): (-1, 3),
    (1, 22, 12, 6): (-1, 2),
    (1, 22, 14, 8): (-1, 2),
    (1, 22, 15, 10): (-2, 3),
    (2, 5, 5, 2): (-1, 2),
    (2, 5, 15, 22): (-3, 2),
    (3, 2, 11, 18): (-5, 4),
    (3, 2, 12, 22): (-2, 1),
    (3, 2, 13, 26): (-2, 1),
    (4, 1, 8, 14): (-2, 1),
    (4, 1, 10, 22): (-2, 1),
    (4, 1, 12, 34): (-3, 1),
    (4, 1, 14, 46): (-3, 1),
}
exception = set()
count = 0
for i, d in fano:
    h = i * d
    for A in range(1, i * h):
        for k in range(2, A * A // h + 1, 2):
            delta = A * A - h * k
            if delta <= 0 or isqrt(delta) ** 2 == delta:
                continue
            if i * i * h + k - 2 * i * A < -2:
                continue
            count += 1
            U = 2 * (h * h - d * A)
            R = h * d * k + A * h * h - 2 * d * A * A
            assert U > 0
            if R >= 0 and U * U * delta <= R * R:
                exception.add((i, d, A, k))
assert exception == set(root)
orthogonal = 0
for (i, d, A, k), (u, v) in root.items():
    h = i * d
    delta = A * A - h * k
    p = h * u + A * v
    assert h * u * u + 2 * A * u * v + k * v * v == -2
    assert p >= 0 and v > 0
    assert p * p + 2 * h == v * v * delta
    orthogonal += p == 0
print(count, len(exception), orthogonal)
```

Its output is

```text
168 16 5
```

## Split lattice

If \(\delta=q^2>0\) is a square, no angular gap is needed. Let

\[
s=HH_2\in\mathbf Z,\qquad B=nH_2\in\mathbf Z.
\]

The classes \(H,n\) are independent and span the combined rank-two restriction image. The vanishing Gram determinant of \(H,n,H_2\) gives

\[
(hB-As)^2-\delta s^2=-hh_2\delta.
\]

Thus

\[
\boxed{
\bigl(hB-(A+q)s\bigr)
\bigl(hB-(A-q)s\bigr)
=-hh_2q^2.
}
\tag{9}
\]

The nonzero right side has finitely many ordered integer factor pairs, each determining \(s\) and \(B\). Since \(h_2\) also belongs to the finite Fano list, this bounds \(B\) in every split case. The argument uses integral pairings directly, so it does not assume that \(H,n\) generate the saturated K3 sublattice.

## Consequence

All first-block numerical data form a finite list. The cubic and root inequalities bound \(B\) in every nonsquare case, while (9) gives a finite list in every square case. Therefore \(B\) is uniformly bounded.

The two curve degrees and squares are

\[
\begin{aligned}
H_1C_1&=\iota_1h_1-A,&
C_1^2&=\iota_1^2h_1+k-2\iota_1A,\\
H_2C_2&=\iota_2h_2+B,&
C_2^2&=\iota_2^2h_2+k+2\iota_2B.
\end{aligned}
\tag{10}
\]

They are uniformly bounded, hence so are the two genera. This proves the positive-normal-square input required in [k3-fano-gluing.md](k3-fano-gluing.md).

The proof uses actual ampleness on both blowups, their cubic intersection forms, the smooth K3 boundary, and the rank-two restriction image forced by the Picard-one smoothing. Normal-bundle matching alone does not provide those hypotheses. In particular the argument does not apply to nonprojective central gluings or to arbitrary higher-Picard-rank Fano building blocks.
