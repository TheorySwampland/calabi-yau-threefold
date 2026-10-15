# Entry condition for larger sequential gluing

Date: 2026-10-16. Status: a precise map of the larger sequential formats to which the fixed-family and ample-lift parts of the negative-normal argument apply. The full cubic proportionality extends to arbitrary rank. Positivity of its coefficient and divergence of lifted volumes require further input, so this note asserts no new smoothing-finiteness theorem.

## Bounded local family

Use the smooth initial K3, ordered smooth-center, projective semistable format of [the sequential-center note](k3-sequential-center.md), with a strict Picard-one Calabi–Yau smoothing. On the two blocks write

\[
A_i=\sum_{j=1}^{m_i}C_{ij},\qquad
J_i=-K_{V_i}|_S,\qquad
n=J_1-A_1=A_2-J_2.
\tag{1}
\]

All center classes are independent and \(m_1+m_2\le20\). In particular, the total center square satisfies

\[
A_i^2=2\sum_jg(C_{ij})-2m_i
+2\sum_{p<q}C_{ip}C_{iq}.
\tag{2}
\]

The accepted [nonpositive total-center bound](k3-nonpositive-center-sum.md) applies to arbitrary sequential graphs under

\[
A_1^2\le0,\qquad A_2^2\le0.
\tag{3}
\]

It gives bounded center genera and pairwise intersections, total anticanonical degree at most \(2547\) on each block, and

\[
n^2\le-4.
\tag{4}
\]

Thus all marked local blocks lie in finite-type families. This statement already permits chains, cycles, tangencies, and more than two centers. Its outstanding issue is the mixed gluing degree.

More generally, any uniform bound on both local center Gram matrices gives bounded center degrees by the normal-sign argument in that same note. One may therefore start the argument below with fixed local data directly, without imposing (3).

## Full restriction rank

Assume \(n^2<0\), and let

\[
U_i=\langle J_i,C_{i1},\ldots,C_{im_i}\rangle_{\mathbf Q}.
\]

Each \(J_i\) is independent of its own center classes. Indeed, if \(J_1\) were in its center span, then \(n\) would belong to that span. Normal matching and independence of all center classes would give

\[
U_1\cap U_2=\mathbf Qn.
\]

The common ample restriction cannot lie in this negative line. The same argument applies to the other block. Hence

\[
\dim U_i=m_i+1,\qquad
\dim(U_1\cap U_2)=2.
\tag{5}
\]

The intersection is the plane spanned by \(n\) and a common ample restriction. Each local restriction map is injective and its Gram form is nondegenerate of Lorentzian signature, because it contains the ample class \(J_i\).

After fixing the first local data, let \(\Delta\ne0\) be the determinant of the Gram matrix of \(J_1,C_{11},\ldots,C_{1m_1}\). Any integral K3 class \(H\in U_1\) has coordinates in

\[
\frac1{|\Delta|}
\left(\mathbf ZJ_1+\sum_j\mathbf ZC_{1j}\right).
\tag{6}
\]

It consequently lifts uniquely to a rational divisor \(T_H\) on the first block, with this common denominator. The sequential cubic tensor is fixed by the same local data.

## When the opposite Fano polarization lifts

Write a chosen common ample restriction on the second block as

\[
\ell=aJ_2-\sum_jb_jC_{2j},
\qquad a>0,\quad b_j>0.
\tag{7}
\]

Then

\[
\boxed{
J_2\in U_1
\quad\Longleftrightarrow\quad
b_1=\cdots=b_{m_2}.
}
\tag{8}
\]

For the forward implication, \(J_2,n\) are independent and span the two-dimensional intersection in (5). Expressing \(\ell\) in that plane and comparing its coefficients in the independent basis \(J_2,C_{21},\ldots,C_{2m_2}\) makes all \(b_j\) equal. Conversely, if their common value is \(b\), then

\[
\ell=(a-b)J_2-bn.
\tag{9}
\]

The coefficient \(a-b\) is nonzero, because \(\ell\) is ample and \(n^2<0\); this places \(J_2\) in \(\langle\ell,n\rangle\subset U_1\).

In fact \(a>b\). Let \(S_2=-K_{Y_2}\) be the second anticanonical divisor. If \(a\le b\), its actual ample divisor \(L_2\) would give

\[
bS_2=L_2+(b-a)\pi_2^*J_2.
\tag{10}
\]

The right side is ample, since \(\pi_2^*J_2\) is nef. This contradicts \(S_2^3=n^2<0\).

After dividing both ample divisors by \(a-b\), equation (9) therefore has the form

\[
\ell'=J_2-rn,\qquad r=\frac b{a-b}>0.
\]

If \(D\) is the scaled first ample divisor and \(S_1=-K_{Y_1}\), its lift is

\[
T_{J_2}=D+rS_1.
\tag{11}
\]

