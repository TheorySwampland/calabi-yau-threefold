# Arithmetic data and rigid geometric realization

Date: 2026-10-28. Status: a precise integral-period obstruction and an arithmetic reduction, awaiting independent review. No infinite family of actual rigid Calabi–Yau threefolds is constructed.

## Result

Here \(\mathcal C\) is the exact smooth projective strict Calabi–Yau class in the [input](../input/56-calabi-yau-threefold-deformation-finiteness.md), with its stated smooth deformation relation.

The arithmetic route does not presently give an unbounded sequence of complex rigid CY3s. Two gaps must be retained. Rigidity supplies descent to some number field, whereas the weight-four modularity theorem used below assumes a model over \(\mathbf Q\). Even after a rational modular or Hodge structure has been fixed, its integral polarized realizations need not be finite.

The second issue has an explicit rank-two example: one polarized rational CM Hodge structure of type \((3,0)+(0,3)\) admits infinitely many pairwise nonisomorphic unimodular integral polarized Hodge structures. Their Hodge endomorphism orders have different discriminants. Thus the finite CM-newform list, even supplemented by a rational Hodge identification, cannot itself bound the integral period data of geometric realizations.

This is a realization obstruction for a proposed argument, not a counterexample to geometric finiteness. No claim is made that the abstract lattices constructed below occur as the third cohomology of rigid CY3s.

## Descent and the correct counting problem

Let \(X\in\mathcal C\) satisfy \(h^{2,1}(X)=0\). Contraction with a volume form gives

\[
H^1(X,T_X)\simeq H^{2,1}(X)=0.
\]

Therefore its local deformation germ is a point. In a smooth projective family containing \(X\), every sufficiently nearby fiber is isomorphic to \(X\); connectedness then makes the family isotrivial as a family of complex isomorphism classes. Consequently the exact smooth deformation class of a rigid member contains only its complex isomorphism class. An infinite sequence of pairwise nonisomorphic rigid members would answer the original problem negatively, but changing an arithmetic model of one complex variety does not do so.

Every such rigid projective \(X\) has a model over a number field. One direct argument uses a sufficiently positive very ample line bundle and its Hilbert point. Abstract deformations vanish, and the two coherent-cohomology vanishings in the definition of \(\mathcal C\) let the polarization extend uniquely. Taking a high enough power makes its sections extend as well. Thus the projective-linear orbit is locally open in the relevant Hilbert scheme: nearby polarized embedded varieties differ only by their projective coordinates. Hilbert schemes are defined over \(\mathbf Q\), and \(\overline{\mathbf Q}\)-points are Zariski dense in each of their complex geometric components. The nonempty open orbit therefore contains a point over \(\overline{\mathbf Q}\). Its finitely many defining coefficients lie in a number field, and its complex fiber is isomorphic to \(X\).

This proves existence of a field of definition. It gives neither a bound on its degree nor descent to \(\mathbf Q\).

## What modularity and CM finiteness say

