# Equivariant selection from the cubic stabilizer

Date: 2026-10-28.

## Status

Every free finite quotient of an algebraically bounded collection of strict CY3s of Picard number at most two is algebraically bounded. More generally, the same conclusion holds whenever the full integral stabilizer of the cup-product cubic and the second-Chern functional is finite for each source topological type. This controls the displacement of a supplied relative polarization and does not require conjugating a group action by an actual automorphism.

In Picard number three with nonzero second-Chern functional, this finite-stabilizer criterion holds unless the cubic has that functional as a factor. In the factorized case, it also holds when the residual binary quadratic form is definite or splits over the rationals. The remaining numerical sectors are an indefinite anisotropic binary quadratic form and a rank-one binary quadratic form. The former includes the Pell model from [finite-cover descent](finite-cover-descent.md); a parabolic model is given below for the latter.

A separate criterion in arbitrary rank uses a real critical point of the cubic on a second-Chern slice. It forces the real stabilizer to be compact, and hence the integral stabilizer to be finite.

These are complete research arguments at the stated scope, awaiting independent review. They do not supply boundedness of all source CY3s or of all smooth models birational to a bounded source.

## Notation

For a member \(Y\) of the [problem class](../input/56-calabi-yau-threefold-deformation-finiteness.md), write

\[
\Lambda=\operatorname{Pic}(Y)/\mathrm{torsion},\qquad
V=\Lambda\otimes\mathbb R,\qquad
F(v)=v^3,\qquad
c(v)=c_2(Y)v.
\]

Let \(B\) be the symmetric trilinear form with \(F(v)=B(v,v,v)\), and put

\[
\Gamma(F,c)=\{g\in\mathrm{GL}(\Lambda):F\circ g=F,\ c\circ g=c\}.
\]

When \(c\) is omitted, only the cubic is fixed. Every actual automorphism acts through \(\Gamma(F,c)\). The converse is not assumed.

For every ample \(h\), the form \(B(h,-,-)\) has signature \((1,\rho(Y)-1)\). In particular, the Hessian of \(F\) is nondegenerate at \(h\).

## Bounded-family criterion

**Theorem 1.** Let \(\mathcal B\) be an algebraically bounded collection of strict CY3s. Suppose \(\Gamma(F_Y,c_Y)\) is finite for each member. Then all free finite quotients of members of \(\mathcal B\) form an algebraically bounded collection.

**Proof.** Use finitely many smooth projective families with smooth connected bases and relative ample line bundles \(J\) covering \(\mathcal B\). Integral parallel transport gives finitely many isomorphism types of the tuples

\[
(\Lambda,F,c,j),\qquad j=c_1(J).
\]

The relative class \(j\) is fixed by monodromy. Finiteness of the full integral stabilizer therefore gives a common finite upper bound

\[
Q=\max B(j,j,\gamma j)
\]

over all the finitely many tuples and their finite stabilizers. Only actual automorphisms are used in the subsequent estimate; enlarging to the full stabilizer provides a harmless upper bound.

By Proposition 2 of [finite-cover descent](finite-cover-descent.md), finite automorphism subgroups have a common order bound \(D\). For a free action of \(G\) on \(Y\), the norm line bundle \(L=\operatorname{Nm}_{Y/(Y/G)}J\) is ample and satisfies

\[
L^3\le\frac{|G|^2\left(\max_{g\in G}J^2g^*J\right)^2}{J^3}
\le D^2Q^2,
\tag{1}
\]

since \(J^3\) is a positive integer. Martinelli–Schreieder–Tasin, Corollary 10, gives boundedness. Smooth projective stratification gives finiteness for the exact deformation relation in the problem. ∎

This theorem uses finiteness of the set of possible matrices, which is stronger than a bound on orders of finite matrix subgroups. Finiteness of arithmetic conjugacy classes alone does not prove its hypothesis.

## Binary cubic

**Lemma 2.** Let \(F\) be a nonzero rational binary cubic whose Hessian is nondegenerate at some real point. Then its exact integral stabilizer is finite. Its order is at most six.

**Proof.** If \(F\) has three distinct roots in \(\mathbb P^1(\mathbb C)\), a projective linear transformation preserving it permutes those roots. A transformation fixing all three roots is projectively the identity. The kernel of the map from the exact real linear stabilizer to the permutation group consists of real scalars \(a\) with \(a^3=1\), and is therefore trivial. Thus the real stabilizer already has order at most six.

