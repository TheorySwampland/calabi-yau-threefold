# Rank reduction for two intersecting centers against one center

Date: 2026-10-14. Status: proved deformation finiteness for the specified rank-two case, together with an exclusion of the opposite rank-one case. The argument uses the new [two-intersecting-center lemma](k3-two-intersecting-to-unblown.md). The case in which the first restriction image has rank three and the opposite image has rank two remains open here.

Continuation: the [convex rank-three chamber](k3-convex-center-gluing.md) is now deformation finite, and the [earlier center](k3-two-plus-one-first-center.md) has bounded degree and genus in every coefficient chamber. The [nonpositive-square theorem](k3-two-center-nonpositive-gluing.md) also covers the full two-plus-one format when both total center squares are nonpositive.

## Format

Use the smooth initial K3 and sequential blowup format of [the sequential-center note](k3-sequential-center.md). The first block is obtained from a smooth Picard-one Fano threefold by blowing up two smooth connected curves \(C_1,C_2\subset S\), in that order, with \(C_1C_2>0\). The second block is obtained from another smooth Picard-one Fano threefold by blowing up one smooth connected curve \(C_3\subset S\).

Assume projective normal-matched semistable gluing with a strict Calabi–Yau smoothing of Picard number one. Write \(J_i\) for the original anticanonical restrictions and \(h_i=J_i^2\). The established rank and common-amplitude conclusions give

\[
J_1+J_2=C_1+C_2+C_3,
\qquad
\dim\langle C_1,C_2,C_3\rangle=3,
\tag{1}
\]

\[
\ell=a_1J_1-b_1C_1-b_2C_2
=a_2J_2-b_3C_3,
\qquad
a_1,a_2>0,\quad b_1>b_2>0,\quad b_3>0.
\tag{2}
\]

The strict inequality \(b_1>b_2\) is the proximity inequality for the two intersecting centers. Define

\[
U_1=\langle J_1,C_1,C_2\rangle_{\mathbb Q},
\qquad
U_2=\langle J_2,C_3\rangle_{\mathbb Q}.
\]

All squares, pairings, and ranks below are on the common K3 surface.

## Opposite rank one is impossible

Suppose \(\dim U_2=1\). Then \(C_3=qJ_2\) for some positive rational \(q\), since \(J_2C_3>0\). Equation (1) becomes

\[
J_1=C_1+C_2+(1-q^{-1})C_3.
\]

The second expression in (2) is proportional to \(C_3\). Substituting the last formula into the first expression in (2), independence of the three center classes forces

\[
a_1-b_1=a_1-b_2=0.
\]

This contradicts \(b_1>b_2\). Therefore every gluing in this format satisfies

\[
\boxed{\dim U_2=2.}
\tag{3}
\]

This excludes, in particular, a second center numerically proportional to its original anticanonical polarization.

## First rank two makes the opposite block Fano

Suppose now that \(\dim U_1=2\). By independence in (1), \(C_1,C_2\) form a basis of \(U_1\), and \(C_3\notin U_1\). Normal matching gives

\[
J_2=(C_1+C_2-J_1)+C_3.
\]

The common class \(\ell\) lies in \(U_1\). Its second expression in (2) is

\[
\ell=a_2(C_1+C_2-J_1)+(a_2-b_3)C_3.
\]

Thus \(b_3=a_2\). On the second threefold, with \(E_3\) its exceptional divisor, the actual ample class is consequently

\[
L_2=a_2(\pi_2^*J_2-E_3)=a_2S_2.
\]

The anticanonical divisor \(S_2=-K_{Y_2}\) is ample, so the second block is itself a smooth Fano threefold. Set

\[
K=S_2|_S=J_2-C_3.
\]

Then \(K\) is an integral ample K3 polarization and

\[
C_1+C_2=J_1+K,
\qquad
\ell=a_2K.
\tag{4}
\]

The polarizations \(J_1\) and \(K\) are independent. Otherwise \(C_1+C_2\) and \(\ell\) would both be proportional to \(J_1\); comparing the independent coefficients of \(C_1,C_2\) in (2) would again force \(b_1=b_2\).

