# Additive decomposition at the standard residual

Date: 2026-10-28. Status: an additional exclusion for the actual standard Picard-one residual, obtained by applying the inherited high-syzygy argument in its general numerical range. It gives no new Hodge bound, fibration, or field replacement. The deduction awaits separate mathematical review.

## Actual source scope

Let $X$ be a smooth strict projective Calabi–Yau threefold with $\rho(X)=1$, and let $H$ be its actual integral minimum movable-volume selector. Suppose a reduction of the full section ring by four regular linear parameters is standard graded:

$$
A=A_F,\qquad h_A=(1,a,b,a,1),\qquad
a\ge5,\qquad V=2a+b+2\ge a+3.
$$

As explained in [the reducible-quartic theorem](apolar-selector-geometry.md#actual-source-hypothesis), $H$ is ample, standard generation passes from $A$ to the full section ring $R$, and $H$ is very ample on the original smooth $X$. The complete embedding is in $\mathbf P^{a+3}$.

The present inequalities hold in particular in the remaining range $a\ge70$, $b>3a-2$, $c=8a-2b+44>90$. Multiplicative reducibility is already excluded there by the preceding note. The additional statement is that $F$ cannot be a nontrivial sum of quartics in disjoint variable blocks, even though such a sum can itself be an irreducible polynomial.

## Quartic relations are absent

The Gorenstein resolution has length $a$ and last shift $a+4$. Therefore

$$
\beta_{1,3}(A)=\beta_{1,3}(R)=\beta_{a-1,1}(R).
$$

The notation $\beta_{1,3}$ counts minimal ideal generators of total degree four. This is distinct from the primitive degree-four *ring-generator* count used for Francia weight.

If the displayed Betti number were nonzero, the projective high-syzygy theorem would place $X$ on a fourfold of minimal degree $a$. Since $a\ge5$, the minimal-degree classification makes this host a rational normal scroll, possibly a cone. Its general ruling $\mathbf P^3$ cuts a nonzero divisor on $X$. That divisor lies in a linear subspace of codimension $a\ge2$ in the complete ambient space, contradicting the actual minimum's section-atomic condition $h^0(H-D)\le1$ for $D>0$.

Thus

$$
\boxed{\beta_{1,3}(A)=0.}
$$

The high-syzygy theorem, host classification, cone-inclusive ruling argument, and Gorenstein duality are the inherited inputs recorded in [rank-one minimal-degree host exclusion](../../calabi-yau-threefold-hodge-bounds/work/rank-one-minimal-degree-host-exclusion.md#exclusion-of-the-syzygy-host), citing Kim–Moon–Park, Theorem 1.1(3). The two special Hilbert vectors used in that old note served to verify $a\ge5$ and $V\ge a+3$; those inequalities have been stated directly here. No new audit of those inputs is made.

## Connected sums introduce quartic relations

Suppose instead that, after a linear change of variables,

$$
F=F_1(U_1)+\cdots+F_k(U_k),\qquad k\ge2,
$$

where the nonzero quartics use pairwise disjoint nonempty variable spaces. Conciseness of $F$ makes each block concise on its own space.

All mixed quadratic differential monomials annihilate $F$. In differential degrees at most three, the surviving derivatives from distinct blocks have positive degree and lie in disjoint polynomial spaces. Hence the quotient by all annihilators of degrees at most three has, in degree four, the direct sum of the corresponding block quotients. Each block quotient still maps onto its one-dimensional apolar socle.

The final map to the degree-four part of $A_F$ identifies those nonzero block socles with one scalar. Consequently the number of minimal quartic relations satisfies

$$
\boxed{
\beta_{1,3}(A_F)
=\sum_{i=1}^k\beta_{1,3}(A_{F_i})+k-1
\ge k-1>0.
}
$$

This contradicts the source vanishing above. The argument is the socle-identification mechanism from [the apolar block lifting obstruction](../../calabi-yau-threefold-hodge-bounds/work/rank-one-apolar-block-lifting-obstruction.md#quartic-generator-count), without the special choice of the individual block quartics.

## Remaining production gap

The actual residual therefore excludes both multiplicatively reducible quartics and additive connected sums in disjoint variables. A degree-zero Artinian deformation ending in the latter locus cannot lift to a smooth standard Picard-one minimum source satisfying the displayed range. A singular or nonminimal endpoint is a different question.

No argument in this batch forces a short apolar point scheme, a cactus or Waring decomposition with an actual geometric lift, or a useful projection centre. In particular, low catalecticant rank and scalar prolongation centre do not by themselves provide a source field operation. The remaining irreducible, additively indecomposable quartic and its full four-parameter multiplication table remain uncontrolled. No formal Artinian family is presented as evidence of a smooth Calabi–Yau source.
