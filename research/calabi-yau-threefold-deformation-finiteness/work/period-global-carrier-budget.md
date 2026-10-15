# The carrier budget for an arbitrary ten-point degeneration

Date: 2026-10-16. Batch 33. This note treats an actual stable degeneration of the full ten-puncture representation as \(n\to\infty\), without choosing the earlier crossing curve or assuming a component containing the special matrix \(K\). It combines the global Hodge profile, the MUM finite-edge cluster, and the generic four-conifold filter. Its remaining cases are necessary configurations, not assertions that the integral representations realize them.

The original markings consist of one MUM point \(T\) and nine positive primitive conifolds. The [global Hodge profile](period-new-parabolic.md#hodge-restriction) is \((a,b)=(1,3)\). The independently normalized component variations and conservation of the arrow energies are those of the [component-limit framework](period-component-energy.md).

## A global defect of two

For a stable component \(v\), let \(m_v\) count its original markings and node ends, and put

\[
\kappa_v=m_v-2\ge1,
\qquad
a_v=\operatorname{pardeg}E_v^{3,0},
\qquad
b_v=\operatorname{pardeg}E_v^{2,1}.
\]

The stable dual graph is a tree. If it has \(e\) edges and \(s\) vertices, then \(e=s-1\), and

\[
\sum_v\kappa_v=10+2e-2s=8.
\tag{1}
\]

Conservation of outer and middle energy gives

\[
\sum_v a_v=1,
\qquad
\sum_v b_v=3,
\qquad
a_v\ge0,\quad a_v+b_v\ge0.
\tag{2}
\]

If the middle arrow \(\beta_v\) is nonzero, its parabolic line-bundle map has effective divisor of degree \(\kappa_v-2b_v\), so \(b_v\le\kappa_v/2\). If \(\beta_v=0\), its energy identity gives \(b_v=-a_v\). Thus in every case

\[
\delta_v:=\kappa_v-2b_v\ge0,
\qquad
\boxed{\sum_v\delta_v=2.}
\tag{3}
\]

Let \(S\) be the components with \(\alpha_v\ne0\) and \(\beta_v=0\), and set \(A=\sum_{v\in S}a_v\), \(K=\sum_{v\in S}\kappa_v\). If \(S\ne\varnothing\), then

\[
K+2A\le2,
\qquad A>0.
\tag{4}
\]

Since every \(\kappa_v\) is a positive integer, there is at most one such component. It is necessarily three-pointed, and

\[
\boxed{0<a_v\le\frac12.}
\tag{5}
\]

Moreover, its defect is strictly greater than one, whereas a constant component contributes \(\delta_v=\kappa_v\ge1\). Hence a positive-outer, zero-middle-arrow component cannot coexist with any constant component.

At least one positive-outer component has both arrows nonzero: otherwise (2) would give \(A=1\), contradicting (4). Such a component is absolutely irreducible by the [Higgs-chain dichotomy](period-reducible-energy-stratum.md#reducibility-dichotomy). In fact the total outer energy of these irreducible components is at least \(1/2\). No claim of adjoint rigidity is involved.

## Remove the MUM finite-edge cluster

After passing to a subsequence, let \(\mathcal M\) be the maximal connected cluster containing the component with the original MUM marking, using edges whose exact prelimit monodromies have finite order. Integral rank-four finite orders are uniformly bounded, so the [finite-neck image theorem](period-finite-neck-image.md) compares all component normalizations inside this cluster.

The [MUM cluster theorem](period-finite-cluster-escape.md#zero-outer-energy-on-the-mum-cluster) proves

\[
\alpha_v=0\qquad(v\in\mathcal M).
\tag{6}
\]

Its arithmetic input is the growing cubic content \(4n^2\). Its two geometric alternatives are an invariant rational line, handled by the fixed-part theorem after a cover, or an invariant real Lagrangian, handled by the [constant-period lemma](period-real-lagrangian-constant.md#consequence). In particular, the original MUM marking does not lie on a positive-outer component.

Every component of the tree outside \(\mathcal M\) lies in a branch containing only original conifold markings. A branch with at most three such markings has a common fixed vector, and all its further component limits have zero outer energy. This uses the span of its transported vanishing vectors, not a specified standard interval in the original tuple.

Consequently every branch outside \(\mathcal M\) with positive outer energy contains at least four original conifolds. There are nine conifolds altogether. There are therefore at most two such branches. If there are two, their sizes can only be

\[
(4,4)\quad\text{or}\quad(4,5).
\tag{7}
\]

If there is one, its size is at most eight: its complementary stable side contains the original MUM and at least one further original marking. A stable genus-zero tree with only two external ends cannot occur.

These statements concern branches attached to the whole maximal cluster \(\mathcal M\). They do not bound the number of positive components inside a branch of size five or more.

## Use the actual four-conifold profile

The [generic four-conifold filter](period-four-conifold-generic-filter.md#filter-for-the-full-ten-puncture-family) proves that a positive four-conifold branch has a single unsplit five-point carrier. Its four possible full-family profiles are

| Boundary characteristic polynomial | \(a_4\) | \(b_4\) | Carrier boundary type |
| --- | ---: | ---: | --- |
| \(\Phi_{10}\) | \(1/10\) | \(13/10\) | Finite |
| \(\Phi_4^2\) | \(1/4\) | \(5/4\) | Nonzero polarized \([2,2]\) logarithm after a cover |
| \(\Phi_2^2\Phi_6\) | \(1/6\) | \(3/2\) | Positive rank-one logarithm at eigenvalue \(-1\) |
| \(\Phi_2^4\) | \(1/2\) | \(3/2\) | Positive MUM logarithm after squaring |

The first row cannot occur for a positive branch directly attached to \(\mathcal M\). Its distinct eigenvalues make the exact boundary matrix finite of order ten once its integral characteristic polynomial has stabilized. That edge would then belong to \(\mathcal M\), contradicting (6).

Also, a four-conifold branch cannot be the sole positive branch: its entire outer energy is at most \(1/2\), whereas (2) requires one. Thus the global list sharpens to

\[
\boxed{
\begin{array}{ll}
\text{one positive branch:}&C^k,\quad5\le k\le8,\\
\text{two positive branches:}&(C^4,C^4)\text{ or }(C^4,C^5).
\end{array}}
\tag{8}
\]

Each connecting edge in (8) has genuinely infinite-order exact monodromy. Its semisimplified component limit may nevertheless be finite; that weaker condition does not add the edge to \(\mathcal M\).

## The two four-conifold branch case

For branch sizes \((4,4)\), equation (2) gives \(a_4+a'_4=1\). The table forces both branches to have the last profile:

\[
\boxed{\chi=\Phi_2^4,\qquad(a,b)=(1/2,3/2)
\quad\text{on both carriers}.}
\tag{9}
\]

Their \(b\)-degrees already sum to three. Every other component has \(a=0\), and hence \(b\ge0\). Thus every remaining component has \(a=b=0\) and is constant.

The remaining original markings are precisely \(T\) and one conifold. They lie in \(\mathcal M\): a separate stable branch containing only that one conifold cannot exist. With the two attachments to the positive branches, the cluster has four external ends. It has at most two stable components. Thus this case consists of two specified five-point carriers joined through a constant MUM cluster with one or two vertices. The connecting monodromies are still infinite order before taking the limit.

## The four-plus-five branch case

For branch sizes \((4,5)\), all nine conifolds lie in those branches. The cluster \(\mathcal M\) has exactly three external ends: the original MUM marking and the two branch attachments. It is therefore a single three-point component. Write its middle degree as \(b_0\). By (6) and the middle-arrow inequality,

\[
0\le b_0\le\frac12.
\tag{10}
\]

Let \(A_5=\sum_{v\in C^5}a_v\) and \(b_5=\sum_{v\in C^5}b_v\), allowing further subdivision of the five-conifold branch. Then

\[
A_5=1-a_4,
\qquad
b_5=3-b_4-b_0.
\tag{11}
\]

For the rank-one row \(\Phi_2^2\Phi_6\), one can prove \(b_0=0\). Orient the C4 carrier node positively. Its logarithm after a cover is positive rank one at eigenvalue \(-1\); the opposite node on \(\mathcal M\) has the negative sign and must lose that logarithm in its pure component limit. It is therefore finite. The signed top character from the C4 profile is a primitive sixth root, so the middle plane on \(\mathcal M\) has node matrix \(-I\).

On \(\mathcal M\), the original MUM matrix is identity on the unitary outer plane and is unipotent on the middle plane. If its middle logarithm were nonzero, it would have the positive rank-one sign. The three-point product relation would make the other node's middle matrix \(-T^{-1}\), whose square has the negative rank-one logarithm. Its outer plane is unitary, so no further nilpotent block can repair that forbidden sign. Thus \(T\) is identity in this component limit. The other two node matrices are inverse finite matrices, and the component has finite monodromy. It is constant, proving \(b_0=0\).

The resulting necessary branch budgets are

| C4 boundary polynomial | \(A_5\) | \(b_5\) |
| --- | ---: | --- |
| \(\Phi_4^2\) | \(3/4\) | \([5/4,7/4]\) |
| \(\Phi_2^2\Phi_6\) | \(5/6\) | \(3/2\) |
| \(\Phi_2^4\) | \(1/2\) | \([1,3/2]\) |

In the middle row there can be no positive-outer, zero-middle-arrow component anywhere, by the constant-component consequence of (3).

## Remaining scope

The reductions in (8)–(11) are valid for arbitrary stable degeneration of the full tuple and arbitrary transported markings. They do not assume the fixed crossing decomposition from the previous batch. They use actual component representations, integral content, local primitive signs, and Hodge energy; the list is stronger than a count of marked leaves alone.

They leave the conifold-only branches of sizes five through eight and the stated two-branch cases open. A complementary local reduction for a \(TC^3\)-cut is recorded in the [MUM branch budget](period-global-tc3-budget.md); such a cut need not coincide with a branch obtained by removing \(\mathcal M\). The [bridge-size estimate](period-finite-cluster-escape.md#quantitative-size-of-a-separating-bridge) further constrains the infinite-order edges connecting any irreducible carrier to the original MUM component. No global parameter bound or prescribed VHS realization follows yet.

## Thirty-fourth-batch continuation

The [canonical MUM quotient](period-mum-canonical-quotient.md) forces the original \(T_n\) to disappear on its limiting component. Integral quotient width then [excludes double-four carriers](period-double-four-bridge-exclusion.md). The [global refinement](period-global-carrier-refinement.md) reduces four-plus-five to its positive-MUM C4 row; single C5–C8 branches remain. The specific unsplit six-conifold carrier from the previous batch is [excluded with arbitrary complementary TC3 subdivisions](period-six-carrier-attachment-exclusion.md), using the [middle triangle](period-tc3-middle-triangle.md), [two mixed ghosts](period-two-mixed-ghost-exclusion.md) and [positive TC2 calculation](period-tc2-positive-mum.md). Subdivision of the C6 carrier itself is outside that exclusion. Actual irreducible-carrier limits retain Jordan type and sign by [lattice compactness](period-carrier-lattice-compactness.md). The global parameter remains unbounded by these results.
