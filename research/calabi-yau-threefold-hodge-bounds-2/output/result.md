# Source production and Hodge control

Date: 2026-10-28. Batch baseline: f2a94a1. **The unrestricted Hodge-bound proposition remains unresolved, and the goal is active.** This batch produces one canonical degeneration to a birationally primitive endpoint for every source, extends a direct Hodge estimate to actual curve-and-point blowups, and bounds a new birational field sector through a genuine source-divisor contraction. New deductions await separate mathematical review. No unbounded-Hodge strict projective Calabi–Yau family has been constructed.

## Target and record

The target is one absolute bound for $s(X)=h^{1,1}(X)+h^{2,1}(X)$ on every smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. No polarization, fibration or degree bound is an input. Bounding a minimum volume is one sufficient approach, rather than a stronger substitute for this target.

[ENTRY.md](../ENTRY.md) and [input authority](../input/README.md) govern the work. [source-production-route.md](../work/source-production-route.md) contains the detailed synthesis, bounded-principalization lemma and eighteen-note mathematical manifest; [continuation.md](../work/continuation.md) records the active handoff. The preceding [global repair](../work/global-repair-route.md) retains its earlier results and scopes. Owner's historical quota pause was fulfilled and superseded by the renewed exploration instruction.

## One actual primitive endpoint requires one comparison factor

The [general canonical-degeneration comparison](../work/transition-endpoint-production.md) gives
$$
\boxed{\mu(X)\le C_3\mu(W),\qquad C_3=m_3^3\text{ universal},}
$$
whenever an actual projective degeneration has normal irreducible Gorenstein canonical $K$-trivial central fibre birational to $X$ and smooth general fibre $W$. The old isolated-singularity and smooth-total-space restrictions are removed. An integral Weil polarization on the produced central nef model gives an actual integral movable-big divisor in the original source field.

