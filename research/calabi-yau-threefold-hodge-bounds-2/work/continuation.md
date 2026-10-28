# Continuation record

Date: 2026-10-28. This production-focused continuation started from d8741b3. The unit's full entry was reread, and the original uniform Hodge-sum proposition remains unresolved and active. Read [the current result](../output/result.md) for the concise mathematics, [production-route.md](production-route.md) for this batch's exact scope and contribution, and [team-route.md](team-route.md) for the preceding batch.

All new deductions retain the authors' status of pending separate mathematical review. No independent audit of the three supplied papers or earlier unchanged proofs was assigned.

## Main new result

* [cubic-residual-bound.md](cubic-residual-bound.md): for $e\le M$ to an RC field, canonicality of the normalization of the **original smooth source** in the normal closure bounds source birational/Hodge type, closure canonical volume, and general-type closure/intermediate geometric genera in terms of $M$. The proof identifies the invariant canonical ring with the source branch-adjoint ring and produces a nonextracting canonical $K$-trivial source model mapping finitely to an RC quotient. In degree three the condition is exactly klt $(X,B/2)$ for the reduced double-cover branch $B$. A canonical model of the closure alone does not satisfy the hypothesis.
* [low-chern-extraction-selection.md](low-chern-extraction-selection.md): for the actual nonfibred minimum selector $V=H^3\ge730$, primitive quartic count $w$, and $\delta=(2V-c_2H)/4$, set $\Delta=\delta-2w$. Then $\Delta\ge3$ and $11V\le656\Delta+6536$. The actual weighted-adjoint fixed/base corrections $a_L,\gamma_L\ge0$ give $\lambda=\Delta-a_L-\gamma_L\ge-10$ and $V\le160\max\{\lambda,0\}+1624$. This enlarges the previously bounded-$\delta$ sector without free-selector, coordinate-lci, projection-degree, or target assumptions. It does not replace $e\le12+\delta$ by a bound in $\Delta$ or $\lambda$.
* [generic-fibre-support-production.md](generic-fibre-support-production.md): an actual rational pencil with general-type generic surface canonical volume $v$ has a graph model whose fifth relative canonical system is birational, with image degree at most $750v$ and ambient dimension at most $105v+30$. Relative canonical volume is at most $6v$. Thus bounded intrinsic generic-surface volume gives birational and Hodge boundedness despite arbitrary extraction. Selecting that bounded-volume pencil is still missing.
* [canonical-orbit-field-descent.md](canonical-orbit-field-descent.md) and [canonical-orbit-moduli-descent.md](canonical-orbit-moduli-descent.md): a base-defined degree-$d$ map of the appropriate generic fibre onto a geometrically uniruled image gives the actual new subfield $R=K_0C^H$ with $[F:R]=d$. For finite fundamental group it is an RC degree reduction when $d<e$. A rational general-type surface fibration with a base-defined quadratic complete canonical or pluricanonical map to a geometrically uniruled surface gives a new uniformly Hodge-bounded class, independently of an original RC-map degree. Hyperelliptic curve applications are inherited.
* [optimized-cover-selection.md](optimized-cover-selection.md): a relative degree-three non-Galois projection in the cubic canonical-pencil setting produces a second rational cubic target. The strict source's canonical representation excludes a shared quadratic resolvent; the common closure is $S_3\times S_3$. Its third quadratic cover has $p_g\ge2$ and yields the actual nonzero reduced integral movable divisor $D=((t_1t_2)^2)_\infty\le B_1\mathbin\triangle B_2$, with $\kappa(D)\ge1$. Nonbig $D$ gives a fibration; bounded big volume gives the inherited movable-volume bound. The relative projection and the residual volume are not controlled universally.
* [cubic-field-geometric-escape.md](cubic-field-geometric-escape.md): $\rho(X)\le4$ and infinite $\operatorname{Aut}(X)$ imply the existing uniform bound $B_0$. The new rank-four step produces a negative-$c_2$ prime by orbit-sum section growth, then a rational nef big $c_2$-null class. It closes the prior virtually cyclic cubic-field residual. Finite automorphism groups and higher-rank dynamic sectors remain open.

