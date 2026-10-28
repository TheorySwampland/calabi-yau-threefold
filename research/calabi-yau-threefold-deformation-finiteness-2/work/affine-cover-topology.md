# Affine cover topology and the multiplicity obstruction

Date: 2026-10-28. Status: precise topological implication, an actual projective lens-space example, an actual monodromy counterexample to an unqualified implication, and a compactification obstruction. No unbounded family of smooth projective strict Calabi–Yau threefolds is constructed.

The exact class is that of [Atlas #56](../input/56-calabi-yau-threefold-deformation-finiteness.md): smooth connected projective complex threefolds with \(K_X\simeq\mathcal O_X\) and \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\). Simple connectedness is not assumed. In this note a skeleton is the essential skeleton, or a specified dual complex identified with it; a formal integral affine manifold is not treated as an algebraic degeneration.

## Main consequence

Let a projective degeneration over a complex disk have smooth connected strict Calabi–Yau general fiber \(X_t\), and let a normal model have central Cartier divisor

\[
\mathcal X_0=\sum_i N_iD_i,\qquad
g=\gcd_iN_i.
\]

Assume that its reduced support is a dlt boundary, and write \(B\) for its dual complex. This includes good minimal dlt models, whose dual complexes are essential skeleta. Then, with base points understood, the image \(I\) of \(\pi_1(X_t)\) in \(\pi_1(B)\) is normal and

\[
\pi_1(B)/I
\quad\text{is cyclic of order dividing }g.
\tag{1}
\]

In particular, if \(B\) is a lens space with \(\pi_1(B)=\mathbb Z/m\), and

\[
e(X_t)=\exp H_1(X_t,\mathbb Z),
\]

then

\[
\boxed{m\mid g\,e(X_t).}
\tag{2}
\]

The exponent is finite because projectivity and \(H^1(\mathcal O_{X_t})=0\) imply \(b_1(X_t)=0\). For a reduced model, or merely \(g=1\), this sharpens to

\[
H_1(X_t,\mathbb Z)\twoheadrightarrow\mathbb Z/m,
\qquad m\mid e(X_t).
\tag{3}
\]

Consequently, actual projective degenerations with reduced central fiber and lens spaces of unbounded order would disprove deformation finiteness. The same holds if the multiplicity gcd is uniformly bounded. Unbounded lens order without control of \(g\) does not imply unbounded topology of the smooth fibers.

This distinction is substantive: the two explicit quintic constructions below have the same lens-space skeleton, but one has \(\pi_1(X_t)=\mathbb Z/5\), while the other has simply connected smooth fibers and \(g=5\).

## Proof of the topological comparison

[Kollár–Xu, arXiv:1503.08320v2, Lemma 26 and §34](https://arxiv.org/pdf/1503.08320v2) supply the comparison

\[
\pi_1(\mathcal X\setminus\mathcal X_0)
\twoheadrightarrow
\pi_1(\mathcal X)
\simeq
\pi_1((\mathcal X_0)_{\mathrm{red}})
\twoheadrightarrow
\pi_1(B).
\tag{4}
\]

For simple normal crossings, the last map is the usual dual-complex map; Lemma 26 says it is an isomorphism if the irreducible components are simply connected. Their §34 uses the comparison for dlt Calabi–Yau degenerations. In the dlt setting, one can work with the comparison used there or with a resolution and the corresponding homotopy-equivalent dual complex.

Put \(E=\mathcal X\setminus\mathcal X_0\). The proper smooth fibration over the punctured disk gives

\[
\pi_1(X_t)\longrightarrow\pi_1(E)
\longrightarrow\pi_1(\Delta^*)=\mathbb Z\longrightarrow1.
\tag{5}
\]

Let \(q:\pi_1(E)\twoheadrightarrow\pi_1(B)\) be (4). The image of \(\pi_1(X_t)\) is normal in \(\pi_1(E)\), so \(I=q(\pi_1(X_t))\) is normal in \(\pi_1(B)\), and the quotient is cyclic.

At a general smooth point of \(D_i\), choose a transverse coordinate \(z\). Locally

\[
t=u z^{N_i}
\]

for a unit \(u\). A meridian around \(D_i\) has image \(N_i\in\mathbb Z\) under (5), but is null-homotopic in \(\mathcal X\), because it bounds the transverse disk. It therefore dies under \(q\). All \(N_i\) vanish in the cyclic quotient, proving (1).

If \(\pi_1(B)=\mathbb Z/m\), put \(d=|\pi_1(B)/I|\). Then \(d\mid g\), and \(I\simeq\mathbb Z/(m/d)\) is a quotient of \(\pi_1(X_t)\), hence of its abelianization. Thus \(m/d\mid e(X_t)\), proving (2). When \(g=1\), (4) is surjected onto by the fiber group itself. Equivalently, a smooth multiplicity-one point gives a local section over the whole disk; its base loop bounds a disk in the total space.

There is no assertion here that \(\pi_1(X_t)\to\pi_1(B)\) is generally injective. Nor is the topological Berkovich fundamental group silently identified with the complex fundamental group of a smooth fiber: (4)–(5) are the comparison being used.

When \(g=1\), the quotient in (3) also gives

\[
\mathbb Z/m\hookrightarrow
\operatorname{Tor}H^2(X_t,\mathbb Z)
\]

by the universal coefficient theorem, or equivalently by dualizing finite abelian groups. This is torsion in \(H_1\) and \(H^2\), not the \(H^3\)-torsion that occurs in the [nodal transition calculation](nodal-period-index.md).

The smooth fibers in any chain of the families allowed by Atlas #56 have the same integral homology, by proper smooth local triviality and connectedness of the base. Hence unbounded \(e(X_t)\) separates deformation classes.

## What the sphere theorem actually assumes

[Kollár–Xu, §6(1), Question 7 and Proposition 8](https://arxiv.org/pdf/1503.08320v2) use “strict” to include **simple connectedness**, in addition to the vanishing of intermediate coherent cohomology. For a reduced dlt degeneration with maximal-dimensional dual complex, their Proposition 8 gives a sphere in relative dimension at most three.

Their simple-connectedness assumption is stronger than the exact Atlas hypothesis. It cannot be removed using \(H^1(\mathcal O_X)=0\): that only makes the abelianization finite. Thus Proposition 8 does not give an \(S^3\)-only conclusion for the present problem. Neither does it give an \(S^3/\{\pm1\}\)-only conclusion.

[Nicaise–Xu, arXiv:1307.4041v2, Theorem 3.3.3 and §4](https://arxiv.org/html/1307.4041) identify minimal-model and essential skeleta and establish their pseudomanifold and rational-cohomology properties in the stated scopes. A rational homology three-sphere can have cyclic first-homology torsion of any order at the level of topology. These properties alone do not bound that torsion. Likewise, a sphere statement after a finite base change does not imply a sphere statement for the skeleton before that base change.

This is a new distinction relative to the retained [metric-skeleton note](../../calabi-yau-threefold-deformation-finiteness/work/metric-skeleton.md), which concerns rational sphere topology and the comparison with the original polarized affine cells.

## An actual projective lens-space degeneration

Let \(\zeta\) be a primitive fifth root of unity, use coordinates \(x_0,\ldots,x_4\) on \(\mathbb P^4\), and write

\[
P=x_0x_1x_2x_3x_4,\qquad
F=\sum_{i=0}^4x_i^5,\qquad
Q_s=\{P+sF=0\}.
\tag{6}
\]

Let \(a(x)_i=x_{i+1}\), with indices modulo five. The cyclic group \(G=\langle a\rangle\simeq\mathbb Z/5\) acts on the family **over the unchanged base** \(s\).

For \(s\ne0\), a singular point would have every \(x_i\ne0\); otherwise a nonzero coordinate gives a nonzero Fermat derivative. The gradient equations then imply

\[
x_i^5=-P/(5s),\qquad (5s)^5=-1.
\]

Thus the general fiber is smooth, and all fibers with \(0<|s|<1/5\) are smooth. The fixed points in projective space of any nonidentity element of \(G\) are the five eigenvectors of the five-cycle. After scaling, each has \(P=1\) and \(F=5\); it belongs to (6) only for \(s=-1/5\). Hence \(G\) acts freely on the entire family over \(|s|<1/5\), including the central fiber.

The quotient \(X_s=Q_s/G\) is smooth projective for \(s\ne0\). The five-cycle has determinant \(+1\), and the polynomial in (6) is invariant, so the residue holomorphic three-form is invariant. It descends to a nowhere vanishing form on \(X_s\). Trace splitting gives \(H^1(\mathcal O_{X_s})=H^2(\mathcal O_{X_s})=0\). Lefschetz simple connectedness of a smooth quintic and the free quotient give

\[
\pi_1(X_s)=G=\mathbb Z/5.
\tag{7}
\]

The closure of (6) has central fiber the five coordinate hyperplanes. The precise model input is [Mazzon–Pille-Schneider, arXiv:2110.04223v2, §§3.1–3.2](https://arxiv.org/html/2110.04223v2#S3.SS1): the product-plus-polynomial model is minimal dlt, its canonical bundle is trivial, and its dual complex is the boundary of the four-simplex. Their needed local conditions hold for the Fermat polynomial: its restriction to every positive-dimensional coordinate stratum is smooth, and it does not vanish at coordinate points. At singular points the same local binomial models \(xy=sw\) or \(xyz=sw\) occur. Thus

\[
\operatorname{Sk}(Q_{\mathbb C((s))})
\simeq_{\mathrm{PL}}\partial\Delta^4\simeq S^3.
\]

The action on \(\partial\Delta^4\) is free. Indeed, a point fixed by a nontrivial five-cycle has all five barycentric coordinates equal, so lies in the interior of \(\Delta^4\), not its boundary.

To take the dual complex of a dlt quotient, first take the equivariant stratal barycentric modification. This removes identifications between vertices of one simplex. [Brown, arXiv:2407.20400v1, Propositions 2.1–2.2](https://arxiv.org/pdf/2407.20400v1) give the resulting dlt quotient and identify its dual complex with the quotient of the original complex. The modifications are log crepant; if a good \(\mathbb Q\)-factorial model is required, take a dlt modification. The dual PL type is unchanged.

Radial projection identifies \(\partial\Delta^4\), equivariantly, with the unit sphere of

\[
W=\{(u_0,\ldots,u_4)\in\mathbb R^5:\ \sum u_i=0\}.
\]

The real representation \(W\) splits into the two rotation planes with characters \(\zeta\) and \(\zeta^2\). Therefore its sphere quotient is

\[
S^3/\bigl((z_1,z_2)\mapsto(\zeta z_1,\zeta^2z_2)\bigr)
=L(5,2),
\tag{8}
\]

up to the conventional orientation choice. The quotient essential skeleton is consequently \(L(5,2)\). Its order agrees with the actual smooth-fiber group in (7).

The original quotient central fiber is reduced and has multiplicity-one smooth points, although it has self-intersections before stratal modification. Subsequent stratal modifications can introduce multiplicities, but retain gcd one. Thus this example lies on the torsion-transfer side of (2). It rules out an unrestricted \(S^3\)-or-\(\mathbb {RP}^3\) classification in the Atlas class. It supplies only order five, not an unbounded sequence.

## An actual monodromy lens space with simply connected fibers

A small change in the same construction shows why the multiplicity factor in (2) is indispensable. Set

\[
F_\chi=\sum_{i=0}^4\zeta^i x_i^5,\qquad
\widetilde{\mathcal Q}
=\{P+sF_\chi=0\}.
\tag{9}
\]

Now \(F_\chi(a x)=\zeta^{-1}F_\chi(x)\), so

\[
(x,s)\longmapsto(a x,\zeta s)
\tag{10}
\]

acts on the total family. Take its quotient \(\mathcal Y\) over the base coordinate \(t=s^5\).

This action is free on the total space near \(s=0\): a fixed point of a nonidentity element would have \(s=0\) and be a projective eigenvector of the five-cycle, but such an eigenvector has \(P\ne0\). The quotient map \(\widetilde{\mathcal Q}\to\mathcal Y\) is therefore finite étale, even though the induced map on bases is ramified.

For a chosen \(t\ne0\), the inverse image consists of the five quintics \(Q_{\zeta^j s}\). The group permutes these five components transitively, with trivial stabilizer of any one component. Consequently

\[
Y_t\simeq Q_s,
\qquad
\pi_1(Y_t)=1.
\tag{11}
\]

The smoothness and stratum-transversality checks are the same as for (6), since all coefficients of \(F_\chi\) are nonzero. These are actual projective strict Calabi–Yau fibers.

At a general point of a coordinate component of \(\widetilde{\mathcal Q}_0\), \(s\) is a uniformizer. Since the total-space quotient is étale, and \(t=s^5\), the central Cartier divisor on \(\mathcal Y\) is

\[
\mathcal Y_0=5D,
\tag{12}
\]

where \(D\) is its reduced support. Thus \(g=5\); this is not a reduced degeneration.

For completeness, the minimal-model claim respects this ramification. The pair upstairs with reduced boundary has trivial logarithmic canonical bundle. A local trivialization is

\[
\Omega_s\wedge\frac{ds}{s},
\]

where \(\Omega_s\) is the residue three-form. Under (10), both the equation and \(\Omega_s\) are invariant, and \(ds/s\) is invariant. Hence this logarithmic form descends. Equivalently, finite étaleness gives

\[
K_{\widetilde{\mathcal Q}}
+(\widetilde{\mathcal Q}_0)_{\mathrm{red}}
=q^*(K_{\mathcal Y}+D).
\]

After equivariant stratal modification and dlt modification, the quotient is a minimal dlt model with the quotient dual complex. The base action \(s\mapsto\zeta s\) does not change valuation weights, while \(a\) cyclically permutes the five central components. Therefore

\[
\operatorname{Sk}(Y_{\mathbb C((t))})\simeq L(5,2).
\tag{13}
\]

The degree-five base change \(t=s^5\), followed by normalization, recovers (9) on the generic fiber and the sphere skeleton. Equations (11)–(13) realize exactly the extra cyclic quotient in (1): the entire skeleton group comes from the base loop, and (2) reads \(5\mid5\cdot1\).

Thus even an actual projective essential skeleton can have nontrivial fundamental group while its complex smooth fibers are simply connected. An unbounded-order construction must preserve the relevant lens topology after reduced semistable modeling, or control the multiplicity gcd directly.

## The proper log Calabi–Yau compactification obstruction

There is a genuine bounded-order theorem in a different scope. [Moraga, arXiv:2106.15019v3, Theorem 2 and Corollary 1, especially the proof in §5](https://arxiv.org/html/2106.15019) imply that for proper log Calabi–Yau pairs of fixed dimension whose dual complex has dimension at least two, the fundamental group of that dual complex has bounded order. Theorem 2 bounds the effective finite group action on a dual complex; the corollary applies it to the lifted universal cover. The dimension restriction here avoids the circle case. [Mauri–Moraga, *Birational complexity and dual complexes*, §1.6(3)](https://doi.org/10.1112/plms.70073) records this consequence.

It follows immediately that if the skeleton \(B\) of a threefold degeneration is PL-homeomorphic to the dual complex of the boundary of **any proper log Calabi–Yau fourfold pair**, then

\[
|\pi_1(B)|\le c(4).
\tag{14}
\]

In particular, a lens-space construction with unbounded order cannot admit such identifications or log crepant compactifications. This is an obstruction to a broad globalization mechanism, independent of any particular triangulation.

A family proper over a disk is not proper over \(\mathbb C\). Relative triviality of its canonical class does not supply the proper pair needed in (14). Applying the theorem to the individual proper components of the central fiber bounds their dual complexes, which are links in \(B\); it does not bound the global fundamental group obtained by gluing those links.

The quintic pencil does have the requisite compactification. Its total space \(\overline{\mathcal Q}\subset\mathbb P^4\times\mathbb P^1\) has bidegree \((5,1)\), so adjunction gives

\[
K_{\overline{\mathcal Q}}\simeq\mathcal O(0,-1)|_{\overline{\mathcal Q}},
\qquad
K_{\overline{\mathcal Q}}+\overline{\mathcal Q}_0\sim0.
\tag{15}
\]

The local model at the central fiber is dlt as above; the other singular fibers of the Fermat pencil have smooth total space, and the fiber at infinity is smooth. The constant-base cyclic action is free in codimension one on the total pencil, so the quotient is a proper log Calabi–Yau pair with the lens-space dual complex. Thus the concrete example is fully consistent with (14), and this construction cannot produce unbounded lens order in fixed dimension.

A simple conditional numerical version explains the obstruction. Suppose a compactification over \(\mathbb P^1\) has connected fibers and

\[
K_{\overline{\mathcal X}/\mathbb P^1}\sim_{\mathbb Q}f^*\lambda,
\]

with a reduced fiber \(D_0=f^*(0)\). Then

\[
K_{\overline{\mathcal X}}+D_0
\sim_{\mathbb Q}
f^*(K_{\mathbb P^1}+\lambda+[0]).
\]

A one-fiber log Calabi–Yau compactification of this form requires \(\deg\lambda=1\). Adding an effective boundary supported on other whole fibers requires \(\deg\lambda\le1\). For a general canonical bundle formula one must also retain its discriminant and moduli contributions; the displayed formula is only the explicitly assumed special case. A formal Gross–Siebert smoothing has no automatic compactification with these properties.

## Finite cover and the exceptional quotient class

For an actual projective simple normal crossing toric central fiber, all strata are proper toric varieties, so their higher coherent cohomology vanishes. [Kollár–Xu, Lemma 25](https://arxiv.org/pdf/1503.08320v2) therefore identifies coherent cohomology of the central fiber with complex cohomology of its dual complex. Lemma 26 also identifies its fundamental group with that of the dual complex because the toric components are simply connected.

A cellular cover of the dual complex can, in this setting, be realized by copying the components and their incidence gluing. To use it as a cover of the algebraic degeneration, one must obtain a finite étale morphism of the central schemes and extend it over the proper formal family. These are genuine descent and algebraization requirements, especially for self-intersecting or non-simple Gross–Siebert central fibers. The topological argument (4)–(5) already proves the cyclic quotient needed for (2), so no unproved algebraization of a cellular cover is needed for that conclusion.

The Beauville decomposition issue does not invalidate (2). The Atlas conditions allow infinite fundamental group: finite étale covers can be abelian threefolds or products of a K3 surface with an elliptic curve. These are the type A and type K cases. Their abelianization on the original strict threefold is nevertheless finite, since its \(H^1(\mathcal O)\) vanishes. Thus reduced lens-space orders cannot grow on a fixed such smooth fiber or deformation class.

[Hashimoto–Kanazawa, *Calabi–Yau threefolds of type K (I): Classification*, arXiv:1409.7601v3, Theorem 1.2](https://arxiv.org/pdf/1409.7601v3) complete the classification of the infinite-fundamental-group case, building on Oguiso–Sakurai: there are fourteen deformation classes, six of type A and eight of type K. Their exact projective \(K_X\simeq\mathcal O_X\), \(H^1(\mathcal O_X)=0\) hypothesis is the present class; Serre duality supplies \(H^2(\mathcal O_X)=0\). This provides a separate finite collection of deformation classes for the exceptional cover class, rather than a reason to assume all strict threefold groups are finite.

For a general spherical spaceform group \(G\), bounded abelianization does not bound \(|G|\). If the smooth fiber has finite fundamental group, (1) gives

\[
|G|\le g\,|\pi_1(X_t)|.
\]

If it has infinite fundamental group, an arbitrarily large finite quotient need not distinguish its deformation class. The cyclic lens-space mechanism is stronger precisely because its entire group is seen by the fixed finite abelianization.

## Research consequence

The route now has an actual algebraic test case and two necessary escape conditions. To obtain a deformation-infinite sequence from lens spaces, one needs projective strict Calabi–Yau degenerations with unbounded lens order, bounded multiplicity gcd, and no proper log Calabi–Yau fourfold compactification preserving the dual PL type. A relative or formal smoothing theorem, a triangulated lens space, and rational sphere cohomology alone do not provide these conditions.

The remaining construction problem is not the topological transfer: it is realizing such lens spaces by compact projective degenerations after controlling both multiplicity and compactification. No such unbounded realization is established here.
