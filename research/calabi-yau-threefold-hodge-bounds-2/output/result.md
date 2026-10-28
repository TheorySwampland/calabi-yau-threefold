# Adjoint minimum and resolution charge

Date: 2026-10-28. **The unrestricted Hodge-bound proposition remains unresolved, and the goal is active.** This batch constructs a valid birational adjoint minimum, produces a bounded Cartier-rank endpoint with exact remaining charges, and sharpens the actual field and deformation gates. No counterexample has been constructed. New deductions await separate mathematical review.

Owner's earlier quota pause was completed and explicitly superseded by the renewed exploration request. This checkpoint contains only the current batch from 610b294; separately assigned next-batch work is excluded.

## Target and authority

The target is an absolute $B$ with $h^{1,1}(X)+h^{2,1}(X)\le B$ for every smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$.

[ENTRY.md](../ENTRY.md) and [input authority](../input/README.md) govern the work. [adjoint-route.md](../work/adjoint-route.md) gives the detailed current synthesis; [continuation.md](../work/continuation.md) records its resume boundary. The preceding [model](../work/model-route.md), [remainder](../work/remainder-route.md), and [feedback](../work/feedback-route.md) records preserve earlier results. The optional external October rank premise remains separate from the three adopted inputs.

## A valid birational adjoint minimum

[The new invariant](../work/adjoint-minimum-production.md) is
$$
\mu_{\rm adj}(X)=\min\{L^3:T\text{ smooth projective birational to }X,\quad
L,\ L-K_T\text{ integral nef-big}\}.
$$
The minimum is attained. Both nef-big conditions are essential; generally $K_T\ne0$ on these models.

The complete system $|6144L|$ is generated and birational, of image degree $6144^3L^3$. Therefore an absolute bound for this minimum would give the established birational-model and source-Hodge bound.

For every admissible pair, [the section theorem](../work/adjoint-covering-curve.md) proves
$$
\boxed{36h^0(T,L)\ge3L^2A+LA^2+A^3>L^3,\qquad A=L-K_T.}
$$
At an actual minimizer,
$$
\boxed{A^3<729,\quad\text{or covering curves have }AC\le2,
\quad\text{or moving prime surfaces have }A^2S\le35.}
$$
These are adjoint degrees. Neither the original source's section atomicity nor its growing covering-curve floor transfers automatically.

Admissible extraction genuinely lowers $L^3$, but the canonical gap $\delta=L^3-(L-K_T)^3$ grows under every point extraction. In its stated high-volume range, the initial source construction gives $\mu_{\rm adj}<13V^{3/4}$ while creating $\delta>3V^{3/4}$. Further point extractions and the stated nonpositive-canonical-degree curve operations cannot cross that scale. A gap-reducing operation remains unproduced; this is not a proof that the global minimum is unbounded.

## Cartier rank is bounded at an endpoint, but source Picard rank is not

[The Heath–Brown–Wilson application](../work/picard-theorem-bridge.md) produces an actual further contraction of the small ample model to a canonical Gorenstein model $Z$ with Cartier $\rho(Z)\le13$, when the second-Chern functional is nonzero.

For the composite crepant resolution $F:X\to Z$,
$$
\boxed{h^{1,1}(X)=\rho(Z)+t(F)+\operatorname{def}_{\rm Cl}(Z).}
$$
The exceptional-prime count and the rank of $\operatorname{Cl}(Z)/\operatorname{Pic}(Z)$ remain uncontrolled. A small contraction replaces lost Cartier rank by precisely the same class-group defect, leaving second intersection cohomology unchanged. The original ample polarization does not descend through a nontrivial further contraction.

[The deformation comparison](../work/cartier-picard-hodge.md) also shows that smoothing preserves the Cartier Picard rank of the original small model, and nearby projective deformations cannot reduce its central Cartier classes. [Hyperplane fixed cohomology](../work/hyperplane-cartier-monodromy.md) includes the non-Cartier source contributions; it is not a bound for Cartier rank.

## A maximal partial smoothing is actual

[The coloop construction](../work/coloop-partial-transition.md) resolves exactly the obstructing node classes and smooths the remaining partial target. If $b$ counts node coloops modulo the nonordinary span and $r$ is the full exceptional homology-span rank, its smooth Calabi–Yau endpoint $W$ satisfies
$$
\rho(W)=\rho_{\rm Cartier}(Y)+b,\qquad
h^{2,1}(W)=h^{2,1}(X)+\tfrac12\sum(\mu+n)-r.
$$
The Picard decrease $r-b$ is maximal among the stated smoothable partial contractions over fixed $Y$. [The transition budget](../work/picard-transition-budget.md) bounds the nonordinary span and nodal relation nullity in terms of the Hodge gain. Long circuit rank, coloop count, and Cartier rank remain uncontrolled, even if an additional middle-Hodge bound is assumed.

## The birational canonical case is concretely produced

