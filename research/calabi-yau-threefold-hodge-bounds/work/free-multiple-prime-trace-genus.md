# Genus of a prime trace on a free multiple

Date: 2026-10-25. Status: new actual geometric obstruction, pending separate mathematical review. A very general free double section of the small minimum model contains no integral rational curve, including a singular rational curve. More generally, the normalization genus of a divisor-swept curve on a free multiple has a lower bound in the minimum's section dimension. The argument does not construct the nef class needed for the half-canonical residual contradiction.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model, and let $H$ be its integral nef-big minimum-volume selector. Write

$$
V=H^3,\qquad r=h^0(X,H),\qquad
h:X\longrightarrow Y,\qquad H=h^*A_Y,
\tag{1}
$$

where $A_Y$ is ample Cartier on the full-ring model. Suppose $|qH|$ is free for an integer $q\ge2$, and let $T\in|qH|$ be very general.

**Rational-curve theorem.** Every integral rational curve $C\subset T$ is contracted by $h$ in either of the following cases:

* $q\ge3$;
* $q=2$ and $r\ge5$.

Here rational means that the normalization is $\mathbf P^1$; smoothness of $C$ is not required. If $h$ is small, a very general $T$ avoids all its exceptional fibers. Consequently

$$
\boxed{q=2,\quad r\ge5,\quad h\text{ small}
\quad\Longrightarrow\quad
T\text{ contains no integral rational curve}.}
\tag{2}
$$

