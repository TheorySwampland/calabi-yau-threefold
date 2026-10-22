# Uniruled target reduction for a finite map

Date: 2026-10-22. Status: new deduction for the finite-map extension, pending independent review. The lower-dimensional rational-image theorem used here is published. The deduction does not require a Galois cover, a fibration construction, or regularization of a rational map by flops.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold, so $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. Write

$$
s(X)=h^{1,1}(X)+h^{2,1}(X).
$$

**Proposition.** Suppose there is a dominant rational map $f:X\dashrightarrow Y$ to a normal projective uniruled threefold. If $\pi_1(X)$ is finite, every smooth projective resolution of $Y$ is rationally connected. Consequently, if a smooth resolution of $Y$ is not rationally connected, then $\pi_1(X)$ is infinite and $s(X)\le22$.

The final bound is the established [infinite-fundamental-group reduction](geometric-reduction.md#infinite-fundamental-group). Neither a degree bound nor properness of $f$ is needed for this proposition about the target.

**Corollary for morphism boundedness.** Fix an integer $d\ge1$. Suppose that a bound $C_{\mathrm{RC}}(d)$ has been established for $s(X)$ whenever $X$ admits a proper generically finite morphism of degree at most $d$ to a rationally connected normal projective threefold. Then every $X$ admitting such a morphism to an uniruled normal projective threefold satisfies

$$
s(X)\le \max\{22,C_{\mathrm{RC}}(d)\}.
$$

This is a reduction to the rationally connected target case, whose boundedness proof is separate. The morphism and degree used in that case are the original $f:X\to Y$; no universal cover is substituted into the bounded-degree hypothesis.

## Primary input

[Lazić–Peternell, *Maps from K-trivial varieties and connectedness problems*, Annales Henri Lebesgue 3 (2020), 473–500, Theorem 3.2, printed pp. 479–481](https://www.numdam.org/item/10.5802/ahl.38.pdf#page=7), proves that every dominant rational image of smaller dimension of a Calabi–Yau variety in their sense is rationally connected, when the target is smooth projective.

Their [Definition 2.2, printed p. 476](https://www.numdam.org/item/10.5802/ahl.38.pdf#page=4), requires canonical singularities, trivial canonical sheaf, and vanishing of all intermediate reflexive forms on every connected finite quasi-étale cover. This is stronger than the strict Calabi–Yau convention for the research question, so the following verification is necessary.

## Finite fundamental group

Assume $\pi_1(X)$ finite. Let $u:X'\to X$ be a connected finite quasi-étale cover with $X'$ normal. Since $X$ is smooth, purity of the branch locus makes $u$ étale. Hence $X'$ is smooth projective, $K_{X'}\simeq\mathcal O_{X'}$, and $\pi_1(X')$ is a subgroup of the finite group $\pi_1(X)$.

Thus $H^1(X',\mathbb C)=0$, and Hodge decomposition gives $H^1(X',\mathcal O_{X'})=0$. Serre duality in dimension three gives

$$
H^2(X',\mathcal O_{X'})
\simeq H^1(X',K_{X'})^*
=0.
$$

Hodge symmetry now gives

$$
H^0(X',\Omega_{X'}^1)
=H^0(X',\Omega_{X'}^2)
=0.
$$

Therefore $X$ itself satisfies the source hypothesis of the cited theorem. The argument uses the dimension-three Serre-duality identity; vanishings on $X$ alone would not justify the theorem's hypothesis on its finite covers.

## MRC base

Choose a smooth projective resolution $\widehat Y\to Y$ and a maximal rationally connected quotient

$$
r:\widehat Y\dashrightarrow B,
$$

with $B$ smooth projective. Since $Y$ is uniruled, $\dim B<3$. If $\widehat Y$ were not rationally connected, the MRC theorem would give

$$
0<\dim B\le2,
\qquad B\text{ non-uniruled}.
$$

The composition

$$
X\dashrightarrow Y\dashrightarrow\widehat Y\dashrightarrow B
$$

is a dominant rational map. The source verification above and the lower-dimensional rational-image theorem make $B$ rationally connected. A positive-dimensional smooth rationally connected variety is uniruled, giving a contradiction. Hence $B$ is a point and $\widehat Y$ is rationally connected. Its surjective image $Y$ is rationally connected as well.

This MRC argument is precisely the type of rational composition allowed by the published theorem. It neither asserts that the composition is a morphism nor requires its indeterminacy to be removed by flops.

If $\pi_1(X)$ is infinite, the existing type K/A reduction gives $s(X)\le22$. This proves the proposition and, by applying the stated rationally connected target bound to the unchanged morphism in the finite-fundamental-group case, the corollary.

## Scope

The obstruction sought in a positive-dimensional non-uniruled MRC base cannot occur in the finite-fundamental-group sector. In the infinite-fundamental-group sector, the source is already uniformly Hodge bounded independently of the map. An actual Calabi–Yau fibration after smooth flops is therefore unnecessary for this extension, and none is claimed here.

The proposition permits rational maps only in its conclusion about the target. It does not convert a bounded-degree rational map $X\dashrightarrow Y$ into the proper morphism required by the separate boundedness argument. It also supplies no bound on the degree of an arbitrary morphism and no existence theorem for such a map on an arbitrary strict Calabi–Yau threefold.

## Follow-up

The required rationally connected morphism bound has now been supplied in [bounded-degree-rationally-connected-map.md](bounded-degree-rationally-connected-map.md), at arbitrary Picard rank and without Galoisness. Its normalization-and-trace proof gives a bounded integral movable volume. Thus the conditional corollary above now gives an unconditional Hodge bound for the stated bounded-degree morphism class with uniruled target.