[Gross's endpoint construction with modern MMP inputs](../work/gross-primitive-endpoint-production.md) supplies one such canonical degeneration to some smooth birationally primitive endpoint $B$ for every source, after smooth source flops. An algebraic representative preserves the endpoint's smooth deformation type and minimum; primitiveness is not assumed to be deformation invariant. Thus
$$
\boxed{\mu(X)\le C_3\mu(B)}
$$
uses the constant once, without a factor growing with the number of intermediate contractions. No compression of every prescribed deformation zigzag is asserted.

The endpoint remains uncontrolled. It is not reduced to Picard number one, and a bound for its Hodge numbers would not by itself bound its minimum volume. The retained high-volume source estimate $s(X)<36\,243\,581\,184\,\mu(X)^{3/4}$ remains a parameter-dependent bound.

## An actual curve-and-point objective directly bounds the Hodge sum

[The direct-Hodge theorem](../work/direct-hodge-production.md) starts with an integral nef-big trace $H$ having its stated small crepant terminal Gorenstein ample presentation. It need not be a minimum. Blow up one disjoint union of smooth curves and points, and suppose both
$$
L=\pi^*H-\sum_i a_iF_i-\sum_j b_jE_j,
\qquad L-K_T
$$
are integral nef-big. After deleting zero $L$-weight centres, let $N$ count the remaining centres and put $\nu=L^3$. Then
$$
\boxed{s(X)\le3\,625\,470\,240\,\nu+57\,022-2N.}
$$
The new ample contraction is proved small. Every curve genus is retained, and an old $H$-null rational curve may itself be a centre. This is direct control by the supplied objective, without first bounding $H^3$.

For an arbitrary smooth admissible model, the separate estimate $c_2(T)L\le12\nu+36$ is also proved. It does not alone control source Hodge numbers when a divisorial contraction loses source classes. Overlapping or infinitely near presentations and control by the smaller residual cube $(L-K_T)^3$ alone remain outside the direct theorem.

## An actual source-divisor contraction bounds the birational field branch

[The contracted-prime theorem](../work/birational-divisor-production.md) retains a smooth strict Picard-one source with ample free actual minimum, $V\ge730$, $0\le c_2H\le2V$, fixed quadratic-generator count $g$ and fixed section codimension $k$. An actual unscaled subsystem of degree one through six has a uniformly Hodge-bounded source if it contracts a genuine source prime to a curve or point.

The new birational proof equates the complete pole rings of contracted source support and extracted target support. At large section count the latter is rigid, while a nonzero source prime at Picard number one is ample. The contradiction does not require that prime to be normal. A general birational subsystem contracting no source prime is not covered.

The [three-generator parameter construction](../work/conductor-parameter-production.md) proves total reduced parameter degree at most seven. Total degree five through seven produces an actual codimension-at-most-36 divisor-contracting subsystem, so both its proper and birational outputs are now bounded. In the remaining high-volume Picard-one surface sector, with $c_2H<V+24$, exactly one parameter curve of degree three or four remains, with one reduced nonnormal inverse prime
$$
D\equiv H,\qquad [\mathbf C(D):\mathbf C(Z)]=2.
$$
An actual lift $D\to S$ to the smooth ruled incidence surface would automatically be finite flat and force $c_2H=4V+36(1-p)$ with $p\le3$, contradicting $V\ge730$. That morphism lift is still unproduced. Lower-dimensional defects, higher-dimensional parameter loci and growing $g$ remain separate.

## Fixed codimension cannot reach the global adjoint minimum

[The retained-section lower bound](../work/third-system-descent.md#a-minimum-requires-growing-source-codimension) shows that every big Cartier class retaining a codimension-$k$ source subsystem with three-dimensional image satisfies
$$
\operatorname{vol}(D)\ge V/6-k-3.
$$
The existing actual point construction has $\mu_{\rm adj}(X)\le8V^{3/4}+32V^{5/8}$ for $V^{1/4}\ge1600$. Therefore a competitor at that minimum retaining the subsystem must have
$$
\boxed{k\ge V/6-8V^{3/4}-32V^{5/8}-3.}
$$
Fixed-codimension conductor systems cannot lower the global adjoint minimum at large $V$, even if a nef repair preserving their sections is found.

They still give actual field selections. [The first conductor adjoint](../work/conductor-global-generation.md) is big with complete volume between $V-24$ and $V-6$ and has a movable multiple of degree at most eight. Corrected systems now exist in every fixed canonical order for all reduced irreducible fibres, including rank-one conics; every proper output is bounded. No bounded order forces properness. The [bounded-principalization lemma](../work/source-production-route.md#a-bounded-whole-base-admits-bounded-principalization-data) also controls stages and coefficients for the whole fixed-$(k,g)$ base, but does not identify those coefficients with canonical discrepancies or prove nefness.

## Cubic and quartic source production

For the cubic field, [source-incidence removal](../work/horizontal-sheet-production.md) constructs an actual effective norm-boundary endpoint whenever its directed graph has no cycle, allowing intersections with the horizontal rigid divisor. All surviving centres lie in the actual source-pencil base locus; the remaining cycles are not controlled. Separately, [the exact global ordinary quadruple Type-B contact](../work/contact-source-transfer.md) is impossible when the half-branch class is ample and the four normal directions remain distinct along the entire projective contact curve. Generic contact with collisions, higher tangency and the nonample case remain.

For the quartic field, [normal-closure transfer](../work/normal-closure-source-transfer.md) now constructs an actual integral movable birational divisor $D_X$ on the original source. A finite relative MMP supplies a positive compatibility number $\tau$ such that
$$
\mu(X)\le\operatorname{vol}(D_X)
\le(\tau^{-1}+hm_3)^3\frac{\operatorname{vol}(\mathscr L)}h,
\qquad h=[\mathscr L:F]\le6.
$$
No uniform lower bound for $\tau$ is proved. The [fixed-source double-cover construction](../work/quotient-mmp-volume-transfer.md) shows why natural pushforward and bounded group order alone cannot remove this loss; it is not a counterexample to source-minimum or Hodge boundedness.

[The intrinsic quartic fixed-part theorem](../work/quartic-fixed-part-production.md) also produces a canonical finite generic-surface model and a reflexive algebra over the actual singular image when its pushed fixed part vanishes. A specified multiplication coefficient then decides a sufficient quadratic-subfield sector. Neither vanishing is universal, and finite-order changes or scalar absorption do not repair a positive retained fixed part while preserving the generated canonical frame.

[A ramified finite image](../work/ramified-target-section-bound.md) of the smooth Picard-one minimum source has an actual canonical Gorenstein Fano index cover and at most $39$ inherited first sections. This bounds the target section count independently of the source covering degree. It does not produce a successful common frame, and quasi-étale noncanonical uniruled targets remain outside this new estimate.

## Remaining direct Hodge and model requirement

[The full crepant inventory](../work/global-hodge-inventory.md) now has the exact formula
$$
h^{2,1}(X)=ih^{2,1}(Z)+\sum_Eq_{\rm geom}(E),
$$
including point-centred exceptional primes. Every exceptional surface is birationally ruled. The unpaid divisor inventory is therefore the class-group defect plus the number of rational exceptional primes. Neither that inventory nor the target middle intersection cohomology is bounded here.

[Weighted nodal whole-fibre repair](../work/null-fibre-production.md) produces both nef conditions, including at E5, for the specified intersecting and nonreduced ideals when the actual generated system and nef target adjoint are supplied. Those global inputs are not produced by the retained two-section pencil.

[Point-supported replacement](../work/high-weight-point-production.md) preserves the ordinary valuations at retained points, but comparison with the old canonical gap additionally requires every old point to remain and every ordinary weight to be at least its old value. [The nodal-overlap construction](../work/overlap-centre-production.md) retains a gap of at least $(1/4+o(1))V^{3/4}$ for its actual equal-weight connected curve blocks. Decreased point weights, relocation, and unequal or more singular overlapping centres are not excluded by these statements.

The remaining task is to control the primitive geometry or these direct Hodge contributions, and to produce the missing source-field and admissible-model operations in the birational, nonnormal and growing-generator cases. The optional October middle-Hodge premise remains unadopted and unused. This batch neither resolves nor pauses the fixed research goal.
