# Closed form cover exclusion

## Status

The finite ramified cover issue left in [Foliation pullback exclusion](foliation-pullback-exclusion.md) is closed by the argument below, subject to independent review. The new ingredient is Druel's lemma for arbitrary closed rational one-forms on normal projective varieties. Its scope does not require numerical triviality of the foliation canonical class or zero irregularity of the covering variety.

In the residual numerical-dimension-one setting, the hypothetical foliation cannot become defined by a closed rational one-form after any dominant generically finite cover. Consequently, it cannot admit a singular transversely affine structure. Together with the separate [modular exclusion](foliation-modular-exclusion.md), this also excludes singular transversely projective structures. Neither argument establishes that an arbitrary residual foliation has such a structure.

## Setting

Let \(X\) be a smooth projective threefold with \(K_X\simeq\mathcal O_X\) and \(h^1(X,\mathcal O_X)=0\). Let \(D\) be a nonzero nef Cartier divisor with

\[
\nu(D)=1,\qquad \kappa(D)=-\infty,\qquad c_2(X)D=0.
\]

Suppose a nonzero section of \(\Omega_X^1(kD)\), \(k>0\), defines the saturated codimension-one foliation \(\mathcal F\). The earlier deductions in [Tensor section trigger](tensor-section-trigger.md) and [Foliation pullback exclusion](foliation-pullback-exclusion.md) give

\[
N_{\mathcal F}=K_{\mathcal F}=\mathcal O_X(kD),\qquad
H^0(X,mK_{\mathcal F})=0\quad(m>0).
\]

They also give canonical, hence nondicritical, singularities, \(n(D)=3\), and the following exclusion:

> The foliation \(\mathcal F\) has no positive-rank algebraically integrable subfoliation.

For rank two this is the previously excluded algebraic-integrability case. For rank one, the rational quotient has a surface as base; the containing integrable distribution descends to that surface, giving the previously excluded rational surface pullback.

These facts are inputs here. No simple-singularity, Kupka, or condition on the singular scheme is assumed.

## Statement

**Proposition.** In this setting there is no dominant generically finite rational map \(p:Y\dashrightarrow X\) such that the saturated pullback \(p^{-1}\mathcal F\) is defined by a nonzero closed rational one-form.

The following proof allows arbitrary divisorial zeros, arbitrary pole orders, and arbitrary irregularity on the cover.

## Character reduction

Suppose such a cover exists. Replace it by the normalization of \(X\) in a Galois closure of its function field. Thus one obtains a finite Galois morphism

\[
q:W\longrightarrow X
\]

from a normal projective variety, a Galois group \(\Gamma\), and a closed rational one-form \(\eta\) defining \(q^{-1}\mathcal F\). Passing between these models does not change the relevant rational form or foliation at the function-field level.

The foliation \(q^{-1}\mathcal F\) is not algebraically integrable: the images under a finite map of algebraic general leaves would give algebraic general leaves of \(\mathcal F\).

For every \(g\in\Gamma\), the forms \(g^*\eta\) and \(\eta\) define the same codimension-one foliation. Hence

\[
g^*\eta=h_g\eta,\qquad h_g\in\mathbf C(W)^*.
\]

Closedness gives \(dh_g\wedge\eta=0\). A nonconstant \(h_g\) would be a rational first integral of the codimension-one foliation, making it algebraically integrable. Therefore all \(h_g\) are constants. They define a character

\[
\chi:\Gamma\longrightarrow\mathbf C^*.
\]

Pass to the quotient \(Y=W/\ker\chi\). The invariant form descends to a closed rational form on \(Y\), again denoted \(\eta\). The resulting finite Galois map

\[
\pi:Y\longrightarrow X
\]

has cyclic group \(G=\operatorname{im}\chi\), and the character by which \(G\) acts on \(\eta\) is faithful. Set \(\mathcal G=\pi^{-1}\mathcal F\). The trivial group is allowed.

## Branch invariance

Every divisorial branch component of this faithful character cover is \(\mathcal F\)-invariant.

