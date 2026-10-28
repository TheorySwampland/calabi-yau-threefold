# Global extraction from an unpolarized metric limit

Date: 2026-10-28. Status: new conditional extraction theorem and exact source boundary; awaiting independent review. No unrestricted degree bound or deformation-finiteness theorem is claimed.

## Result

There is a useful global alternative to identifying every shrinking cap. If every singular point of a compact normalized Ricci-flat limit has a tangent cone with smooth link, the smooth locus necessarily contains a compact four-cycle with nonzero Kähler-square period. The [four-period quantization lemma](metric-selector.md#four-period-quantization) then bounds the primitive degree. This conclusion requires neither projectivity of the limit nor a deformation-family realization of the approximating manifolds.

Consequently a bounded-diameter sequence with \(d_i\to\infty\) must have, in every compact GH limit, a singular point at which no tangent cone has smooth link. The actual singular set need not be a curve: an isolated analytic singularity can have a product tangent cone with singular link.

The analytic compactness issue remains separate. General unpolarized noncollapsed Kähler limits have algebraic tangent cones by Liu–Székelyhidi, but that theorem does not make the whole limit analytic. Junsheng Zhang gives a genuine isolated-neighborhood theorem under quadratic curvature growth. A tangent cone with a singular link, including the generic transverse ADE product cone, lies outside that extra hypothesis.

The source analyses are recorded in [unpolarized analytic extraction](metric-unpolarized-analytic.md) and [local cap extraction](metric-local-cap-extraction.md). The latter also records actual Ricci-flat germs with one fixed metric tangent cone and unbounded Milnor number. Thus the distinction between a tangent cone and an actual neighborhood is substantive.

## Setup

Let \(X_i\) be smooth strict projective Calabi–Yau threefolds with \(b_2(X_i)=1\), primitive positive classes \(H_i\), and

\[
d_i=H_i^3,\qquad [\omega_i]=d_i^{-1/3}H_i,\qquad
\int_{X_i}\omega_i^3=1,\qquad \operatorname{diam}(X_i,g_i)\le D.
\tag{1}
\]

The metrics are Ricci-flat. Fixed volume and the diameter bound give noncollapse and a compact Gromov–Hausdorff subsequential limit \(Z\). Write \(U=Z^{\mathrm{reg}}\). On compact subsets of \(U\), Einstein regularity gives smooth convergence of the metric; after passing to a subsequence, the parallel complex structures give smooth Kähler convergence as well.

Suppose, towards the hypothetical escape, that \(d_i\to\infty\). The frozen [four-period lemma](metric-selector.md#four-period-quantization) gives

\[
[\omega_\infty^2]=0\quad\text{in }H^4(U;\mathbf R).
\tag{2}
\]

Only this retained conclusion is used below.

## A compactly supported Kähler class

The following statement is differential-topological and does not require an analytic compactification.

**Proposition 1.** Let \((U^6,g,J,\omega)\) be a connected Kähler manifold with positive finite volume. Suppose \(U\) is the interior of a compact manifold with finitely many ends. On each end there are coordinates

\[
(0,r_0)\times L,
\]

where \(L\) is a compact smooth five-manifold, and a fixed metric \(g_L\), such that \(g\) is uniformly equivalent to \(g_0=dr^2+r^2g_L\), and the pulled-back closed two-form \(\omega\) and its rescaled derivatives are bounded in the cone metric. Then

\[
[\omega^2]\ne0\quad\text{in }H^4(U;\mathbf R).
\tag{3}
\]

In particular, some compact integral four-cycle in \(U\) has nonzero \(\omega^2\)-period.

**Proof.** On one end write

\[
\omega=dr\wedge\alpha(r)+\beta(r),
\]

where \(\alpha(r)\) and \(\beta(r)\) are respectively one- and two-forms on \(L\). The cone-norm bound implies

\[
|\alpha(r)|_{g_L}=O(r),\qquad |\beta(r)|_{g_L}=O(r^2).
\tag{4}
\]

Closedness gives \(d_L\beta=0\) and \(\partial_r\beta=d_L\alpha\). Therefore

\[
\theta(r)=\int_0^r\alpha(s)\,ds
\]

is a well-defined smooth tangential one-form, satisfies \(d\theta=\omega\), and has \(|\theta|_{g_0}=O(r)\). Here the lower endpoint contributes zero because \(\beta(s)\to0\); the derivative bounds justify differentiation of the integral. This is an explicit primitive, rather than an assumption that the link has vanishing second cohomology.

Choose cutoffs \(\chi_a\) equal to one near the ends and zero away from them. The form

\[
\eta=\omega-d\!\left(\sum_a\chi_a\theta_a\right)
\tag{5}
\]

is closed and compactly supported in \(U\). Let \(U_\varepsilon\) be obtained by deleting \(0<r<\varepsilon\) from every end. Since \(d\omega=0\), Stokes' theorem gives

\[
\int_U\eta\wedge\omega^2
=\int_U\omega^3
-\lim_{\varepsilon\to0}\int_{\partial U_\varepsilon}
\left(\sum_a\chi_a\theta_a\right)\wedge\omega^2
=\int_U\omega^3>0.
\tag{6}
\]

Indeed, the absolute value of each boundary term is \(O(\varepsilon^6)\): the one-form has norm \(O(\varepsilon)\), the Kähler form has bounded norm, and the boundary area is \(O(\varepsilon^5)\).

If \(\omega^2=d\lambda\), then compact support of \(\eta\) gives \(\int_U\eta\wedge\omega^2=\int_Ud(\eta\wedge\lambda)=0\), contradicting (6). More explicitly, oriented Poincaré duality gives

\[
H_c^2(U;\mathbf R)\simeq H_4(U;\mathbf R).
\tag{7}
\]

The dual of \([\eta]\) pairs positively with \([\omega^2]\). Ordinary singular cycles have compact support, and real homology is spanned by integral homology, so at least one compact integral four-cycle has nonzero period. ∎

The same proof works whenever there are primitives on the ends with vanishing boundary flux \(\int_{\partial U_\varepsilon}\theta\wedge\omega^2\to0\). A cone estimate is one concrete sufficient geometric input.

## Degree extraction from an isolated radial end

**Theorem 2.** In (1), suppose a subsequential compact limit \(Z\) has a finite singular set and its regular locus satisfies the conical-end hypotheses of Proposition 1. Then the degrees along that subsequence are bounded.

**Proof.** If the degrees were unbounded, pass to a further subsequence with \(d_i\to\infty\). Smooth Kähler convergence on \(U\) gives (2), while Proposition 1 gives (3), a contradiction. Equivalently choose a compact integral four-cycle \(A\subset U\) with limiting period \(q\ne0\). Its transported periods converge to \(q\), while each belongs to \(d_i^{1/3}\mathbf Z\). Eventually they are nonzero and bounded, which bounds \(d_i\). ∎

The approximating complements can contain exceptional curves or nonzero second cohomology. The argument does not classify them and does not require that their topology agree with a Milnor fiber. The controlling class is constructed on the limiting smooth locus.

## A smooth-link criterion

**Corollary 3.** In (1), suppose that every singular point of a subsequential compact limit \(Z\) admits at least one metric tangent cone with smooth link. Then \(d_i\) is bounded along that subsequence.

**Geometric input and proof.** [Colding–Minicozzi, Theorem 0.3](https://arxiv.org/pdf/1206.4929v1), the local uniqueness theorem, applies to noncollapsed Einstein limits with bounded Einstein constants and gives a unique tangent cone once one tangent cone has smooth cross-section. Smooth regularity on the cone's compact annuli then gives smooth convergence on all sufficiently small rescaled annuli; the same source discusses this upgrade after Theorem 0.16 and near equation (1.11). Every such annulus contains only regular points of \(Z\), so the singular point is isolated. Since the singular set is closed in the compact limit, and all its points are isolated in this way, it is finite.

The dyadic-annulus gluing argument in [Sun–Zhang, Lemma 3.1](https://arxiv.org/pdf/2208.05098v3), localized in [Zhang, equation (5.3)](https://arxiv.org/html/2407.07382v1), gives one punctured-neighborhood diffeomorphism \(\Phi\) from the smooth cone such that, for every \(k\),

\[
r^k\left|\nabla_{g_{\mathcal C}}^k(\Phi^*g_Z-g_{\mathcal C})\right|_{g_{\mathcal C}}
\longrightarrow0
\quad\text{as }r\to0,
\tag{8}
\]

The metric comparison bounds the cone norm of \(\omega_Z\), and \(\nabla_{g_Z}\omega_Z=0\), together with (8), bounds every rescaled cone derivative of \(\omega_Z\). No choice of a fixed complex structure on the metric cone is needed for this step. The coordinate construction uses uniqueness and smooth annular convergence; it does not use equality of the intermediate algebraic cone \(W\) with \(\mathcal C\). Thus Proposition 1 applies, and Theorem 2 proves the result. ∎

No common convergence rate, common link, or uniform number of singularities is assumed in this corollary. The proof works with the one fixed subsequential limit. Nor does it assume that the original approximating caps themselves converge smoothly at every inner scale.

## The exact analytic theorem boundary

Liu–Székelyhidi's [unpolarized tangent-cone theorem](https://arxiv.org/abs/1903.04390), Theorem 1.1 in the published version, gives a normal affine variety for each tangent cone of a noncollapsed Kähler limit with Ricci curvature bounded below. It does not identify a neighborhood of a point in the original limit with that cone, nor put the approximating compact manifolds in a common flat analytic family.

Junsheng Zhang's [Theorem 1.1 and §3](https://arxiv.org/html/2407.07382v1) apply to an isolated point of a noncollapsed Kähler–Einstein limit when \(|\mathrm{Rm}|\le Cr^{-2}\) near the point; no integral polarization is assumed. They supply a normal analytic germ, uniqueness of the tangent cone, and the Donaldson–Sun two-step degeneration. The introduction identifies the curvature condition with existence of a tangent cone having smooth link. Polynomial conical convergence additionally requires equality \(W=\mathcal C\) of the intermediate and metric cones. The weak radial identification in equation (5.3) is discussed in the companion analytic note; the deduction of Theorem 2 needs only its bounded cone geometry, not a polynomial rate or a local Kähler potential.

The local-to-global analytic gap remains present in the latest primary source checked here. [Sun–Zhang, arXiv:2610.29891v1, submitted 2026-10-21](https://arxiv.org/pdf/2610.29891v1), Theorems 1.1–1.2, proves algebraic structure and a unique asymptotic cone for a complete smooth noncompact Ricci-flat Kähler manifold with Euclidean volume growth. Its §5.1, Question 5.1, asks for the local weighted estimate that would yield analytic structure and unique tangent cones for general noncollapsed limits. Completeness is an essential input to the proved global estimate.

An actual complete smooth bubble in the present noncollapsed setting has Euclidean volume growth, so that new theorem is applicable to it. It does not assert that all bubbles fit in a fixed finite family, or that a singular-link cone gives a radial diffeomorphism on the whole end. Polynomial pointed GH convergence is insufficient for the radial cutoff argument unless the regular-end geometry used in Proposition 1 is supplied.

## What an actual compact family would give

**Proposition 4.** Suppose, independently of metric compactness, that a proper flat holomorphic family \(\mathcal X\to(B,0)\) over a finite-dimensional reduced analytic germ has compact central fiber, and all sufficiently late \(X_i\) are smooth fibers over points \(b_i\to0\). Then the rank-one primitive degrees \(d_i\) are bounded. A relative integral polarization is unnecessary.

**Proof.** Shrink to a relatively compact analytic representative. A finite analytic stratification compatible with the discriminant gives finitely many connected smooth-fiber strata. On each such stratum the proper flat family with smooth fibers is a proper submersion, hence locally differentiably trivial by Ehresmann; equivalently one may use proper stratified triviality as in the [marked cap-family criterion](metric-local-cap-extraction.md#a-general-marked-family). Thus only finitely many smooth-fiber topological types occur. If \(H^2(X;\mathbf Z)/\mathrm{torsion}\) has rank one and \(a\) is either primitive generator, then

\[
d(X)=\left|\left\langle a^3,[X]\right\rangle\right|
\tag{9}
\]

is determined by the integral cohomology ring and the orientation, up to the irrelevant sign inside the absolute value. It has finitely many values on these fibers. ∎

This is a positive criterion once an actual family is supplied. Analyticity of the limit alone does not supply that premise. Even the pointed polarized Donaldson–Sun theorem separates normal analytic limits from an embedded local flat-family realization: [Proposition 2.12 and Remark 2.13](https://spiral.imperial.ac.uk/server/api/core/bitstreams/21cf19bb-b2e3-4ea9-b8bc-8848092f9150/content) give normalization maps to local images and leave the stronger local embedding/deformation statement distinct. Likewise a strictly pseudoconvex domain may contain compact exceptional subvarieties; its Remmert reduction does not identify the original domain with a smoothing fiber.

## Polarization scale and marked seam

The [local scale proposition](metric-local-cap-extraction.md#primitive-polarization-scale) proves a useful intermediate statement. Put \(\ell_i=d_i^{-1/6}\). At every pointed blow-up scale \(r_i\le C\ell_i\), the pointed polarized analytic-limit theorem applies after integral rescaling or asymptotically equivalent integer rounding. It gives a normal analytic limit without a diameter bound at that scale. The entire range \(\ell_i\ll r_i\ll1\) remains unpolarized by this argument.

This scale statement does not control nested regions. In real dimension six the \(L^2\)-curvature energy of a fixed model shrinks by the factor \(r^2\), so a total \(L^2\) bound alone cannot count arbitrarily small successive regions. Algebraicity of one complete bubble does not fill that counting or marking gap.

There is a concrete route to seam control after actual holomorphic functions have been extracted. If holomorphic base coordinates converge locally uniformly on a slightly larger smooth core collar, their real and imaginary parts satisfy uniformly elliptic harmonic equations there. Interior estimates upgrade convergence to \(C^\infty\). A transverse loop level therefore gives a fixed cooriented seam up to ambient isotopy. The [collar lemma](metric-local-cap-extraction.md#holomorphic-coordinate-convergence-fixes-a-seam) records the argument. It supplies the derivative control needed in the enhancement theorem; it does not construct an ADE filling bundle or identify its cap.

For isolated hypersurfaces there is a more concrete sufficient cap input than a previously supplied miniversal family. If actual defining equations \(f_i\to f_0\) converge holomorphically on a fixed slightly larger Milnor box, \(f_0\) has an isolated critical point, the approaching zero fibers are smooth, and every specified boundary face is uniformly transverse, then the [convergent-equation criterion](metric-local-cap-extraction.md#a-sufficient-family-criterion) identifies those caps with one Milnor fiber, including its boundary faces. The proof uses the family \(f_0+s(f_i-f_0)=t\): its boundary is trivial over a small parameter bidisk, and the complement of the interior analytic discriminant connects the approaching cap to a fixed Milnor fiber. The common embedded box, multiplicity-one equation convergence, and compatibility with the core marking are additional geometric data; pointed normal-analytic compactness alone has not supplied them.

## Remaining extraction

The generic transverse ADE cone \(\mathbf C\times(\mathbf C^2/\Gamma)\) has a singular link, so the isolated smooth-link criterion does not extract the curve tubes, enhancement caps, or marked seams in [the integral profile theorem](ade-enhancement-profile.md). There is also a direct obstruction to replacing a fixed germ by a fixed tangent cone: [Székelyhidi's local metrics](metric-local-cap-extraction.md#a-fixed-cone-with-infinitely-many-isolated-germs) on \(u^p+x^2+y^2+z^2=0\), \(p\ge5\), all have the same metric tangent cone \(\mathbf C\times(\mathbf C^2/\{\pm1\})\), while their Milnor numbers are \(p-1\). These are genuine local Ricci-flat metrics, not compact rank-one counterexamples. Their Milnor fibers still have vanishing first and second cohomology, so the example does not defeat the enhancement-profile theorem once a seam is controlled.

For such limits the next required statement remains an actual neighborhood or cap-family theorem with compatible outer face embeddings. The [finite-profile mechanism](adapted-ade-carrier.md#finite-integral-restriction-profile), and its [non-LCI finite-extension continuation](ade-cap-profile-extension.md), can then use one surviving two-period; the present theorem instead supplies a surviving four-period in the isolated radial-end sector. Along a curve stratum the Kähler class can retain a nonzero base two-class on the tube, so the radial exactness in Proposition 1 cannot be assumed there.

No uniform normalized diameter bound on representatives of all deformation classes is known in this work. The smooth-link obstruction and the family/seam criteria narrow the remaining metric escape mechanism; they do not establish unrestricted deformation finiteness.
