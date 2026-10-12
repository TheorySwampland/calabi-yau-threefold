# Positive normal square in two curve blowups

Date: 2026-10-12. Scope: the two-blowup, projective normal-matched gluing format of [k3-blowup-bound.md](k3-blowup-bound.md), with a semistable smoothing of Picard number one. This note closes its positive-normal-square case. The argument uses the cubic intersection form of the first block, together with four elementary K3 lattice exceptions; it does not require a Fano-type assertion.

## Result

For the format in [k3-blowup-bound.md](k3-blowup-bound.md), suppose the common normal class has positive square. Then the sum of the two curve genera is uniformly bounded. Consequently this entire subclass has finitely many smooth projective deformation classes, without fixing Hodge numbers in advance.

Combining this with the nonpositive-normal-square result in that note gives finiteness for the full stated two-blowup format. It does not cover arbitrary building blocks, nonprojective central gluings, or degenerations outside that format. No numerical value for the uniform genus bound is asserted here.

## Finite first-block data

Identify the two quartic boundaries, and retain the notation

\[
H^2=(H')^2=4,\qquad
n=4H-C=-4H'+D,\qquad
k=n^2>0.
\]

Exchange the two blocks if necessary so that \(n\) is in the positive-cone component containing the ample classes. Set

\[
A=Hn,\qquad B=H'n,\qquad
c=C^2=2g(C)-2,\qquad
d=D^2=2g(D)-2.
\]

Then

\[
1\le A\le15,\qquad
k\in2\mathbf Z_{>0},\qquad
4k\le A^2,\qquad
c=64+k-8A\ge-2.
\tag{1}
\]

Indeed \(n\) and \(H\) are in the same positive component, while the nonempty effective curve \(C\) has degree \(16-A>0\). The remaining assertions are Hodge index, evenness of the K3 lattice, and nonnegativity of the genus. Thus \((A,k)\) belongs to a finite list.

Put

\[
\delta=A^2-4k.
\]

In fact \(\delta>0\). If it vanished, Hodge index would make \(n\) proportional to \(H\). The restriction image of the first block would then be a line, so its common ample restriction \(h\) would be proportional to \(n\). On the second block write

\[
h=\beta H'-b'n,\qquad b'>0.
\]

Since \(h+b'n=\beta H'\) is in the positive component, \(\beta>0\). Hence \(H'\) would also be proportional to \(n\). This contradicts the combined restriction-image rank two forced by the Picard-one smoothing formula in [k3-blowup-bound.md](k3-blowup-bound.md#rank-and-euler-number).

## Cubic constraint on the common ample class

On the first blowup let \(P=\pi^*\mathcal O_{\mathbf P^3}(1)\), let \(E\) be the exceptional divisor, and denote its anticanonical boundary by \(S=4P-E\). An ample line bundle on this block has the form

\[
L=aP-bE=\alpha P+bS,
\qquad b>0,\quad \alpha=a-4b.
\]

The common boundary restriction is

\[
h=\alpha H+bn=b(xH+n),\qquad x=\alpha/b.
\]

The intersection numbers on the first block are

\[
P^3=1,\qquad P^2S=4,\qquad PS^2=A,\qquad S^3=k.
\]

Consequently ampleness implies

\[
\frac{h^2}{b^2}=4x^2+2Ax+k>0,
\qquad
\frac{L^3}{b^3}=p_{A,k}(x):=x^3+12x^2+3Ax+k>0.
\tag{2}
\]

The positive-component condition \(nh>0\) selects

\[
x>r:=\frac{-A+\sqrt\delta}{4}.
\tag{3}
\]

The endpoint \(r\) is the isotropic direction on the side opposite \(H\) from \(n\). At this endpoint,

\[
p_{A,k}(r)=r(r^2+8r+A).
\tag{4}
\]

If this number is negative, continuity supplies a positive constant \(\varepsilon_{A,k}\) such that every common ample restriction satisfies \(x\ge r+\varepsilon_{A,k}\). Its possible rays therefore lie in a closed angular interval strictly inside the positive cone: the other endpoint is the ray of \(H\), approached as \(x\to+\infty\).

On the second block,

\[
h=\beta H'-b'n,\qquad b'>0,
\qquad
H'=\frac{h+b'n}{\beta},\quad \beta>0.
\tag{5}
\]

Thus the ray of \(H'\) lies between the rays of \(h\) and \(n\). It inherits a closed angular interval strictly inside the positive cone. Because \((H')^2=4\), the quantity \(B=nH'\) is bounded on that interval.

For clarity, normalize a ray by \(nv=1\). A compact interval of such rays away from the isotropic boundary has \(v^2\ge\eta>0\). Since \(H'=Bv\), its fixed square gives \(B=2/\sqrt{v^2}\le2/\sqrt\eta\). This bound uses only \((A,k)\), not the varying Picard lattice or its saturation.

## Exact finite exception calculation

First suppose \(\delta\) is not a square. Under (1), only four pairs can fail the strict negativity needed in (4):

| \(A\) | \(k\) | \(\delta\) |
| --- | --- | --- |
| 8 | 14 | 8 |
| 10 | 22 | 12 |
| 12 | 34 | 8 |
| 14 | 46 | 12 |

Here is an integer arithmetic certificate for the finite calculation. Since \(r<0\) and \(16-A>0\), formula (4) is nonnegative exactly when

\[
R:=8A+2k-A^2\ge0,
\qquad
(16-A)^2\delta\le R^2.
\tag{6}
\]

This follows by multiplying \(r^2+8r+A\le0\) by eight and substituting \(4r=-A+\sqrt\delta\). There is no floating-point comparison in the following enumeration.

```python
from math import isqrt

exception = []
count = 0
for A in range(1, 16):
    for k in range(2, A * A // 4 + 1, 2):
        delta = A * A - 4 * k
        if delta <= 0 or isqrt(delta) ** 2 == delta:
            continue
        if 64 + k - 8 * A < -2:
            continue
        count += 1
        R = 8 * A + 2 * k - A * A
        if R >= 0 and (16 - A) ** 2 * delta <= R * R:
            exception.append((A, k, delta))
print(count)
print(exception)
```

The executed output is

```text
28
[(8, 14, 8), (10, 22, 12), (12, 34, 8), (14, 46, 12)]
```

Each exception is decided by a root class on the boundary K3 surface.

* For \((A,k)=(8,14)\), the class \(e=n-2H\) satisfies \(e^2=-2\) and \(He=0\). K3 Riemann–Roch makes one of \(e,-e\) effective, contradicting ampleness of \(H\). This pair cannot occur.
* For \((A,k)=(12,34)\), the same argument applies to \(e=n-3H\), again with \(e^2=-2\) and \(He=0\).
* For \((A,k)=(10,22)\), take \(e=n-2H\). It has \(e^2=-2\), \(He=2\), and hence is effective. The ample class \(h\) satisfies

    \[
    he=2b(x+1)>0.
    \]

    Thus \(x>-1>r=(-10+\sqrt{12})/4\), giving the required angular gap.
* For \((A,k)=(14,46)\), take \(e=n-3H\). Again \(e^2=-2\) and \(He=2\), so it is effective, and

    \[
    he=2b(x+2)>0.
    \]

    Thus \(x>-2>r=(-14+\sqrt{12})/4\), giving the gap.

All nonsquare cases therefore bound \(B\) using actual intersection inequalities of the building block and its K3 boundary.

## Split lattice case

Suppose instead \(\delta=q^2>0\) is a square. A gap from the isotropic boundary is unnecessary. Put \(s=HH'\in\mathbf Z\). Since \(H,n\) are independent and the combined restriction image has rank two, the Gram determinant of \(H,n,H'\) is zero. Equivalently,

\[
(4B-As)^2-\delta s^2=-16\delta.
\]

It factors into the integer equation

\[
\boxed{
\bigl(4B-(A+q)s\bigr)
\bigl(4B-(A-q)s\bigr)
=-16q^2.
}
\tag{7}
\]

The nonzero right side has finitely many ordered integer factor pairs. Each determines \(s\) and \(B\), so there are only finitely many possible values of \(B\) for this \((A,k)\). This directly handles any saturation of \(\mathbf ZH+\mathbf Zn\): it uses the integral pairings \(B,s\), without assuming that \(H,n\) generate the saturated lattice.

## Genus and deformation consequence

There are finitely many pairs \((A,k)\) in (1). In every nonsquare case \(B\) is bounded by the cubic or root inequalities; in every square case it belongs to the finite factor list (7). Therefore \(B\) is uniformly bounded throughout the positive-normal-square format.

The curve genus sum satisfies

\[
\boxed{
G=g(C)+g(D)=66+k+4(B-A).
}
\tag{8}
\]

It is therefore uniformly bounded. The Euler formula gives \(h^{2,1}(X)=G+19\). The fixed-Hodge-bound theorem in [k3-blowup-bound.md](k3-blowup-bound.md) then supplies finitely many smooth projective deformation classes for this positive-square subclass. Together with that note's nonpositive-square argument, this closes the full two-curve-blowup format under its stated hypotheses.

The positivity of \(L^3\), the existence of the common ample restriction, and the combined restriction-image rank two are essential inputs. Formal normal matching alone does not provide these inequalities. In particular this theorem gives no finiteness assertion for gluing constructions with nonprojective central space.