[Gouvêa–Yui, *Rigid Calabi–Yau threefolds over Q are modular*, arXiv:0902.1466v3, Theorem 3](https://arxiv.org/pdf/0902.1466v3#page=8), proves that the third étale cohomology of a rigid CY3 defined over \(\mathbf Q\) is attached to a weight-four modular form. Its rational Frobenius traces give rational Fourier coefficients. The paper's Definition 1 uses the same strict Calabi–Yau conditions as the input. This statement concerns Galois representations; an integral Betti-Hodge identification is additional information.

[Schütt, *CM newforms with rational coefficients*, arXiv:math/0511228v5](https://arxiv.org/pdf/math/0511228v5), Theorems 2.1 and 2.4, gives unconditional finiteness up to twisting in weight four. The corresponding Hecke characters have infinity type three, and their imaginary quadratic fields have ideal-class-group exponent dividing three. The conditional ERH clause in the general-weight theorem is unnecessary for weight four. The finite theorem does not imply that every entry has a rigid geometric realization, and it does not cover arbitrary number fields or the non-CM sector.

A Galois twist of a variety is geometrically trivial by definition: after extending to an algebraic closure, the twisted variety is isomorphic to the original one. In particular it has the same complex period and intersection data. Twisting a modular form does not itself construct such a geometric twist. [Gouvêa–Yui, §4](https://arxiv.org/pdf/0902.1466v3#page=9), separates the realization question from this geometric twisting question. Unbounded conductors, discriminants of fields of definition, or infinitely many equations for geometric twists cannot serve as complex distinguishing invariants.

Nor should a modularity theorem be reversed without an actual realization theorem. A rank-two summand of the cohomology of a higher-dimensional or nonrigid variety is not automatically the whole \(H^3\) of a smooth rigid CY3.

## Fixed rational data with unbounded integral period

**Proposition.** Fix an imaginary quadratic field \(K\). There are infinitely many pairwise nonisomorphic integral polarized Hodge structures of rank two and type \((3,0)+(0,3)\), all with unimodular alternating polarization, whose polarized rational Hodge structures are isomorphic.

**Proof.** Write \(\mathcal O_K=\mathbf Z+\mathbf Z\omega\), with \(\operatorname{Im}\omega>0\), and set \(V=K\) as a rational vector space. The two embeddings of \(K\) into \(\mathbf C\) define the two conjugate Hodge lines. Give them types \((3,0)\) and \((0,3)\). Let \(Q_1\) be the alternating rational form with value \(\pm1\) on the ordered basis \((1,\omega)\), choosing the sign that satisfies the weight-three Hodge–Riemann positivity condition.

For every positive integer \(m\), put \(f=m^2\) and define

\[
\Lambda_f=\mathbf Z+f\mathbf Z\omega=\mathbf Z+f\mathcal O_K,
\qquad Q_f=\frac1fQ_1.
\tag{1}
\]

The Gram matrix of \(Q_f\) on \((1,f\omega)\) is \(\pm\begin{pmatrix}0&1\\-1&0\end{pmatrix}\). Hence \(Q_f\) is integral and unimodular. Positive rescaling preserves Hodge–Riemann positivity. Multiplication by \(m\) is a rational Hodge isomorphism satisfying

\[
Q_f(mx,my)=\frac{m^2}{f}Q_1(x,y)=Q_1(x,y).
\tag{2}
\]

Thus all these polarized rational Hodge structures are isomorphic.

Equivalently, transport the lattices back by multiplication by \(m^{-1}\). Then

\[
L_m=m^{-1}\Lambda_{m^2}
=m^{-1}\mathbf Z+m\mathbf Z\omega
\subset (V,Q_1)
\tag{2a}
\]

are all unimodular integral lattices in the same fixed rational Hodge space with the same fixed polarization.

The rational Hodge endomorphism algebra is \(K\): an endomorphism preserving both Hodge lines commutes with the regular action of \(K\), whose rational centralizer is \(K\). Its integral endomorphism ring is

\[
\operatorname{End}_{\rm HS}(\Lambda_f)
=\{a\in K:a\Lambda_f\subseteq\Lambda_f\}
=\mathbf Z+f\mathcal O_K=:\mathcal O_f.
\tag{3}
\]

Indeed, \(1\in\Lambda_f\) forces every multiplier into \(\Lambda_f\), and \(\Lambda_f\) is itself the order \(\mathcal O_f\). The discriminant is

\[
\operatorname{disc}(\mathcal O_f)=f^2\operatorname{disc}(K).
\tag{4}
\]

Different \(f\) give nonisomorphic endomorphism orders, so their integral Hodge structures cannot be isomorphic. This proves the proposition. ∎

For a rigid CY3, the free lattice \(H^3(X,\mathbf Z)/\mathrm{torsion}\) with its cup-product pairing is also unimodular alternating of rank two. Its intermediate Jacobian is an elliptic complex torus. The examples (1) correspond, up to the choice of the conjugate period convention, to elliptic tori with period lattice \(\mathbf Z+f\mathbf Z\omega\); their endomorphism orders are \(\mathcal O_f\), so they are pairwise nonisomorphic over \(\mathbf C\).

Thus (3) is an actual complex distinguishing invariant if such lattices are ever realized geometrically. The example keeps the full rational polarization fixed up to isometry; the escape is not merely a rescaling of the chosen holomorphic volume form.

The proposition does not prescribe compatible integral Galois lattices for one fixed modular representation. Such compatibility, and geometric realization by a threefold, could impose further restrictions. It shows exactly why rational Hodge data alone cannot replace those missing conditions.

## Consequence for a realization strategy

A successful negative construction in the rigid sector needs actual smooth projective rigid CY3s together with a complex invariant separating them. Distinct integral intermediate-Jacobian periods, differing orders (3), or differing integral cubic/Chern data would suffice to distinguish varieties; arithmetic twists do not.

A successful finiteness argument from modular data instead needs at least a geometric control on its fibers: finitely many possible integral period lattices and finitely many complex rigid realizations of each retained datum, together with treatment of number-field models outside the rational modularity theorem. Neither rigidity nor the CM classification supplies these assertions. The present note does not enumerate individual quotient constructions.

The current outcome is therefore a precise obstruction and a narrower realization target. It is not an actual unbounded rigid family, nor a proof of finiteness for all rigid CY3s.
