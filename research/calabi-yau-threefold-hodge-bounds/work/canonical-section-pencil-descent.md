# Canonical-section and cover reduction

Date: 2026-10-22. Status: new extension of the accepted nef-big pencil argument and a separate low-degree image reduction. The first new point is a bound excluding horizontal exceptional curves on a Du Val resolution, which makes the canonical pencil descend to the actual Cartier section. The second forces rational connectedness of the large-section image in complete-map degrees four through six. No unchanged input is re-audited.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, and let $L$ be an integral nef big divisor with $c_2(X)L>0$. Suppose that $|L|$ has no fixed divisor, its complete rational map has image of dimension two, and a general member $S\in|L|$ is normal with only Du Val singularities. Then

$$
\boxed{\text{a smooth flop model of }X\text{ is fibred, or }L^3\le83.}
\tag{1}
$$

The second alternative gives the accepted bounded-volume and hence birational and Hodge-bounded branch. This extends the smooth-section result in [nef-big-pencil-map-bound.md](nef-big-pencil-map-bound.md) to normal canonical sections. It does not assume that $L$ minimizes the intrinsic Chern value, so it also applies to a nef endpoint obtained by section-preserving volume descent.

The normal canonical hypothesis is explicit. For a Cartier surface in a smooth threefold, normal canonical singularities are precisely Du Val singularities. Log canonicity of the pair $(X,S)$ alone does not supply this hypothesis.

There is also a separate conclusion for a generically finite complete map of degree $\delta\in\{4,5,6\}$. Writing $r=h^0(X,L)$, its image has rationally connected normalization whenever $r$ reaches the threshold below. Below that threshold the displayed uniform volume bound already holds.

| Degree $\delta$ | Threshold for a rationally connected image | Volume bound below the threshold |
| --- | --- | --- |
| $4$ | $r\ge12$ | $L^3\le65$ |
| $5$ | $r\ge8$ | $L^3\le41$ |
| $6$ | $r\ge6$ | $L^3\le29$ |

This assertion requires no smooth or canonical member of $|L|$. It concerns the target of a rational map; applying a theorem about proper generically finite morphisms still requires removing the actual base locus or an additional argument.

## The crepant canonical pencil

Put

$$
V=L^3,\qquad m=c_2(X)L>0,\qquad r=h^0(X,L).
$$

Nef-big vanishing, parity and Riemann–Roch give

$$
2V+m=12r,\qquad m\in2\mathbf Z_{>0},\qquad V\le6r-1.
\tag{2}
$$

Let $\pi:T\to S$ be the minimal Du Val resolution. It is crepant, its singularities are rational, and its exceptional components are smooth rational $(-2)$-curves. These standard surface facts are recalled in [Reid, *Minimal Models of Canonical 3-Folds*, §0.1–0.3](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/reid2.pdf).

Adjunction and the restriction sequences on $X$ give

$$
K_T=\pi^*K_S=\pi^*(L|_S),\qquad
K_T^2=V,\qquad q(T)=0,\qquad p_g(T)=r-1.
\tag{3}
$$

In particular, $T$ is a minimal surface of general type. The complete canonical system of $T$ is the pullback of the complete restriction of $|L|$ to $S$. Its image is a curve. Since $q(T)=0$, the connected canonical pencil has rational base.

