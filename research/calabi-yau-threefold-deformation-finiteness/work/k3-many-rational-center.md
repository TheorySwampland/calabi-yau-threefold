# Finiteness with arbitrarily many rational centers

Subsequent result (2026-10-14): the [one-to-many low-genus theorem](k3-one-to-many-low-genus.md) also closes every negative, zero and endpoint elliptic-parameter branch. The all-rational proof below remains an input to that broader theorem.

The [arbitrary-genus first-center theorem](k3-one-arbitrary-to-rational.md) now removes the first-center genus restriction in this rational-second-block format. The [full low-genus theorem](k3-all-low-genus-center.md) separately allows arbitrarily many low-genus centers on both blocks.

Date: 2026-10-14. Status: a derived finiteness theorem for the projective, normal-matched, smooth-total-space Picard-one semistable Fano gluing format. It removes the second-block degree and center-count restrictions from the earlier one-center-versus-rational-center results. The full Calabi–Yau finiteness question remains open.

## Result

Use the [disjoint-center Fano format](k3-disjoint-center.md): each block is obtained from a smooth Picard-one Fano threefold by blowing up disjoint smooth curves on a smooth anticanonical K3 surface, the two normal classes match with opposite signs, and the union has a projective semistable smoothing with smooth total space and Picard number one.

Suppose the first block has one smooth rational or elliptic center and the second block has any number of disjoint smooth rational centers. Then there are finitely many smoothing deformation classes.

Both Fano indices are unrestricted. No degree, center-count, or Hodge-number cutoff is imposed. The center count and local numerical data are bounded by the matching identities; the new point is a bound on the remaining gluing graph.

The proof combines the limiting intersection-form argument in [k3-rational-boundary-volume.md](k3-rational-boundary-volume.md), the exact [fixed-heavy-degree volume inequality](k3-fixed-heavy-volume.md), the effective [plane-conic obstruction](k3-heavy-conic-obstruction.md), and the coefficient argument below. It also excludes every escaping limit with an additional elliptic second-block center on its positive-incidence branch. This last statement is a boundary exclusion, rather than a finiteness theorem for an arbitrary elliptic-plus-rational second block: the negative-incidence elliptic branch with more than two rational centers remains outside the present theorem.

## Reduction to a numerical boundary

Write \(J_i=-K_{V_i}|_S\) for the Fano anticanonical polarizations and \(H_i\) for the primitive polarizations. Let the first center be \(C_1\), the second centers be \(R_1,\ldots,R_m\), and orient the normal class as

\[
n=J_1-C_1=-J_2+\sum_{j=1}^m R_j.
\tag{1}
\]