[Lowering the original jet order by five](../work/birational-canonical-core.md) produces a birational system for $m\ge216$, with the same minimum trace $H$, zero-irregularity generic surface, and canonical volume below $25V^{3/4}$. Its complete canonical adjoint field is the entire source field.

[The full adjoint-image calculation](../work/birational-adjoint-image.md) retains the effective canonical boundary and its intersection budget. It does not produce a smaller source class, fibration, or contraction of that whole boundary. Thus the earlier birational alternative is an actual geometric case, not something removed by the low-degree quotient bounds.

## Proper Noether fields require actual hidden symmetry

[The finite-symmetry theorem](../work/proper-noether-field.md) describes the actual standard Picard-one source of finite fundamental group on its universal étale cover. A socle-compatible linear frame gives a proper field exactly when its stabilizer exceeds the original deck group.

A four-frame with such hidden symmetry always gives a proper invariant selector of degree FOUR. Degree two suffices only when the invariant middle Artinian piece is nonzero. No additional frame symmetry is universally produced. A simply connected source with trivial polarization- and volume-preserving automorphism group blocks every proper output of this construction.

[The normal-image study](../work/normal-noether-image.md) and [frame rigidity](../work/normal-image-frame-rigidity.md) prove that a finite flat normal-quintic presentation from a smooth source must have degree one and volume five. Nontrivial normal intermediate presentations are nonflat. Their incidence has dimension at most 101, which is not a bound for the entire source deformation space. In the actual section pencil, the flat central image is generally a nonreduced multiple, so pointwise normality does not supply a favorable degeneration.

## A bounded RC target model still leaves branch data

[The RC canonical-surface theorem](../work/rc-canonical-surface.md) treats a geometric generic image of general type with $p_g=q=0$. It produces an actual birational target model with ambient dimension at most 1000 and degree at most 7425, and a rational subfield of source degree at most 29700.

The source map remains rational. The theorem separately identifies the branch intersection needed to bound the actual canonical-image genus; no uniform upper bound for that branch degree or finite original-source realization is proved. Ruled and Kodaira-dimension-zero generic images are outside this particular construction.

## The precise ample ordinary-point cubic configuration is excluded

[The new surface argument](../work/branch-ray-field-change.md) proves that a non-Galois cubic RC map cannot have ample half-branch bundle when **all** its branch singularities are a nonempty finite set of ordinary non-klt points of multiplicity at least six, with smooth tangent plane curves. The corrected adjoint is automatically nef and big, contradicting the established contact theorem.

The earlier conditional negative-ray assertion was valid; its antecedent is now empty in this exact class. Additional lower-multiplicity ordinary points are outside the current theorem, as are nonordinary and positive-dimensional singularities. No field change is claimed for the excluded configuration.

## A stated singular finite endpoint is repaired

[The equivariant criterion](../work/equivariant-crepant-endpoint.md) shows that invariant volume need not yield an invariant small-resolution chamber. [The cyclic construction](../work/singular-finite-endpoint.md) nevertheless gives a smooth crepant quotient for a nodal Cartier-$K$-trivial model admitting a projective smooth small source resolution, when a volume-preserving $C_4$ acts on it, its central $C_2$ fixes every node with tangent action $-\mathrm{Id}$, and that subgroup is free on the regular locus.

Blowup followed by the central quotient gives a smooth $K$-trivial model; the residual quotient is then resolved crepantly. With the stated actual polarization and section space, rounding gives integral movable volume at most $V/4$ on the new field. The action and polarization hypotheses are not universally produced, and no automatic source-Hodge transfer is asserted.

## Actual graded deformations have further restrictions

[The single-generator line-conductor theorem](../work/quadratic-field-selector.md) proves local persistence of that actual conductor curve and quadratic multiplication defect. Every irreducible smooth ample-polarized family through such a source has no quadratically normal fibre. It does not claim unchanged conductor structure at every remote fibre.

[The two-generator theorem](../work/linear-defect-source.md) bounds the actual surface cycle over the reduced conductor by $2r-4<V$, giving individual crepant contractions and excluding that cycle in Picard number one. The thick conductor is not identified with this cycle.

[The flag study](../work/flag-smoothing-production.md) proves that the specified projective unprojection pencil remains reducible and records actual second-order restrictions. Affine polygon cones remain smoothable; extending the smoothing to the specified projective completion imposes a different size bound. These results do not settle the full flag-threefold lift.

Shifted $\beta_{1,3}$ still means total-degree-FOUR ideal relations. Cubic annihilator relations are allowed, and algebra-generator degree is a separate issue.

## Remaining general step

The unresolved quantities are the adjoint minimum and canonical gap, the exceptional-prime/class-group charge at a bounded-Cartier-rank endpoint, actual proper field and branch data, and an admissible integral graded lift.

The external [October top-form rank consequence](../work/conditional-top-form-hodge-bound.md) remains conditional on an unadopted premise and controls only $h^{2,1}$; it does not close the Picard charge. No current theorem depends on it. The requested absolute Hodge-sum bound is not proved, and the active exploration continues in the separately assigned next batch.
