# Rank budget at the exterior mixed node

Date: 2026-10-16. Status: a complete combinatorial restriction on a stable exterior component containing the original mixed node \(K\), with positive outer Higgs energy and zero middle arrow. Exactly five patterns survive the rank inequality. This calculation does not establish their Hodge realizability.

## Setup

The exterior has six original markings: \(K\), one MUM marking \(T\), and four conifold markings \(C_1,\ldots,C_4\). Their exact displacement ranks away from \(K\) are respectively \(3,1,1,1,1\). Let \(X\) be the component containing \(K\) in any stable degeneration of this six-punctured sphere. This permits arbitrary marking changes and additional components in each branch.

Assume the pure polarized limiting variation on \(X\) satisfies

\[
\alpha\ne0,\qquad\beta=0.
\tag{1}
\]

The [negative-node criterion](period-exterior-pair-spectrum.md#negative-node-block) makes \(K\) finite with displacement rank two. Positive outer energy gives no invariant vector by the [fixed-vector lemma](period-component-energy.md#fixed-vector-lemma).

The zero middle arrow splits the complex local system as \(W\oplus\overline W\), with the two rank-two blocks conjugate and dual under the real symplectic structure. For every monodromy element, including a node with nontrivial finite spectrum,

\[
\operatorname{rank}(g-I)
=2\operatorname{rank}(g|_W-I)\in\{0,2,4\}.
\tag{2}
\]

Thus parity is not restricted to unipotent elements. Every retained original conifold becomes trivial. A retained original MUM marking has rank at most two.

## Branch bound

Deleting \(X\) from the stable dual tree partitions the original markings away from \(K\) into retained single markings and detached branches. Every detached branch contains at least two original markings: if it has \(v\) vertices and \(s\) original markings, stability gives \(3v\le 2(v-1)+1+s\), hence \(s\ge v+1\ge2\).

The boundary monodromy of a branch is, up to inversion and conjugacy, a product of conjugates of its original peripheral monodromies. The elementary inequality

\[
\operatorname{rank}(AB-I)
\le\operatorname{rank}(A-I)+\operatorname{rank}(B-I)
\tag{3}
\]

therefore bounds its exact rank by the sum of the original ranks in that branch. Rank cannot increase in the normalized limit. This remains true after arbitrary braids because conjugation preserves the individual original ranks.

Assign weight three to \(T\) and weight one to each conifold. For any block \(B\) of this partition, including a retained single marking, write \(w(B)\) for its total weight. Its limiting peripheral rank satisfies

\[
r(B)\le\min\left\{4,\ 2\left\lfloor\frac{w(B)}2\right\rfloor\right\}.
\tag{4}
\]

The total weight away from \(K\) is seven. If \(o\) is the number of blocks of odd weight, then \(o\) is odd and positive, and

\[
\sum_B r(B)\le7-o\le6.
\tag{5}
\]

On the other hand, the [parabolic index formula](period-tree-parabolic-index.md#exact-gluing) and the absence of invariant vectors give

\[
8\le\sum_{p\in X}\operatorname{rank}(T_p-I)
=2+\sum_B r(B)\le8.
\tag{6}
\]

Every inequality must be an equality. In particular there is exactly one odd-weight block, every block attains the bound without losing rank to the dimension-four cap, and

\[
H^1_{\mathrm{par}}(X,V)=0.
\tag{7}
\]

The two rank-two blocks also have zero parabolic cohomology. This follows either by their direct-sum decomposition or by applying their Euler characteristic formula separately.

## Complete pattern list

In this table, \(C^k\) denotes any set of \(k\) original conifold markings, \(TC^k\) a branch containing \(T\) and \(k\) conifolds, and each bracket denotes one entire detached branch. Its internal tree is unrestricted. The displayed rank list includes \(K\) first.

| Retained original marking besides \(K\) | Detached branch | Forced peripheral rank |
| --- | --- | --- |
| \(T\) | \([C^4]\) | \((2,2,4)\) |
| \(T\) | \([C^2],[C^2]\) | \((2,2,2,2)\) |
| One \(C\), which becomes trivial | \([TC],[C^2]\) | \((2,0,4,2)\) |
| None | \([TC],[C^3]\) | \((2,4,2)\) |
| None | \([TC^2],[C^2]\) | \((2,4,2)\) |

To exhaust the possibilities, first suppose \(T\) is retained. It is already the unique odd-weight block, so no conifold is retained and every conifold branch has even size. Partitioning four conifolds leaves only \(4\) or \(2+2\), the first two rows.

Otherwise let the \(T\)-branch contain \(k\) conifolds. Stability gives \(k\ge1\). If \(k\ge3\), its weight is at least six, so its rank bound loses at least two to the dimension-four cap and (6) fails. For \(k=1\), this branch has even weight four. The remaining three conifolds must form either a three-conifold branch or a two-conifold branch plus one retained conifold. For \(k=2\), the \(T\)-branch has odd weight five and the other two conifolds must form one even branch. These are the last three rows.

All other stable patterns have total peripheral rank at most six and contradict (6). Thus the five rows are exhaustive under (1). The rank budget alone does not exclude these five rows: each meets (6) exactly. Nilpotent signs, finite-node Hodge characters, parabolic degrees, or branch-subgroup information are needed to decide their realizability. In particular this note supplies no example of an actual polarized degeneration.

## Finite determinant constraint

There is a useful additional finite calculation for a rank-four peripheral in the preceding list. Suppose \(g\) preserves the splitting \(W\oplus\overline W\), has a monic integral characteristic polynomial with all roots on the unit circle, and satisfies

\[
\operatorname{rank}(g-I)=4,
\qquad \det(g|_W)=\zeta_6^{\pm1},
\qquad \zeta_6=e^{2\pi i/6}.
\tag{8}
\]

Then \(g\) is finite order and

\[
\chi_g=\Phi_2^2\Phi_3
\quad\text{or}\quad
\chi_g=\Phi_3\Phi_6.
\tag{9}
\]

Indeed, Kronecker's theorem makes every characteristic root a root of unity. Rank four excludes the root one. The reciprocal degree-four cyclotomic possibilities are exhausted by the following table. The second column lists all possible orders of \(\det(g|_W)\), obtained by choosing two roots whose union with their complex conjugates is the full characteristic multiset.

| Characteristic polynomial | Possible determinant order on \(W\) |
| --- | --- |
| \(\Phi_2^4\) | \(1\) |
| \(\Phi_2^2\Phi_3\) | \(6\) |
| \(\Phi_2^2\Phi_4\) | \(4\) |
| \(\Phi_2^2\Phi_6\) | \(3\) |
| \(\Phi_3^2\) or \(\Phi_6^2\) | \(1,3\) |
| \(\Phi_4^2\) | \(1,2\) |
| \(\Phi_3\Phi_4\) or \(\Phi_4\Phi_6\) | \(12\) |
| \(\Phi_3\Phi_6\) | \(2,6\) |
| \(\Phi_5\) or \(\Phi_{10}\) | \(5\) |
| \(\Phi_8\) | \(2,4\) |
| \(\Phi_{12}\) | \(2,3\) |

For the determinant values in (8), the unordered period-action weights of the two eigenlines in \(W\) are exactly

| Determinant on \(W\) | \(\chi_g=\Phi_2^2\Phi_3\) | \(\chi_g=\Phi_3\Phi_6\) |
| --- | --- | --- |
| \(\zeta_6^{-1}\) | \(\{1/2,1/3\}\) | \(\{2/3,1/6\}\) |
| \(\zeta_6\) | \(\{1/2,2/3\}\) | \(\{1/3,5/6\}\) |

In every entry the two eigenvalues on \(W\) are distinct, so both rank-two blocks are diagonalizable. Their eigenvalues are roots of unity, proving the finite-order assertion, including the exclusion of a hidden Jordan block at \(-1\).

At this finite point, \(W\) consists of the top and next Hodge lines. The [finite local-order rule](period-constant-root-pair.md#divisor-bound) bounds the parabolic order of the nonzero outer arrow by the least positive representative of the target weight minus the source weight. The unordered weights above give

\[
\operatorname{ord}_{\mathrm{par}}(\alpha)
\ge
\begin{cases}
1/6,&\chi_g=\Phi_2^2\Phi_3,\\
1/2,&\chi_g=\Phi_3\Phi_6.
\end{cases}
\tag{10}
\]

In particular the order is always at least \(1/6\). This conclusion requires the determinant hypothesis in (8); rank four and an integral unit-circle characteristic polynomial alone do not impose that lower bound through this calculation.
