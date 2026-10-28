# Field descent from the canonical orbit

Date: 2026-10-28. Starting state: `d8741b3`. Status: new field-replacement mechanism and a general-type surface-fiber application, pending separate mathematical review. This gives an actual degree decrease under a relative-image hypothesis. Bigness of horizontal fixed support alone has not been shown to force that hypothesis.

## Result and provenance

The new construction replaces a rationally connected subfield $K\subset F=\mathbf C(X)$ by a generally different subfield $R\subset F$. Its degree is the degree of a suitable map of the generic fiber of the canonical-orbit quotient, rather than the degree of the original map. It is not merely a birational change of target.

The detailed field proof is in [canonical-orbit-moduli-descent.md](canonical-orbit-moduli-descent.md). The starting orbit identities and projective-faithfulness criterion are from [canonical representation](normal-closure-canonical-representation.md). The boundedness of a finite birational quotient with uniruled invariant field is the inherited [quotient regularization theorem](../../calabi-yau-threefold-hodge-bounds/work/birational-quotient-regularization.md), with its recorded proof status.

The preceding batch already proved uniform boundedness from a hyperelliptic rational curve fibration, canonical-pencil degree $2g-2$, and fixed-prime-gonality production in [covering-family-production.md](covering-family-production.md). Those are inherited applications here. The additional bounded source sector is a rational fibration whose generic **general-type surface** has a degree-two complete canonical, or base-defined pluricanonical, map onto a geometrically uniruled surface.

## An exact replacement field

Let $X$ be a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. Let $K\subset F=\mathbf C(X)$ have degree $e$ and a rationally connected projective model. Let $L/K$ be the normal closure, with groups

$$
G=\operatorname{Gal}(L/K),\qquad H=\operatorname{Gal}(L/F).
$$

Assume that the canonical-orbit representation is projectively faithful, as it is for a primitive non-Galois extension. Let $T$ be the connected Stein base of the resolved canonical-orbit map. Write

$$
C=\mathbf C(T),\qquad A=C^G,\qquad B=C^H.
$$

Then

$$
\boxed{L=KC,\qquad F=KB,\qquad K\cap C=A,\qquad[B:A]=e.}
\tag{1}
$$

Indeed, the Galois subgroup fixing $KC$ is the kernel of the faithful action of $G$ on $C$, so it is trivial. Since $C$ is algebraically closed in $L$ by the connected Stein factorization, $K/A$ is regular. The fields $K$ and $C$ are linearly disjoint over $A$, and passage to $H$-invariants gives $F=KB$.

Suppose the smooth projective generic fiber with field $K/A$ has a base-defined dominant generically finite rational map onto a geometrically uniruled variety, with image field $K_0$ and degree

$$
A\subset K_0\subset K,
\qquad [K:K_0]=d<\infty.
$$

Define

$$
\boxed{R=K_0B\subset F.}
\tag{2}
$$

Regularity and finite separable base change preserve the degree. More explicitly, both $[KB:K]$ and $[K_0B:K_0]$ equal $[B:A]=e$, so the tower formula gives

$$
\boxed{[F:R]=d.}
\tag{3}
$$

The geometric generic fiber of $R/B$ is uniruled, hence a projective model of $R$ is uniruled. This construction remains valid when the canonical-orbit fixed divisor is horizontal and big on the generic fiber. It uses a new image field of that fiber instead of trying to discard the fixed divisor.

