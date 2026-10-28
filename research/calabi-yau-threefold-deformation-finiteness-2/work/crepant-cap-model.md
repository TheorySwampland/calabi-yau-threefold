# Resolution cap and primitive core class

Date: 2026-10-28. Status: new topological carrier deduction, awaiting independent review. It requires actual isolated resolution caps and a persistent nonzero core period. It does not extract those caps from Gromov–Hausdorff convergence.

## Result

For the primitive-degree argument, finiteness of crepant cap models is unnecessary once the complementary domains are actual proper Kähler resolution caps of isolated complex threefold germs. Their integral degree-two boundary restrictions are surjective. Mayer–Vietoris then makes the primitive divisor class restrict to a primitive class on the fixed core.

The germs, resolution models, and boundary identifications may all vary. No finite list of germs, finite first homology of the links, or bound on the action of attaching diffeomorphisms is required for the carrier theorem below. Projective analytic resolution maps are a sufficient special case of the proper Kähler hypothesis.

The independent fixed-germ model-count theorem is recorded in [projective crepant models](crepant-germ-finiteness.md). The full boundary-topology argument is developed in [crepant cap boundary](crepant-cap-boundary.md). Neither result identifies a metric tangent cone with an actual resolving morphism.

## Actual isolated resolution cap

Let \((U,p)\) be a normal isolated complex threefold germ. Choose a sufficiently small good representative in an ambient ball, with smooth link \(M\). Let

\[
f:Y\longrightarrow U
\]

be a proper Kähler resolution, isomorphic away from \(p\). Its cap is

\[
W=f^{-1}(U\cap\overline B_\epsilon),
\qquad \partial W\simeq M.
\tag{1}
\]

The radius is chosen within the isolated-germ conical neighborhood. In particular, \(W\) is a compact smooth oriented real six-manifold with boundary, it retracts onto the exceptional fiber, and its complement of the exceptional fiber retracts onto the link. These are statements about this actual resolution neighborhood, not about an arbitrary large truncation of an affine variety.

**Resolution restriction lemma.** In (1),

\[
H^2(W;\mathbf Z)\longrightarrow H^2(M;\mathbf Z)
\quad\text{is surjective.}
\tag{2}
\]

No rationality, klt, or crepancy assumption is needed for this lemma.

Here are the ingredients of the integral assertion; the detailed source and topology discussion is in the boundary note.

1. The local decomposition theorem gives surjectivity with real coefficients in degrees below the complex dimension. For an isolated threefold, the intersection-complex summand agrees with the truncation of the punctured-germ cohomology through degree two. Hence \(H^2(W;\mathbf R)\to H^2(M;\mathbf R)\) is onto. For projective algebraic resolutions this is the usual local decomposition/intersection-form statement. The proper Kähler analytic version follows from Saito's decomposition theorem for constant real Hodge modules, [arXiv:2204.09026v5, Theorem 1](https://arxiv.org/pdf/2204.09026v5), after embedding \(U\) in a smooth ball.
2. The group \(H_3(W;\mathbf Z)\) is free. Principalize the exceptional fiber by blowups of compact smooth curves and points. The resulting cap retracts onto a simple-normal-crossing union \(E\) of compact smooth complex surfaces. In the homology Mayer–Vietoris spectral sequence for \(E\), the only nonzero terms contributing to total degree three are the direct sum of the surface \(H_3\) groups and a kernel inside the direct sum of the double-curve \(H_2\) groups. Both are free. Triple intersections are points and supply no degree-three term or differential affecting these terms. Thus \(H_3(E;\mathbf Z)\) is free. The integral blowup formula makes \(H_3(W;\mathbf Z)\) a direct summand of this free group; a curve blowup only adds its free \(H_1\), and a point blowup adds nothing in degree three.
3. The exact sequence of the pair and integral Poincaré–Lefschetz duality give

\[
\operatorname{coker}\bigl[H^2(W;\mathbf Z)\to H^2(M;\mathbf Z)\bigr]
\hookrightarrow H^3(W,M;\mathbf Z)
\simeq H_3(W;\mathbf Z).
\tag{3}
\]

Real surjectivity makes the cokernel finite torsion; the target in (3) is free. The cokernel is therefore zero, proving (2).

This last step retains integral cohomology and torsion. Rational surjectivity alone would not justify primitivity of a restricted integral divisor.

## Primitive restriction theorem

Let \(X_i\) be smooth strict projective Calabi–Yau threefolds with \(b_2(X_i)=1\). Let \(H_i\) generate the positive numerical divisor lattice, and put

\[
d_i=H_i^3,\qquad [\omega_i]=d_i^{-1/3}c_1(H_i).
\tag{4}
\]

Suppose a fixed compact smooth oriented six-manifold \(K\) embeds as a collared core \(f_i:K\hookrightarrow X_i\), and every complementary component is an actual cap (1). The boundary of each cap is glued to the corresponding fixed component of \(M=\partial K\), with no restriction on the attaching diffeomorphism. Suppose a fixed integral cycle \(S\in H_2(K;\mathbf Z)\) satisfies

\[
\left|\int_S f_i^*\omega_i\right|\ge p_0>0.
\tag{5}
\]

**Theorem.** The free group \(H^2(K;\mathbf Z)/\mathrm{torsion}\) has rank one. If \(h\) is its primitive generator, then

\[
f_i^*c_1(H_i)=\pm h\pmod{\mathrm{torsion}},
\qquad
\boxed{d_i\le\left(\frac{|\langle h,S\rangle|}{p_0}\right)^3.}
\tag{6}
\]

