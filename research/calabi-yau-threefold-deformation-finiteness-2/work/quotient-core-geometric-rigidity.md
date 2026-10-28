# Actual geometry beyond the exceptional cohomological core

Date: 2026-10-28. Status: a quantitative periodic-point lemma and a bounded zero-cycle marking for a finite action with infinite normalizer. The known large-group rigidity theorems checked below do not currently turn the exceptional cohomological structures into torus or \(c_2\)-contraction geometry. The new deductions await independent review; no frozen file is changed.

## An automatic periodic-point bound

Let \(Y\) be a smooth projective threefold with

\[
 K_Y\simeq\mathcal O_Y,
 \qquad H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0.
 \tag{1}
\]

Put

\[
 a=h^{1,1}(Y),\qquad b=h^{2,1}(Y),\qquad N=\max\{a,b\}.
 \tag{2}
\]

**Proposition 1.** If \(f\in\operatorname{Aut}(Y)\) has positive entropy, then

\[
 \operatorname{Fix}(f^n)\ne\varnothing
 \quad\text{for some }1\le n\le N.
 \tag{3}
\]

Equivalently, \(f\) has a periodic point of least period at most \(N\). Simple connectedness is not required.

More precisely, if all the fixed loci in (3) are empty, then \(a=b\), the topological Euler characteristic is zero, and the action of \(f\) on \(H^2(Y,\mathbb Z)/\mathrm{tors}\) is virtually unipotent.

**Proof.** The Hodge vanishings in (1), Serre duality and \(K_Y\simeq\mathcal O_Y\) leave only

\[
 H^1(Y,\Omega_Y^1)=H^{1,1}(Y),\qquad
 H^2(Y,\Omega_Y^1)=H^{1,2}(Y)
 \tag{4}
\]

among the cohomology groups of \(\Omega_Y^1\). Let \(A\) and \(B\) be the respective pullback operators. If \(f^n\) has no fixed point, the holomorphic Lefschetz formula gives

\[
 \operatorname{Tr}(A^n)=\operatorname{Tr}(B^n).
 \tag{5}
\]

