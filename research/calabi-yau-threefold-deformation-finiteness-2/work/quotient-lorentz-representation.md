# Rational representation of the non-elementary Lorentz core

Date: 2026-10-28. Status: an arbitrary-rank dimension obstruction and actual virtual-cyclicity theorem, proved below and awaiting independent review. No arithmeticity or finite-generation hypothesis on the actual automorphism group is used.

## Result and retained input

Let \(Y\) be a smooth projective strict Calabi–Yau threefold with infinite automorphism group. Write

\[
 V=N^1(Y)_{\mathbb Q},\qquad
 c=c_2(Y),\qquad
 C_0=\operatorname{Nef}(Y)\cap\ker c,
 \qquad C_0\cap V=\{0\}.
 \tag{1}
\]

Put \(S=\operatorname{span}_{\mathbb R}C_0\). The [frozen common product-ray theorem](quotient-null-face-geometry.md#one-common-product-ray) gives a canonical curve ray \(\mathbb R_{>0}\gamma\) and a nondegenerate Lorentz form \(q\) on \(S\), with

\[
 DE=q(D,E)\gamma\quad(D,E\in S).
 \tag{2}
\]

The actual numerical action is conformal for \(q\); dividing each matrix by the positive square root of its similitude factor gives an action on hyperbolic space. By [the frozen hyperbolic-action theorem](quotient-irrational-cone.md#discreteness-from-the-integral-entropy-gap), that action has discrete image \(\Delta\), finite kernel, and no parabolic elements. Every infinite-order automorphism acts loxodromically, with its two endpoints represented by nef Perron classes in \(C_0\).

Let \(W_\gamma\subset V^\vee\) be the rational envelope of \(\gamma\), and put

\[
 W=W_\gamma+\mathbb Qc,
 \qquad K=\operatorname{Ann}_V(W),\qquad k=\dim_{\mathbb Q}K.
 \tag{3}
\]

These are the canonical rational invariant spaces of [the preceding representation note](quotient-irrational-representation.md#finite-action-on-the-irrational-chern-null-representation). Their definition does not assume algebraic coordinates for \(\gamma\).

**Theorem.** If \(\Delta\) is non-elementary, its minimal Lorentz core \(L\subset S\) is contained in \(K_{\mathbb R}\), is absolutely irreducible, and satisfies

\[
 k\ge2\dim_{\mathbb R}L\ge6.
 \tag{4}
\]

Consequently, if \(k\le5\), the actual group \(\operatorname{Aut}(Y)\) is virtually infinite cyclic. It has finitely many actual conjugacy classes of finite subgroups and of free actions by any fixed finite group. On this fixed source there is a uniformly bounded ample selector invariant under each finite subgroup, after actual automorphism conjugacy.

Since \(c\ne0\), one has \(k\le\rho(Y)-1\). Thus the conclusion applies to every source satisfying (1) with \(\rho(Y)\le6\). It also applies when \(\rho(Y)=7\) and \(\gamma\) is not proportional to \(c\), since then \(\dim W\ge2\).

Here “non-elementary” means that the hyperbolic action fixes neither a point in hyperbolic space nor a boundary point, and preserves no geodesic. The loxodromic eigenspace description and the common-endpoint property for discrete real-hyperbolic groups are recalled in [Kapovich, *Dirichlet fundamental domains and topology of projective varieties*, Section 2, PDF pp. 5–6](https://www.math.ucdavis.edu/~kapovich/EPR/tiling.pdf). The representation argument below is given in full.

## The Lorentz core is absolutely irreducible

Let \(\Gamma\) be the actual rational numerical image on \(V\); using inverse pullback if necessary makes it a left action. The scalar normalization defining \(\Delta\) does not change invariant linear subspaces. Suppose \(\Delta\) is non-elementary. Define \(L\) as the real span of the two nef Perron rays of every infinite-order element.

The space \(L\) is invariant: conjugation carries the endpoint rays of one loxodromic to those of another. It contains two independent future null vectors with positive pairing, so it contains a positive vector. Thus \(q|_L\) is nondegenerate and Lorentzian. If \(\dim L=2\), its hyperbolic line would be invariant, contradicting non-elementarity. Hence \(\dim L\ge3\).

**Lemma 1.** The real representation on \(L\) is irreducible.

**Proof.** Let \(E\subset L\) be an invariant real subspace. If \(q|_E\) is degenerate, its radical is a nonzero invariant totally isotropic subspace. A Lorentz space has totally isotropic dimension at most one. Thus the group preserves a null line and fixes a boundary point, a contradiction.

If \(E\) is nondegenerate, either \(E\) or its orthogonal complement is negative definite. A normalized loxodromic acts with unit-modulus eigenvalues on a negative-definite invariant subspace, so its two endpoint eigenvectors lie in the complementary Lorentz subspace. If \(E\) is Lorentzian, all Perron rays lie in \(E\), forcing \(E=L\) by definition of \(L\). If \(E\) is negative definite, all Perron rays lie in \(E^\perp\), forcing \(E=0\). These are the only possibilities. \(\square\)

This also identifies \(L\) as the minimal invariant Lorentz subspace: every invariant Lorentz subspace has negative-definite orthogonal complement and therefore contains all loxodromic endpoint rays.

**Lemma 2.** The complex representation on \(L_{\mathbb C}\) is irreducible.

**Proof.** Choose a loxodromic element. On \(L\), its actual unnormalized matrix \(A\) has a simple positive eigenvalue of strictly largest modulus. Indeed the normalized Lorentz matrix has eigenvalues \(r,r^{-1}\), with \(r>1\), on its endpoint plane and unit-modulus eigenvalues on its negative-definite complement; multiplication by a positive scalar does not alter this simplicity or modulus ordering. Let \(P\) be its real rank-one spectral projector. This projector is a real polynomial in \(A\).

Let \(E\subset L_{\mathbb C}\) be a complex invariant subspace. If \(PE\ne0\), then \(E\) contains the complexification of the dominant real eigenline. The real orbit of any nonzero vector on that line spans \(L\) by Lemma 1, so \(E=L_{\mathbb C}\).

If \(PE=0\), invariance gives \(E\subset\bigcap_{g\in\Gamma}\ker(Pg)_{\mathbb C}\). The corresponding real intersection is an invariant proper subspace of \(L\), hence zero by Lemma 1. Because the ambient dimension is finite, a finite subcollection of these kernels already has zero intersection; its complexification also has zero intersection. Thus \(E=0\). \(\square\)

No semisimplicity of \(V\), of \(K\), or of the group algebra has been assumed. Absolute irreducibility is proved for this particular core using a proximal actual matrix.

## Descent without an algebraicity assumption

We use two elementary rational-representation facts. They apply to an arbitrary group of rational matrices, without finite generation.

**Lemma 3.** If a complex subspace \(E\subset\mathbb C^n\) is invariant under every field automorphism of \(\mathbb C\) fixing \(\mathbb Q\), then \(E\) is defined over \(\mathbb Q\).

**Proof.** Choose rational coordinate projections that express \(E\) as the graph of a matrix in a Grassmannian chart. The graph matrix is unique in that chart. Invariance under all \(\sigma\in\operatorname{Aut}(\mathbb C/\mathbb Q)\) fixes every matrix entry. The fixed field of this automorphism group is \(\mathbb Q\), so the graph matrix is rational. \(\square\)

This use of the full automorphism group of \(\mathbb C/\mathbb Q\), rather than only \(\operatorname{Gal}(\overline{\mathbb Q}/\mathbb Q)\), is intentional. No prior algebraicity of the subspace's coordinates is needed. The fixed-field fact follows by extending a nontrivial algebraic conjugation, or an automorphism moving a chosen transcendental element, to an algebraic closure of a transcendence-basis field.

**Lemma 4.** For \(v\in\mathbb C^n\), the complexification of its rational envelope is the complex span of \(\{\sigma v:\sigma\in\operatorname{Aut}(\mathbb C/\mathbb Q)\}\).

**Proof.** This span is Galois-invariant, so Lemma 3 makes it rational. It contains \(v\), and is contained in every rational subspace containing \(v\). It is therefore precisely the rational envelope. \(\square\)

**Lemma 5.** Let \(M\) be a rational representation of \(\Gamma\), and let \(E\subset M_{\mathbb C}\) be a complex irreducible submodule of dimension \(d\). If \(2d>\dim M\), then \(E\) is rational.

**Proof.** Each \(\sigma E\) is a \(\Gamma\)-invariant irreducible subspace of the same dimension, because every \(\Gamma\)-matrix is rational. The dimension inequality gives \(E\cap\sigma E\ne0\). This intersection is invariant; irreducibility gives \(E=\sigma E\). Lemma 3 now descends \(E\) to \(\mathbb Q\). \(\square\)

This argument uses neither a decomposition of \(M\) into irreducibles nor a finite Galois orbit. Distinct conjugates need not all be linearly independent; only the dimension estimate for two subspaces is used.

## Placement inside the canonical subspace

For each \(A\in\Gamma\), the compatible curve-class action satisfies

\[
 A\gamma=\chi(A)\gamma,
 \qquad\chi(A)>0.
 \tag{5}
\]

Apply \(\sigma\in\operatorname{Aut}(\mathbb C/\mathbb Q)\) in a rational basis of \(V^\vee\). Since \(A\) has rational entries,

\[
 A(\sigma\gamma)=\sigma(\chi(A))\,\sigma\gamma.
 \tag{6}
\]

Thus every conjugate of \(\gamma\) is a character vector. Its restriction to \(L_{\mathbb C}\), viewed as a linear functional, has an invariant kernel. If that restriction were nonzero, it would give an invariant hyperplane in the irreducible representation of dimension at least three. Hence every \(\sigma\gamma\) annihilates \(L_{\mathbb C}\). The invariant Chern functional \(c\) annihilates it for the same reason, or directly because \(L\subset C_0\)'s linear span.

By Lemma 4 the conjugates span \((W_\gamma)_{\mathbb C}\). We have proved

\[
 L\subset\operatorname{Ann}(W_\gamma+\mathbb Qc)_{\mathbb R}
 =K_{\mathbb R}.
 \tag{7}
\]

Apply Lemma 5 to \(M=K\) and \(E=L_{\mathbb C}\). If \(2\dim L>k\), then \(L\) is rational. Choose finitely many of its nef Perron generators forming a real basis. Their strictly positive combinations form a nonempty open cone in \(L\), entirely contained in \(C_0\). A rational \(L\) has a nonzero rational point in that open cone, contrary to (1). Therefore \(k\ge2\dim L\), proving (4).

The argument applies to the actual conformal action. Normalizing it to an orthogonal action was used only to identify the invariant core and its simple dominant eigenline. Galois descent is applied to the unnormalized rational matrices.

## Elementary image and finite-subgroup conjugacy

If \(k\le5\), (4) excludes a non-elementary image. The discrete image \(\Delta\) is infinite and contains a loxodromic element, because the actual group is infinite and the hyperbolic-action kernel is finite.

An elementary discrete group with a loxodromic element preserves an axis. For completeness, it cannot fix an interior point, because its discrete subgroup of that compact stabilizer would be finite. If it fixes a boundary point, conjugates of a chosen loxodromic share that point; the discrete common-endpoint property cited above makes them share the other endpoint as well. The whole group then preserves the resulting axis. The alternative in the definition of elementary already gives an invariant axis.

The kernel of restriction to this axis is finite: it is discrete in the compact orthogonal group normal to the axis. The image on the axis is discrete as well. A compact interval of translations together with the compact normal rotation group is a compact subset of the axis stabilizer, meeting \(\Delta\) in finitely many points. The infinite axis image is consequently \(\mathbb Z\) or the infinite dihedral group.

Composing with the original finite kernel gives an exact sequence of actual groups

\[
 1\longrightarrow N\longrightarrow\operatorname{Aut}(Y)
 \longrightarrow\mathbb Z\text{ or }D_\infty\longrightarrow1,
 \qquad |N|<\infty.
 \tag{8}
\]

The argument in [the frozen virtual-cyclicity theorem](quotient-irrational-cone.md#a-two-dimensional-span-gives-actual-virtual-cyclicity) now applies verbatim. Every finite subgroup is conjugate into \(N\), or into the preimages of two representative reflection subgroups. These are finite groups, so there are finitely many actual conjugacy classes. Averaging an ample bundle over each of these finitely many representatives and transporting it by the actual conjugating automorphism gives the asserted fixed-source selector. This proves the theorem.

The family consequence uses the separate generic-conjugacy spreading and deformation argument in [the frozen action note](quotient-irrational-action.md). The representation proof itself supplies actual conjugacy finiteness, not a uniform degree estimate for an arbitrarily prescribed source polarization.

## Exact remaining range

The prior criterion \(\dim K\le3\) placed every finite subgroup inside one finite normal subgroup. The present criterion \(\dim K\le5\) allows a dihedral alternative but still gives actual finite-subgroup conjugacy and invariant selectors. These are different conclusions, and the stronger numerical-triviality statement is not inferred.

A remaining non-elementary case requires a rational ambient subspace \(K\) of dimension at least six and an absolutely irreducible real Lorentz core of dimension at least three whose rational envelope needs at least twice its dimension. In particular source rank must be at least seven. At rank seven the only possible such case has \(W=\mathbb Qc\), equivalently \(\gamma\) proportional to \(c\); if the character envelope is larger, the group is already virtually cyclic.

No full irrational Chern-null face satisfying (1) has been constructed here. The actual irrational minimal-face example in the frozen geometry note has big rational points elsewhere in its full Chern-null face and does not furnish a counterexample to these statements.
