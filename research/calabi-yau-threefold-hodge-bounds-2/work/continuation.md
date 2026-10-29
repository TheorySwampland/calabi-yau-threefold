# Active residual-source handoff

Date: 2026-10-28. Batch baseline: 8620a6a. **The goal is active and the unrestricted Hodge-bound proposition remains unresolved.** Owner's current instruction is to continue until the weekly remainder is about 1%, then finish the natural batch, pause the goal and check every subagent.

The recorded official account/rateLimits/read snapshot at 2026-10-29T01:32:11Z reports 94% used in the 10080-minute weekly window, or about 6% remaining. Root monitors this pending threshold; work continues now. A natural batch may finish before the threshold, and further research continues while the remainder is still above it. Do not substitute an older quota reading for this current status.

The live read-only monitor is PTY session 8976, running uv run python /tmp/lacia-weekly-quota-monitor.py. It reads the official endpoint every two minutes, writes only the sanitized quota state to /tmp/hodge-current-weekly-quota.json, and exits when weekly use reaches 99%. Root must poll the live session and distinguish a running observation timeout from completion. A stale state file is not a terminal signal. After the threshold and natural batch completion, root pauses the goal and confirms that all subagents have stopped.

Read [ENTRY.md](../ENTRY.md) in full when resuming, then [result.md](../output/result.md) and [residual-source-route.md](residual-source-route.md). The latter is the current detailed synthesis. [source-production-route.md](source-production-route.md) and [global-repair-route.md](global-repair-route.md) preserve the preceding batches. The three supplied papers retain their accepted status under [input authority](../input/README.md). All new deductions await separate mathematical review; structural artifact checks do not certify them.

The target remains an absolute Hodge bound. Movable-volume, admissible-adjoint and polarized-adjoint bounds are sufficient routes, not stronger replacement objectives. No unbounded-Hodge source family has been constructed.

## Main completed change

