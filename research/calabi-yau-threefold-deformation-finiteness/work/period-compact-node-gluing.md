# A compact node centralizer prevents integral escape

Date: 2026-10-14. This gives a global restriction on a degenerating sequence of rank-four integral polarized variations. If all nodes in its limiting tree have compact real symplectic centralizers, the primitive MUM invariant stays bounded. In particular, a node with characteristic polynomial \(\Phi_{10}\) cannot by itself account for an unbounded sequence. This does not exclude a tree containing other node types.

## Statement

Let \(U_j\) be punctured projective lines of a fixed topological type, carrying polarized integral weight-three variations of Hodge numbers \((1,1,1,1)\). Suppose one labeled peripheral monodromy \(T_j\) is regular unipotent. Define

\[
\mu(T_j)=\gcd\{\text{entries of }(T_j-I)^3\}>0
\]

in an integral basis. Pass to a stable limit of the pointed bases and independently normalize the period maps on its components, as in [component convergence](period-component-energy.md). Let \(A_{v,e}\) be the resulting real monodromy at an end of a node.

**Proposition.** If every \(A_{v,e}\) has compact centralizer in \(\operatorname{Sp}_4(\mathbf R)\), then \(\mu(T_j)\) is bounded along that sequence.

The hypothesis includes every node with four distinct nonreal eigenvalues. In the integral setting this includes the cyclotomic characteristic polynomials

\[
\Phi_5,\quad\Phi_8,\quad\Phi_{10},\quad\Phi_{12},
\]

and products of two distinct members of \(\{\Phi_3,\Phi_4,\Phi_6\}\). The real signed conjugacy class does not affect compactness in this simple-spectrum case: its centralizer is a product of two circle groups.

Consequently, any hypothetical realization of the [ten-puncture family](period-mum-content-counterfamily.md) with \(n_j\to\infty\), for which \(\mu(T_j)=4n_j^2\), must have at least one node whose component limit has noncompact centralizer. This conclusion concerns the whole limiting tree, rather than only a fixed marked curve.

There is a short arithmetic description of the possible exceptions. A reciprocal integral degree-four polynomial all of whose roots are roots of unity, with no root \(1\) or \(-1\), is either one of the simple-spectrum polynomials above or

\[
\Phi_3^2,\qquad\Phi_4^2,\qquad\Phi_6^2.
\]

Thus an escaping sequence must have a node with eigenvalue \(1\) or \(-1\), or a repeated nonreal cyclotomic pair of one of these three orders. In the latter case a finite semisimple node is exceptional only when its Hermitian eigenspaces are indefinite; definite eigenspaces again have compact centralizer. This is a necessary condition, not a realization statement for the remaining types.

## Alignment across one node

Write \(G=\operatorname{Sp}_4(\mathbf R)\). The elementary input is the following properness fact.

**Lemma.** Suppose \(a_j\to a\) and \(b_j\to b\) in \(G\), where

\[
b_j=g_j a_j g_j^{-1}.
\tag{1}
\]

Assume that their characteristic polynomials stabilize and that the limits are elliptic with compact centralizer. Then the sequence \(g_j\) has a bounded subsequence. In fact it is contained in a compact subset after discarding finitely many terms.

Here is a direct proof in the simple-spectrum case relevant to \(\Phi_{10}\). Spectral projectors onto the four eigenspaces are polynomial expressions in \(a_j\), because the distinct eigenvalues are fixed. The projectors therefore converge. Choose eigenvectors continuously near the limit and normalize their nonzero Hermitian pairings \(iS(z,\bar z)\) to \(+1\) or \(-1\). Taking real and imaginary parts gives symplectic frames depending continuously on \(j\). Thus bounded elements \(p_j,q_j\in G\), with bounded inverses, bring \(a_j,b_j\) to one fixed finite rotation matrix \(a_0\). Equation (1) then says

\[
q_j^{-1}g_jp_j\in Z_G(a_0).
\tag{2}
\]

The latter group is a two-dimensional compact torus, proving the claim. Conjugate matrices have the same signed eigenspace data, so the two normal forms can indeed be chosen to be the same.

The same proof allows repeated nonreal eigenvalues when their Hermitian eigenspaces are definite: use orthonormal frames in those spaces. This is precisely the compact-centralizer condition. Eigenvalues \(1\) or \(-1\) instead give a noncompact symplectic factor; an indefinite nonreal eigenspace gives a noncompact unitary factor. If the nearby matrices initially have a Jordan part, their generalized eigenspaces still have definite Hermitian form for large \(j\). A unitary operator on a definite space is diagonalizable, so that Jordan part vanishes. Fixed characteristic polynomial then gives the same finite normal form and proves (2).

