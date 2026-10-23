# Positive prime degree of a nef minimum selector

Date: 2026-10-23. Status: new deduction, pending separate mathematical review. The positive-degree floor previously obtained from the span of an embedded prime surface holds for an arbitrary nef big minimum selector, even when its first complete system has a base. This supplies a uniform separation between positive-degree and exceptional annihilator divisors.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model. Let $H$ be an integral nef divisor attaining the minimum positive integral closed-movable volume, and put

$$
V=H^3>0,\qquad c=c_2(X)H,\qquad
r=h^0(X,H)=\frac{2V+c}{12}.
\tag{1}
$$

For every prime divisor $E$ with $H^2E>0$,

$$
\boxed{H^2E\ge r-3.}
\tag{2}
$$

No freeness, birationality of the first complete map, very ampleness, or Picard-rank hypothesis is needed. If $r\ge4$ and $D=\sum a_iE_i$ is effective, then

$$
\boxed{
\sum_{H^2E_i>0}a_i
\le\frac{H^2D}{r-3}.
}
\tag{3}
$$

In particular, $H^2D<r-3$ forces every component of $D$ to be contracted to dimension at most one by the full-ring ample-model morphism. If $r\ge3$, no prime can map to a point, all fibres have dimension at most one, and every exceptional image curve has polarization degree at least $r-2$. The degree floor alone does not bound the number or multiplicity of exceptional components.

## A nef big surface bound

Let $S$ be a smooth projective surface and let $L$ be an integral nef big divisor. Then

$$
\boxed{h^0(S,L)\le L^2+2.}
\tag{4}
$$

Here is a direct proof that also covers a composed pencil and a nonempty base. The assertion is immediate when $h^0(L)\le1$. Otherwise resolve the complete system and write on the resulting smooth surface

$$
\widetilde L=M+F,
\qquad F\ge0,
\qquad |M|\text{ free},
\qquad h^0(M)=h^0(L)=s.
\tag{5}
$$

Both $\widetilde L$ and $M$ are nef. If the complete map of $M$ has surface image, the image is nondegenerate in $\mathbf P^{s-1}$. The degree bound for a nondegenerate surface gives $M^2\ge s-2$, including the degree of the generically finite map. Moreover

$$
L^2-M^2=F(\widetilde L+M)\ge0.
\tag{6}
$$

Thus (4) follows in this case.

If the image is a curve, take the Stein factorization $g:\widetilde S\to C$. There is an ample line bundle $A$ on the smooth projective curve $C$ with $M=g^*A$. Put $a=\deg A\ge1$, and let $G$ be a general fibre. Connected fibres give

$$
s=h^0(C,A)\le a+1,
\qquad M\equiv aG.
\tag{7}
$$

The integral number $\widetilde L G$ is positive. Indeed, if it were zero, Hodge index for the big nef $\widetilde L$ would make $G^2<0$, since $G$ is numerically nonzero, whereas a fibre has square zero. Therefore $\widetilde L G\ge1$. Nefness and (5) imply

$$
L^2=\widetilde L M+\widetilde L F
\ge a\widetilde L G\ge a\ge s-1.
\tag{8}
$$

This is stronger than (4), and completes its proof.

The standard nondegenerate degree bound used in (6) is the same elementary degree-versus-span input already used in the [free selector image argument](free-endpoint-projective-normality.md). No classification of surface images or canonical surfaces is used here.

## Restriction to an arbitrary prime

