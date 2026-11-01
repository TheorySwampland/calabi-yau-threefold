# Arithmetic norm symmetry forces the Chern functional to vanish

Date: 2026-11-01. Status: new deductions from the retained core results and ordinary published inputs; awaiting independent review. The classification of the resulting Chern-null sector is inherited. No universal ample-degree bound is claimed.

## Result

Let \(\pi:X\to Z\) be an accessible canonical core, with Cartier numerical lattice \(\Lambda\subset N^1(Z)_{\mathbf R}\), cubic \(P(A)=A^3\), and intrinsic Chern functional

\[
c_Z(A)=c_2(X)\cdot\pi^*A.
\]

Suppose \(\rho(Z)=3\) and, under a rational linear identification \(N^1(Z)_{\mathbf Q}\simeq K\) with a totally real cubic field,

\[
P(x)=\kappa N_{K/\mathbf Q}(x),\qquad \kappa\in\mathbf Q_{>0},
\]

with the ample cone corresponding to the positive embedding orthant. Then

\[
\boxed{c_Z=0.}
\tag{1}
\]

Consequently the retained Chern-null core classification makes \(Z\) the Klein quotient \(Z_7\), its smooth crepant source is \(X_7\), and the already constructed Cartier selector gives \(\eta(X_7)\le294\).

In particular, this resolves the full rank-three geometric norm case of [core-cubic-rank.md](core-cubic-rank.md). The units used below need not be automorphisms of \(Z\). A more general result is that the intrinsic Chern functional has finite orbit under every lattice group preserving the cubic and the ample cone.

## Ample section bound

For any ample Cartier line bundle \(A\) on \(Z\), \(\pi^*A\) is nef and big on the smooth \(X\). Kawamata–Viehweg vanishing, \(K_X\simeq\mathcal O_X\), and Riemann–Roch give

\[
h^0(Z,A)=h^0(X,\pi^*A)
=\frac{A^3}{6}+\frac{c_Z(A)}{12}.
\tag{2}
\]

The section-space equality follows from \(\pi_*\mathcal O_X=\mathcal O_Z\). The intrinsic nature, integrality on \(\Lambda\), and nef nonnegativity of \(c_Z\) are retained from [core-chern-cone.md](core-chern-cone.md).

