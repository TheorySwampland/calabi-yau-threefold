# Harmonic map transfer and a differentiated type error

Date: 2026-11-01. Status: new construction from primary scalar estimates, awaiting independent review. The resulting stronger source estimate does not by itself prove a global curvature correction or deformation finiteness.

## Result

The projective-valued maps in the [integral metric construction](metric-projective-limit.md) can be chosen with controlled second derivatives. Local harmonic lifts of the limiting holomorphic coordinates can be glued as smooth maps while preserving the actual integral homotopy class. The resulting antiholomorphic error tends to zero with one derivative in every \(L^p\) below the codimension-four threshold.

**Theorem 1.** Let \((X_i,g_i,J_i)\) be smooth projective members of the [specified class](../input/56-calabi-yau-threefold-deformation-finiteness.md), with arbitrary Picard number, Ricci-flat Kähler metrics, \(\int_{X_i}\omega_i^3=1\), and uniformly bounded diameter. Let \(Z\) be a compact noncollapsed GH limit, with smooth Kähler convergence on its metric regular locus \(U\). Suppose

\[
F:Z\longrightarrow\mathbf P^N
\]

is continuous and holomorphic on \(U\). After passing to a subsequence, there are smooth maps \(F_i:X_i\to\mathbf P^N\) with

\[
\|dF_i\|_\infty\le C,
\qquad
\|\nabla dF_i\|_{L^q}\le C_q\quad(1\le q<4),
\tag{1}
\]

such that, for \(\alpha_i=F_i^*\Omega\) and \([\Omega]=c_1(\mathcal O(1))\),

\[
\|\bar\partial F_i\|_{W^{1,p}}\longrightarrow0,
\qquad
\|\alpha_i^{0,2}\|_{W^{1,p}}\longrightarrow0
\quad(1\le p<4).
\tag{2}
\]

Here the covariant derivatives use the domain and fixed target Kähler connections. The maps converge uniformly to \(F\) in the GH sense, converge in \(C^1\) on compact regular regions, and converge there with two derivatives in \(L^p\), \(p<4\). They are homotopic, for all sufficiently large \(i\), to the earlier uniformly approximating maps. Consequently they define the same integral line-bundle classes, rather than merely nearby real classes.

No holomorphicity of a harmonic approximant is assumed. The local scalar estimates and the global map gluing are proved below; the final section identifies the remaining curvature compatibility problem.

## Scalar input

The source statements needed for the construction are the following.

