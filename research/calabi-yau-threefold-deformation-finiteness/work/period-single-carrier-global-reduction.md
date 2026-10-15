# One positive conifold branch remains in eight possible positions

Date: 2026-10-16. Batch 35. For an actual polarized degeneration of the ten-puncture family with unbounded original parameter, there is exactly one positive-outer branch outside the original MUM finite cluster. It contains five through eight original conifolds. The cluster is entirely constant and has total logarithmic canonical degree at most two. These statements give the eight necessary positions below, including the allowed middle-energy budgets.

This is a reduction of the remaining degeneration problem. A branch may still contain several positive components, and the eight positions are not asserted to be realizable. No parameter bound or CY realization follows from this note.

## The original MUM cluster is constant

Let \(\mathcal M\) be the maximal connected cluster containing the original MUM marking, with internal edges of exact finite order. On a stable component \(v\), write

\[
\kappa_v=m_v-2\ge1,\qquad
a_v=\operatorname{pardeg}E_v^{3,0},\qquad
b_v=\operatorname{pardeg}E_v^{2,1},\qquad
\delta_v=\kappa_v-2b_v.
\tag{1}
\]

The accepted [global budget](period-global-carrier-budget.md#a-global-defect-of-two) and energy conservation give

\[
\sum_v a_v=1,\qquad
\sum_v b_v=3,\qquad
\delta_v\ge0,\qquad
\sum_v\delta_v=2.
\tag{2}
\]

The new [MUM cluster theorem](period-mum-finite-cluster-constant.md) strengthens zero outer energy to

\[
\boxed{a_v=b_v=0\quad(v\in\mathcal M).}
\tag{3}
\]

Its new arithmetic input is the integral unimodular lattice on the canonical symplectic quotient \(\ell^\perp/\ell\). If a cluster component had a nonconstant middle variation, its irreducible quotient words would control this lattice. The original MUM's negative unit transvection could then not converge to the identity, contradicting the canonical quotient disappearance theorem. The canonical Lagrangian alternative was already constant.

Put

\[
K=\sum_{v\in\mathcal M}\kappa_v.
\]

Every summand is a positive integer. Equations (2) and (3) imply

\[
\boxed{K\in\{1,2\}.}
\tag{4}
\]

Consequently the cluster has at most two stable components. If \(K=1\), it is one three-point component. If \(K=2\), it is one four-point component or two three-point components joined by a finite-order edge.

## Every positive component is absolutely irreducible

Suppose a component has positive outer arrow but zero middle arrow. Then \(a_v>0\), the middle energy identity gives \(b_v=-a_v\), and

\[
\delta_v=\kappa_v+2a_v>1.
\tag{5}
\]

It lies outside \(\mathcal M\), whose defect is already \(K\ge1\). This contradicts (2). Hence every positive-outer component has both arrows nonzero. Its rank-four Higgs chain is regular, so the accepted [irreducibility dichotomy](period-reducible-energy-stratum.md#reducibility-dichotomy) makes its local system absolutely irreducible.

In particular, the [carrier lattice lemma](period-carrier-lattice-compactness.md#rank-and-jordan-retention) retains the exact peripheral Jordan type and primitive sign on every positive component. This does not retain those data on an adjacent zero-outer component or across an infinite-order collar.

## The four-plus-five configuration is excluded

The previous [global refinement](period-global-carrier-refinement.md#remaining-scope) left either one positive branch of size five through eight or a \((C^4,C^5)\) configuration. In the latter case, the C4 carrier and the whole C5 branch each have profile \((a,b)=(1/2,3/2)\), and both exact attaching characteristic polynomials are \((X+1)^4\).

The new [C5 root theorem](period-five-conifold-root-reduction.md) handles every subdivision of this C5 branch.

* If its root has positive outer arrow, its external outer residue is nonzero. Jordan retention leaves only positive regular MUM or negative rank-two square-zero type on the carrier side. On the central side these are negative MUM or positive rank-two square-zero type. The exact [central quotient table](period-central-mum-quotient.md#exhaustive-list-and-integral-sharpness) excludes both.
* If its root has zero outer arrow, stability and the C4 profile force exactly a constant three-point root with one original conifold and an unsplit C4 child of profile \((1/2,3/2)\). The [isospectral insertion identity](period-c4-c5-chain-exclusion.md#constant-root-chain) makes its external boundary positive regular MUM again, giving the same contradiction.

Thus the four-plus-five configuration is excluded. Together with the earlier [double-four exclusion](period-double-four-bridge-exclusion.md), this proves

\[
\boxed{\text{Exactly one branch outside }\mathcal M\text{ has positive outer energy.}}
\tag{6}
\]

The closure uses the new residue and insertion arguments. It does not depend on the external four-factor classification or its numerical content bound. The separate [signed rank-one insertion theorem](period-central-rank-one-content.md) supplies another exclusion when the second bridge has rank at most one, but is unnecessary for this conclusion.

## Count the remaining positions

Call the positive branch \(C^k\), where \(5\le k\le8\). Let \(r\) count original conifold markings on \(\mathcal M\), and let \(q\) count its other attached branches. By (6), all these other branches have zero outer energy; write their conifold counts as \(j_1,\ldots,j_q\). Stability forces \(j_i\ge2\).

The cluster has exactly \(r+q+2\) external ends: the original MUM, its \(r\) conifolds, the positive attachment, and its \(q\) other attachments. For any genus-zero stable tree with \(m\) external ends, the sum of its component degrees \(m_v-2\) is \(m-2\). Therefore

\[
\boxed{K=r+q,\qquad k+r+\sum_{i=1}^qj_i=9.}
\tag{7}
\]

Combining (4) and (7) gives exactly the following eight positions. Here \(B\) denotes the total middle degree of the positive branch and \(B_j\) the total middle degree of a zero-outer \(C^j\) branch.

| \(K\) | Positive size \(k\) | Cluster conifolds \(r\) | Other branch size | Necessary middle degree \(B\) |
| ---: | ---: | ---: | --- | --- |
| 1 | 8 | 1 | None | \(3\) |
| 1 | 7 | 0 | \(2\) | \(3\) or \(5/2\) |
| 1 | 6 | 0 | \(3\) | \(5/2\) or \(2\) |
| 1 | 5 | 0 | \(4\) | \(3-B_4\), with \(1\le B_4\le3/2\) |
| 2 | 7 | 2 | None | \(3\) |
| 2 | 6 | 1 | \(2\) | \(5/2\) |
| 2 | 5 | 1 | \(3\) | \(2\) |
| 2 | 5 | 0 | \(2,2\) | \(2\) |

Every listed positive branch has total outer degree one. The small-branch refinements used in the last column are established in the new [zero-outer branch note](period-small-zero-outer-branch.md); the budget argument below explains how they enter.

## The remaining defect and small branches

For a conifold branch with \(j\) original markings and one external attachment, its total logarithmic canonical degree is \(j-1\), regardless of subdivision. Thus

\[
\Delta_j=j-1-2B_j\ge0,
\qquad
\Delta_+=k-1-2B\ge0,
\qquad
\Delta_++\sum_i\Delta_{j_i}=2-K.
\tag{8}
\]

For \(K=2\), every component outside the cluster has defect zero. The middle arrow is nonzero on each of them and has zero parabolic divisor degree. In particular,

\[
B_j=\frac{j-1}{2},\qquad B=\frac{k-1}{2}.
\tag{9}
\]

For an attached C2 branch, write \(m\) for the integral pairing of its two primitive vanishing vectors. Its only allowable exterior cases are \(m=0\), with \((B_2,\Delta_2)=(0,1)\), or \(|m|=2\), with \((B_2,\Delta_2)=(1/2,0)\). The \(|m|=1\) product has exact finite order six, so its edge would be absorbed into \(\mathcal M\). Hence every C2 branch in a \(K=2\) row has \(|m|=2\).

For an attached zero-outer C3 branch with \(\Delta_3\le1\), the new small-branch theorem gives exactly

\[
B_3\in\left\{\frac12,1\right\}.
\tag{10}
\]

The value one requires an unsplit terminal Markov triple and zero defect. The value \(1/2\) has defect one and may have a further split. Thus the \(K=2\), \(k=5\), C3 row requires the unsplit zero-defect triple. In the \(K=1\), \(k=6\) row, \(B_3=1/2\) leaves the positive branch with defect zero, while \(B_3=1\) leaves it with defect one.

For the zero-outer C4 row, (8) gives only the necessary interval \(1\le B_4\le3/2\). No classification of that branch or of the associated positive C5 boundary is claimed here.

## A further restriction on the actual six-conifold cut

If the degeneration contains the specific actual constant six-conifold cut from the earlier construction, the new [H6 reduction](period-six-root-reduction.md) applies even when that side subdivides. Its root at the finite boundary has zero outer arrow. Exactly one attached five-conifold component carries all outer energy, and its retained exact boundary is a positive regular MUM. The path from the finite-boundary root to the original MUM contains an infinite-order edge.

That result concerns the specified cut. It neither identifies it with every positive branch in the table nor resolves its remaining MUM attachment. The global table likewise permits a zero-outer root of the positive branch and more than one positive component deeper inside it. Controlling these infinite-order attachments and the actual transported conifold factors remains the outstanding step.

## Thirty-sixth-batch continuation

The [five-conifold classification](period-single-five-conifold-branch.md) leaves precisely an unsplit positive C5 root with Hodge degree pair \((1,2)\), or a positive two-conifold root of degree \((1,1)\) attached to a terminal Markov three-conifold branch. The latter has two positive-MUM boundary nodes. The [short-cluster theorem](period-short-cluster-zero-root.md) makes the C8 single-cluster and C7 two-cluster branch roots constant. An actual common-frame [integral character argument](period-constant-cluster-conifold-flag.md) forces the associated zero clusters into a unipotent group with a common flag. The [TC2 classification](period-tc2-constant-cluster.md) and [character divisibility](period-tc2-character-divisibility.md) constrain two-cluster boundaries. For a C8 branch with two C4 children, [the central ghost reduction](period-eight-two-carrier-ghost.md) leaves only the indefinite square-zero bridge. An explicit [zero-four central family](period-zero-four-central-family.md) satisfies necessary integral constraints for every parameter, so those constraints alone do not exclude it; no actual Hurwitz subtuple or polarized gluing is constructed.
