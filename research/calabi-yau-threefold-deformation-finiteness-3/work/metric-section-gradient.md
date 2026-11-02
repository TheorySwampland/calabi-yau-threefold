# Section gradient under an integrable curvature perturbation

Date: 2026-11-01. Status: new analytic estimate for use in approximate-polarization peak constructions; awaiting independent review. This note does not itself produce the approximate polarization or the cone sections.

## Result

Let \((X^3,\omega)\) be a smooth compact Ricci-flat Kähler threefold. Assume a uniform scalar Sobolev inequality

\[
\|f\|_3^2\le S\bigl(\|df\|_2^2+\|f\|_2^2\bigr),
\tag{1}
\]

and the corresponding local cutoff bounds on unit metric balls. The bounded-diameter, normalized-volume metrics used in this unit have these properties. Rescaling such metrics by factors at least one preserves a common choice of \(S\).

Let \((L,h)\) be a holomorphic Hermitian line bundle with normalized Chern form \(\theta\), so its unitary Chern curvature is \(-2\pi i\theta\). Suppose

\[
|\Lambda_\omega\theta|\le T,\qquad
\theta=a+e,\qquad |a|\le A,\qquad
\|e\|_{L^p}\le E
\quad\text{for some }p>3.
\tag{2}
\]

**Theorem 1.** There is a constant \(C=C(S,T,A,E,p)\), also depending on the fixed dimensional cutoff constants, such that every holomorphic section \(s\) of \(L\) satisfies

\[
\|s\|_\infty+\|\nabla_Ls\|_\infty
\le C\|s\|_2.
\tag{3}
\]

No derivative bound for \(\theta\) or for its trace is assumed. No pointwise curvature bound for the metric is used. The strict inequality \(p>3\), above the real-six-dimensional critical potential exponent, is essential to the iteration below.