## Opposite numerical data are bounded

Put

\[
d_3=J_2C_3,
\qquad c_3=C_3^2=2g(C_3)-2,
\qquad g=K^2.
\]

Since \(S_2\) is ample, its square has positive intersection with the nonzero nef divisor \(\pi_2^*J_2\) and the effective exceptional divisor \(E_3\). The one-center blowup tensor gives

\[
S_2^2\pi_2^*J_2=h_2-d_3>0,
\qquad
S_2^2E_3=d_3-c_3>0.
\tag{5}
\]

Consequently

\[
1\le d_3<h_2\le64,
\qquad
-2\le c_3<d_3,
\qquad
0<g=h_2-2d_3+c_3<h_2\le64.
\tag{6}
\]

Thus \((h_2,d_3,c_3,g)\) ranges over a finite set. This uses the original Picard-one Fano volume bound and the elementary intersection tensor; no classification of Picard-two Fano threefolds is needed.

## First data and gluing degree are bounded

Equation (4) supplies exactly the hypotheses of the abstract [two-intersecting-center lemma](k3-two-intersecting-to-unblown.md): the first block is a sequential blowup along two intersecting centers, \(J_1,K\) are integral ample classes of bounded positive squares, their sum is \(C_1+C_2\), and an actual ample class on the first block restricts to a positive multiple of \(K\).

That lemma therefore bounds the first center data and

\[
p=J_1K.
\]

On the second side,

\[
q=J_2K=h_2-d_3
\]

is already bounded by (6). Decompose both original polarizations along the positive class \(K\). The intersection form on \(K^\perp\) is negative definite, so Cauchy–Schwarz there gives

\[
J_1J_2\le
\frac{pq+\sqrt{(p^2-h_1g)(q^2-h_2g)}}{g}.
\tag{7}
\]

Every quantity on the right ranges over a bounded set, and \(g\) is a positive integer. Thus the mixed gluing degree \(J_1J_2\) is bounded.

For completeness, this also bounds every entry of the combined center Gram matrix, including intersections between centers from different blocks. Let

\[
P=J_1+J_2=C_1+C_2+C_3.
\]

The ample class \(P\) has bounded square. Each \(PC_i\) is a positive integer and their sum equals \(P^2\), so each is bounded. In particular, both \(J_1C_i\) and \(J_2C_i\) are bounded. The Hodge index theorem bounds \(C_i^2\) above, and smoothness gives \(C_i^2\ge-2\). Since distinct effective curves have nonnegative intersection,

\[
0\le C_iC_j\le PC_i-C_i^2\le P^2+2
\qquad(i\ne j).
\tag{8}
\]

Therefore all center degrees, genera, pairwise intersection numbers, and the mixed polarization degree are bounded in this rank-two subclass.

## Deformation consequence

The bounded center degrees and genera parameterize the ordered marked blocks in finite-type families: choose the original Fano threefold and its smooth anticanonical K3 surface, parameterize the smooth curves by their finitely many Hilbert polynomials, and perform the two ordered relative blowups on the first block and the single blowup on the second. Intersections between the two first centers are allowed in this construction. Equation (7) also bounds the degree of every K3 gluing graph. The established [finite-type graph and polarization-selection argument](k3-fano-gluing.md#bound-on-the-gluing-graph) therefore applies to these block families.

Consequently, only finitely many smooth projective deformation classes of the Picard-one strict Calabi–Yau smoothing fibers occur in the two-plus-one format under the additional hypothesis \(\dim\langle J_1,C_1,C_2\rangle=2\).

## Remaining case

An unbounded numerical sequence in the full two-plus-one format would have to satisfy

\[
\dim U_1=3,
\qquad
\dim U_2=2.
\]

In that case the common ample class and the matched normal class are independent. Indeed, if the normal \(J_1-C_1-C_2\) were proportional to \(\ell\), independence of \(J_1,C_1,C_2\) would force \(b_1=b_2\), again contradicting proximity. Hence the opposite two-dimensional restriction plane is precisely their span. The present argument does not bound this remaining case.