* **The nonnormal three-generator surface remainder is closed.** [The actual fractional-pencil theorem](nonnormal-ruling-descent.md) gives $r\le19$, contrary to $r\ge122$, from the true restriction-space budget. [The independent rank-jump theorem](nonnormal-incidence-production.md) produces an actual point or line projection of codimension at most two contracting the source prime, with degree at most six. Neither needs a morphism from the nonnormal divisor to the smooth incidence surface. Lower-dimensional defects and growing generator count remain. The [reduced conductor square](conductor-square-production.md) is a structural construction in this closed sector, not a new surviving gate.
* **A supplied noncanonical quasi-étale target is enough.** [The strengthened theorem](quasietale-target-production.md) needs only an actual finite quasi-étale $X\to S$, normal noncanonical $S$, and finite ordinary $\pi_1(X)$. It allows arbitrary source Picard number and needs no minimizing-pullback or polarization descent. It bounds the whole degree, finite fundamental-group order and integral movable minimum, giving birational and Hodge boundedness. Actual boundedness of every original small model is not asserted.
* **The arbitrary admissible carrier preserves the whole source.** [The general theorem](hodge-carrier-production.md) requires both final integral nef-big classes and the actual small ample trace. It proves source-prime noncontraction, split injections of source $H^2,H^3$ into the carrier's intersection cohomology, the exact degree-two restriction kernel, and a linear bound for the full source Picard number. Full Hodge control still needs a middle-cohomology or source-Chern estimate.
* **Unequal all-crossing nodal overlap is fully paid.** [The weighted geometry](weighted-overlap-production.md) gives the old asymptotic gap without equal weights and makes every curve-exceptional prime visible. Its [Hodge companion](hodge-carrier-production.md#the-actual-unequal-weight-nodal-overlap) retains all curve genera, controls the source Chern pairing and gives a direct full Hodge bound. The controlled attachment forest extends only the gap theorem automatically.
* **The same canonical degeneration compares middle Hodge numbers.** [The central comparison](rational-inventory-production.md) proves $IH^3(Y)\hookrightarrow\operatorname{Gr}_3^W H^3_{\rm lim}(B)$ in the actual crepant Calabi–Yau degeneration. It yields a direct endpoint Hodge comparison with every exceptional-prime and class-group cost retained. It is not a general frontier-Hodge claim.
* **The new minimum changes the adjoint gate.** [The attained invariant](adjoint-endpoint-generation.md) is $\beta=\min\operatorname{vol}(K_T+M)$ with $M$ integral nef-big; the adjoint need not be nef. Bounded $\beta$ implies source Hodge boundedness. At a secondary-normalized minimizer, $\dim\phi_{|M|}\le2$, and either $M^3<27$ or a moving degree-at-most-three surface pencil occurs. Small $M^3$ alone has not supplied a bound for $\beta$.
* **Growing canonical order on the retained positive-width ladder is excluded.** [The marked-width theorem](section-loss-production.md) permits arbitrary smooth dominating refinements and subsequent smooth crepant small modifications. Both final nef conditions force a linear objective floor above the actual point objective, even with arbitrarily many centres and growing section loss. A genuinely changed polarization, exceptional weighting, ring or non-dominating model is still possible.
* **Finite contact collision has an actual source operation.** [The contact theorem](contact-degeneration-production.md) bounds the minimal elliptic residue of any smooth generic ordinary quadruple curve by $g\le1$ and discriminant degree at most $24$. Its stated clean ample-half-branch scope gives explicit projective crepant contractions, hence cannot occur at Picard number one. The raw nonminimal collision, higher jet data and full source inventory remain.
* **One actual quartic surface sector is bounded.** [The discriminant theorem](quartic-discriminant-production.md) makes the actual $P_0=0$ image $1/4$-lc and rationally factorial and its discriminant eigenmodules acyclic. Under the additional actual Du Val and nef-big anticanonical hypotheses, normality controls nonnef roots, the square-root gap contradicts the source jet surplus, and the source is Hodge bounded. Those surface hypotheses are not inferred from $1/4$-lc.

## The completed surface scope

The closed sector is the retained smooth strict Picard-one source with ample free primitive minimum, $V\ge730$, $r\ge122$, $c_2H<V+24$, three quadratic generators, and one parameter curve of degree three or four whose full inverse cycle is one reduced prime $D\equiv H$ of generic degree two. The earlier degree-five-through-seven construction and normal/line/conic exclusions retain their scopes.

For a general actual primitive inverse prime, a true budget
$$
\dim(W+tW)\le r+4g-4
$$
gives $r\le8g-5$ in the finite-fundamental-group case. This does not produce the required prime, nonconstant parameter or restriction-space identity for every higher-generator module.

The conductor square gives a finite $S_2$ intermediate model with exact source conductor $\mathcal O_X(-D)$ and an integral Cohen–Macaulay conductor surface. It retains $H$ and $R_1$. It does not transfer the old linear presentation, prove flatness, normalize the conductor surface or extend the field involution. Those properties are not needed to close the stated surface sector.

## The new adjoint normalization

Define
$$
\beta(X)=
\min_{\substack{T\text{ smooth projective birational to }X\\
M\text{ integral nef-big}}}
\operatorname{vol}_T(K_T+M).
$$
Birkar volume DCC gives an actual minimizer and Birkar–Zhang gives a universal birational multiple. The comparison is only
$$
1\le\beta(X)\le\mu_{\rm adj}(X).
$$
No equality or reverse linear bound has been proved.

Minimize $a=M^3$ among the minimizers. The actual point operation $M'=\pi^*M-E$ preserves the complete adjoint ring and lowers $a$ whenever it is nef-big. Thus $a>1$ forces $\epsilon(M;x)<1$ at every point. The resulting alternative is
$$
a<27
\quad\text{or}\quad
1\le M^2S\le3,\quad h^0(T,S)=2,\quad MS^2=0
$$
for an actual complete connected moving surface pencil in the large-$a$ branch. The pencil is not asserted free.

Any integral nef decomposition $M=P+Q$ with $P$ nef-big and $Q$ nonzero gives strict $\beta$ descent. The remaining wall is failure of nefness of the needed subtraction, not failure to make its adjoint nef. At a normalized minimizer the first system has image dimension at most two, so universal unscaled generation is not a viable next premise.

Small $a$ leaves $\operatorname{vol}(K_T+M)$ uncontrolled. The new invariant is a sufficient source-boundedness route; no absolute upper bound is proved.

## Exact direct Hodge control

For any smooth admissible model with the same small ample trace,
$$
h^{1,1}(X)+r_L\le2\,417\,113\,856\,\nu+46\,080,
\qquad \nu=L^3,
$$
where
$$
r_L=\#\operatorname{Supp}K_T^\Omega
-\#\{\text{carrier divisors contracted to points}\}\ge0.
$$
The carrier's source $H^3$ has no source-prime loss. This does not alone bound $IH^3$ of the carrier.

For the actual all-crossing unequal-weight nodal presentation, with the original small terminal Gorenstein trace,
$$
c_2(X)H\le c_2(T)L\le12\nu+36,
$$
$$
IH^3(Z)\simeq H^3(X)\oplus\bigoplus_iH^1(C_i)(-1),
$$
and
$$
\boxed{s(X)\le4\,834\,228\,288\,\nu+93\,888-2r_L.}
$$
The earlier disjoint-centre estimate remains valid in its smaller scope with its own sharper constant. Arbitrary rational attachments, nonnodal/triple intersections and unrestricted infinitely near centres still need their Chern comparison.

The retained high-volume estimate on its residual source minimum remains
$$
s(X)<36\,243\,581\,184\,\mu(X)^{3/4}.
$$
The primitive-endpoint volume comparison uses one factor, $\mu(X)\le C_3\mu(B)$, without an accumulated chain-length cost. No uniform bound for the endpoint parameter has been proved.

## The direct primitive inventory

For the same actual canonical central fibre $Y$ and smooth endpoint $B$, the new comparison is
$$
s(X)\le s(B)+\operatorname{def}_{\rm Cl}(Y)
+\sum_E(1+q_{\rm geom}(E)).
$$
It controls central $IH^{2,1}$ by the endpoint; it does not bound the endpoint, class-group defect, rational-prime count or nonrational irregularity sum. A separately chosen Wilson endpoint is not automatically this $Y$.

[The primitive absorption theorem](primitive-geometry-production.md) gives $N\le K_E^2-5$ only for the actual entire common-point fibre, supplied projective relative flops and resulting smooth del Pezzo surface. It does not manufacture a common target for an arbitrary inventory. The negative section of a point-contracted $\mathbb F_1$ need not admit a projective isolated flop.

## Produced model and retained gate

| Route | Actual new output | Remaining gate |
| --- | --- | --- |
| [Small adjoint image](point-relocation-production.md) | If $A^3\le B$ and $|A|$ is birational, a bounded smooth representative carries $Q=K+6P$ with both $Q,Q-K$ nef-big and bounded $Q^3$ | Produce birationality or the sufficient actual section count; fewer sections, lower-dimensional image and a proper field remain |
| [Whole conductor base](conductor-finite-model-production.md) | Intrinsic bounded Segre defect $\delta$, total Rees multiplicity at most $\delta$, actual finite normal image, and compatible canonical modification with $P^3=V-\delta$, $P^2K\le3\delta$, ample integral Weil $K+7P$ | The finite normal image itself need not be canonical; new $P$-null extraction, index and middle intersection cohomology remain uncontrolled; no absolute volume descent |
| [Positive-width ladder](section-loss-production.md) | Every covered final pair $L=nM-jK$, $L-K$ has $L^3\ge(V-6)/(56+40\sqrt2)$, even after arbitrary dominating refinements and smooth crepant small changes | A successful minimum competitor must leave the retained-polarization ladder; zero width and other fibre types are separate |
| [Cubic source cycle](cubic-cycle-production.md) | Normal-jet matrix removal contracts spectral-subcritical negative blocks; two moving-polar criteria give effective norm models and exclude reverse B, hence Hodge bounds | General critical curves, nonnegative polar degree, failed polar discrepancy bounds and surviving spectral blocks |
| [Cubic finite contact](contact-degeneration-production.md) | Everywhere ordinary odd contact is excluded with ample half-branch; generic quadruple contact has $g\le1$, minimal discriminant degree at most $24$; the clean scope gives actual crepant contractions; odd-contact genus is charged to discriminant multiplicity | Raw nonminimal collision and jet data, singular/nonample contact, full-trace inventory and source-invariant transfer through the canonical endpoint |
| [Quartic discriminant](quartic-discriminant-production.md) | For the supplied canonical weak-del-Pezzo actual target with $P_0=0$, $2p-\delta\le C\sqrt{p+1}$ or an original-field quadratic intermediate; the source jet surplus makes the sector Hodge bounded | Produce/control $P_0$, a suitable actual target or coefficient vanishing outside this surface class |
| [Quartic point removal](transfer-threshold-production.md), [companion](quartic-threshold-ray.md) | All positive ordinary point planes on the smooth common cover contract equivariantly; all four source maps, the same $D_X$ and canonical-volume bound survive with finite base locus | No uniform $\tau_{\rm pt}$; remaining curve genus, full conductor, negative canonical fixed-part intersection and singular or non-plane rays |
| [Supplied finite target](quasietale-target-production.md) | $e|\pi_1(X)|\le N_J$ and $\mu_{\rm mov}(X)\le N_JM_J$ with no polarization descent | Produce the actual finite noncanonical quasi-étale target; the proof does not create a common frame |

For the positive-width ladder, the unscaled order is $j\le3$. The stronger cube floor $V-96$ belongs only to the original intrinsic or stated crepant-small model; it is not transported across arbitrary noncrepant refinements. The valid general floor uses both final nef conditions. It already exceeds the actual point objective when $V^{1/4}\ge1600$.

For the quartic point operation,
$$
(M^{\rm pt})^3=M^3+\sum_Pb_P^3
\le m_3^3\operatorname{vol}(\mathscr L).
$$
The cumulative charge has no multiplicative stage factor. The new finite-base system is nef, not necessarily generated. Its norm still pushes to the original $D_X$. No comparison $\tau_{\rm pt}\ge\tau$ is asserted for arbitrary choices of MMP.

The cubic weighted operation requires the full source trace, including represented primes above higher target centres. A block with spectral radius at least one does not prove nonconstant sections exist. Complete pole removal and reverse-B exclusion are separate until the stated moving-polar criterion supplies both.

## Current next construction

1. Use the new $\beta$ normalization to control its canonical-volume contribution or the actual degree-at-most-three pencil's integral nef wall. Do not demand unscaled generation at a normalized minimizer.
2. Control the produced primitive endpoint and the remaining exceptional/class-group inventory directly. The new middle-Hodge comparison removes one unknown but leaves genuine divisor costs.
3. Address lower-dimensional normalization defects, larger parameter loci and growing generator count. The completed three-generator surface branch no longer needs a ruling lift.
4. Produce a different actual source class, weighting or model when pursuing a global adjoint competitor. Growing canonical order on the same positive-width all-line polarization is already excluded, including arbitrary dominating refinements.
5. Remove the remaining cubic spectral obstruction, control nonminimal collision/jet data, or transfer the complete source invariant through the actual clean-contact contraction. Generic companions cannot replace the full trace above higher target centres.
6. Control the quartic fixed part, actual target/coefficient data outside the supplied canonical weak-del-Pezzo sector, or the remaining transfer threshold after the produced point-plane removal.
7. Produce a useful finite target or common frame. Once an actual noncanonical quasi-étale target exists, the finite-fundamental-group Hodge sector is closed without a descended minimum.

These are research choices, not additional requirements that every continuation must complete. The optional October middle-Hodge premise remains unadopted and unused. The new central comparison has its own proved Calabi–Yau/semistable argument and does not adopt that premise.

## Record boundary and ownership

The current batch is based on 8620a6a. Its [frozen manifest](residual-source-route.md#frozen-mathematical-manifest) contains seventeen new mathematical paths; together with the three synthesis records the scoped batch has twenty paths. The preceding batch's one authorized old mathematical backslash correction was already committed at the baseline; it is not a current editing authorization. This batch makes no old mathematical-file changes.

Synthesis owns only [residual-source-route.md](residual-source-route.md), [result.md](../output/result.md), and this handoff. Root owns the exact scoped commit, remote synchronization and one aggregate link/format/manifest pass. Synthesis makes no commit and spawns no children. Do not create an extra note for an unchanged no-result or repeat an old proof audit.

Preserve concurrent repository work. Do not reset, check out, clean, move or stage another unit's changes. Work only in the active unit and temporary directories; registered predecessor Hodge and research-cache sources are read-only. Concurrent deformation-finiteness contents are excluded.

## Workspace and depth

The active unit is /Users/Reiko/Project/Research/calabi-yau-threefold/research/calabi-yau-threefold-hodge-bounds-2. Exploration agents must not read AGENTS2.md or modify AGENTS.md.

The maximum is thirty-two concurrent agents and three levels including root: root is level one, a lead is level two, and its specialist is level three. Level-three specialists must not spawn. Further specialization returns to root for capacity and depth coordination.

After interruption, reread ENTRY.md and this active record. The current pending quota instruction controls the eventual pause. A completed natural batch alone does not pause the goal while the latest monitored weekly remainder remains above the requested threshold.
