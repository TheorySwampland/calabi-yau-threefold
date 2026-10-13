# Two centers on each K3 gluing block

Date: 2026-10-14. Scope: the projective, normal-matched disjoint-center Fano gluing format of [k3-disjoint-center.md](k3-disjoint-center.md), with exactly two smooth connected centers of genus at most one on each block, a smooth-total-space semistable smoothing, and Picard number one on the smooth fiber.

The [full low-genus theorem](k3-all-low-genus-center.md) now extends this conclusion to arbitrarily many disjoint low-genus centers on both blocks, with the same projectivity and smoothing hypotheses. A boundary approach estimate replaces the special low-rank transfer used here.

## Result

The mixed K3 polarization degree is bounded in this format, for all Picard-one Fano indices. The bounded-block, bounded-graph, and polarization-extension argument of [k3-fano-gluing.md](k3-fano-gluing.md) consequently gives finitely many smoothing deformation classes.

Each block has either two rational centers or one elliptic and one rational center. Two disjoint elliptic centers would have proportional K3 classes and contradict center independence.

The new step is an arithmetic coupling of the two boundary limits. An unbounded graph forces one normalized common ample restriction toward an isotropic ray perpendicular to the normal class. The cubic argument makes that ray rational. Integrality then forces the other block toward a rational isotropic ray as well. The two rays must eventually coincide, which is incompatible with the rank-two common restriction space.

This proves the two-by-two sector. It does not bound unrestricted gluing with more centers or settle the original Calabi–Yau finiteness question.

## Restriction space

Let

\[
-K_{V_i}=\iota_iP_i,\qquad H_i=P_i|_S,\qquad h_i=H_i^2,
\]

and write the two center classes on block \(i\) as \(C_{i1},C_{i2}\). Their squares belong to \(\{-2,0\}\), and the centers on one block are disjoint. Normal matching gives

\[
n_1=\iota_1H_1-C_{11}-C_{12}=n,
\qquad
n_2=\iota_2H_2-C_{21}-C_{22}=-n.
\tag{1}
\]

The results of [k3-disjoint-center.md](k3-disjoint-center.md) give bounded local degrees, independence of all four center classes, and a combined restriction image of rank four. They also give \(n^2<0\). Put \(K=-n^2\).

In fact \(K\ge4\). It is a positive even integer. If \(K=2\), then on each block, with \(c_i=(C_{i1}+C_{i2})^2\le-2\),

\[
H_i n_i=\frac{\iota_i^2h_i-c_i-K}{2\iota_i}>0.
\]

Thus \(H_1n>0\) and \(H_2n<0\). Neither sign of the root \(n\) could be effective, contrary to K3 Riemann–Roch.

Fix one of the finitely many local numerical data sets. Let

\[
U_i=\operatorname{span}_{\mathbf R}(H_i,C_{i1},C_{i2}),
\qquad V=U_1+U_2.
\]

Each \(U_i\) has dimension three and signature \((1,2)\): its center span is negative semidefinite, and it also contains the ample class \(H_i\). The space \(V\) has dimension four and signature \((1,3)\). Hence

\[
W=U_1\cap U_2
\quad\text{has dimension two}.
\tag{2}
\]

A common ample restriction \(\ell\) lies in \(W\), as does \(n\). Since \(n^2<0<\ell^2\), they are independent and

\[
W=\operatorname{span}_{\mathbf R}(n,\ell)
\]

is a hyperbolic plane. In particular, \(W\) cannot contain a nonzero isotropic vector perpendicular to \(n\).

## Normalized common class

Write the common ample restriction as

\[
\ell=a_iH_i-b_{i1}C_{i1}-b_{i2}C_{i2}=a_if_i,
\qquad a_i,b_{ij}>0,
\]

\[
f_i=H_i-t_{i1}C_{i1}-t_{i2}C_{i2},
\qquad t_{ij}=b_{ij}/a_i>0.
\tag{3}
\]

The local coefficient vectors range in a bounded set. Indeed, \(H_if_i>0\) bounds \(\sum_jt_{ij}H_iC_{ij}\). The stronger inequality \(f_i^2>0\), together with \(C_{ij}^2\le0\), gives

