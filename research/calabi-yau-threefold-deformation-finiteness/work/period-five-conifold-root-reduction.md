# A five-conifold branch has only one zero-outer root alternative

Date: 2026-10-16. Batch 35. This is a structural reduction for the C5 branch in the remaining [four-plus-five configuration](period-global-carrier-refinement.md#remaining-scope). It allows arbitrary stable subdivision and transported markings. No new matrix search or earlier certificate rerun is used.

## Input and root dichotomy

The C5 branch has five original positive primitive conifolds and one external attachment. Its total parabolic Hodge degrees are

\[
\sum a_v=\frac12,\qquad \sum b_v=\frac32,
\qquad
a_v=\operatorname{pardeg}E_v^{3,0},\quad
b_v=\operatorname{pardeg}E_v^{2,1}.
\tag{1}
\]

Its exact external monodromy has characteristic polynomial \((X+1)^4\). The central original-MUM component is constant, and every positive-outer component in this branch is absolutely irreducible. These are the accepted conclusions of the [preceding refinement](period-global-carrier-refinement.md).

Let \(Z\) be the component incident to the external attachment. There are two alternatives:

* \(a_Z>0\). Then \(Z\) is absolutely irreducible, and the full exact external Jordan type and primitive sign are retained by [lattice compactness](period-carrier-lattice-compactness.md#rank-and-jordan-retention). The residue argument below forces a nonzero external outer residue, so the only retained types are positive MUM and negative \([2,2]\). After inversion, both are absent from the [central quotient sign table](period-central-mum-quotient.md#exhaustive-list-and-integral-sharpness). Thus this application does not require the separate rank-one content argument.
* \(a_Z=0\). Then the entire C5 branch has exactly two components, as proved below: a constant three-point root with one original conifold, and an unsplit four-conifold carrier of profile \((a,b)=(1/2,3/2)\).

Thus internal C2 and C3 subtrees need not be separately enumerated to control the zero-outer-root alternative.

## A positive root has a nonzero outer boundary residue

There is also a useful Hodge refinement of the first alternative: whenever \(a_Z>0\), the outer Higgs residue at the C5 external node is nonzero. All four external weights are \(1/2\), so this is equivalent to external outer parabolic order zero.

First suppose no child contains four original conifolds. All children then contain two or three conifolds and have zero outer energy. Thus \(a_Z=1/2\). Write \(r\) for the number of retained original conifolds, \(\kappa\) for the root's logarithmic canonical degree, and \(\delta_{\alpha,i},\delta_{\beta,i}\) for the local orders at a child node. The divisor inequalities give

\[
\kappa+b_Z-\frac12\ge r+\sum_i\delta_{\alpha,i}
+\delta_{\alpha,\mathrm{ext}},
\qquad
\kappa-2b_Z\ge\sum_i\delta_{\beta,i}
+\delta_{\beta,\mathrm{ext}}.
\tag{2}
\]

Every pair child has

\[
\delta_{\alpha,i}+\frac12\delta_{\beta,i}\ge1.
\tag{3}
\]

Indeed, a dependent pair consists of proportional primitive vectors, giving a positive rank-one node and orders at least \((1,0)\). For an independent pair, irreducible-root Jordan retention excludes the positive rank-two square-zero product and the negative rank-one logarithm at eigenvalue \(-1\). Only the finite order-six pair remains. Its top character is one by the [small-branch holonomy argument](period-exterior-k-zero-outer.md#a-small-conifold-branch-has-trivial-top-character), and its signed middle weight is \(5/6\), giving orders at least \((5/6,1/3)\). These are the [pair signs and local orders](period-exterior-k-zero-outer.md#local-outer-arrow-order). Both surviving cases attain the lower bound one in (3).

The complete child-size list and its consequences are

| Child size | \(r\) | \(\kappa\) | Consequence of (2) |
| --- | ---: | ---: | --- |
| None | 5 | 4 | \(b_Z=3/2\); the five original zeros exhaust the outer divisor |
| \(2\) | 3 | 3 | Both inequalities saturate; \(b_Z=3/2\) for the dependent pair or \(4/3\) for the finite pair |
| \(3\) | 2 | 2 | The outer divisor saturates, by the weight argument below |
| \(2,2\) | 1 | 2 | Impossible: (2) allows total pair contribution at most \(3/2\), while (3) requires two |
| \(2,3\) | 0 | 1 | The pair exhausts the combined bound; both triple orders and both external orders are zero |

For the triple-only row, (2) gives \(1/2\le b_Z\le1\). The triple node has top weight zero, again by small-branch holonomy; write its middle weight as \(\theta\in[0,1)\). The remaining weights are zero at the original conifolds and \(1/2\) at the external node. Thus

\[
b_Z\equiv\frac12+\theta\pmod{\mathbf Z}.
\]

The interval for \(b_Z\) forces \(0\le\theta\le1/2\) and \(b_Z=1/2+\theta\). The triple's outer order is at least \(\theta\), so the outer divisor degree \(2+\theta\) is exhausted by the two original conifold zeros and that triple contribution. Its external order is zero.

For the last row, adding the first inequality of (2) to half the second allows total local contribution only one. The pair already contributes at least one by (3), so every other contribution vanishes. In particular the external outer and middle residues are nonzero. These arguments permit the pair or triple child itself to subdivide.

If a C4 child is present, the complement has one retained conifold and no additional component, so the root is three-pointed. If this child has zero outer energy, then \(a_Z=1/2\), and the conifold zero and middle-arrow inequality force \(b_Z=1/2\). The outer divisor has degree one and is exhausted by that conifold. If the C4 child is positive, use its four accepted profiles. The \(\Phi_{10}\) and \(\Phi_2^2\Phi_6\) rows leave \(b_Z<a_Z\), contradicting the mandatory conifold zero. The \(\Phi_2^4\) row leaves \(a_Z=0\). The remaining \(\Phi_4^2\) row leaves \(a_Z=b_Z=1/4\), again with outer divisor degree one exhausted by the conifold. Thus the external outer residue is nonzero in every positive-root case.

By the signed pure-CY boundary classification, this nonzero outer residue makes the retained external boundary either positive regular MUM or negative rank-two square-zero type \([2,2]\), after removing its scalar semisimple part. The [central quotient sign table](period-central-mum-quotient.md) excludes both. Thus the positive-root case needs no separate rank-one content argument.

## The positive descendant consumes four markings

Assume \(a_Z=0\). Equation (1) supplies a positive-outer descendant. Choose the child subtree of \(Z\) containing it. A subtree with at most three original conifolds has zero outer arrow on every component, by the [fixed-vector small-branch argument](period-exterior-k-zero-outer.md#a-small-conifold-branch-has-trivial-top-character). The chosen child therefore contains at least four original conifolds.

It cannot contain all five. If it did, the part of the tree between that child and the external attachment would have only two external ends and no original marking. A finite genus-zero tree all of whose vertices have at least three special points cannot have only two external ends. Equivalently, for a connected stable tree with \(m\) external ends,

\[
\sum_v(m_v-2)=m-2,
\tag{4}
\]

where every summand is at least one.

The positive child therefore contains exactly four original conifolds, and it is the unique positive child. Its complement inside the C5 branch has three external ends: the original external attachment, the child attachment, and the one remaining original conifold. Applying (4) with \(m=3\) shows that this complement consists of exactly one three-point component. It is \(Z\). There is no intervening chain or additional zero-outer subtree.

## The carrier profile and constancy of the root

The [generic four-conifold theorem](period-four-conifold-generic-filter.md#filter-for-the-full-ten-puncture-family) makes the child an unsplit five-point carrier containing its boundary and all four original conifolds. Its four possible full-family profiles have outer degrees

\[
\frac1{10},\qquad\frac14,\qquad\frac16,\qquad\frac12.
\]

Since \(a_Z=0\), conservation in (1) requires the child's outer degree to be \(1/2\). It is therefore precisely the \(\Phi_2^4\) row:

\[
\boxed{
(a_4,b_4)=\left(\frac12,\frac32\right),
\qquad
Q_4=-U,
\quad U\text{ positive regular unipotent}.
}
\tag{5}
\]

Here \(Q_4\) is the boundary monodromy in the carrier orientation. Its positive regular MUM type after squaring is retained exactly on the irreducible carrier. Because all eigenvalues are \(-1\), its semisimple part is \(-I\), so writing \(Q_4=-U\) is unambiguous.

The child's middle degree already exhausts the second equality in (1). Hence \(b_Z=0\). Together with \(a_Z=0\), the two arrow-energy identities give zero energy for both Higgs arrows on \(Z\). Thus \(Z\) is constant. The entire C5 tree is exactly

\[
\boxed{
\text{external node}\longleftrightarrow
\text{constant root with one conifold}\longleftrightarrow
\text{unsplit C4 carrier of profile }(1/2,3/2).
}
\tag{6}
\]

## The external node is again positive MUM

Let \(C=\tau_v\) be the root's retained original conifold, and let \(Q_5\) be the C5 external monodromy in its branch orientation. Choose the peripheral order on the three-point root so that

\[
Q_5 C Q_4^{-1}=I,
\qquad Q_5=Q_4C^{-1}=-U\tau_v^{-1}.
\tag{7}
\]

Changing the chosen order only conjugates the relevant product. The external characteristic polynomial is \((X+1)^4\), so

\[
V=-Q_5=U\tau_v^{-1}
\]

is unipotent. The [isospectral insertion lemma](period-c4-c5-chain-exclusion.md#isospectral-insertion) proves that it is positive regular unipotent. More precisely, if

\[
(U-I)^3=\kappa uu^tJ,\qquad (U-I)v=\rho u,
\qquad \kappa>0,
\]

the lemma gives

\[
(V-I)^3=(\kappa+\rho^2)uu^tJ.
\tag{8}
\]

Thus the C5 external node in (6) has the same positive MUM type after removing \(-I\). The [constant-root chain exclusion](period-c4-c5-chain-exclusion.md#constant-root-chain), using the [central quotient theorem](period-central-mum-quotient.md), excludes this final alternative.

The structural assertion (6) uses only the branch energy totals, stability, the small-conifold fixed-vector argument, and the generic C4 carrier theorem. The exclusion following it additionally uses the two new Batch 35 algebraic results just cited. It does not assume that a zero-outer root retains its own exact boundary Jordan form under normalization.
