# Integral root coefficient sum below seven

Date: 2026-10-16. Status: proved by a short root-intersection argument. Together with [the fractional coefficient lemma](k3-fractional-root-mass.md), this excludes a reduced nonpositive divisor \(A=J+N\) whenever \(J\) is integral ample, \(N\) is an integral class represented by a nonnegative rational combination of a negative-definite configuration of K3 roots, and the coefficient sum is less than seven. The present note proves the case where those coefficients are integers. It does not treat a nonzero nef part in a Zariski decomposition.

## Statement

Let \(S\) be a projective K3 surface, let \(J\) be an integral ample divisor, and let \(R_1,\ldots,R_r\) be distinct smooth rational curves with negative-definite intersection matrix. Suppose

\[
N=\sum_{i=1}^r a_iR_i,
\qquad a_i\in\mathbf Z_{>0},
\qquad t=\sum_i a_i\le6.
\tag{1}
\]

If \(J+N\) is represented by a reduced effective divisor \(A\), then

\[
A^2\ge J^2>0.
\tag{2}
\]

The empty-support case \(N=0\) has the same conclusion immediately.

## Reduction to a weighted graph

Write

\[
C_{ii}=2,\qquad C_{ij}=-R_iR_j\quad(i\ne j),
\qquad q=Ca,\qquad j_i=JR_i.
\tag{3}
\]

Every \(j_i\) is a positive integer. The positive definiteness of \(C\), applied to its two-by-two principal minors, gives \(R_iR_j\in\{0,1\}\). Join two vertices precisely when their curves meet. If

\[
s_i=\sum_{k\sim i}a_k,
\]

then \(q_i=2a_i-s_i\).

Reducedness implies

\[
AR_i=j_i-q_i\ge-2.
\tag{4}
\]

Indeed, if \(R_i\) is absent from \(A\), the intersection is nonnegative; if it occurs, its coefficient is one and every other component contributes nonnegatively. Thus

\[
j_i\ge\max(1,q_i-2).
\tag{5}
\]

Set

\[
\Delta=-N^2-2JN=\sum_i a_i(q_i-2j_i),
\qquad A^2=J^2-\Delta.
\tag{6}
\]

The pointwise bound (5) gives

\[
\Delta\le\sum_i a_i\phi(q_i),
\qquad
\phi(q)=\min(q-2,4-q).
\tag{7}
\]

For integral \(q\), the function \(\phi\) is positive only when \(q=3\), where its value is one. We show that the sum in (7) is nonpositive, apart from one configuration where the geometric reducedness condition supplies the stronger bound directly.

## Coefficient at most two

For a vertex with \(a_i=1\), its contribution to the right-hand side of (7) is

\[
a_i\phi(q_i)=\phi(2-s_i)=-s_i.
\tag{8}
\]

A vertex of weight two has a positive contribution only if \(s_i=1\). It then has exactly one neighbor, that neighbor has weight one, and the contribution is two. At the neighboring weight-one vertex, the term \(-s_k\) includes a contribution of \(-2\) from this edge. Assign that amount to the positive weight-two vertex.

This assignment works simultaneously even when several positive weight-two vertices share a neighbor: their respective edge weights are separate summands of \(s_k\). Every remaining contribution is nonpositive. Hence

\[
\max_i a_i\le2\quad\Longrightarrow\quad\Delta\le0.
\tag{9}
\]

This part does not need the upper bound on \(t\).

## Coefficient three

Assume \(\max_i a_i=3\). Since \(t\le6\), there are at most two weight-three vertices.

First suppose that there is exactly one, denoted \(v\). Its neighbor weight sum satisfies \(s_v\le3\). Its contribution can be positive only when \(s_v=3\), in which case it equals three. Then all remaining weight is adjacent to \(v\), so the neighbor weights are either \((2,1)\) or \((1,1,1)\). In the first case the weight-one neighbor contributes at most \(-3\), and the weight-two neighbor has \(s_i\ge3\), hence is not positive. In the second case each weight-one neighbor contributes at most \(-3\). Thus the positive contribution of \(v\) is canceled in both cases. If the contribution of \(v\) is nonpositive, use the edge assignment from the preceding section for any positive weight-two vertex. This again yields \(\Delta\le0\).

It remains to consider two weight-three vertices. They use all the coefficient sum. If their curves are disjoint, both contributions are negative. If their curves meet, then

\[
a=(3,3),\qquad q=(3,3),
\qquad \Delta=18-6(j_1+j_2).
\tag{10}
\]

The desired inequality follows unless \(j_1=j_2=1\). But in that exceptional case \(AR_1=AR_2=-2\), so both curves must be components of the reduced divisor \(A\). Their intersection then gives

\[
AR_1\ge R_1^2+R_1R_2=-1,
\tag{11}
\]

contradicting \(AR_1=-2\). Hence \(\Delta\le0\) in every weight-three case.

## Coefficient at least four

Let a vertex have weight \(m\ge4\). The total weight of all other vertices is at most \(6-m\le2\). For that vertex,

\[
q_i=2m-s_i\ge2m-(6-m)=3m-6\ge6,
\tag{12}
\]

so its contribution in (7) is negative. A positive weight-two vertex would require a weight-one neighbor, which together with the weight \(m\) would require total coefficient sum at least seven. No weight-three vertex can remain. Therefore all other contributions are nonpositive, proving \(\Delta\le0\).

Combining the three cases proves (2).

## Application and limit

In the vanishing-nef-part branch \(N=R\) of [the pseudo-effective normal degree bound](k3-pseudoeffective-normal-degree.md), the normal class is integral and its rational root coefficient sum satisfies

\[
t\le\frac{27}{4}<7.
\tag{13}
\]

If all coefficients are integral, then \(t\le6\), and this note contradicts the required \(A^2\le0\). If some coefficient is nonintegral, [the fractional lemma](k3-fractional-root-mass.md) gives \(t\ge7\), the same contradiction. Thus that entire vanishing-nef-part branch is excluded.

The threshold is sharp locally for rational root coefficients: [the four-center Nikulin example](k3-local-pseudoeffective-normal-example.md) has \(J^2=2\), \(A^2=0\), and root coefficient sum exactly seven. For a general Zariski decomposition \(N=P+R\) with \(P\ne0\), the root class \(R\) need not be integral; the fractional-part argument cannot be applied without further input.