The operator \(B\) is unitary for a positive-definite Hermitian form. Indeed \(H^5(Y)=0\), so all of \(H^3(Y)\) is primitive for every Kähler polarization. The intersection form and Hodge decomposition therefore give an automorphism-invariant positive Hermitian form on \(H^{1,2}(Y)\). This is the mechanism used in [Cantat–Paris-Romaskevich–Xie, *Free actions of large groups on complex threefolds*, arXiv:2002.00494v1, Lemma 3.7, pp. 7–8](https://arxiv.org/pdf/2002.00494v1).

Suppose (5) holds for \(1\le n\le N\). Pad the shorter eigenvalue list of \(A\) or \(B\) with zeros to obtain two lists of length \(N\). The first \(N\) power sums agree. Newton identities imply equality of their monic degree-\(N\) characteristic polynomials. Both original operators are invertible, so a padded zero cannot be matched by an original eigenvalue: hence \(a=b\), no padding remains, and the eigenvalue multisets of \(A\) and \(B\) are equal.

Every eigenvalue of \(A\) therefore has modulus one. Since \(H^2(Y,\mathbb C)=H^{1,1}(Y)\) and \(f\) acts integrally on its free lattice, Kronecker's theorem makes those eigenvalues roots of unity. A common positive power is unipotent. In particular \(f\) has zero entropy, contradicting the hypothesis. Finally \(e(Y)=2(a-b)=0\). This proves the stronger assertion and (3). \(\square\)

The cited predecessor lemma assumes absence of every periodic point and then derives virtual unipotence. The new step is the finite power-sum argument: testing only the first \(N\) iterates suffices. The proof uses the actual compact geometry and does not involve a formal cubic, a connected cohomological algebraic closure, or the rational-square selector.

## A bounded marking for an infinite normalizer

Now impose the residual condition

\[
 C_0=\operatorname{Nef}(Y)\cap c_2(Y)^\perp\ne\{0\},
 \qquad C_0\cap N^1(Y)_{\mathbb Q}=\{0\}.
 \tag{6}
\]

The frozen [actual unipotent construction](quotient-null-dynamics.md) implies that every infinite-order automorphism in this residual situation has positive entropy.

**Corollary 2.** Let \(G\le\operatorname{Aut}(Y)\) be finite. If its actual normalizer is infinite, there exist an infinite-order \(f\) centralizing \(G\) and a nonempty reduced zero-dimensional subscheme \(Z\subset Y\) such that

\[
 GZ=Z,\qquad fZ=Z,\qquad
 \operatorname{length}(Z)\le |G|\max\{h^{1,1}(Y),h^{2,1}(Y)\}.
 \tag{7}
\]

For an algebraically bounded collection of sources, the right side has a uniform bound for all such \(G\).

**Proof.** The normalizer modulo the centralizer embeds in the finite group \(\operatorname{Aut}(G)\). Thus the centralizer is infinite. The numerical automorphism representation has finite kernel, and a torsion subgroup of \(\operatorname{GL}_a(\mathbb Z)\) is finite, so the centralizer contains an infinite-order element \(f\). By (6), it has positive entropy. Proposition 1 gives a point \(x\) of least \(f\)-period \(r\le N\). Take the reduced scheme supported on

\[
 \bigcup_{g\in G}\{gx,gfx,\ldots,gf^{r-1}x\}.
 \tag{8}
\]

Commutation makes this set stable under both groups and proves the length bound. Hodge numbers are bounded in a finite-type smooth projective family, while the frozen [finite-subgroup order theorem](finite-cover-descent.md#uniform-finite-group-bound) bounds \(|G|\). \(\square\)

When \(G\) acts freely on \(Y\), it acts freely on the finite set (8), so its length is a positive multiple of \(|G|\). This gives a bounded-length actual marking on the original source. It is not a canonical marking, is not asserted to be invariant under the entire normalizer, and does not bound the graphs of the automorphisms. In particular, passing to the finite-type Hilbert scheme of these markings does not by itself prove finite conjugacy or supply an ample selector. Finite subgroups with finite normalizer are not covered by this corollary.

## Why higher-rank rigidity does not apply automatically

The frozen [covariance theorem](quotient-clifford-covariance.md) isolates the visible connected algebraic Lie images

\[
 \mathfrak{so}(1,3)\oplus\mathfrak{su}(2)
 \quad\text{or}\quad
 \mathfrak{so}(1,7).
 \tag{9}
\]

Both have real rank one. These are algebraic closures of cohomological images; they are not connected holomorphic group actions on \(Y\). In fact contraction with a holomorphic volume form gives

\[
 H^0(Y,T_Y)\simeq H^0(Y,\Omega_Y^2)=0,
 \tag{10}
\]

so \(\operatorname{Aut}^0(Y)\) is trivial. A continuous action of a connected Lie group by holomorphic automorphisms cannot realize a nontrivial lift of (9).

Cantat–Zeghib's [arXiv:0909.1406v1, Theorem A, p. 4](https://arxiv.org/pdf/0909.1406v1) instead concerns an **actual irreducible lattice** in a connected semisimple real group with finite center, no nontrivial compact factor, and real rank at least two. Its alternatives are an action virtually in \(\operatorname{Aut}^0\) or a Kummer action. None of the lattice or higher-rank hypotheses follows from (9). The compact factor in the first alternative does not increase real rank, and it is not an actual subgroup acting continuously on \(Y\).

There is an even stronger obstruction to using maximal commuting-entropy rank. In the residual situation, every infinite abelian subgroup of the actual automorphism group is virtually cyclic. To see this, choose an infinite-order element. Its hyperbolic image is loxodromic. Every commuting element preserves its two endpoints, and the discrete axis stabilizer is finite-by-cyclic. The original hyperbolic-action kernel is finite. A torsion-only subgroup is finite by the integral numerical representation, so this covers all abelian subgroups.

Thus no actual positive-entropy subgroup \(\mathbb Z^2\) exists in (6). The rank-two equality case of [Dinh–Sibony, arXiv:math/0212081v1, main theorem and Theorem 4.7](https://arxiv.org/pdf/math/0212081v1) is disjoint from this residual sector. Likewise, Zhang's torus-quotient theorem in [arXiv:1307.0196v2, Theorem 1.2](https://arxiv.org/pdf/1307.0196v2) requires a solvable Zariski-connected action of maximal dynamical rank \(n-1\), together with its stated minimality, singularity and Hypothesis (C) conditions. A non-elementary rank-one action does not furnish that hypothesis by taking its algebraic closure.

## The missing geometric input

One genuine rank-one rigidity theorem is available when an actual fibration is already present. Under Oguiso's simply-connected Calabi–Yau convention, an abelian fibration with a positive-entropy automorphism preserving it is the specified \(X_3\) fibration; an elliptic fibration with such a biregular automorphism acquires a \(c_2\)-contraction after a birational morphism of its base. These are [arXiv:2401.04298v2, Theorems 1.2 and 1.5(2)](https://arxiv.org/pdf/2401.04298v2). They do not construct a fibration from an irrational cohomological core. The rational-fibration and rational-null sectors are already controlled elsewhere in this unit.

The theorem on free non-amenable actions also requires a property of the whole actual action: [Cantat–Paris-Romaskevich–Xie, Theorem A](https://arxiv.org/pdf/2002.00494v1) forces a compact torus when a non-amenable subgroup acts freely on a compact Kähler manifold of dimension at most three. Freeness of one finite subgroup is not this hypothesis. Proposition 1 makes the distinction concrete: every infinite-order element in (6) has an iterate with a fixed point of bounded period, even when some finite subgroups act freely.

Consequently the checked rigidity inputs leave a precise missing step. One must produce an actual invariant fibration or rational nef null class, or control the geometry of the finite-subgroup fixed orbits sufficiently to obtain conjugacy finiteness. A connected cohomological algebraic closure, including compact multiplicity or triality, supplies none of these automatically. The bounded periodic marking (7) is actual geometric data available in the infinite-normalizer case, but the passage from such a marking to bounded action graphs remains unproved.
