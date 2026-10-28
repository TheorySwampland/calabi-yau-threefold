# Research status

Updated: 2026-10-28. Completed result through the second exploration batch; an expanded third batch is in progress.

## Verdict

**Unresolved.** No proof or counterexample to the exact [deformation-finiteness proposition](input/56-calabi-yau-threefold-deformation-finiteness.md) has been obtained. The research goal remains active. The main missing assertion is a uniform upper bound for

\[
\eta(X)=\min\{L^3:L\text{ an integral nef-big line bundle on }X\}.
\]

The pinned predecessor proves deformation invariance of this minimum and equivalence of its uniform boundedness with the target. That is retained at its recorded research evidence status. The [source record](source.md) specifies the dependency and authority boundaries.

The second batch controls selectors after a volume cutoff is supplied, extends boundedness of finite quotients, and develops actual curve, section, and point-object mechanisms. It supplies no universal cutoff. All new deductions below have written arguments and await independent review. No task was assigned to re-prove or independently audit the three supplied papers.

## Latest result

| Result | Argument | Scope and remaining gap |
| --- | --- | --- |
| For each \(\kappa\), a uniform finite \(N(\kappa)\) bounds automorphism orbits of integral nef-big numerical classes with cube at most \(\kappa\), on every strict CY3. Infinitely many ample returns of a cubic lattice isometry force a power to be geometric. | [Integral boundary selection](work/integral-boundary-selection.md). | Bounded-pair and period-map inputs control an existing range of polarizations; they do not make that range nonempty uniformly. |
| All free finite quotients of bounded covers with Picard number at most two are bounded. The same holds when the full integral cubic–Chern stabilizer is finite, with additional rank-three and arbitrary-rank criteria. | [Equivariant cubic selection](work/equivariant-cubic-selection.md). | The source collection must already be bounded. Infinite stabilizers leave an equivariant nef-cone problem. |
| Free quotients of any bounded source collection have finitely many integral cubic and Chern data. All rank-one quotients are bounded, even when their covers have higher Picard number. | [Quotient numerical data](work/quotient-numerical-data.md). | Finite numerical data is not promoted to deformation finiteness in higher quotient rank. |
| The rank-one volume target is equivalent to bounding canonical surfaces of Picard number one, canonical divisibility \(20\), property \(N_2\), and an actual smooth threefold extension. Their degree is \(8000\eta(X)\). | [Canonical section](work/section-extension.md). | A uniform cotangent vanishing and an exact extension-defect formula are obtained; degree-sensitive control of the smooth-extension locus is missing. |
| An actual primitive subcanonical lci curve gives \(H^3\le8(p_a(C)-1)\) through a stable Hartshorne–Serre bundle. | [Curve selector](work/stability-selector.md#an-unconditional-geometric-selector). | No uncorrected BMT inequality is needed. Existence of such curves with bounded genus is unproved. |
| Every primitive effective divisor in the rank-one positive-Chern sector gives a stable torsion-free logarithmic sheaf, including singular divisors. The corrected BMT theorem yields an explicit linear Hodge bound in terms of \(\eta\). | [Stability test](work/stability-selector.md#a-logarithmic-cotangent-test). | The external preprint's error term prevents the proposed upper volume bound. The uncorrected inequality remains an additional hypothesis. |
| Integral divisorial transposed fibers with properly meeting residual lci curves and a two-dimensional tangent-system image have bounded degree and bounded actual point objects. A conditional whole-point-family completion theorem follows. | [Source point object](work/source-point-object.md). | Pencil or higher-order systems, nonintegral fibers or contained residual components, and simultaneous control at additional common points remain. |

## Orbit and quotient control

For every \(\kappa\), bounded log pairs supply an ample completion of each given nef-big \(L\) with \(L^3\le\kappa\): some integral ample \(H\) satisfies \((H+L)^3\le C(\kappa)\). Szendrői's ample orbit theorem and a Hodge-index lattice ellipsoid give the fixed-variety orbit result. Algebraicity of the relevant period maps supplies uniformity over all \(X\):

\[
\#\bigl(\{L\text{ integral nef-big}:0<L^3\le\kappa\}/\operatorname{Aut}(X)\bigr)
\le N(\kappa).
\]

Thus a bounded-cube sequence escaping in a fixed marking is, after a subsequence, an actual automorphism orbit. Its normalized limit has zero cube and zero Chern pairing. The earlier Enriques example with \(\eta=6\) is now explicitly organized into two numerical automorphism orbits. Its irrational limit still has no birational NQC weak decomposition.

For a free quotient \(p:Y\to X\) of degree \(n\), write \(P\) for the numerical deck-group image and \(M=p^*\Lambda_X\). The norm gives

\[
n\Lambda_Y^P\subseteq M\subseteq\Lambda_Y^P,
\qquad
F_X=F_Y|_M/n,
\qquad c_X=c_Y|_M/n.
\]

Bounded sources give bounded group order and finitely many source tensors. Arithmetic finite-subgroup conjugacy and the displayed lattice sandwich then give finitely many quotient tensors. Rank one turns the primitive positive generator into an ample selector. Arithmetic conjugacy is used only to identify numerical data; it is not assumed to preserve the nef cone or realize a geometric conjugacy.

The separate finite-stabilizer method bounds actual norm polarizations in every quotient rank. It covers all source ranks at most two. At rank three with \(c_2\ne0\), it covers \(c_2\nmid F\); when \(F=c_2Q\), it also covers a definite or rationally split restriction \(Q|_{\ker c_2}\). Indefinite rationally anisotropic and rank-one quadratic restrictions remain outside that method. These are numerical residual sectors, not asserted counterexamples.

## Primitive geometry

For rank-one \(X\), with primitive ample \(H\), the actual curve condition

\[
\omega_C\simeq H|_C,
\qquad C\subset X\text{ nonempty and lci},
\]

gives a slope-stable rank-two bundle of determinant \(H\). Ordinary Bogomolov–Gieseker yields \(H^3\le4H\cdot C=8(p_a(C)-1)\). A bounded-genus existence theorem would therefore supply the required rank-one selector. Formal Chern data and complete-intersection curves do not provide this condition.

The logarithmic test uses an actual torsion-free extension \(0\to\Omega_X^1\to G_D\to\mathcal O_D\to0\) for a primitive effective divisor. It retains its exact Chern character without replacing it by a reflexive hull. With \(d=H^3\), \(c=c_2H\), and \(e=h^{2,1}-1\), uncorrected BMT would give \(d(3e-2c)\le2c^2\). The externally sourced corrected theorem instead adds \(3\mathsf C d\sqrt{4d^2+6dc}\), which permits large \(d\). Its valid positive consequence is

\[
h^{2,1}(X)\le1+\bigl(109080+9600\sqrt{2428}\bigr)\eta(X)
\qquad(\rho(X)=1).
\]

This is a source-dependent Hodge estimate in terms of the unknown volume, not a bound on that volume or a claim of the strongest such Hodge estimate.

The section route represents every rank-one member by a very general \(S\in|20H|\), with \(K_S^2=8000H^3\), canonical divisibility \(20\), and an actual smooth extension. It proves \(H^2(X,\Omega_X^1(40H))=0\) for every ample \(H\), in any Picard rank, and records the section multiplication maps governing extension defects. Sufficiently high sections on one fixed threefold have a unique extension direction and remain extendable under all small deformations; their large canonical degree alone cannot establish nonextendability. Fixing the divisibility prevents that Veronese increase from being mistaken for primitive-degree escape.

## Actual source completion

The inherited bounded-parameter sector retains the complete actual ideal-kernel hypotheses and \(1\le b\le49\). For an integral divisorial transposed fiber \(S_x\), its torsion line is \(\omega_{S_x}\otimes\lambda_x^{-1}\), where \(\lambda_x\) is nef. If no component of the residual lci curve \(C_x\) lies in \(S_x\), source tangent directions produce actual flat limits \(C_x\cup A_v\) with bounded Hilbert polynomial. Nodal conormal positivity bounds the constituent Euler characteristics. A two-dimensional tangent-system image then gives \(H^2S_x\le K^2\) by Hodge index; the residual curves and full special point objects are bounded in the original parameter frame as well.

Every additional common point whose full gradient degeneracy scheme has codimension two has the same \(b\). Its bounded flat-limit curves and cohomology jump constrain its polarization \(L_x\), but boundedness of \((Y,L_x)\) after changing identifications does not imply a simultaneous bound for \(H^2L_x\). The completion theorem retains that simultaneous bound, or uniqueness of the distinguished common point, together with integral divisorial fibers, no contained residual component, and a nonpencil tangent system at every other nonflat point.

The unclosed alternatives are now explicit: tangent systems composed with a pencil or requiring higher-order motion; nonintegral divisorial fibers or residual components contained in them; uncontrolled additional common-point polarizations; or a divisorial node locus lying generically in the reducible-curve boundary. The cohomological exclusions constrain the residual-free pencil case and the additional polarizations without constructing an unbounded sequence.

## Retained initial reduction

* [Numerical twist](work/numerical-twist.md) gives an explicit quartic spectral factor at every Picard rank and an attained optimized spectral value quantitatively equivalent to \(\eta\). Its deformation invariance uses the pinned spectrum theorem. [Twist selection](work/twist-selection-obstruction.md) shows that the optimized geometric value is not a derived invariant and that universal positive-twist quasi-unipotence fails.
* [Real nef boundary](work/real-nef-boundary.md) identifies birational NQC weak decomposition, finite rational-nef presentation, and numerical real effectivity for a nef class under the accepted input. A nonzero cube-zero class satisfying them forces a fibration; a bare real limit need not satisfy them.
* [Birational upgrade](work/birational-upgrade.md) gives bounded movable section rings on birationally bounded smooth sources. Rank one makes their divisors ample; higher rank retains the choice of nef chamber.
* [Finite-cover descent](work/finite-cover-descent.md) supplies the group-order bound, norm estimate, and numerical-kernel reduction used above. [Quantitative positivity](work/quantitative-positivity.md) isolates the integral exponent obstruction to direct large-volume reuse of the supplied semiampleness jet construction.

## Next direction

1. Construct bounded-genus primitive subcanonical curves or their actual rank-two bundles. This would bound the rank-one volume without a conjectural stability inequality.
2. Control the smooth-extension locus at fixed canonical divisibility, retaining actual syzygies, multiplication maps, and extension compatibility rather than only surface Chern numbers.
3. Improve the third-character estimate for the distinguished logarithmic sheaf using its actual extension structure. The generic corrected BMT error is too large.
4. Close the specified point-object alternatives, especially tangent pencils and simultaneous control at extra common points, or obtain a general period/chamber selector for bounded birational presentations.
5. Convert finite quotient tensors or bounded polarization orbit counts into an equivariant nef selector in higher rank. Arithmetic conjugacy alone does not perform this conversion.

These are research choices rather than additional requirements on a continuation. Metric, arithmetic, general-existence, and counterexample routes are also being explored in the expanded team. Their unfinished findings are not included among the completed results above.

## Organization and verification

The root entry was reread in full on continuation and again at Owner's request. Owner directed the main agent to act as research lead and delegate more aggressively, with up to 32 concurrent agents and at most three levels including the root. The expanded third batch uses route leads and focused child branches; the root coordinates, integrates dependencies, and chooses subsequent directions.

The first batch is recorded in commit `17c1367`. This page consolidates the six completed second-batch notes and retains their explicit hypotheses. Proof-note checks cover the relevant source statements and focused algebra; documentation checks cover links and formatting. No independent mathematical audit is claimed. The universal selector bound and an actual infinite deformation family are both still absent, so the research objective remains incomplete and active.
