# Formality of a transported point and its marked probe

Date: 2026-10-28. Status: exact local algebra and a criterion for using it in the retained actual ideal-kernel sector; new deductions await independent review. No bound for the remaining discriminant order is asserted.

## Result

Let
\[
\Theta:D^b(X)\xrightarrow{\sim}D^b(Y),\qquad M_x=\Theta(\mathcal O_x)
\tag{A1}
\]
be the actual Fourier–Mukai equivalence and transformed point. Set \(V=T_xX\), of dimension three. Then
\[
\boxed{R\operatorname{Hom}_Y(M_x,M_x)
\simeq(\Lambda^\bullet V,\ m_2=\wedge,\ m_n=0\ (n\ne2)).}
\tag{A2}
\]
This augmented \(A_\infty\) quasi-isomorphism follows from an explicit differential graded algebra map, not from the dimensions \((1,3,3,1)\).

The ordinary triple Yoneda product is nonzero:
\[
v_1v_2v_3=v_1\wedge v_2\wedge v_3\in\operatorname{Ext}^3.
\tag{A3}
\]
It is an iterated binary product. It is not the higher multiplication \(m_3\), which can be zero in (A2). The Calabi–Yau trace pairs complementary exterior degrees perfectly.

The associative deformation hull reconstructs \(\widehat{\mathcal O}_{X,x}\simeq\mathbf C[[t_1,t_2,t_3]]\). It does not select an incidence ideal, evaluation map, or discriminant function. Thus the unmarked formal point algebra does not by itself bound the parameter-discriminant order studied in [source-pencil-discriminant.md](source-pencil-discriminant.md).

The precise distinction is:

* An intrinsically nonzero higher obstruction class of the unmarked point algebra would contradict (A2).
* A higher operation involving a marked probe, module, bimodule, or evaluation morphism need not vanish after the pure point algebra has been made formal.
* To constrain the geometric discriminant, one must identify its relevant coefficient with an invariant of the first kind, or control the additional marked module data.

That identification does not follow merely from full faithfulness, the nonzero triple product, or smoothness of ordinary point moduli.

## The differential graded formality proof

Choose formal coordinates
\[
R=\widehat{\mathcal O}_{X,x}\simeq\mathbf C[[t_1,t_2,t_3]],
\qquad \mathfrak m=(t_1,t_2,t_3),\qquad k=R/\mathfrak m.
\]
Let
\[
K=(R\otimes\Lambda(e_1,e_2,e_3),d),
\qquad |e_i|=-1,\qquad d=\sum_i t_i\iota_i,
\tag{A4}
\]
be the Koszul resolution of \(k\), with \(\iota_i\) contraction by the \(i\)-th basis vector. The coordinates form a regular sequence, so \(K\to k\) is a free resolution. See the [Koszul construction][koszul].

In \(\operatorname{End}_R(K)\), each \(\iota_i\) has degree one. The differential is graded commutator with \(d\), and
\[
[d,\iota_i]=0,\qquad
\iota_i\iota_j+\iota_j\iota_i=0,\qquad
\iota_i^2=0.
\tag{A5}
\]
Consequently
\[
\Lambda^\bullet V\longrightarrow\operatorname{End}_R(K),
\qquad v_i\longmapsto\iota_i
\tag{A6}
\]
is a strict unital map of differential graded \(\mathbf C\)-algebras, with zero differential on its source.

Compose it with the quasi-isomorphism of complexes
\(\operatorname{Hom}_R(K,K)\to\operatorname{Hom}_R(K,k)\)
induced by augmentation. The target has zero differential. Products of distinct contractions map, with Koszul signs, to the basis dual to the exterior basis of \(K\). They induce the usual Ext basis in every degree. Thus (A6) is a quasi-isomorphism.

Restriction to an affine neighborhood, localization, and completion do not change the derived endomorphisms of the point: its derived Hom sheaves have finite-length support, and completion is flat. An actual Fourier–Mukai functor has its standard differential graded lift. Full faithfulness makes its Hom-complex map a quasi-isomorphism, since it induces an isomorphism on every Ext group. This transports the full local point algebra to \(R\operatorname{Hom}_Y(M_x,M_x)\).

A primary statement of exactly this conclusion is [Efimov–Lunts–Orlov II, Example 15.3, printed p. 49][elo]. The explicit map above proves formality rather than inferring it from that example's dimensions.

## Yoneda multiplication, the trace, and cyclicity

A Calabi–Yau volume form identifies \(\Lambda^3V\) with \(\mathbf C\). The Serre pairing becomes
\[
\langle a,b\rangle=\operatorname{tr}(a\wedge b),
\qquad |a|+|b|=3.
\tag{A7}
\]
It is a nondegenerate graded Frobenius pairing. For a basis,
\[
\operatorname{tr}\bigl(m_2(m_2(v_1,v_2),v_3)\bigr)\ne0.
\tag{A8}
\]