The new source-volume, generic-fibre, and canonical-normalization conclusions are stronger than Hodge boundedness where they give birational boundedness. Do not describe their sufficient data as automatically available or as equivalent to the original Hodge question.

## Sharpened residual and priority

The first gap remains universal map production: no uniformly bounded RC covering degree is proved. Once such a degree is bounded, a source escaping the new normalization criterion must have noncanonical normalization over the original $X$. In the cubic case the reduced half-branch pair is non-klt, and its bad valuations have centres of codimension at least two on smooth $X$.

The leading next direction is to ask whether an optimized or minimum-degree map admits an **actual degree-reducing operation at such a maximal singularity**. This is an unproved research direction, not an established Noether–Fano reduction. Target resolution alone does not change the field or remove intrinsic extraction.

The other main residual is quantitative. An unbounded source sequence must have $\lambda\ge(V-1624)/160$ for $V>1624$, and also $\Delta\ge(11V-6536)/656$. A useful next step must control this remaining adjoint-curve residue, select a different integral class, or select a rational pencil of bounded intrinsic generic-surface volume. Merely varying the fixed selector pencil cannot do so.

For the cubic field swap, the third quadratic cover need not itself be a cubic normal closure over an RC lower field. Its improved auxiliary volume therefore does not automatically contradict the lexicographic degree/closure-volume minimum. That minimum is attained, but no uniform upper bound or unbounded sequence of optimized minima is known.

## Supporting mechanism and obstruction

| Route | Completed advance | Remaining limitation |
| --- | --- | --- |
| [Branch production](normal-closure-branch-production.md), [local constraint](normal-closure-local-constraint.md) | Bounded-degree globally finite maps between smooth CY3/RC3 models have uniformly controlled closure branch singularities and volumes. A normalizer-inertia pattern produces an actual smaller cyclic RC quotient. | The finite smooth source class was already Hodge bounded. No finite smooth model or useful inertia pattern is supplied universally. On a saturated target, the divisorial complement of the full finite smooth locus is $D_{\mathrm{mix}}$; additional codimension-two residue remains. |
| [Favorable-map locus](favorable-map-locus.md), [relation deformation](selector-relation-deformation.md) | An existing regular finite action with RC quotient extends over its smooth equivariant Kuranishi fixed germ. Exact codimension and selector multiplication/base-ideal lifting tests are obtained. | No favorable seed action, suitable relation, or intersection with every deformation component is proved. All-orders relation criteria retain their stated base and transversality assumptions. |
| [Kulikov boundary](kulikov-boundary-charge.md), updated [period](persistent-period-geometry.md) and [chain](persistent-relation-geometry.md) notes | Smooth semistable Kulikov germs, including those obtained after finite base change, have nonnegative BCOV charge. Compact-completion bounds now allow these extra boundary fibres without a negative-slope budget. A selected cDV fibre needs only its stated $6h$ error. | Uniform logarithmic base complexity and universal smooth Kulikov production remain absent. A relative MMP can create terminal singularities. |
| [Cubic invariant Hodge control](invariant-hodge-control.md) | The connected canonical-pencil base has $(g,d)=(0,1),(0,2),(1,3)$. A transcendental parabolic-conductor formula removes generic divisor classes and constant fibre summands. | The source Gysin contribution $a(X)$, nonconstant conductor, and Picard number remain unbounded. The base-curve list does not bound curves in the pencil's base locus. |
| [Covering correspondence](covering-correspondence-descent.md) | Full cycle trace is generically finite and its degree divides the opposite degree. A strict-CY genus-three hyperelliptic incidence-order-two example has no nonconstant rational quotient identifying all conjugate pairs. | Full trace dimension is automatic, but the image may be birational to the source rather than RC. Finite incidence and a unique fibrewise involution do not force descent. |
| [Selector pencil](selector-pencil-support.md) | Every pencil of a section-atomic nef-big selector has general-type generic surface; its base curves exhaust a Grassmannian connected Hilbert component on the fixed source. | Embedded base-curve deformation does not change the trace class or lower its volume. |
| [Primitive endpoint](primitive-endpoint-selection.md) | Separatedness excludes a new normal klt $K$-trivial endpoint in an isotrivial polarized $\mathbf Q$-Gorenstein family. The explicit principal Rees cone has ordinary discrepancy $-2$, and its relative log MMP returns the product. | Non-isotrivial inverse transitions are not produced. The smooth-del-Pezzo type-II path budget uses the inherited gain table and creates no inverse step. |
| [General theorem bridge](global-theorem-bridge.md) | A proper tangent subsheaf with numerically trivial determinant cannot exist on a finite-fundamental-group strict CY3. Direct generalized-log-CY fibrations on a smooth $K$-trivial source have no horizontal effective boundary for a Stein-degree theorem to control. | These obstruct the proposed direct bridges; they do not exclude other foliations or auxiliary varieties, and do not enlarge the already bounded infinite-fundamental-group sector. |