Indeed, suppose that a branch divisor \(B\) is not invariant. Work near a general point of \(B\), where the ambient space, divisor, and foliation are smooth. Since \(\mathcal F\) is transverse to \(B\), there are local coordinates \((t,z,w)\) with

\[
B=(t=0),\qquad \mathcal F=\ker(dz).
\]

Near a general point of a divisor above \(B\), the map has the local ramified form

\[
(s,z,w)\longmapsto(s^e,z,w).
\]

The pulled-back foliation is \(\ker(dz)\). Write \(\eta=a(s,z,w)\,dz\), with \(a\) meromorphic. Since \(d\eta=0\), one has \(da\wedge dz=0\), so \(a\) depends only on \(z\). The inertia action \(s\mapsto\zeta s\) therefore fixes \(\eta\). Its character is trivial, contradicting faithfulness when \(e>1\).

Thus the minimal character cover can ramify only along invariant divisors. This argument does not assert that those divisors are absent or that the cover is étale.

## Canonical class on the cover

For a finite morphism ramified only along invariant divisors, the foliated ramification formula gives

\[
K_{\mathcal G}\simeq\pi^*K_{\mathcal F}.
\tag{1}
\]

The ordinary ramification contribution is cancelled by the saturation of the pulled-back conormal along invariant divisors. This is [Druel, Lemma 3.4](https://druel.perso.math.cnrs.fr/textes/cd1fw0cc_rev.pdf), printed p. 8 of the cited manuscript. In particular, \(K_{\mathcal G}\) is Cartier, even though \(Y\) need not be smooth.

It follows that

\[
H^0(Y,mK_{\mathcal G})=0\quad(m>0).
\tag{2}
\]

Here is a direct descent argument. If \(s\) were a nonzero section of \(\pi^*(mK_{\mathcal F})\), the product of its deck translates would be a nonzero invariant section of \(\pi^*(m|G|K_{\mathcal F})\). Invariance descends this section to \(X\), contradicting \(\kappa(K_{\mathcal F})=-\infty\). This uses neither flatness of \(\pi\) nor a condition on \(q(Y)\).

The canonical-singularity condition is also preserved: [Druel, Lemma 4.3](https://druel.perso.math.cnrs.fr/textes/cd1fw0cc_rev.pdf), printed p. 11, applies to exactly this invariant-branch situation. Thus \(\mathcal G\) is canonical. If \(\mu:Z\to Y\) is a resolution, then

\[
K_{\mathcal G_Z}=\mu^*K_{\mathcal G}+E,
\qquad E\ge0\text{ exceptional}.
\]

For every sufficiently divisible \(m>0\), sections of \(mK_{\mathcal G_Z}\) restrict away from the exceptional locus and extend across its codimension-two image on the normal variety \(Y\). Consequently \(\kappa(K_{\mathcal G_Z})=-\infty\) as well. The main argument below works directly on \(Y\), so it does not need this resolution step.

## Algebraic kernel

The applicable external result is [Druel, Lemma 11.4](https://druel.perso.math.cnrs.fr/textes/cd1fw0cc_rev.pdf), printed p. 45:

> A foliation defined by a closed rational one-form on a normal complex projective variety admits a morphism to a trivial finite-rank bundle whose kernel is an algebraically integrable foliation.

No hypothesis on the foliation canonical class or on irregularity appears in this lemma. The numerical-triviality hypothesis in the surrounding classification theorem is not part of the lemma.

We need its kernel to be \(G\)-invariant. This follows from the construction, as follows. Choose a \(G\)-equivariant projective resolution \(\mu:Z\to Y\) for which the reduced polar support \(P\) of \(\mu^*\eta\) has simple normal crossings. Such a resolution exists in characteristic zero. Because \(g^*\eta=\chi(g)\eta\), the polar support \(P\) is \(G\)-invariant. Therefore

\[
V=H^0\!\left(Z,\Omega_Z^1(\log P)\right)^*
\]

is a \(G\)-representation. Contraction with all these logarithmic forms gives the morphism used in the lemma, first on \(Z\) and then, by extension across codimension two, on \(Y\):

\[
\Phi:\mathcal G\longrightarrow V\otimes\mathcal O_Y.
\tag{3}
\]

Its definition commutes with every deck transformation. Hence

\[
\mathcal E=\ker\Phi
\]

is a \(G\)-invariant algebraically integrable subfoliation of \(\mathcal G\).

There is no assertion here that \(\eta\) is globally logarithmic, or that it is the sum of an exact rational form and a holomorphic form. In the lemma's proof, the quasi-Albanese map is applied to the smooth open variety \(Z\setminus P\). The periods of \(\eta\) vanish on its fibres, yielding algebraic leaves for the kernel; the form itself may have higher-order poles. Thus differentials of the second kind on an irregular cover do not obstruct this construction.

## Rank and descent

The generic rank of \(\Phi\) cannot be two. If it were, exterior square followed by a suitable linear functional on \(\bigwedge^2 V\) would give a nonzero morphism

\[
\det\mathcal G\longrightarrow\mathcal O_Y.
\]

Equivalently, it would give a nonzero global section of \(K_{\mathcal G}\), contradicting (2). Extension across codimension two is legitimate because the resulting rank-one sheaf is reflexive, and in fact Cartier by (1).

It follows that \(\mathcal E\) has positive rank. Since it is deck-invariant, its generic tangent subspace descends by Galois descent through the identification of tangent spaces over the étale locus. Saturating the descended subsheaf in \(T_X\) gives a positive-rank foliation

\[
\mathcal E_X\subseteq\mathcal F.
\]

Integrability descends because the generic distribution is closed under the Lie bracket. Algebraic integrability descends as well: the image under \(\pi\) of the algebraic closure of a general \(\mathcal E\)-leaf is an algebraic subvariety of the same dimension, tangent to \(\mathcal E_X\). These images supply the algebraic general leaves downstairs.

This contradicts the absence of a positive-rank algebraically integrable subfoliation of \(\mathcal F\), proving the proposition.

## Consequence for transverse structure

Since \(b_1(X)=0\), [Cousin–Pereira, Theorem A](https://arxiv.org/pdf/1305.2175) applies to any singular transversely affine structure on \(\mathcal F\). Its two alternatives are a generically finite cover with a closed rational defining form, or a rational pullback from an affine Riccati foliation on a surface. The proposition above excludes the first alternative, and the earlier surface-pullback argument excludes the second. Hence:

\[
\boxed{\mathcal F\text{ admits no singular transversely affine structure}.}
\]

The word “singular” here permits a polar divisor and arbitrary pole order in the transverse affine connection. It is not restricted to a structure holomorphic on a big open subset.

For the transversely projective classification in [Loray–Pereira–Touzet, Theorem D](https://www.numdam.org/item/10.5802/jep.34.pdf), this closes the closed-form-after-cover branch. The earlier surface-pullback argument and the separate [modular exclusion](foliation-modular-exclusion.md) exclude the other two branches. Thus the residual foliation admits no singular transversely projective structure either. The modular proof controls orbifold monodromy and the polar divisor directly; it does not assume that a coarse-space map automatically lifts.

## Scope of the deduction

The argument from character reduction through rank and descent proves a more general statement. Let \(\mathcal F\) be a codimension-one foliation on a normal projective variety, with \(K_{\mathcal F}\) Cartier. If

\[
\kappa(K_{\mathcal F})=-\infty
\quad\text{and}\quad
\mathcal F\text{ has no positive-rank algebraically integrable subfoliation},
\]

then it cannot become defined by a closed rational one-form after a generically finite cover. In rank \(r\), replace the exterior square argument by \(\bigwedge^r\Phi\). Canonicity, numerical dimension one, and simple connectedness are not needed for this abstract implication; they are used in the preceding Calabi–Yau reductions that establish its hypotheses.

The outstanding Calabi–Yau problem is still to derive an incompatible transverse structure, nonvanishing, or a global restriction on nonsimple canonical singularities from the residual nef hypotheses. The cover argument does not by itself bound \(\chi(\mathcal O_C)\) or the punctual defect in the singular scheme.
