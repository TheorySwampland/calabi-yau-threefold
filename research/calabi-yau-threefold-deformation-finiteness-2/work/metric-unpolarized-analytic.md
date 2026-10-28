# Analytic structure without a uniform polarization

Date: 2026-10-28. Status: primary-theorem extraction and a conditional geometric criterion, awaiting independent review. This note does not identify arbitrary shrinking caps with deformation fibers.

## Result

There is a genuine unpolarized local analytic theorem beyond the tangent-cone theorem: an isolated singular point of a noncollapsed Kähler–Einstein limit with quadratic curvature growth has a normal analytic neighborhood and Donaldson–Sun's two-step degeneration theory. This comes from Junsheng Zhang's 2025 paper. More directly useful here, uniqueness of a smooth-link tangent gives weak cone coordinates and a controlled primitive of the Kähler form. The [global extraction note](metric-global-extraction.md) turns that into a degree obstruction when every singular point has a smooth-link tangent. These conclusions do not apply to the generic transverse ADE cone along a singular curve, whose metric link is singular, and do not place the approximants into a fixed deformation family.

For the normalized rank-one sequence

\[
[\omega_i]=d_i^{-1/3}H_i,\qquad \int_{X_i}\omega_i^3=1,
\qquad \operatorname{diam}(X_i,\omega_i)\le D,
\]

the remaining general input is an actual geometric description of ends with singular metric links, or a marked local deformation description of the complementary domains. The general unpolarized tangent theorem supplies neither.

## Exact theorem boundary