This extends the kind of derivative estimate in [Donaldson–Sun, arXiv:1206.2609v1, Proposition 2.1](https://arxiv.org/pdf/1206.2609v1#page=5) to the specified integrable perturbation. Their exactly polarized statement is not being applied directly to a different curvature form.

## Scalar section and its first derivative

Put \(\mu=2\pi\Lambda_\omega\theta\). The degree-zero Kähler identity gives, for a holomorphic section,

\[
\nabla_L^*\nabla_Ls=\mu s,
\qquad
\|\nabla_Ls\|_2^2=\int_X\mu|s|^2
\le 2\pi T\|s\|_2^2.
\tag{4}
\]

Kato's inequality, (1), and the usual scalar iteration therefore give

\[
\|s\|_\infty\le C(S,T)\|s\|_2.
\tag{5}
\]

This is the homogeneous case of the scalar-section estimate already proved in [metric-holomorphic-selector.md](metric-holomorphic-selector.md#a-supremum-estimate-for-scalar-bundle-sections).

Write \(v=\partial_Ls=\nabla_Ls\), and use the conjugate Dolbeault–Dirac operator

\[
\mathscr D'=\sqrt2(\partial_L+\partial_L^*)
\]

on \(\Lambda^{*,0}T^*X\otimes L\). Integrability of the Chern connection gives \(\partial_L^2=0\). The Kähler identity on scalar sections thus yields the exact equation

\[
\mathscr D'v=\sqrt2\,\mu s=:f.
\tag{6}
\]

In particular, \(\|f\|_\infty\le C(T)\|s\|_\infty\). No derivative of \(\mu\) appears in (6).

The twisted Dirac Weitzenböck identity on this bundle, or its degree-one specialization, has

\[
(\mathscr D')^2v=\nabla_L^*\nabla_Lv+W_\theta v,
\qquad |W_\theta|\le C|\theta|.
\tag{7}
\]

The untwisted canonical spin connection contributes only the Ricci/scalar terms, which vanish here. The remaining algebraic endomorphism is linear in the line-bundle curvature. The same identity and normalization underlie the bundle estimate in [metric-holomorphic-selector.md](metric-holomorphic-selector.md#a-bundle-gap-from-positivity-on-a-large-core); see [Melrose, *The Atiyah–Patodi–Singer Index Theorem*, Proposition 8.27](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/melrose.pdf), and [Demailly, *Analytic Methods in Algebraic Geometry*, (4.5)–(4.8)](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/analmeth_book.pdf).

Using \(\mathscr D'\) before integrating is useful: formally differentiating (6) pointwise would introduce \(d\mu\), whereas the weak argument puts the derivative on the test section.

## Local iteration for the derivative

Fix a unit ball, take a cutoff \(\chi\) supported there, and put

\[
k=\|f\|_\infty+\tau,\qquad
B=(|v|^2+k^2)^{1/2},
\qquad \tau>0.
\]

For an iteration exponent \(r\ge2\), test
\(\nabla_L^*\nabla_Lv=\mathscr D'f-W_\theta v\) against \(\chi^2B^{r-2}v\). Formal self-adjointness and the Clifford Leibniz inequality give, after Young's inequality,

\[
\int|d(\chi B^{r/2})|^2
\le Cr^2\int
\left(|d\chi|^2+
\chi^2(1+A+|e|)\right)B^r.
\tag{8}
\]

Indeed, the source term is estimated using \(|f|^2B^{r-2}\le B^r\), and the curvature term is bounded by \(C(A+|e|)B^r\). The terms involving \(d\chi\) are absorbed in the usual way. Neither \(d\mu\) nor \(d\theta\) occurs.

For \(w=\chi B^{r/2}\), the only unbounded potential term satisfies

\[
\int |e|w^2
\le E\|w\|_{2p/(p-1)}^2
\le E\|w\|_3^{6/p}\|w\|_2^{2-6/p}.
\tag{9}
\]

Because \(3/p<1\), Young's inequality absorbs a fixed fraction of the Sobolev \(L^3\) term. The remainder has a coefficient growing only polynomially in \(r\), with constants depending on \(E,p,S\). Applying (1) to (8), and iterating on nested balls, gives

\[
\sup_{B_{1/2}}|v|
\le C\left(\|v\|_{L^2(B_1)}
+\|f\|_\infty\operatorname{Vol}(B_1)^{1/2}\right).
\tag{10}
\]

One may use Lipschitz distance cutoffs and smooth approximation; only their first-derivative bounds enter. Ricci nonnegativity gives the dimensional upper bound for the unit-ball volume. Equations (4)–(6) therefore bound the right side of (10) by \(C\|s\|_2\), independently of the centre of the ball. Let \(\tau\downarrow0\) and vary the centre. This proves (3). ∎

At the critical exponent \(p=3\), (9) has no lower-norm interpolation factor. A fixed small \(L^3\) norm alone cannot be absorbed through all iteration exponents by this proof. The supercritical \(L^p\) control in (2) is a separate input from the critical \(L^3\) smallness used to establish a bundle-valued \(\bar\partial\) gap.

## Rescaling and tensor power

The following bookkeeping is relevant to cone peaks. Suppose \(\theta_i=\omega_i+e_i\). For the bundle \(L_i^k\) and metric \(g_i^\sharp=k g_i\), the Chern form is \(k\theta_i\), and

\[
\Lambda_{k\omega_i}(k\theta_i)=\Lambda_{\omega_i}\theta_i,
\qquad
\|ke_i\|_{L^p(kg_i)}=k^{3/p}\|e_i\|_{L^p(g_i)}.
\tag{11}
\]

The scalar Sobolev inequality becomes

\[
\|f\|_{L^3(kg_i)}^2
\le S\left(\|df\|_{L^2(kg_i)}^2
+k^{-1}\|f\|_{L^2(kg_i)}^2\right).
\tag{12}
\]

Thus if \(e_i\to0\) in \(L^p\), then for each fixed finite \(k\), Theorem 1 has one common rescaled constant after passing sufficiently far along the sequence. The starting index may depend on \(k\). If \(k\) itself varies with \(i\), the scaled bound in (11) must instead be checked explicitly.

Alternatively, for an approximate polarization

\[
\theta_i=q_i\omega_i+e_i,\qquad q_i\ge1,
\]

keep the bundle fixed and rescale the metric by \(q_i\). Then

\[
\Lambda_{q_i\omega_i}\theta_i
=q_i^{-1}\Lambda_{\omega_i}\theta_i,
\qquad
\|e_i\|_{L^p(q_i g_i)}
=q_i^{3/p-1}\|e_i\|_{L^p(g_i)}.
\tag{13}
\]

Since \(p>3\), the factor in (13) is at most one. The corresponding \(L^3\) curvature-error norm is scale invariant. A uniform trace bound after this rescaling, small critical error, and bounded supercritical error therefore supply compatible constants for the global solver and for (3).

## Use in a peak argument

Estimate (3) is the missing uniform modulus when a Gaussian cone section is first produced near a regular point close to a singular centre. After global \(\bar\partial\)-correction, a definite nonzero value at that regular point persists on a definite metric ball, so it reaches the centre when the cone point was chosen sufficiently close. This is the role played by Donaldson–Sun's derivative estimate in their Proposition 2.3.

The estimate does not produce the Gaussian section, identify a line bundle with the cone model, kill flat holonomy, or prove the necessary \(\bar\partial\) spectral gap. Those inputs must be supplied separately. In particular, it does not turn a merely Čech cohomology class into an integral ample class. Its conclusion is the analytic derivative bound under the explicit curvature and trace hypotheses (2).