* [Honda, *Elliptic PDEs on compact Ricci limit spaces and applications*, arXiv:1410.3296v5, Corollary 1.3](https://arxiv.org/pdf/1410.3296v5#page=4) supplies harmonic approximants of a harmonic limit function on every smaller metric ball, uniformly in the GH sense after a subsequence. The theorem is used for real and imaginary parts separately; no regularity assumption on a chosen Dirichlet boundary is inserted.
* [Cheeger–Naber, *Regularity of Einstein manifolds and the codimension 4 conjecture*, Theorem 7.20, printed p. 1145](https://annals.math.princeton.edu/wp-content/uploads/annals-v182-n3-p05-p.pdf#page=53) bounds the Hessian in \(L^q(B_1)\), \(q<4\), from \(|\operatorname{Ric}|\le n-1\), a lower unit-ball volume, and bounds for \(|u|\) and \(|\Delta u|\) on \(B_2\). Its statement does not require the function to be harmonic. Rescaling and multiplying the function gives the form used on fixed-radius balls below.
* [Mondino–Naber, *Structure theory of metric-measure spaces with lower Ricci curvature bounds I*, Lemma 3.1](https://cvgmt.sns.it/media/doc/paper/2420/RectifiabilityFinal.pdf#page=13) gives cutoffs equal to one on \(B_r\), supported in \(B_{2r}\), with controlled \(r|d\psi|+r^2|\Delta\psi|\). On the smooth approximating manifolds, their heat-regularization construction followed by a smooth scalar truncation gives smooth cutoffs with these bounds.

The normalized volume and diameter bound give uniform noncollapse on every fixed radius. All radii and all target charts below are chosen on the one compact limit; the constants may depend on that limit and its map. There is no asserted universal chart radius across all possible limits.

## Harmonic coordinate lift

The established capacity argument in [metric-projective-limit.md](metric-projective-limit.md#bounded-holomorphic-functions-become-lipschitz) makes the affine coordinates of \(F\) bounded weak harmonic functions on sufficiently small limit neighborhoods. Their real and imaginary parts extend across the metric singular set; that set has zero volume and zero \(2\)-capacity.

Choose finitely many points \(z_a\) and fixed radii \(r_a>0\) such that the balls \(B(z_a,r_a)\) cover \(Z\), while \(F(B(z_a,8r_a))\) lies in a relatively compact part of one affine chart of \(\mathbf P^N\). Denote its holomorphic coordinates by \(h_a\). Shrinking the radii also ensures that these balls are proper neighborhoods when Honda's local statement requires this. Choose \(z_{a,i}\to z_a\).

Honda's theorem, applied to the finitely many coordinate functions and then to one common subsequence, supplies complex-valued harmonic lifts

\[
h_{a,i}:B(z_{a,i},6r_a)\longrightarrow\mathbf C^N
\]

converging uniformly to \(h_a\) on the corresponding smaller balls. The values are uniformly bounded. Interior harmonic gradient estimates give a uniform bound for \(|dh_{a,i}|\) on \(B(z_{a,i},5r_a)\). Cheeger–Naber's scalar theorem gives

\[
\|\nabla dh_{a,i}\|_{L^q(B(z_{a,i},4r_a))}\le C_{a,q},
\qquad q<4.
\tag{3}
\]

On each compact subset of \(U\) in the chart, the metrics converge smoothly and the functions solve the scalar harmonic equation. Interior elliptic estimates and uniform convergence therefore give smooth convergence to \(h_a\) there. Since \(h_a\) is holomorphic and \(J_i\) converges smoothly, the antiholomorphic derivatives and their covariant derivatives tend to zero on every such compact subset.

For \(p<q<4\), the omitted-region estimate is

\[
\|\nabla\bar\partial h_{a,i}\|_{L^p(E_i)}
\le C\,\operatorname{Vol}(E_i)^{1/p-1/q}.
\tag{4}
\]

Here \(E_i\) is the complement of a large compact regular core in the smaller ball. The constant follows from (3) and parallelness of the complex structures. Regular cores exhaust the limit volume. First making the core large and then taking \(i\) large proves

\[
\|\bar\partial h_{a,i}\|_{W^{1,p}(B(z_{a,i},3r_a))}\longrightarrow0
\qquad(p<4).
\tag{5}
\]

The same argument applies to the coordinate-overlap defects. If \(\tau_{ab}\) is a projective affine-coordinate transition on the relevant compact target region, then

\[
h_{b,i}-\tau_{ab}(h_{a,i})\longrightarrow0
\quad\text{in }W^{2,p}\text{ on overlap regions},\qquad p<4.
\tag{6}
\]

One restricts to smaller overlaps whose limiting images lie inside the domain of \(\tau_{ab}\). Uniform value convergence supplies this target-domain control. The chain rule, bounded first derivatives, and (3) bound the second derivatives in some \(L^q\) with \(p<q<4\); regular convergence and the small-volume estimate then prove (6).

## Partition with controlled second derivative

Choose smooth cutoffs \(\psi_{a,i}\), equal to one on \(B(z_{a,i},r_a)\) and supported in \(B(z_{a,i},2r_a)\), with the gradient and Laplacian bounds from Mondino–Naber. The inner balls cover \(X_i\) for all sufficiently large \(i\). Thus

\[
S_i=\sum_a\psi_{a,i}\ge1,
\qquad \rho_{a,i}=\psi_{a,i}/S_i
\tag{7}
\]

is a smooth partition of unity subordinate to the harmonic-lift domains. The finite number of functions and the fixed positive radii give uniform value, gradient, and Laplacian bounds for every \(\rho_{a,i}\), by the chain rule. Applying the scalar Hessian theorem on a finite collection of fixed-radius balls yields

\[
\|d\rho_{a,i}\|_\infty\le C,
\qquad
\|\nabla d\rho_{a,i}\|_{L^q}\le C_q\quad(q<4).
\tag{8}
\]

The partition need not converge smoothly to a prescribed partition on the limit. The cancellation \(\sum_a\rho_{a,i}=1\) is sufficient for the map gluing.

## Global map and its integral class

Let \(G_{a,i}\) be the projective-valued map obtained by applying the inverse affine chart to \(h_{a,i}\). On their respective domains these maps converge uniformly to the same \(F\). Choose a smooth embedding

\[
e:\mathbf P^N\hookrightarrow\mathbf R^M
\]

and a smooth tubular projection \(P\) back to \(e(\mathbf P^N)\). On all of \(X_i\), set

\[
V_i=\sum_a\rho_{a,i}\,e(G_{a,i}),
\qquad F_i=e^{-1}\circ P\circ V_i.
\tag{9}
\]

Products in (9) are extended by zero off the support of their partition function. Uniform convergence of every participating local map to the same limiting value puts \(V_i\) in the fixed tubular neighborhood for large \(i\). Thus (9) is globally well-defined and smooth.

The first derivative is uniformly bounded by the coordinate and partition bounds. For the second derivative the only terms are fixed smooth compositions of second derivatives of \(h_{a,i}\), second derivatives of \(\rho_{a,i}\), and products of bounded first derivatives. Equations (3) and (8) prove (1).

For clarity, convergence on a regular compact core does not require convergence of the partitions. In a local target-coordinate comparison, write the sum in (9) as the transported common map plus

\[
\sum_a\rho_{a,i}
\bigl(e(G_{a,i})-e(F)\bigr).
\tag{10}
\]

The differences and their first derivatives tend uniformly to zero there. In the second derivative of (10), the Hessian of a partition is multiplied by a difference tending uniformly to zero; its \(L^q\) norm is bounded by (8). The remaining terms tend to zero by smooth convergence of the harmonic lifts and the uniform gradient bounds. This proves regular \(C^1\) and \(W^{2,p}\) convergence of \(F_i\) to \(F\). Composition with the fixed projection does not change the conclusion.

The maps \(F_i\) are uniformly close to any earlier smooth approximants \(\widehat F_i\) converging uniformly to the same \(F\) in the GH sense. For large \(i\), their pointwise distance is below the injectivity radius of the fixed compact target. The short-geodesic homotopy therefore gives

\[
F_i^*\mathcal O(1)\simeq\widehat F_i^*\mathcal O(1)
\quad\text{as topological complex line bundles}.
\tag{11}
\]

Thus the construction preserves the integral class already selected. It does not rely on an approximation of a real cohomology class by unrelated integral classes.

## Differentiated antiholomorphic error

On regular compact subsets, the preceding convergence and the holomorphicity of \(F\) give \(\bar\partial F_i\to0\) with one derivative in \(L^p\). Globally, \(dF_i\) is bounded and \(\nabla dF_i\) is uniformly bounded in every \(L^q\), \(q<4\). The same core-and-small-volume argument as (4) proves the first assertion of (2).

The pullback form \(\alpha_i=F_i^*\Omega\) is closed, integral in cohomology, and uniformly bounded. Its \((0,2)\) part vanishes when \(F_i\) is holomorphic. Pointwise, in the fixed target metric,

\[
|\alpha_i^{0,2}|\le C|dF_i|\,|\bar\partial F_i|,
\]

\[
|\nabla\alpha_i^{0,2}|
\le C\left(
|dF_i|\,|\nabla\bar\partial F_i|
+|\nabla dF_i|\,|\bar\partial F_i|
+|dF_i|^2|\bar\partial F_i|
\right).
\tag{12}
\]

The last term allows for a fixed target-coordinate description; with invariant Kähler connections it can be absorbed into the other controlled terms. For the middle product choose \(p<q<4\) and \(s<\infty\) with \(1/p=1/q+1/s\). The first part of (2), together with the uniform first-derivative bound and the small-volume argument, gives \(\|\bar\partial F_i\|_{L^s}\to0\) for every finite \(s\). Hölder's inequality and (1) therefore make every term in (12) tend to zero in \(L^p\). This proves the second assertion of (2), and completes Theorem 1. ∎

## What remains to glue for curvature

For a local harmonic lift \(h_{a,i}\), the usual Fubini–Study potential

\[
\varphi_{a,i}=\log(1+|h_{a,i}|^2)
\]

has controlled Hessian in \(L^q\), \(q<4\). On regular cores it converges to the holomorphic pullback potential. Consequently its local \(dd^c\)-curvature differs in \(L^p\), \(p<4\), from the corresponding local pullback form by a quantity tending to zero. This also follows directly by expanding the chain rule: the nonholomorphic terms contain \(\bar\partial h_{a,i}\) or a derivative of it.

However, local \(dd^c\varphi_{a,i}\) need not agree exactly on overlaps. The harmonic lifts do not make potential differences pluriharmonic, and (6) only makes the overlap curvature defects small. A partition average of the local \((1,1)\)-forms generally loses closedness. Equally, a smooth map to projective space supplies a globally closed integral pullback, but that form need not have type \((1,1)\). The construction above resolves integral topological compatibility, not this final simultaneous closedness-and-type requirement.

There is now a more precise global elliptic input. In the existing Hodge correction, let

\[
\beta_i=\bar\partial^*G_i\alpha_i^{0,2},
\qquad \theta_i=\alpha_i-d(\beta_i+\overline\beta_i).
\]

Because \(H^{0,2}(X_i)=0\), the harmonic component vanishes and

\[
\Delta_{\bar\partial}\beta_i
=\bar\partial^*\alpha_i^{0,2}
\longrightarrow0\quad\text{in }L^p,
\qquad 3<p<4.
\tag{13}
\]

This follows from (2), with no spectral-gap assumption. It is stronger than the earlier undifferentiated type-error estimate, and is the input for a possible one-form estimate. The retained Kähler identity still gives an \(L^2\)-small differentiated correction, but (13) alone does not assert that \(\|d\beta_i\|_{L^3}\to0\). A uniform global inverse estimate, a suitable treatment of small eigenmodes, or a geometric replacement remains necessary.

The separate [Dirac form-correction argument](metric-form-correction.md) controls the small eigenmodes using the actual Kähler realization and proves \(L^q\)-small differentiated correction for \(q<4\). It only needs the undifferentiated type-error estimate, so (13) is an independent stronger regularity result rather than a required input to that proof. The subsequent [section lift](metric-holomorphic-selector.md) supplies nefness on the original varieties.

The proof here has not assumed that bounded harmonic functions are holomorphic, that all local curvature errors glue by a scalar partition, or that the scalar Hessian theorem applies directly to a one-form. Uniform diameter and actual analytic realization remain required; no unrestricted finiteness conclusion is claimed.
