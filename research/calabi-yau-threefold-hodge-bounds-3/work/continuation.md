# Continuation of the general Hodge bound

Date: 2026-11-01. The first exploration batch is recorded in [output/result.md](../output/result.md). The proposition is neither proved nor refuted. There is no user-requested pause or asserted resource limit.

## Governing scope

Read [ENTRY.md](../ENTRY.md) in full on resumption, as it requires. Work inside this unit and temporary directories. The preceding unit and the pinned research-cache attempt are read-only inputs. Do not read `AGENTS2.md` or modify `AGENTS.md`.

The target is the unrestricted uniform sum bound for the specified strict projective CY threefold class. The supplied semiampleness and MMP papers are accepted in their original hypotheses and quantifiers. Historical research deductions retain their pending-review status; do not spend a new batch independently auditing them. New general deductions, rather than isolated examples, are the priority.

The baseline repository commit was `a5a5acb`. The referenced prior result is at `535f63b`; the local research-cache checkout was verified at `e2eebb6e4c082f76f1e357648eac7e90867335c5`. The first batch used four parallel routes. Their proof notes are self-contained about new hypotheses and link the inherited inputs.

## Current theorem

| Route | New result | Exact missing step |
| --- | --- | --- |
| [Canonical intersection](adjoint-cube.md) | The attained even integer $\gamma=\min(2M^3+K_TM^2)$ controls $\beta$ by $\beta\le(\gamma-1)^3$; its least-cube minimizer has $M^3\le26$ and admits only null elliptic smooth-curve extractions | Bound $\gamma$ or produce a different operation that decreases it; arbitrary nef $M$ on a nonminimal $T$ is not covered by the supplied CY semiampleness corollary |
| [Quadratic module](source-recovery.md) | $N$ generated in degrees zero and two; for reduced base, all excess defect is an explicit plane-intersection module; $\lambda\le\Delta^5$ | Control actual multiplication at intersections or thick base; obtain source-volume recovery, not just finite length at fixed $\Delta$ |
| [Elliptic fibre](elliptic-torsion.md) | Positive conormal removes formal Artin thickness; explicit nodal attachment criterion; odd-index torsion test and $18\Delta$ curve budget | Produce the required fibre/conormal geometry universally; handle singular witnesses and remaining attachments |
| [Formal neighborhood](elliptic-formal-neighborhood.md) | Infinite Ueda type with torsion order $n$ forces $V\le27n^3$ | Bound or exploit actual finite-type obstructions; torsion alone does not yield a fibration |
| [Nef geometry](nef-geometry.md) | One simple Salem factor produces a negative-Chern prime unless its invariant curve ray is the Chern ray; proportional case gives rational Lorentz multiplication | Bound contraction cost or obtain rational effective/nef geometry in the remainder; also handle varieties without such automorphisms |
| [Equality orbit](chern-null-orbit.md) | The cyclotomic complementary action is finite; the natural Chern-null orbit subtraction has exact zero Euler characteristic | Produce geometric nonvanishing or meet the note's explicit positive-constant and surface-ampleness criterion |

## Choice for the next batch

The canonical integer is the broadest new route. Its smooth-centre extraction theorem closes the straightforward point and curve operations at a normalized minimum. An inverse contraction of a weight-one point divisor preserves the integer; higher point weights increase it. A new argument must exploit more than the presence of canonical support.

The source module now has a concrete quadratic presentation. Its collision term can be studied directly, together with the actual small-contraction fibres joining disjoint exceptional planes. The polynomial length bound is not a new asymptotic improvement over the inherited $\lambda\le\Delta$ range. Seek a geometric constraint or actual divisor operation, rather than optimizing that polynomial in isolation.

The high-volume cubic-lc elliptic branch has moved to finite Ueda type. The available first obstruction space contains volume-preserving quadratic shears. A promising question is whether actual high-jet sections constrain their first nonzero order or turn them into a source operation. Infinite-type deformation arguments no longer cover this remainder.

Keep the automorphism route independent. Its rational isotropic classes have not been made nef; rationality of a curve ray does not rationalize its generating plane. The equality-case Euler calculation now excludes the hoped-for positive subleading growth, including all complementary Jordan blocks. It cannot replace work on the nonfibred Picard-one remainder.

## Record discipline

New claims are pending separate mathematical review, as requested by the entry. Check the scope when combining results; do not launch an audit without a concrete new doubt. No computational example table or new CY construction was used in this batch.

Commit this unit's files in natural batches and synchronize when conflict-free. A parallel deformation-finiteness task has written elsewhere in the worktree; leave its files and staging untouched. The original Hodge-bound goal must remain active while its unrestricted assertion is unresolved.
