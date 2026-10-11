# Generic model finiteness and fiberwise deformation finiteness

Later continuation: [algebraic boundedness of each strict CY deformation class](quotient-cone-action.md) upgrades the finite-class conclusions below to boundedness without simple connectedness. The model-finiteness hypotheses remain necessary inputs.

## Result

Let \(f:\mathcal X\to T\) be a smooth projective family of strict Calabi–Yau threefolds over an irreducible smooth complex algebraic variety of finite type. Write \(\bar\eta\) for its geometric generic point, and suppose that \(\mathcal X_{\bar\eta}\) has only \(m<\infty\) smooth projective birational models up to isomorphism over \(\overline{\mathbb C(T)}\).

**Proposition.** The set of all smooth projective strict Calabi–Yau threefolds birational to some complex fiber \(\mathcal X_t\), for \(t\in T(\mathbb C)\), meets at most \(m\) smooth deformation classes.

This is a deduction assembled here from algebraic extension of movable sections and finite generation, followed by spreading out. It does not assume finiteness of relative models of \(\mathcal X/T\), a common neighborhood for all flops, or simple connectedness. Its hypothesis concerns the single geometric generic fiber. The proposition supplies a sharper sufficient condition for deformation finiteness than the earlier two-hypothesis family criterion in [the absolute orbit note](flop-orbit.md#conditional-family-reduction).

The general hypothesis remains unproved for arbitrary strict Calabi–Yau threefolds. In Picard rank two it holds when \(\operatorname{Bir}(\mathcal X_{\bar\eta})\) is infinite, by the rank-two cone theorem described in [the rank-two note](rank-two-orbit.md). The completed [geometric argument](rank-two-geometry.md#deformation-saturation) gives a broader sufficient condition: one fiber is deformation-equivalent to a rank-two seed satisfying the \(\operatorname{Mov}^{+}\) cone conjecture. Its rational-hull bridge and Lutz's deformation theorem then supply geometric-generic model finiteness, including finite-birational-group cases. Two distinct prime divisors of Iitaka dimension zero, or the sectioned elliptic case proved there, provide concrete seeds. Such families therefore have finite deformation saturation under arbitrary smooth projective birational models.

## Algebraic extension lemma

Fix \(0\in T(\mathbb C)\), and let \(Y_0\) be a smooth projective strict Calabi–Yau threefold birational to \(X_0=\mathcal X_0\). Then there are a pointed étale morphism \((U,u_0)\to(T,0)\), with \(U\) irreducible and smooth, and a smooth projective family \(g:\mathcal Y\to U\) of strict Calabi–Yau threefolds such that

\[
\mathcal Y_{u_0}\cong Y_0,
\qquad
\mathcal Y_{\eta_U}\dashrightarrow\mathcal X_{\eta_U}
\quad\text{is birational}.
\]

The étale neighborhood and the resulting family may depend on \(Y_0\). Only existence for each model is required.

### Section extension

The birational map \(X_0\dashrightarrow Y_0\) is small, since both varieties are smooth minimal models with trivial canonical class. Choose an ample integral divisor \(A_0\) on \(Y_0\), and let \(D_0\) be its strict transform on \(X_0\). The class \(D_0\) lies in the interior of the movable cone: the strict transform of the open ample cone of \(Y_0\) is an open subset of that cone. Moreover, smallness gives graded-ring identifications

\[
\bigoplus_{n\geq0}H^0(X_0,nD_0)
\cong
\bigoplus_{n\geq0}H^0(Y_0,nA_0).
\tag{1}
\]

The algebraic input is [Filipazzi–Hacon–Svaldi, Theorem 4.1, Theorem 4.2 and Remark 4.3](https://ems.press/content/serial-article-files/47769), in their section on deforming divisors. Under the terminal, factorial and \(H^1(\mathcal O)=H^2(\mathcal O)=0\) hypotheses, a divisor class extends after pointed étale base change. An interior movable class remains relatively big and movable, and sufficiently divisible multiples have surjective section restriction to the central fiber. Smooth strict Calabi–Yau threefolds satisfy these hypotheses.

Thus, after replacing \(T\) by an affine pointed étale neighborhood \(U\), there is a Cartier divisor \(D\) on \(\mathcal X_U\) extending \(D_0\), and a positive integer \(q\) such that, for every \(n\geq1\),

\[
H^0(\mathcal X_U,nqD)\longrightarrow H^0(X_0,nqD_0)
\quad\text{is surjective}.
\tag{2}
\]

Increasing \(q\) is harmless. We also shrink \(U\) so that \(K_{\mathcal X_U}\sim_{\mathbb Q,U}0\).

### Relative model

Set

\[
\mathcal R=\bigoplus_{n\geq0}f_*\mathcal O_{\mathcal X_U}(nqD).
\]

This graded algebra is finitely generated after possibly taking another Veronese subalgebra. Indeed, extend a nonzero effective divisor in \(|qD_0|\) using (2), and choose a sufficiently small positive rational coefficient \(\epsilon\). The pair \((\mathcal X_U,\epsilon E)\) is klt after shrinking around the central fiber, its boundary is big over \(U\), and its log canonical divisor is relatively rationally proportional to \(D\). Relative finite generation for klt big boundaries applies; see [Birkar–Cascini–Hacon–McKernan, Theorem 1.2](https://arxiv.org/html/math/0610203v2). Passing to a Veronese preserves relative Proj and (1).

Define the projective \(U\)-scheme

\[
\mathcal Y=\operatorname{Proj}_U\mathcal R.
\]

We justify both the central fiber and flatness, rather than inferring smoothness merely from a smooth set-theoretic fiber. Each sheaf \(\mathcal O_{\mathcal X_U}(nqD)\) is flat over \(U\), since \(\mathcal X_U\to U\) is smooth. Equation (2) implies surjectivity of the degree-zero cohomology base-change map at \(u_0\). The cohomology-and-base-change theorem then gives

\[
\mathcal R_n\otimes k(u_0)\cong H^0(X_0,nqD_0),
\qquad
(\mathcal R_n)_{u_0}\text{ is a free }\mathcal O_{U,u_0}\text{-module}.
\tag{3}
\]

For the local freeness assertion, apply the theorem in degree zero; its degree-minus-one surjectivity condition is automatic. A precise formulation is [Conrad, Theorem 1.1](https://virtualmath1.stanford.edu/~conrad/248BPage/handouts/cohom.pdf), equivalently Hartshorne III, Theorem 12.11.

Relative Proj commutes with base change, so (1) and (3) identify \(\mathcal Y_{u_0}\) with \(Y_0\). The whole graded algebra localized at \(u_0\) is flat over \(\mathcal O_{U,u_0}\), being a direct sum of free modules. The affine charts of its Proj are flat: homogeneous localization preserves flatness and the degree-zero part is a direct summand. Therefore \(g\) is flat at every point above \(u_0\). Its central fiber is geometrically smooth, so \(g\) is smooth there. The nonsmooth locus is closed and \(g\) is projective; removing its image shrinks \(U\) to a neighborhood on which \(g\) is smooth everywhere. This step does not require one neighborhood on which all infinitely many graded pieces are locally free.

After further shrinking, the fibers are connected and strict Calabi–Yau. One direct check is that \(h^1(\mathcal O)=h^2(\mathcal O)=0\) persists, \(\chi(\mathcal O)=0\) is constant, and hence \(h^0(\omega)=1\). The evaluation of the relative canonical line bundle from its rank-one direct image is an isomorphism on the central fiber and therefore nearby. Finally, \(D\) is big on the generic fiber, so its full section ring defines a birational model. This proves the algebraic extension lemma.

Analytic deformation of flops also follows from Kollár–Mori, *Classification of three-dimensional flips* (1992), Theorem 12.6.2, as used in [Lutz, the proof of Proposition 5.4](https://arxiv.org/html/2410.05949v3#S5.SS2). The algebraic argument above avoids relying on analytic persistence alone. The theorem number refers to the 1992 paper, not the later seven-chapter textbook.

## Passage from the generic fiber

Choose representatives \(Z_1,\ldots,Z_m\) of the geometric generic isomorphism classes. Each model and its birational map to \(\mathcal X_{\bar\eta}\) descend to a finite extension of \(\mathbb C(T)\). Taking a common finite extension and spreading out over a nonempty smooth open subset \(V\) of the corresponding normalization of \(T\), we obtain smooth projective families

\[
\mathcal Z_j\longrightarrow V,
\qquad 1\leq j\leq m,
\]

with strict Calabi–Yau fibers. Choose one complex fiber of each \(\mathcal Z_j/V\) as a deformation representative. We may take \(V\) connected.

Now let \(Y_0\) be any smooth projective birational model of any \(\mathcal X_0\). Apply the extension lemma to obtain \(\mathcal Y/U\). Since \(U\to T\) is étale and its image contains a nonempty open subset, its generic point lies over \(\eta\). The geometric generic fiber of \(\mathcal Y/U\) is therefore isomorphic to some \(Z_j\).

That isomorphism is defined over a finite extension of the compositum of the function fields of \(U\) and \(V\). On a common dominating cover, it spreads to an isomorphism of the two pulled-back families over a nonempty open subset. Choose a complex point of that open subset. Its fiber in \(\mathcal Y/U\) belongs to the same smooth deformation class as \(Y_0\), because \(U\) is smooth and connected; its fiber in \(\mathcal Z_j/V\) belongs to the class of the chosen representative of \(Z_j\). The fibers are isomorphic. Hence \(Y_0\) belongs to one of at most \(m\) deformation classes, proving the proposition.

This argument permits the neighborhood \(U\), the finite extension and the comparison open subset to vary with \(Y_0\). No uniform flop length or finite list of relative minimal models is used.

## Bounded source consequence

A bounded collection can be placed in finitely many smooth projective families over smooth irreducible bases by the same finite stratification used in [the bounded-volume lemma](numerical-route.md#bounded-volume-lemma). If each such family's geometric generic fiber has finitely many smooth birational models up to isomorphism, the proposition gives finitely many deformation classes in the entire absolute birational saturation.

For a bounded source collection of **simply connected Picard-rank-two** strict Calabi–Yau threefolds, there is a further consequence: the saturation is bounded, not just deformation-finite, under the same generic finiteness hypothesis. Flops preserve simple connectedness and Picard rank. The proposition leaves only finitely many deformation classes, hence finitely many integral cubic and \(c_2\) forms. [Wilson, Theorem 0.3](https://arxiv.org/abs/1706.01268) bounds the threefolds with each such pair of forms; taking their finite union gives boundedness and a uniform minimum ample-volume bound. Simple connectedness is used only for this invocation of Wilson, not in the extension lemma or the proposition.

In particular, let \(X_*\) be a simply connected rank-two seed satisfying the \(\operatorname{Mov}^{+}\) cone conjecture. Wilson bounds its entire smooth deformation class by the fixed cubic and \(c_2\) forms. Cover that class by finitely many smooth finite-type families; Lutz's theorem and the rank-two rational-hull bridge supply the generic finiteness hypothesis for each. Thus the smooth projective birational saturation of the **entire deformation class of \(X_*\)** has finitely many deformation classes and is bounded. The [complete deduction](rank-two-geometry.md#deformation-saturation) does not require the seed's rigid divisors to persist. This argument itself concerns one birational saturation. The later [closure deduction](rank-two-closure.md) proves, using an additional reverse-extension argument, that this set already equals the closure under arbitrary finite alternation of deformation and smooth birational operations.

## Remaining limitation

For a generic rank-two fiber with infinite birational automorphism group, Lazić–Peternell supplies the needed generic finiteness. For finite birational automorphism group, the [geometric criteria and deformation-seed argument](rank-two-geometry.md) now establish it in the stated scopes. The unrestricted finite-group case remains unresolved here: an infinite chamber chain would have to approach an irrational non-big boundary, and no argument given here excludes that geometry for every rank-two threefold or supplies a \(\operatorname{Mov}^{+}\) seed in every deformation class. The family proposition isolates the remaining absolute input. In higher rank it applies whenever generic model finiteness can be supplied independently.
