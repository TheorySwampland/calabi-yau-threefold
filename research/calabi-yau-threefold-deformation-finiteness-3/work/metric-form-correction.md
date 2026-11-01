# Cubic curvature correction from the one form equation

Date: 2026-11-01. Status: new conditional theorem and analytic estimate, awaiting independent review. The actual compact Kähler realization remains a hypothesis; no universal diameter or realization theorem is established.

## Result

The cubic correction condition left open in [the higher-rank integral-class note](metric-integral-nef-obstruction.md) follows along a sequence with an actual compact normal Kähler analytic limit. The argument uses a one-form spectral gap specific to that limit, a Dolbeault–Dirac equation, and the codimension-four regularity-scale bound. It does not require a uniform curvature bound, a generic \(L^3\) Riesz-transform theorem, or derivatives of the small \((0,2)\)-error.

Let \(X_i\) be smooth projective members of the [specified class](../input/56-calabi-yau-threefold-deformation-finiteness.md), with arbitrary Picard number. Equip them with Ricci-flat Kähler metrics satisfying

\[
\int_{X_i}\omega_i^3=1,\qquad
\operatorname{diam}(X_i,g_i)\le D.
\tag{1}
\]

Assume a compact GH limit has the actual normal Kähler analytic realization considered in [the canonical-realization note](metric-canonical-realization.md). Suppose smooth real closed forms \(\alpha_i\) satisfy

\[
|\alpha_i|\le C,\qquad
\varepsilon_i=\alpha_i^{0,2},\qquad
\|\varepsilon_i\|_{L^s}\longrightarrow0
\quad\text{for every finite }s.
\tag{2}
\]

The forms transferred from a holomorphic projective-valued map on the regular limit have these properties by the earlier construction. Set

\[
\beta_i=\bar\partial^*G_i\varepsilon_i,
\qquad
\theta_i=\alpha_i-d(\beta_i+\overline{\beta_i}),
\tag{3}
\]

where \(G_i\) is the \(\bar\partial\)-Green operator on \((0,2)\)-forms. The strict cohomology vanishings make this the minimal solution of \(\bar\partial\beta_i=\varepsilon_i\).

**Theorem 1.** Under these hypotheses, the forms \(\theta_i\) are real closed \((1,1)\)-forms in the same classes as \(\alpha_i\), retain \(\Lambda\theta_i=\Lambda\alpha_i\), and satisfy

\[
\|\theta_i-\alpha_i\|_{L^q}\longrightarrow0
\qquad(1<q<4).
\tag{4}
\]

In particular the previously conditional \(L^3\) correction now holds. When the \(\alpha_i\) are integral and arise from a limit map of complex rank three somewhere, the existing holomorphic-Morse argument gives big line bundles of uniformly bounded volume. On the smooth cores of [the actual contraction reduction](nef-rank-reduction.md), these bundles are ample and bound \(\eta\). The further [holomorphic-section construction](metric-holomorphic-selector.md) uses the estimates proved here to obtain globally generated nef-and-big bundles on arbitrary original models, under the same supplied Kähler-limit hypothesis.

## A one form gap at the supplied analytic limit

The [canonical-realization argument](metric-canonical-realization.md) gives the following facts about the supplied limit \(Y\): it has canonical singularities and trivial canonical sheaf, and a Kähler resolution \(\widetilde Y\) has \(H^1(\widetilde Y,\mathcal O_{\widetilde Y})=0\). It also establishes the actual-coordinate Lipschitz and removability properties used below. These facts concern the supplied realization, not arbitrary Ricci-limit spaces.

**Lemma 2.** Along this sequence there is \(\lambda>0\) such that every complex one-form \(u\) on every sufficiently late \(X_i\) satisfies

\[
\|u\|_2^2\le\lambda^{-1}
\bigl(\|du\|_2^2+\|d^*u\|_2^2\bigr).
\tag{5}
\]

**Proof.** Each \(X_i\) has \(b_1=0\). If the first one-form eigenvalue tended to zero, choose corresponding real eigenforms \(u_i\) with \(\|u_i\|_2=1\). Since \(\operatorname{Ric}=0\), the Bochner identity gives

\[
\|\nabla u_i\|_2^2=\lambda_i\longrightarrow0.
\]

The one-form heat semigroup is dominated by the scalar heat semigroup: its Laplacian is the connection Laplacian, and Kato's inequality applies. Scalar heat-kernel bounds under (1) then imply \(\|u_i\|_\infty\le C\) for \(\lambda_i\le1\), by writing \(u_i=e^{\lambda_i}e^{-\Delta_{H,1}}u_i\). On each compact regular subset, smooth metric convergence and elliptic estimates give smooth convergence after a subsequence to a parallel form \(u_\infty\).

The uniform supremum bound prevents loss of \(L^2\)-mass into the singular set, which has zero limiting volume. Exhausting the regular locus by compact cores therefore shows that \(u_\infty\ne0\). Its \((1,0)\)-part is a nonzero holomorphic one-form there.

