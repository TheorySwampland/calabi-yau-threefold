# Predecessor map for the live route

Date: 2026-10-28. Scope: targeted research-memory retrieval, not an independent proof audit. This note records exact overlaps and nearby failed mechanisms so that retained results are not relabeled as new. A statement that no matching predecessor was located describes the search, not an exhaustive novelty claim.

## Authority

The authority order is that of [input/README.md](../input/README.md). Physics Atlas #56 remains the highest authority; the three supplied OpenAI papers are accepted within their original hypotheses. The predecessor and cache attempt are research records, to be used with their recorded evidence status.

All old-unit references below mean commit `8fd695b4692cba500887221f9a827c61d0c0cb93`. All cache references mean commit `3849a09b2b61bb6bf30c028093dedc8b27f6e213`. Most relevant old notes label their arguments complete or derived while explicitly awaiting independent mathematical review. This retrieval does not upgrade that status. The cache's latest continuation supersedes historical open boundaries where it expressly says so.

The main exact rediscoveries are the integral specialization calculation, finite integral polarized periods of finite free quotients of a fixed source, and equality of Kuranishi actions for automorphisms with the same action on middle cohomology.

## Integral smoothing and canonical section

**Retained integral theorem.** [smoothing-integral.md][smoothing-integral], “Integral central cohomology,” “Specialization image,” and “Vanishing-cycle quotient,” equations (4), (6)–(9), already prove for the stated projective Stanley–Reisner smoothing

\[
H^4(Z,\mathbf Z)=\mathbf ZH^2\oplus A,
\qquad A\otimes\mathbf Q=W_2H^4(Z,\mathbf Q),
\qquad
\operatorname{im}(\operatorname{sp}_4\text{ modulo target torsion})=\mathbf Z\overline{H^2},
\]

and

\[
\operatorname{tors}V^4_{\mathbf Z}
\cong\operatorname{tors}\operatorname{coker}(\operatorname{sp}_4).
\]

The central weight-two kernel is saturated; the specialization image need not be. In Picard rank one, with \(H=jh\), the note already gives \(j\mid12\), \(j^3\mid d\), and the quotient \(\mathbf Z/(d/j)\) when smooth-fiber \(H^4\) is torsion-free. The Chern-class image has order divisible by \(d/\gcd(d,12)\), exactly that order under the same torsion-free hypothesis. Primitivity of the central hyperplane class is not transferred to the smooth fiber.

**Retained failure of a general torsion shortcut.** The same note, “Unbounded torsion under edgewise subdivision,” equation (13), constructs actual smoothable Stanley–Reisner spheres whose smooth fibers are quintics with \(H=kh\),

\[
\operatorname{tors}V^4_{\mathbf Z}=\mathbf Z/(5k^2),
\qquad
\operatorname{ord}[c_2]=k^2/\gcd(k^2,10).
\]

Their unpolarized deformation class is fixed and \(c_2H=50k\) grows. Thus the example does not settle the fixed-low-Chern branch. “Monodromy separation” already distinguishes unchanged specialization torsion under ramified base change from the scaling of the integral \(N^3\) index by the cube of the ramification degree.

**Retained primitive counterexample.** [smoothing-cotangent.md][smoothing-cotangent], “Primitive counterexample,” gives an actual primitive Picard-one degree-13 smoothing with \(c_2H=58\); the Chern image in the free specialization cokernel has order 13. Neither \(c_2\) nor \(12c_2\) extends integrally. Gorenstein, Cohen–Macaulay and semi-log-canonical central fibers do not supply a perfect relative tangent extension. The note does not exclude every possible universal multiple in the primitive case.

**Nearby surface obstruction.** [primitive-canonical-surface.md][canonical-surface] constructs smooth simply connected surfaces with primitive very ample \(K\), \(c_2-K^2=12\), and unbounded \(K^2\). Their pencils violate the ambient primitive-divisor inequality and hence exclude a Picard-one CY extension. Its continuation [primitive-small-chern-bundle.md][small-chern-bundle] also supplies stable rank-three bundles with \(c_1=0,c_2=12\). These are surface comparisons, not CY counterexamples.

No matching predecessor was located for the current all-admissible-\((d,c)\) odd-unimodular canonical-section lattice construction, the fixed-multiple circle-link calculation, or the explicit \(md\) Gysin denominator in a complete Lefschetz pencil. Those claims should be distinguished from the retained specialization theorem above.

