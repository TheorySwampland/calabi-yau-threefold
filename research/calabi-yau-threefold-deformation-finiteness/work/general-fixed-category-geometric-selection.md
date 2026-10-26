# Geometric degeneration required by a fixed-category partner

Date: 2026-10-27. Status: a geometric obstruction to smooth support and defect families, and a stronger obstruction for compact-type curve degenerations. These deductions concern actual Fourier–Mukai kernels and await independent mathematical review. They do not prove fixed-category partner finiteness or an unconditional bound on optimized generator height.

## Setting and result

Throughout, a strict Calabi–Yau threefold is a member of the exact class in the [input](../input/56-calabi-yau-threefold-deformation-finiteness.md). Fix such an \(X\), and consider equivalences

\[
\Phi_P:D^b(Y)\xrightarrow{\sim}D^b(X).
\tag{1}
\]

The following restrictions are proved below.

* If \(\pi_1(Y)\) is finite, the support of \(P\) cannot be a smooth projective family over \(Y\) of curves or surfaces. This applies to perfect-complex kernels, without assuming that their point images are sheaves.
* If \(P=I_{\mathcal Z}\) is a universal curve-ideal kernel, the defect family \(\mathcal Z\to Y\) cannot be everywhere smooth when \(\pi_1(Y)\) is finite. Disconnected smooth fibers are also excluded.
* For a connected nodal curve-ideal family of positive genus, finite \(\pi_1(Y)\) excludes the possibility that every fiber is of compact type. If the family consists of stable curves with smooth general fiber, its noncompact-type locus contains a nonempty divisor.
* If this stable curve-ideal partner is nonfibered, its extended Jacobian map has three-dimensional image. Thus the surviving family has both full-dimensional Jacobian variation and noncompact-type boundary.

The first two statements follow from a geometric lemma independent of derived categories. The third uses the nonsplit spherical inverse object already identified in the [curve-ideal note](general-curve-ideal-partner.md). The final statement uses an actual morphism to the Satake compactification, not an inferred rational fibration.

## A smooth correspondence cannot move vertically

**Lemma.** Let \(Y\) be a strict Calabi–Yau threefold with finite fundamental group, and let

\[
f:Z\longrightarrow Y
\tag{2}
\]

be a smooth projective morphism with connected fibers of relative dimension \(d\in\{1,2\}\). Let \(X\) be a strict Calabi–Yau threefold. If \(q:Z\to X\) is dominant, then \(q\) is constant on a general fiber of \(f\).