This form extends across the part of the metric singular set lying in \(Y^{\mathrm{reg}}\). Indeed, actual holomorphic coordinates are Lipschitz, so that set has Euclidean Hausdorff dimension at most two. If \(\eta\) is a smooth auxiliary Kähler form in such a chart, then \(\eta\le C\omega_\infty\) on its regular part. The bounded norm of \(u_\infty\) gives finite local integrals of

\[
u_\infty^{1,0}\wedge\overline{u_\infty^{1,0}}\wedge\eta^2,
\]

which bound the Euclidean \(L^2\)-norms of its holomorphic coefficients. Euclidean capacity-zero cutoffs extend their \(\bar\partial\)-equations across the omitted set. Thus we obtain a holomorphic one-form on \(Y^{\mathrm{reg}}\).

Canonical singularities are rational. [Kebekus–Schnell, *Extending holomorphic forms from the regular locus of a complex space to a resolution of singularities*, Corollary 1.8](https://www.math.stonybrook.edu/~cschnell/pdf/papers/ratlExt.pdf#page=4), extends this form to \(\widetilde Y\). That contradicts \(H^0(\widetilde Y,\Omega^1)=0\), equivalent to the stated \(H^1(\mathcal O)\)-vanishing on the compact Kähler resolution. ∎

The proof does not assume continuity of analytic first Betti numbers for general six-dimensional Ricci limits. For comparison, [Honda–Mondino, *Poincaré inequality for one-forms on four manifolds with bounded Ricci curvature*](https://doi.org/10.1007/s00013-024-02091-w), proves a general result in real dimension at most four. Their [*Gap phenomena under curvature restrictions*, arXiv:2410.04985v3](https://arxiv.org/pdf/2410.04985v3), discusses the remaining higher-dimensional Hodge–Betti question. The additional analytic realization and differential extension above are what make (5) available here.

## A Dirac estimate for the solution itself

Write

\[
\mathscr D=\sqrt2(\bar\partial+\bar\partial^*)
\]

on \(\Lambda^{0,*}T^*X_i\). It is formally self-adjoint, has Clifford principal symbol, and obeys the first-order Leibniz estimate

\[
|\mathscr D(fu)-f\mathscr D u|\le C|df|\,|u|.
\tag{6}
\]

For \(\beta_i\) in (3),

\[
\bar\partial^*\beta_i=0,\qquad
\mathscr D\beta_i=\sqrt2\varepsilon_i,
\qquad
\mathscr D^2\beta_i=\nabla^*\nabla\beta_i.
\tag{7}
\]

The last identity is the Kähler equality \(2\Delta_{\bar\partial}=\Delta_d\), followed by the one-form Bochner identity and \(\operatorname{Ric}=0\). Thus it is only the curvature identity on one-forms that is used; no sign for the curvature operator on primitive \((1,1)\)-forms is asserted.

The retained \(L^2\) identity and (5) give

\[
\|\nabla\beta_i\|_2\le C\|\varepsilon_i\|_2,
\qquad
\|\beta_i\|_2\le C\|\varepsilon_i\|_2\longrightarrow0.
\tag{8}
\]

**Lemma 3.** For any fixed \(s>6\), solutions of (7) satisfy

\[
\|\beta_i\|_\infty
\le C(D,s)\bigl(\|\beta_i\|_2+\|\varepsilon_i\|_s\bigr).
\tag{9}
\]

**Proof.** Fix one manifold, put \(k=\|\varepsilon\|_s\), and first suppose \(k>0\). For \(p\ge2\), let \(B=(|\beta|^2+k^2)^{1/2}\). Test the weak identity \(\nabla^*\nabla\beta=\mathscr D(\sqrt2\varepsilon)\) with \(B^{p-2}\beta\). Integration by parts, formal self-adjointness of \(\mathscr D\), and (6) give, after Young's inequality absorbs the derivative term,

\[
\int|\nabla B^{p/2}|^2
\le C p^2\int |\varepsilon|^2 B^{p-2}.
\tag{10}
\]

For example, the left side before absorption contains

\[
\int B^{p-2}|\nabla\beta|^2
+(p-2)\int B^{p-4}|\operatorname{Re}\langle\nabla\beta,\beta\rangle|^2,
\]

while the extra right-side term is bounded by \(C(p-2)\int |\varepsilon|B^{p-2}|\nabla B|\). This yields (10) with a numerical constant.

The manifolds in (1) have a uniform scalar Sobolev inequality, with exponent three for the square of a function in real dimension six. Put \(V=|\varepsilon|^2/k^2\); then \(\|V\|_{L^{s/2}}=1\), and \(s/2>3\). Combining that Sobolev inequality with (10), Hölder, and interpolation between exponents two and three gives a Moser iteration for \(B\), with constants depending only on the uniform Sobolev constant and \(s\). It yields \(\|B\|_\infty\le C\|B\|_2\), proving (9). If \(k=0\), (8) gives \(\beta=0\). The same argument follows by first adding an arbitrary positive regularization to \(k\).

The uniform scalar Sobolev and heat estimates used here and in Lemma 2 follow from Ricci nonnegativity, the fixed positive volume, and the diameter bound; see [Li–Yau, *On the parabolic kernel of the Schrödinger operator*, §§3–5](https://doi.org/10.1007/BF02399203). ∎

Equations (2), (8), and (9) imply \(\|\beta_i\|_\infty\to0\). There is no differentiation of \(\varepsilon_i\) in this argument.

## Derivative control below the codimension four threshold

Let \(r_i(x)\le1\) denote a fixed small multiple of the Einstein regularity scale. It may be chosen Lipschitz, with comparable values on balls whose radius is a small multiple of \(r_i(x)\). [Cheeger–Naber, *Regularity of Einstein manifolds and the codimension 4 conjecture*, §7.1, equations (7.7)–(7.8)](https://annals.math.princeton.edu/wp-content/uploads/annals-v182-n3-p05-p.pdf#page=51), gives

\[
\int_{X_i}r_i(x)^{-q}\,dV_{g_i}\le C(D,q)
\qquad(q<4).
\tag{11}
\]

For a global version of the cited local estimate, rescale by \((D+1)^{-2}\), so one unit ball contains the entire manifold and has a uniform positive volume, then undo that fixed rescaling. This does not demand the critical exponent four.

On a ball of radius comparable to \(r_i(x)\), the curvature bound and noncollapse give a uniform scaled injectivity and harmonic-coordinate bound. Ricci-flat elliptic regularity gives uniform smooth metric coefficients on a smaller concentric ball; the parallel complex structure has the corresponding coefficient bounds. Thus the standard interior first-order elliptic estimate for the Dirac operator, after scaling back, gives

\[
\int_{B_{a r}(x)}|\nabla\beta_i|^q
\le C_q\int_{B_{b r}(x)}|\varepsilon_i|^q
+C_q r^{-q}\int_{B_{b r}(x)}|\beta_i|^q,
\tag{12}
\]

where \(0<a<b\) are fixed small constants and \(r=r_i(x)\). One can apply this estimate to the full bundle \(\Lambda^{0,*}\), with \(\beta_i\) regarded as a section having only degree-one component. Its principal symbol is elliptic; the estimate does not estimate the primitive \((1,1)\) output by a pointwise curvature identity.

Choose a Whitney covering by these regularity-scale balls. Their fixed enlargements have uniformly bounded overlap: whenever two enlarged balls meet, the Lipschitz property of the scale makes their radii comparable, and volume doubling bounds their multiplicity. Summing (12), using this overlap bound and (11), yields

\[
\|\nabla\beta_i\|_q^q
\le C_q\|\varepsilon_i\|_q^q
+C_q\|\beta_i\|_\infty^q\int_{X_i}r_i^{-q},
\]

and therefore

\[
\|\nabla\beta_i\|_q
\le C(D,q)\bigl(\|\varepsilon_i\|_q+\|\beta_i\|_\infty\bigr)
\longrightarrow0
\qquad(1<q<4).
\tag{13}
\]

Since \(|d\beta_i|\le C|\nabla\beta_i|\), (13) proves (4). Closedness, type, cohomology, and the trace identity in Theorem 1 remain exactly those proved for (3) in the preceding note. ∎

The uniform estimate is for these solutions with their controlled supremum norm. It is not an assertion that all covariant Riesz transforms on all Ricci-flat six-manifolds have a uniform \(L^q\) norm.

## Why the direct SU three shortcut was insufficient

The parallel volume form does identify \(\Lambda^{0,2}\) with \(\Lambda^{1,0}\), but not the required primitive \((1,1)\) output. In a unitary frame, write \(\varepsilon_{\bar j\bar k}=\epsilon_{jkl}u_l\), with the normalization absorbed into the identification. Then \(\bar\partial\varepsilon=0\) corresponds to \(\partial^*u=0\), and, for \(v=Gu\), the correction has the schematic exact form

\[
\beta_{\bar k}=-\epsilon_{jkl}\nabla_j v_l,
\qquad
(\partial\beta)_{a\bar k}
=-\epsilon_{jkl}\nabla_a\nabla_jGu_l.
\tag{14}
\]

It is a vector-potential Hessian followed by curl, with values in the primitive \((1,1)\) representation. That representation sees the full curvature tensor. The Dirac and regularity-scale proof above avoids treating (14) as a scalar Riesz operator: it first controls the solution \(\beta\), and only then applies local elliptic estimates with an integrable inverse scale.

## Scope

Combining the actual canonical realization, Lemma 2, and the established integral-map construction closes the analytic cubic-correction gap under the supplied Kähler-limit hypothesis. The separate [section-lifting theorem](metric-holomorphic-selector.md) then closes original-model nefness, including higher rank. Uniform metric realization and representative diameter selection remain the separate global problems. The full deformation-finiteness proposition is not proved here.

The new steps are the realization-specific gap, the weighted Dirac iteration, and the regularity-scale summation. The original \(L^2\) correction is inherited; no independent audit of its unchanged proof was added. All new deductions await independent review.
