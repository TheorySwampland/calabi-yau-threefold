# Quota frontier handoff

Date: 2026-10-28. Focused batch baseline: f74f431. **The unrestricted Hodge-bound proposition is unresolved. The weekly quota threshold has been reached, and no new research branch may start in this batch.**

## Current stopping instruction

Owner instructed Lacia to continue until weekly remainder is about 1%, finish that natural batch, pause the goal and check every subagent. The official account/rateLimits/read observation at **2026-10-29T01:52:27.494380Z** reports **99% used, 1% remaining** in the 10080-minute weekly window.

The read-only quota monitor was PTY session 8976, running uv run python /tmp/lacia-weekly-quota-monitor.py, with sanitized state at /tmp/hodge-current-weekly-quota.json. It exited with code zero after that threshold observation. It is terminal; the earlier 94% and 95% snapshots are obsolete.

The current instruction is to finish only this focused natural batch. No new mathematical branch or child is authorized. Root owns the final scoped commit, synchronization, all-agent check and update_goal pause. **This handoff records the requested pause as pending those root completion actions, not as already applied.** An observation timeout or stale state file is not substituted for the confirmed terminal monitor result.

After a later explicit resume, reread [ENTRY.md](../ENTRY.md) in full, then [result.md](../output/result.md) and [quota-frontier-route.md](quota-frontier-route.md). The preceding [residual-source-route.md](residual-source-route.md) is committed in f74f431. All new deductions await separate mathematical review; the aggregate artifact pass is structural.

## Fixed target and accepted input

The target remains one absolute bound for $s(X)=h^{1,1}(X)+h^{2,1}(X)$ on all smooth strict projective Calabi–Yau threefolds. Volume minima are sufficient routes, not stronger replacement objectives. No unbounded-Hodge family has been constructed.

The three supplied papers retain the authority specified in [input/README.md](../input/README.md). The optional October middle-Hodge premise remains unadopted and unused. The established central intersection-Hodge comparison has its own Calabi–Yau semistable proof.

## The new main frontier

The attained polarized-adjoint invariant is
$$
\beta(X)=\min_{T,M}\operatorname{vol}_T(K_T+M),
$$
with smooth projective $T$ birational to $X$ and integral nef-big $M$. Minimize $a=M^3$ among its minimizers.

[polarized-adjoint-wall.md](polarized-adjoint-wall.md) closes the former large-$a$ degree-at-most-three pencil branch by producing an actual point with Seshadri constant at least one. The neutral point blowup preserves the complete adjoint ring and lowers $a$. It gives $1\le a\le26$.

[small-nef-adjoint-volume.md](small-nef-adjoint-volume.md) extends the point production to every effective nef-big divisor, including fixed, reducible and nonreduced representatives. The final result, superseding the intermediate $h^0(M)\le1$, is
$$
\boxed{M^3=1\quad\text{or}\quad
2\le M^3\le26,\qquad H^0(T,M)=0.}
$$
At cube one the point blowup has zero cube and is not a big competitor. Small $M^3$ alone has not supplied a bound for $\beta$; no actual family showing failure of such a bound is claimed. The old large-cube pencil wall is no longer a surviving task.

The general relation remains $\beta\le\mu_{\rm adj}$. [minimal-point-adjoint-geometry.md](minimal-point-adjoint-geometry.md) proves equality only if a global $\beta$-minimizer is actually presented by a simultaneous distinct-point blowup of a smooth Calabi–Yau model. Contracting all weights at most two produces both admissible nef-big classes and preserves the entire ring. Its secondary cube rises; the discarded-point count and retained canonical gap are not controlled by the present argument.

## Source Hodge and conductor change

| New mechanism | Achieved scope | Retained gate |
| --- | --- | --- |
| [Canonical-weight tower](source-chern-transfer.md) | Arbitrary smooth point/curve blowup tower, even overlapping or infinitely near, with final $L\sim_{\mathbf Q}\pi^*H-\lambda K$ and both nef-big conditions: exact source-Chern transfer and $c_2(X)H\le12L^3+36$ | Proportional weighting and actual final positivity are inputs; other weights can have negative correction |
| [Rational leaf](exceptional-chern-geometry.md) | Arbitrarily weighted disjoint rational leaves, each attached once to the all-crossing nodal core: $c_2(X)H\le(37/3)L^3+36$ | Nonleaf/intersecting attachments, triples, nonnodal and general infinitely near weights |
| [Growing generator](growing-generator-geometry.md) | Any projective surface normalization defect in the retained Picard-one minimum gives $r\le8g-5$ and $s(X)\le288g-179$ | No upper bound for $g$; lower-dimensional defects and $S_2$ remain |
| [Weighted normal geometry](primitive-quadratic-normal-bundle.md) | Smooth elliptic line-conductor, one quadratic generator: actual smooth double-cover ambient and, when $c_3(X)>-18H^3$, a negative normal quotient curve outside the conductor | No degree bound, field or model operation from that curve; worse conductor types excluded |
| [Canonical support](conductor-canonical-support.md) | In the source-prime-preserving remainder, all curve-centred canonical-modification primes are counted by an integral charge, at most $18\Delta+9\Delta^2$ | Point-centred rational squared degrees, their count, Cartier index and middle intersection cohomology |

The two Chern results give full Hodge bounds only with the same actual small terminal Gorenstein ample trace required by the existing carrier theorem. Their constants are respectively
$$
s(X)\le4\,834\,228\,288\,\nu+93\,888-2r_L
$$
and
$$
s(X)\le4\,834\,228\,304\,\nu+93\,888-2r_L,\qquad\nu=L^3.
$$
No bound for $\nu$ or universal presentation of a minimizer is supplied.

