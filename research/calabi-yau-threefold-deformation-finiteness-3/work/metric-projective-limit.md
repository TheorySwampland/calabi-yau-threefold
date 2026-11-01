# Projective metric limit and primitive degree

Date: 2026-11-01. Status: new conditional theorem with proof, awaiting independent review. No general projective realization or uniform diameter selection is established.

## Result

The projective-limit branch of the inherited rank-one metric argument does not need an isolated singular set. An actual projective analytic realization of a normalized noncollapsed metric limit supplies a bounded integral two-class on the approximating threefolds. Its mixed Kähler period is positive and uniformly bounded, so the primitive degrees are bounded.

The integral class is pulled back by a smooth map to projective space. The map need not be holomorphic on an approximating threefold. Holomorphicity is used on the regular part of the limit, where it gives positivity; a uniform derivative bound controls the possibly negative contribution near the singular set.

This replaces the need for a compact complex surface avoiding the singular curve in [the inherited metric selector](../../calabi-yau-threefold-deformation-finiteness-2/work/metric-selector.md#projective-isolated-limit). It also avoids a local smoothing identification, a bounded primitive for the limiting Kähler form, and transverse-link capping. The [inherited isolated-end theorem](../../calabi-yau-threefold-deformation-finiteness-2/work/metric-isolated-end-exactness.md) remains a separate sufficient criterion when no projective realization is supplied.

## Setting

Let \(X_i\) belong to the [specified class](../input/56-calabi-yau-threefold-deformation-finiteness.md), with \(\rho(X_i)=1\). Write \(H_i\) for the primitive positive numerical divisor class, \(d_i=H_i^3\), and take the Ricci-flat Kähler metric with

\[
[\omega_i]=d_i^{-1/3}c_1(H_i),
\qquad \int_{X_i}\omega_i^3=1,
\qquad \operatorname{Vol}_{g_i}(X_i)=1/6.
\tag{1}
\]

Assume \(\operatorname{diam}(X_i,g_i)\le D\), and pass to a compact noncollapsed measured Gromov–Hausdorff limit \(Z\). Let \(S\) be its metric singular set and \(U=Z\setminus S\). On compact subsets of \(U\), choose the smooth convergence embeddings so that the metrics and complex structures converge to \((g_\infty,J_\infty)\). Denote the limiting Kähler form by \(\omega_\infty\).

Noncollapse follows from the fixed total volume, the diameter bound, and Bishop–Gromov comparison. The regularity and volume-convergence facts used below are the standard noncollapsed Einstein-limit package. In particular, [Cheeger–Naber, *Regularity of Einstein manifolds and the codimension 4 conjecture*, Annals of Mathematics 182 (2015), Theorem 1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v182-n3-p05-p.pdf#page=3), gives

\[
\dim_{\mathrm H}S\le2.
\tag{2}
\]

The proof below uses only that \(S\) has zero \(2\)-capacity, has zero limiting volume, and that the stated smooth Kähler convergence holds on \(U\). Thus those conditions can instead be supplied directly.

## The integral map criterion

**Theorem 1.** In the setting above, suppose there is a continuous map

\[
F:Z\longrightarrow\mathbf P^N
\tag{3}
\]

whose restriction to \(U\) is holomorphic and has nonzero differential at some point of \(U\). Then the sequence \(d_i\) is bounded.

**Corollary 2.** The conclusion holds if \(Z\) is homeomorphic to a normal projective complex threefold \(Y\), with the homeomorphism identifying the complex structure on \(U\) with that on an open subset of \(Y^{\mathrm{reg}}\). There is no condition that the metric or algebraic singular set be finite.

For the corollary, compose the homeomorphism with any projective embedding \(Y\hookrightarrow\mathbf P^N\). The embedding, its dimension, and the constants obtained below may depend on this one limit. They need not be uniform over all possible limits.

Theorem 1 is proved in the next three sections. Normalize the Fubini–Study form \(\Omega\) so that \([\Omega]=c_1(\mathcal O_{\mathbf P^N}(1))\).

## Bounded holomorphic functions become Lipschitz

First, (2) and the local volume upper estimate \(\mu(B(x,r))\le Cr^6\) give zero \(2\)-capacity. On a relatively compact neighborhood, cover the part of \(S\) under consideration by finitely many balls with arbitrarily small radii and arbitrarily small \(\sum_jr_j^4\). A Lipschitz cutoff supported in the doubled union, equal to one near that part of \(S\), has Dirichlet energy at most

\[
C\sum_j r_j^{-2}\mu(B(x_j,2r_j))
\le C'\sum_jr_j^4.
\tag{4}
\]

One may take the maximum of the individual cutoffs: its squared weak gradient is bounded almost everywhere by the sum of their squared weak gradients. The supports can be chosen to shrink to \(S\). Hence there are cutoffs \(\chi_j\), vanishing near \(S\), tending to one off \(S\), with \(0\le\chi_j\le1\) and \(\int|d\chi_j|^2\to0\) locally.

**Lemma 3.** A bounded real harmonic function on \(V\setminus S\), for an open \(V\subset Z\), extends weakly harmonically across \(S\). It is locally Lipschitz on \(V\).

**Proof.** Let \(|u|\le M\), and take a fixed compactly supported Lipschitz cutoff \(\psi\) in \(V\). Testing the harmonic equation away from \(S\) with \(u\psi^2\chi_j^2\) gives the Caccioppoli estimate

\[
\int\psi^2\chi_j^2|du|^2
\le C M^2\int |d(\psi\chi_j)|^2
\le C'M^2\left(\int|d\psi|^2+\int|d\chi_j|^2\right).
\tag{5}
\]

Thus \(du\) has finite local \(L^2\) norm on \(V\setminus S\). On a smaller compact set, \(\chi_j u\) converges to the bounded extension of \(u\) in \(W^{1,2}\): the term \(u\,d\chi_j\) tends to zero in \(L^2\), and \((1-\chi_j)du\) does so by dominated convergence. This also identifies its weak differential with \(du\) away from \(S\).

For a compactly supported Lipschitz test function \(\varphi\), use \(\varphi\chi_j\) in the harmonic equation. The error satisfies

\[
\left|\int\varphi\langle du,d\chi_j\rangle\right|
\le \|\varphi\|_\infty\|du\|_{L^2(\operatorname{supp}\varphi)}
\|d\chi_j\|_{L^2}\longrightarrow0.
\tag{6}
\]

Passing to the limit gives \(\int\langle du,d\varphi\rangle=0\) on \(V\). The local gradient estimate of [Honda, *Elliptic PDEs on compact Ricci limit spaces and applications*, arXiv:1410.3296v5, Corollary 1.3 and equation (1.4)](https://arxiv.org/pdf/1410.3296v5#page=4), applies to this weak harmonic function. Add a constant on a smaller ball to make it positive, and obtain local Lipschitz regularity. ∎

Apply the lemma to the real and imaginary parts of the affine coordinate functions of (3). Around any point of \(Z\), continuity of \(F\) puts a smaller neighborhood in one affine projective chart with bounded coordinate functions. They are harmonic on \(U\), because they are holomorphic there and \(g_\infty\) is Kähler. The lemma makes them Lipschitz across \(S\). Their continuous representatives agree with the original coordinates, since they agree on the dense regular locus.

It follows that \(F\) is locally Lipschitz everywhere on \(Z\). Compactness, a finite neighborhood cover, and the bounded diameter of the target make it globally Lipschitz. More explicitly, sufficiently close pairs lie in one member of a finite Lipschitz cover; pairs farther apart are controlled by the target diameter divided by a Lebesgue number of that cover. Write \(L<\infty\) for a global Lipschitz constant.

Only ordinary harmonic functions were extended in this argument. No Kähler potential, exactness of \(\omega_\infty\), or holomorphic function on a tangent cone is substituted for a function on the actual neighborhood.

## Transfer to a smooth approximant

**Lemma 4.** Let \(F:Z\to\mathbf P^N\) be Lipschitz and smooth on \(U\). There is a constant \(L_0<\infty\), independent of a chosen compact regular core, with the following property. For every compact smooth domain \(K\Subset U\), there are, for all sufficiently large \(i\), smooth maps

\[
F_i:X_i\longrightarrow\mathbf P^N,
\qquad \|dF_i\|_{L^\infty}\le L_0,
\tag{7}
\]

which equal the transported map \(F\) on the convergence image of \(K\).

**Proof.** Embed \(\mathbf P^N\) smoothly in a Euclidean space \(\mathbf R^M\), and fix a smooth nearest-point projection from a tubular neighborhood back to \(\mathbf P^N\). Realize the GH convergence in a common metric space with Hausdorff distances tending to zero. Each Euclidean coordinate of \(F\) admits a McShane Lipschitz extension from \(Z\) to that space. Restriction to \(X_i\) gives a uniformly Lipschitz Euclidean map, uniformly close to \(F(Z)\).

Smooth these finitely many scalar functions on \(X_i\), with arbitrarily small uniform error and a derivative bound depending only on their Lipschitz constants and \(M\). This elementary smoothing can be done in charts where the metric differs from a Euclidean metric by a fixed factor, followed by a partition of unity: choose the local approximation errors small enough to bound the sum of the terms containing derivatives of the partition. The number and scale of the charts may vary with \(i\), but the derivative bound need not. Projection to the tubular target neighborhood gives smooth maps \(\widetilde F_i\) with a uniform derivative bound and uniform convergence to \(F\) in the GH sense.

Choose \(K\Subset K'\Subset U\) and a smooth cutoff equal to one near \(K\), supported in \(K'\). On the convergence image of \(K'\), the transported \(F\) is smooth, its derivative is bounded uniformly by a constant depending only on \(L\) and the fixed target embedding, and its uniform distance from \(\widetilde F_i\) tends to zero. Interpolate their Euclidean embeddings with the transported cutoff, then project back to \(\mathbf P^N\).

The derivative of the interpolation contains the derivative of the cutoff multiplied by the uniform difference of the two maps. For this fixed core that term tends to zero. All other derivative terms have bounds depending only on \(L\) and the target. By enlarging one fixed bound by one, (7) therefore holds independently of the core, although the threshold for \(i\) may depend on the core. The interpolated map is exactly the transported \(F\) near \(K\). ∎

Neither (7) nor its construction asserts a holomorphic map on \(X_i\). Define the smooth closed form

\[
\alpha_i=F_i^*\Omega.
\tag{8}
\]

Its de Rham class is integral. There is a constant \(C_0\), independent of the chosen core and of sufficiently large \(i\), such that

\[
|\alpha_i\wedge\omega_i^2|\le C_0\,dV_{g_i}.
\tag{9}
\]

This follows from (7), boundedness of the fixed target form, and the fixed pointwise norm of a Kähler form in its own metric.

## Positive integral period

Because \(F|_U\) is holomorphic and has nonzero differential somewhere,

\[
F^*\Omega\wedge\omega_\infty^2\ge0
\tag{10}
\]

on \(U\), and it is positive on some regular open ball. Choose a compact smooth ball \(B\Subset U\) with

\[
a=\int_B F^*\Omega\wedge\omega_\infty^2>0.
\tag{11}
\]

Since \(S\) has zero volume, choose a compact smooth domain \(K\Subset U\), containing \(B\), such that

\[
\mu(Z\setminus K)<\frac{a}{8C_0}.
\tag{12}
\]

Use Lemma 4 for this core. On its image in \(X_i\), smooth Kähler convergence and exact equality with the transported map give

\[
\int_{K_i}\alpha_i\wedge\omega_i^2
\longrightarrow\int_KF^*\Omega\wedge\omega_\infty^2\ge a.
\tag{13}
\]

The total volumes are fixed, and smooth convergence on \(K\), together with the limiting total volume, gives

\[
\operatorname{Vol}(X_i\setminus K_i)
\longrightarrow\mu(Z\setminus K).
\tag{14}
\]

The complement may contribute with either sign. Equations (9), (12), and (14) bound its absolute contribution by less than \(a/4\) for large \(i\). Consequently

\[
0<\frac a4\le
I_i:=\int_{X_i}\alpha_i\wedge\omega_i^2
\le\frac{C_0}{6}.
\tag{15}
\]

The exponential sequence and \(H^1(X_i,\mathcal O)=H^2(X_i,\mathcal O)=0\) identify \(\operatorname{Pic}(X_i)\) with \(H^2(X_i,\mathbf Z)\). Since the Picard number is one, the free part is generated by \(c_1(H_i)\). Thus

\[
[\alpha_i]=m_i c_1(H_i)+\text{torsion},
\qquad m_i\in\mathbf Z,
\qquad I_i=m_i d_i^{1/3}.
\tag{16}
\]

Equation (15) forces \(m_i\ge1\), and hence

\[
d_i\le(C_0/6)^3
\tag{17}
\]

for all sufficiently large \(i\). The finitely many earlier terms can be absorbed in the bound. This proves Theorem 1 and Corollary 2. ∎

The integral lattice is used only on the smooth \(X_i\). No integral normalization of \(\omega_\infty\), extension of a polarization through an algebraic family, or comparison of local class groups is required.

## Consequence for a class selector

Suppose a collection of rank-one deformation classes admits representatives satisfying a common normalized diameter bound, and every sequence of these representatives has a subsequence whose compact metric limit has the projective analytic realization of Corollary 2. Then their primitive degrees are uniformly bounded: otherwise take a sequence with \(d_i\to\infty\), obtain one such limit, and apply the corollary. Its constants may depend on that limit because a single limiting subsequence already yields the contradiction.

This removes the finite-singular-set condition from the inherited projective-limit criterion. It does not construct the projective analytic realization, and it does not produce a uniformly bounded diameter on one representative of every deformation class. Those remain the two global geometric inputs for this route. The unrestricted problem also includes arbitrary Picard number; the integer-ray argument (16) is specifically rank one.

## Boundary of a local capping argument

For comparison, a transverse ADE link \(L=S^3/\Gamma\) in an approximating neighborhood \(W_i\) bounds an integral four-chain exactly when its image in \(H_3(W_i,\mathbf Z)\) is zero. A multiple bounds exactly when that image is torsion. The group \(H_3(L,\mathbf Z)=\mathbf Z\) is not the finite torsion group occurring in \(H_1(L,\mathbf Z)\), so a bound on \(|\Gamma|\) alone does not supply a cap or a bound for its multiplicity.

Actual transferable axial coordinates can supply caps through slicing, but Theorem 1 does not need that local package. The projective map transfers a global integral class directly, while the small volume of the omitted region controls its period.

## Source boundary

The primitive normalization and the inherited four-period formula come from the preceding unit's [metric selector](../../calabi-yau-threefold-deformation-finiteness-2/work/metric-selector.md), used as a starting point. The additional primary inputs are precisely Cheeger–Naber's singular-dimension estimate and Honda's local harmonic gradient estimate, cited where applied. Capacity removability, Lipschitz map transfer, positivity with a small-volume error, and the resulting integral-class selection are the new deductions proved here. They have not undergone a separate independent audit.