**Proof.** Let \(W_i\) denote the disjoint union of the caps. By (2), its restriction homomorphism

\[
\rho_i:H^2(W_i;\mathbf Z)\longrightarrow H^2(M;\mathbf Z)
\]

is onto after every attaching identification. Given any \(a\in H^2(K;\mathbf Z)\), choose \(b\in H^2(W_i;\mathbf Z)\) with \(\rho_i(b)=a|_M\). Mayer–Vietoris lifts the matching pair \((a,b)\) to a class on \(X_i\). Thus

\[
H^2(X_i;\mathbf Z)\longrightarrow H^2(K;\mathbf Z)
\quad\text{is surjective.}
\tag{7}
\]

Its free source has rank one. Condition (5) makes its real target nonzero, so the target also has free rank one. A surjection of these free rank-one quotients sends a primitive generator to a primitive generator up to sign. Strictness identifies \(c_1(H_i)\) with the primitive generator of the free second-cohomology lattice of \(X_i\). This proves the first assertion in (6).

Torsion evaluates trivially on \(S\), so (4) and (5) yield

\[
p_0\le d_i^{-1/3}|\langle h,S\rangle|.
\]

This proves the displayed degree bound. ∎

The theorem bypasses the finite-profile proposition of [the adapted ADE carrier note](adapted-ade-carrier.md#finite-integral-restriction-profile) in this isolated-resolution setting: surjectivity gives a direct primitive restriction, which is stronger than reducing to finitely many possible kernels. No assertion about \(H^1(M)\) enters (7).

Smooth convergence of the normalized Kähler forms on the fixed core supplies (5) whenever the limiting core class evaluates nontrivially on some integral two-cycle. Mere pointwise nonvanishing of the individual periods, without a positive lower bound, is insufficient.

## Fixed crepant model and profile

For completeness, [the fixed-germ model theorem](crepant-germ-finiteness.md) proves that a fixed normal rational-Gorenstein algebraic or analytic germ admits only finitely many projective rationally factorial terminal crepant models up to isomorphism over that germ. Existence of such a model forces the unpaired target to be canonical. The proof constructs one small klt boundary with a general relatively ample part that makes every crepant model a weak log canonical model of the same pair, then applies BCHM or Fujino's projective-analytic model-finiteness theorem.

There is a more direct statement about the integral restriction diagram for smooth crepant models of one fixed germ. All discrepancy-zero divisorial valuations occur on every smooth crepant resolution, because a missing one would be exceptional with discrepancy zero over a smooth terminal source. Consequently two such models are isomorphic in codimension one over the target.

Their common isomorphism locus removes only compact analytic curves and points from the caps and contains the marked link. Cohomology with support in such a subset vanishes through degree three in a smooth real six-manifold, by integral Poincaré–Alexander duality. Hence removing it preserves integral \(H^2\). The common open set therefore identifies

\[
\bigl(H^2(W;\mathbf Z)\to H^2(M;\mathbf Z)\bigr)
\]

for all smooth crepant models, up to an isomorphism of the source and with the canonical target marking fixed. This does not require counting models. The direct carrier theorem above is stronger still for its purpose: it allows the germs to vary and arbitrary attaching diffeomorphisms.

The fixed-germ model count is not uniform over all germs, and it does not count proper nonprojective modifications. Neither limitation affects (6), provided each actual cap satisfies the proper Kähler resolution hypothesis.

## Why a complete affine resolution is insufficient

A complete smooth Ricci-flat space being a projective crepant resolution of an affine variety does not identify every large metric truncation with (1). The affine target may itself be smooth or have nontrivial topology away from its exceptional set.

For example, the smooth affine quadric

\[
Q=\{z_1^2+z_2^2+z_3^2+z_4^2=1\}\subset\mathbf C^4
\]

is a projective crepant resolution of itself by the identity map. Writing \(z=x+iy\) identifies it with \(T^*S^3\): the equations are \(x\cdot y=0\) and \(|x|^2=1+|y|^2\), and the cotangent coordinates are \((x/|x|,y)\). A large Euclidean truncation is a cotangent disk bundle. It has

\[
H^2(W;\mathbf Z)=0,\qquad
\partial W\simeq S^3\times S^2,
\qquad H^2(\partial W;\mathbf Z)\simeq\mathbf Z.
\]

Its restriction is not surjective. This is a smoothing cap, not the inverse image of a small isolated singularity neighborhood under a resolution. The example does not contradict the carrier theorem; it identifies the missing local-cap hypothesis when applying a global affine-resolution theorem.

## Extraction boundary

For caps lying inside the projective \(X_i\), an actual proper holomorphic resolution map from a neighborhood of a cap is already projective near that cap: combine the map with the restriction of a projective embedding of \(X_i\). The resulting proper immersion into \(U\times\mathbf P^N\) is a relative closed immersion. Thus projective-analytic decomposition is sufficient once the actual morphism is constructed.

The unresolved step is precisely that construction. A metric tangent cone, a normal analytic neighborhood of the limit, or a projective affine resolution describing a complete bubble does not automatically produce proper resolution maps on the original complementary domains with the required small-link collars. Nor does it by itself supply a nonzero limiting core period.

Once these geometric hypotheses hold, varying resolution models, changing isolated analytic germs, and arbitrary boundary reattachments do not cause primitive-degree escape: equation (6) supplies the bound directly.
