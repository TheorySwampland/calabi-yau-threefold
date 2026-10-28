# Continuation record

Date: 2026-10-28. This core-focused batch started from d178348. ENTRY.md was reread in full. The unrestricted uniform Hodge-bound proposition remains unresolved and active; all new deductions await separate mathematical review.

Read [result.md](../output/result.md) for the current concise outcome and [core-route.md](core-route.md) for this batch's exact scope. [production-route.md](production-route.md) and [residual-route.md](residual-route.md) retain prior valid results. The supplied papers remain directly adopted under [input authority](../input/README.md); unchanged proofs were not independently audited.

## Strongest current production

* [selector-volume-deficit.md](selector-volume-deficit.md): for an actual integral nef-big minimum outside the fibred smooth flop class, $V=H^3\ge160000$ produces a connected pencil with trace $H$ and $0<v<10V^{3/4}$. Freeness is unnecessary. Set $m=\lfloor V^{1/4}\rfloor$ and $N=\lfloor(V-12)/(m(m+1)(m+2))\rfloor$; the sharper bound is $v\le V-mN(m-2)^2$, with $\tau\le2/m$.
* [minimum-degree-production.md](minimum-degree-production.md): in the same general nef-minimum range, either the Hodge sum is at most $42$ or an actual map to $\mathbf P^3$ has degree at most $10V^{3/4}$. Its point count uses $V-36$, supplying at least six high-jet sections. The surface alternative uses the inherited arbitrary-six-section theorem, not a quadric relation. No extraction or normal-closure control is obtained.
* The positivity dependencies are essential: the inherited covering-family theorem gives $V\le27(HC)^3$, moving surfaces give $H^2S\ge V$, and common very-general degree floors then satisfy Ein–Küchle–Lazarsfeld and finite-$N$ Küchle positivity. A divisor/span floor alone would not suffice. No Nagata-type assumption or higher-jet generation is used. The inherited theorem retains its prior evidence status.
* [zero-irregularity-cubic-centre.md](zero-irregularity-cubic-centre.md): a cubic RC presentation is uniformly bounded when its reduced double branch is smooth off disjoint ordinary curves, one blowup has smooth strict branch with transverse finite étale direction covers, every multiplicity-at-least-three centre is rational, and multiplicity-two centres may have arbitrary genus. All multiplicities turn out even. Negative normal-bundle jet vanishing forces every global normal-cover pluriform to extend, so $R(Z,\omega_Z)=R(L)$ despite local non-klt singularities. A small-boundary MMP gives a nonextracting projective canonical $K$-trivial source model finite over the RC quotient. The proof is entirely projective, has no irregularity hypothesis, and bounds source Hodge/birational type and closure volume.
* [free-selector-production.md](free-selector-production.md): for a free nonfibred minimum with $0\le c_2H\le2V$ and $n=h^0(H)-3\ge241$, total generic divisorial normalization-defect length is at most nine and each generic scheme fibre has length at most ten, including nilpotents. The underlying normalization is birational; these lengths are not RC-map degrees. Support degrees, curve/point defects, and the normal endpoint remain.
* [zero-irregularity-trace.md](zero-irregularity-trace.md): the invisible $\mathcal O(1)$ terms survive relative canonical trace and count actual generic-surface canonical forms. A separate bounded sector requires general-type $L$, complete canonical image a curve, and a Gorenstein terminal minimal model: $p_g(L)=2,3$ gives closure volume at most $64,128$ and actual generic source-surface volume at most $256,144$, respectively. The standard pencil is not the complete-image hypothesis; the finite double normalization's Gorenstein property is not the minimal-model hypothesis.

The new sublinear estimates are actual constructions, but not a smaller integral source class or a uniform absolute degree. The pencil trace remains $H$. The earlier free birational/atomic triple-point estimate remains valid for $h^0(H)\ge12$; it is superseded as the high-volume headline by the general nef theorem.

## Exact surviving core

The constructed source-minimum pencil and the cubic canonical-orbit pencil have not been identified. The latter is explicitly $\langle g_0^2,b\rangle\subset H^0(X,2N)$ after common divisors are removed; its trace has no controlled comparison with the minimum $H$. A general free birational $H$-section has birational complete canonical map, so cubic/quartic orbit-fibre assumptions cannot be transplanted to it.

The central cover remainder includes ample branch on Picard-one sources with point or nonordinary defects. For ample $N$,
$q(L)=h^1(X,N\otimes(\mathcal O_X/\mathcal J(X,B/2)))$; a zero-dimensional non-klt defect already has $q(L)=0$. That condition does not supply branch-response surjectivity or bound the local correction.

The free/no-Francia endpoint with $\lambda=\delta$, normal first-image endpoint, uncontrolled relative canonical ranks, and fixed-cover reduced-zero parity tie remain. Neither the sublinear degree nor the nine-defect theorem bounds these automatically.

## New obstruction handoff