For generator growth, the theorem treats all generic ranks and all inverse prime classes; the nonconstant parameter and true restriction-space budget are produced in rank one. Every $g\le15$ is surface-free at $r\ge122$. The complementary regime has $g\ge(r+5)/8$ and remains possible. Normality in codimension one alone is not normality.

The positive complete canonical-adjoint attempt has no new note. Its retained permanence limitation is that the birational source field and source primes already seen by the projection survive, while the pushed class is a positive multiple $maH$. It does not make a proper subfield or a smaller source class. An extension of the source field is not a subfield of it.

## Actual contraction cost and field operation

* [Clean contact](collision-minimalization.md) now gives the complete comparison $s(X)\le\rho(Y)+ih^{2,1}(Y)+9$ for the same supplied clean crepant contraction, including class-group defect at most eight. The cost is at most two outside the rational Du Val del Pezzo point case. In the elliptic-contact point case with rational resolution, raw discriminant degree is at most $216$ and nonminimal scaling degree at most $18$. A smoothing of this same $Y$, when supplied, gives $s(X)\le s(X_\eta)+9$. Neither a smoothing nor a count of operations is produced.
* [Critical polar companion](critical-polar-cycle-geometry.md) is produced from the actual lc critical identity-cycle valuation under generic full-quartic squarefreeness. If the represented prime is normal with rational singularities, its source program gives a bounded fibred branch or an actual crepant contraction. Outside the fibred branch, its minimal elliptic discriminant degree is at most twelve. The full trace still contains all higher-centre components, and the generic/normality hypotheses remain.
* [Primitive inventory selection](primitive-inventory-selection.md) produces a minimal-face contraction of one low-degree del Pezzo fibre plus the forced nodes in the stated disjoint inventory. The same obstruction supplies their smoothing relation. Degrees at most four are excluded on a primitive source, including degree four by its explicit two-stage global deformation argument. With $t$ del Pezzo surfaces and $u$ remote node fibres, relative rank is at most $5t+u$ and class-group defect at most $4t+u$. No bound for the counts or endpoint is proved.
* [One nef quartic root](quartic-target-selection.md) on the supplied exact smooth geometrically rational target produces a compatible Hirzebruch target using only polarization-null contractions. The original coefficient vanishes and the actual quadratic intermediate gives $V<256^4$ in the jet scope. Exact smooth-target production, root nefness and positive intrinsic fixed part remain.
* [Universal curve contraction](universal-curve-contraction.md) and its [companion](universal-curve-germ.md) produce smooth equivariant blowdown and all four source descents for a disjoint universally exceptional orbit $E\simeq\mathbb F_e$, $e>0$, $E|_E=-S+bf$, $e+b\ge0$. Nef pushforward and the same canonical-volume budget survive even with negative total normal degree and base curves. Overlapping/balanced/positive-genus orbits, both normal summands negative and global transfer threshold remain.
* [Even-involution field](finite-target-selection.md) uses a supplied smooth very-ample endpoint and small anti-symplectic involution with the actual trivial fibre characters. Its full odd system has exact base sixteen reduced points and gives an even-degree proper field of degree at most twelve for $V>432$. It does not construct the initial involution or endpoint, prove finiteness from the original source, or bound target volume. Its section codimension grows.

The independent general primitive-cost route produced no new artifact. Its same-degeneration formula
$$
s(X)\le s(B)+\operatorname{def}_{\rm Cl}(Y)
+\sum_E(1+q_{\rm geom}(E))
$$
remains intact. No additional Hodge monotonicity, inventory bound or endpoint selection was inferred.

## Remaining frontier for a later authorized resume

The principal general problem is the canonical contribution at the small normalized nef cube. Other concrete remaining quantities are growing generator count and lower-dimensional defect, point-centred canonical extraction, source-Chern transfer outside the proved weights, and the endpoint/count cost after the actual contractions.

The critical polar and quartic operations require their actual generic, normality, root or orbit inputs; those inputs are not universally produced. The previously closed three-generator surface sector and supplied noncanonical quasi-étale target sector remain closed in their recorded scopes. The old positive-width retained canonical ladder is still excluded, including arbitrary dominating refinements.

These are recorded research options, not authorization to start another branch now. Owner's reached quota instruction requires this batch's closure and pause.

## Exact batch and ownership

The [frozen manifest](quota-frontier-route.md#frozen-mathematical-manifest) contains fifteen new mathematical paths. Together with quota-frontier-route.md, output/result.md and this continuation, the exact focused batch has eighteen paths. The expected inventory is /tmp/hodge-quota-frontier-expected-manifest.json; the validator/root will provide the final checked manifest.

No old mathematical file is modified. The preceding seventeen-note/twenty-path residual-source batch is committed at f74f431. Synthesis owns only the current three record files, makes no commit and has no children. Root must perform the one aggregate link, formatting and manifest pass, scoped commit/synchronization, all-agent check, then the requested goal pause. Do not treat the structural pass as mathematical certification.

The active unit is /Users/Reiko/Project/Research/Topic/calabi-yau-threefold/research/calabi-yau-threefold-hodge-bounds-2. Work outside this unit is restricted to temporary storage and the registered read-only predecessor/cache sources. Do not read AGENTS2.md or concurrent deformation-finiteness contents, modify AGENTS.md, or reset, clean, move or stage another unit's work.

The team ceiling remains thirty-two concurrent agents and three levels including root. All level-three specialists must not spawn. At the current quota boundary every mathematical branch is stopping; no new child or branch is authorized. After the final all-agent check, the root's goal state and final report determine the completed pause.