| Source | Hypothesis and conclusion | Application here |
| --- | --- | --- |
| [Liu–Székelyhidi, *Gromov–Hausdorff limits …*, arXiv:1804.08567v2, Theorem 1.1](https://arxiv.org/pdf/1804.08567v2) | Hermitian holomorphic line bundles have curvature \(-i\omega_i\); there are lower Ricci and positive volume bounds, and an upper diameter bound. A uniform tensor power embeds every manifold in one projective space, with algebraic convergence and finitely many Hilbert polynomials. | The curvature condition is at the metric's actual scale. Projectivity of \(X_i\) alone is insufficient. The primitive integral rescaling has diameter of order at least \(d_i^{1/6}\), as proved in [metric selector](metric-selector.md#polarization-scale). |
| [Liu–Székelyhidi, *… II*, arXiv:1903.04390v2, Theorem 1 and Corollary 2](https://arxiv.org/pdf/1903.04390v2) | Complete pointed Kähler manifolds have a Ricci lower bound and a lower unit-ball volume bound. Each tangent cone is a normal affine variety. A two-sided Ricci bound also makes its holomorphic spectrum independent of the chosen tangent cone at the same point. | These are tangent-cone conclusions. The introduction explicitly leaves extension of the unpolarized limit's complex structure across its singular set open. The proof constructs holomorphic functions intrinsically on the tangent cone, rather than transporting them from the original manifolds. |
| [Chiu–Székelyhidi, arXiv:2202.11083v1, Theorem 1.1](https://arxiv.org/pdf/2202.11083v1) | A noncollapsed pointed limit of complete polarized Kähler–Einstein manifolds is already given. If its analytic germ is biholomorphic to its tangent-cone germ, the metric potentials approach the cone at a polynomial rate. | Both the polarized analytic realization and the germ identification are assumptions. Improved metric regularity does not construct them for the present sequence. |
| [Rong–Zhang, arXiv:1206.3636v2, Theorem 1.1](https://arxiv.org/pdf/1206.3636v2) | A proper flat projective degeneration over a disk, an ample line bundle on its total space, trivial relative canonical bundle, and a canonical Calabi–Yau central fiber are supplied. Ricci-flat metrics in the restricted line-bundle classes converge to the completion of the central regular locus. | The algebraic family is input. This is not a converse extracting a family from an arbitrary normalized metric sequence. |

The absence of a theorem among these sources is not a counterexample. A later primary source identifies the precise unresolved analytic estimate, while another supplies a useful isolated-point improvement.

## The October 2026 boundary

[Sun–Zhang, *On complete Ricci-flat Kähler manifolds*, arXiv:2610.29891v1, submitted 2026-10-21](https://arxiv.org/pdf/2610.29891v1), Theorems 1.1–1.2, removes quadratic curvature decay for a **complete noncompact smooth** Ricci-flat Kähler manifold with Euclidean volume growth. Its polynomial-growth holomorphic functions yield a projective crepant resolution of a normal affine variety, the asymptotic cone is unique, the intermediate semistable cone disappears, and convergence is polynomial in pointed GH distance.

This is applicable to an actual complete smooth bubble once such a bubble has been extracted. It supplies no uniform family or marked filling statement across different bubbles. In particular, polynomial GH convergence to a cone with singular link is not a diffeomorphism from an entire exterior region to the cone's regular part.

Most decisively, §5.1 explicitly states that the new weighted estimate uses completeness. Question 5.1 asks for a local version on a noncollapsed GH limit with \(|\operatorname{Ric}|\le1\), and explains that such a result would establish a complex analytic limit and unique local tangent cones. Thus the unrestricted local analytic step remains a research question in this primary source only one week before the present note.

## An isolated analytic neighborhood

[Zhang, *On polynomial convergence to tangent cones for singular Kähler–Einstein metrics*, arXiv:2407.07382v1, Theorem 1.1 and §3](https://arxiv.org/pdf/2407.07382v1), published in *J. reine angew. Math.* **826** (2025), 271–302, starts with a noncollapsed pointed Kähler–Einstein limit with bounded Einstein constants. It assumes an isolated metric singularity \(p\) and

\[
|\operatorname{Rm}_{g_Z}(x)|\le C\,d_Z(p,x)^{-2}
\quad (0<d_Z(p,x)<r_0).
\tag{1}
\]

Polarization is explicitly unnecessary. Section 3 obtains a normal analytic germ and two-step degeneration through an intermediate cone \(W\) to the unique metric tangent cone \(\mathcal C\). The introduction identifies (1) with the existence of a tangent cone having smooth metric link. Its proof produces strictly pseudoconvex boundary collars and uses Hörmander estimates. The further equality \(W\cong\mathcal C\) characterizes polynomial conicality. Under that equality, Lemma 5.4 supplies local potentials with size \(O(r^{2-\varepsilon})\). That lemma occurs in the sufficiency proof and should not be invoked without its surrounding hypothesis.

The distinction between a smooth link and an isolated algebraic vertex matters. For \(\mathbf C\times\mathbf C^2/\Gamma\), the link has a singular circle whenever \(\Gamma\ne1\). Thus (1) is unavailable at points of a transverse ADE singular curve. Nothing in a global \(L^2\)-curvature bound forces (1) at an isolated point either: in real dimension six, rescaling a fixed curvature model to length \(r\) multiplies its \(L^2\)-energy by \(r^2\), so small-scale curvature can evade a pointwise quadratic bound.

## Weak cone coordinate

There is a useful conclusion requiring less than polynomial conicality. A unique smooth-link tangent cone gives smooth annular cone coordinates, which can be glued into one punctured-neighborhood diffeomorphism with scale-invariant derivative errors tending to zero. The construction is [Sun–Zhang, arXiv:2208.05098v3, Lemma 3.1](https://arxiv.org/pdf/2208.05098v3): on successive overlapping annuli, correct the transitions by isometries of the fixed cone and interpolate. Its proof uses uniqueness and smooth annular convergence, not \(W=\mathcal C\). Reversing the radial direction gives the local version used in Zhang's equation (5.3).

Consequently the elementary first part of the local potential argument is independent of \(W=\mathcal C\): in these coordinates, the closed Kähler form has bounded norm relative to the cone metric. Its restriction to the slice \(\{r\}\times L\), measured on the fixed link, is \(O(r^2)\); its fixed de Rham class is therefore zero. Radial homotopy supplies

\[
\omega_Z=d\eta,\qquad |\eta|_{g_Z}=O(r).
\tag{2}
\]

This only uses the metric and exterior differential calculus. It does not use an analytic embedding, a \(\partial\bar\partial\)-potential, or a polynomial rate. The [global extraction note](metric-global-extraction.md) uses (2) at finitely many ends to construct a compactly supported degree-two class pairing positively with \(\omega_Z^2\), hence a compact four-cycle with nonzero square period. That provides a direct geometric obstruction to \(d_i\to\infty\), bypassing compact Kähler algebraization entirely.

The exact source is [Colding–Minicozzi, arXiv:1206.4929v1, Theorem 0.3, “Local uniqueness”, p. 2](https://arxiv.org/pdf/1206.4929v1). It assumes pointed \(n\)-dimensional Einstein manifolds with uniformly bounded Einstein constants and \(\operatorname{Vol}B_1(x_i)\ge v>0\). At any point of their GH limit, one tangent cone with smooth cross-section implies uniqueness of the tangent cone. The passage after their Theorem 0.16, p. 5, allows replacing annular GH closeness by \(C^k\)-closeness; §1.3 around equation (1.11), p. 8, makes the smaller-annulus qualification explicit, using Colding's volume-convergence theorem.

Here the annular conclusion means smooth metric convergence after diffeomorphisms on each compact annulus \(\{a\le r\le b\}\), with \(0<a<b<\infty\), after shrinking a surrounding annulus. Einstein regularity and volume convergence exclude singular points in the corresponding smaller annuli of the rescaled limit. Uniqueness makes this available at every sufficiently small scale. The gluing therefore concerns the punctured neighborhood in the **limit**, not the interiors of the original approximating caps. Metric control suffices for (2), because the Kähler form has constant metric norm; convergence to a single marked cone complex structure is unnecessary. Thus no equality of the two algebraic cones is required.

## What the local theorem does not identify

The maps denoted \(F_j\) in Zhang's displayed equation (3.2) embed rescalings \(Z_j\) of the limiting analytic germ. Their index is the zoom scale of the limit. They are not embeddings of the original caps in \(X_i\), and they do not supply a family whose smooth fibers are those caps.

This quantifier distinction is essential for using [finite integral restriction profiles](adapted-ade-carrier.md#finite-integral-restriction-profile). A neighborhood in the fixed limit, its tangent cone, and a shrinking neighborhood in the approximant are three different objects. To pass from the first to a finite list of marked maps

\[
H^2(W_i;\mathbf Z)\longrightarrow H^2(\partial K;\mathbf Z),
\]

one still needs a relative analytic or topological theorem controlling the original fillings and their boundary identifications. In particular, a strictly pseudoconvex boundary alone does not assert that its interior is Stein: compact exceptional analytic sets can occur in a strongly pseudoconvex domain. Nor does it identify the interior with a smoothing rather than a modification. These are precisely the possibilities that the fixed-family premise would have to resolve.

The metric argument in the preceding section is more efficient in the finite isolated smooth-link branch than promoting the analytic limit to a compact Kähler or projective space. Outside that branch, merely obtaining a normal analytic germ does not justify silently invoking projective compactness.

## A sufficient family criterion

Suppose, independently of the metric theorems, that a proper flat holomorphic map

\[
\pi:\mathcal X\longrightarrow(B,0)
\tag{3}
\]

is defined over a finite-dimensional reduced analytic germ, its central fiber is compact, and every sufficiently late \(X_i\) is isomorphic to a smooth fiber \(\mathcal X_{b_i}\), with \(b_i\to0\). After shrinking to a relatively compact representative, a finite analytic stratification of the base compatible with the discriminant makes the restrictions over its smooth-fiber strata proper submersions. Ehresmann's theorem gives finitely many oriented diffeomorphism types. In rank one, the absolute cube of a primitive free generator of \(H^2\) is an oriented-topological invariant, so the \(d_i\) are bounded.

This deduction needs no relatively ample line bundle on (3). Conversely, its force explains why writing “the limit is analytic, hence the approximants are nearby deformations” hides the main extraction problem: finite-dimensional deformation theory parametrizes actual small analytic deformations of a fixed compact space; it does not turn GH convergence into such a deformation.

For an isolated germ, the analogous additional premise is an actual fixed analytic deformation representative whose transverse boundary is marked in the core. Proper stratified triviality then controls the cap and seam together. Tangent-cone algebraicity and uniqueness have weaker quantifiers and cannot replace that premise.

## Remaining question

The useful geometric alternatives are now narrower.

* Establish a compact Kähler analytic realization for the unpolarized limit, with isolated singularity and boundary cohomology hypotheses strong enough for the rank-one argument.
* Establish an actual fixed germ deformation description, or an equivalent marked topological filling theorem, for the original caps.
* On a one-dimensional singular locus, obtain the real boundary collars and enhancement seams required by the [enhancement profile theorem](ade-enhancement-profile.md), rather than inferring them from a generic product tangent cone.

No unrestricted version of these alternatives is established here. A uniform normalized diameter bound on representatives of every deformation class is also still unavailable.
