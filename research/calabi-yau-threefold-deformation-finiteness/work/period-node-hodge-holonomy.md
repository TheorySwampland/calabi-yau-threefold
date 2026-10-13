# Hodge characters match across a vanishing-energy collar

Date: 2026-10-14. This proves scalar compatibility for actual degenerating polarized variations, even when symplectic transitions between component frames diverge. It forces the finite-edge Hodge assignment in the [zero-outer constant-side pattern](period-constant-zero-outer.md). The exterior Hodge-degree budget remains feasible: a real parabolic Higgs chain realizes that budget without prescribing its integral monodromy.

## Chern identity

Let \(A\) be an oriented annulus and \((L,h)\) a Hermitian holomorphic line bundle on it. Write \(D_h\) for its unitary Chern connection, \(F_h\) for its curvature, and \(c_1(L,h)=iF_h/(2\pi)\). Give both boundary circles their boundary orientations. If \(H_1,H_2\in\mathrm U(1)\) are their Chern parallel holonomies, then

\[
H_1H_2=\exp\!\left(-\int_A F_h\right)
=\exp\!\left(2\pi i\int_A c_1(L,h)\right).
\tag{1}
\]

Every complex line bundle on an annulus is topologically trivial. In a unitary trivialization write \(D_h=d+\eta\). Parallel transport is multiplication by \(\exp(-\int\eta)\), and Stokes proves (1). Changing the trivialization does not change either side. In particular,

\[
|H_1H_2-1|\le 2\pi\int_A|c_1(L,h)|.
\tag{2}
\]

This is an identity for the actual Chern connection. No limiting flat identification, integral lattice, or bounded symplectic transition enters its proof.

## Degenerating variation

Suppose polarized real variations of weight three and Hodge numbers \((1,1,1,1)\) on smooth punctured curves converge on the components of a stable source limit after independent real symplectic normalizations. Fix one node. For a small component cusp cutoff \(\delta\), let \(A_{j,\delta}\) be the annulus between its two cutoff circles on the smooth curve.

For the top Hodge line, the curvature identity is

\[
c_1(E_j^{3,0},h_j)=\mu_{3,0,j}\ge0.
\tag{3}
\]

Consequently, if

\[
\lim_{\delta\to0}\limsup_{j\to\infty}
\int_{A_{j,\delta}}\mu_{3,0,j}=0,
\tag{4}
\]

then (1) implies that the limiting cusp Chern holonomies on the two components are inverse.

