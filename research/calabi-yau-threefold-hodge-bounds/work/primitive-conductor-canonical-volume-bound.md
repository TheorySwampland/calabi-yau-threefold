# Primitive conductor and canonical volume

Date: 2026-10-23. Status: new deduction from the established stable-section resolution and classical Castelnuovo inequality, pending separate mathematical review. This excludes the high-degree conductor branch when $c_2(X)L\ge2L^3$, without making the primitive system globally free.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with $\rho(X)=1$, let $L$ be numerically primitive and ample, and put

$$
d=L^3\ge730,\qquad c=c_2(X)L,\qquad
r=h^0(X,L)=\frac{2d+c}{12}.
$$

For a general integral stable section $D\in|L|$, let $T\subset D$ be its reduced nonnormal locus and set $e=L\cdot T$, with $e=0$ if $D$ is normal. Then

$$
\boxed{0\le e<d/2,\qquad
3r-10\le\frac{(d-2e)^2}{d}.}
\tag{1}
$$

Equivalently,

$$
\boxed{c\le2d+40-16e+\frac{16e^2}{d}.}
\tag{2}
$$

In particular, $c\le2d+40$ throughout this primitive birational range. If $c\ge2d$, then

$$
\boxed{e\le2.}
\tag{3}
$$

Thus every high-degree conductor component, and therefore the associated multi-sheeted nonnormal exceptional-surface branch in [the normalization budget](exceptional-normalization-fibre-budget.md), is absent in this Chern range. Equation (3) bounds the total degree of the reduced conductor, not only its individual components.

More precisely, for $c\ge2d$, a conductor of total degree one requires $c-2d\le24$, and total degree two requires $c-2d\le8$. Consequently $c\ge2d+28$ forces a normal general section. Normality does not imply canonical singularities or freeness of $L$.

## Holomorphic canonical sections on the resolution

Use the general stable section and resolution constructed in [the stable-section note](primitive-stable-section-exceptional-surface.md) and [the genus argument](exceptional-normalization-fibre-budget.md#a-stable-section-bounds-the-arithmetic-genus). Let $q:Z\to D$ be the normalization followed by its minimal log resolution. On the smooth surface $Z$ one has

$$
K_Z+\Gamma=A:=q^*(L|_D),
\tag{4}
$$

where $\Gamma$ is reduced and effective. The strict transform of the normalization conductor occurs with coefficient one. The other components of $\Gamma$ are exceptional over singular points of $D$. This is the log-Gorenstein classification in [Liu–Rollenske, §2.2, pp. 6–7](https://arxiv.org/pdf/1307.1999#page=6), already used in the linked genus argument.

Every component of $\Gamma$ maps into the complete base locus of $|L|$: a general $D$ is smooth outside that locus by Bertini. Every restricted ambient section therefore pulls back to a section of $A$ vanishing along each component of $\Gamma$. Since its coefficients are one, division by this fixed boundary gives an injection

$$
H^0(D,\omega_D)\hookrightarrow H^0(Z,K_Z).
\tag{5}
$$

Here the left-hand section space is the complete restriction of $H^0(X,L)$, by $H^1(X,\mathcal O_X)=0$, and has dimension $r-1$. Thus $p_g(Z)\ge r-1$. No equality with the geometric genus of the normalization is needed.

The rational map of the subsystem (5) is the restriction of $\phi_{|L|}$ to a general $D$. The [primitive birationality theorem](primitive-birationality-divisible-dual-span.md) makes that restriction birational onto its surface image. Hence $Z$ is of general type and its complete canonical map is birational as well.

## Lower and upper canonical volume

Let $Z_{\min}$ be the minimal model of $Z$. Classical Castelnuovo gives

$$
\operatorname{vol}(K_Z)=K_{Z_{\min}}^2
\ge3p_g(Z)-7\ge3r-10.
\tag{6}
$$

The birational-canonical-map hypothesis and the stronger version including irregularity are recalled in [Mendes Lopes–Pardini–Pirola, Introduction, p. 2](https://arxiv.org/pdf/1102.0787#page=2). Only (6) is used here.

The divisor $A$ is nef and big, with $A^2=d$. The normalization conductor maps generically two-to-one onto the reduced nonnormal locus $T$. All remaining components of $\Gamma$ map to points. Therefore

$$
A\Gamma=2e,\qquad AK_Z=d-2e.
\tag{7}
$$

Write the Zariski decomposition $K_Z=P_K+N_K$, where $P_K$ is nef and big and $N_K$ is effective. Since $A$ is nef,

$$
0<AP_K\le AK_Z=d-2e.
$$

Hodge index now gives

$$
\operatorname{vol}(K_Z)=P_K^2
\le\frac{(AP_K)^2}{A^2}
\le\frac{(d-2e)^2}{d}.
\tag{8}
$$

This proves (1), and substitution of $12r=2d+c$ proves (2). The upper bound concerns canonical volume, rather than the self-intersection of a possibly nonminimal canonical divisor.

## Exclusion in the Chern range

If $c\ge2d$, equations (1) and (6) give

$$
d-10\le\frac{(d-2e)^2}{d},
\qquad e\left(1-\frac ed\right)\le\frac52.
$$

The function on the left is increasing for $0\le e<d/2$. If $e\ge3$, it is at least $3-9/d>5/2$ because $d\ge730>18$. This proves (3). Substituting $e=1,2$ in (2), and using the integral congruence $c-2d\in4\mathbf Z$, gives the stated bounds $24$ and $8$.

For comparison, the existence of any conductor component of degree greater than two forces $e\ge3$ and hence $c\le2d-8$ in this degree range. The multi-sheeted branch therefore remains only on that side of the Chern inequality. Order-one base curves, isolated base points, and noncanonical normal singularities are not controlled by (3); nor is the thickness of the full base ideal bounded by the degree of its reduced conductor.

## Further continuation

The [Castelnuovo follow-up](primitive-castelnuovo-pencil-descent.md) strengthens the range $d\ge730,c\ge2d$: the canonical resolution is regular, a normal section is Du Val, and $c-2d\le32$. Conductor degree one sharpens this to sixteen; degree two forces $c=2d$, canonical-volume deficit eight and a precise reduced isotropic boundary. A free genus-at-most-four pencil is excluded by bounded-degree conductor descent and extension to the threefold.
