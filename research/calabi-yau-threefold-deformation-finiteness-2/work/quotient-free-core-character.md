# Free-action character budget for the actual core

Date: 2026-10-28. Status: an actual finite-kernel selector criterion, a Hodge-generated-part refinement, and bounded-source quotient sectors, awaiting independent review. The family conclusion uses the retained generic actual-conjugacy bridge under its stated quantifiers.

## The core and its finite actual kernel

Let \(Y\) be a smooth projective strict Calabi–Yau threefold in the residual non-elementary case

\[
 |\operatorname{Aut}(Y)|=\infty,
 \qquad C_0=\operatorname{Nef}(Y)\cap c_2(Y)^\perp,
 \qquad C_0\cap N^1(Y)_{\mathbb Q}=\{0\}.
\]

Write \(V=N^1(Y)_{\mathbb Q}\), \(\rho=\dim V\), and let \(L\), \(E\), and \(\mathbb F\) be the actual Lorentz core, its rational envelope, and the field commutant supplied by [the frozen field theorem](quotient-actual-core-geometry.md#the-character-kernel-has-a-simple-rational-envelope). Put

\[
 d=\dim_{\mathbb R}L,
 \qquad m=[\mathbb F:\mathbb Q]\ge2,
 \qquad \dim_{\mathbb Q}E=md.
 \tag{1}
\]

This structure applies both to the cubic-zero branch and to the exceptional mixed-cubic branch. Total reality of \(\mathbb F\) is not needed below; its distinguished real embedding realizes the core.

Every finite subgroup \(G\le\operatorname{Aut}(Y)\) acts \(\mathbb F\)-linearly on \(E\), and

\[
 \dim_{\mathbb Q}E^G=m\dim_{\mathbb R}L^G.
 \tag{2}
\]

No normality condition on \(G\) is required.

Let

\[
 N_L=\ker\bigl(\operatorname{Aut}(Y)\longrightarrow\operatorname{PGL}(L)\bigr).
 \tag{3}
\]

This is a finite **actual** normal subgroup. The frozen hyperbolic/core argument gives this directly: an infinite-order element has two distinct Perron eigenvalues on \(L\), so cannot act there by a scalar; the remaining numerical torsion kernel and the polarized numerical kernel are finite. This is the same finite-kernel mechanism as in [the Lorentz-action note](quotient-irrational-cone.md#translation-length-and-finite-kernel), applied to the minimal core. It does not use an arithmetic tensor stabilizer.

## A moved-dimension criterion

For a nontrivial finite group \(G\), let \(\mu_{\mathbb R}(G)\) be the least dimension of a nontrivial real representation, where the representation need not be faithful. Thus \(\mu_{\mathbb R}(G)\ge1\). If \(G\) has no quotient of order two, then \(\mu_{\mathbb R}(G)\ge2\), because a nontrivial real one-dimensional finite representation has image \(\{1,-1\}\).

**Theorem 1.** Put

\[
 \delta_G=\dim V-\dim V^G.
\]

If

\[
 \delta_G<m\mu_{\mathbb R}(G),
 \tag{4}
\]

then \(G\subset N_L\). In particular all finite subgroups satisfying (4) belong to one finite group, giving finitely many actual subgroups and a common invariant ample selector on the fixed source.

**Proof.** Complete reducibility for the finite group and (2) give

\[
 \delta_G\ge
 \operatorname{codim}_E E^G
 =m\operatorname{codim}_L L^G.
 \tag{5}
\]

If the action on \(L\) is nontrivial, its complement to the fixed space is a nontrivial real representation of dimension at least \(\mu_{\mathbb R}(G)\). Equation (5) contradicts (4). Thus \(G\) acts trivially on \(L\), proving the containment in (3).

For an ample line bundle \(A\), the line bundle

\[
 A_* =\bigotimes_{g\in N_L}g^*A
 \tag{6}
\]

is ample with its canonical permutation linearization. It is simultaneously linearized for every subgroup under consideration. For a free subgroup it descends to an ample quotient line bundle, with cube \(A_*^3/|G|\). This is a fixed-source bound for actual selectors. \(\square\)

Two convenient versions are

\[
 \delta_G<m\quad\Longrightarrow\quad G\subset N_L,
 \tag{7}
\]

and, when \(G\) has no index-two quotient,

\[
 \delta_G<2m\quad\Longrightarrow\quad G\subset N_L.
 \tag{8}
\]

Odd-order groups satisfy the hypothesis of (8). These statements assert containment in one finite actual kernel, not merely injectivity of a group image into finite middle cohomology.

## Freeness measures the budget through deformation characters

Now let \(G\) act freely, put \(n=|G|\), and write

\[
 b=h^{2,1}(Y),\qquad
 b_G=h^{2,1}(Y/G),\qquad
 e=\rho-b=\tfrac12\chi_{\mathrm{top}}(Y).
\]

We use the retained holomorphic-Lefschetz identity without rederiving it:

\[
 [H^{1,1}(Y)]-[H^{1,2}(Y)]
 =\frac en[\mathbb C[G]].
 \tag{9}
\]

The exact input, including top-form invariance and integrality of \(e/n\), is [the regular-representation calculation](finite-action-period-kernel.md#regular-representation-correction), sourced there to the fixed-point-free Atiyah–Bott formula. Taking invariant dimensions in (9) gives

\[
 \boxed{\delta_G
 =\rho-h^{1,1}(Y/G)
 =b-b_G+e\left(1-\frac1n\right).}
 \tag{10}
\]

Consequently the Hodge-character condition

\[
 b-b_G+e\left(1-\frac1n\right)
 <m\mu_{\mathbb R}(G)
 \tag{11}
\]

forces the free action into \(N_L\). The middle-cohomology action and covering degree determine the left side. In this restricted range they therefore supply enough information to force an actual finite-kernel selector, although middle-cohomology data alone do not classify arbitrary lifts.

For a free group acting trivially on \(H^3(Y)\), one has \(b_G=b\). Thus positive Euler defect satisfying

\[
 0<e\le m
 \tag{12}
\]

puts every such free group in \(N_L\), since \(e(1-1/n)<m\). If the group has no index-two quotient, \(0<e\le2m\) suffices. This extends the already retained zero-Euler kernel sector to a positive-Euler sector controlled by the core field. For an arbitrary free group, controlling only its \(H^3\)-kernel does not give this conclusion for the whole group; that weaker assertion is not substituted for (11).

## The Hodge substructure generated by the volume form

Let \(T\subset H^3(Y,\mathbb Q)\) be the smallest rational Hodge substructure whose complexification contains \(H^{3,0}(Y)\). Polarization gives

\[
 H^3(Y,\mathbb Q)=T\mathbin{\perp}W,
 \qquad W_{\mathbb C}=W^{2,1}\oplus W^{1,2}.
\]

Put

\[
 w=\dim_{\mathbb C}W^{1,2}.
 \tag{13}
\]

**Lemma 2.** Every finite free action fixes \(T\) pointwise. Its deformation representation therefore satisfies \(b-b_G\le w\).

**Proof.** Every nonidentity element is fixed-point-free and preserves the holomorphic volume form by the retained \(\mathcal O_Y\)-Lefschetz argument. Its fixed space in \(H^3(Y,\mathbb Q)\) is a rational Hodge substructure containing \(H^{3,0}(Y)\). Minimality places \(T\) in that fixed space. This holds for every group element. Thus the moving part of \(H^{1,2}\) is confined to \(W^{1,2}\), proving the dimension bound. \(\square\)

Combining (10) and Lemma 2 gives the action-independent upper bound

\[
 \delta_G\le w+e\left(1-\frac1n\right).
 \tag{14}
\]

Whenever the right side is less than \(m\mu_{\mathbb R}(G)\), Theorem 1 applies. In particular:

* If \(e>0\) and \(w+e\le m\), **every finite free subgroup** lies in the same finite actual kernel \(N_L\).
* If \(e\le0\) and \(w<m\), the same conclusion holds.
* For free groups with no index-two quotient, replace \(m\) in these sufficient bounds by \(2m\).

The strict inequality in the first item follows from \(n>1\), even when \(w+e=m\). The identity group needs no separate restriction.

If \(H^3(Y,\mathbb Q)\) is simple, then \(w=0\). A negative Euler defect makes (10) negative for any nontrivial free group, so none exists. Zero defect gives \(\delta_G=0\), the retained numerical-triviality sector. For \(0<e\le m\), the new conclusion is containment of **all** finite free groups in \(N_L\), rather than only a bound on their order or on their image in \(H^3\).

## Quotient sectors for a bounded source collection

**Corollary 3.** Let \(\mathcal B\) be an algebraically bounded collection of smooth projective strict Calabi–Yau threefolds, with no source-rank restriction. Each of the following collections of finite free quotients meets finitely many of the problem's exact smooth-projective deformation classes:

1. Quotients with \(\rho(Y)-\rho(Y/G)\le1\).
2. Quotients with \(\rho(Y)-\rho(Y/G)\le3\), where \(G\) has no quotient of order two; in particular this includes odd-order groups.

The retained deformation-nef-spectrum and Martinelli–Schreieder–Tasin upgrade makes these collections algebraically bounded, with its recorded evidence status.

**Proof.** Use the [retained generic actual-conjugacy bridge](quotient-irrational-action.md#a-generic-actual-conjugacy-bridge), with finitely many abstract groups from the already retained order bound. Work on its genuine actual-action neighborhoods over the finite \(H^3\)-action strata. The rank drop \(\delta_G\) is locally constant on each connected action neighborhood, since the \(G\)-action is on a fixed-rank integral cohomology local system. The abstract condition on index-two quotients is constant as well.

Consider the common geometric generic source of a relevant stratum. The finite-automorphism, rational-null, and elementary residual branches are handled by the frozen bridge and its stated inputs. In the non-elementary rational-point-free branch, the field theorem gives \(m\ge2\). Thus \(\delta_G\le1<m\) in the first sector, and \(\delta_G\le3<2m\) in the second. Theorem 1 puts every selected generic free action in the finite actual group \(N_L\). There are consequently finitely many actual generic conjugacy types. The retained spreading/deformation bridge proves the direct exact-class assertion, and its separate boundedness upgrade gives the final statement. \(\square\)

These are complementary to the retained low-quotient-rank sector: they allow arbitrarily large quotient Picard number, provided the action moves sufficiently few source divisor directions.

## Family quantifier for the Hodge gap

The stronger inequalities using \(m\) and \(w\) give a conditional family criterion, with an essential quantifier. They must hold on the **common geometric generic source of every relevant genuine actual-action/\(H^3\)-action stratum**, for its selected generic free groups. Under that hypothesis the same bridge applies.

Simplicity of \(H^3\) at the generic point of one larger bounding family is insufficient: special Hodge loci may carry free actions absent from that generic fiber. No constructibility of \(m\), global extension of a special automorphism, or arbitrary transport of its \(H^2\)-action is asserted. The universal rank-drop sectors in Corollary 3 avoid those issues because their defining condition persists on each actual connected action neighborhood and only the universal residual inequality \(m\ge2\) is used.

Outside the budget (11) or (14), the character identity remains a restriction on representations. It does not control finite-subgroup positions or supply a bounded polarization. No claim of general finite free-action conjugacy is made in that remaining range.