If $\pi_1(X)$ is finite, an uniruled generically finite image of $X$ is rationally connected. To see this, pull the map back to the finite simply connected Calabi–Yau cover and compose with the maximal rationally connected fibration of a smooth target. A positive-dimensional nonuniruled base would contradict the direct-factor conclusion of Kollár–Larsen for the simply connected threefold. This is the precise inherited argument in [quotient regularization](../../calabi-yau-threefold-hodge-bounds/work/birational-quotient-regularization.md#from-uniruledness-to-rational-connectedness), which does not use Galoisness at this step. The infinite-fundamental-group source class is already Hodge bounded by the inherited geometric reduction.

Therefore, outside that already bounded class, $d<e$ produces a rationally connected target of **strictly smaller degree**. For $d=e$ the construction gives no decrease, and it supplies no general inequality between the old and new normal-closure volumes.

## The quadratic surface application

The following production statement does not require an original map to a rationally connected threefold.

**Proposition.** Suppose $X$ has a rational fibration onto a curve, with geometrically connected generic fiber $V$ on its smooth projective model. Assume $V$ is a surface of general type and a complete canonical or pluricanonical map defined over the base field is generically finite of degree two onto a geometrically uniruled surface. Then $X$ belongs to a uniformly Hodge-bounded class.

The canonical or pluricanonical map is intrinsically defined over the base field. If $R$ is its image field, then $F/R$ has degree two in characteristic zero. Its unique nonidentity automorphism gives an actual involution in $\operatorname{Bir}(X)$. The geometric generic fiber of a model of $R$ is uniruled, so the whole invariant-field model is uniruled. The inherited finite birational quotient theorem gives the uniform Hodge bound.

The use of a complete base-defined system is essential: a degree-two map that exists only after extending the generic base field need not supply an automorphism of $F$. Conversely, the theorem needs no regular action on smooth $X$, since the inherited quotient result already allows birational actions.

In the canonical-orbit situation, the replacement is exactly (2). For a primitive non-Galois original map, $e\ge3$, while the new map has degree two. Its normal closure is $F$ itself, of Kodaira dimension zero and canonical volume zero. Thus the replacement simultaneously leaves the general-type closure sector and lowers the degree. When $\pi_1(X)$ is finite, it also attains the minimum possible rationally connected degree: degree one would make $X$ rationally connected.

This enlarges the source-fibration production route to a specified class of **general-type** surface fibers. It does not assert that every generic surface arising from a canonical-orbit pencil has a quadratic uniruled canonical image.

## A bounded-degree surface replacement

More generally, suppose the complete canonical map of the generic general-type surface is generically finite onto a geometrically uniruled surface, of degree $d$. Then

$$
d\le36.
\tag{4}
$$

This is the classical canonical-degree estimate, not a new surface bound. On a smooth geometric minimal model, let $p_g\ge3$, let $M$ be the generated moving part after resolving the canonical system, and let $\Sigma$ be its image. The standard intersection and Bogomolov–Miyaoka–Yau inequalities give

$$
d(p_g-2)\le d\deg\Sigma=M^2
\le K_V^2\le9\chi(\mathcal O_V)
\le9(p_g+1).
$$

Thus $d\le9(p_g+1)/(p_g-2)\le36$. A primary source giving this proof is [Lai–Yeung, Proposition 1.1](https://www.math.purdue.edu/~yeungs/papers/surface-max-deg-TJM.pdf). The image-uniruledness hypothesis is used for the target produced by (2), not for inequality (4).

Consequently an original degree $e>36$ genuinely decreases in this branch, outside the already bounded infinite-fundamental-group class. If $e\le36$, the actual value $d<e$ is still a valid decrease, but the numerical ceiling alone does not ensure it. Except when $d=2$, bounded degree by itself supplies neither a non-general-type normal closure nor a uniform Hodge bound.

For the curve-fiber branch, the inherited canonical-pencil construction gives a replacement of degree $2g-2$, while the hyperelliptic branch is already bounded. Therefore a degree-minimal residual map whose canonical-orbit generic curve has genus $g$ must satisfy $e\le2g-2$. This is an optimized-degree consequence of the previous production theorem, not a new genus bound.

## What the one-dimensional orbit base controls

If $\dim T=1$, its quotients $T/H$ and $T/G$ are both rational curves. For $T/H$, a positive-genus curve would contribute a nonzero holomorphic one-form to a resolution of $X$, contradicting $H^1(X,\mathcal O_X)=0$. For $T/G$, rational connectedness of a model of $K$ gives the same conclusion. Hence the original extension is a base change of a degree-$e$ rational function

$$
\mathbf P^1=T/H\longrightarrow T/G=\mathbf P^1.
\tag{5}
$$

Because $G/H$ is the faithful permutation action of the normal closure, $T$ is the normal-closure curve of this cover. The degree-$e$ rational function has at most $2e-2$ branch values. Riemann–Hurwitz for the $G$-cover gives the qualitative bound

$$
g(T)\le1+|G|(e-2)\le1+e!(e-2).
\tag{6}
$$

This controls the base-cover curve at fixed $e$. It does not control the generic surface, its canonical volume, or the degree of its relative canonical map. Replacing the rational function in (5) by an arbitrary lower-degree function does not define a subfield of $F$ with the required generic surface family; the actual replacement (2) instead changes the relative image field.

## Limit of the descent

Coarse moduli of the generic fiber descends to $T/G$, so its functions are already in the old lower field $K$. The full relative canonical model preserves that field. A target MMP also preserves $K$, the extension degree, and the normal-closure field. None of these operations alone lowers the optimized field objective.

The replacement mechanism therefore has an explicit remaining hypothesis: the generic fiber must admit a **base-defined generically finite map of suitable degree to a geometrically uniruled image**. The complete canonical image supplies that input for the surface branches above. When the canonical map is birational onto a general-type image, or is only a pencil, no such degree decrease has been obtained. Horizontal negative integral norm coefficients still do not force an eligible relative image or bound their discrepancies.

The unrestricted Hodge bound remains unresolved. The new step is an actual source-field replacement and a quadratic surface-fiber production theorem; a general production theorem for the required relative image remains missing.
