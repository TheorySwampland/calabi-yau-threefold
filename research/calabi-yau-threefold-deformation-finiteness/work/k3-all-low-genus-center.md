# Finiteness for disjoint low-genus centers on both blocks

Date: 2026-10-14. Status: a derived finiteness theorem for the full low-genus part of the disjoint-center Picard-one Fano gluing format. The new argument controls the approach to every possible local isotropic boundary in arbitrary restriction rank. It does not assert finiteness for all Calabi–Yau threefolds.

## Result

Let \(V_1,V_2\) be smooth Picard-one Fano threefolds. On each \(V_i\), choose a smooth anticanonical K3 surface and finitely many pairwise disjoint smooth connected curves of genus at most one on it. Blow up those curves to obtain \(Y_i\), retaining the strict K3 surface as \(S_i\).

Assume a projective identification \(S_1\simeq S_2\) gives opposite normal classes, and that the resulting normal crossing union \(Y_1\cup_S Y_2\) admits a semistable smoothing with smooth total space and a strict Calabi–Yau smooth fiber of Picard number one. Then only finitely many smoothing deformation classes occur.

There is no imposed bound on the number or degree of the centers and no imposed Hodge cutoff. Each block may have any number of rational centers and at most one elliptic center; a second elliptic center would contradict the center-independence condition forced by the hypotheses.

The earlier [one-to-many theorem](k3-one-to-many-low-genus.md) and [two-by-two theorem](k3-two-by-two-center.md) are special cases. The new step is the estimate

\[
F_iw_i=O(w_i^2)
\]

at a local boundary, proved in [k3-pencil-boundary-rate.md](k3-pencil-boundary-rate.md). The signs of all exceptional coefficients force this estimate even when the local normal-perpendicular space has many transverse directions. Integrality then couples the two local limits and rules out an unbounded gluing graph.

## Fixed local datum and the common restriction plane

Write

\[
-K_{V_i}=\iota_iP_i,\qquad H_i=P_i|_S,
\qquad h_i=H_i^2>0,
\]

and let \(C_{ij}\), for \(1\le j\le m_i\), be the centers on block \(i\). Put

\[
n_i=\iota_iH_i-\sum_j C_{ij},
\qquad n_1=n=-n_2.
\tag{1}
\]

The [degree and center-span argument](k3-disjoint-center.md) proves the following facts under the present hypotheses:

* The full list of \(m_1+m_2\) center classes is independent, and \(m_1+m_2\le20\).
* Each block has at most one elliptic center, and all its other centers are rational.
* The local Fano types, center genera, and center degrees take only finitely many values.
* The combined restriction image has rank \(m_1+m_2\).