This applies to the actual Chern-poor free-double interface in [the canonical-section Riemann–Roch theorem](canonical-section-riemann-roch-competitor.md#exact-lifting-on-a-free-multiple). In particular its established range $V\ge730$ and $7c_2(X)H<2V-24$ satisfies the hypotheses. No freeness of the original $|H|$ is needed.

There is also a genus bound for a different, explicit class of curve families. Suppose curves on very general members of $|qH|$ have a dominating incidence family whose evaluation image in $X$ is a prime divisor $E$, with $H^2E>0$. For the normalization genus of a general such curve,

$$
\boxed{
g(C^\nu)\ge1-q+\frac{q(q-1)}2H^2E
\ge1-q+\frac{q(q-1)}2(r-3).
}
\tag{3}
$$

In particular, for a free double,

$$
\boxed{g(C^\nu)\ge H^2E-1\ge r-4.}
\tag{4}
$$

For positive genus this is a divisor-sweep statement. It does not exclude a family covering the whole threefold.

## A nef-big sectional genus

Let $P$ be a smooth projective surface and let $L$ be an integral nef-big divisor. Set

$$
e=L^2>0,\qquad g(L)=1+\frac{e+K_PL}{2}.
\tag{5}
$$

Then $g(L)\ge0$. Indeed, if $K_PL\ge0$, this is immediate. If $K_PL<0$, nefness excludes an effective canonical divisor, so $p_g(P)=0$. Moreover $H^0(P,-L)=H^1(P,-L)=0$, the latter by the negative form of Kawamata–Viehweg vanishing; see [Esnault–Viehweg, Corollary 5.12(c)](https://page.mi.fu-berlin.de/esnault/books/esvibuch.pdf#page=53). Riemann–Roch and Serre duality give

$$
\boxed{g(L)-q(P)=\chi(P,-L)=h^0(P,K_P+L)\ge0.}
\tag{6}
$$

This proves the assertion even when $|L|$ has a base or no member.

If a free subsystem of $|qL|$ has a smooth connected general member $\Gamma$, adjunction gives the exact identity

$$
\begin{aligned}
g(\Gamma)
&=1+\frac{q^2e+qK_PL}{2}\\
&=1-q+qg(L)+\frac{q(q-1)}2e.
\end{aligned}
\tag{7}
$$

Thus (3) will bound the actual normalization genus, rather than the arithmetic genus of a possibly singular trace downstairs.

## Rational curve incidence and effective prime section

We extend the smooth-rational-curve argument in [rational negative-curve effective lifting](rational-negative-curve-effective-lifting.md#effective-prime-section) to singular rational curves.

For each degree, consider maps $f:\mathbf P^1\to X$ birational onto their integral image, together with a member $T\in|qH|$ containing that image. These incidence spaces have countably many finite-type components and strata. Remove the closures of the images in $|qH|$ of every nondominating component. A rational curve on a remaining very general $T$ therefore belongs to a component dominating $|qH|$.

Let $E$ be the closure of the evaluation image of that component in $X$. It cannot be all of $X$: a covering family of rational curves would make the Calabi–Yau threefold uniruled. It cannot be a curve either, since a fixed curve cannot be contained in a general member of a free system. Hence $E$ is a prime divisor.

Suppose $H^2E>0$. Resolve the normalization and put

$$
\mu:P\longrightarrow E,\qquad L=\mu^*(H|_E),
\qquad L^2=H^2E=e>0.
\tag{8}
$$

The pulled-back subsystem of $|qL|$ is free with surface image. A general member $\Gamma$ is smooth by Bertini and connected because $H^1(P,-qL)=0$, hence integral. Its image is the generically reduced integral trace $E\cap T$. This proper intersection of Cartier divisors in the smooth threefold is Cohen–Macaulay, so generic reducedness makes the entire intersection reduced. It contains the rational image curve and therefore equals it scheme-theoretically for general members of the incidence component.

The map $\Gamma\to E\cap T$ is birational: a general trace is not contained in the locus where $\mu$ is not an isomorphism. Therefore $\Gamma$ is the normalization of the possibly singular rational curve and has genus zero. The countably many prime divisors and resolutions arising from the incidence components can all be included in the very-general exclusions. The argument consequently applies to every integral rational curve on the chosen $T$.

If $H^2E=0$, the full-ring morphism maps $E$ to a curve or a point. Every component of a general $E\cap T$ is contracted to a point; a point-image prime is avoided by a general free member. This gives precisely the contraction alternative.

The same trace construction applies to a dominating incidence family of curves of any fixed normalization genus whose evaluation image is a prime divisor. Its general normalized curve is a smooth member of $|qL|$ on (8). Equation (7), followed by the actual [positive-prime degree floor](minimum-selector-positive-prime-degree.md#result), proves (3).

## The rational trace of a double

For a rational trace, adjunction on $P$ gives

$$
q^2e+qK_PL=-2.
\tag{9}
$$

Integrality forces $q$ to divide $2$. This excludes $q\ge3$ without a numerical bound for $r$.

For $q=2$, equation (7) becomes $0=e-1+2g(L)$. Since $e\ge1$ and $g(L)\ge0$, it follows that

$$
e=1,\qquad g(L)=0,\qquad K_PL=-3.
\tag{10}
$$

The section budget is exact. Restrict to the smooth rational $\Gamma\in|2L|$:

$$
0\longrightarrow\mathcal O_P(-L)
\longrightarrow\mathcal O_P(L)
\longrightarrow\mathcal O_\Gamma(L)
\longrightarrow0.
\tag{11}
$$

The first term has zero $H^0$ and $H^1$, while $L\Gamma=2$. Consequently

$$
\boxed{h^0(P,L)=h^0(\mathbf P^1,\mathcal O(2))=3.}
\tag{12}
$$

Pullback of sections from the possibly nonnormal $E$ to $P$ is injective. The minimum's actual divisor-section exclusion says $h^0(X,H-E)\le1$. Therefore

$$
r\le h^0(X,H-E)+h^0(E,H|_E)
\le1+h^0(P,L)=4.
\tag{13}
$$

Thus a noncontracted rational curve on a very general free double forces $r\le4$. This proves the theorem. The degree floor $e\ge r-3$ and $e=1$ give the same contradiction.

## The actual half-canonical surface

In the small-model free-double range, a very general $T$ is smooth, $A=H|_T$ is ample, and

$$
K_T=2A,\qquad A^2=2V,\qquad
\operatorname{Pic}(X)\simeq\operatorname{Pic}(T).
\tag{14}
$$

The theorem removes all integral curves of geometric genus zero from this actual surface. Every integral curve on $T$ therefore has normalization genus at least one, whether or not its self-intersection is negative. The conclusion is stronger than exclusion of smooth rational negative curves.

It does not identify the effective and nef cones. A positive-genus integral curve may still have negative square, and the half-canonical relation gives

$$
C^2=2p_a(C)-2-2AC.
\tag{15}
$$

For a nef $Q$, the inequality $(A-Q)C<0$ need not make $Q+C$ nef: its degree on $C$ is $QC+2p_a(C)-2-2AC$. Excluding rational curves does not erase this possible negative degree.

This is a geometric restriction on the existing surface. Constructing a nonzero nef $L$ with $h^0(T,A-L)\ge2$, or controlling the remaining positive-genus negative curves, is still needed to contradict the accepted half-canonical residual bound. No unrestricted Chern-ratio, volume or Hodge bound is claimed.
