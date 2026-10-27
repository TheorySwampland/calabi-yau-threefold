# Enriques unfolding of a K3 cap

Date: 2026-10-27. Status: a new reduction for smooth K3-boundary caps and actual projective semistable families, pending separate mathematical review. It does not assume that an arbitrary Calabi–Yau threefold admits a K3-interface degeneration.

## Result

Let \(V\) be a smooth connected projective complex threefold, and let \(S\in|-K_V|\) be a smooth K3 surface. Assume

\[
H^1(V,\mathcal O_V)=0.
\tag{1}
\]

If \(V\) is not rationally connected, then its maximal rationally connected quotient is birational to an Enriques surface. There is an actual connected finite étale double cover

\[
\pi:V'\longrightarrow V
\tag{2}
\]

whose inverse image of the boundary is

\[
\pi^{-1}(S)=S_0\sqcup S_\infty,
\qquad S_0\simeq S_\infty\simeq S.
\tag{3}
\]

In particular,

\[
K_{V'}+S_0+S_\infty\sim0,
\tag{4}
\]

so \(V'\) is a smooth projective two-boundary K3 link in the scope of [K3 interface propagation](k3-interface-propagation.md).

Consequently, for a smooth-component K3-interface path in an actual projective algebraic semistable degeneration with strict Calabi–Yau smooth fiber, one has the following reduction.

* If both endpoint caps are not rationally connected, the smooth fiber satisfies \(h^{1,1}+h^{2,1}\le42\).
* If exactly one endpoint cap is not rationally connected, an actual étale double cover of the given family has a K3 path with two rationally connected endpoint caps and strict Calabi–Yau smooth fiber.

The construction preserves non-bigness of the endpoint normal classes, whenever it is assumed: the new endpoint boundaries are copies of the original rationally connected endpoint boundary, up to their K3 identifications. Thus the problem of bounding the remaining K3-path branch reduces to rationally connected endpoint caps.

## Vanishing and uniruledness

The anticanonical sequence is

\[
0\longrightarrow\omega_V
\longrightarrow\mathcal O_V
\longrightarrow\mathcal O_S
\longrightarrow0.
\tag{5}
\]

The map on constant sections is an isomorphism. Hence \(H^1(V,\omega_V)\) injects into \(H^1(V,\mathcal O_V)=0\). By Serre duality,

\[
H^2(V,\mathcal O_V)=0.
\tag{6}
\]

For any ample divisor \(H\) on \(V\),

\[
K_V\cdot H^2=-S\cdot H^2<0.
\tag{7}
\]

Thus \(K_V\) is not pseudo-effective, and \(V\) is uniruled by [Boucksom–Demailly–Păun–Peternell, Corollary 0.3](https://arxiv.org/pdf/math/0405285).

Take a smooth projective model \(B\) of the maximal rationally connected quotient. Its base is not uniruled by [Graber–Harris–Starr, *Families of rationally connected varieties*, Corollary 1.4](https://arxiv.org/pdf/math/0109220#page=3). Since \(V\) is uniruled but not rationally connected, \(\dim B\) is one or two. Pullback of holomorphic forms along the rational quotient, after resolution, gives

\[
h^1(B,\mathcal O_B)=h^2(B,\mathcal O_B)=0
\tag{8}
\]

whenever the relevant group exists. A non-uniruled smooth curve has positive genus, so \(\dim B\ne1\). Therefore

\[
\dim B=2.
\tag{9}
\]

## Identification of the quotient

Resolve the quotient map as

\[
\widetilde V\xrightarrow{\mu}V,
\qquad
f:\widetilde V\longrightarrow B,
\tag{10}
\]

with connected fibers and smooth general fiber \(F\simeq\mathbb P^1\). Every prime divisor exceptional for \(\mu\) is uniruled: take a resolution by smooth blowups, whose exceptional surfaces are rational or ruled, and then their strict transforms. Such a surface cannot dominate the non-uniruled surface \(B\) generically finitely. Consequently all \(\mu\)-exceptional divisors are vertical over \(B\), and a general fiber \(F\) avoids them.

The equality \(K_V+S\sim0\) can therefore be restricted along this general fiber without exceptional correction. If \(\widetilde S\) is the strict transform, then

\[
\widetilde S\cdot F=-K_{\widetilde V}\cdot F=2.
\tag{11}
\]

It follows that \(S\dashrightarrow B\) is a generically finite rational map of degree two. Pullback of pluricanonical forms along this map gives

\[
\kappa(B)\le\kappa(S)=0.
\tag{12}
\]

On the other hand, a smooth non-uniruled projective surface has nonnegative Kodaira dimension. Replacing \(B\) by its minimal model, it has \(\kappa(B)=0\), \(q(B)=p_g(B)=0\), and hence is Enriques. The classification and the canonical double cover are recalled in [Dolgachev, *A brief introduction to Enriques surfaces*, §3, pages 6–8](https://sites.lsa.umich.edu/idolga-new/wp-content/uploads/sites/1467/2024/08/Kyoto13.pdf#page=6).

Write its canonical K3 cover as

\[
\tau:\widehat B\longrightarrow B.
\tag{13}
\]

This is a connected finite étale double cover. The field \(\mathbb C(B)\) is algebraically closed in \(\mathbb C(V)\), since the generic MRC fiber is geometrically integral. Thus the quadratic extension \(\mathbb C(\widehat B)/\mathbb C(B)\) remains nontrivial after base change to \(\mathbb C(V)\).

## Extension over the original cap

The rational map \(V\dashrightarrow B\) is defined on an open subset \(U\subset V\) whose complement has codimension at least two. Indeed, properness of \(B\) extends the map at each codimension-one point of the smooth variety \(V\).

Pulling back (13) gives a connected finite étale double cover \(U'\to U\). Let \(V'\) be the normalization of \(V\) in \(\mathbb C(U')\). The map \(V'\to V\) is finite, of degree two, and étale over \(U\). Since \(V\) is regular and the omitted set has codimension at least two, [purity of the branch locus, Stacks Lemma 58.21.4, tag 0BMB](https://stacks.math.columbia.edu/tag/0BMB), makes it étale everywhere.

This constructs the cover on the original cap; it does not require the rational MRC quotient to be a morphism on \(V\). The cover is connected by the preceding field calculation, and it is smooth and projective because it is finite étale over \(V\).

A complex K3 surface is simply connected. Therefore the restriction of this degree-two étale cover to \(S\) is the disjoint union of two degree-one covers, proving (3). Pulling back \(K_V+S\sim0\) gives (4). The disconnected-boundary theorem used in the propagation note now identifies \(V'\) birationally with a standard \(\mathbb P^1\)-link over its K3 boundary. In particular,

\[
q(V')=0.
\tag{14}
\]

## Unfolding the actual path

Let \(X_0\) be the central fiber of the family under consideration. By [K3 interface propagation](k3-interface-propagation.md), its dual graph is a path, with one-boundary caps at the endpoints and two-boundary K3 links internally. The normalization sequence and \(H^1(S,\mathcal O_S)=0\) show that

\[
h^1(X_0,\mathcal O_{X_0})
=b_1(\Gamma)+\sum_v h^1(V_v,\mathcal O_{V_v}).
\tag{15}
\]

Semistable Du Bois base change identifies the left side with the zero value on the strict smooth fiber. Thus every endpoint cap satisfies (1), as required above.

Suppose first that both endpoint caps are not rationally connected. Replace each endpoint by its connected double cover (2), and take two copies of every internal component. Each endpoint now has two boundary copies, so glue the two lifted chains at both ends using their original boundary identifications. The resulting dual graph is a connected cycle, including the two-edge cycle when there were no original internal components.

These identifications give a finite étale double cover

\[
X'_0\longrightarrow X_0.
\tag{16}
\]

One can check finiteness and étaleness directly: glue the rank-two finite étale algebras on the normalized components through their matching restrictions on the double surfaces. At a strict henselian double-point neighborhood, this algebra is the direct sum of two copies of the original nodal algebra. The equalizer construction is the same as in [the abelian-chain unfolding note](abelian-chain-etale-unfolding.md); it depends on the split boundary covers, not on the boundary being abelian.

If exactly one endpoint is not rationally connected, use its connected cover, two copies of the other endpoint, and two copies of each internal component. This time the dual graph is a connected path whose two endpoints are copies of the original rationally connected cap. The same local construction proves (16).

Because the original degeneration is a given proper algebraic family, the proper henselian finite-étale specialization equivalence [Stacks Theorem 58.9.1, tag 0BQC](https://stacks.math.columbia.edu/tag/0BQC) extends (16) to the family after an étale localization of its base. Finite presentation then descends the cover from the henselization to an étale neighborhood. This produces a cover of the given smoothing, rather than an independently postulated smoothing of \(X'_0\).

## Consequence for the smooth fiber

Every component of \(X'_0\) has irregularity zero. The internal components, including the unfolded endpoint covers, are birational to \(\mathbb P^1\)-bundles over K3 surfaces; the remaining endpoint copies are rationally connected. The normalization sequence consequently gives

\[
h^1(X'_0,\mathcal O_{X'_0})=b_1(\Gamma'),
\tag{17}
\]

where \(\Gamma'\) is the lifted dual graph. The finite étale smooth fiber \(X'_t\) has trivial canonical bundle, and cohomology base change carries (17) to \(X'_t\).

For the cycle, \(q(X'_t)=1\). [Beauville–Bogomolov decomposition, as recalled by Campana, Theorem 2.1](https://smf.emath.fr/download/pdf/1641500#page=4), gives a further finite étale cover by \(K3\times E\) or by an abelian threefold. The former has \((h^{1,1},h^{2,1})=(21,21)\), and the latter has \((9,9)\). Pullback of Hodge cohomology under a finite étale map is injective, so

\[
h^{1,1}(X_t)+h^{2,1}(X_t)\le42.
\tag{18}
\]

For the path, \(q(X'_t)=0\). Serre duality and \(K_{X'_t}\simeq\mathcal O_{X'_t}\) also give \(h^2(X'_t,\mathcal O_{X'_t})=0\), so the new smooth fiber is again strict. Its two endpoint caps are rationally connected. Any uniform Hodge bound proved for that remaining branch descends to \(X_t\) by the same injectivity.

## Scope

The cap reduction uses smoothness of \(V\), its smooth anticanonical K3 boundary, and \(H^1(\mathcal O_V)=0\). The purity argument is the reason it produces an actual étale cover of the original cap despite possible indeterminacy of the MRC quotient.

The unfolding conclusion uses an actual projective algebraic semistable family. It establishes a reduction to rationally connected caps, or the explicit bound (18), without any positivity assumption on the K3 normal classes. It does not bound the rationally connected caps, the total effective normal defect, or the topology of a chain with two such caps.