The [low-genus degree bound](k3-disjoint-center.md#center-of-genus-at-most-one) leaves only finitely many local numerical data, including \(m\), the Fano types, and the degrees of the centers. The [normal exclusion](k3-low-genus-boundary.md#normal-class-outside-the-effective-cone) gives

\[
n^2=-K,\qquad K\ge4.
\tag{2}
\]

Fix one such datum. Put

\[
X=J_1,\qquad X^2=h>0,\qquad Xn=a.
\tag{3}
\]

The common ample restriction can be normalized to

\[
\ell=X+bn,\qquad b>0,
\tag{4}
\]

and \(b\) is bounded. Indeed, its original first-block expression is \(A_1H_1-B_1C_1\), with \(B_1>0\); projection to \(n^\perp\) shows that \(A_1-\iota_1B_1>0\). After rescaling to (4), positivity of

\[
\ell^2=h+2ab-Kb^2
\]

bounds \(b\). In particular, \(\ell^2\) and \(n\ell\) are bounded independently of the gluing.

The rational centers span a negative-definite subspace and \(J_2\) has positive square. Hence the classes \(J_2,R_1,\ldots,R_m\) are independent and form a nondegenerate Lorentzian lattice. The Picard-one semistable restriction-rank formula says that their rational span is the full combined restriction image. Thus \(X\) belongs to that span.

Assume for contradiction that the gluing graph degree \(H_1H_2\) is unbounded. On the second block write

\[
\ell=A J_2-\sum_j\beta_jR_j,
\qquad A,\beta_j>0.
\]

Then \(A\to\infty\), because \(J_2\ell\le A J_2^2\) while \(J_2\ell\to\infty\). Positivity of \(J_2\ell\) bounds every \(\beta_j/A\). After taking a subsequence, put

\[
c_j=\lim\frac{\beta_j}{A}\ge0,
\qquad
f=J_2-\sum_jc_jR_j.
\tag{5}
\]

The fixed coefficient of \(J_2\) implies \(f\ne0\). The bounded intersections in (4) give

\[
f^2=nf=0.
\tag{6}
\]

The normalized second-block ample divisors have a numerical limit

\[
D=J_2-\sum_jc_j\mathcal E_j,
\tag{7}
\]

where \(J_2\) now also denotes the Fano pullback and \(\mathcal E_j\) denotes the exceptional divisor. All cubic intersection numbers are fixed by the local datum. The [numerical-limit argument](k3-nef-boundary-cube.md#numerical-limit-across-varying-blocks) therefore applies even when the blocks themselves vary. It gives \(D^3=0\), and the limiting intersection form \(Q(B,C)=DBC\) has at most one positive eigenvalue. Its stronger consequence is

\[
D^2B=\lambda\,DSB\quad\text{for every }B,
\qquad \lambda\ge0.
\tag{8}
\]

No nef class on a single fixed threefold, and no semiampleness of the limit, is asserted or required.

## The possible heavy center

Set \(J=J_2\), \(v=J^3\), and \(r_j=JR_j\). The volume argument proves that

\[
0\le\lambda<1
\]

and there is exactly one coefficient \(c_0>1\); its center has \(r_0>2\). Every other coefficient lies in \([0,1)\). For

\[
s=\sqrt{1-\lambda}\in(0,1],\qquad t=c_0-1>0,
\]

the heavy-center equation is

\[
s^2=\frac{t((r_0-2)t-2)}{r_0+2+2t},
\qquad t>s.
\tag{9}
\]

The [volume bound](k3-rational-boundary-volume.md) gives \(v\ge54\). Thus the second Fano cannot have index one or two. If it is the quadric, then \(v=54\), and equality is rigid:

\[
\lambda=0,\qquad r_0=6,\qquad c_0=3,
\qquad c_j=0\ (j\ne0),
\qquad \sum_{j\ne0}r_j=24.
\tag{10}
\]

For \(V_2=\mathbf P^3\), the [fixed-heavy-degree inequality](k3-fixed-heavy-volume.md) strengthens the bound to

\[
64\ge V(s,r_0)\ge\frac{4r_0^3}{(r_0-2)^2},
\tag{11}
\]

where equality in the second inequality holds exactly when \(s=1\). Since \(r_0\) is a positive multiple of four and the right side is increasing for \(r_0>6\), only \(r_0=4\) or \(r_0=8\) remains.

For \(r_0=4\), (11) forces

\[
\lambda=0,\qquad c_0=4,
\qquad c_j=0\ (j\ne0),
\qquad \sum_{j\ne0}r_j=36.
\tag{12}
\]

For \(r_0=8\), the heavy center is a smooth plane conic. Its containing plane cuts the quartic K3 in \(R_0+G\), where

\[
G=H_2-R_0
\]

is an effective residual conic, possibly reducible. Thus each normalized ample restriction has positive intersection with this effective class, so the limit must satisfy \(fG\ge0\).

The [conic obstruction](k3-heavy-conic-obstruction.md) contradicts this. In its notation, \(s^2=t(3t-1)/(t+5)\), the total light incidence is \(A=2t(t+5)\), and the corrected cost estimate is

\[
\sum_{j\ne0}d_jc_j\ge\frac{A(1-s)}{6s},
\qquad d_j=H_2R_j=\frac{r_j}{4}.
\tag{13}
\]

Consequently

\[
fG\le4(1-t)-\frac{A(1-s)}{6s}<0.
\tag{14}
\]

For \(t\ge1\) the strict inequality follows directly. For \(1/3<t<1\), it reduces after squaring positive quantities to the exact positive identity

\[
\begin{aligned}
&t(t+5)^3-(3t-1)(t^2-7t+12)^2\\
&\qquad=(22t-12)^2+44t^4
+t(1-t)(53+221t+3t^2+3t^3)>0.
\end{aligned}
\tag{15}
\]

Thus the heavy conic is impossible. Only the two rational pencil limits (10) and (12) survive the one-block intersection tests.

## A pencil limit cannot be approached by common ample classes

The following argument treats both remaining cases at once. Write \(H\) for the primitive second-block polarization, \(\iota\) for the Fano index, and \(R_0\) for the heavy rational center. Then

\[
(\iota,k,H^2)=
\begin{cases}
(3,2,6),&V_2\text{ is the quadric},\\
(4,1,4),&V_2=\mathbf P^3,
\end{cases}
\qquad k=HR_0.
\tag{16}
\]

In either case the nonzero integral class

\[
F=H-R_0
\]

is future isotropic, and the normalized limit is \(f=\iota F\). The primitive degrees \(d_j=HR_j\), for \(j\ne0\), satisfy

\[
\sum_{j\ne0}d_j=
\begin{cases}
8,&\iota=3,\\
9,&\iota=4.
\end{cases}
\tag{17}
\]

Write the integral first-block polarization in this rational basis as

\[
X=xH+zR_0+\sum_{j\ne0}w_jR_j,
\qquad T=x+z,
\qquad \tau=FX.
\tag{18}
\]

The coefficients need not be integral, but \(\tau\) is a positive integer because both \(F\) and \(X\) are integral, \(F\) is future isotropic, and \(X\) is ample. In particular,

\[
\tau\ge1.
\tag{19}
\]

The second-block exceptional coefficients of the common class \(\ell=X+bn\), with \(b>0\), give

\[
w_j+b<0,
\qquad\text{hence }w_j<0.
\tag{20}
\]

Use \(n=-\iota H+R_0+\sum_{j\ne0}R_j\), the disjointness of the rational centers, and (16)–(17). Direct intersection gives

\[
\tau=(k+2)T+\sum_{j\ne0}d_jw_j,
\tag{21}
\]

\[
a=-2(k+2)T-\sum_{j\ne0}(\iota d_j+2)w_j,
\tag{22}
\]

and therefore

\[
\boxed{
a+2\tau=-\sum_{j\ne0}\bigl((\iota-2)d_j+2\bigr)w_j.
}
\tag{23}
\]

All weights on the right are positive, and all \(w_j<0\). Since the local data are fixed, (21) and (23) imply a fixed bound

\[
\sum_{j\ne0}|w_j|+|T|\le C(\tau+|a|).
\tag{24}
\]

The norm equation takes a particularly simple form:

\[
h=X^2=2x\tau-2T^2-2\sum_{j\ne0}w_j^2.
\tag{25}
\]

Equations (19), (24), and (25) bound \(x/\tau\) from above by a constant depending only on \(h,a\) and the local datum.

But an escaping sequence with limiting ray \(F\) has \(x\to\infty\) and

\[
\frac{X}{x}\longrightarrow F,
\qquad
\frac\tau x=F\frac Xx\longrightarrow F^2=0.
\tag{26}
\]

This contradicts the upper bound on \(x/\tau\). Hence neither pencil limit can arise from an escaping common ample polarization.

This step uses the common exceptional-coefficient signs and the integral lower bound \(FX\ge1\). A genuine nef pencil on one block is compatible with all the preceding cubic tests, as the [rational zero-cube example](k3-rational-zero-cusp.md) illustrates; the additional matching conditions are what exclude it here.

## Finiteness and the elliptic extension

All possible limits of an unbounded graph have been excluded. Therefore \(H_1H_2\) is bounded for each of the finitely many local data. The existing [bounded-block, bounded-graph and finite polarization-selection argument](k3-fano-gluing.md#bound-on-the-gluing-graph) then gives finitely many smoothing deformation classes, proving the result.

Now add a single disjoint elliptic center \(E\) on the second block and suppose an escaping normalized limit has elliptic coefficient \(c_E\) with

\[
p=1-c_E>0.
\]

The [elliptic extension of the volume argument](k3-rational-boundary-volume.md#one-additional-elliptic-center) gives \(s=p\) and the same scalar bound. Thus index one and two are excluded, and the quadric and projective-space limits are reduced as above. The fixed-heavy inequality is unchanged. In the heavy-conic case, the elliptic contribution satisfies the stronger cost identity

\[
\frac{(H_2E)c_E}{I_E}=\frac{1-s}{4s},
\]

so (13)–(15) continue to apply.

At either surviving pencil endpoint, \(s=p=1\), so \(c_E=0\). Write \(e=HE\) and add \(yE\) to (18). The common exceptional coefficient gives \(y<0\), while (21), (23), and (25) become

\[
\tau=(k+2)T+ey+\sum_{j\ne0}d_jw_j,
\]

\[
a+2\tau=-(\iota-2)ey
-\sum_{j\ne0}\bigl((\iota-2)d_j+2\bigr)w_j,
\]

\[
h=2x\tau-2T^2-2\sum_{j\ne0}w_j^2.
\]

The additional weight \((\iota-2)e\) is positive. Hence \(|y|\), \(|T|\), and \(\sum|w_j|\) are still bounded by a constant times \(\tau+|a|\), and the same contradiction proves that every \(p>0\) branch is impossible.

For the earlier one-center-versus-elliptic-plus-two-rational theorem, this structural argument replaces its twenty-eight-case arithmetic exclusion of the positive branch. The other elliptic branches are handled separately in [k3-four-center-boundary.md](k3-four-center-boundary.md). With more than two rational centers, a general treatment of the negative elliptic branch is still needed.
