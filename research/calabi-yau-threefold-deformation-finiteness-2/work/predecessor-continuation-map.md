# Continuation provenance

Date: 2026-10-28. Scope: targeted retrieval for the seventh/eighth continuation, not a proof audit or exhaustive novelty search. The frozen [predecessor route map](predecessor-route-map.md) is unchanged. Authority and evidence status remain those of [input/README.md](../input/README.md): predecessor `8fd695b4692cba500887221f9a827c61d0c0cb93` and cache `3849a09b2b61bb6bf30c028093dedc8b27f6e213` are research records, generally retaining their stated pending-review status.

## Reflection chamber

The exact retained mechanism is [quotient-cone-action.md][cone-action], “Properness in the cone interior,” Lemma 1 and Corollaries 2–3: an integral group preserving one pointed full-dimensional convex cone acts properly on its interior; its reflection mirrors are locally finite; an integral interior point can avoid every mirror. “Proof of Theorem A” folds that point into each actual nef chamber and proves it is ample with unchanged cubic and Chern values. Theorem A concerns one fixed smooth deformation class with one transported generic nef cone. Its reflections are the actual small Wilson reflections.

[general-semiample-reduction.md][semiample], “Rational boundary descent,” supplies a different retained termination argument: a rational generic-nef class can be reflected into the actual nef cone by strictly decreasing positive integral height. The cache [deformation-nef-spectrum.md][nef-spectrum], §§2–5, supplies the geometric cubic-preservation explanation and unchanged-bound deformation saturation; it explicitly distinguishes the small Wilson action from arbitrary flop or surface-root actions.

No exact predecessor was located for boundedness across unrelated threefolds having finitely many integral cubic forms when their big walls consist only of point-divisorial walls or integral cubic-reflective zero-cube type-III walls. In the current argument, replacing the fixed generic nef cone by a cubic Hodge-index domain, removing point-divisorial walls through Hessian degeneracy, and using the full stated reflection arrangement are the added steps. Properness, mirror avoidance and chamber folding themselves should be credited to the retained record.

## Punctured ADE tube

No exact predecessor was located for a punctured-base ADE tube, caps with vanishing integral \(H^1,H^2\), and one fixed embedded seam giving finitely many integral restriction profiles.

The nearest retained obstruction is [primitive-tale-torsion-transport.md][torsion-transport], “Exterior polarization divisibility and extra one-cycles,” equations (18)–(19). It identifies exterior torsion and the divisibility of the restricted primitive polarization as possible carriers of a core obstruction; it does not bound them. [primitive-elliptic-cap-root.md][cap-root], “The boundary square,” glues a particular matching pair of integral degree-two classes using Mayer–Vietoris and injectivity from \(H^1\) of the boundary being zero. This is a divisibility obstruction in the special saturated elliptic model, not a finite-profile theorem.

The subsequent current extension allowing nonzero cap \(H^2\), with finitely many local integral diagrams and outer faces, also has no matching predecessor in the targeted search. In particular, no old finite-profile classification through \(\operatorname{Ext}^1(P,C)\), compatible-lift shears and the residual finite \(\operatorname{Ext}^1(P,\ker c)\) group was located. This is separate from the retained closed-tube root-invariant vanishing already recorded in the first map.

## Normal support and nef shift

No exact predecessor was located for

\[
S\text{ normal integral Cartier in smooth }Y,\quad K_Y\simeq\mathcal O_Y,
\quad H\text{ very ample}
\quad\Longrightarrow\quad S+3H\text{ nef},
\]

via generation of \(\operatorname{Jac}(S)\otimes\omega_S(3H)\).

The closest old Jacobian-surface statement is [general-crepant-exceptional-boundary.md][crepant-boundary], equations (EB13)–(EB16). For its actual integral exceptional del Pezzo surface, it uses

\[
0\longrightarrow T_D\longrightarrow T_Y|_D
\longrightarrow\mathcal I_J\otimes\omega_D\longrightarrow0
\]

and the special Jacobian-support description to prove cohomology vanishing after negative canonical twists. It neither treats an arbitrary normal Cartier support nor gives the uniform nef shift. The old first-jet calculations elsewhere concern different cone or tautological bundles; they are not an earlier statement of this result.

## Unpolarized metric extraction

Two already recorded metric conclusions must remain distinct from the new extraction target.

* [primitive-diameter-escape.md][diameter], main theorem and “Vanishing curvature and an unpolarized orbifold limit,” already proves bounded primitive degree from bounded **normalized** diameter and \(0<c_2(X)H\le C\). It uses unpolarized Chen–Donaldson \(L^1\)-flat orbifold compactness, codimension-four energy exclusion and a quotient-contact-filling obstruction. The bounded Chern intersection is essential to that route's vanishing-energy argument.
* [analytic-route.md][analytic], “A valid conditional metric bridge,” handles Ricci-flat metrics in an **integral** ample class with bounded diameter. Bishop–Gromov already bounds the polarization volume; Liu–Székelyhidi or Donaldson–Sun then supplies projective embeddings. It is not a theorem for arbitrary volume-normalized real classes. [primitive-energy-escape.md][energy], “Critical-energy compactness,” separately records that finite diffeomorphism types bound the primitive cube when the free second cohomology has rank one, after extra hypotheses yield smooth compactness.

No exact predecessor was located extracting a general normalized unpolarized GH limit into one fixed proper finite-dimensional analytic deformation family and then obtaining finitely many primitive cubes. The old material does not supply the missing passage from algebraicity of individual tangent cones to such a global family.

The live isolated-smooth-link route using Junsheng Zhang `2407.07382` also has no matching citation or argument in the pinned work searched here. In particular, the proposed combination of analytic isolated-limit germs, a Mayer–Vietoris bound \(b_2(Y)\le1\), a rational Kähler ray and projectivity is not contained in the old low-Chern flat-orbifold proof. This records the boundary of retrieval only; the current metric-to-analytic hypotheses and proof have not been audited.

## Record

The relevant precise locations were sent to `general_existence_input`, `adapted_ade_period`, `point_object_moduli` and `metric_global_extraction`. No predecessor file, frozen map, status/source file or repository instruction was edited, and no commit was made.

[cone-action]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/quotient-cone-action.md
[semiample]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-semiample-reduction.md
[nef-spectrum]: https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/deformation-nef-spectrum.md
[torsion-transport]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/primitive-tale-torsion-transport.md
[cap-root]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/primitive-elliptic-cap-root.md
[crepant-boundary]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-crepant-exceptional-boundary.md
[diameter]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/primitive-diameter-escape.md
[analytic]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/analytic-route.md
[energy]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/primitive-energy-escape.md