Minimum volume gives the established [divisor-section exclusion](free-minimum-reduced-vertex-bound.md#divisor-section-exclusion)

$$
h^0(X,H-E)\le1\qquad(E>0).
\tag{9}
$$

For a prime divisor $E$, restriction therefore has image of dimension at least $r-1$ in $H^0(E,H|_E)$. Let $\nu:S\to E$ be a smooth resolution of its normalization, and set $L=\nu^*(H|_E)$. Pullback of sections is injective, even if $E$ is nonnormal. Thus

$$
h^0(S,L)\ge r-1,
\qquad L^2=H^2E.
\tag{10}
$$

The divisor $L$ is nef. When $H^2E>0$, it is also big, so (4) and (10) give $H^2E\ge r-3$. This proves (2); summing with the positive integral coefficients $a_i$ proves (3).

Finally write $H=f^*A$ on the full-ring ample model, with $A$ ample Cartier. If a prime $E$ maps onto a surface, projection formula makes $H^2E$ a positive integral multiple of the positive degree of that surface. Hence $H^2E=0$ is equivalent to $\dim f(E)\le1$. This identifies exactly the zero-degree exception in (3).

## Exceptional image and fibre dimension

The Cartier descent used here follows from the adjacent-power argument in [nef-big fourfold extension](nef-big-fourfold-extension.md#semiampleness-and-cartier-descent), also written for this threefold in the [locally trivial cutoff note](nef-big-locally-trivial-weight-cutoff.md#cartier-descent-and-tangent-pushforward). The base-point-free theorem makes $nH$ and $(n+1)H$ globally generated for all sufficiently large $n$. Their morphisms are constant on connected $f$-fibres and factor through the normal target. The ratio of the two descended line bundles descends $H$ itself; a positive ample multiple makes the ratio ample. Thus $A$ is an actual Cartier line bundle, not a rational numerical substitute.

Suppose $r\ge3$ and a prime divisor $E$ maps to a point. Then $H|_E\simeq\mathcal O_E$, and $E$ is integral and projective. Restriction has rank at most one, giving

$$
h^0(X,H-E)\ge r-1\ge2,
\tag{11}
$$

contrary to (9). Therefore

$$
\boxed{\text{no prime divisor maps to a point, and }\dim f^{-1}(y)\le1
\text{ for every }y\in Y.}
\tag{12}
$$

The second assertion follows because a two-dimensional fibre in the smooth threefold would contain a prime divisor. In particular $f$ is semismall. This does not assert that it is small: exceptional divisors over curves can remain. The hypothesis $r\ge3$ holds whenever $V\ge13$, by (1), nonnegativity of $c$ and integrality of $r$.

Let $E$ be an exceptional prime with image the integral curve $C$. The restriction image of $H^0(X,H)$ on $E$ has dimension at least $r-1$, again by (9). Those sections factor through $C$, because $H=f^*A$ and $f_*\mathcal O_X=\mathcal O_Y$. Pulling them further to the normalization $\overline C$ retains their independence. For a line bundle of degree $a$ on an integral normalized projective curve, $h^0\le a+1$. Consequently

$$
\boxed{A\cdot C\ge r-2.}
\tag{13}
$$

This argument permits monodromy of the exceptional curves, a singular image curve, and a nonnormal exceptional divisor. It does not require the first complete map to embed $C$ or even to be everywhere defined on it.

The [exceptional-curve rank calculation](minimum-selector-exceptional-curve-rank.md) combines (13) with the orbifold Chern correction. The absence of point fibres also makes $R^2f_*\Omega_X^1=0$, by the fibre-dimension bound for coherent higher direct images. It supplies eventual vanishing of $H^1(X,T_X(-mH))$ by Serre duality and Serre vanishing, but gives no uniform onset by itself; the [cutoff note](nef-big-locally-trivial-weight-cutoff.md) keeps this separate from its uniform locally trivial bound.

## Quantitative annihilator consequence

The degree floor has the following numerical implication for any effective annihilator divisor satisfying the inequalities supplied by the nef negative-tangent argument. Suppose

$$
e=H^2D>0,\qquad e<\frac{mV}{2},
\qquad c\ge me-\frac{e^2}{V}.
\tag{14}
$$

Put $\delta=r-3$. By (2), $e\ge\delta$. The quadratic on the right of (14) is increasing for $0\le e<mV/2$, so

$$
c\ge m\delta-\frac{\delta^2}{V}.
\tag{15}
$$

If $0\le c\le2V+24$, $V\ge137$ and $m\ge7$, this is impossible. It suffices to take $m=7$. As a function of $c$ on this interval,

$$
7\delta-\frac{\delta^2}{V}-c,
\qquad \delta=\frac{2V+c-36}{12},
\tag{16}
$$

is strictly decreasing: its derivative is $-5/12-\delta/(6V)<0$. At the largest allowed $c=2V+24$, one has $\delta=V/3-1$, and (16) is

$$
\boxed{\frac{2V}{9}-\frac{91}{3}-\frac1V>0
\qquad(V\ge137).}
\tag{17}
$$

Thus every effective annihilator in that range satisfying the nef HN alternative has $H^2D=0$. The exceptional components cannot be discarded when studying the tangent cohomology on the smooth source. Passing from this numerical conclusion to vanishing on the ample model requires the separate nef HN and cohomological descent arguments; it is not a consequence of the degree bound alone.

## Scope

This removes very ampleness and freeness from the prime-degree estimate and excludes all point-contracted divisors once $r\ge3$. Curve-exceptional primes remain possible, and freeness and volume boundedness remain open. Positive-degree annihilators cost at least $r-3$; every remaining annihilator is supported on the exceptional divisor of the canonical ample model.