The [normal exclusion](k3-low-genus-boundary.md#normal-class-outside-the-effective-cone), which applies to arbitrary disjoint low-genus center lists, also gives

\[
n^2=-K,\qquad K\ge4.
\tag{2}
\]

Thus we may work with one fixed local numerical datum. All constants below may depend on that datum.

Set

\[
U_i=\operatorname{span}_{\mathbf R}(H_i,C_{i1},\ldots,C_{im_i}),
\qquad V=U_1+U_2.
\]

The center span on one block is negative semidefinite, whereas \(H_i\) has positive square. Consequently \(U_i\) has dimension \(m_i+1\) and signature \((1,m_i)\). The combined space \(V\) has dimension \(m_1+m_2\) and signature \((1,m_1+m_2-1)\). Hence

\[
\boxed{W:=U_1\cap U_2\text{ has dimension two}.}
\tag{3}
\]

Both the normal \(n\) and a common ample restriction \(\ell\) belong to \(W\). Their squares have opposite signs, so they are independent and \(W\) is a hyperbolic plane. In particular,

\[
\boxed{W\text{ contains no nonzero isotropic vector perpendicular to }n.}
\tag{4}
\]

The individual restriction spaces may have arbitrarily larger dimension within the center-count bound. Their common space remains two-dimensional because the smoothing has Picard number one.

## Normalization of actual common ample classes

Suppose, for contradiction, that the graph degree \(H_1H_2\) is unbounded through a sequence with the fixed local datum. Choose an ample line bundle on each projective central union. Its common boundary restriction can be written

\[
\ell=a_iH_i-\sum_j b_{ij}C_{ij}=a_if_i,
\qquad a_i,b_{ij}>0,
\]

\[
f_i=H_i-\sum_j t_{ij}C_{ij},
\qquad t_{ij}=b_{ij}/a_i>0.
\tag{5}
\]

These are restrictions of actual ample divisors on the corresponding blowup blocks. Since the centers are disjoint and \(C_{ij}^2\le0\),

\[
0<f_i^2
=h_i-2\sum_jt_{ij}H_iC_{ij}
+\sum_jt_{ij}^2C_{ij}^2
\le h_i-2\sum_jt_{ij}H_iC_{ij}.
\tag{6}
\]

The coefficient vectors are therefore bounded, and

\[
H_if_i>h_i/2.
\tag{7}
\]

Every local coefficient limit is nonzero and future-pointing in the boundary Lorentzian space.

Project to \(n^\perp\), using the local normal sign:

\[
p_i=n_if_i,
\qquad
w_i=f_i+\frac{p_i}{K}n_i,
\qquad
\delta_i=w_i^2=f_i^2+\frac{p_i^2}{K}>0.
\tag{8}
\]

The common projected vector is

\[
w=\ell+\frac{n\ell}{K}n=a_1w_1=a_2w_2,
\]

so

\[
w^2=a_1^2\delta_1=a_2^2\delta_2.
\tag{9}
\]

The quantities \(p_i\) and \(\delta_i\) are bounded above because all coefficients in (5) are bounded. The distinction between \(f_i^2\), \(p_i\), and \(\delta_i\) is important: only \(\delta_i\to0\) forces both a null restriction and orthogonality to the normal.

## An unbounded graph reaches a perpendicular isotropic boundary

Define the future positive vectors

\[
v_i=H_i+\frac{H_in_i}{K}n_i\in n^\perp.
\]

Their squares are fixed and positive, while the quantities \(v_iw_i\) are uniformly bounded. In a Lorentzian space, future positive vectors satisfy

\[
xy\le\frac{2(xz)(yz)}{z^2}
\tag{10}
\]

for every future positive \(z\); the same inequality holds when \(x\) or \(y\) is future isotropic. It follows by decomposing relative to \(z\) and using Cauchy–Schwarz on the negative-definite orthogonal complement.

Apply (10) to \(v_1,v_2,w\). Equations (9) give

\[
v_1v_2
\le\frac{2(v_1w_1)(v_2w_2)}{\sqrt{\delta_1\delta_2}}
\le\frac{M}{\sqrt{\delta_1\delta_2}}
\tag{11}
\]

for a fixed constant \(M\). The difference between \(v_1v_2\) and \(H_1H_2\) depends only on the local normal pairings. Thus, after passing to a subsequence and exchanging the blocks if necessary,

\[
\delta_1\longrightarrow0.
\tag{12}
\]

Take a coefficient limit \(f_{10}\). Both terms in (8) are nonnegative, so

\[
f_{10}\ne0,\qquad f_{10}^2=n_1f_{10}=0.
\tag{13}
\]

The limiting threefold intersection form has at most one positive eigenvalue because every normalized divisor before taking the limit is ample. The [numerical cubic argument](k3-nef-boundary-cube.md#numerical-limit-across-varying-blocks) and its [curve-functional strengthening](k3-rational-boundary-volume.md#a-stronger-consequence-of-the-limiting-intersection-form) therefore apply. This step uses the fixed cubic tensor, rather than identifying the nef cones of varying blocks.

## Local classification and the approach rate

The earlier boundary calculations have the following local consequence, independent of the number of centers on the opposite block. Let a normalized ample sequence on any low-genus block satisfy (13), with \(K\ge4\). Its limit is of one of the following two forms.

* A rational-center boundary: \(V\) is the quadric with a distinguished conic \(R_0\), or \(V=\mathbf P^3\) with a distinguished line \(R_0\). In the primitive polarization,

    \[
    f_0=H-R_0,
    \]

    and every other limiting exceptional coefficient is zero. An elliptic center may be among those remaining centers.
* An elliptic-center boundary: there is an elliptic center \(E\), and

    \[
    f_0=H-\frac2\iota E.
    \]

    All rational limiting exceptional coefficients are zero. Equivalently, \(J=\iota H\), \(q=JE\), and the integral null vector \(F=J-2E\) satisfy \(J^2=4q\) and \(q=\sum_jJR_j\).

Here is the dependency of this classification. For all-rational centers, the [volume bound](k3-rational-boundary-volume.md), the [fixed-heavy-degree inequality](k3-fixed-heavy-volume.md), and the [effective conic obstruction](k3-heavy-conic-obstruction.md) leave exactly the two rational-center boundary types. With an elliptic center and positive elliptic parameter, the same three local arguments apply. The [negative-interior lemma](k3-negative-elliptic-interior.md) excludes the negative interior parameter using only the local equations and Fano volumes. The zero parameter is excluded by the radical argument in [k3-one-to-many-low-genus.md](k3-one-to-many-low-genus.md#zero-parameter). The negative endpoint is exactly the elliptic-center boundary above. None of these classification steps uses a one-center hypothesis on the opposite block. The later one-center endpoint exclusions in the earlier notes are not used here.

In both types, the limiting ray has a fixed integral future isotropic generator \(F\), namely \(H-R_0\) or \(J-2E\), up to a positive integral multiple. The new [approach-rate lemma](k3-pencil-boundary-rate.md) proves that

\[
\boxed{0<Fw=Ff\le C\delta,
\qquad\delta=f^2+\frac{(n_Sf)^2}{K},}
\tag{14}
\]

for all sufficiently late terms of any normalized ample sequence approaching that ray. The class \(F\) is a fixed integral expression in the local marked center classes, so it is integral on every K3 surface in the sequence.

The proof of (14) accounts for the extra negative directions in higher rank. At a rational-center boundary, write a nearby normalized class as

\[
X=H+zR_0+yE+\sum_jw_jR_j,
\]

omitting \(yE\) if there is no elliptic center. All remaining exceptional coefficients satisfy \(y,w_j\le0\). The exact identities for \(\tau=FX\), \(a=(-n_S)X\), and \(T=1+z\) have the form

\[
a+2\tau=-(\iota-2)(HE)y
-\sum_j\bigl((\iota-2)(HR_j)+2\bigr)w_j,
\]

\[
X^2=2\tau-2T^2-2\sum_jw_j^2.
\]

All weights in the first identity are positive, giving

\[
|T|+|y|+\sum_j|w_j|\le C(|a|+\tau).
\]

Consequently \(2\tau\le X^2+C(a^2+\tau^2)\). As \(\tau\to0\), absorption of the quadratic term gives \(\tau=O(\delta)\).

At an elliptic-center boundary, normalize instead by the \(J\)-coefficient and write \(X=J+\beta E+\sum_j\gamma_jR_j\), with \(\gamma_j\le0\). For \(F=J-2E\), \(z=FX\), and \(a=(-n_S)X\), the exact identities are

\[
a=-z-2\sum_j\gamma_j,
\qquad X^2=2z-2\sum_j\gamma_j^2.
\]

They similarly give \(2z\le X^2+a^2+z^2\), so \(z=O(\delta)\). Changing between the \(H\)- and \(J\)-normalizations only changes fixed constants. Thus the required rate follows from the actual exceptional-coefficient signs, without a binary restriction-space assumption.

## Transfer to the second boundary

Apply the classification and rate to (12), and choose its integral generator \(F_1\). Thus

\[
F_1n=0,
\qquad
0<F_1w_1\le C_1\delta_1.
\tag{15}
\]

Suppose \(\delta_2\) stayed bounded below on a subsequence. By (9),

\[
F_1w_2
=\frac{a_1}{a_2}F_1w_1
\le C_1\sqrt{\delta_1\delta_2}.
\tag{16}
\]

Use the null-vector case of (10), now with \(F_1,v_2,w_2\). Since \(F_1n=0\),

\[
0<F_1H_2=F_1v_2
\le\frac{2(F_1w_2)(v_2w_2)}{\delta_2}
\le C\sqrt{\frac{\delta_1}{\delta_2}}
\longrightarrow0.
\tag{17}
\]

But \(F_1H_2\) is a positive integer: both classes are integral, and their future orientations give positivity. This contradiction proves

\[
\delta_2\longrightarrow0.
\tag{18}
\]

Take a coefficient subsequence on the second block. Its limit also satisfies (13), with the local normal sign reversed. The local classification and rate supply a fixed integral future isotropic generator \(F_2\) such that

\[
F_2n=0,
\qquad
0<F_2w_2\le C_2\delta_2.
\tag{19}
\]

## Collision of the two integral rays

Apply (10) to the two null vectors \(F_1,F_2\) and the common future positive vector \(w\). Equations (9), (15), and (19) give

\[
\begin{aligned}
0\le F_1F_2
&\le\frac{2(F_1w)(F_2w)}{w^2}\\
&\le2C_1C_2\sqrt{\delta_1\delta_2}
\longrightarrow0.
\end{aligned}
\tag{20}
\]

The intersection \(F_1F_2\) is integral, so it is eventually zero. Two nonzero future isotropic vectors in a Lorentzian space have zero pairing only when they are proportional. Their common ray therefore lies in \(U_1\cap U_2=W\) and is perpendicular to \(n\). This contradicts (4).

The contradiction rules out an unbounded graph sequence at the fixed local datum. There are only finitely many local data, so the graph degree \(H_1H_2\) is bounded throughout the stated format.

## Deformation finiteness and scope

The bounded local data place the marked blocks in finite-type families. The graph-degree bound gives finitely many Hilbert polynomials for the K3 gluing graphs. The established [finite-type gluing and polarization-selection argument](k3-fano-gluing.md#bound-on-the-gluing-graph) then gives finitely many smoothing deformation classes, proving the theorem.

This settles the disjoint-center low-genus part of this Fano degeneration format with no restriction on how the allowed centers are divided between the two components. It does not prove that an arbitrary Picard-one Calabi–Yau threefold has such a degeneration. Within the same format, centers of genus at least two remain outside the theorem, and the earlier local degree bound still depends on a genus or Hodge bound there.
