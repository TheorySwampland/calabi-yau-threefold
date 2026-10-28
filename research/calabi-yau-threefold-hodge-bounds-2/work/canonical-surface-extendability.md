# Canonical surface extendability and the remaining Gaussian condition

Date: 2026-10-28. Status: a precise reduction and a conditional uniqueness consequence, continuing commit `7c2b350`; pending separate mathematical review. No new bounded source sector or absolute Chern, volume, or Hodge bound is obtained.

## The source branch already available

For the actual minimum selector, [normal-selector-feedback.md](normal-selector-feedback.md#consequence-for-the-full-cone) places every hypothetical escaping sequence in $c/V\to0$ and eventually gives

$$
T_R^1(-k)=0\qquad(k\ge1).
$$

The inherited [first-jet alternative](../../calabi-yau-threefold-hodge-bounds/work/canonical-section-first-jet-and-finite-window.md) therefore makes the actual canonical-surface first jet nonzero. Producing a higher first nontrivial jet or a negative tangent of the threefold cone is not an available continuation in this regime.

For a smooth section $S\in|H|$, adjunction gives

$$
K_S=H|_S,\qquad q(S)=0,\qquad
K_S^2=V,\qquad \chi(\mathcal O_S)=\frac{2V+c}{12}.
$$

Thus the remaining surface slope tends to six. The discussion below keeps the additional projective-embedding hypotheses explicit.

## The mixed Gaussian map in the smooth embedded case

Suppose $S$ is smoothly embedded by its complete canonical system. Take a general smooth curve $C\in|K_S|$ and put $L=K_S|_C$. Then

$$
K_C=2L,\qquad \deg L=V,\qquad g(C)=V+1.
$$

Apply [Knutsen–Lopez–Muñoz, Corollary 2.4, version 2, printed p. 6](https://arxiv.org/pdf/math/0605750v2#page=6), with the embedding divisor and its auxiliary divisor both equal to $K_S$. Its first-cohomology condition becomes $H^1(S,\mathcal O_S)=0$. Its space $V_C$ is the image of $H^0(S,\mathcal O_S)$, so both auxiliary multiplication maps are identity maps. The nontrivial surjectivity condition is the mixed Gaussian map

$$
\Phi_{L,2L}:
\ker\left[H^0(C,L)\otimes H^0(C,2L)
\longrightarrow H^0(C,3L)\right]
\longrightarrow H^0(C,5L).
\tag{1}
$$

Surjectivity in (1) would make the canonical surface nonextendable. Its actual Calabi–Yau extension therefore forces failure of that surjectivity. This identifies the exact Gaussian condition which a contrary quantitative theorem would have to establish.

The ordinary canonical-curve Wahl map uses the embedding by $K_C=2L$; it is not (1). Existing surjectivity criteria for that other map cannot simply be substituted here. The present source arguments do not turn $c/V\to0$, or the available pencil-degree lower bounds, into surjectivity of (1).

Freeness of the original selector is insufficient for the smooth embedded hypothesis: it may contract curves, and the canonical model of $S$ may have Du Val singularities. Taking a high multiple gives a different polarization and does not preserve this hyperplane-section question. The displayed reduction is therefore asserted in its smooth canonical-embedding scope, not for every free residual selector.

## What the inherited vanishing adds to uniqueness

There is a small useful strengthening of the conditional extension-uniqueness route. Work in the precise primitive very-ample setting of [primitive-universal-extension-obstruction.md](../../calabi-yau-threefold-hodge-bounds/work/primitive-universal-extension-obstruction.md#surface-extension): assume $\operatorname{Pic}(X)=\mathbf ZH$, take a very general smooth $S\in|H|$, and retain its stated stability hypothesis for $\Omega_X^1|_S$. Suppose $c<V/3$.

The inherited results give

$$
H^1(S,T_S(-K_S))=\mathbf C\xi_S,
\qquad \xi_S\ne0,
\qquad H^1(S,T_S(-2K_S))=0.
\tag{2}
$$

The last vanishing is [the surface negative-tangent bound](../../calabi-yau-threefold-hodge-bounds/work/canonical-surface-negative-tangent-bound.md#result). Let $N$ be the normal bundle of the canonical embedding of $S$. Euler and tangent-normal sequences give

$$
H^0(S,N(-2K_S))=0.
\tag{3}
$$

Indeed $H^0(T_{\mathbf P}|_S(-2K_S))=0$ by the Euler sequence and $H^1(S,-2K_S)=0$, and then (2) applies. The quotient of $H^0(N(-K_S))$ by ambient coordinate directions is one-dimensional: it injects into the first group in (2), and the actual nonzero extension supplies its generator.

If the canonical embedding is also projectively normal, [Wahl, Theorem 1.9](https://arxiv.org/pdf/math/0104172#page=6), now applies directly. The actual threefold is the universal projective extension of this embedded surface. Property $(N_2)$ is not required separately, since (3) supplies the normal-bundle vanishing it would otherwise provide.

Projective normality remains an additional hypothesis, and the conclusion is universality of the already existing Calabi–Yau extension. It does not produce a further Fano extension or bound $V$.

## Why small ratio and uniqueness do not finish the minimum problem

[Bangere–Mukherjee, Theorem 4.3(3), version 2](https://arxiv.org/html/2409.03960v2#S4.SS2), gives specified Calabi–Yau families whose canonical surface sections in sufficiently high embeddings are exactly one-extendable. For increasing multiples $\ell A$ of a fixed ample polarization,

$$
V_\ell=\ell^3A^3,\qquad
c_\ell=\ell\,c_2(X)A,\qquad c_\ell/V_\ell\longrightarrow0.
$$

These are actual surface extensions with unbounded displayed volume and small Chern ratio. They are not minimum selectors when $\ell>1$. They therefore supply no counterexample to the Hodge target, but rule out bounding volume from the small ratio and mere existence or uniqueness of an extension alone.

A successful extension theorem must use the actual minimum or primitive polarization beyond these surface numerical data. No such Gaussian-surjectivity theorem, quantitative corank theorem, or standard-generation consequence is established in this batch. The smooth-embedding/projective-normality issue and the substantive minimum-dependent estimate remain the precise open steps.