## Finite free action

**Exact retained period theorem.** [quotient-reflection-action.md][reflection-action], “Only finitely many integral periods occur,” equations (2)–(3), and “Extension to all finite free quotient groups,” already prove for one fixed strict CY3 \(Y\) with finite fundamental group that all its finite free strict quotients have finitely many full integral polarized \(H^3\) structures. With \(L=H^3(Y,\mathbf Z)/\mathrm{tors}\), deck order \(m\), and image \(P\) on \(L\), the proof is exactly

\[
mL^P\subseteq \pi^*H^3(Y/G,\mathbf Z)/\mathrm{tors}\subseteq L^P,
\qquad Q_{Y/G}=\frac1mQ_Y\big|_{\pi^*H^3}.
\]

The finite-image and bounded-order arguments are already included. The group and its order need not be fixed. The same note proves equivalence of finite geometric conjugacy classes, finite quotient isomorphism classes, finite quotient deformation classes, and bounded minimum ample cube in this fixed finite-\(\pi_1\) source setting.

**Exact retained Kuranishi statement.** [quotient-zero-period.md][zero-period], the proposition beginning “Two automorphisms of one strict Calabi–Yau threefold inducing the same action on \(H^3\),” explicitly proves that they induce the same action on the marked Kuranishi germ. Reflection lifts consequently have identical fixed germs and the listed period/Yukawa data. [quotient-hodge-isometry.md][hodge-isometry], “The local comparison with automorphisms,” equation (5), gives the detailed local-Torelli argument and the étale map from the reduced automorphism space to the finite Hodge-isometry space. Finiteness of the embedded fixed germs is therefore retained, not a new main theorem.

**Retained character subcase.** [quotient-lorentz-hodge.md][lorentz-hodge], “Freeness when the Euler characteristic vanishes,” equations (8)–(10), proves

\[
\operatorname{tr}(g|H^3)=2+2\operatorname{tr}(g|H^2),
\qquad H^3(Y,\mathbf Q)\simeq\mathbf Q^2\oplus H^2(Y,\mathbf Q)^{\oplus2}
\]

for an Euler-zero finite free action, and equality of its \(H^2\)- and \(H^3\)-kernels. This does not identify the kernels of the whole possibly infinite automorphism group.

**Retained numerical input and limitation.** [finite-quotient.md][finite-quotient], “Finitely many quotient forms,” already gives finite integral quotient cubic/Chern forms from finite covering forms, using arithmetic conjugacy and transfer. It explicitly refuses to replace arithmetic conjugators by holomorphic automorphisms. [quotient-cone-criterion.md][cone-criterion] gives finite-conjugacy, polyhedral-type, and finite-stabilizer sufficient criteria; averaging does not remove a nonzero Chern-null face. [quotient-hodge-isometry.md][hodge-isometry] closes the finite-generic-automorphism case and leaves the possibly infinite \(H^3\)-kernel unresolved.

**Retained orbit bridge and its equivariant refinement.** [quotient-global-period.md][global-period], “The period input,” already uses Szendrői for finite bounded-cube ample orbits on a fixed source. Proposition 1 proves that the automorphism image has finite index in the integral group preserving the actual ample cone and cubic, without a simple-connectedness hypothesis. Proposition 2 identifies finite subgroup conjugacy with bounded invariant ample cube. No exact fixed-\(G\) version was located for the current centralizer-orbit finiteness and its finite index in the restricted-cubic fixed-cone stabilizer. These are appropriately described as equivariant refinements of the retained orbit bridge, separately from the new selector criterion.

No matching predecessor was located for the current arbitrary-rank statement that finite integral cubic forms plus absence of nontrivial projective birational contractions imply boundedness, or its \(G\)-fixed no-nef-big-boundary version. The nearest [quotient-family.md][quotient-family] passage, “Replacement of the fibration step,” only observes finitely many positive-index components inside a rank-two argument with additional numerical input. The current cubic-only theorem is a substantive extension relative to the inspected record. An explicit uniform count across an \(\eta\)-bounded source family should likewise be separated from the retained qualitative fixed-source period theorem.

## Nodal contraction and transition

**Exact retained single-node obstruction.** [general-integral-endpoint-selection.md][integral-endpoint], “Primitivity is a target torsion question,” equations (5)–(7), already proves, for contraction of exactly one \((-1,-1)\)-curve \(C\),