The mixed-sheet and fixed-rank-evaluation attempts produced no new bounded sector and no extra note. The former leaves an uncontrolled common contact multiplicity in the actual divisor correspondence; the latter reconstructs maps of degree equal to the original selector volume. Do not count these as successful production.

## Provenance and scope update

The core identities $\kappa_{\mathrm{exc}}=\kappa(D_{\mathrm{mix}})\le\kappa(L)=\kappa(B_L)$, finite target saturation, and exact graph trace formula remain valid in their stated scope. The given numerical semiampleness, abundance, and generalized MMP results are adopted directly. The prior unit already had the movable-volume reduction, local Milnor estimate, nonnodal transition budget, and bounded-algebraic-endpoint theorem.

The degree-four arbitrary-closure counterfamily still rules out bounding every rational-map closure from degree alone. Its source already has a degree-two rational quotient. It does not obstruct optimized map selection, the new finite-smooth-map bound, or the canonical-normalization theorem.

Three handoff distinctions matter:

* The former rank-four cyclic residual is now closed. Narrow continuation notices were added to the older dynamic notes, and the historical row in [team-route.md](team-route.md) links the new proof.
* The old trace paragraph in [covering-family-production.md](covering-family-production.md) was narrowed: all cycle coordinates retain transcendence degree; RC geometry of their image remains the obstacle.
* A shared-resolvent volume tie in the precise strict-CY cubic swap is excluded by its canonical representation. Do not retain the purely field-theoretic tie as an actual source obstruction.

The prior input unit and research-cache attempt retain their recorded evidence status and remain read-only. No new Hodge table or counterexample to the original proposition has been produced.

## Immediate research target

1. Investigate actual degree reduction at a bad codimension-at-least-two branch valuation of an optimized map, retaining the singularity and field hypotheses.
2. Control the residual weighted-adjoint quantity $\lambda$, or produce a smaller integral movable class from its growth.
3. Select bounded intrinsic generic-surface volume or control the actual parity pole divisor after a valid cubic field replacement.
4. For a direct Hodge route, bound the remaining cubic conductor, source divisor contribution, and Picard number. For a transition route, produce the required compact completion and primitive endpoint.
5. Retain finite-automorphism sources, especially nonfibred Picard number one, and higher-rank dynamic sectors explicitly. No completed theorem covers all of them.

## Research team and workspace

Owner authorized aggressive delegation with at most thirty-two concurrent agents and three levels including root. This batch used fourteen two-agent research teams, one independent theorem-route agent with no child, one synthesis helper, and root: at most thirty-one agents in total. Mathematical leads have finalized their reports; use live collaboration status before restarting or reassigning a route. Independent audits remain minimized.

Write only within this unit and temporary directories. The authorized prior unit and research-cache attempt are read-only. Other research tasks can edit and commit other units concurrently; stage and commit only this unit's paths. Do not read AGENTS2.md or modify AGENTS.md. The synthesis handoff edits are confined to the current result, this continuation, production-route.md, and the two authorized narrow changes in team-route.md; no commit was made by the synthesis helper.

Before continuing after an interruption, reread this unit's ENTRY.md in full. This record preserves the active task and does not mark the research goal complete.
