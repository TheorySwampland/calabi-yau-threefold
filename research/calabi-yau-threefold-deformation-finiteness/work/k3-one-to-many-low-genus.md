# Finiteness for one low-genus center against many

Date: 2026-10-14. Status: a derived finiteness theorem in the projective, normal-matched, smooth-total-space Picard-one semistable Fano gluing format. The new step excludes the negative elliptic parameter with arbitrarily many rational centers. The general Calabi–Yau deformation-finiteness question remains open.

The [full low-genus theorem](k3-all-low-genus-center.md) now permits arbitrarily many low-genus centers on both blocks. Its new input is a boundary approach rate, so the one-first-center restriction of this note is no longer necessary for the low-genus finiteness conclusion.

## Result

Let each block be the blowup of a smooth Picard-one Fano threefold along pairwise disjoint smooth connected curves on a smooth anticanonical K3 surface. Assume the K3 boundaries are identified projectively with opposite normal classes and the union has a semistable smoothing with smooth total space and Picard-one strict Calabi–Yau fiber, as in [k3-disjoint-center.md](k3-disjoint-center.md).

Suppose the first block has one smooth center of genus at most one. Suppose the second block has any number of smooth rational centers and at most one smooth elliptic center. Then only finitely many smoothing deformation classes occur.

All Fano indices are allowed. There is no externally imposed center-count, degree, or Hodge-number bound. In this gluing format, the center classes are independent on the K3 surface. Two disjoint elliptic centers on one block would be proportional, so they cannot occur. Thus the stated theorem covers every one-center-versus-many-center configuration in which all centers have genus at most one.

The [all-rational second-block theorem](k3-many-rational-center.md) already handles the case with no elliptic center. Its positive elliptic-parameter extension handles the positive branch when an elliptic center is present. This note closes the remaining branch, using the purely intersection-theoretic [negative-interior exclusion](k3-negative-elliptic-interior.md) and the coefficient arguments below. Configurations with more than one first-block center, except the earlier [two-by-two theorem](k3-two-by-two-center.md), and centers of higher genus are not covered.

## Boundary reduction with an elliptic center

Let the second centers be \(E,R_1,\ldots,R_m\), with \(E\) elliptic and every \(R_j\) rational. Write \(J_i=-K_{V_i}|_S\), and put

\[
n=J_1-C_1=-J_2+E+\sum_{j=1}^mR_j,
\qquad n^2=-K,\qquad K\ge4.
\tag{1}
\]

