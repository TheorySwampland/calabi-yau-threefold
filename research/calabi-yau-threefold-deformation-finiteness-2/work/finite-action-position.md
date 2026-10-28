# Finite-action position and the contraction alternative

Date: 2026-10-28. Status: a cubic-only boundedness criterion, a finite-action contraction alternative, and an actual period-kernel obstruction, awaiting independent review. The equivariant selector problem remains open on the contraction sector.

## Result

The principal new conclusion is an arbitrary-rank geometric restriction on the remaining finite-action problem:

> Strict smooth projective CY threefolds with finitely many integral cup-product cubics and no nontrivial projective birational contraction form an algebraically bounded collection.

No second-Chern data, simple-connectedness assumption, or cone conjecture is required for this statement. Applied to the finite quotient numerical data already obtained for bounded source families, it bounds all free quotients in this class that have no birational contraction. Any sequence of free quotients of bounded sources whose minimum nef-big cubes tend to infinity must eventually admit genuine birational contractions.

The stronger equivariant version, proved in [finite-action fixed cone](finite-action-fixed-cone.md), supplies a uniformly bounded \(G\)-invariant ample numerical class whenever the actual fixed ample cone has no nef-big relative boundary point. This handles arbitrary invariant Picard rank. It does not bound the degrees of the contraction walls in the remaining case.

The local-period discussion below is retained background with a quantitative refinement, rather than a new resolution of that case. The old unit's [zero-period note](../../calabi-yau-threefold-deformation-finiteness/work/quotient-zero-period.md#an-exact-limit-of-the-period-method) already proves that equal third-cohomology actions induce equal Kuranishi actions, and its [Hodge-isometry note](../../calabi-yau-threefold-deformation-finiteness/work/quotient-hodge-isometry.md) develops the corresponding étale comparison. The explicit compact example added here shows unbounded divisor displacement inside this invisible kernel.

For clarity, let \(X\) be a member of the [specified class](../input/56-calabi-yau-threefold-deformation-finiteness.md), and let \(\operatorname{Def}(X)\) be its full local deformation germ. Its automorphism action factors through a finite group, namely the polarized integral third-cohomology image. Consequently, as finite subgroups \(G\le\operatorname{Aut}(X)\) vary, there are only finitely many embedded fixed deformation germs

\[
\operatorname{Def}(X)^G\subseteq\operatorname{Def}(X).
\tag{1}
\]

The number of these germs is bounded solely in terms of \(b_3(X)\). For bounded source families this gives a uniform count, even though it does not yet bound the number of conjugacy classes of finite actions. For free actions, (1) is the deformation germ of the quotient, with the given étale cover retained.

This separates two levels of the problem. The local deformation conditions of finite actions are already finite. A possible infinite set of finite-action conjugacy classes would have to remain inside the automorphism kernel invisible to this finite local-period action, rather than generate infinitely many new fixed deformation loci.

The companion [period-kernel note](finite-action-period-kernel.md) retains the predecessor's finite integral quotient-period argument and adds a uniform action count at bounded quotient height, without requiring finite fundamental group. Its regular-representation formula also gives an Euler-sign restriction on free actions. The fixed-cone note treats the actual centralizer and invariant integral lattice. No arithmeticity of the actual automorphism group is assumed.

## Cubic-only selector without birational contraction

Let \(\Lambda_X=N^1(X)_{\mathbb Z}\), and write \(F_X(D)=D^3\). Suppose a collection \(\mathcal B\subset\mathcal C\) has only finitely many isomorphism types of integral pairs \((\Lambda_X,F_X)\). Assume that no member admits a nonisomorphic projective birational contraction to a normal projective variety.

**Theorem.** The collection \(\mathcal B\) is algebraically bounded, hence meets only finitely many of the specified smooth projective deformation classes.

