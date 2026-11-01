# Continuation of the general Hodge bound

Date: 2026-11-01. The second exploration batch continues from `75ab14b` and is recorded in [output/result.md](../output/result.md). The proposition is neither proved nor refuted. There is no user-requested pause or asserted resource limit.

## Governing scope

Read [ENTRY.md](../ENTRY.md) in full on resumption, as it requires. Work inside this unit and temporary directories. The preceding unit and the pinned research-cache attempt are read-only inputs. Do not read `AGENTS2.md` or modify `AGENTS.md`.

The target is the unrestricted uniform sum bound for the specified strict projective CY threefold class. The supplied semiampleness and MMP papers are accepted in their original hypotheses and quantifiers. Historical research deductions retain their pending-review status; do not spend a new batch independently auditing them. New general deductions, rather than isolated examples, are the priority.

The unit baseline was `a5a5acb`; its first batch was committed and synchronized as `75ab14b`. The referenced prior result is at `535f63b`; the local research-cache checkout was verified at `e2eebb6e4c082f76f1e357648eac7e90867335c5`. The second batch used canonical extraction, small-degree adjunction, source multiplication, elliptic obstruction, and direct Hodge transition routes. Their proof notes retain the actual hypotheses and inherited provenance.

## Current theorem

| Route | New result | Exact missing step |
| --- | --- | --- |
| [Canonical minimum](adjoint-cube.md), [singular centre](singular-center-extraction.md) | The attained even $\gamma$ controls $\beta$; least-cube minimizers have $M^3\le26$. The extraction exclusion now covers connected reduced nodal lci centres and compatible split monomial thickening; normalization contributes an exact conductor subtraction | Produce an improving ideal beyond these types, or bound $\gamma$ directly; whole-space nefness remains necessary |
| [Small-degree obstruction](small-degree-adjunction.md) | In every fixed CY birational class, cube-one nets have one reduced base point, bounded $\Delta$-genus and nef $K+2M$, but unbounded canonical intersection and unbounded birational multiple of $M$ | Use the actual global minimum, not only its local numerical consequences; these are not minimizing examples or unbounded-Hodge sources |
| [Quadratic recovery](quadratic-recovery-geometry.md) | Complete even ring generated as a module in degrees zero and two, with at most $\Delta$ quadratic generators. Genus-one witness geometry plus the stated high-volume inequalities gives exact defect length $\Delta$, no plane-intersection Artin excess, and exactly $\Delta$ even quadratic generators | Study the actual even-ring normalization/conductor and obtain a complete source operation; $2H$ is not section-atomic |
| [Elliptic jet](elliptic-first-integral.md), [actual obstruction](elliptic-obstruction-geometry.md) | Telescoping gives $12\Delta$ curve budget for $r/\Delta\ge32$ in the smooth reduced witness scope. Actual fourth-order residues measure the first Ueda class; formal volume-preserving cubic first integrals permit arbitrarily late finite type | Find a global constraint on the actual residues, not a consequence of torsion or local lc geometry alone |
| [Direct Hodge budget](direct-hodge-reduction.md) | For the specified actual transition paths, $s(X)\le2B_0-1+\sum(r_C-2q_N)_+$, with no path-length or volume parameter | Produce endpoint Hodge control and bounded signed circuit charge; smooth Picard-one deformations supply no outgoing contraction |
| [Nef geometry](nef-geometry.md) | One simple Salem factor produces a negative-Chern prime unless its invariant curve ray is the Chern ray; proportional case gives rational Lorentz multiplication | Bound contraction cost or obtain rational effective/nef geometry in the remainder; also handle varieties without such automorphisms |
| [Equality orbit](chern-null-orbit.md) | The cyclotomic complementary action is finite; the natural Chern-null orbit subtraction has exact zero Euler characteristic | Produce geometric nonvanishing or meet the note's explicit positive-constant and surface-ampleness criterion |

## Choice for the next batch

The complete even ring is now the most explicit global algebraic object: its quadratic module generator count is at most the finite base length, and is exactly that length in the stated genus-one witness sector. The next question is its actual normalization quotient and elliptic conductor geometry. Re-derive any linear presentation or prime-restriction estimate for $2H$; the old section-atomic theorem for $H$ does not automatically apply. Keep the half-canonical degree-four deficit $3\Delta$ distinct from the complete even-ring quadratic deficit $\Delta$.

The actual graph divisor $Q=2P-E$ has a finite curvilinear section as its base, of length at most $\Delta$. Its blowup still resolves only $H^0(2H I)$, a codimension-$\Delta$ subsystem of the complete double system. Do not iterate that system as a new atomic minimum. The source thickening $B'$ and its exact quadratic failure/cubic repair are available for a different construction.

The canonical integer remains the broadest sufficient boundedness route, but neither cube one, small $\Delta$-genus, adjoint nefness, nor failure of local extraction bounds it. Connected reduced nodal and split monomial centres are now excluded as descents at the minimum. A useful new ideal must retain whole-space nefness while escaping those descriptions, perhaps through several Rees valuations or a compound principalization with non-nef intermediate transforms.

In the high-volume cubic-lc elliptic branch, actual point jets measure finite Ueda type. Two independent cubic leading forms with zero invariant fourth-order residue kill the first obstruction; two leading forms alone do not. Formal first integrals and volume preservation admit arbitrarily late obstruction, so a new argument must use global projectivity, minimum selection, or actual multiplication. Optimizing the $12\Delta$ curve constant alone will not recover a source divisor.

The direct Hodge route has removed a need to bound the number of permitted transitions. Its remaining quantitative term is signed nodal circuit excess, together with the endpoint Hodge sum. A rank-one endpoint stays rank one under all smooth deformation; reaching a more useful class requires a controlled singular boundary or an inverse transition.

Keep the automorphism route independent. Its rational isotropic classes have not been made nef; rationality of a curve ray does not rationalize its generating plane. The equality-case Euler calculation now excludes the hoped-for positive subleading growth, including all complementary Jordan blocks. It cannot replace work on the nonfibred Picard-one remainder.

## Record discipline

New claims are pending separate mathematical review, as requested by the entry. Check the scope when combining results; do not launch an audit without a concrete new doubt. No computational example table or unbounded-Hodge family was constructed. The fixed-source net construction, formal Ueda suspension, and abstract local Hodge variation are diagnostic constructions proving that specified weaker hypotheses cannot supply the missing global bound.

Commit this unit's files in natural batches and synchronize when conflict-free. A parallel deformation-finiteness task has written elsewhere in the worktree; leave its files and staging untouched. The original Hodge-bound goal must remain active while its unrestricted assertion is unresolved.