\[
0\longrightarrow\mathbf Z/m\longrightarrow H^3(Y,\mathbf Z)
\longrightarrow H^3(M,\mathbf Z)\longrightarrow0,
\qquad m=\gcd\{D\cdot C:D\in\operatorname{Pic}(M)\}.
\]

The curve is primitive modulo torsion exactly when the kernel vanishes. Torsion-freeness on the smooth resolution does not remove target torsion; projectivity gives rational, not integral, surjectivity. “Chern divisibility across one ordinary flop,” equations (9)–(11), already gives

\[
\gcd(\operatorname{div}c_2,\operatorname{div}c_2^+)
=\gcd(\operatorname{div}c_2,2m),
\]

so return to the same deformation class forces \(\operatorname{div}c_2\mid2m\). No uniform bound on \(m\) follows there.

**Retained smoothing criterion in a narrower construction.** [general-symbolic-fiber-bound.md][symbolic-fiber], “Incidence criterion and persistent node,” equation (26), gives the exact nodal-coloop criterion for the specified anti-invariant small contraction: every nodal incidence column must lie in the span of all the others. Nonnodal widths impose no additional nonzero-coefficient condition. The note expressly leaves isolated counts, widths and primitive volume unbounded.

**Different integral invariant.** [period-vanishing-lattice.md][vanishing-lattice] identifies the trace gcd with the square of the vanishing-lattice index for full-rank groups generated by unit symplectic transvections on \(\mathbf Z^4\). [period-mum-content-counterfamily.md][mum-counterfamily] has nine positive primitive factors spanning the whole lattice but MUM cubic content \(4n^2\). This is an arithmetic countermodel, with no VHS or CY realization asserted. It must not be conflated with the torsion of an actual nodal contraction.

No exact predecessor was located for the current many-node torsion/free-relation separation theorem or spherical Euler-divisibility statement. [general-derived-selection.md][derived-selection], “A general spherical-curve obstruction,” already records the class \(\operatorname{ch}\mathcal O_C(-1)=(0,0,[C],0)\), the twist transvection, and large cohomological kernels from disjoint equal-class curves; it does not state the proposed Euler-divisibility conclusion.

## Singular support and fixed surface tangent

**Retained full special-object decomposition.** The cache [tangent-source-birational.md][source-birational], §3, equations (D9b), (D9f), already proves that outside the finite common-point set, the nonideal transposed point object is a sheaf in an exact sequence

\[
0\longrightarrow T_x\longrightarrow M_x
\longrightarrow I_{C_x}(-S_x)\longrightarrow0.
\]

Here \(S_x\) is the full effective Cartier divisorial part, \(C_x\) is the residual lci curve, possibly empty, and \(T_x\) is invertible on \(S_x\) and pure of dimension two. The nonflat locus has dimension at most one. No lower-dimensional torsion has been omitted. Section 8 leaves the support degree, torsion sheaf and all special-point-object bounds open; it restates the retained sufficient generator bound (D23). Its bounded-source conclusion is only birational boundedness under the full actual common-point kernel package and supplied \(b\le49\).

**Retained common-point Hessian input.** [general-common-point-source-constraint.md][common-source] treats the codimension-two full maximal-minor scheme of an actual nodal common-point equivalence and proves its spherical-bundle/Chern/deformation package. [general-common-point-trace-selection.md][trace-selection], equation (24), already splits the full connected Hessian bundle into globally generated isotropic factors. This concerns the common-point exceptional curve scheme; it is not the current noncommon divisorial-support theorem.

**Nearby failed movement mechanism.** [general-determinant-source-closure.md][determinant-source], “Positive normal degree does not force movement locally,” equation (23), constructs a smooth quasiprojective K-trivial neighborhood of an elliptic curve with \(N=A\oplus A^{-1}\), arbitrarily large \(\deg A=a\), and Hilbert germ \(\mathbf C[z_1,\ldots,z_a]/(z_1^3,\ldots,z_a^3)\). Positive normal directions alone need not move. This is a local comparison, not a compact CY realization.

No closer predecessor was located for the current smooth residual-free fixed-surface \(F^2\)/normal-subline bound, discriminant-Hessian mechanism, or extension to singular/reducible divisorial support. The cache's explicit unresolved support boundary is the correct starting point for those routes.

## Primitive Serre boundary

