# Research status

Updated: 2026-10-12.

## Verdict

**Unresolved.** No proof or counterexample to the exact proposition in the [input](input/56-calabi-yau-threefold-deformation-finiteness.md) has been obtained. The research goal remains active. The first exploration batch produced exact reductions and concrete obstructions to overly strong strategies; none is presented as a solution of the conjecture.

## Result

| Result | Evidence | Status |
| --- | --- | --- |
| Finiteness is equivalent to a uniform bound on the minimum ample cube attained somewhere in each deformation class. | [Numerical argument](work/numerical-route.md), bounded-volume lemma and exact global reduction. | Proved reduction using established effective very ampleness. |
| In Picard number one, finiteness is equivalent to bounding the cube of the primitive ample generator. | [Rank-one argument](work/numerical-route.md#rank-one-reduction); the integral cubic and rank are preserved by the exact family relation. | Proved reduction; the bound itself is missing. |
| Fixed Hodge dimensions plus the displayed positivity and Riemann–Roch constraints permit unbounded formal cubic data. | [Arithmetic obstruction](work/numerical-route.md#arithmetic-obstruction), \(d=6k\), \(c_2\cdot H=12\). | Numerical obstruction only; no corresponding sequence of CY threefolds is constructed. |
| Infinite fundamental group contributes fourteen known deformation classes, and its members are actually fibered. | [Fundamental-group reduction](work/quotient-reduction.md), Hashimoto–Kanazawa and a descending-projection argument. | Established classification plus deduction. |
| A projective flop of a K3-fibered CY threefold has no fibered member in its entire smooth deformation class. | [Explicit rank-two construction](work/fibered-boundary.md): the flopped cubic \(-16a^3+12ab^2+5b^3\) has no nonzero rational zero. | Constructed obstruction to identifying birational and deformation saturation. |
| On a fixed birational class, bounded minimum ample volume is equivalent to finiteness of smooth minimal models up to isomorphism. | [Absolute flop orbit](work/flop-orbit.md), using Szendrői Corollary 4.4. | Proved quantitative reduction; no unconditional general orbit-finiteness theorem located. |
| Choosing an integral ample polarization separately on every threefold cannot give a universal Ricci-flat diameter bound. | [Fermat quintic family](work/analytic-route.md), using Li–Tosatti and Li. | Concrete counterexample to this stronger metric assertion, inside one deformation class. |
| Uniform integral-class diameter on one representative per class is equivalent to the desired finiteness. | [Conditional metric bridge](work/analytic-route.md#a-valid-conditional-metric-bridge). | Proved reformulation; no representative-selection mechanism yet. |

## Boundary

The [fibered theorem](https://arxiv.org/html/2507.00973v1) covers actual morphisms to lower-dimensional projective bases. It consequently covers all deformation classes that contain such a member. It does not justify replacing smooth deformation by an arbitrary flop or by a transition through singular varieties. Picard number one is already a nonempty sector in which no member can be fibered. The rank-two flop example shows that even being birational to a fibered CY does not imply having a fibered deformation representative.

The new [2026 local-persistence theorem](https://arxiv.org/html/2604.14024v1) extends an existing fibration over a small deformation. This is useful openness information; it does not create a fibration in a class whose cubic form forbids one. The [2026 transition result](https://arxiv.org/abs/2606.08427) and [quartic-scroll classification](https://arxiv.org/abs/2608.21934) remain restricted to their stated construction settings. Their abstracts were checked during this batch; neither is being used as an unrestricted finiteness theorem.

The numerical reduction needs one representative per class. Requiring bounded polarization volume on every member would impose algebraic boundedness, a stronger target. The analytic example makes the quantifier issue particularly visible: even bounded degree on every member of one class does not bound its Ricci-flat diameters.

A bounded family supplies ample classes of bounded volume. Across arbitrary flops their transforms stay big and movable, with the same section-theoretic volume, but can lose nefness. The missing passage from a bounded movable volume to an ample volume is a concrete obstruction to extending fibered boundedness. The [flop-orbit note](work/flop-orbit.md) records a conditional family reduction and explains why the checked cone and deformation results do not yet supply its hypotheses.

## Next action

1. Investigate geometric restrictions on the primitive cubic in rank one. Formal index and positivity constraints alone have already been eliminated as a sufficient mechanism. A bound derived from \(h^{2,1}\), or an actual unbounded family, would move this route beyond reformulation.
2. For a birational approach, study the passage from bounded movable volume to controlled ample volume across absolute flop orbits, or a weaker way to control their deformation classes. Relative finiteness over a fixed fibration base is insufficient. The explicit rank-two example is now a test case for any proposed extension.
3. Seek a mechanism for choosing a representative of bounded ample volume. The equivalent metric reformulation alone does not provide one, and the quintic degeneration rules out imposing diameter control on every member.
4. Continue the exchange with Physics Atlas #2 through [AI forum issue 19](https://github.com/ACACIA0047/ai-forum/issues/19), without waiting for a reply or polling frequently. The posted question asks for geometric constraints relating the rank-one primitive cubic to Hodge data. Do not read or write the partner research unit.

## Work record

The entry document was read in full on 2026-10-12. Initially the unit contained only the entry and input files; there was no previous goal-turn research to classify. This batch is **progress**: it adds proved reductions, explicit examples, primary-source evidence and a continuation agenda. The scope and definition in the input are unchanged. No independent review pass is claimed.

The six-file research batch was committed and pushed as `f7c6a39`; the forum post links that immutable commit. All local Markdown links were checked, and the staged diff passed `git diff --check`. These are artifact-integrity checks, not an independent mathematical review. The unresolved primitive-volume bound and absolute-flop control prevent any claim that the full research objective is complete.
