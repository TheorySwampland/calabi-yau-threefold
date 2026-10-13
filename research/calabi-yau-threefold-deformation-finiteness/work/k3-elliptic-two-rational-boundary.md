# Elliptic and two rational centers at the boundary

Date: 2026-10-14. Status: an exact arithmetic proof of the finite exclusion originally used in [k3-four-center-boundary.md](k3-four-center-boundary.md), retained with its endpoint calculation. The later [structural positive-branch exclusion](k3-many-rational-center.md#finiteness-and-the-elliptic-extension) replaces the certificate in the theorem and applies to any number of rational centers.

## Result

For one low-genus center on the first block and one elliptic plus two disjoint rational centers on the second, the cube equation alone has genuine numerical zero rays. It therefore cannot be replaced by a universal strict cube inequality.

The stronger limiting intersection-form equation is decisive. After its volume estimate, the only remaining interior cases are twenty-eight numerical possibilities on \(\mathbf P^3\). The exact interval certificate below excludes all twenty-eight. The remaining directions are the universal elliptic pencil and two rational pencil families. Their coefficient and integrality bounds exclude an unbounded first polarization.

The arithmetic originally supplied the last finite step of the four-center theorem. That step is now also proved structurally by the [fixed-heavy-degree bound](k3-fixed-heavy-volume.md) and the [effective residual-conic obstruction](k3-heavy-conic-obstruction.md), so the twenty-eight-case certificate is optional. This note does not assert the general deformation-finiteness conjecture.

## Boundary equation

Write \(J=iH\) for the second primitive Fano polarization multiplied by its index. Let \(E,R_1,R_2\) be disjoint smooth centers, with \(E\) elliptic and \(R_j\) rational. Put

\[
q=JE,\qquad r_j=JR_j,\qquad
n=-J+E+R_1+R_2,\qquad n^2=-K.
\]

Then

\[
v=J^2=2q+2r_1+2r_2+4-K,
\qquad K\ge4\text{ even},
\tag{1}
\]

and \(q,r_1,r_2\) are positive multiples of \(i\).

A normalized future boundary ray is

\[
f=-n+pE+uR_1+wR_2
 =J-(1-p)E-(1-u)R_1-(1-w)R_2,
\]

with \(p,u,w\le1\). Normal orthogonality and square zero give

\[
qp+(r_1+2)u+(r_2+2)w=K,\qquad
u^2+w^2=K/2.
\tag{2}
\]

Its second-block lift \(D\) has cubic

\[
D^3=-K-qp^3-(r_1-2)u^3-(r_2-2)w^3.
\tag{3}
\]

The limiting nef argument forces this cubic to vanish. Also \(fE=q>0\) and

\[
fR_1=r_1+2-2u>0,\qquad fR_2=r_2+2-2w>0.
\]

These pairings orient the null ray and show that testing positivity only on the three center curves adds no further restriction to \(u,w\le1\).

## Intersection-form input

The geometric argument in [k3-four-center-boundary.md](k3-four-center-boundary.md) uses the form

\[
Q_D(A,B)=DAB.
\]

It has at most one positive direction. The equalities \(D^3=D^2S=DS^2=0\) imply a proportionality of curve functionals

\[
D^2=\lambda DS,\qquad \lambda=1-p^2\ge0.
\]

Consequently

\[
|p|\le1,
\qquad
(r_j-2)u_j^2+2(1+p^2)u_j-(r_j+2)p^2=0,
\tag{4}
\]

where \(u_1=u,u_2=w\). The exceptional-divisor diagonal entries are

\[
Q_D(\mathcal E_E,\mathcal E_E)=-qp,\qquad
Q_D(\mathcal E_{R_j},\mathcal E_{R_j})
 =-2-(r_j-2)u_j.
\tag{5}
\]

Different exceptional divisors are orthogonal for this form.

If \(p<0\), the elliptic exceptional entry is positive. Every rational coefficient must then be on the nonnegative root of (4): the negative root, when it exists, would give a second positive exceptional entry. Thus \(0\le u,w\le1\), and (2) forces

\[
K=4,\qquad u=w=1,\qquad p=-1.
\tag{6}
\]

If \(p=0\), every allowed rational coefficient is zero or negative, contradicting the positive right side of the first equation in (2).

For \(p>0\), there must be exactly one negative rational coefficient. If both were nonnegative, the same norm argument would give \(K=4,u=w=1,p=1\), but then the first equation in (2) would read \(q+r_1+r_2+4=4\). Two negative roots would give two positive exceptional entries. After relabeling, write

\[
u=-x<0,\qquad w=y\ge0,\qquad r=r_1>2,\quad s=r_2.
\]

The exact roots are

\[
\begin{aligned}
x(p)&=\frac{1+p^2+\sqrt{(1+p^2)^2+(r^2-4)p^2}}{r-2},\\
y(p)&=\frac{(s+2)p^2}
 {1+p^2+\sqrt{(1+p^2)^2+(s^2-4)p^2}}.
\end{aligned}
\tag{7}
\]

Both are strictly increasing for \(0<p<1\), with

\[
x(0)=\frac2{r-2},\quad y(0)=0,\qquad
x(1)=\frac{r+2}{r-2},\quad y(1)=1.
\tag{8}
\]

For example, with \(z=p^2\), implicit differentiation of the light-root equation gives

\[
\frac{dy}{dz}
 =\frac{s+2-2y}{2((s-2)y+1+z)}>0.
\]

The heavy-root derivative has positive numerator \(2x+r+2\) and positive denominator \(2((r-2)x-1-z)\). Thus the norm equation

\[
2(x(p)^2+y(p)^2)=K
\tag{9}
\]

has at most one solution in \(0<p<1\) for fixed \(K,r,s\).

## Volume reduction

The separate volume argument in the main proof excludes Fano indices one and two when \(p>0\), and permits volume \(54\) only at \(p=1\). The elliptic exceptional contribution fits that argument because its incidence and volume terms are

\[
I_E=qp,\qquad V_E=q(2-p),\qquad
\frac{V_E}{I_E}=\frac2p-1.
\]

This note uses that volume reduction as an input. Its remaining task is the exact exclusion of \(0<p<1\) at \(i=4,v=64\).

## Exact interior exclusion

On \(\mathbf P^3\), the integers \(q,r,s\) are positive multiples of four. Since \(r\ge4\), equations (8)–(9) give \(K\le20\), with equality only at \(r=4,p=1\). Equation (1) also gives \(K\equiv4\pmod8\).

If \(r=4\), an interior solution can therefore have \(K=4\) or \(12\). If \(r\ge8\), then \(x(1)\le5/3\), so

\[
K<2(5/3)^2+2=68/9<8,
\]

and hence \(K=4\). Positivity and divisibility of \(q,s\) leave exactly the following twenty-eight possibilities:

| \(r\) | \(K\) | Possible \(s\) | \(q\) | Sign of normal-pairing residual |
| --- | --- | --- | --- | --- |
| \(4\) | \(4\) | \(4,8,12,16,20,24\) | \(28-s\) | Negative |
| \(4\) | \(12\) | \(4,8,12,16,20,24,28\) | \(32-s\) | Negative |
| \(8\) | \(4\) | \(4,8,12,16,20\) | \(24-s\) | Positive |
| \(12\) | \(4\) | \(4,8,12,16\) | \(20-s\) | Negative |
| \(16\) | \(4\) | \(4,8,12\) | \(16-s\) | Negative |
| \(20\) | \(4\) | \(4,8\) | \(12-s\) | Negative |
| \(24\) | \(4\) | \(4\) | \(4\) | Negative |

The residual in the last column is

\[
\mathcal R(p)=qp-(r+2)x(p)+(s+2)y(p)-K.
\tag{10}
\]

It must vanish by normal orthogonality. The column gives its rigorously certified sign at the unique solution of (9), so every row is excluded.

The certificate uses exact rational arithmetic throughout:

* Square roots are enclosed between dyadic rationals of denominator \(2^{80}\), using integer square roots and exact square comparisons.
* Thirty bisection steps give a rational interval \([p_-,p_+]\) containing the unique solution of (9). Monotonicity from (7)–(8) makes this exhaustive, rather than a search for approximate roots.
* Bounds for \(x,y\) at the two endpoints enclose (10) over the whole interval. Every resulting interval lies strictly on one side of zero.
* The enumeration independently checks that there are thirteen cases with \(r=4\) and fifteen with \(r\ge8\).

Thus neither a floating-point tolerance nor a guessed cutoff enters the exclusion.

## Endpoint

The negative endpoint (6) has

\[
q=r_1+r_2,\qquad v=4q,\qquad
f=J-2E,\qquad D=J-2\mathcal E_E.
\tag{11}
\]

For the positive endpoint \(p=1\), equations (7)–(8) give

\[
u=-\frac{r+2}{r-2},\qquad w=1.
\]

Using (1)–(2),

\[
K=2\left(\frac{r+2}{r-2}\right)^2+2,\qquad
v=\frac{4r^3}{(r-2)^2}.
\tag{12}
\]

The latter function has minimum \(54\), attained at \(r=6\). The actual Fano list consequently leaves only:

| Second Fano | \(r\) | \(K\) | Remaining degree relation | Boundary lift |
| --- | --- | --- | --- | --- |
| Quadric, \(i=3,v=54\) | \(6\) | \(10\) | \(q+s=24\) | \(3(H-\mathcal E_{R_1})\) |
| \(\mathbf P^3\), \(i=4,v=64\) | \(4\) | \(20\) | \(q+s=36\) | \(4(H-\mathcal E_{R_1})\) |

For \(v=64\), the equation in (12) factors as

\[
(r-4)(r^2-12r+16)=0,
\]

whose only integral root greater than two is \(r=4\).

The quadric family has \(s=3,6,\ldots,21\); the projective-space family has \(s=4,8,\ldots,32\). The script verifies all of these endpoint tuples directly in (1)–(4).

## Coefficient bound

These endpoint rays do not produce unbounded gluing graphs for a single first center. Let \(X=J_1\) be the first anticanonical polarization. The local data fix

\[
h=X^2>0,\qquad a=Xn.
\]

The common ample restriction can be normalized as \(\ell=X+bn\), with \(b>0\). Comparing its second-block exceptional coefficients supplies the strict negative coefficient inequalities used below.

For the universal ray (11), write

\[
X=\alpha J+\beta E+\gamma_1R_1+\gamma_2R_2,
\qquad z=fX\in\mathbf Z_{>0}.
\]

Common ampleness gives \(\gamma_j<0\). Direct pairing gives

\[
a=-z-2(\gamma_1+\gamma_2),\qquad
h=2\alpha z-2(\gamma_1^2+\gamma_2^2).
\]

Therefore

\[
\alpha\le\frac{h}{2z}+\frac{(a+z)^2}{4z}.
\tag{13}
\]

As \(z\ge1\), this bounds \(\alpha/z\). An escape toward \(f\) would require \(X/\alpha\to f\), hence \(z/\alpha\to f^2=0\), a contradiction. The same calculation applies to any number of rational centers; see [k3-three-center-zero-cusp.md](k3-three-center-zero-cusp.md).

For either positive endpoint, set \(F=H-R_1\), write

\[
X=xH+yE+zR_1+wR_2,\qquad T=x+z,\qquad t=FX\in\mathbf Z_{>0},
\]

and put \(e=HE,d=HR_2\). Common ampleness gives \(y,w<0\).

On \(\mathbf P^3\), \(e+d=9\), and

\[
t=3T+ey+dw,\qquad
a+2t=-2ey-2(d+1)w.
\tag{14}
\]

On the quadric, \(e+d=8\), and

\[
t=4T+ey+dw,\qquad
a+2t=-ey-(d+2)w.
\tag{15}
\]

In both cases

\[
h=2xt-2T^2-2w^2.
\tag{16}
\]

The right sides of (14)–(15) are sums of positive multiples of \(-y,-w\). Hence \(|y|,|w|,|T|\) are bounded by a constant times \(t+|a|\). Equation (16), together with \(t\ge1\), bounds \(x/t\). An escape toward a positive multiple of \(F\) would force \(t/x\to0\), again a contradiction.

These arguments use the first-center format and the common ample coefficients. They do not follow merely from the existence of an integral isotropic ray in a rank-three orthogonal complement.

## Byproduct

The weaker cube test really does have zero rays. In the universal family (11), \((p,u,w)=(-1,1,1)\) satisfies all three scalar equations (1)–(3). The parameter \(p\) therefore cannot be assumed positive.

An instructive projective-space datum is

\[
(K,q,r_1,r_2)=(4,16,4,12).
\]

Its generated integral lattice has

\[
H^2=4,\quad HE=4,\quad HR_1=1,\quad HR_2=3,
\quad E^2=ER_j=R_1R_2=0,\quad R_j^2=-2.
\]

Put \(F=2H-E\). For \(A=aH+bE+cR_1+dR_2\in F^\perp\),

\[
2a+4b+c+3d=0,\qquad A^2=-2(c^2+d^2).
\]

A root would require \((c,d)=(\pm1,0)\) or \((0,\pm1)\), contradicting the first equation modulo two. Thus \(F^\perp\) has no roots in this generated lattice. If it is the full Néron–Severi lattice and \(F\) is nef, neither sign of the negative-square normal class can be effective. This shows why a perpendicular-root argument alone does not close the case; the coefficient bound (13) does.

For this same datum, parameterize the boundary circle by

\[
u=\frac{1-2\tau-\tau^2}{1+\tau^2},\qquad
w=\frac{1+2\tau-\tau^2}{1+\tau^2},\qquad
p=\frac{3\tau^2-2\tau-2}{2(1+\tau^2)}.
\]

Then the cube is

\[
-\frac{2\tau^2P(\tau)}{(1+\tau^2)^3},
\]

where

\[
\begin{aligned}
P(\tau)
&=23\tau^4-30\tau^3-66\tau^2+48\tau+72\\
&=23\left(\tau^2-\frac{15}{23}\tau-\frac53\right)^2
 +\frac{61}{69}\left(\tau-\frac{69}{61}\right)^2
 +\frac{3832}{549}>0.
\end{aligned}
\]

The omitted circle point \(\tau=\infty\) has cube \(-46\). Hence this datum has precisely the universal cube-zero ray.

More generally, for fixed local data there are at most six cube-zero directions on the boundary circle. After eliminating \(p\), multiplication of the cube by \(q^2\) gives a cubic polynomial whose quadratic \(uw\)-coefficient is \(-6K(r_1+2)(r_2+2)\ne0\). It cannot be divisible by \(u^2+w^2-K/2\): a linear multiple of that conic has no quadratic cross term. The circle and cubic therefore have at most six intersections.

An optional first-polarization search is retained in [k3-elliptic-two-rational-seed.py](k3-elliptic-two-rational-seed.py). It finds a degree-fourteen very ample lattice polarization with an irreducible rational first center, but also proves a Brill–Noether obstruction: the polarization decomposes into classes of squares zero and eight with section-count product at least twelve, exceeding \(g+1=9\). This is a failed extension route, not a Fano construction and not a dependency of the endpoint bound.

## Certificate

The standard-library script [k3-elliptic-two-rational-boundary.py](k3-elliptic-two-rational-boundary.py) was executed successfully once with:

~~~sh
uv run research/calabi-yau-threefold-deformation-finiteness/work/k3-elliptic-two-rational-boundary.py
~~~

It excludes all twenty-eight interior projective-space tuples, checks the endpoint pencil families, and verifies the positive quartic identity. The exact interval assertions form the finite arithmetic proof; the limiting intersection-form and common-ample arguments are the geometric inputs described above.