The exterior algebra with this trace is strictly cyclic. In this local geometric case one can obtain a compatible cyclic formal model without invoking a general cyclic-formality implication. A formal volume form
\(a(t)\,dt_1\wedge dt_2\wedge dt_3\)
can be made constant by integrating the unit \(a\) formally in \(t_1\); the coordinate change has invertible Jacobian. The resulting Calabi–Yau germ is standard formal three-space.

Realize that germ as the germ of a canonical bundle of a smooth surface at a point of the zero section. [Segal, Theorem 4.2][segal] identifies the point algebra there with the three-dimensional cyclic completion of the surface point algebra. The latter is formal by the two-dimensional Koszul calculation; its cyclic completion is (A2) with (A7). This concerns the geometric Calabi–Yau trace. No general claim that associative formality trivializes every separately specified chain-level cyclic enhancement is used.

The alternating tensor (A8) requires no nonzero higher \(m_n\). Nor is a symmetric parameter discriminant the symmetric part of the point Yoneda product:
\[
m_2(v,w)+m_2(w,v)=0\qquad(v,w\in V).
\tag{A9}
\]
The source node Hessian, parameter discriminant Hessian, and exterior Yoneda tensor cannot be identified from their dimensions.

## The associative hull and ordinary commutative point moduli

For a local augmented associative Artin algebra \(B\), with augmentation ideal \(\mathfrak n\), a Maurer–Cartan element is
\(\alpha=\sum_i v_i\otimes a_i\), \(a_i\in\mathfrak n\).
Equation (A2) gives
\[
\alpha^2=\sum_{i<j}v_i\wedge v_j\otimes
(a_ia_j-a_ja_i)=0.
\tag{A10}
\]
The parameters must commute. Gauge acts by simultaneous conjugation by units congruent to one. With a chosen rank-one trivialization, the degree-zero hull is
\[
\mathbf C\langle\!\langle t_1,t_2,t_3\rangle\!\rangle/
([t_1,t_2],[t_1,t_3],[t_2,t_3])
\simeq\mathbf C[[t_1,t_2,t_3]].
\tag{A11}
\]
This also follows directly by describing a deformation as a right \(B\)-free rank-one module with a left \(R\)-action.

The full dual-bar statement is [Efimov–Lunts–Orlov II, Theorem 15.2 and Example 15.3][elo]: its derived deformation pseudo-functor is controlled by the dual bar algebra of the minimal model; for the regular point this hull has cohomology only in degree zero, the completed local ring. [Segal, Theorem 2.14][segal] gives reconstruction of the completed augmented algebra from Ext with all its \(A_\infty\) operations.

The ring (A11) is not free or formally smooth as an associative algebra. There are noncommutative lifting obstructions. For example, put
\(B_0=\mathbf C[\epsilon,\delta]/(\epsilon,\delta)^2\).
Let \(B_1\) be the associative algebra generated by \(\epsilon,\delta\), modulo their squares and all words of length three. The kernel of \(B_1\to B_0\) is spanned by \(\epsilon\delta,\delta\epsilon\). The commuting pair in \(B_0\) has no commuting lift: adding kernel terms cannot change the commutator \(\epsilon\delta-\delta\epsilon\).

For commutative Artin bases, all commutators vanish automatically, so the classical point moduli are formally smooth of dimension three. That alone would not determine the associative Yoneda algebra. Conversely, concentration of the associative dual-bar hull in degree zero does not make \(\operatorname{Ext}^2\) and \(\operatorname{Ext}^3\) vanish: derived associative mapping spaces and automorphisms retain that information.

In cyclic-potential notation, the formal point has the cubic cyclic word
\[
W=t_1t_2t_3-t_1t_3t_2
\tag{A12}
\]
up to nonzero normalization. Its cyclic derivatives are the commutators. On commuting parameters it is zero. This word records (A7)–(A10), not a variable scalar discriminant of the incidence family.

## What formality does to an intrinsic Massey obstruction

A minimal model can be chosen with every \(m_n\), \(n\ge3\), zero. A nonzero coefficient in another transferred model is not therefore an invariant: an \(A_\infty\) change of model can remove it.

The corresponding Massey statement is that a defined higher product cannot be intrinsically nontrivial in the sense of excluding zero. Its indeterminacy set need not consist only of zero. A triple Massey product of independent tangent classes is generally not even defined, because their adjacent binary exterior products are nonzero.