The characteristic-polynomial stabilization needed here is automatic for a node in the proposed application. The matrices before real normalization are integral. Convergence bounds their characteristic-polynomial coefficients, so a subsequence has constant coefficients. The limiting local monodromy has unit-modulus spectrum. Its characteristic polynomial is integral and all its roots have modulus one, so the roots are roots of unity. Compact centralizer then ensures semisimplicity, hence finite order.

## A common normalization for the tree

Choose the component markings supplied by plumbing, allowing all their dependence on \(j\). Fix paths along the dual tree to put the exact component restrictions into one common fiber. Denote those restrictions by \(\rho_{v,j}\). For each component, period-map normalization supplies \(h_{v,j}\in G\) such that every member of a fixed finite generating list

\[
h_{v,j}\rho_{v,j}(\gamma)h_{v,j}^{-1}
\]

converges. The lists include all original punctures retained there and all its node loops. This is the [Schwarz-bound compactness construction](period-component-energy.md), and requires no persistence of an integral lattice in an individual normalized component.

At an edge joining \(v\) and \(w\), use the inverse orientation on one of the two node loops. Their exact common-fiber monodromy is then the same matrix \(M_{e,j}\). The two normalized matrices are related by

\[
h_{w,j}M_{e,j}h_{w,j}^{-1}
=(h_{w,j}h_{v,j}^{-1})
\bigl(h_{v,j}M_{e,j}h_{v,j}^{-1}\bigr)
(h_{w,j}h_{v,j}^{-1})^{-1}.
\tag{3}
\]

The lemma makes \(h_{w,j}h_{v,j}^{-1}\) bounded. Because the graph is a finite tree, multiplying these relative transformations along its paths shows that every \(h_{v,j}h_{v_0,j}^{-1}\) is bounded for a chosen root \(v_0\). Therefore the one normalization \(h_{v_0,j}\) makes **all** component generators bounded simultaneously.

By van Kampen, those component generators generate the entire punctured-sphere group. Choosing paths along a tree introduces no additional stable-letter generator. It follows that a fixed finite generating list for the full, newly marked representation is bounded in this common normalization. Internal braids and twists are allowed: they are absorbed in the plumbing markings and in the exact identifications used in (3).

This is stronger than independent bounded characters on the components. At a noncompact centralizer, their relative normalizations can diverge while each component character remains bounded; precisely that possibility is removed by (2).

## Recovering the integral invariant

Choose finitely many trace words determining a semisimple complex rank-four representation of the full finitely generated group. Their normalized matrices are bounded, while their traces are integers. A subsequence therefore has one fixed trace list. The global representations are semisimple, as they underlie polarized variations on smooth algebraic curves, and hence their complex isomorphism class is constant along this subsequence.

The existing [integral-lattice argument](period-integrality.md#a-regular-unipotent-element-controls-the-lattice) applies directly. For completeness, its two relevant steps are as follows.

* Complex-isomorphic rational representations are rationally isomorphic: their intertwining matrices form a rational linear space, and the determinant-nonzero locus has a rational point if it has a complex point.
* A semisimple rational representation containing a regular unipotent element is absolutely irreducible. Its integral image ring has finite additive index in a full matrix ring. After rational homothety, every invariant lattice lies between \(M L_0\) and \(L_0\) for one fixed integer \(M\), leaving only finitely many integral matrix realizations.

The labeled MUM loop is one fixed peripheral word in these markings. Thus its cubic gcd takes only finitely many values, proving the proposition. Changing the marking does not change that gcd: it changes a peripheral matrix only by conjugation, while orientation-preserving markings retain the positive primitive peripheral loop.

No saturation hypothesis on the lattice generated by conifold vectors was used. In particular, this is not an attempted inference from the already bounded global determinant gcd to the local MUM content.

## Scope for the finite leaf

The [actual order-ten block](period-actual-finite-cluster.md) has a finite node with characteristic polynomial \(\Phi_{10}\). If that edge is present in a larger stable tree, it cannot separate independently diverging real normalizations: equation (3) aligns its two adjacent components with bounded relative transformation. If those two sides each remain single components, the proposition already bounds \(n\), independently of the stronger fact that the actual whole leaf has no CY-type realization. The separate [finite-leaf tree theorem](period-finite-leaf-tree.md) goes further for this particular tuple: it excludes every subdivision of that leaf and gives a uniform lower bound for its separating curve.

In other decompositions, however, the remaining edges must still be analyzed. Nodes produced by two or three conifolds can have an eigenvalue-one subspace and noncompact centralizer. The [constant-side zero-outer pattern](period-constant-zero-outer.md) explicitly uses such a centralizer to shrink a unipotent factor on one component. The proposition neither aligns across those edges nor excludes their occurrence. Thus it rules out escape supported only on regular finite nodes; it does not establish a uniform bound for the full ten-puncture family.