This lift is ample. Choose \(0<\varepsilon<1\) such that \(J_2-\varepsilon\ell'\) is ample on \(S\). The divisor \(T_{J_2}-\varepsilon D\) is nonnegative on curves in \(S\) by this restriction, and on curves outside \(S\) because \(S_1\) is effective. It is nef; adding \(\varepsilon D\) proves the claim.

The sequential proximity inequality further sharpens (8). If two opposite centers intersect, their exceptional coefficients must be strictly ordered. Thus equal coefficients are impossible on any opposite block containing an intersecting pair.

## Direct larger format

The ample-lift condition is therefore automatic for an arbitrary sequential first block against a single opposite center. Under (3), the single opposite center has genus zero or one. The next larger class already supplied with bounded local data and ample lifts is consequently

\[
\boxed{
m\ge3\text{ sequential centers against one center},\qquad
A_1^2\le0,\quad C_2^2\le0.
}
\tag{12}
\]

No rank-three restriction assumption is imposed here.

An additional eligible format is an arbitrary sequential first block against several disjoint opposite centers, provided an actual common ample divisor has equal opposite exceptional coefficients. If both total center squares are nonpositive, the same local bound applies.

For two blocks that both contain intersecting pairs, the original opposite Fano polarization fails this lift test. A replacement would require a uniformly bounded integral ample K3 class in the common restriction plane whose lift has an effective positive boundary shift as in (11). Fixed local families alone do not provide such a class.

## What the limit argument supplies

For the eligible formats, fixed local data give integral ample restrictions \(H_i=J_{2,i}\) with fixed \(H_i^2\) and \(H_in\), together with common-denominator ample lifts \(T_i\). The [fixed-fiber transfer](k3-fixed-fiber-nef-limit.md) applies without dependence on the number of centers.

If their mixed degree escapes, normalized limits have

\[
f\ne0,\qquad f^2=nf=0,\qquad D_0^3=0.
\tag{13}
\]

The vanishing of the cube is the [limiting Hodge-form argument](k3-nef-boundary-cube.md#numerical-limit-across-varying-blocks). The new [rank-free proportionality lemma](k3-rank-free-nef-boundary.md) then gives an identity in the full ambient curve space:

\[
D_0^2=\lambda D_0S_1,\qquad\lambda\ge0.
\tag{14}
\]

This step needs no binary factorization. Its coefficient is positive exactly when the limiting divisor has numerical dimension two.

Two further conditions remain separate. Numerical dimension one occurs on actual smooth anticanonical K3 threefolds, as the example in the rank-free note proves; that example is not asserted to belong to this sequential Fano format. Even with \(\lambda>0\), the [rank-four formal model](k3-higher-rank-bounded-volume-model.md) has a common convex Hodge cone and integral escaping lifts of constant volume. Thus the old binary-factorization proof of volume divergence does not extend from (14) alone.

The remaining geometric argument must handle the numerical-dimension-one branch, establish volume divergence or another route to the required normal pseudoeffectivity in the numerical-dimension-two branch, and justify the higher-rank contraction step. Bounded local families and ample lifts identify the entry point; they do not already close these branches.

## Thirty-fourth-batch continuation

For the specified actual many-plus-one format with bounded local Gram data, the [compatible-polarization construction](k3-many-plus-one-bounded-volume.md) closes the bounded-lift-volume branch using the [bounded SNC gluing criterion](k3-bounded-volume-gluing.md). On a branch where the section filtration supplies pseudoeffective \(N=-n\), a reduced first center sum of nonpositive square forces the first Fano to have index one and volume two or four by the [new degree lemma](k3-pseudoeffective-normal-degree.md). This conclusion allows a nonzero nef part and rational boundary. A [local Fano example](k3-local-pseudoeffective-normal-example.md) shows why the opposite single-center constraint matters. The two remaining degrees and unrestricted degeneration existence are not resolved.

## Thirty-fifth-batch continuation

The [many-plus-one nonpositive-center theorem](k3-many-plus-one-nonpositive-finiteness.md) closes the previous volumes-two-and-four residual under its explicit local-family, center, normal-square and restriction-independence hypotheses. The root threshold is \(t=7\), whereas an opposite single smooth center gives \(t\le27/4\). Both the bounded-volume and unbounded-volume branches are therefore finite in this format. Arbitrary opposite center configurations and universal existence of suitable degenerations remain outside the result; the unresolved MMP transport statement is not needed for this closure.

## Thirty-sixth-batch continuation

The [isolated-center volume theorem](k3-isolated-center-volume-bound.md) now proves deformation finiteness for the compatible-lift subformat with any allowed number of opposite disjoint centers. On the first K3, reduced \(A\) with \(A^2<J^2\) and pseudoeffective \(A-J\) forces an isolated actual center \(\Gamma\) with \(J\Gamma=1\) and \(A\Gamma=-2\). Actual ample exceptional coefficients then give \(H\Gamma/(JH)\ge1/J^2\), bounding lifted volume when restriction square, normal pairing and Cartier denominator are fixed. Equal opposite exceptional coefficients provide that ample lift; matching bounded polarizations finish the gluing argument. Nonpositive center sums on both sides supply local boundedness in the strict Picard-one format. Unequal opposite coefficients and universal degeneration existence remain open.