**Proof.** First, every relative boundary point of \(\operatorname{Amp}(X)\) with positive cube would be nef and big. [Kawamata, *On the cone of divisors of Calabi–Yau fiber spaces*, arXiv:alg-geom/9701006v1, Theorem 1.9](https://arxiv.org/pdf/alg-geom/9701006v1) gives local rational polyhedrality inside the big cone and the contraction associated with a face. A proper face through such a real boundary point has nearby rational big points. Clearing denominators and using big-nef base-point freeness gives a nontrivial birational contraction, contrary to the hypothesis. Thus

\[
\partial\operatorname{Amp}(X)\cap\{F_X>0\}=\varnothing.
\tag{C1}
\]

Let \(U\) be the connected component of \(\{F_X>0\}\) containing the ample cone. The ample cone is nonempty, open, and connected. By (C1), it is also relatively closed in \(U\): a limit point in \(U\) is nef with positive cube, hence must be ample. Therefore

\[
\operatorname{Amp}(X)=U.
\tag{C2}
\]

For each of the finitely many integral cubic forms, the real semialgebraic set \(\{F>0\}\) has finitely many connected components. In each component choose a rational point and clear denominators to obtain an integral point. For every realized ample component, that chosen integral point is an ample numerical class by (C2). The cohomology vanishings give a line-bundle lift. The cubes of this finite list have a finite maximum \(V\), so every \(X\in\mathcal B\) has an integral ample class of cube at most \(V\). The nef-big boundedness theorem of Martinelli–Schreieder–Tasin applies, and finite smooth projective stratification gives the asserted deformation finiteness. \(\square\)

The proof chooses a rational point in a positive open component. It does not assert rationality of every boundary ray, and it does not need a rational polyhedral fundamental domain.

## Equivariant and quotient consequence

For a finite action \(G\) on a bounded source \(Y\), use the saturated integral invariant lattice

\[
\Lambda_Y^G=\{a\in\Lambda_Y:g^*a=a\text{ for all }g\in G\},
\qquad F_G=F_Y|_{\Lambda_Y^G}.
\tag{C3}
\]

The source family supplies finitely many integral tensors \((\Lambda_Y,F_Y,c_Y)\). The retained finite-subgroup arithmetic reduction in [quotient numerical data](quotient-numerical-data.md) gives finitely many integral types of (C3), not merely finitely many dimensions of invariant rational spaces. That reduction concerns the full integral tensor stabilizer; it is used to count lattice types and is not identified with \(\operatorname{Aut}(Y)\).

Set \(\mathcal A_G=\operatorname{Amp}(Y)\cap(\Lambda_Y^G\otimes\mathbb R)\). If its relative boundary has no nef-big point, the preceding open-and-closed proof shows that \(\mathcal A_G\) is a whole connected component of \(\{F_G>0\}\). The finite integral types then give a uniform bound for an invariant integral ample numerical class. Full details and the actual-centralizer orbit statement are in [the fixed-cone proof](finite-action-fixed-cone.md).

If instead there is a real nef-big point on that relative boundary, intersect a local rational nef polytope with the rational subspace in (C3). A proper relative face containing the point contains a rational big point as well. This supplies an invariant rational contraction class; the originally selected real ray can still be irrational. After clearing denominators, choose a line bundle \(L\), and replace it by

\[
\bigotimes_{g\in G}g^*L.
\tag{C4}
\]

The bundle (C4) has a canonical permutation linearization, is numerically a positive multiple of the chosen class, and defines the same nontrivial birational contraction. Thus the remaining boundary case supplies an actual equivariant contraction. There is no denominator or volume bound in this argument.

For a free action \(p:Y\to X=Y/G\), an invariant ample numerical class \(A\) gives the actual norm line bundle with

\[
p^*\operatorname{Nm}_p(L)\equiv |G|A,
\qquad \operatorname{Nm}_p(L)^3=|G|^2A^3.
\tag{C5}
\]

Numerical invariance is sufficient; linearization of the original lift is not assumed. The existing uniform group-order bound therefore converts the equivariant selector into bounded quotient geometry. Alternatively, the already finite integral quotient cubics and the cubic-only theorem apply directly to quotients with no birational contraction.

The natural continuation would control the equivariant contractions in (C4), perhaps by passing to smaller invariant Picard rank. That step is not automatic: the targets can be singular, the contracted faces can vary, and no bounded polarization for them has been supplied. The fixed-source nodal route could contribute when an actual contraction enters its retained local hypotheses; the present argument does not force that nodal structure.

## Retained finite action on the deformation germ

Put

\[
V_{\mathbb Z}=H^3(X,\mathbb Z)/\operatorname{torsion},
\qquad
F_X=\operatorname{im}\bigl(\operatorname{Aut}(X)\to\operatorname{Aut}(V_{\mathbb Z},Q)\bigr),
\tag{2}
\]

where \(Q\) is the Poincaré pairing. Since \(H^1(X,\mathbb C)=0\), all third cohomology is primitive and this polarization does not depend on a choice of ample divisor.

For a left-action convention one uses \((g^{-1})^*\) in (2); the image, kernel, and fixed-locus statements are unchanged. The explicit divisor calculations at the end use ordinary pullback.

**Lemma.** The group \(F_X\) is finite, with

\[
|F_X|\le\left|\operatorname{GL}_{b_3(X)}(\mathbb F_3)\right|.
\tag{3}
\]

**Proof.** Every automorphism preserves the Hodge decomposition and the polarization, hence the positive-definite Hodge metric on \(V_{\mathbb R}\). Its integral matrices therefore lie in a compact group intersected with a discrete set, which is finite. Reduction modulo three is injective on a finite subgroup of an integral linear group, because the principal congruence kernel is torsion-free. This gives (3). \(\square\)

The full Kuranishi germ is smooth by Bogomolov–Tian–Todorov. It is universal because \(H^0(X,T_X)=H^0(X,\Omega_X^2)=0\). Choose a marking of third cohomology on a sufficiently small representative. Its local period map

\[
\mathcal P:\operatorname{Def}(X)\longrightarrow\mathcal D
\tag{4}
\]

is an embedding after shrinking, by infinitesimal Torelli. These are the same local deformation and period inputs used in [Szendrői, *Some finiteness results for Calabi–Yau threefolds*, Sections 1 and 3](https://arxiv.org/pdf/alg-geom/9708011v3).

Every \(g\in\operatorname{Aut}(X)\) acts on the universal deformation germ, and the induced base map \(\bar g\) satisfies period equivariance. In particular, if \(g^*|_{V_{\mathbb Z}}=1\), then

\[
\mathcal P\circ\bar g=\mathcal P,
\]

so \(\bar g=1\) by local injectivity. Two automorphisms with the same third-cohomology action therefore have the same base-germ action. Hence there is a well-defined homomorphism

\[
F_X\longrightarrow\operatorname{Aut}\bigl(\operatorname{Def}(X),0\bigr)
\tag{5}
\]

through which the original base action factors. The homomorphism (5) need not be faithful; for example a scalar cohomology action can preserve every period filtration.

A finite group of germs fixing the origin admits a common invariant representative and can be linearized there. For completeness, begin with coordinates \(z\) and average their translates against the inverse derivative representation; the resulting coordinate map has derivative the identity, so the inverse function theorem gives equivariant coordinates. Apply this to the finite image in (5). Thus all germs in (1) are fixed linear subspaces for subgroups of one finite linear group. There are at most

\[
2^{|F_X|}
\tag{6}
\]

distinct such embedded germs. This coarse bound suffices for uniformity when \(b_3\) is bounded.

The tangent representation is also determined by (2): contraction with a volume form identifies

\[
H^1(X,T_X)\simeq
\operatorname{Hom}\bigl(H^{3,0}(X),H^{2,1}(X)\bigr).
\tag{7}
\]

The possible scalar action on the volume form is retained in this formula. For a free action it is trivial by holomorphic Lefschetz, so the fixed tangent dimension is \(h^{2,1}(X/G)\).

## Free action and quotient deformation

For a finite action \(G\), universality identifies deformations of the marked action with the fixed subfunctor of the deformation functor. Since there are no infinitesimal automorphisms, the required lifts satisfy the group law uniquely. It is represented by the fixed germ in (1).

If the action is free, it remains free after shrinking the fixed germ: each nonidentity fixed-point locus is proper over the base and has empty central fiber. The quotient gives a smooth deformation of \(X/G\). A \(G\)-invariant relative ample line bundle can be supplied by taking the tensor product of all translates of any extending ample line bundle, so these are projective deformations.

Conversely, the finite étale cover \(X\to X/G\), together with its deck action, extends uniquely through infinitesimal deformations of the quotient. The algebraic input is topological invariance of the étale site, [Stacks Project, Theorem 41.15.2, Tag 039R](https://stacks.math.columbia.edu/tag/039R); finite covers and their deck maps are retained by the equivalence. The analytic local statement follows as well by lifting the complex structures to the fixed topological covering. Thus the quotient deformation functor is identified with the equivariant deformation functor of the source, and its germ is (1).

This assertion identifies a deformation germ for each given quotient. It does not identify the central quotient varieties belonging to two different actions merely because their fixed source germs coincide.

## Compact displacement inside the period kernel

Take a generic Enriques surface \(S\) as in the earlier [compact construction](real-nef-boundary.md#compact-example-with-minimum-cube-six), with K3 cover \(\widetilde S\), and form

\[
X=(\widetilde S\times E)/\langle(\iota,-1_E)\rangle.
\tag{P1}
\]

For this generic choice, \(\operatorname{NS}(\widetilde S)\) is the invariant lattice of the Enriques involution and has rank ten; its anti-invariant second cohomology is the transcendental space \(T(\widetilde S)_{\mathbb Q}\). The rank assertion follows by choosing the period outside the countably many rational hyperplanes that would give an additional anti-invariant algebraic class. Every automorphism of \(S\) has a unique symplectic lift to \(\widetilde S\), and these lifts respect the group law. The required genericity and lifting statements are [Mukai–Ohashi, arXiv:1410.7535v1, Proposition 3.2, Corollary 3.3 and Example 3.4](https://arxiv.org/pdf/1410.7535v1).

A symplectic K3 automorphism acts trivially on its transcendental lattice. One can see this directly: the kernel of \(g^*-1\) is a rational Hodge subspace containing \(H^{2,0}\), hence contains the smallest such subspace, the transcendental part. The product of a symplectic lift with \(1_E\) descends to an automorphism of (P1). Künneth and the invariant-part description give

\[
H^3(X,\mathbb Q)
\simeq T(\widetilde S)_{\mathbb Q}\otimes H^1(E,\mathbb Q).
\tag{P2}
\]

Consequently this entire lifted subgroup acts trivially on \(H^3(X,\mathbb Q)\), and hence on the torsion-free integral third cohomology. Its action on the full Kuranishi germ is trivial by the retained local-Torelli argument.

Use the classes \(h^2=2\), \(v^2=-4\), \(hv=0\), and the section \(T\) from the earlier Pell calculation. Let \(\Phi\) be the lifted automorphism whose numerical action is \(R^2\), where

\[
R(h)=3h+2v,\qquad R(v)=4h+3v.
\tag{P3}
\]

Let \(g\) be the lifted symplectic involution induced by the Enriques lattice isometry which fixes \(U\) and negates \(E_8(-1)\). It fixes \(h,T\) and negates \(v\). Both \(\Phi\) and \(g\) lie in the third-cohomology kernel, and \(g\) has order two. Define conjugate involutions

\[
g_m=\Phi^{-m}g\Phi^m,
\qquad H=f^*h+T.
\tag{P4}
\]

If \(a_j+b_j\sqrt2=(3+2\sqrt2)^j\), their divisor actions satisfy

\[
g_m^*H=f^*(a_{4m}h+b_{4m}v)+T,
\qquad H^3=6,
\qquad H^2g_m^*H=4a_{4m}+2.
\tag{P5}
\]

In particular the degree of the graph of \(g_m\), measured by \(p_1^*H+p_2^*H\), is

\[
(H+g_m^*H)^3=24(1+a_{4m})\longrightarrow\infty.
\tag{P6}
\]

All these involutions have exactly the same integral third-cohomology action and fix the entire local deformation germ. Nevertheless their displacement relative to this fixed ample class is unbounded. They remain conjugate by actual automorphisms in the same period kernel, and \((\Phi^m)^*H\) is an invariant ample numerical class of cube six for \(g_m\). Thus (P6) does not produce new quotient classes or contradict an equivariant selector. The actions are not asserted free.

This sharpens the obstruction to a purely local-period strategy: even complete equality of the local equivariant deformation conditions leaves divisor positions and graph degrees uncontrolled. The positive-component theorem succeeds on this generic Enriques sector because it has no nef-big contraction boundary; the remaining general problem is to handle the actual equivariant contraction sector.
