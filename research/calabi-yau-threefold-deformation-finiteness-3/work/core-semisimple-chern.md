# Arithmetic compactness and homogeneous core selection

Date: 2026-11-01. Status: new deductions from the actual core cone, the retained arithmetic Chern-orbit theorem, and the cited ordinary group-theoretic inputs; awaiting independent review. This note closes every higher-rank core whose connected cubic symmetries act transitively on its ample cubic-one level, and excludes the simple Euclidean Jordan determinant sector. It does not produce a universal ample degree.

## Result

Let \(\pi:X\to Z\) be an accessible canonical core, let \(\Lambda\) be its actual Cartier numerical lattice, and put

\[
V=\Lambda\otimes_{\mathbf Z}\mathbf Q,
\qquad P(D)=D^3,
\qquad C=\operatorname{Amp}(Z),
\qquad c(D)=c_2(X)\pi^*D.
\tag{1}
\]

The retained [core cubic theorem](core-cubic-rank.md) says that \(C\) is a full connected component of \(\{P>0\}\), that \(\overline C\) is pointed, and that its boundary contains no nonzero rational point. Define the connected algebraic cubic stabilizer

\[
G=\operatorname{Stab}_{\operatorname{GL}(V)}(P)^\circ.
\tag{2}
\]

Here the superscript denotes the algebraic identity component. This group is defined over \(\mathbf Q\).

**Theorem 1.** The group \(G\) is reductive and has \(\mathbf Q\)-rank zero. Its arithmetic subgroup preserving \(\Lambda\) is cocompact in \(G(\mathbf R)\).

**Theorem 2.** Suppose \(G(\mathbf R)^\circ\) acts transitively on

\[
M=\{A\in C:P(A)=1\}.
\tag{3}
\]

Then \(\rho(Z)=1\) or \(c=0\). Consequently, if \(\rho(Z)>1\), then \(Z\simeq Z_7\), its smooth crepant source is \(X_7\), and the existing selector gives \(\eta(X_7)\le294\).

The conclusion also holds under the weaker explicit hypothesis \(M=G(\mathbf R)^\circ K\) for a compact subset \(K\subset M\).

**Theorem 3.** Let \(S\subset G\) be a connected semisimple \(\mathbf Q\)-subgroup such that \(S(\mathbf R)^\circ\) has no compact factors. Then

\[
c\in(V_{\mathbf R}^*)^{S(\mathbf R)^\circ}.
\tag{4}
\]

In particular, if this invariant space is zero, then \(c=0\).

**Corollary 4.** The core cubic cannot be real-linearly equivalent, up to a nonzero scalar, to the determinant on any of

\[
\operatorname{Herm}_3(\mathbf R),\qquad
\operatorname{Herm}_3(\mathbf C),\qquad
\operatorname{Herm}_3(\mathbf H),\qquad
\operatorname{Herm}_3(\mathbf O).
\tag{5}
\]

No rationality of the matrix coordinates is required. The substantive remaining dimensions covered by this theorem are six and nine; the quaternionic and octonionic dimensions are also excluded by the separate rank bound. The proof here treats all four simultaneously.

Together with [arithmetic norm symmetry](core-norm-chern.md), this leaves only Picard number one and the already classified rank-three Klein core among the standard Euclidean Jordan cubic forms described below. Symmetry of the cone alone is a weaker condition and is not covered by that conclusion.

## Rational escape under a unipotent

Let

\[
\Gamma\subset\operatorname{GL}(\Lambda)
\]

preserve both \(P\) and \(C\). Then \(\Gamma\) has no nonidentity unipotent element.

Indeed, suppose \(g=I+N\in\Gamma\) is unipotent and \(N\ne0\). Choose an ample lattice class \(A\) outside the proper rational subspace on which the highest nonzero power of \(N\) vanishes. Let \(k\ge1\) be maximal with \(N^kA\ne0\). Then

\[
g^nA=\sum_{j=0}^k\binom njN^jA,
\qquad
\frac{g^nA}{n^k}\longrightarrow\frac{N^kA}{k!}=:B.
\tag{6}
\]