\[
H_if_i>h_i/2.
\tag{4}
\]

Every coefficient limit therefore has nonzero boundary restriction with positive degree against \(H_i\).

Project to \(n^\perp\), using the local sign \(n_i\):

\[
p_i=n_if_i,
\qquad
w_i=f_i+\frac{p_i}{K}n_i,
\qquad
\delta_i=w_i^2=f_i^2+\frac{p_i^2}{K}>0.
\tag{5}
\]

The common projected vector is

\[
w=\ell+\frac{n\ell}{K}n=a_1w_1=a_2w_2.
\tag{6}
\]

Thus

\[
a_1^2\delta_1=a_2^2\delta_2=w^2.
\tag{7}
\]

Also put

\[
v_i=H_i+\frac{H_in_i}{K}n_i.
\]

These are future positive vectors in \(n^\perp\), of fixed positive square. The quantities \(v_iw_i\) are uniformly bounded because the normalized coefficients in (3) are bounded.

For future positive vectors \(x,y,z\) in a Lorentzian space, the negative-definite Cauchy–Schwarz inequality in \(z^\perp\) gives

\[
xy\le\frac{2(xz)(yz)}{z^2}.
\tag{8}
\]

Applying this to \(v_1,v_2,w\), and using (7), yields

\[
v_1v_2\le\frac{2M_1M_2}{\sqrt{\delta_1\delta_2}}
\tag{9}
\]

for fixed constants \(M_i\). The difference between \(v_1v_2\) and \(H_1H_2\) is fixed. Consequently an unbounded graph degree forces, after passing to a subsequence and exchanging the blocks,

\[
\delta_1\longrightarrow0.
\tag{10}
\]

Both summands in (5) are nonnegative. Thus the first limiting restriction satisfies \(f_1^2=n_1f_1=0\).

## Rationality of a two-center limit

We use a local fact common to the two possible center patterns:

> On a two-center low-genus block, a nonzero limit of normalized ample restrictions with \(f^2=n_Sf=0\) spans a rational ray.