| Route | Exact outcome and limit |
| --- | --- |
| [Parity tie](parity-tie-production.md) | A fixed quadratic cover with reduced zero/pole members in one atomic class supplies only $cf$ or $c/f$ as same-class reduced-pole representatives. In Picard one this exhausts minimum-volume representatives even with torsion. Anti-invariant forms and the fixed $S_3^2$ frame do not produce another minimum selector or cubic target. A genuinely new extension/frame is not excluded. |
| [Ratio degree](complete-system-untwisting.md) | For a supplied actual generic-curve quotient, the candidate section-ratio degree is the full weighted horizontal pole sum. Better source contact can increase this degree. Quotient existence and horizontality are not produced from a bad valuation. |
| [Intermediate family](cubic-map-family-production.md), [branch obstruction](cubic-branch-obstruction-space.md) | The stated projective Q-Gorenstein smoothing of an integral intermediate source already forces it nonextracting and canonical. This is not an obstruction to arbitrary upper-closure deformation. Exact Atiyah/log-tangent and actual-cubic compatibility obstructions remain; no lower bound for the actual response rank is supplied. |
| [Static Chern](static-chern-production.md) | In rank one, $0<m<k$ gives $H^0(X,mH)\simeq H^0(S,mH|_S)$ for $S\equiv kH$, including torsion and nonsmooth $S$. There is no negative-Chern section surplus along that single numerical ray. |
| [Non-cone endpoint](non-cone-endpoint-production.md) | Effective generalized log-CY birational endpoint data force zero boundary and canonical $K=0$, hence the original model in Picard one. The two-scalar trace-algebra deformation is associative only on the isotrivial rescaling locus; its special fibre is nonreduced. Conductor-bearing slc components cannot retain a dominating smooth $K$-trivial source component. Arbitrary tensor deformation and source-changing gluing remain outside these obstructions. |
| [Non-toroidal completion](non-toroidal-completion.md) | $\beta_{\rm top}=0$ and nonzero BCOV slope exclude every potential smooth projective semistable SNC Kulikov model, including finite-base-change and generic birational variants. Nontrivial smooth-total-space nodal germs give an entire counterclass. Thus universal dlt-to-SNC-Kulikov/toroidal production is false, not merely unproved. Direct positive nodal charge, mixed nodal/Kulikov completions, and the strict-toroidal theorem remain valid. |

The general Moishezon canonical-ring criterion in [nonklt-field-change.md](nonklt-field-change.md) and certificate in [nonklt-adjoint-contraction.md](nonklt-adjoint-contraction.md) globalize an actual supplied small source modification. The rational-centre theorem does not depend on projectivity of analytic flops; its principal argument already stays projective.

[low-degree-surface-field.md](low-degree-surface-field.md) and [low-degree-generic-map-descent.md](low-degree-generic-map-descent.md) give conditional cyclic-cubic character descent and a free-canonical cyclic-quartic alternative: descent or generic volume at most eighteen. The required geometric Galois/uniruled image is not supplied universally. Klein-four twists and non-Galois generic cubic images retain their stated gaps.

No independent direct-Hochschild or generator-algebra bound was produced. The compactification search also supplied no uniform Hodge degree, boundary degree, or family-lifting cover. Repeated known gaps were not assigned extra notes.

## Next priority

1. Convert the selected relative-canonical image degree or actual RC-map degree into a genuinely smaller integral source volume, or control the new map's extraction/normalization. The degree is now sublinear in $V$, but still unbounded.
2. Obtain an actual controlled relation between the source-minimum system and the cubic presentation, rather than identify their distinct pencils formally.
3. Address ample-branch point/nonordinary defects on finite-automorphism, especially Picard-one, sources; escape the fixed-cover parity tie or control the remaining $\lambda=\delta$ source.
4. Keep direct Hodge estimates open: birational and movable-volume boundedness are stronger than the target. Qualitative boundedness in $v$ or iteration on unchanged $H$ is not a new step.
5. Treat non-toroidal boundary charge or select an adequate completion directly. Universal smooth SNC Kulikov replacement is no longer an available strategy.

## Frozen batch manifest

The author mathematics is final in these seventeen paths:

* [complete-system-untwisting.md](complete-system-untwisting.md)
* [cubic-branch-obstruction-space.md](cubic-branch-obstruction-space.md)
* [cubic-map-family-production.md](cubic-map-family-production.md)
* [cubic-resolvent-geometry.md](cubic-resolvent-geometry.md)
* [free-selector-production.md](free-selector-production.md)
* [low-degree-generic-map-descent.md](low-degree-generic-map-descent.md)
* [low-degree-surface-field.md](low-degree-surface-field.md)
* [minimum-degree-production.md](minimum-degree-production.md)
* [non-cone-endpoint-production.md](non-cone-endpoint-production.md)
* [non-toroidal-completion.md](non-toroidal-completion.md)
* [nonklt-adjoint-contraction.md](nonklt-adjoint-contraction.md)
* [nonklt-field-change.md](nonklt-field-change.md)
* [parity-tie-production.md](parity-tie-production.md)
* [selector-volume-deficit.md](selector-volume-deficit.md)
* [static-chern-production.md](static-chern-production.md)
* [zero-irregularity-cubic-centre.md](zero-irregularity-cubic-centre.md)
* [zero-irregularity-trace.md](zero-irregularity-trace.md)

The cubic-resolvent note has one intentional correction: for $C_3$ inertia, the decomposition group is also $C_3$ and the residue degree is one, replacing the earlier possibility of two. The valuation formula and other recorded results were not changed.

The synthesis paths are [result.md](../output/result.md), this continuation, and [core-route.md](core-route.md). Earlier phase records were preserved. No commit was made by the synthesis helper.

## Authority and workspace

Owner authorized at most thirty-two concurrent agents and three levels including root. This batch involved fourteen mathematical leads, at most one active specialist child per lead, root, and synthesis: thirty distinct participants. No claim is made that every slot was simultaneously active.

Write only within this unit and temporary directories. Authorized prior-unit and research-cache inputs are read-only. Other units may have concurrent edits or commits; stage only the exact intended current-unit paths. Do not read AGENTS2.md or modify AGENTS.md. No further source audit is required for this handoff.

After interruption, reread ENTRY.md in full before continuing. The original research goal remains active and is not marked complete by this batch.