Every term on the left belongs to \(C\), and \(B\) is a nonzero rational class. Hence \(B\in\overline C\). Cubic invariance gives

\[
P\!\left(\frac{g^nA}{n^k}\right)
=\frac{P(A)}{n^{3k}}\longrightarrow0.
\tag{7}
\]

Thus \(B\) is a forbidden nonzero rational nef boundary class.

This is an actual ample-class argument: the lattice classes \(g^nA\) are represented by ample Cartier divisors, even if \(g\) has no realization as an automorphism of \(Z\).

## Reductivity and rational rank

First observe that every element of \(G(\mathbf R)^\circ\) preserves \(C\). A path in the group from the identity sends an ample point through \(\{P>0\}\); it stays in the same connected component. Applying the inverse gives equality of the components.

Suppose the unipotent radical \(R_u(G)\) is nontrivial. It is defined over \(\mathbf Q\). Its Lie algebra contains a nonzero rational nilpotent matrix \(T\), and

\[
u(t)=\exp(tT)
\tag{8}
\]

is a polynomial one-parameter subgroup of \(R_u(G)\). In a basis of \(\Lambda\), choose a sufficiently divisible positive integer \(m\) so that all coefficients of both \(\exp(mT)\) and \(\exp(-mT)\) are integral. Such a choice exists because the exponential series is finite and has rational coefficients. Consequently \(u(m)\) is a nonidentity unipotent element of \(\operatorname{GL}(\Lambda)\). It preserves \(P\) and \(C\), contradicting (6)–(7). Thus \(R_u(G)=1\), proving reductivity.

Suppose next that \(G\) contains a nontrivial rational cocharacter \(\lambda:\mathbf G_m\to G\). Its representation on \(V\) has a rational weight decomposition

\[
V=\bigoplus_wV_w,
\qquad \lambda(t)v=t^wv\quad(v\in V_w).
\tag{9}
\]

Faithfulness makes some weight nonzero. Replacing \(\lambda\) by its inverse if necessary, its largest weight \(w_0\) is positive. Choose rational \(A\in C\) whose \(V_{w_0}\)-component \(A_{w_0}\) is nonzero. For every \(t>0\), the point \(\lambda(t)A\) belongs to \(C\), since \(\lambda(t)\) belongs to the real identity component. Therefore

\[
t^{-w_0}\lambda(t)A\longrightarrow A_{w_0}\in\overline C,
\qquad
P\bigl(t^{-w_0}\lambda(t)A\bigr)
=t^{-3w_0}P(A)\longrightarrow0.
\tag{10}
\]

The limit is again nonzero and rational, a contradiction. There is no nontrivial rational cocharacter, so the reductive group \(G\) has \(\mathbf Q\)-rank zero.

The matrices \(\lambda(t)\) need not preserve \(\Lambda\). The limit in (10) uses a rational leading weight component and a real path of ample classes; it does not assert that all points along the path are integral. Likewise, the conclusion does not imply that \(G(\mathbf R)\) is compact: rationally anisotropic groups can have noncompact real forms.

## Compact arithmetic quotient