**Retained reflexive-hull lemma.** [general-small-wall-continuation.md][small-wall], “A source-curve obstruction,” equations (23)–(24), already applies to every nonempty pure locally Cohen–Macaulay curve \(\Gamma\) on a primitive rank-one source with \(H^0(\omega_\Gamma(-H))\ne0\). The reflexive hull of the extension has determinant \(H\), positive \(c_2H\le H\Gamma\), is stable, and gives \(H^3\le4H\Gamma\). Generic singular-reflexive Serre extension is therefore retained.

**Different nilpotent obstruction.** [general-determinant-source-closure.md][determinant-source], “Extension by the original bundle is always unstable,” equations (21)–(22), proves instability for every extension by positive copies of the particular determinant-zero Serre bundle. It also notes its nilpotent endomorphism \(e_0\eta\), so simplicity cannot be used. Its source is the degree-two involution construction; it is not the current odd-determinant ribbon setting.

No matching predecessor was located for the actual flat stable projective extension pencil \([a\cdot1+bn]\), its special exact sequence \(0\to F\to R_n\to\mathcal O_Z(2mH)\to0\), or the stated obstruction to point-only modifications smoothing \(R_n\) while retaining the section and reduced smooth support.

## Closed ADE tube and normalization

**Exact retained root-invariant step.** [primitive-closed-ale-quotient.md][closed-ale], “When the zero-invariant hypothesis is automatic,” equation (4), already proves that an actual closed product-quotient tube \((Y_R\times E)/G\) in a compact \(b_2=1\) Kähler threefold, with positive covered-elliptic polarization period, has \(H^2(Y,\mathbf R)^G=0\). The proof uses the negative transverse compact-support intersection form. The note then classifies a specified complete isometric product quotient and computes its Chern cost. It does not produce the tube or transport holomorphic curves to compact approximants.

**Retained integral boundary warning.** [primitive-tale-torsion-transport.md][torsion-transport], “Exterior polarization divisibility and extra one-cycles,” equations (18)–(19), isolates the exterior restriction index and extra torsion one-cycles that can absorb a core obstruction. Primitive ambient degree growth alone does not control them. [primitive-elliptic-cap-chern-torsion.md][cap-torsion] computes the boundary pairing as \(h\mathbf Z\) and forces complement Chern torsion in the special four-model quotient sector; it does not give the current general fixed-core normalization theorem.

No equivalent predecessor was located for the current package of finitely many closed ADE bundles over curves of genus at least one, intrinsic link-group bound on the free boundary restriction index, finitely many gluing kernels, and a uniformly nonzero controlled-core Kähler period forcing bounded normalized degree. The root-invariant argument above is retained; the general gluing/index conclusion is beyond the inspected record. This conclusion is a provenance distinction only, not verification of that new proof.

## Retrieval boundary

The search used pinned file lists, targeted text searches and the relevant theorem/obstruction sections, rather than importing the entire predecessor status. Exact hits were sent to the corresponding live route before this synthesis. No source, status, predecessor file or repository instruction was changed, and no new mathematical proof or independent certification is claimed here.

[smoothing-integral]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/smoothing-integral.md
[smoothing-cotangent]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/smoothing-cotangent.md
[canonical-surface]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/primitive-canonical-surface.md
[small-chern-bundle]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/primitive-small-chern-bundle.md
[reflection-action]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/quotient-reflection-action.md
[zero-period]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/quotient-zero-period.md
[hodge-isometry]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/quotient-hodge-isometry.md
[lorentz-hodge]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/quotient-lorentz-hodge.md
[finite-quotient]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/finite-quotient.md
[cone-criterion]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/quotient-cone-criterion.md
[global-period]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/quotient-global-period.md
[quotient-family]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/quotient-family.md
[integral-endpoint]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-integral-endpoint-selection.md
[symbolic-fiber]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-symbolic-fiber-bound.md
[vanishing-lattice]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/period-vanishing-lattice.md
[mum-counterfamily]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/period-mum-content-counterfamily.md
[derived-selection]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-derived-selection.md
[source-birational]: https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/tangent-source-birational.md
[common-source]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-source-constraint.md
[trace-selection]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-trace-selection.md
[determinant-source]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-determinant-source-closure.md
[small-wall]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-small-wall-continuation.md
[closed-ale]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/primitive-closed-ale-quotient.md
[torsion-transport]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/primitive-tale-torsion-transport.md
[cap-torsion]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/primitive-elliptic-cap-chern-torsion.md