**Intrinsic obstruction criterion.** Suppose a discriminant coefficient is identified naturally under quasi-isomorphisms with a higher obstruction class of the augmented endomorphism algebra of \(M_x\) alone. If its nonvanishing would require an unavoidable \(m_n\), \(n\ge3\), or a Massey product not containing zero, that coefficient must vanish.

This criterion may disprove a proposed categorical identification rather than exclude a geometric configuration. A degree bound requires a separate proof that the relevant discriminant coefficient has that intrinsic interpretation.

## Marked functions retain arbitrary order

Keep \(R=\mathbf C[[t_1,t_2,t_3]]\), its volume, and \(E\simeq\Lambda V\) fixed. Mark
\[
f_n=t_1^n,\qquad
B_n=\operatorname{Cone}(R\xrightarrow{f_n}R)
\simeq R/(t_1^n),\qquad n\ge2.
\tag{A13}
\]
The pairs \((R,f_n)\) have different maximal-ideal orders, invariant under formal coordinate changes, and \(B_n\) retains \(n\) in its annihilator. The unmarked point algebra and trace are identical.

Under completed Koszul duality, the module corresponding to \(R\) is the augmentation \(E\)-module, up to the dimension-three shift; its derived endomorphism ring is \(R\). Thus \(f_n\) is a marked morphism of a fixed module in \(D(E)\). Its cone retains \(n\) although \(E\) has no higher multiplication.

Indeed, \(\operatorname{Hom}_R(K,R)\) has cohomology \(k[-3]\). Multiplication by \(f_n\in\mathfrak m\) induces zero on that cohomology, but is not zero after retaining the full \(E\)-module structure. A marked derived morphism or its higher module structure carries the coefficient that ordinary cohomology misses.

This is not an example of a compact Calabi–Yau ideal-kernel equivalence. Its exact implication is that unmarked point formality, even with the trace, cannot bound arbitrary additional marked functions or module morphisms. Restrictions imposed by the actual kernel must be established separately.

## The actual evaluation data is a marked module

For \(y\in Y\), put
\[
B_y=\Theta^{-1}(\mathcal O_y),\qquad
\mathcal N_{x,y}=R\operatorname{Hom}_Y(M_x,\mathcal O_y)
\simeq R\operatorname{Hom}_X(\mathcal O_x,B_y).
\tag{A14}
\]
Precomposition makes this a right module over
\(E_x=R\operatorname{Hom}_Y(M_x,M_x)\).
The point algebra fixes the completed source ring; the module records the additional marked probe on that formal neighborhood.

Postcomposition gives the left action of
\(E_y=R\operatorname{Hom}_Y(\mathcal O_y,\mathcal O_y)\).
Thus there is a mixed \(A_\infty\) bimodule. Both pure point algebras may be formal while its mixed operations remain nonzero. Strictifying the pure algebras transfers the remaining data into the module; it does not delete it.

For the actual kernel,
\[
\mathcal N_{x,y}\simeq
\bigl(Lj_y^*Lj_x^*I_{\mathcal Z}\bigr)^\vee
\tag{A15}
\]
as complexes of vector spaces, with their enhancement carrying infinitesimal actions. Variation in \(y\), together with the marked inclusion
\[
I_{\mathcal Z}\longrightarrow\mathcal O_{X\times Y},
\tag{A16}
\]
specifies the incidence and its discriminant. A single fiber complex or its dimensions does not specify that variation or inclusion.

Likewise, the intrinsic torsion sequence
\[
0\to T\to M_x\to I_C(-S)\to0
\tag{A17}
\]
is a marked diagram. Its endpoints and maps need not become formal because the middle object's endomorphism algebra is formal. The established extension-space bounds remain valid, but they do not bound the orders of all mixed operations.

## The concrete next criterion

A categorical route to the remaining pencil problem requires one of these additional steps.

1. Identify the discriminant or its symbolic jet with a quasi-isomorphism-invariant obstruction of \(E_x\) alone. Then (A2) applies; the alternating source product must still be distinguished from the symmetric target-normal Hessian.
2. Identify it with a mixed operation of (A14) or (A17), and uniformly bound the relevant arity or marked-function order.
3. Recover a bounded formal presentation of the marked evaluation module from actual orthogonality and kernel equations. A uniform discriminant-order bound could then be used in the [symbolic-jet theorem](source-pencil-discriminant.md#result).

The calculation proves full point formality and completed-ring reconstruction. It locates where the discriminant can retain high order after formality. It neither constructs that behavior in the retained compact ideal-kernel sector nor proves a uniform bound for its actual marked modules.

[koszul]: https://stacks.math.columbia.edu/tag/0621
[elo]: https://arxiv.org/pdf/math/0702839
[segal]: https://arxiv.org/pdf/math/0702539
