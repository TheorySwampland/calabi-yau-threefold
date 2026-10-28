# Research status

Updated: 2026-10-28, first exploration batch.

## Verdict

**Unresolved.** No proof or counterexample to the exact [deformation-finiteness proposition](input/56-calabi-yau-threefold-deformation-finiteness.md) has been obtained. This batch develops general reductions and explicit obstructions, without enumerating K3 gluing formats or degeneration branches. The research goal remains active.

The main missing assertion is still a uniform upper bound for

\[
\eta(X)=\min\{L^3:L\text{ an integral nef-big line bundle on }X\}.
\]

The pinned predecessor proves that this minimum is invariant under the specified smooth projective deformation relation and that a uniform bound is equivalent to the target. That is retained as a research result at its recorded evidence status, not promoted to an independently certified input. The [source record](source.md) fixes the authority and dependency boundaries.

All new mathematical deductions below have written arguments and await independent review. The supplied three papers are used under their stated hypotheses; no task was assigned to re-prove or independently audit them.

## Result

| Result | Argument | Scope and remaining gap |
| --- | --- | --- |
| A standard tensor–spherical-twist autoequivalence has an explicit quartic spectral factor at every Picard rank. Its optimized numerical spectral radius is quantitatively equivalent to \(\eta\). | [Numerical twist](work/numerical-twist.md). | This supplies a general dynamical target, but no uniform spectral bound. Deformation invariance uses the pinned predecessor. |
| A birational NQC weak Zariski decomposition of a nef real class on a smooth \(K\)-trivial variety already places that class in the finite positive hull of rational nef classes on the original variety. | [Real nef boundary](work/real-nef-boundary.md). | Under the accepted semiampleness input, a nonzero cube-zero class with such a decomposition forces a fibration. Bare nef limits do not supply the decomposition. |
| A compact strict Enriques CY has \(\eta=6\), yet a normalized sequence of primitive ample classes of cube \(6\) converges to an irrational nef class with no birational NQC weak decomposition. | [Explicit example](work/real-nef-boundary.md#compact-example-with-minimum-cube-six). | Failure of real-limit effectivity does not imply unbounded integral selector volume. The example is fibered. |
| Birationally bounded strict CY3 collections have bounded terminal models in codimension one and bounded movable section rings on their original smooth members. At Picard number one, they are bounded and deformation finite. | [Birational upgrade](work/birational-upgrade.md). | Higher rank retains the choice of nef chamber. The inherited common-point-kernel source sector has rank at least two. |
| Bounded strict CY3 sources have uniformly bounded orders of finite automorphism groups. Their free quotients are bounded when the numerical divisor action is trivial, including every Picard-one cover. | [Finite-cover descent](work/finite-cover-descent.md). | General finite actions require a bounded equivariant polarization; boundedness of simply connected covers also remains missing. |
| The small-volume jet package in the accepted semiampleness proof cannot be transplanted to primitive large-volume rank-one polarizations by direct rescaling, negative slot divisors, or the stated pullback b-divisor modifications. | [Quantitative positivity](work/quantitative-positivity.md). | An integral monomial-exponent inequality identifies the failure before reduction to positive characteristic. This is not a defect in the supplied theorem. |
| The optimized geometric twist value is not a derived invariant. Quasi-unipotence of the positive twist would force \(L^3\le16\), and fails for the degree-42 Grassmannian CY. | [Twist selection](work/twist-selection-obstruction.md). | A uniform bound must control the geometrically distinguished tensor functor, rather than an arbitrary autoequivalence or local monodromy product. |

## Spectral formulation

For any integral nef-big \(L\), put \(d=L^3\), \(c=c_2(X)L\), and \(n=d/6+c/12\). Let

\[
\Phi_L=T_{\mathcal O_X}\circ(-\otimes L^{-1}).
\]

Its action on rational numerical K-theory has characteristic polynomial

\[
(t-1)^{2\rho(X)-2}
\bigl[t^4-(n+4)t^3+(2n+6-d)t^2-(n+4)t+1\bigr].
\]

Hence its numerical entropy is

\[
h_{\rm num}(X,L)
=\operatorname{arcosh}\left(1+\frac{n+\sqrt{n^2+4d}}4\right).
\]

The minimum \(\vartheta(X)\) over integral nef-big \(L\) is attained. With \(x=2(\cosh h_{\rm num}-1)\),

\[
d\le\frac{6x^2}{x+6},\qquad c<12x.
\]

Conversely, effective basepoint freeness and the surface Noether inequality give an absolute linear bound \(c\le A d\), with the nonoptimal explicit choice \(A=4\cdot1536^2\). Consequently a uniform bound for \(\vartheta\) is equivalent to one for \(\eta\). In rank one, both minima occur at the primitive ample class.

This formulation applies without a Hodge-number bound, fibration, or restriction on the construction of \(X\). It does not reduce the problem to finite-dimensional linear algebra: the quartic coefficients remain unbounded formal integral data. The Pfaffian–Grassmannian pair also shows that changing the geometric realization of one derived category changes \(\vartheta\).

## Geometric reduction

The real-boundary argument identifies a finite-presentation condition rather than a new automatic consequence of semiampleness. On a member of the problem's class, the following are equivalent for a nef real class:

* A finite positive combination of rational nef classes on the original variety.
* A birational NQC weak Zariski decomposition on some projective model.
* A finite effective real numerical representative.
* A finite positive combination of numerical classes of rational semiample divisors.

If such a class is nonzero with cube zero, a rational summand supplies the fibration. Thus the nonfibered case cannot be closed by silently inserting the weak-decomposition hypothesis into a real limit argument. The Enriques example shows why the converse heuristic is also invalid: absence of the decomposition can coexist with a fixed very small \(\eta\).

For birationally bounded sources, the new generic-fiber MMP argument supplies a bounded movable section ring on every original source. At rank one its divisor is automatically ample. In higher rank, the section ring can be bounded while its transform is not nef; control of the smooth completion is still needed.

For a free finite quotient \(p:Y\to X=Y/G\), averaging an integral nef-big \(H\) by the norm gives a genuine line bundle \(L\) downstairs and

\[
L^3=H\left(\sum_{g\in G}g^*H\right)^2
\le\frac{\left(\sum_{g\in G}H^2g^*H\right)^2}{H^3}.
\]

The numerical kernel can be removed by a bounded intermediate quotient. A faithful finite action on the remaining bounded-rank divisor lattice still need not preserve a polarization of bounded degree. An explicit lattice calculation in the note distinguishes failure for one prescribed polarization from failure after adapting the polarization to the action.

## Next direction

1. **A geometric spectral selector.** Investigate whether stability, a bounded birational presentation, or another intrinsic construction controls one actual \(\Phi_L\) per threefold. The test must retain the structure sheaf and integral nef tensor choice. Fixed categorical rank, arbitrary derived equivalence, and a universal quasi-unipotent positive twist have already been excluded as sufficient arguments.
2. **Higher-rank source completion.** Use the inherited actual-kernel geometry to bound the nef selector on the smooth completions of the bounded terminal models. The remaining point objects lie over the previously identified one-dimensional nonflat locus and finite common-point set. Generic Hilbert boundedness alone has now been pushed as far as bounded movable section rings.
3. **An equivariant selector.** On a bounded source collection with faithful finite numerical actions, seek a bounded \(H\) with bounded \(H^2g^*H\). Bounds on group order alone do not suffice for the displayed norm argument. Conjugating an action or changing \(H\) must be allowed when geometrically realized.

These directions are proposed research choices, not additional requirements imposed on a later continuation. The unrestricted rank-one collection still has no supplied birational boundedness theorem or primitive-degree bound. No proof of all smooth minimal-model finiteness, universal real null-class existence, or infinite deformation family is asserted.

## Batch record

The entry and input-authority record were read in full. Five parallel exploratory tasks developed positivity, birational completion, the spectral reformulation, real nef limits, and finite covers; the lead integrated the results and added the geometric twist obstruction. The predecessor's enormous status history was consulted selectively, while the pinned cache spectrum and source-presentation conclusions were used at their recorded scope. New records are confined to this research unit.

Focused checks cover the new algebraic identities, exact source hypotheses needed by the arguments, local links, and whitespace. They are not independent mathematical certification. The full research objective remains incomplete because the universal bound—or an actual infinite deformation family—is still absent.