The limit of the ample lifts has cube zero by the numerical intersection-form argument in [k3-nef-boundary-cube.md](k3-nef-boundary-cube.md#numerical-limit-across-varying-blocks). Its hypotheses hold by (4). This conclusion concerns fixed intersection tensors and does not assert that the varying blocks have a common nef cone.

For completeness, rationality follows from the two cubic formulas already derived in [k3-two-rational-center.md](k3-two-rational-center.md) and [k3-all-index-boundary.md](k3-all-index-boundary.md). Use \(J=\iota H\), and normalize the limiting lift to have coefficient one on \(J\).

If the centers are rational, put \(q=JR_1\), \(r=JR_2\), and \(\nu=-n_S=-J+R_1+R_2\). Write

\[
f=-\nu+uR_1+vR_2,\qquad u,v\le1.
\]

Then

\[
(q+2)u+(r+2)v=K,\qquad u^2+v^2=K/2,
\]

\[
D^3=-K-(q-2)u^3-(r-2)v^3.
\tag{11}
\]

If the null ray is irrational, the two values of \(u\), and likewise of \(v\), are quadratic conjugates with strictly positive rational mean. The rational part of each cube is therefore strictly positive. For \(q,r\ge2\), the rational part of (11) is strictly negative, contradicting \(D^3=0\). If \(q=1,r\ge2\), the linear equation and \(u\le1\), \(K\ge4\) imply \(v>0\); hence

\[
D^3\le-K+u^3\le-K+u^2\le-K/2<0.
\]

The symmetric case is identical, and for \(q=r=1\) the inequality \(u^3+v^3\le u^2+v^2=K/2\) gives the same contradiction. Thus every surviving rational-center limit is rational.

For an elliptic center \(E\) and a rational center \(R\), put \(q=JE\), \(r=JR\), and \(t=\sqrt{K/2}\). The coefficient inequalities exclude the null direction with positive \(R\)-coefficient \(t>1\). The remaining direction has cubic

\[
D^3=-K-\frac{(K+(r+2)t)^3}{q^2}+(r-2)t^3.
\tag{12}
\]

If \(t\) is irrational, its rational part is

\[
-K-\frac{K^3+\tfrac32K^2(r+2)^2}{q^2}<0.
\]

Again this contradicts \(D^3=0\). If \(t\) is rational, the null direction is rational. This proves the local fact without inspecting the Fano classification.

## Transfer to the other block

Apply the local fact to (10). In the fixed rational plane \(U_1\cap n^\perp\), choose an integral future isotropic generator \(F_1\) for the limiting ray. Choose a rational future isotropic generator \(G_1\) for the other ray, with \(c_1=F_1G_1>0\). These are fixed rational expressions in the first block's marked classes; after clearing denominators, \(F_1\) is integral on every K3 surface in the sequence.

For all sufficiently late terms, write

\[
w_1=x_1F_1+y_1G_1,
\qquad x_1,y_1>0,
\qquad x_1\longrightarrow x_{10}>0.
\]

Then

\[
F_1w_1=\frac{\delta_1}{2x_1},
\qquad
F_1w_2=\frac{\sqrt{\delta_1\delta_2}}{2x_1}.
\tag{13}
\]

Suppose \(\delta_2\) stayed bounded below on a subsequence. The null-vector version of (8), applied to \(F_1,v_2,w_2\), gives

\[
0<F_1H_2=F_1v_2
\le\frac{2(v_2w_2)}{\delta_2}\,F_1w_2
\longrightarrow0.
\tag{14}
\]

But \(F_1H_2\) is a positive integer. Positivity follows from their future orientations; no effectivity assertion about \(F_1\) is required. This contradiction proves

\[
\delta_2\longrightarrow0.
\tag{15}
\]

This is the additional information unavailable from normalization alone. Without rationality and integrality, the two Fano coefficients \(a_1,a_2\) could scale differently and leave only one block at a boundary.

## Collision of the two rays

The second limiting restriction now also satisfies \(f_2^2=n_2f_2=0\), and the local cubic argument makes its ray rational. Choose an integral future isotropic generator \(F_2\) and a rational generator \(G_2\) of the other local null ray. After another subsequence,

\[
w_2=x_2F_2+y_2G_2,
\qquad x_2\longrightarrow x_{20}>0.
\]

Apply the null-vector form of (8) to \(F_1,F_2,w\). Equations (6), (7), and (13) yield

\[
0\le F_1F_2
\le\frac{2(F_1w)(F_2w)}{w^2}
=\frac{\sqrt{\delta_1\delta_2}}{2x_1x_2}
\longrightarrow0.
\tag{16}
\]

Since \(F_1,F_2\) are integral, their intersection is eventually zero. Two nonzero future isotropic vectors in a Lorentzian space have zero pairing only when they are proportional. Therefore their common ray lies in \(U_1\cap U_2=W\).

It is perpendicular to \(n\). But \(W\) has dimension two and already contains \(n\); it would therefore equal \(\operatorname{span}(n,F_1)\). Every vector in that plane has nonpositive square, contradicting the common ample class \(\ell\in W\). This final contradiction excludes an unbounded graph sequence.

## Consequence and limit

At each fixed local numerical type, \(H_1H_2\) is bounded. There are finitely many local types by the existing low-genus degree bound. The graphs of K3 gluing isomorphisms therefore have bounded Hilbert polynomial after choosing fixed very ample powers of the two Fano polarizations. The established finite-type and smoothing argument applies, giving the claimed deformation finiteness in the two-by-two sector.

For larger formats, the transfer and collision steps would still work if each escaping local limit supplied a fixed integral null generator \(F_i\) with the uniform estimate \(F_iw_i=O(w_i^2)\). The common restriction space remains two-dimensional in the Picard-one setting. In the present binary local plane, rationality gives that estimate exactly through (13). With three or more centers on a block, transverse negative directions appear in its normal-perpendicular space; rationality of a limiting ray alone does not provide the estimate. Neither the necessary rationality nor this rate control is established here in higher dimension.