**Proof.** Pass to the finite universal étale cover \(\widetilde Y\to Y\), and pull back (2). The cover is again strict: it is smooth projective with trivial canonical bundle, simple connectedness gives \(H^1(\mathcal O_{\widetilde Y})=0\), and Serre duality gives \(H^2(\mathcal O_{\widetilde Y})=0\). This is also recorded in the [fundamental-group reduction](quotient-reduction.md#finite-cover). The pulled-back \(q\) remains dominant. We may therefore assume \(Y\) simply connected.

Every local system \(R^i f_*\mathbf Q\) is then constant. The fixed-part theorem makes its Hodge structure constant as well. In particular the holomorphic Hodge quotients are trivial bundles:

\[
R^i f_*\mathcal O_Z\simeq
\mathcal O_Y^{\oplus h^i(Z_y,\mathcal O_{Z_y})}.
\tag{3}
\]

The primary input is [Deligne, *Théorie de Hodge II*, Theorem 4.1.1 and Corollary 4.1.2, printed pp. 40–42](https://www.numdam.org/item/10.1007/BF02684692.pdf#page=37): the invariant part of a smooth projective variation is a constant Hodge substructure. Here the entire local system is invariant. One can also obtain (3) from global invariant cycles: the surjection from the fixed Hodge structure of the projective total space onto fiber cohomology has a locally constant kernel.

In the coherent Leray spectral sequence for \(H^3(Z,\mathcal O_Z)\), the terms of total degree three are

\[
H^3(Y,\mathcal O_Y),\quad
H^2(Y,R^1f_*\mathcal O_Z),\quad
H^1(Y,R^2f_*\mathcal O_Z),\quad
H^0(Y,R^3f_*\mathcal O_Z).
\tag{4}
\]

The middle two groups vanish by (3) and strictness, and the last vanishes because \(d\le2\). Thus \(h^3(Z,\mathcal O_Z)\le1\). Pullback from \(Y\) is injective on cohomology: if \(A\) is a relatively ample line bundle, the Gysin identity

\[
f_*\bigl(c_1(A)^d\smile f^*\alpha\bigr)
=\deg(A^d|_{Z_y})\alpha
\tag{5}
\]

supplies a retraction up to a positive scalar. It respects Hodge type. Therefore \(h^3(Z,\mathcal O_Z)=1\), and Hodge symmetry gives

\[
H^0(Z,\Omega_Z^3)=f^*H^0(Y,K_Y).
\tag{6}
\]

Choose nonzero volume forms \(\omega_X,\omega_Y\). Dominance makes \(q^*\omega_X\ne0\), so (6) gives

\[
q^*\omega_X=c f^*\omega_Y,
\qquad c\in\mathbf C^*.
\tag{7}
\]

At a general point where \(dq\) has rank three, contract (7) with any vertical vector \(v\in\ker df\). The right side vanishes. If \(dq(v)\ne0\), two further tangent vectors whose images complement \(dq(v)\) in \(T_X\) would give a nonzero evaluation of \(\omega_X\), a contradiction. Hence

\[
dq(\ker df)=0
\tag{8}
\]

on a dense open subset. In characteristic zero this makes the restriction of \(q\) to a general connected smooth fiber constant. This proves the lemma. \(\square\)

Disconnected smooth fibers cause no difficulty. For each connected component of \(Z\), its Stein factor over \(Y\) is finite étale, and the remaining smooth morphism has connected fibers. The finite étale base again has finite fundamental group and is strict. Thus the same conclusion applies to every component that dominates \(X\).

The result is about a smooth family over the complete base. Smoothness only over a dense open subset is insufficient: removing its discriminant destroys both the compact-base fixed-part argument and the coherent cohomology calculation in (4).

## Consequence for kernel support

Suppose the reduced support \(Z=\operatorname{Supp}P\subset X\times Y\) is smooth and projective over \(Y\), with pure relative dimension one or two. An equivalence forces the projection \(Z\to X\) to be surjective: otherwise every object in the transform's image is supported in the proper closed subset \(q(Z)\), contradicting essential surjectivity.

Some connected component of \(Z\) therefore dominates \(X\). On every fiber of \(Z\to Y\), its projection to \(X\) is a closed immersion, since \(Z\) is a closed subspace of \(X\times Y\). It is nonconstant on a positive-dimensional fiber. The preceding lemma contradicts this when \(\pi_1(Y)\) is finite.

No flatness or purity assertion about the individual cohomology sheaves of \(P\) was used. The hypothesis is smoothness of the entire support morphism. Birational kernels, whose special support fibers jump, and kernels with full three-dimensional fiber support are not excluded.

For a fixed \(X\), this also gives a finite-partner conclusion for the specified support mechanism. Any surviving partner has infinite fundamental group. That sector is fibered and algebraically bounded by the [fundamental-group reduction](quotient-reduction.md#infinite-fundamental-group). The [fixed-period finiteness argument](general-counterexample-construction.md#proof-of-the-finiteness-obstruction) therefore permits only finitely many such partners up to ordinary isomorphism.

## Consequence for a smooth curve defect

Now suppose \(P=I_{\mathcal Z}\), where \(\mathcal Z\subset X\times Y\) is a smooth projective family of nonempty curves over \(Y\). There is no connectedness requirement in this paragraph.

The defect incidence \(q:\mathcal Z\to X\) must be surjective. If its image were proper, take distinct points \(x,x'\) in its open complement. On both \(\{x\}\times Y\) and \(\{x'\}\times Y\), the ideal kernel restricts to \(\mathcal O_Y\). The inverse Fourier–Mukai kernel is \(I_{\mathcal Z}^{\vee}[3]\); hence

\[
\Phi^{-1}(\mathcal O_x)\simeq\mathcal O_Y[3]
\simeq\Phi^{-1}(\mathcal O_{x'}),
\tag{9}
\]

contradicting full faithfulness. The geometric lemma now excludes finite \(\pi_1(Y)\), since the fiber curves are embedded in \(X\).

Thus an everywhere smooth curve-ideal presentation cannot produce infinitely many partners of one fixed \(X\): all its possible targets lie in the already bounded infinite-fundamental-group sector. The conclusion does not bound the genera or degrees of a family with singular fibers.

## Compact-type degeneration is still insufficient

Assume instead that \(\mathcal Z\to Y\) is a flat projective family of connected nodal curves of arithmetic genus \(g>0\), with smooth general fiber, and that \(I_{\mathcal Z}\) gives (1). The connected reduced fibers satisfy \(h^0(\mathcal O_{C_y})=1\). Set

\[
V=R^1f_*\mathcal O_{\mathcal Z},
\qquad \operatorname{rank}V=g.
\tag{10}
\]

The [inverse spherical-object calculation](general-curve-ideal-partner.md#the-inverse-spherical-object) gives a triangle

\[
\mathcal O_Y[1]\longrightarrow F\longrightarrow V^\vee
\xrightarrow{\alpha}\mathcal O_Y[2],
\qquad
\alpha\in H^2(Y,V),
\tag{11}
\]

where \(F\) is a shift of \(\Phi^{-1}\mathcal O_X\). It is spherical, so simple. Since both outer terms are nonzero, simplicity requires \(\alpha\ne0\).

Suppose every fiber is of compact type, meaning that every node is separating, or equivalently that its dual graph is a tree. Its relative Jacobian is then an abelian scheme over all of \(Y\), and its Lie bundle is \(V\). This is the compact-type extension of the Torelli morphism; see [Caporaso–Viviani, *Torelli theorem for stable curves*, §1.1](https://ems.press/content/serial-article-files/31791#page=2). Rational tails do not change the Jacobian, so stability is unnecessary for this assertion.

If \(\pi_1(Y)\) is finite, pull back to its simply connected finite étale cover \(\widetilde Y\). The weight-one local system of the abelian scheme becomes constant. Its period map lifts to Siegel space and is constant because \(\widetilde Y\) is compact. Thus \(V|_{\widetilde Y}\) is a trivial vector bundle. The same conclusion follows from [Boggi, *Monodromy of stable curves of compact type*, Theorem 1.1 and Remark 1.3](https://arxiv.org/pdf/math/0604272#page=2), which identifies the abelian scheme with a constant one after this cover.

It follows that

\[
H^2(\widetilde Y,V|_{\widetilde Y})=0.
\tag{12}
\]

Finite étale trace makes pullback on \(H^2(Y,V)\) injective. Therefore \(H^2(Y,V)=0\), contradicting the nonzero class in (11). Consequently

\[
\boxed{\pi_1(Y)\text{ finite}\quad\Longrightarrow\quad
\text{some fiber of the curve-ideal family is not of compact type}.}
\tag{13}
\]

For a family of stable curves of genus \(g\ge2\), this bad locus is divisorial. The boundary divisor \(\Delta_0\) on the moduli stack of stable curves parametrizes curves with a nonseparating node. Since the general fiber is smooth, its pullback is an effective Cartier divisor, rather than the whole base. By (13) it is nonempty. This identifies actual necessary boundary geometry; isolated degenerations or separating-node degenerations alone cannot supply the spherical extension.

## Full Jacobian variation on a nonfibered partner

Continue with the stable genus-\(g\ge2\) curve-ideal family, and suppose \(Y\) is nonfibered. Then \(\pi_1(Y)\) is finite by the [fundamental-group reduction](quotient-reduction.md#infinite-fundamental-group).

The extended Torelli morphism gives a regular map

\[
j:Y\longrightarrow\overline{\mathcal A}^{\mathrm{Sat}}_g.
\tag{14}
\]

It sends a stable curve to the product of the Jacobians of its normalization components. The target is projective, and the pullback of a suitable ample modular line bundle is a positive power of

\[
\lambda=\det f_*\omega_{\mathcal Z/Y}=\det(V^\vee).
\tag{15}
\]

These precise properties are recalled in [Favale–Pirola–Torelli, *Holomorphic 1-forms on the moduli space of curves*, §3, printed p. 12](https://arxiv.org/pdf/2009.10490#page=12).

The map (14) is not constant. Its value on a smooth fiber lies in the interior \(\mathcal A_g\), whereas a noncompact-type fiber has normalization Jacobian of dimension less than \(g\), hence maps to the Satake boundary. Such a fiber exists by (13).

If the image of (14) had dimension one or two, Stein factorization would give a nontrivial fibration of \(Y\), contrary to the hypothesis. Therefore

\[
\boxed{\dim j(Y)=3,\qquad \lambda\text{ is nef and big}.}
\tag{16}
\]

The nef and big assertion follows by pulling back an ample line bundle along a morphism generically finite onto its three-dimensional image. No conjectural semiampleness input is used here: the map (14) already exists.

This does not bound \(\lambda^3\), the genus, curve degree, or the generator complexity. A bound for one of these quantities strong enough to control the universal kernel would be additional geometry. The result locates the surviving curve-ideal mechanism in full-dimensional variation with a genuine noncompact-type discriminant.

## Relation to the other fixed-category constraint

Two parallel deductions identify limits of the other broad selectors.

The [fixed-period analysis](general-fixed-category-period-obstruction.md) places all partners, and even their alternating deformation/Fourier–Mukai closure, over one irreducible quasi-projective period closure. Local period germs and their Yukawa data therefore do not distinguish the different geometric realizations. The remaining multiplicity lies over this common base; period completion alone does not provide smooth geometric completion.

The [generator and flop-charge analysis](general-generator-flop-charge.md) gives a quantitative positive bound for one ordinary flop from the actual surface charge. It also shows why endpoint reflexive data do not control arbitrary inverse-generator complexes: repeated exceptional spherical twists can keep the entire \(K_0\) class and the degree-zero reflexive hull fixed while derived-fiber complexity grows. Those examples keep the target variety fixed, so they are an obstruction to the proposed estimate, not unbounded optimized partner heights.

Together, these results require a fixed-category selection argument to control actual global geometric families, including their degenerating support or their derived defects. They do not reduce the unknown finiteness statement to another equivalent height definition. No bound on all optimized heights, and no actual infinite family of distinct partners, is proved here.

Continuation on 2026-10-27: [the nodal boundary theorem](general-fixed-category-singular-kernel.md) strengthens nonempty noncompact degeneration to a big reduced boundary with Bλ²≥2λ³/g, and excludes genus two on a nonfibered partner. Abstract stabilization over the same target preserves the original Hodge bundle. [Full orthogonality](general-singular-curve-kernel-orthogonality.md) identifies λ as an actual incidence divisor and gives 14λ=2κ+A. [Categorical boundary extension](general-categorical-boundary-extension.md) removes the universal gerbe for an actual generic untwisted equivalence and isolates special self-Ext¹ and off-diagonal Ext¹ defects. Neither source-incidence volume nor partner multiplicity is bounded.
