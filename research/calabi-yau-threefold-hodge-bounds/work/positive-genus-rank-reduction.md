# Picard-rank reduction from a positive-genus contraction

Date: 2026-10-22; terminal-class scope corrected 2026-10-27. Status: new reduction combining the Wilson–Lutz deformation criterion with the chosen smoothing branch in Gross's theorem and the Hodge-change formula already established in [primitive-transition.md](primitive-transition.md#positive-genus-type-iii-divisor), pending independent mathematical review. The argument produces an actual rank-lowering transition for the specified conic-fibration contraction. Its terminal class excludes only those contractions, rather than every positive-genus primitive Type III contraction.

## Result

Write

$$
S(X)=h^{1,1}(X)+h^{2,1}(X)
$$

for a smooth strict projective Calabi–Yau threefold. Suppose some smooth projective threefold $X_0$ obtained from $X$ by finitely many smooth deformations and projective flops has an **actual primitive type-III contraction**

$$
f_0:X_0\longrightarrow Z_0
\tag{1}
$$

whose exceptional divisor is a conic fibration surface over a smooth positive-genus image curve, and is not quasi-ruled over a genus-one curve. The conic-fibration and smooth-centre properties are explicit hypotheses; they are not inferred from primitivity alone.

Then there is a smooth strict projective Calabi–Yau threefold $Y$ reached by a finite chain consisting of those deformations and flops, a further smooth deformation, and one primitive small transition, such that

$$
\boxed{\rho(Y)=\rho(X)-1,\qquad S(Y)\ge S(X).}
\tag{2}
$$

In particular, an actual big Wilson root whose intrinsic base genus is at least two always supplies (2): first make it contractible by projective flops. Genus-one roots also supply (2) whenever they are non-quasi-ruled on a model where their ruling is an actual primitive contraction.

The distinction between a root on an arbitrary small modification and a root on its contraction model is essential. The condition $E\in\Delta_X^{\mathrm{big}}\setminus\Delta_X^{\mathrm{sm}}$ on an arbitrary starting model does not alone verify the hypothesis in (1).

## Why the generic contraction is nonempty

The contraction (1) extends over a sufficiently small full smooth deformation of $X_0$. On a very general fibre, the exceptional divisor disappears and the induced contraction

$$
f_t:X_t\longrightarrow Z_t
\tag{3}
$$