The exact additional input is [Fujita, *On polarized varieties of small \(\Delta\)-genera*, Tohoku Mathematical Journal 34 (1982), Corollary (2.12), printed p. 323](https://www.jstage.jst.go.jp/article/tmj1949/34/3/34_3_319/_pdf), [DOI](https://doi.org/10.2748/tmj/1178229197). Definitions (1.1) and (1.4), p. 320, use an ample line bundle, without requiring very ampleness or basepoint-freeness, and define \(\Delta(Z,A)=3+A^3-h^0(Z,A)\). Nonnegativity gives

\[
h^0(Z,A)\le A^3+3.
\]

Together with (2), this proves the uniform numerical inequality

\[
\boxed{0\le c_Z(A)\le10A^3+36}
\qquad(A\text{ ample Cartier}).
\tag{3}
\]

There is no index issue in applying this statement: every class considered below lies in the actual Cartier image \(\Lambda\), not merely in its rational saturation.

## Finite arithmetic Chern orbit

**Proposition 1.** Let \(\Gamma\subset\operatorname{GL}(\Lambda)\) preserve both \(P\) and \(\operatorname{Amp}(Z)\). Then the orbit

\[
\{c_Z\circ g:g\in\Gamma\}
\]

is finite. In particular a subgroup of finite index in \(\Gamma\) fixes \(c_Z\).

**Proof.** Choose \(r=\rho(Z)\) linearly independent ample Cartier classes \(A_1,\ldots,A_r\). Such classes exist because the ample cone is a nonempty rational open cone. For every \(g\in\Gamma\), the class \(gA_j\) is represented by a Cartier line bundle and is ample: ampleness depends only on its numerical class. Hence

\[
c_Z(gA_j)\in
\{0,1,\ldots,10P(A_j)+36\}
\tag{4}
\]

by (3) and cubic invariance. There are only finitely many possible tuples of these integer values. Evaluations on the independent \(A_j\) determine a linear functional, so the orbit is finite. The stabilizer therefore has finite index. ∎

This proposition does not lift \(g\) to an automorphism, preserve a chosen section ring, or identify the line bundles associated with different classes. It uses their actual existence and ampleness separately on the same variety.

## Unit action on the Cartier lattice

Under the field identification, \(\Lambda\) is a full \(\mathbf Z\)-lattice in \(K\). It need not be an ideal or an order. Choose a positive integer \(m\) with

\[
m\mathcal O_K\subset\Lambda\subset m^{-1}\mathcal O_K.
\tag{5}
\]

Consider the totally positive congruence units

\[
U_m^+=\{u\in\mathcal O_K^\times:
\sigma_j(u)>0\ (j=1,2,3),\quad
u\equiv1\pmod{m^2\mathcal O_K}\}.
\tag{6}
\]

Dirichlet's unit theorem gives rank two, and the sign and congruence conditions have finite index. One original primary statement is [Dirichlet, *Zur Theorie der complexen Einheiten*, 1846, reprinted in Werke I, p. 642](https://www.e-rara.ch/download/pdf/5688075.pdf#page=5). In particular \(U_m^+\) is infinite. Total positivity makes its units have norm one.

For \(u\in U_m^+\),

\[
(u-1)\Lambda\subset m\mathcal O_K\subset\Lambda.
\]

The inverse unit satisfies the same congruence, so \(u\Lambda=\Lambda\). Multiplication by \(u\) preserves the cubic norm and the positive orthant, hence gives an element of the group in Proposition 1. Every resulting ample lattice class is therefore an actual ample Cartier class on \(Z\), whether or not multiplication by \(u\) has any geometric realization.

## Vanishing and classification

**Theorem 2.** In the full rank-three norm setting above, \(c_Z=0\).

**Proof.** Proposition 1 gives a subgroup of finite index in \(U_m^+\) fixing \(c_Z\). It contains a unit \(u\ne1\), since \(U_m^+\) has rank two.

The trace pairing is nondegenerate, so the rational functional \(c_Z:K\to\mathbf Q\) has the unique form

\[
c_Z(x)=\operatorname{Tr}_{K/\mathbf Q}(\beta x),
\qquad\beta\in K.
\]

Invariance under \(u\) yields

\[
\operatorname{Tr}_{K/\mathbf Q}\bigl(\beta(u-1)x\bigr)=0
\quad\text{for all }x\in K.
\]

Thus \(\beta(u-1)=0\). Since \(K\) is a field and \(u\ne1\), \(\beta=0\), proving (1). ∎

Equivalently, if \(c_Z\ne0\), its expression in the three real embeddings has strictly positive coefficients: nef nonnegativity gives nonnegative coefficients, and the trace element's nonzero conjugates cannot vanish individually. Powers of a nontrivial totally positive unit would then make \(c_Z(u^nA)\) unbounded for an ample \(A\), although \(P(u^nA)=P(A)\). Inequality (3) excludes precisely that behavior.

The classification consequence uses [the retained zero-functional core proposition](core-chern-cone.md#zero-functional-sector), ultimately Oguiso–Sakurai's classification of actual birational \(c_2\)-contractions and the inherited bounded rational-null sector. The only higher-rank core in that list is \(Z_7\), and its crepant resolution is unique. The value \(294\) is the already recorded theta descent bound; neither the classification nor that construction is being claimed anew.

## Arithmetic cone covering

**Corollary 3.** Suppose a subgroup \(\Gamma\subset\operatorname{GL}(\Lambda)\) preserves \(P\) and the ample cone, and finitely many rational polyhedral cones in the nef cone have \(\Gamma\)-translates covering the ample cone. Then

\[
\rho(Z)=1\quad\text{or}\quad c_Z=0.
\tag{7}
\]

**Proof.** Pass to the finite-index stabilizer \(\Gamma_0\) of \(c_Z\) from Proposition 1. Finitely many coset representatives convert the given cover into another finite rational polyhedral cover under \(\Gamma_0\). If \(\rho(Z)>1\) and \(c_Z\ne0\), the retained boundary argument gives

\[
\inf_{A\in\operatorname{Amp}(Z)}\frac{A^3}{c_Z(A)^3}=0.
\]

Every nonzero rational generator of a covering cone is ample. Its \(c_Z=1\) slice is therefore compact with strictly positive cubic minimum. A finite list of cones gives a common positive lower bound for the ratio, and \(\Gamma_0\) preserves that ratio. This contradicts the infimum. ∎

Thus the earlier cone-cover criterion may use arithmetic cubic symmetries without assuming they lift to geometric automorphisms. Existence of such a covering for arbitrary remaining core cubics is not established.

## Scope

The full rank-three norm case is now in the classified Chern-null sector without a cone conjecture. The argument does not apply to a binary cubic realized by restricting a field norm to a two-dimensional rational subspace: that subspace and its lattice need not be preserved by an infinite unit subgroup. It also does not settle the rational linear-times-quadratic sector or the geometrically integral cubic sector from [core-cubic-rank.md](core-cubic-rank.md). The universal ample Cartier degree problem remains open, including at Picard number one.
