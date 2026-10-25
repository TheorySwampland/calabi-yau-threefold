# Focal plane-curve family and volume

Date: 2026-10-25. Status: completed handoff with the primary classification scope checked; the deduction awaits separate mathematical review. A covering family of dimension at least three whose general first image is an integral plane curve of degree at least four forces the actual minimum volume to be at most $36$. The proof produces a fourfold covered by planes and retains the covering and maximal-component hypotheses in the classification step.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model. Let $H$ be an integral nef-big minimum-volume selector whose complete first system is birational, and put

$$
V=H^3,\qquad r=h^0(X,H),\qquad
\phi_H:X\dashrightarrow Z\subset\mathbf P^{r-1}.
\tag{1}
$$

Suppose an algebraic family of distinct integral curves covers $X$, has dimension at least three, and the $\phi_H$-image of its general curve spans a plane and has degree at least four in that plane. Then

$$
\boxed{r\le6,\qquad V\le36.}
\tag{2}
$$

No freeness of $|H|$, smallness of its full-ring model, or smoothness of the first image is assumed. The degree in the hypothesis is the degree of the image curve, so it remains meaningful when the original system has a base. This strengthens the dimension-six criterion in [plane-curve family and actual volume](plane-curve-family-volume-bound.md) in its stated degree-at-least-four scope.

## The focal calculation produces a fourfold

The image $Z$ is integral, nondegenerate, and nonuniruled. Passing to the image family preserves dimension and distinctness: a general covering curve meets the open set on which $\phi_H$ is an isomorphism.

Let $W$ parametrize the image curves $\Gamma_w$, and let $\Sigma$ be their family of span planes. The span map has finite general fibers. Indeed, a plane not contained in $Z$ contains only finitely many integral curve components of its intersection with $Z$. If the general span plane were contained in $Z$, those planes would cover $Z$, making it uniruled. Consequently

$$
d:=\dim\Sigma=\dim W\ge3.
\tag{3}
$$

After shrinking and a generically étale base change, the curve family is available over a smooth open subset of $\Sigma$. Let $Y$ be the closed union of the planes. On a general plane $\Lambda\simeq\mathbf P^2$, the characteristic map of the universal plane family is

$$
\chi_\Lambda:T_\Lambda\Sigma\otimes\mathcal O_\Lambda
\longrightarrow
N_{\Lambda/\mathbf P^{r-1}}
\simeq\mathcal O_\Lambda(1)^{\oplus(r-3)}.
\tag{4}
$$

At a general smooth point $x$ of $\Gamma\subset Z$, every parameter tangent lifts to the curve incidence, and its evaluated tangent lies in $T_xZ$. Modulo $T_x\Lambda$, the image of (4) therefore lies in

$$
(T_xZ+T_x\Lambda)/T_x\Lambda,
$$

which has dimension at most two because the intersection contains $T_x\Gamma$. Thus every three-by-three minor of (4) vanishes along a dense open subset of $\Gamma$.

These minors are cubic forms on $\Lambda$. An integral plane curve of degree at least four cannot be contained in a nonzero cubic, so all minors vanish identically. The evaluation map from the universal plane family has differential of rank at most $2+2$ at a general point. Generic smoothness gives

$$
\dim Y\le4.
\tag{5}
$$

The union contains $Z$. If it had dimension three, it would equal $Z$ and cover it by planes, again contradicting nonuniruledness. Hence $Y$ is an integral fourfold covered by $\Sigma$.

## The precise plane-family classification

The input is [Mezzetti–Portelli, Theorem 1.2, printed p. 3](https://arxiv.org/pdf/alg-geom/9604002#page=3), recording Segre's theorem for a maximal-dimensional component of the linear-space variety of an integral projective variety. For a fourfold and planes, the possible maximal dimensions at least three are six, four, and three, with respective conclusions: a linear fourfold, a scroll in $\mathbf P^3$'s, or a quadric fourfold.

We use this only with a maximal component whose planes cover $Y$. The original $\Sigma$ already covers. If the maximal dimension is three, a component containing $\Sigma$ is maximal and covers. If it is at least four, a maximal component cannot be confined to a proper subvariety of dimension at most three, since such a subvariety has at most a three-dimensional plane family.

This covering scope agrees with the paper's standing assumption on printed p. 2 and its explicit fourfold application in the [proof of Theorem 1.4, printed p. 4](https://arxiv.org/pdf/alg-geom/9604002#page=4). The smooth-threefold classification in that theorem is not applied to the possibly singular $Z$.

Thus the actual host $Y$ has one of the three forms above. In the linear and quadric cases its span has dimension at most four and five respectively. Since $Z$ is nondegenerate, these cases give $r\le5$ and $r\le6$.

## A scroll produces an actual prime

In the scroll case use its ruling incidence over a curve $B$, whose fibers are linear $\mathbf P^3$'s, with evaluation onto $Y$. This permits a singular scroll or a rational ruling map; no morphism $Z\to B$ is assumed.

A component of the inverse image of $Z$ dominating $Z$ also dominates $B$. Otherwise $Z$ would lie in one ruling $\mathbf P^3$ and equal that linear space, contradicting nonuniruledness. Its general fiber over $B$ has dimension two. A three-dimensional fiber would contain the entire ruling $\mathbf P^3$ in $Z$, which is likewise impossible.

Choose an integral surface component of a general such fiber meeting the birational open of $Z$, and let $E\subset X$ be its strict transform. This is an actual effective prime. The ambient hyperplanes containing the corresponding $\mathbf P^3$ form a vector space of dimension $r-4$. Their sections of $H$ vanish on $E$, giving

$$
h^0(X,H-E)\ge r-4.
\tag{6}
$$

The [actual minimum prime-section exclusion](minimum-selector-positive-prime-degree.md#result) gives $h^0(X,H-E)\le1$. Therefore the scroll case also has $r\le5$. This uses an actual prime and its vanishing sections, without extending the scroll ruling across the base of $\phi_H$.

All cases give $r\le6$. Finally nef-big vanishing and Calabi–Yau Riemann–Roch yield

$$
r=\frac V6+\frac{c_2(X)H}{12},
\qquad c_2(X)H\ge0,
\qquad V\le6r\le36.
\tag{7}
$$

This proves (2). The family hypothesis is not produced for an arbitrary minimum selector, and plane curves of degree two or three do not satisfy the cubic-minor argument. No unrestricted volume or Hodge bound is claimed.