The exact ordinary input is [Borel–Harish-Chandra, *Arithmetic subgroups of algebraic groups*, Lemma 11.4 and Theorem 11.6, printed pp. 525–526](https://www.mathi.uni-heidelberg.de/~wienhard/retreat10/references/borel_harishchandra_2.pdf#page=42). For a connected reductive \(\mathbf Q\)-group, absence of rational split subtori is equivalent to triviality of its rational character group together with semisimplicity of every rational element. Under these equivalent conditions the quotient of real points by integer points is compact.

Choose a basis of the actual Cartier lattice and put

\[
\Gamma=G(\mathbf Q)\cap\operatorname{GL}(\Lambda),
\qquad H=G(\mathbf R)^\circ,
\qquad \Gamma_H=\Gamma\cap H.
\tag{11}
\]

The preceding section meets the cited criterion, so \(G(\mathbf R)/\Gamma\) is compact. This proves the final assertion of Theorem 1. Since a real algebraic group has finitely many connected components, \(H/\Gamma_H\) is compact as well. One can see this directly from the component map: \(H\Gamma\) is a union of connected components and hence is open and closed; its image in the compact quotient is closed and is naturally \(H/\Gamma_H\).

The group \(\Gamma_H\) preserves the ample component. The [finite arithmetic Chern-orbit proposition](core-norm-chern.md#finite-arithmetic-chern-orbit) gives a subgroup \(\Gamma_0\subset\Gamma_H\) of finite index fixing \(c\). Thus both \(H/\Gamma_0\) and \(\Gamma_0\backslash H\) are compact, the latter by inversion. Equivalently, there is a compact subset \(F\subset H\) such that

\[
H=\Gamma_0F.
\tag{12}
\]

These statements require no rational polyhedral fundamental cone and no uniform bound on the size of \(F\) as the core varies.

## Selection on a homogeneous cubic level

Assume the transitivity hypothesis of Theorem 2 and choose \(A_0\in M\). Every \(A\in M\) can be written as \(A=hA_0\) for \(h\in H\). Write \(h=\gamma f\) using (12). Since \(\gamma\) fixes \(c\),

\[
c(A)=c(\gamma fA_0)=c(fA_0)
\le\max_{f\in F}c(fA_0)<\infty.
\tag{13}
\]

The bound is allowed to depend on this one core. If instead \(M=HK\) for a compact \(K\subset M\), the same proof bounds \(c\) on \(M\) by \(\max_{F\times K}c(fA)\).

Suppose \(\rho(Z)>1\) and \(c\ne0\). The retained [boundary-ratio proposition](core-chern-cone.md#boundary-and-covering-obstruction) gives ample classes \(A_j\) with

\[
\frac{P(A_j)}{c(A_j)^3}\longrightarrow0.
\tag{14}
\]

For clarity, its mechanism is a line \(A+\mathbf Rv\) with \(0\ne v\in\ker c\). Pointedness forces a finite endpoint \(B\in\partial C\), where \(c(B)=c(A)>0\) and \(P(B)=0\). Approaching \(B\) from the ample side gives (14).

Normalize \(\widehat A_j=A_j/P(A_j)^{1/3}\). Then \(\widehat A_j\in M\) but

\[
c(\widehat A_j)
=\frac{c(A_j)}{P(A_j)^{1/3}}
\longrightarrow+\infty,
\tag{15}
\]

contradicting (13). Thus \(c=0\) whenever \(\rho(Z)>1\). The inherited zero-functional core classification identifies \(Z_7\) and its unique smooth crepant source \(X_7\); the existing theta descent supplies \(\eta(X_7)\le294\). This proves Theorem 2.

In particular, the global homogeneous criterion needs neither a classification of homogeneous cubics nor irreducibility of the symmetry representation. It also does not need Borel density, which gives a separate useful criterion next.

## Linear homogeneity for an integral cubic

**Corollary.** If \(P\) is geometrically integral, linear homogeneity of \(C\) implies the transitivity hypothesis of Theorem 2. In particular, no higher-rank geometrically integral core cubic has a linearly homogeneous ample cone.

**Proof.** Every real linear automorphism \(g\) of \(C\) preserves its boundary. A smooth real boundary patch is Zariski dense in the irreducible hypersurface \(\{P=0\}\), so the cubic \(P\circ g\) is a nonzero scalar multiple of \(P\). Evaluating at an ample point makes that scalar positive. If \(A,B\in M\) and \(gA=B\), the scalar is exactly one. Thus linear homogeneity of \(C\) makes the full real cubic stabilizer act transitively on \(M\). The stabilizer has finitely many connected components and \(M\) is connected, so its real identity component is transitive as well: its orbits have full dimension and are open. This is precisely Theorem 2's hypothesis.

If the rank exceeds one, Theorem 2 identifies the core with \(Z_7\). Its cubic is geometrically reducible. Indeed, pullback to the Klein abelian threefold identifies its three-dimensional real divisor space with the invariant Hermitian forms. The order-seven action has three distinct characters on the holomorphic tangent space, so these forms are diagonal in an eigenbasis; their top intersection is proportional to the product of the three diagonal entries. Finite quotient pullback only changes the proportionality factor. This contradicts geometric integrality. ∎

This corollary retains the reducible \(LQ\) exception discussed below: if only \(Q=0\) occurs on the ample boundary, a linear cone symmetry need not preserve the extra factor \(L\), so cone homogeneity need not imply cubic-one homogeneity.

## From arithmetic symmetry to continuous invariance

Let \(S\) satisfy Theorem 3 and set

\[
H=S(\mathbf R)^\circ,
\qquad
\Gamma_S=S(\mathbf Q)\cap\operatorname{GL}(\Lambda)\cap H.
\tag{16}
\]

The ordinary arithmetic input is [Borel–Harish-Chandra, *Arithmetic subgroups of algebraic groups*, Theorem 7.8, printed p. 519](https://www.mathi.uni-heidelberg.de/~wienhard/retreat10/references/borel_harishchandra_2.pdf#page=36): the integer points of a semisimple group defined over \(\mathbf Q\) have finite covolume in its real points. A basis of the actual lattice \(\Lambda\) applies the theorem directly. Intersecting with the real identity component gives a lattice \(\Gamma_S\subset H\), since a real algebraic group has finitely many connected components.

Every element of \(\Gamma_S\) preserves the cubic, the Cartier lattice, and the ample component. The [finite arithmetic Chern-orbit proposition](core-norm-chern.md#finite-arithmetic-chern-orbit) therefore supplies a subgroup \(\Gamma_0\subset\Gamma_S\) of finite index with

\[
c\circ\gamma=c\qquad(\gamma\in\Gamma_0).
\tag{17}
\]

Recall why this is geometric information. For every ample Cartier \(A\), vanishing, Riemann–Roch and Fujita's section inequality give

\[
0\le c(A)\le10P(A)+36.
\tag{18}
\]

Evaluating \(c\circ\gamma\) on a fixed basis of ample lattice classes yields only finitely many integer tuples. Neither (17) nor (18) assumes that the numerical symmetries lift to automorphisms.

The subgroup \(\Gamma_0\) remains a lattice in \(H\). Borel density says that it is Zariski dense when \(H\) is connected semisimple with no compact factors. An original proof is [Borel, *Density properties for certain subgroups of semi-simple groups without compact components*, Annals of Mathematics 72 (1960), pp. 179–188](https://doi.org/10.2307/1970150); [Furstenberg, *A note on Borel's density theorem*, pp. 209–212](https://doi.org/10.1090/S0002-9939-1976-0422497-X) gives a later proof in terms of finite-dimensional invariant subspaces.

The equations \(c\circ g=c\) define a Zariski-closed subgroup. Invariance under \(\Gamma_0\) and density thus imply \(c\circ h=c\) for every \(h\in H\). In particular, a zero invariant-covector space forces \(c=0\). This proves Theorem 3.

## The simple Jordan determinant

The ordinary real group input is the norm-stabilizer description in [Ferrara–Günaydin, *Orbits and Attractors for N = 2 Maxwell–Einstein Supergravity Theories in Five Dimensions*, equations (2-19), (3-4), and Table 3](https://arxiv.org/pdf/hep-th/0606108#page=7). The reduced structure group is the full linear invariance group of the cubic norm. Its connected real group, up to finite central kernels, is as follows.

| Cubic vector space | Real dimension | Connected determinant stabilizer |
| --- | ---: | --- |
| \(\operatorname{Herm}_3(\mathbf R)\) | 6 | \(\operatorname{SL}_3(\mathbf R)\) |
| \(\operatorname{Herm}_3(\mathbf C)\) | 9 | \(\operatorname{SL}_3(\mathbf C)\), as a real group |
| \(\operatorname{Herm}_3(\mathbf H)\) | 15 | \(\operatorname{SU}^*(6)\) |
| \(\operatorname{Herm}_3(\mathbf O)\) | 27 | \(E_{6(-26)}\) |

All four Lie groups are noncompact and simple. Finite central kernels do not affect semisimplicity, the absence of compact factors, or the density argument.

Here is a direct check that they have no invariant covector in the displayed representation. For \(a,b>0\), put

\[
D(a,b)=\operatorname{diag}\bigl(a,b,(ab)^{-1}\bigr).
\tag{19}
\]

The congruence transformation \(M\mapsto DMD\) preserves the cubic determinant and lies in its real identity component. For the octonionic case this follows just as directly from the cubic norm formula; all entries of \(D\) are real. On the three diagonal coordinates and the three off-diagonal entry spaces, its weights are respectively

\[
a^2,\quad b^2,\quad (ab)^{-2},
\qquad ab,\quad a^{-1},\quad b^{-1}.
\tag{20}
\]

Each off-diagonal character is repeated \(\dim_{\mathbf R}\mathbf A\) times for \(\mathbf A=\mathbf R,\mathbf C,\mathbf H,\mathbf O\). Every character is nontrivial. Hence the common fixed space of this torus on the dual vector space is zero, and so is the invariant-covector space of the full determinant stabilizer.

Now assume the actual rational cubic \(P\) is real-linearly equivalent to a nonzero scalar multiple of one of these determinants. Conjugation by this real equivalence identifies the real scalar extension of the group (2) with the corresponding algebraic determinant stabilizer. Consequently \(G\) is semisimple over \(\mathbf Q\), its real identity component has no compact factors, and its dual representation has no invariant covector. These properties can be checked after extending scalars to \(\mathbf R\); the conjugating matrix need not be rational.

Theorem 3 gives \(c=0\). The inherited [zero-functional core classification](core-chern-cone.md#zero-functional-sector) allows only Picard number one or the rank-three Klein core \(Z_7\). None of the dimensions in the table is possible, proving Corollary 4.

There is no need to identify the actual ample component with a positive-definite matrix cone. Connected determinant symmetries preserve whichever full positive component is the ample cone. There is also no need to put a rational Jordan multiplication on \(V\), to compare its order with \(\Lambda\), or to lift its arithmetic symmetries to geometric automorphisms: the full rational cubic stabilizer supplies the required group and the actual Cartier lattice supplies its arithmetic subgroup.

## The Euclidean Jordan cubic sector

For completeness, consider the standard cubic list recorded in the same source, equations (2-15)–(2-19): the scalar cubic \(x^3\), the product \(aQ(x)\) with an independent scalar variable and a Lorentz quadratic form, the product \(abc\), and the four simple determinant cubics in (5). Real linear equivalence to this list is an additional hypothesis on the actual core cubic.

The simple determinant cases are excluded by Corollary 4. A product with a distinct linear and geometrically irreducible quadratic factor has a rational linear factor and a rational quadratic factor, after rescaling: their different degrees make the two factors Galois-invariant. In the independent-variable Jordan product, the quadratic factor has a nonzero kernel. The [reducible-cubic argument](core-cubic-rank.md#reducible-cubic) excludes precisely this possibility on a core. Repeated-factor cases are also excluded there in rank greater than one.

For a cubic real-linearly equivalent to \(abc\), its three geometric linear factors are independent. If it is reducible over \(\mathbf Q\), one rational linear factor leaves a quadratic factor of rank two on the three-dimensional space; the same kernel argument excludes it. Otherwise it is the totally real cubic field-norm case, and [the arithmetic norm theorem](core-norm-chern.md#vanishing-and-classification) forces \(c=0\). The retained classification then identifies \(Z\) with \(Z_7\), with the existing selector \(\eta(X_7)\le294\).

Thus within this explicit Euclidean Jordan cubic sector the only possibilities are

\[
\boxed{\rho(Z)=1\quad\text{or}\quad Z\simeq Z_7.}
\tag{21}
\]

Theorem 2 already covers every core with a homogeneous cubic-one ample level, without assuming this Jordan list. Neither theorem is a classification of all core cubics or all homogeneous cones. For example, a cubic \(LQ\) with \(Q\) nondegenerate on the whole divisor space can have a Lorentz ample cone, while the extra factor \(L\) reduces its cubic symmetry group. Its cone can be homogeneous even though the cubic-one level is not. Semistability alone likewise does not give the transitivity of Theorem 2 or the zero invariant space of Theorem 3. The general ample-degree problem, including the Picard-one branch, remains open.