If \(F\) has one double root and one simple root, both are rational: their multiplicities distinguish them and are invariant under Galois. In rational coordinates,

\[
F(x,y)=\lambda x^2y,\qquad \lambda\in\mathbb Q^*.
\]

Every stabilizer preserves the two root lines separately and is diagonal in these coordinates, say \((x,y)\mapsto(ax,by)\). Exact preservation and unimodularity give

\[
a^2b=1,\qquad ab=\pm1.
\]

Consequently \(a=\pm1\) and \(b=1\), leaving at most two possibilities. The real algebraic stabilizer here has positive dimension, so algebraic finiteness would be an incorrect substitute for this integral argument.

The only remaining nonzero binary cubic has a triple root and is a scalar multiple of a cube of a linear form. Its Hessian has rank at most one everywhere, contrary to the hypothesis. ∎

**Corollary 3.** Every free finite quotient of a member of an algebraically bounded collection of strict CY3s with \(\rho\le2\) is bounded.

**Proof.** In rank two, the ample Hodge form verifies the hypothesis of Lemma 2. In rank one, the exact cubic stabilizer is trivial. Apply Theorem 1. ∎

The rank-two finiteness of actual automorphism groups is classical: see Oguiso, [arXiv:1206.1649](https://arxiv.org/abs/1206.1649), *Automorphism groups of Calabi–Yau manifolds of Picard number two*. The proof needed here identifies the larger integral cubic stabilizer, so its finiteness is uniform over a bounded family with fixed topological data and relative polarization. It does not assert a universal polarization bound for all rank-two CY3s.

## Ternary cubic

**Theorem 4.** Let \(F\) be a rational ternary cubic whose Hessian is nondegenerate at some real point, and let \(c\ne0\) be a rational linear form. If \(c\) does not divide \(F\), then \(\Gamma(F,c)\) is finite.

**Proof.** Rescale \(c\) to be primitive integral and choose an integral splitting

\[
\Lambda=\Lambda_0\oplus\mathbb Ze,\qquad
\Lambda_0=\ker c,\qquad c(e)=1.
\]

Write \(v\in\Lambda_0\otimes\mathbb R\), \(z=c\), and

\[
F(v,z)=R(v)+zQ(v)+z^2\ell(v)+az^3,
\tag{2}
\]

where \(R\) is a nonzero binary cubic. Every element of \(\Gamma(F,c)\) has the form

\[
(v,z)\longmapsto(Mv+zb,z),
\qquad M\in\mathrm{GL}(\Lambda_0),\quad b\in\Lambda_0.
\tag{3}
\]

First suppose \(R\) is not a pure cube. Lemma 2's root argument, which only excludes the pure-cube case, shows that its integral stabilizer is finite. For each possible \(M\), the coefficient of \(z\) in \(F(Mv+zb,z)=F(v,z)\) gives

\[
dR_{Mv}(b)=Q(v)-Q(Mv).
\tag{4}
\]

The map \(b\mapsto dR(-)(b)\) is injective: a nonzero direction annihilating \(R\) would make the homogeneous binary cubic depend on only one linear coordinate, hence be a pure cube. Thus at most one \(b\) occurs for each \(M\). This proves finiteness in this case.

It remains to treat a pure cube. In rational coordinates and after rescaling \(F\), write

\[
F=x^3+z(Ax^2+Bxy+Cy^2)+z^2(Dx+Ey)+fz^3,
\qquad c=z.
\tag{5}
\]

An infinitesimal stabilizer must have

\[
\delta x=\alpha z,\qquad
\delta y=ux+vy+\beta z,\qquad
\delta z=0.
\]

The coefficients of \(\delta F=0\) are

\[
\begin{aligned}
3\alpha+Bu&=0,&2Cu+Bv&=0,&2Cv&=0,\\
2A\alpha+Eu+B\beta&=0,&B\alpha+Ev+2C\beta&=0,&D\alpha+E\beta&=0.
\end{aligned}
\tag{6}
\]

If \(C\ne0\), these successively give \(v=u=\alpha=\beta=0\). If \(C=0\) and \(B\ne0\), the second, fifth, first and fourth equations give the same conclusion. If \(B=C=0\) and \(E\ne0\), the first, fourth, fifth and sixth equations again give it. Finally, \(B=C=E=0\) would make \(F\) independent of \(y\), so its Hessian would be everywhere degenerate.

Thus the algebraic stabilizer of \((F,c)\) has zero Lie algebra in the pure-cube case. In characteristic zero it is a zero-dimensional algebraic group, hence finite. Its integral subgroup is finite as well. ∎

**Corollary 5.** All free finite quotients of an algebraically bounded collection of strict CY3s with \(\rho=3\), \(c_2\ne0\), and \(c_2\nmid F\) are bounded.

The factorization restriction is consistent with Lazić–Oguiso–Peternell, [arXiv:1310.8151v1](https://arxiv.org/pdf/1310.8151v1), Propositions 3.2 and 4.3, which obtain a \(c_2\) factor from infinite actual automorphism groups in rank three. Theorem 4 treats the full integral stabilizer directly and makes no assumption that its elements preserve the actual nef cone.

## Factorized ternary case

Suppose now that

\[
F=cQ,
\qquad W=\ker c,
\qquad Q_0=Q|_W.
\tag{7}
\]

Every stabilizer of \((F,c)\) also preserves \(Q\), by cancellation in the polynomial ring.

**Proposition 6.** If \(Q_0\) is nondegenerate and is either definite over \(\mathbb R\) or split over \(\mathbb Q\), then \(\Gamma(F,c)\) is finite.

**Proof.** Choose \(z=c\) and write

\[
Q(v,z)=Q_0(v)+2z\ell(v)+az^2.
\]

Completing the square by a rational change \(v'=v+zv_0\) gives

\[
Q=Q_0(v')+a'z^2.
\]

If \(g\) fixes \(z\) and \(Q\), write \(v'\mapsto Mv'+zb\). The coefficients of \(zv'\) force \(b=0\), because \(Q_0\) is nondegenerate. Consequently restriction to \(W\) injects \(\Gamma(F,c)\) into the integral orthogonal group of \(Q_0\) on \(\Lambda\cap W\).

A definite orthogonal group is compact, so its integral subgroup is finite. If the binary quadratic form splits over \(\mathbb Q\), every isometry either fixes or exchanges its two rational isotropic lines. An integral isometry preserving those lines has rational eigenvalues which, together with their inverses, are algebraic integers, so each eigenvalue is \(\pm1\). Including the possible exchange still leaves finitely many matrices. ∎

Combining Theorems 1 and 4 with Proposition 6 leaves only the following rank-three numerical sectors for this method:

* \(Q_0\) is nondegenerate, indefinite over \(\mathbb R\), and anisotropic over \(\mathbb Q\). This includes the Pell example in [finite-cover descent](finite-cover-descent.md).
* \(Q_0\) has rank one. The ambient cubic can still have a nondegenerate Hodge form.

The case \(Q_0=0\) is excluded: then \(Q=c\ell\), so \(F=c^2\ell\) depends on at most two linear coordinates and has degenerate ternary Hessian everywhere. The case \(c=0\) is outside Theorem 4; it is not silently covered by (7).

For the rank-one residual, an explicit integral model is

\[
F(x,y,z)=z(2yz-x^2),\qquad c=z,
\]

with transformations

\[
T_k(x,y,z)=(x+2kz,\ y+2kx+2k^2z,\ z),\qquad k\in\mathbb Z.
\tag{8}
\]

They preserve both \(F\) and \(c\), and form an infinite unipotent subgroup. At \(h=(0,1,1)\), \(F(h)=2\) and the Hessian has signature \((1,2)\). Thus the ample Hodge signature alone does not remove this residual algebra. This is a numerical model, not an asserted CY3 realization or a counterexample to deformation finiteness.

## Compact stabilizer criterion

The following criterion applies in any Picard rank and can cover cubics with a positive-dimensional algebraic stabilizer.

**Proposition 7.** Suppose there is \(h\in V\) such that

\[
F(h)>0,\qquad
B(h,h,-)=\lambda c\quad(\lambda\ne0),
\tag{9}
\]

and \(B(h,-,-)\) has signature \((1,r-1)\), where \(r=\dim V\). Then the real stabilizer of \((F,c)\) is compact, and \(\Gamma(F,c)\) is finite.

**Proof.** Consider the quadratic map

\[
\sigma:V\longrightarrow V^*,\qquad \sigma(x)=B(x,x,-).
\]

Its derivative at \(h\) is \(2B(h,-,-)\), which is invertible. Therefore \(h\) is an isolated point of the algebraic fiber \(\sigma^{-1}(\lambda c)\), even after complexification. Every image \(gh\) under the stabilizer has the same property and belongs to the same fiber. An algebraic set has only finitely many isolated points, so this orbit is finite.

The subgroup fixing \(h\) preserves \(B(h,-,-)\). Since \(B(h,h,h)=F(h)>0\), the orthogonal complement of \(h\) for this form is negative definite. The stabilizer of \(h\) is therefore a closed subgroup of an orthogonal group of a negative-definite form, and is compact. The full real stabilizer is a finite union of its cosets, hence compact. Intersecting a compact matrix group with \(\mathrm{GL}(\Lambda)\) gives a finite group. ∎

A sufficient geometric instance is an ample real class \(h\) whose square is proportional to \(c_2(Y)\). No assertion is made that every CY3 has such a class.

A purely numerical certificate is a critical point \(h\) of \(F\) on the affine hyperplane \(c=1\), with \(F(h)>0\) and negative-definite Hessian on \(\ker c\). Euler's identity supplies (9), and the radial direction is orthogonal to \(\ker c\) for \(B(h,-,-)\); its square is positive. The full Hodge signature follows. Since the data \((\Lambda,F,c)\) are constant under smooth parallel transport, this certificate is stable across the corresponding source topological type.

For example, the algebraic data \(F=z^3-z(x^2+y^2)\), \(c=z\), \(h=(0,0,1)\) satisfy the criterion. Their real stabilizer contains a circle of rotations, but the integral stabilizer is finite. This illustrates why a zero-dimensional algebraic stabilizer is sufficient rather than necessary.

## Infinitesimal certificate

There is also an exact linear-algebra test in arbitrary rank. For \(E\in\operatorname{End}(V)\), define

\[
\mathcal D_{F,c}(E)=\left(x\longmapsto3B(x,x,Ex),\ c\circ E\right).
\tag{10}
\]

This is a rational linear map from a space of dimension \(r^2\) to \(\operatorname{Sym}^3(V^*)\oplus V^*\). Its kernel is the Lie algebra of the algebraic stabilizer of \((F,c)\). If the kernel is zero, that algebraic stabilizer is finite and Theorem 1 applies.

The test is sufficient only. A nonzero kernel can correspond to a compact group, as in Proposition 7, or to a split torus with finite integral points, as in the double-root binary cubic. One must not label every nonzero kernel an uncontrolled quotient sector.

## Remaining geometric step

The finite-stabilizer cases provide an actual bounded selector on each quotient: use the norm of the supplied relative ample line bundle. They do not depend on representing an arithmetic conjugation by an automorphism of the threefold.

When the full integral stabilizer is infinite, arithmetic reduction can move a finite subgroup to one of finitely many matrix representatives. This operation need not preserve the source's actual nef cone. Even conjugacy in a larger cone-preserving arithmetic group need not be realizable by actual automorphisms. The first note's Pell model shows why an adapted polarization can solve a formal displacement problem, but does not construct that polarization on an arbitrary CY3.

The next useful geometric statement would control the position of the actual nef cone relative to finite numerical actions in the Pell and parabolic sectors, uniformly over a bounded source family. The separate [quotient numerical-data route](quotient-numerical-data.md) can retain arithmetic conjugacy without making such a geometric claim; the present note supplies bounded polarizations in the finite-stabilizer sectors.

## Source

* [Finite-cover descent](finite-cover-descent.md), Propositions 2 and 3: uniform finite group-order bound and the exact norm estimate. These unchanged arguments are used, not re-audited.
* Oguiso, [*Automorphism groups of Calabi–Yau manifolds of Picard number two*](https://arxiv.org/abs/1206.1649), published in *Journal of Algebraic Geometry* 23 (2014), 775–795: context for actual rank-two automorphism finiteness.
* Lazić–Oguiso–Peternell, [arXiv:1310.8151v1](https://arxiv.org/pdf/1310.8151v1), October 30, 2013, Propositions 3.2 and 4.3: related cubic factorization for infinite actual automorphism groups in rank three.
* Martinelli–Schreieder–Tasin, [October 1, 2018 author manuscript](https://www.mathematik.uni-muenchen.de/~schreied/MinModBdd.pdf), Corollary 10: boundedness from the descended integral nef-big volume bound.

The full-stabilizer arguments, the bounded-family displacement consequence, and the compact critical-point certificate are proved above. All conclusions retain the bounded-source hypothesis.