Use the canonical-pencil decomposition of [Beauville, §1.1 and Lemma 1.2](https://math.univ-cotedazur.fr/~beauvill/pubs/ac.pdf#page=3):

$$
K_T\sim Z+aF,\qquad a=p_g(T)-1=r-2,
\tag{4}
$$

where $Z$ is the effective fixed part and $F$ is a general member of the moving pencil. Before resolving its possible base points, one has

$$
V\ge a^2F^2,\qquad V\ge aK_TF,
\qquad F^2\in\mathbf Z_{\ge0}.
\tag{5}
$$

If $r\ge10$, then $(r-2)^2>6r-1\ge V$. Thus $F^2=0$, and the moving pencil is free. Write $\varphi:T\to\mathbf P^1$ for its morphism. Its smooth general fibre has

$$
f:=K_TF=2g(F)-2>0,
\qquad f\le\frac{6r-1}{r-2}<8.
$$

Consequently

$$
f\in\{2,4,6\},\qquad ZF=f.
\tag{6}
$$

This is the same complete-system numerical reduction used in the smooth-section note. The next step is needed because a free pencil on $T$ need not descend through $\pi$ without additional information.

## Excluding a horizontal exceptional curve

Let $C$ be an exceptional component of $\pi$. Then

$$
C^2=-2,\qquad K_TC=0.
$$

Suppose $C$ is horizontal for $\varphi$, and put $e=FC\in\mathbf Z_{>0}$. Let $z$ be its coefficient in $Z$. Equation (4) gives

$$
0=K_TC=ZC+ae.
$$

All other prime components of $Z$ intersect $C$ nonnegatively. Therefore $z>0$ and

$$
ae\le2z.
\tag{7}
$$

On the other hand, $F$ is nef, so equation (6) gives

$$
ze\le ZF=f.
\tag{8}
$$

Combining them produces the uniform obstruction

$$
\boxed{a e^2\le2f\le12.}
\tag{9}
$$

If $r\ge15$, then $a=r-2\ge13$, contradicting (9). Hence every exceptional component is vertical. Each connected exceptional fibre of $\pi$ is therefore mapped by $\varphi$ to a single point.

The pencil consequently descends to a morphism

$$
\overline\varphi:S\to\mathbf P^1.
\tag{10}
$$

For a direct descent argument, take the image of $(\pi,\varphi)$ in $S\times\mathbf P^1$. Its projection to $S$ is proper and birational, and all its fibres are zero-dimensional because $\varphi$ is constant on each $\pi$-fibre. It is finite, and normality of $S$ makes this finite birational projection an isomorphism. A general fibre of (10) avoids the finitely many singular points of $S$ and has $L$-degree $f\le6$.

The multiplicity estimate (9) is the essential extra step. The existence of a free pencil on a resolution alone would not establish (10).

## The pencil lemma for a singular Cartier section

The nef-big pencil lemma from [nef-big-pencil-map-bound.md](nef-big-pencil-map-bound.md) remains valid when its smooth section is replaced by a reduced irreducible Cartier divisor carrying a morphism to $\mathbf P^1$. This is an extension of that lemma’s stated scope, not an application of a smoothness assumption to a singular surface.

Indeed, let $A=\overline\varphi^*\mathcal O_{\mathbf P^1}(1)$ and use its two generating sections. The kernel of

$$
\mathcal O_X^2\longrightarrow i_*A
\tag{11}
$$

is locally free of rank two even at a singular point of $S$. Locally, $S$ is defined by one nonzerodivisor $t$ in the regular local ring of $X$, and $A$ is free over $\mathcal O_X/(t)$. One of the two generating coefficients is a unit locally, so the kernel has a free basis obtained from $(t,0)$ and a relation between the two coefficients.

The Chern calculation is unchanged: $c_1(\mathcal E)=-L$ and $c_2(\mathcal E)=[F_S]$, where $F_S$ is a general fibre of (10). In this application $F_S$ avoids the singular points. Irreducibility and the local elementary-transform form also give the same saturation argument in $\mathcal O_X^2$. The remaining destabilization, fixed ample-degree bound, integral limiting class and Hodge-index argument take place on the smooth ambient $X$ and use no smoothness of $S$.

It follows that

$$
L\cdot F_S<\sqrt V-1
\quad\Longrightarrow\quad
\text{a nonzero integral movable }D\text{ with }LD^2=0
\text{ and }\operatorname{vol}(D)=0.
\tag{12}
$$

The accepted smooth movable realization and semiampleness theorem then gives a fibred smooth flop model of $X$.

This Cartier scope is consistent with the elementary-transform construction in [Paoletti, Theorem 3.1 and its proof](https://arxiv.org/pdf/alg-geom/9303005#page=9), whose divisor is reduced and irreducible but need not be smooth. Paoletti’s ambient positivity hypothesis is ample; the nef-big replacement remains the separate accepted argument cited above.

## The canonical-section volume bound

If $r\le14$, equation (2) gives $V\le83$. If $r\ge15$, the pencil descends by (9)–(10), and its fibre has $L$-degree at most six. When $V>49$, inequality (12) applies. Thus a nonfibred smooth birational class has $V\le49$ in this second case. Combining the two cases proves (1).

There is no inference here that an arbitrary fixed-divisor-free complete system has a normal canonical general section. In particular, the nearby general-member statement used in [Höring–Voisin, §2.A](https://arxiv.org/pdf/1009.2853#page=6), citing Kawamata’s Proposition 4.2, supplies log canonicity of a pair in its ample canonical-Calabi–Yau scope; it does not establish the Du Val hypothesis of this note. Nonnormal or noncanonical sections remain outside the argument.

## A rationally connected low-degree image

Now suppose the complete rational map is generically finite of degree $\delta$ onto the integral nondegenerate threefold $Z\subset\mathbf P^{r-1}$. Resolve its base ideal and write the pullback of $L$ as a free moving divisor plus an effective divisor. As in [nef-big-pencil-map-bound.md](nef-big-pencil-map-bound.md#a-complete-map-of-degree-at-least-seven), volume monotonicity gives

$$
\delta\deg Z\le V\le6r-1.
\tag{13}
$$

We claim that

$$
\boxed{\deg Z<2(r-3)\Longrightarrow
\text{the normalization of }Z\text{ is rationally connected}.}
\tag{14}
$$

Choose a smooth projective resolution $Y\to Z$ and let $H$ be the pullback of the hyperplane bundle. It is nef, big and globally generated. The smooth threefold $Y$ is dominated generically finitely by a resolution of $X$, so pullback of holomorphic one-forms gives $q(Y)=0$.

A general member $T\in|H|$ is smooth and irreducible. Kawamata–Viehweg vanishing applied to $K_Y+H$, together with Serre duality and the restriction sequence, gives

$$
H^1(Y,\mathcal O_Y)\simeq H^1(T,\mathcal O_T),
\qquad q(T)=0.
\tag{15}
$$

The image $\overline T$ is a general hyperplane section of $Z$, nondegenerate in $\mathbf P^{r-2}$ and of degree $\deg Z$. [Beauville, Lemma 1.4](https://math.univ-cotedazur.fr/~beauvill/pubs/ac.pdf#page=3) applies to an irreducible nondegenerate projective surface, allowing singularities: if it is not birationally ruled, its degree in $\mathbf P^N$ is at least $2N-2$. Under (14), $\overline T$, and hence $T$, is therefore birationally ruled. Equation (15) makes its ruling base rational, so $T$ is a rational surface.

These moving rational surfaces connect general points of $Y$ by chains of rational curves. Indeed, choose general hyperplane members through two general points. Their intersection contains a curve meeting the open set where $Y\to Z$ is an isomorphism. A general point on that intersection can be connected to each chosen point inside the corresponding rational surface. Thus $Y$ is rationally chain connected, hence rationally connected in characteristic zero. Rational connectedness passes to its proper birational image, the normalization of $Z$. This proves (14).

Combining (13) with (14), rational connectedness follows whenever

$$
6r-1<2\delta(r-3),
\qquad\text{equivalently}\qquad
(2\delta-6)r>6\delta-1.
\tag{16}
$$

For $\delta=4,5,6$, these are respectively $r\ge12$, $r\ge8$, and $r\ge6$. When the corresponding threshold fails, $V\le6r-1$ gives $65$, $41$, and $29$. This proves the table.

In degree six there is also an exact arithmetic corollary. Let $M$ be the free moving divisor on the base-ideal resolution, put $\beta=V-M^3\in\mathbf Z_{\ge0}$, and write $\deg Z=r-3+k$ with $k\in\mathbf Z_{\ge0}$. Then

$$
\boxed{2\beta+m=36-12k,\qquad k\in\{0,1,2\},\qquad m\le36.}
\tag{17}
$$

This follows by substituting $M^3=6\deg Z$ into (2). It bounds the Chern degree but leaves the cube positive and potentially large; no nonpositive-cube selector follows from (17) alone.

## Remaining map issue

The surface-image argument now tolerates all normal canonical general sections. Nonnormal and noncanonical sections remain outside it. For complete-map degrees four through six, large section count forces an actual rationally connected normal target, while small section count gives an absolute volume bound.

The latter result supplies a target hypothesis for a finite-cover approach, but does not itself supply a morphism from the original Calabi–Yau threefold. A fixed-divisor-free system can still have base curves. If it is globally generated, its map factors through the normalization as a proper generically finite morphism of the same degree, and a theorem formulated for that setting becomes applicable. In the presence of a base locus, resolving it changes the source and that source is no longer a smooth Calabi–Yau threefold. Degrees two and three also remain outside the rational-connectedness deduction (16).

## Follow-up

The separate [bounded-degree morphism theorem](bounded-degree-rationally-connected-map.md) is now proved for arbitrary Picard rank, including a divisorial Stein factor. Hence the globally generated degree-four-through-six branch described above is Hodge bounded. It still gives no regularization of the system with a base locus.
