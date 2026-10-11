# Real lift of the toric supported subspace

Research date: 2026-10-12. This note supplies a real structure for the supported degree-two image occurring in [localization-rank-obstruction.md](localization-rank-obstruction.md). The argument uses the ordinary mixed Hodge structure on nearby-cycle cohomology with supports and an explicit unfiltered logarithmic comparison. It does not assume a general compact-support logarithmic Hodge-to-de Rham theorem for an open log scheme. The real-lift statement below is a deduction here.

## Statement

Let \(\mathcal X\to\Delta\) be a projective semistable degeneration with smooth total space, reduced simple normal crossing threefold central fibre \(X\), and strict projective Calabi–Yau smooth fibre. Write

\[
E=\left.\Omega^1_{\mathcal X/\Delta}(\log X)\right|_X,
\qquad F_p=\bigwedge^pE.
\]

Let \(Z\) be a union of components which, with their entire double-locus boundaries, are smooth projective toric pairs. Let \(P\) be the union of the remaining components, and put

\[
I=\mathcal I_{P/X},\qquad U=X\setminus P,
\qquad j:U\hookrightarrow X.
\]

The logarithmic Hodge comparison canonically identifies

\[
H^1(X,E)=H^2_{
\mathrm{lim}}(X_t,\mathbb C),
\tag{1}
\]

because the limiting degree-two Hodge structure is pure of type \((1,1)\), as verified below. Consider

\[
W=\operatorname{im}\bigl(H^1(X,I\otimes E)
\longrightarrow H^1(X,E)\bigr).
\tag{2}
\]

**Proposition.** The subspace \(W\) is the complexification of a rational subspace of \(H^2_{\mathrm{lim}}(X_t,\mathbb Q)\). More precisely,

\[
\boxed{
W=\operatorname{im}\left(
\mathbb H^2(X,j_!j^*R\psi\mathbb Q)\longrightarrow
H^2_{\mathrm{lim}}(X_t,\mathbb Q)
\right)\otimes_{\mathbb Q}\mathbb C.
}
\tag{3}
\]

The logarithmic classes in the supported group map compatibly with products to the smooth-fibre de Rham cohomology ring. In particular, a subspace of \(H^1(X,I\otimes E)\) whose logarithmic cup product with itself vanishes maps to a cup-zero subspace in \(H^2(X_t,\mathbb C)\). To apply the real Hodge index theorem to a chosen smaller subspace, that smaller subspace must also be defined over the rational or real structure constructed below; reality of \(W\) alone does not make every complex subspace of \(W\) real.

## Degree-two limiting structure

Let \(\kappa\) be the class of a relative polarization. On a smooth strict Calabi–Yau threefold, \(H^2\) has only type \((1,1)\), and

\[
Q_\kappa(a,b)=\int_{X_t}a\smile b\smile\kappa
\]

has signature \((1,b_2-1)\). Monodromy fixes \(\kappa\) and acts integrally on the negative-definite primitive lattice. The integral isometry group of that lattice is finite, so the action on \(H^2\) has finite order. Semistable monodromy is unipotent; hence it is the identity on \(H^2\).

