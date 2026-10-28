# Finite action on the irrational Chern-null representation

Date: 2026-10-28. Status: a canonical rational subspace and finite normal subgroup theorem, proved below and awaiting independent review. General numerical triviality of finite actions in arbitrary rank is not claimed.

## Setup

Let \(Y\) be a smooth projective strict Calabi–Yau threefold, and write

\[
 V=N^1(Y)_{\mathbb Q},\qquad
 V^\vee=N_1(Y)_{\mathbb Q},\qquad
 c=c_2(Y),\qquad F(D)=D^3,\qquad
 C_0=\operatorname{Nef}(Y)\cap\ker c.
 \tag{1}
\]

Assume throughout that \(\operatorname{Aut}(Y)\) is infinite and \(C_0\) has no nonzero rational point. The [frozen dynamics theorem](quotient-null-dynamics.md) implies that every infinite-order automorphism has positive entropy. It supplies two independent nef Chern-null eigenclasses for such an automorphism. The [frozen null-face reduction](quotient-null-face.md) implies that every class of \(C_0\) is nonbig. In particular \(c\ne0\).

Put \(S=\operatorname{span}_{\mathbb R}C_0\). By [the common product-ray theorem](quotient-null-face-geometry.md#one-common-product-ray), \(\dim S\ge2\), and there is a canonical nonzero ray \(\mathbb R_{>0}\gamma\subset V^\vee_{\mathbb R}\) such that, after normalization by an ample \(H\),

\[
 DE=(HDE)\gamma\quad(D,E\in S),\qquad
 H\gamma=1.
 \tag{2}
\]

The restriction of \((D,E)\mapsto HDE\) to \(S\) has Lorentz signature. The whole automorphism group preserves \(S\) and the ray of \(\gamma\).

The action on curve classes here is the cohomological pullback, dual inverse to the action on divisor classes. Thus \((f^*D)(f^*\gamma)=D\gamma\).

## A canonical rational subspace fixed by torsion

Let \(W_\gamma\subset V^\vee\) be the smallest rational subspace whose realification contains \(\gamma\). Define

\[
 W=W_\gamma+\mathbb Qc,
 \qquad
 K=\operatorname{Ann}_V(W),
 \qquad
 \mathscr H=\ker\bigl(\operatorname{Aut}(Y)\longrightarrow\operatorname{GL}(W)\bigr).
 \tag{3}
\]

These definitions do not require \(\gamma\) to be algebraic over \(\mathbb Q\). Its rational envelope means the intersection of the rational linear subspaces containing its real ray.

**Proposition 1.** The spaces \(W,K\) are invariant under the actual automorphism group. Every finite subgroup of \(\operatorname{Aut}(Y)\) is contained in the normal subgroup \(\mathscr H\). Consequently every finite subgroup acts trivially on \(V/K\), and every torsion displacement \((g^*-I)V\) lies in the canonical rational space \(K\).

**Proof.** An automorphism takes \(\gamma\) to a positive multiple of itself and has a rational matrix. It therefore preserves its smallest rational envelope \(W_\gamma\); it also preserves \(c\), giving invariance of \(W,K\). If \(g\) has finite order, positivity of its scalar on the \(\gamma\)-ray makes that scalar one. Its rational fixed subspace contains \(\gamma\), hence contains \(W_\gamma\) pointwise. It fixes \(c\) as well. Thus \(g\in\mathscr H\). Duality gives the assertion on \(V/K\). \(\square\)

In particular \(K=0\) forces every finite subgroup to act numerically trivially in any Picard rank. The next result is stronger than this zero-dimensional case: it bounds all finite actions even when their numerical action inside \(K\) is not proved trivial.

## A finite normal subgroup containing every finite action

**Theorem 2.** If \(\dim K\le3\), the normal subgroup \(\mathscr H\) is finite. Therefore all finite subgroups of \(\operatorname{Aut}(Y)\) lie in one finite normal subgroup. In particular there are finitely many actual finite subgroups, hence finitely many conjugacy classes and a bounded invariant ample selector on this fixed source.

**Proof.** For a positive-entropy automorphism \(f\), choose nef eigenclasses

\[
 f^*\alpha_+=\lambda_+\alpha_+,
 \qquad
 f^*\alpha_-=\lambda_-^{-1}\alpha_-,
 \qquad
 \lambda_+=d_1(f)>1,\quad
 \lambda_-=d_1(f^{-1})>1.
\]

The classes are independent. The Lorentz inequality for nef classes gives \(H\alpha_+\alpha_->0\), so (2) makes their product a nonzero multiple of \(\gamma\). Cup-product compatibility therefore determines the character on the common ray:

\[
 f^*\gamma=\frac{\lambda_+}{\lambda_-}\gamma.
 \tag{4}
\]

Suppose \(f\in\mathscr H\) has infinite order. It has positive entropy by the frozen polynomial-orbit theorem. Since it fixes \(\gamma\), (4) gives \(\lambda_+=\lambda_-=\lambda>1\). Also its action on \(V/K\) is the identity. Both nonunit nef eigenclasses therefore belong to \(K_{\mathbb R}\).

The restriction \(A=f^*|_K\) preserves the lattice \(K\cap\operatorname{Pic}(Y)/\operatorname{tors}\). It has eigenvalues \(\lambda,\lambda^{-1}\). In dimension two its characteristic polynomial is \(t^2-at+1\), with \(a\in\mathbb Z\). In dimension three the remaining eigenvalue is \(\varepsilon=\det A\in\{1,-1\}\), and its characteristic polynomial is

\[
 (t-\varepsilon)(t^2-at+1),\qquad a\in\mathbb Z.
 \tag{5}
\]

Dimension at most one is impossible. In dimensions two or three the reciprocal roots are distinct and simple. Hence

\[
 E=\ker(A^2-aA+I)
 =\mathbb R\alpha_++\mathbb R\alpha_-
 \tag{6}
\]

is a rational plane. Its positive eigenvector cone has nonempty relative interior in \(E\), consists of nef Chern-null classes, and therefore contains a nonzero rational point. This contradicts the standing hypothesis.

It follows that every element of \(\mathscr H\) has finite order. Its numerical image is a torsion subgroup of \(\operatorname{GL}(\operatorname{Pic}(Y)/\operatorname{tors})\), hence finite: intersection with the torsion-free level-three principal congruence subgroup is trivial. The numerical kernel of \(\operatorname{Aut}(Y)\) is finite, by the polarized-automorphism argument retained in the dynamics note. Thus \(\mathscr H\) itself is finite.

There are only finitely many subgroups of this finite group. For an ample line bundle \(L\), the tensor product \(\bigotimes_{h\in\mathscr H}h^*L\) is ample and admits the permutation linearization for \(\mathscr H\). It is an invariant ample selector simultaneously for every finite subgroup. Its cube is a finite constant depending on the fixed source and the chosen \(L\). For a free subgroup it descends to an ample quotient bundle, whose cube is divided by the subgroup order. \(\square\)

The proof uses actual infinite-order automorphisms in \(\mathscr H\). It does not replace a Jordan factor by an automorphism, or replace the automorphism group by the integral stabilizer of its tensors.

For an algebraically bounded family of sources satisfying the theorem, the order of \(\mathscr H\) is uniformly bounded by [the retained finite-subgroup bound](finite-cover-descent.md#uniform-finite-group-bound). Thus the number of actual finite subgroups in each fiber is uniformly finite as well. This order bound alone does not give a uniform cube for the particular tensor product above. In a deformation argument, finite generic action fibers can instead be inserted into the retained separated-étale action-space construction; that additional family step belongs to [the action companion](quotient-irrational-action.md).

## Consequence in rank five

If \(\rho(Y)=5\) and \(\gamma\) is not proportional to \(c\), then \(\dim W\ge2\), so \(\dim K\le3\). Theorem 2 applies. More generally it applies in every rank whenever

\[
 \dim(W_\gamma+\mathbb Qc)\ge\rho(Y)-3.
 \tag{7}
\]

If \(\gamma\) is proportional to \(c\), then \(W=\mathbb Qc\), \(K=\ker c\), and \(\mathscr H=\operatorname{Aut}(Y)\). Equation (4) shows that every positive-entropy automorphism has equal first and second dynamical degrees. Moreover

\[
 S\subset\operatorname{Sing}\bigl(F|_{\ker c}\bigr),
 \tag{8}
\]

where the singular locus is the affine one: for \(D\in S\), its derivative in a direction \(u\in\ker c\) is \(3D^2u=0\) by (2). This observation is a consequence of the common ray; it does not assert rationality of the singular locus's chosen component.

The stronger rank-five conclusion obtained from the dimension of the face span and the discrete Lorentz action is recorded in the parallel geometry route and integrated in [the action companion](quotient-irrational-action.md). Theorem 2 above is independent of that argument and applies in arbitrary rank under (7).

## Exact remaining alternative

In arbitrary rank, the universal group-theoretic restriction proved here is (3): every finite subgroup acts inside one canonical rational divisor subspace \(K\). If \(\dim K\le3\), all finite actions lie in one finite normal subgroup. An infinite \(\mathscr H\) would require \(\dim K\ge4\) and an actual positive-entropy element with equal dynamical degrees whose reciprocal nef eigenplane is irrational. This is a necessary alternative, not an actual compact counterexample.

No claim is made that every finite subgroup acts numerically trivially in all ranks, that the actual automorphism group is arithmetic, or that a rational-point-free full null face has been constructed. The compact irrational minimal-face example in [the geometry note](quotient-null-face-geometry.md#an-actual-irrational-minimal-face-of-numerical-dimension-two) has additional big rational points in its full Chern-null face and does not meet the standing hypothesis here.
