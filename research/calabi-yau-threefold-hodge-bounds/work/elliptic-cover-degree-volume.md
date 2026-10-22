# Elliptic covering and the degree–volume obstruction

Date: 2026-10-22. Status: a source-based obstruction to an overly strong continuation of [accepted-semiampleness-polarization-gap.md](accepted-semiampleness-polarization-gap.md). No new isolated construction or Hodge-number calculation is made. The short evaluation-degree deduction below is pending independent review.

Continuation update: [three-link multiplicity propagation](jet-center-incidence.md) now excludes the high-jet elliptic alternative without unique incidence and proves $\mu(L;x)\le7(L^3)^{1/3}$. The published family below still rules out the coefficient-one degree–volume inequality; the valid general bound is $L^3\le27(L\cdot C)^3$ in this rank-one threefold setting.

## Result

Let $L$ be the primitive ample numerical generator on a smooth strict projective Calabi–Yau threefold with $\rho(X)=1$. An algebraic covering family of curves of geometric genus one can satisfy

$$
(L\cdot C)^3<L^3.
\tag{1}
$$

Thus (1) does not itself contradict Picard rank one and does not force membership in the deformation-and-birational saturation of the fibred class. The published construction below already supplies a bounded family satisfying (1). Its role here is solely to close those two proposed general implications.

The remaining possibility that every rank-one threefold with such a covering family belongs to some bounded class is not decided by this observation.

## Published construction and the primitive class

The primary source is Lazić–Peternell, [*Maps from K-trivial varieties and connectedness problems*, Annales Henri Lebesgue 3 (2020), pp. 473–500](https://ahl.centre-mersenne.org/item/10.5802/ahl.38.pdf), specifically Theorem 4.7 and Example 4.8 on printed p. 484, and Remark 4.10 on p. 485. The published PDF was used; no assumption about smoothness of arbitrary elliptic covering curves is imported from this special source construction.

Example 4.8 takes a smooth index-two Fano threefold $Y$ of Picard rank one, its primitive ample divisor $H$ with $-K_Y=2H$, and a smooth branch divisor in $|-2K_Y|$. Its double cover $f:X\to Y$ is a smooth simply connected Calabi–Yau threefold with $\rho(X)=1$. The source proves that inverse images of general members of a covering family of lines form a covering family of smooth elliptic curves on $X$.

For the degree-five member of this source construction, Remark 4.10 gives $H^3=5$. Put $A=f^*H$. Projection formula gives, for a general lifted elliptic curve $C$,

$$
A^3=2H^3=10,\qquad A\cdot C=2.
\tag{2}
$$

The restriction to a general line is a double cover branched at four points, so the lifted curve is connected; there is no hidden choice of a degree-one component in (2). If $[A]=k[L]$ in the free numerical divisor lattice, then $10=k^3L^3$. Since $L^3$ is a positive integer, $k=1$. Thus $A$ is numerically primitive, and

$$
(L\cdot C)^3=8<10=L^3.
\tag{3}
$$

This is only the numerical specialization of the published family needed to evaluate the proposed implication. No Hodge pair or new member of the family is computed.

For fixed $Y$, the smooth branch divisors form an open subset of a finite-dimensional projective linear system, so these double covers form a bounded algebraic family. Their existence therefore obstructs the claimed universal exclusion of (1), not the original Hodge-bound proposition.

## Why the chain quotient does not repair the implication

Lazić–Peternell's Lemma 4.4, printed p. 483, proves that every covering family on a projective $\mathbf Q$-factorial variety with Picard rank one is chain connecting: its almost holomorphic chain quotient is a point. It does not produce a positive-dimensional quotient. Theorem 4.7 explicitly distinguishes elliptic chain connectivity from the stronger condition that a single elliptic member connects two general points.

There cannot be a proper morphism fibration on a rank-one $X$. Pulling back an ample divisor on its base would give a nonzero nef divisor of cube zero, whereas every nonzero nef class on $X$ is a positive multiple of $L$. Smooth Calabi–Yau birational modifications and smooth deformations preserve $h^{1,1}=\rho$, so the same obstruction holds throughout the deformation-and-birational saturation. Consequently the source family is outside the fibred saturation despite (3).

The elliptic family in the jet argument may have singular image curves. The published Proposition 5.2, pp. 485–486, says that their general normalization map is unramified; it does not make every general image smooth. Theorem 6.6 also supplies uniruled divisors under its Calabi–Yau hypotheses, which must be retained as possible degeneration loci. A covering family must not be silently replaced by a smooth elliptic fibration with no rational degeneration.

## A precise additional incidence condition

There is a useful distinction that applies also to singular image curves. Choose a two-dimensional covering subfamily and let

$$
p:\widetilde{\mathcal C}\longrightarrow X,
\qquad q:\widetilde{\mathcal C}\longrightarrow\widetilde T
$$

be its normalized universal graph and normalized parameter map. Then $p$ is generically finite. The proof of the published Proposition 5.2 shows that $p$ is étale in a neighbourhood of a general smooth elliptic fibre of $q$, because $K_X\equiv0$.

If $\deg p=1$, the proper birational map $p$ is an isomorphism near that general fibre and its image. Indeed, $p$ is quasi-finite there, and a proper birational morphism to the normal variety $X$ has connected fibres; an isolated point of a fibre cannot coexist with another component. Hence $q\circ p^{-1}$ is an almost holomorphic map with complete general elliptic fibre. Pulling back an ample divisor on $\widetilde T$ and pushing forward to $X$ gives a nonzero effective divisor having degree zero on a general fibre curve. This is impossible when $\rho(X)=1$.

Therefore every such generically finite normalized covering evaluation on the rank-one class satisfies

$$
\boxed{\deg p\ge2.}
\tag{4}
$$

In particular, an additional argument that the *jet-produced* family has exactly one member through a very general point would exclude that family. Inequality (1) does not give this incidence statement. A bound or classification of multiple-member evaluations, including their branch and degeneration divisors, is a separate possible route toward boundedness; none is provided by the degree–volume comparison.

## Consequence for the jet route

The previous jet deduction remains intact: normalized multiplicity greater than $7(L^3)^{1/3}$ forces an elliptic covering family satisfying (1). The subsequent [propagation theorem](jet-center-incidence.md) now excludes this particular family through its interaction with the high-multiplicity section. It does not assert that every low-degree elliptic cover is impossible or fibred, and does not require one-member incidence.

The resulting scalar multiplicity bound still has the scale $(L^3)^{1/3}$. As explained in [accepted-semiampleness-polarization-gap.md](accepted-semiampleness-polarization-gap.md), a further mechanism is needed to turn it into a uniform primitive-volume bound or the requested Hodge-sum bound.