The [local degree bound](k3-disjoint-center.md#center-of-genus-at-most-one) leaves only finitely many numerical data. Fix one such datum, and write

\[
J=J_2,\qquad v=J^2=(-K_{V_2})^3,
\qquad q=JE>0,\qquad r_j=JR_j>0.
\tag{2}
\]

If \(\iota\) is the second Fano index, then \(q,r_j\) are positive multiples of \(\iota\). The normal identity gives

\[
v=2q+2\sum_jr_j+2m-K.
\tag{3}
\]

The classes \(J,E,R_1,\ldots,R_m\) are independent. Indeed, pairing a relation with \(E\) first kills its \(J\)-coefficient, and then pairing with the rational centers and with \(J\) kills the remaining coefficients. Their span has signature \((1,m+1)\). By the Picard-one restriction-rank formula it is the full combined restriction space, so the first anticanonical polarization \(X=J_1\) belongs to this rational span.

The common ample restriction has the first-block normalization

\[
\ell=X+bn,\qquad b>0,
\qquad X^2=h>0,\qquad Xn=a,
\tag{4}
\]

where \(h,a\) are fixed and \(b\) is bounded by \(\ell^2=h+2ab-Kb^2>0\). This is the same normalization used in [k3-many-rational-center.md](k3-many-rational-center.md#reduction-to-a-numerical-boundary).

If the graph degree is unbounded, normalize the second-block ample divisor by its anticanonical coefficient. That coefficient tends to infinity, and the normalized exceptional coefficients are bounded. A subsequence therefore has a nonzero limiting boundary restriction

\[
f=J-(1-p)E-\sum_j(1-u_j)R_j,
\qquad p,u_j\le1,
\tag{5}
\]

with

\[
f^2=nf=0.
\]

Equivalently,

\[
qp+\sum_j(r_j+2)u_j=K,
\qquad
\sum_ju_j^2=\frac K2.
\tag{6}
\]

Let \(\mathcal E\) and \(\mathcal R_j\) denote the exceptional divisors, and let

\[
D=J-(1-p)\mathcal E-\sum_j(1-u_j)\mathcal R_j
\tag{7}
\]

be the corresponding numerical limit. The cubic form is fixed by the local datum even if the actual blocks vary. The [limiting intersection-form argument](k3-rational-boundary-volume.md#a-stronger-consequence-of-the-limiting-intersection-form) gives

\[
D^3=0,
\qquad
D^2B=\lambda DSB\quad\text{for every }B,
\qquad \lambda\ge0,
\tag{8}
\]

and \(Q(B,C)=DBC\) has at most one positive eigenvalue. Testing (8) on the exceptional divisors yields

\[
\lambda=1-p^2,
\qquad |p|\le1,
\tag{9}
\]

\[
(r_j-2)u_j^2+2(1+p^2)u_j-(r_j+2)p^2=0.
\tag{10}
\]

The exceptional diagonal entries are

\[
Q(\mathcal E,\mathcal E)=-qp,
\qquad
Q(\mathcal R_j,\mathcal R_j)=-2-(r_j-2)u_j,
\tag{11}
\]

and distinct exceptional divisors are mutually \(Q\)-orthogonal.

## Negative interior parameter

Suppose \(-1<p<0\), and write \(p=-s\), with \(0<s<1\). The elliptic diagonal in (11) is positive, so no rational exceptional divisor can have a positive diagonal. Equation (10), together with \(u_j\le1\), therefore selects precisely the light root for each center:

\[
s^2<u_j<s.
\tag{12}
\]

Put

\[
I_j=(r_j+2-2u_j)u_j.
\]

Equations (6) imply the incidence identity

\[
\sum_jI_j=qs.
\tag{13}
\]

The [negative-interior lemma](k3-negative-elliptic-interior.md) now applies. Its argument uses only (3), (10), (12), (13), the even integer \(K\ge4\), and the rank-one Fano volumes. Here is the numerical mechanism.

Let

\[
R=\sum_jr_j,\qquad l=K/2\ge2,
\qquad k=m-l>0.
\]

These are integers. Equation (3) is

\[
v=2(q+R)+2k.
\tag{14}
\]

Since \(q\ge\iota\), \(R\ge\iota m\), and \(k\ge1\), the Fano volume bounds imply \(m\le9\). Equation (12) then gives

\[
s^2>\frac lm\ge\frac29,
\qquad s>\frac13.
\tag{15}
\]

For the light root \(u\) of degree \(r\), write \(a_r=I/s\). Exact factorization of (10) gives

\[
a_r-r
=\frac{2(1-u)\bigl(u^2-(1-s)u+s^2\bigr)}{s(s+u)}>0,
\tag{16}
\]

because the quadratic numerator has discriminant \((1+s)(1-3s)<0\). The upper gap factors as

\[
1-u^2-(a_r-r)
=\frac{(1-u)^2\bigl((2-s)u-s^2\bigr)}{s(s+u)}>0.
\tag{17}
\]

Summing and using (13) proves

\[
\boxed{0<q-R<k.}
\tag{18}
\]

The integer \(d=q-R\) is a positive multiple of \(\iota\), so \(d\ge\iota\), \(k\ge\iota+1\), and \(m=l+k\ge\iota+3\). Therefore

\[
v=4R+2d+2k\ge4\iota^2+16\iota+2.
\tag{19}
\]

For \(\iota=2,3,4\), this exceeds the respective maximal Fano volumes \(40,54,64\). For \(\iota=1\), the maximal volume is twenty-two, so equality is forced throughout:

\[
m=4,\quad l=2,\quad k=2,\quad R=4,
\quad r_1=\cdots=r_4=1,\quad q=5.
\tag{20}
\]

All four roots are equal, and their square sum gives \(u=1/\sqrt2\). Combining (10) and (13) then yields

\[
q^2=\frac{16}{7}(122u-71),
\tag{21}
\]

which is irrational, whereas \(q=5\). This contradiction excludes the entire negative interior branch. No enumeration of center-degree tuples or numerical root approximation is used.

An independent geometric exclusion is recorded in [k3-elliptic-center-degree.md](k3-elliptic-center-degree.md): at index one or two, a Hartshorne–Serre bundle and the Bogomolov inequality give \(4q\ge v\), while the interior light-volume ratios give \(v>4q\). At index three or four, the minimal projective degree of an elliptic curve and the normal identity suffice. This alternative is not needed for (14)–(21).

## Zero parameter

Suppose \(p=0\). Then \(\lambda=1\), and (10) becomes

\[
u_j\bigl((r_j-2)u_j+2\bigr)=0.
\]

Since \(u_j\le1\), each root is either zero or negative; a negative root is possible only when \(r_j>2\). Equation (6), with \(K>0\), requires at least one negative root.

On the second block,

\[
S=J-\mathcal E-\sum_j\mathcal R_j,
\qquad
D-S=\sum_ju_j\mathcal R_j.
\]

But (8), with \(\lambda=1\), says that \(D-S\) belongs to the radical of \(Q\). Its pairing with \(J\) is instead

\[
Q(D-S,J)
=\sum_ju_j(1-u_j)r_j<0.
\tag{22}
\]

This contradiction excludes \(p=0\) for any number of rational centers.

## The negative endpoint and the common ample coefficients

It remains to treat \(p=-1\). Here the positive elliptic diagonal in (11) again forces the light rational roots, and (10) gives \(u_j=1\) for every \(j\). Equations (3) and (6) yield

\[
f=J-2E,
\qquad q=\sum_jr_j,
\qquad v=4q,
\qquad K=2m.
\tag{23}
\]

This can be a genuine nef pencil boundary; its existence is not itself contradictory. The common ample coefficients exclude approaching it from the one-center first block.

Write the integral class \(X=J_1\) from (4) as

\[
X=\alpha J+\beta E+\sum_j\gamma_jR_j.
\]

Because \(\ell=X+bn\) has negative second-block exceptional coefficients and \(b>0\), one has \(\gamma_j<0\) for all \(j\). Set

\[
z=fX.
\]

The fixed integral future isotropic vector \(f\) pairs positively with the integral ample class \(X\), so \(z\ge1\). Direct intersection using (23) gives

\[
a=Xn=-z-2\sum_j\gamma_j,
\qquad
h=X^2=2\alpha z-2\sum_j\gamma_j^2.
\tag{24}
\]

Consequently

\[
\sum_j|\gamma_j|=\frac{a+z}{2},
\qquad
\frac\alpha z
\le\frac{h}{2z^2}+\frac14\left(1+\frac az\right)^2
\le\frac h2+\frac{(1+|a|)^2}{4}.
\tag{25}
\]

An escaping sequence normalized by its \(J\)-coefficient would have \(X/\alpha\to f\), hence \(z/\alpha\to f^2=0\), contradicting (25). This is the arbitrary-center form of the endpoint argument in [k3-three-center-zero-cusp.md](k3-three-center-zero-cusp.md#exceptional-coefficient-excludes-the-cusp-from-one-center-gluing).

## Completion of the graph bound

The [positive-parameter argument](k3-many-rational-center.md#finiteness-and-the-elliptic-extension) excludes \(0<p\le1\), for any number of rational centers. Equations (14)–(21) exclude \(-1<p<0\), (22) excludes zero, and (23)–(25) exclude the negative endpoint. Thus no numerical limit of an escaping gluing graph remains when an elliptic second center is present.

The all-rational case was already settled in [k3-many-rational-center.md](k3-many-rational-center.md). Hence the graph degree is bounded in every configuration covered by the result. Since the local numerical data were already finite, the [bounded-block, bounded-graph and finite polarization-selection argument](k3-fano-gluing.md#bound-on-the-gluing-graph) proves the asserted finiteness of smoothing deformation classes.

This closes the one-center-versus-arbitrarily-many-low-genus-center part of the gluing problem. The full problem still includes multiple centers on both components and possible higher genus, where the one-center normalization (4) is unavailable or the local genus is not yet bounded.
