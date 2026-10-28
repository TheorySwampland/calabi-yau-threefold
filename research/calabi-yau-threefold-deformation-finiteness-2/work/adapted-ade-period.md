# Metric adaptation and transverse ADE period

Date: 2026-10-28. Status: integral closed-tube degree theorem, explicit product counterexample, and conditional one-scale normalization theorem, with proofs in the linked notes; awaiting independent review. The extraction step from an arbitrary compact degeneration remains open.

## Result

The closed constant-type tube branch can be handled without inherited root periods. The [integral gluing theorem](adapted-ade-carrier.md) proves that a fixed core, actual closed ADE filling bundles, and uniformly nonzero boundary Kähler periods already bound the primitive degree. It removes the earlier projection Lipschitz and base-area hypotheses, and requires neither a holomorphic projection nor complete ALE metrics on the transverse fibers.

For a period argument beyond that closed-tube setting, the missing normalization is a condition on the transverse projection as well as on the metric of a fiber. An exact Ricci-flat product contains a holomorphic submersion whose central fiber has its complete ALE metric, but whose inherited relative form has zero root period. Conversely, a nonconstant globally Lipschitz limiting projection on a genuine complete product bubble supplies the normalized relative form. The [one-scale bubble theorem](adapted-ade-bubble.md) gives the quantitative comparison and retains the root-marking and nonzero-slope hypotheses.

## Integral closed-tube theorem

Let \(X_i\) be strict projective Calabi–Yau threefolds with \(b_2(X_i)=1\), primitive ample class \(H_i\), degree \(d_i=H_i^3\), and normalized Kähler class \([\omega_i]=d_i^{-1/3}H_i\). Assume:

* One fixed compact smooth six-manifold \(K\), with a fixed finite nonempty boundary decomposition \(\partial K=\coprod_{a=1}^m M_a\), \(m\ge1\), embeds in every \(X_i\).
* Every complementary component at \(M_a\) is an actual smooth bundle of nontrivial ADE fillings over a closed connected oriented surface. The filling type and boundary fibration marking may vary.
* On a fixed integral two-cycle \(S_a\) generating the free homology dual to \(H^2(M_a;\mathbf Z)/\mathrm{torsion}\), the normalized Kähler period satisfies \(|\int_{S_a}\omega_i|\ge p_0>0\). Smooth Kähler collar convergence to a nonzero boundary class supplies this condition.

Then

\[
d_i\le (N/p_0)^3,
\tag{A}
\]

where \(N\) depends only on the fixed core and its boundary inclusions. There is no interior metric hypothesis.

Here is the new integral step. The frozen rank-one argument removes the invariant roots. The integral Serre sequence then gives \(H^2(W_i^a;\mathbf Z)=\mathbf Z\beta_i^a\), and the boundary free divisibility of \(\beta_i^a\) is at most \(|H_1(S^3/\Gamma_i^a;\mathbf Z)|\le|\Gamma_i^a|\). The nontrivial root system and zero invariants exclude a spherical base. Thus the boundary fundamental-group sequence injects \(\Gamma_i^a\) into \(\pi_1(M_a)\) with torsion-free surface quotient. Its image is precisely the set of torsion elements of \(\pi_1(M_a)\), so its finite order is fixed by \(M_a\). Boundary torsion is also fixed. Therefore the full integral restriction classes \(\beta_i^a|_{M_a}\) range over a finite set.

The restriction \(H^1(W_i^a;\mathbf Z)\to H^1(M_a;\mathbf Z)\) is an isomorphism. Consequently integral Mayer–Vietoris identifies \(H^2(X_i;\mathbf Z)\) with one of finitely many kernels

\[
\ker\left[
H^2(K;\mathbf Z)\oplus\mathbf Z^m
\longrightarrow\bigoplus_a H^2(M_a;\mathbf Z)
\right].
\tag{B}
\]

Each kernel has free rank one. The primitive global class therefore has bounded integer boundary periods \(|\langle H_i,S_a\rangle|\le N\). Combining this with \([\omega_i]=d_i^{-1/3}H_i\) gives (A). The [full proof](adapted-ade-carrier.md) keeps the integral lattices and torsion throughout. No bounded integral-current representative is inferred from a bound on a real stable norm.

This closes the stated closed-bundle branch. It does not show that arbitrary Ricci-flat limits admit that topology. Enhancement caps or an open stratum can change the cohomology and restriction maps needed in (B).

## An exact product with an unnormalized projection

Let

\[
F_{r^2}=\{z_1^2+z_2^2+z_3^2=r^2\},\qquad r>0,
\]