Its logarithm is zero, so the monodromy weight filtration in degree two is concentrated in weight two. Moreover \(F^2=0\) and \(F^1=H^2\), since these dimensions are unchanged in the limiting Hodge filtration. This proves purity of type \((1,1)\), and hence (1). The ordinary nearby-cycle mixed Hodge structure and its compatibility with restriction and support maps are the standard ones; see [Dimca–Saito, §1.4 and §2.2](https://arxiv.org/html/math/0308078v4), and the functorial formalism described in [Saito, *Extension of mixed Hodge modules*, introduction](https://www.numdam.org/article/CM_1990__74_2_209_0.pdf).

## Unfiltered support comparison

Let \(A^\bullet=\bigwedge^\bullet E\) with the relative logarithmic de Rham differential. The ideal \(I\) is stable under this differential, so \(I A^\bullet\) is a subcomplex. There is a natural unfiltered quasi-isomorphism

\[
\boxed{I A^\bullet\simeq j_!j^*R\psi\mathbb C.}
\tag{4}
\]

Here the nearby-cycle comparison is the usual semistable logarithmic de Rham comparison. To check its support extension, it suffices to prove that \(I A^\bullet\) is acyclic at every point of \(P\). This can be done directly, without asserting a comparison of Hodge filtrations on \(P\).

At such a point, choose a local semistable equation

\[
x_1\cdots x_r=t,
\]

and partition the branches through the point into nonempty \(J_P\) and its complement \(J_Z\). On the central fibre,

\[
I=\left(\prod_{i\in J_P}x_i\right),\qquad
\sum_{i=1}^r d\log x_i=0.
\tag{5}
\]

If \(J_Z\) is empty, \(I=0\). Otherwise expand a local section in monomials modulo \(x_1\cdots x_r\). Every surviving monomial \(x^m\) in \(I\) has

\[
m_i\ge1\quad(i\in J_P),\qquad
m_j=0\quad\text{for at least one }j\in J_Z.
\]

After contracting the ordinary smooth-coordinate directions, its logarithmic differential is the Koszul differential given by exterior multiplication by

\[
\overline m=\sum_i m_i\,d\log x_i
\quad\text{in}\quad
\mathbb C^r/\mathbb C(1,\ldots,1).
\]

Fix \(i\in J_P\) and choose a zero-exponent \(j\in J_Z\) for that monomial. Contraction by the functional \((e_i-e_j)/m_i\) is a contracting homotopy, since its pairing with \(\overline m\) is one. These contractions preserve convergent power series: the denominators are positive integers and the choices can be made separately on the finitely many groups determined by the first zero-exponent index. Thus the stalk complex is acyclic.

The adjunction map \(j_!j^*(I A^\bullet)\to I A^\bullet\) is therefore a quasi-isomorphism. On \(U\), \(I A^\bullet=A^\bullet\), so the ordinary logarithmic comparison proves (4). Its map to \(A^\bullet\) is the natural support-to-global map. The local comparison is multiplicative, as is the inclusion of this ideal complex in the logarithmic de Rham algebra.

## Toric nearby-cycle stratum

Fix a phase of the base log point, and write

\[
\pi:Y\longrightarrow X
\]

for the corresponding Kato–Nakayama fibre and its projection. Its cohomology is the nearby cohomology. Let \(S\) be a connected closed intersection stratum contained in a toric component \(V\subset Z\).

In semistable coordinates, fixing the base phase determines the normal angle of \(V\) from the boundary angles on \(V\). Consequently \(\pi^{-1}(V)\) is the oriented real blowup of the pair \((V,B_V)\). This identification is compatible with its boundary faces. For a projective toric pair, the oriented real blowup is its moment polytope times the compact character torus; see [Argüz, Proposition 1.4 and Example 1.6](https://arxiv.org/html/1610.07195v4). Therefore

\[
\pi^{-1}(S)\simeq\Delta_S\times(S^1)^3,
\tag{6}
\]

where \(\Delta_S\) is the corresponding moment-polytope face. If \(S^\circ\) is the open toric orbit, then \(\pi^{-1}(S^\circ)\) corresponds to \(\operatorname{relint}(\Delta_S)\times(S^1)^3\). Its inclusion in \(\pi^{-1}(S)\) is a homotopy equivalence.

Restriction to \(S^\circ\) is also a morphism on nearby-cycle mixed Hodge structures. If \(d=\dim S\), the ordinary Leray spectral sequence over \(S^\circ\simeq(\mathbb C^*)^d\) has terms

\[
H^a\left(S^\circ,R^b\pi_*\mathbb Q\right),
\qquad
R^b\pi_*\mathbb Q=
\bigwedge^b\mathbb Q(-1)^{3-d}.
\tag{7}
\]

The ghost system is constant because the semistable branches are globally labelled on the stratum. Its Tate structure and the nearby-cycle Leray formalism are described in [Ambrosi–Manzaroli, §6.3](https://arxiv.org/html/2211.12134v1#S6.SS3). Each term in (7) is pure of type \((a+b,a+b)\). Its higher differentials change total degree, hence weight, and vanish. For a fixed total degree all the remaining pieces have the same pure Tate type. By (6), it follows that

\[
\boxed{
H^b(\pi^{-1}(S),\mathbb Q)
\text{ is pure of type }(b,b),\qquad
H^b(\pi^{-1}(S),\mathbb Q)
=\bigwedge^b H^1(\pi^{-1}(S),\mathbb Q).
}
\tag{8}
\]

The normalization of logarithmic character forms by \(2\pi i\) gives the period identification

\[
H^0(S,E|_S)\simeq
H^1(\pi^{-1}(S),\mathbb Q)\otimes\mathbb C.
\tag{9}
\]

For inclusions of toric strata these identifications commute with restriction. Thus the complex local system \(L\) in logarithmic localization has a rational, in fact integral, period lattice. This conclusion uses the actual semistable toric geometry, rather than an arbitrary choice of real bases for a complex local system.

## Relative normalization and weight zero

Resolve both \(X\) and \(P\) by their alternating component-intersection complexes. The kernel of restriction retains exactly the connected strata with at least one component vertex in \(Z\). All retained strata are toric. For nearby cycles this gives a relative Čech spectral sequence

\[
{}^{\psi}E_1^{a,b}=
\bigoplus_{\substack{|J|=a+1\\J\cap Z\ne\varnothing}}
\mathbb H^b(S_J,i_{S_J}^*R\psi\mathbb Q)
\Longrightarrow
\mathbb H^{a+b}(X,j_!j^*R\psi\mathbb Q).
\tag{10}
\]

Connected components of an intersection are separate summands. The condition in (10) concerns the vertices of the stratum, including mixed \(P\)–\(Z\) strata. For example, with two components the degree-zero and degree-one terms are the contributions of \(Z\) and \(Z\cap P\), respectively.

This is a spectral sequence of mixed Hodge structures, by the functorial nearby-cycle and support formalism. By (8), its \(b\)-th row is pure of weight \(2b\). Hence it degenerates at its second page: every differential \(d_r\), \(r\ge2\), changes that weight. In particular the bottom row canonically gives

\[
W_0\mathbb H^2(X,j_!j^*R\psi\mathbb Q)
={}^\psi E_2^{2,0}.
\tag{11}
\]

This bottom row is precisely the relative cellular complex of rational constant functions on the retained strata.

On the de Rham side, every \(F_p|_{S_J}\) is trivial and has no higher coherent cohomology. All its global sections are restrictions of closed exterior products of toric logarithmic character forms. Consequently the relative normalization computes \(R\Gamma(X,I A^\bullet)\) by a double complex whose logarithmic de Rham differential is zero. It gives

\[
\mathbb H^2(X,I A^\bullet)=
H^2(X,I)\oplus H^1(X,I\otimes E)
\oplus H^0(X,I\otimes F_2).
\tag{12}
\]

The last summand vanishes because it injects into \(H^0(X,F_2)=0\). Under (4), the first summand in (12) is exactly the complexification of (11): both are induced by the same constant row of the relative normalization, and the local comparison sends the constant function one to the rational constant class one.

The support-to-global map is a morphism of mixed Hodge structures. Its target \(H^2_{\mathrm{lim}}\) is pure of weight two, so it kills (11). Therefore its entire complex image is the image of the middle summand in (12). Naturality of the de Rham comparison identifies this image with (2). This proves (3).

Notice that the argument never identifies a naive Hodge filtration on \(I A^\bullet\) with an unproved compact-support log Hodge filtration. The explicit unfiltered comparison, the rational constant row, and purity of the target are enough.

## Relative cellular identification

Let \(K\) be the dual complex of \(X\), and let \(K_P\) be its full subcomplex on the component vertices in \(P\). Set

\[
\mathcal U_K=K\setminus K_P.
\]

The period spaces \(H^1(\pi^{-1}(S),\mathbb Z)\) on retained strata, with their restriction isomorphisms, define a rank-three integral local system \(\mathscr L_{\mathbb Z}\) on \(\mathcal U_K\). One can construct it on the cover by the portions of open stars of toric vertices: all the restriction maps in one such star identify with the character lattice of that toric component. The overlap identifications are the natural maps through their common stratum. Its restriction, up to the usual deformation retraction, to \(K_Z\) is the period lattice of \(L\).

The cellular complex with compact supports on \(\mathcal U_K\) has one summand for each retained cell and precisely the relative normalization differential. Equivalently, compute it as the relative cellular complex on the finite pair \((K,K_P)\), with the local coefficients extended by zero across \(K_P\). Therefore, compatibly with products,

\[
\boxed{
H^q(X,I\otimes F_p)
\simeq H_c^q\left(\mathcal U_K,
\bigwedge^p\mathscr L_{\mathbb Z}\otimes\mathbb C\right).
}
\tag{13}
\]

If \(K\) is a closed PL three-manifold and \(M\) is the complement of the interior of a regular neighbourhood of \(K_P\), the collar description of that regular neighbourhood identifies the latter group with

\[
H^q\left(M,\partial M;
\bigwedge^p\mathscr L_{\mathbb Z}\otimes\mathbb C\right).
\tag{14}
\]

In (13), the rational structure on the coherent group means the one transported from the period lattice using logarithmic characters divided by \(2\pi i\). The map from its degree-one group to smooth-fibre \(H^2\) is rational after this normalization, by (3) and the weight-two construction below.

## Rational cellular class and product

The weight-two graded piece of (10) is the degree-one cohomology of the relative cellular complex with coefficients in the period lattice (9), with its Tate twist. Its complexification is \(H^1(X,I\otimes E)\). Changing a representative lift in supported nearby cohomology adds a weight-zero class, which maps to zero globally. Thus the map from this rational cellular group to \(H^2_{\mathrm{lim}}\) is well defined and complexifies to the coherent supported map.

The normalization cup product is the alternating cellular cup product combined with exterior product of the logarithmic forms. Its comparison with the nearby-cycle product follows from the multiplicative local logarithmic comparison used in (4). Hence a cup-zero subspace defined over the period lattice maps to a real cup-zero subspace of \(H^2(X_t,\mathbb R)\).

Since \(Q_\kappa\) has positive index one, that real image has dimension at most one. If \(U_{\mathrm{cell}}\) is such a real cellular subspace, exactness of localization gives

\[
\boxed{
\dim U_{\mathrm{cell}}\le
h^0(P,E|_P)+1.
}
\tag{15}
\]

After the controlled subdivision under the hypotheses of [subdivided-interface-bound.md](subdivided-interface-bound.md), [boundary-section-rank.md](boundary-section-rank.md) sharpens (15) to

\[
\boxed{\dim U_{\mathrm{cell}}\le2b_0(P')+1\le c+1.}
\tag{16}
\]

If \(P'\) is connected, the bound is three. The separating-surface application, including the square-knot complement data, is recorded in [separating-surface-charge.md](separating-surface-charge.md). Equations (15)–(16) apply only to subspaces whose actual cellular products vanish and whose real structure is the geometric period structure above. They do not bound all of the twisted degree-two group, and do not prove that a general nonforest toric complement has a large cup-zero subspace.