Equation (1) is unconditional for a Hermitian line on an annulus. Equation (4) is an analytic input when applying it to a sequence. For actual horizontal period maps in the present fixed Hodge type, the [Schwarz and collar-area estimate](period-component-energy.md#stable-source-metric-and-energy-conservation) supplies it: Higgs energy is bounded by a fixed multiple of hyperbolic area, and the area outside component cusp cutoffs is \(O(\delta)+o_j(1)\). An independently constructed collection of component VHS does not itself supply (4), or a smooth sequence to which (1) applies.

For fixed \(\delta\), smooth component convergence gives convergence of the Hodge metrics and Chern connections along the cutoff circles. Real symplectic changes of frame identify these metric line bundles and preserve their Chern holonomies, even if the frame changes diverge.

The same conclusion holds for every Hodge line. Its Chern curvature is the signed difference of the energy measures of its neighboring Higgs arrows. The absolute value is bounded by their sum, so the existing total collar-energy estimate applies.

## Finite-node character

Assume both limiting component node monodromies have finite order. Let their period-action eigencharacters on one Hodge position be

\[
\lambda_\pm=e^{2\pi i\alpha_\pm},
\qquad 0\le\alpha_\pm<1.
\]

After a finite local cover, each limiting period map extends across the puncture with a pure polarized limiting flag. Upstairs its Hodge metric is smooth and positive at the origin. Descending gives cusp Chern parallel holonomy \(e^{-2\pi i\alpha_\pm}\). Equivalently, the [period-action phase convention](period-actual-finite-cluster.md#phase-convention) gives a coarse holomorphic frame of squared norm \(|t|^{2\alpha_\pm}\) times a smooth positive factor.

Equation (1), with the limits in (4), proves

\[
\boxed{\lambda_+\lambda_-=1,\qquad
\alpha_++\alpha_-\in\mathbf Z.}
\tag{5}
\]

This matches characters on the same Hodge position. It does not identify limiting Hodge lines in one flat vector space, and does not assert the flag continuity missing from the plane-swap calculation. A mismatch by a primitive sixth root would force the collar energy modulo integers to approach \(1/6\) or \(5/6\), contradicting (4).

## Root Hodge assignment

Use \(F=\langle w,d\rangle\), \(F^\perp=\langle r,c\rangle\), and \(A=WD\) from the [plane calculation](period-constant-gluing-defect.md#plane-calculation). The pair leaf has tuple \((W,D,A^{-1})\), nonconstant middle plane \(F\), and constant outer plane \(F^\perp\). Its top character at the finite \(A^{-1}\)-node is one.

The proposed root limit \((A,I,A^{-1})\) is constant. Equation (5) forces its top character under \(A\) to be one. The one-eigenspace of \(A\) is exactly \(F^\perp\). Thus an actual degeneration forces root outer plane \(F^\perp\) and middle plane \(F\). No common limiting symplectic frame is needed for this conclusion.

At the root's other node, the limiting matrix is \(Q=A^{-1}\). The [explicit root flag](period-constant-zero-outer.md#root-normalization) gives middle \((2,1)\)-character \(e^{2\pi i/6}\). If the exterior node is finite, its four weights must therefore be

\[
(0,5/6,1/6,0).
\tag{6}
\]

The exact exterior node \(Q^{-1}\) has sixth-power logarithm with negative rank-one primitive form. Any nonzero rank-one limit under symplectic conjugation has the same negative sign. The [nilpotent criterion](period-node-sign.md#nilpotent-criterion) excludes it in a pure polarized component. Its unipotent part must disappear, so the exterior limiting node is finite and (6) applies.

## Exterior energy budget

The full ten-puncture family has outer energy \(1\) and middle energy \(4\), by its [Hodge restriction](period-new-parabolic.md#hodge-restriction). The proposed constant-side tree contributes outer energy zero and middle energy \(7/6\). Thus any actual exterior subtree must have

\[
\sum_v a_v=1,\qquad
\sum_v(a_v+b_v)=\frac{17}{6},\qquad
\sum_v b_v=\frac{11}{6},
\tag{7}
\]

where \(a_v=\operatorname{pardeg}E_v^{3,0}\) and \(b_v=\operatorname{pardeg}E_v^{2,1}\).

These numbers are consistent with a single component carrying one MUM point, four conifold points, and the finite node with weights (6). An explicit parabolic Higgs model exists on any sphere with these six distinct points.

Let \(q\) be the finite node and \(K_{\log}=\mathcal O(4)\). Give its Hodge lines the following ordinary bundles and weights; all other parabolic weights are zero.

| Hodge position | Ordinary line | Weight at \(q\) | Parabolic degree |
| --- | --- | ---: | ---: |
| \((3,0)\) | \(\mathcal O(1)\) | \(0\) | \(1\) |
| \((2,1)\) | \(\mathcal O(1)\) | \(5/6\) | \(11/6\) |
| \((1,2)\) | \(\mathcal O(-2)\) | \(1/6\) | \(-11/6\) |
| \((0,3)\) | \(\mathcal O(-1)\) | \(0\) | \(-1\) |

Choose

\[
\alpha:\mathcal O(1)\longrightarrow\mathcal O(1)K_{\log},
\qquad
\beta:\mathcal O(1)\longrightarrow\mathcal O(-2)K_{\log},
\tag{8}
\]

with divisors respectively the four conifold points and \(q\). Symplectic parabolic duality determines the other outer arrow.

For the finite-node check, put \(t=u^6\). An arrow from weight \(k_s/6\) to \(k_t/6\) has coefficient, relative to \(du/u\), transforming with character \(k_t-k_s\). Regularity relative to \(du\) requires positive order congruent to that difference modulo six. Thus \(\alpha\), from weight zero to \(5/6\), may have nonzero coarse logarithmic coefficient; its upstairs coefficient has order five. The middle arrow, from \(5/6\) to \(1/6\), requires a coarse zero; its chosen simple zero gives upstairs order two. Both residues vanish upstairs, as required for finite monodromy.

At the four conifolds only the middle residue is nonzero. At the MUM point both arrows have nonzero residue. The three proper terminal Higgs subbundles have parabolic degrees

\[
-1,\qquad-\frac{17}{6},\qquad-1.
\tag{9}
\]

They are negative. As in the [existing chain stability argument](period-higgs-realization.md#stability), a destabilizing Higgs subbundle can be specialized under the Hodge grading, and the generically regular chain leaves only these terminal sums. Hence the parabolic Higgs bundle is stable.

The tame harmonic correspondence and the [real symplectic duality argument](period-higgs-realization.md#real-structure-and-polarization) give a real polarized CY-type variation with these degrees and local types. Its outer and middle energies are \(1\) and \(17/6\).

This establishes scalar feasibility, including the signed finite Hodge characters. It does not identify the resulting monodromy with the actual exterior restriction, produce an integral lattice, or construct a smoothing of the constant-side tree. The separate [rank-one collar theorem](period-constant-zero-outer-exclusion.md) excludes the displayed constant-side tree by its unipotent edge, despite this feasible scalar exterior budget.