carry an ALE hyperkähler metric in the smoothing complex structure, with zero Kähler period on its root and parallel holomorphic two-form proportional to the standard residue \(\sigma\). Rescale the constant normalization so that the form is \(\sigma\). Its period on the real vanishing sphere \(\gamma_r\) is \(2\pi r\).

Give

\[
N=\mathbf C_s\times F_{r^2}
\]

the product Ricci-flat Kähler metric and the parallel holomorphic volume form \(\Omega=ds\wedge\sigma\). For \(a>0\), put

\[
\pi(s,z)=s e^{-iaz_3}.
\tag{1}
\]

This is a global holomorphic submersion because \(\partial\pi/\partial s=e^{-iaz_3}\ne0\). The map

\[
(t,z)\longmapsto (t e^{iaz_3},z)
\]

is its global holomorphic product trivialization. In particular its central fiber is exactly \(\{s=0\}\times F_{r^2}\), carrying the actual complete ALE metric induced from \(N\).

On that central fiber the inherited relative form is

\[
\sigma_{\mathrm{inh}}=e^{iaz_3}\sigma,
\]

because \(d\pi=e^{-iaz_3}ds\) there and \(\Omega=d\pi\wedge\sigma_{\mathrm{inh}}\). The direct sphere calculation from the earlier note therefore gives

\[
\int_{\gamma_r}\sigma_{\mathrm{inh}}
=\frac{2\pi}{a}\sin(ar).
\tag{2}
\]

For \(a=\pi/r\), this period is zero although the central fiber is smooth, complete, and Ricci-flat ALE. Its Kähler root period remains zero. The ambient volume form is the actual parallel form of the exact product.

The defect is explicit: the horizontal factor \(\partial\pi/\partial s=e^{-iaz_3}\) varies over the fiber, so contraction by a lift of \(\partial/\partial t\) does not produce the parallel ALE two-form. The projection has no global Lipschitz bound: its derivative in the line direction is unbounded along the ALE surface. Even along the real root sphere, where this factor has unit modulus, its phase makes a full oscillation. Controlling its modulus only on that real cycle would therefore be insufficient.

This is a noncompact product example with base \(\mathbf C\). It is not a closed tube in a compact rank-one threefold and does not contradict the frozen topological argument. It demonstrates that the phrase “complete ALE fiber” alone does not fix the period normalization.

## The geometric condition still to extract

For a shrinking scale \(r_i\), a useful one-scale hypothesis consists of smooth Calabi–Yau convergence of \((X_i,r_i^{-2}g_i,J_i,r_i^{-3}\Omega_i)\) on an exhausting sequence of compact sets to \(\mathbf C\times V\), where \(V\) is a smooth complete ALE hyperkähler surface, together with locally rescaled holomorphic projections that have a common Lipschitz bound on those expanding domains and converge to a nonconstant function. The affine-map conclusion then makes their limit \(as+b\) with \(a\ne0\).

To transfer a root period, one must additionally identify the transported root cycle with a compact cycle in an actual fiber of the approximating projection, and keep it inside a region of smooth convergence. The error must be measured relative to the nonzero limiting root period, rather than just in absolute macroscopic units. A root disappearing into a smaller bubble is not covered by this assertion.

The closed-tube Bochner argument supplies an upper Lipschitz bound when an actual holomorphic projection and its controlled collar are available. It does not by itself supply a nonzero limiting slope at every interior blow-up point. These are separate hypotheses. Likewise a tangent cone of the form \(\mathbf C\times(\mathbf C^2/\Gamma)\) does not by itself prove that the complete bubble splits as \(\mathbf C\times V\).

## Consequence for the remaining metric route

For a genuine closed constant-type tube with a persistent boundary Kähler period, the integral theorem is stronger than the period-normalization route and should be used first. The period problem remains useful where a degeneration develops enhancement points or where one must identify the topology of a filling from a metric bubble.

The [finite integral restriction-profile proposition](adapted-ade-carrier.md#finite-integral-restriction-profile) makes the next target precise. With a fixed core and a persistent Kähler period on one fixed core or boundary two-cycle, finitely many marked integral restriction maps from the complementary domains imply bounded degree. This keeps the full source groups, their torsion, and the fixed boundary markings. It needs no bundle and no first-cohomology surjectivity: the nonzero real restriction and \(b_2=1\) force the preceding Mayer–Vietoris image to be torsion, preserving the primitive free generator.

The exact next geometric question is therefore whether arbitrary normalized rank-one degenerations have those finite integral restriction profiles. Extracting a transverse tangent cone is insufficient: one must control the full filling and the maps on integral cohomology. If a proposed argument instead uses roots on a product bubble, it must retain the actual projection, its nonzero limiting slope, and the chosen root on the same scale.