is small or an isomorphism. This is the deformation input of [Gross, Proposition 1.2 and the proof of Theorem 1.3](https://arxiv.org/pdf/alg-geom/9512002#page=6).

The isomorphism alternative is precisely the one excluded by the hypothesis. In the stated conic-fibration scope, [Lutz, Proposition 3.5(3)](https://arxiv.org/html/2410.05949v3#S3.SS2) says that no curve in the ruling ray survives on a very general deformation exactly when the surface is quasi-ruled over genus one. Otherwise a curve in that ray survives. The extended supporting divisor has degree zero on it, so (3) has a positive-dimensional fibre and cannot be an isomorphism.

The nonempty contraction (3) is primitive. Its target has isolated cDV hypersurface singularities. The proof of Gross's theorem excludes the exceptional case of a target with exactly one ordinary double point, and supplies a smoothing of $Z_t$. This is an existence statement for the branch constructed there; the reduction does not require all deformations or all smoothing components of the original $Z_0$ to behave this way.

The smoothing can be taken projective in the strict Calabi–Yau setting. An ample line bundle on the projective target extends over a small smoothing because $H^2(Z_t,\mathcal O_{Z_t})=0$, and remains ample nearby. Triviality of the canonical bundle and the strict cohomology vanishings persist. Thus a nearby smooth fibre is an actual projective threefold $Y$ in the class under study.

## Hodge monotonicity

Let $n$ be the total number of irreducible curves exceptional for (3), and let $m$ be the sum of the Milnor numbers of its singular target. The small-transition formula, in the precise primitive scope recorded in [primitive-transition.md](primitive-transition.md#positive-genus-type-iii-divisor), gives

$$
\begin{aligned}
h^{1,1}(Y)-h^{1,1}(X_t)&=-1,\\
h^{2,1}(Y)-h^{2,1}(X_t)&=\frac{n+m-2}{2},\\
S(Y)-S(X_t)&=\frac{n+m-4}{2}.
\end{aligned}
\tag{4}
$$

Here $n,m>0$ and $n+m$ is even. The possibility $n+m=2$ is the single ordinary-double-point case excluded above. Hence $n+m\ge4$, proving the nonnegative last line of (4).

Smooth deformation and flops preserve both Hodge numbers, while $\rho=h^{1,1}$ for a strict projective Calabi–Yau threefold. Therefore (4) proves (2). No bound on $n$, $m$, the root genus, a Chern degree or a polarization volume is required. A larger local smoothing contribution increases $S(Y)$, which is favorable for this upper-bound reduction.

## An intrinsic higher-genus root

For an SQM-conic root $E$, [Lutz, Lemma 3.8 and Proposition 3.11](https://arxiv.org/html/2410.05949v3#S3.SS3) supplies a smooth flop model on which $E$ has an actual primitive type-III contraction, and identifies its base curve with the intrinsic positive-genus base of the original root. If this genus is at least two, the exceptional surface on the contraction model cannot be quasi-ruled over genus one. Thus the theorem applies without an additional condition on that root's initial surface singularities or the initial movable chamber.

For genus one, smallness is model-dependent. A flop can change the surface along special fibres even while preserving its intrinsic general fibre and base. It is therefore necessary to establish that a non-quasi-ruled surface occurs on an actual contraction model. The definition of a big root guarantees some contraction model, but does not itself guarantee this extra property.

In particular, the existence of a positive-entropy element of the big Wilson group does not by itself verify (1). The new rank-lowering mechanism covers it when an appropriate root contraction exists; an elliptic-only configuration may still require another argument.

## A terminal class for this reduction

Let $\mathcal R$ be the class of smooth strict projective Calabi–Yau threefolds $T$ with the following property:

> On every smooth projective model obtained from $T$ by finitely many smooth deformations and projective flops, each primitive type-III contraction whose exceptional divisor is a conic fibration surface over a smooth positive-genus image curve has a quasi-ruled genus-one exceptional surface.

This quantifier matches the hypotheses of (1). It allows primitive contractions with singular centre or exceptional geometry outside this conic scope. The broader earlier definition implicitly used the unrestricted historical smooth-centre classification, whose withdrawal is recorded in [the source correction](ca-centre-saturation-exclusion.md#withdrawal-of-the-primitive-factor-source-claim).

For every initial $X$, repeated application of (2) terminates after at most $\rho(X)-1$ small transitions and produces a member $T\in\mathcal R$ such that

$$
\boxed{S(X)\le S(T),\qquad \rho(T)\le\rho(X).}
\tag{5}
$$

Indeed, if the current threefold is not in $\mathcal R$, its definition supplies a finite deformation-and-flop chain to a contraction satisfying (1). Apply the theorem. Each repetition decreases the positive integer $\rho$ by exactly one. A rank-one model has no projective birational contraction, so the process must stop. The criterion quantifies over the whole deformation-and-flop class, rather than stopping merely because one chosen model has no visible root.

Consequently the original uniform Hodge-sum question is equivalent to the same question restricted to $\mathcal R$: any bound on $S$ for $\mathcal R$ propagates to every $X$ through (5), and the reverse implication is immediate. No additional error term accumulates along this reduction.

The terminal class contains every rank-one threefold and may still contain higher-rank models with no conic roots, or with only elliptic quasi-ruled contraction roots. It can also contain primitive contractions outside the stated smooth-centre conic scope. Its definition is therefore a remaining geometric restriction, not an assertion that terminal Picard rank is bounded. The known bounded fibred subclass can be removed at any stage, but its boundedness alone does not control all of $\mathcal R$.

## Remaining budget

The reduction bypasses a uniform root-supported volume or Chern budget for the contractions it handles. It supplies a lower-Picard-rank descendant with at least as large a Hodge sum, instead of controlling a positive-entropy movable orbit on the original model.

What remains is a bound for the terminal class, or a further rank-lowering mechanism for its elliptic quasi-ruled, conic-root-free, or singular-centre sector. The finite small Wilson contraction in [finite-small-wilson-contraction.md](finite-small-wilson-contraction.md) is not already such a mechanism. The follow-up [finite-small-wilson-smoothing-component.md](finite-small-wilson-smoothing-component.md) proves that its natural smoothing component is finitely covered by $\operatorname{Def}(X)$ and that every smooth fibre on that component preserves both source Hodge numbers. Thus one cannot subtract its two root contributions per divisor and treat the target intersection cohomology as the cohomology of a smaller smooth Calabi–Yau threefold; a different smoothing component would be required.

## Finite-small follow-up

The [uniform-ADE theorem](finite-small-wilson-uniform-ade.md) and [global deformation-neutrality theorem](finite-small-wilson-deformation-neutrality.md) now treat every finite-small simultaneous contraction: its image curves are disjoint smooth elliptic curves with uniform ADE type, and all sufficiently small smoothing components preserve both Hodge numbers. Thus choosing an alternative component at this contraction does not produce a rank-lowering smooth endpoint. The terminal root-free or elliptic class and its unrestricted rank remain open.

## Further continuation

The [generic-root-free representative theorem](generic-root-free-representative.md) now lets the terminal chain end in $\mathcal R_0$, with no positive-genus conic roots on any flop model of that selected fibre. The final smooth deformation preserves rank and both Hodge numbers, so the original Hodge-monotone inequality and transition-count bound are unchanged. Roots may return at special representatives in the same terminal deformation class.
