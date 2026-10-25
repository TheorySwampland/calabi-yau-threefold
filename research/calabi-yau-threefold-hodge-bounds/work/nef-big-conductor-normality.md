# Nef-big conductor normality

Date: 2026-10-23. Status: new cusp calculation and global normality theorem, pending separate mathematical review. The exceptional-boundary correction has a nonnegative total sign for every slc hypersurface conductor type. This removes the nonnormal section alternatives for the high-Chern minimum selector at arbitrary Picard rank; it does not give an absolute volume bound.

## Result

Let $D$ be an integral projective Gorenstein slc Cartier surface in a smooth threefold $X$. Assume $K_X$ is trivial near the entire conductor of $D$, and assume $K_D$ is nef and big. Let $q:W\to D$ be a smooth resolution of its normalization. If

$$
h^1(D,\mathcal O_D)=h^1(W,\mathcal O_W)=0,
\qquad
h^0(D,\omega_D)=h^0(W,\omega_W)>0,
\tag{1}
$$

then

$$
\boxed{D\text{ is normal and has only Du Val singularities}.}
\tag{2}
$$

Unlike the ample-conductor argument, this allows arbitrarily many conductor components of degree zero against $K_D$. Unlike the ordinary-crossing addendum, it allows every degenerate cusp in the Gorenstein slc hypersurface classification.

For a smooth strict Calabi–Yau threefold with no fibred smooth flop model, let $L$ be the nef endpoint of a minimum positive-volume movable class, with

$$
V=L^3\ge730,\qquad c_2(X)L\ge2V.
$$

The original general Cartier section $S\in|L|$ and its stable Cartier section on the full-ring ample model are both normal Du Val. Thus the degree-one and degree-two conductor alternatives in [minimum-volume-castelnuovo-descent.md](minimum-volume-castelnuovo-descent.md) are absent, and the minimal canonical surface has volume exactly $V$, so its former deficit $\delta$ is zero.

## The boundary and the global identities

Suppose towards a contradiction that $D$ is nonnormal. Write $\nu:\overline D\to D$ for its normalization and $b:W\to\overline D$ for its minimal smooth resolution. The conductor is $T$ on $D$ and $B$ on $W$, with $B$ denoting the strict transform. It is nodal where the normalization is already smooth; there is no need to blow up those nodes.

The local Gorenstein log-boundary calculation gives

$$
A:=q^*K_D=K_W+B+C+E,
\tag{3}
$$

where $C$ is the reduced exceptional boundary over conductor points and $E$ is the exceptional noncanonical boundary away from the conductor. The explicit cusp resolutions below also verify the coefficient one in $C$. Put

$$
\Gamma=B+C,\qquad d=A^2>0,\qquad
e=\frac12 A\Gamma=K_D\cdot T\ge0.
$$

The divisors $C$ and $E$ are contracted, $E$ is disjoint from $\Gamma$, and

$$
AC=AE=0,\qquad AB=A\Gamma=2e.
\tag{4}
$$

Let $N_3$ count ordinary triple crossings, let $N_1$ count degenerate cusps whose reduced target conductor is smooth, and let $N_2$ count degenerate cusps whose target conductor is nodal. Let $r$ be the ramification degree of the normalized conductor double cover; these are the pinch points. Normalization singularities along the conductor are rational. Write $\ell$ for $h^0(R^1b_*\mathcal O_W)$, whose contribution is therefore entirely away from the conductor.

The [accepted local-cost calculation](primitive-conductor-normality.md#the-local-cost-has-one-positive-case), which uses (1) and does not use ampleness, gives

$$
\boxed{2e=2N_3-2N_1-r-4\ell.}
\tag{5}
$$

Let $\widetilde B\to\widetilde T$ be the normalized conductor double cover, and set

$$
G=\sum_i\bigl(g(\widetilde T_i)-1\bigr),\qquad
\beta=6N_3+2N_1+4N_2.
$$

Normalized adjunction and Riemann–Hurwitz give

$$
\boxed{\deg K_{\widetilde B}=2e-\beta=4G+r.}
\tag{6}
$$

These are curve-normalization and conductor Euler identities, so remain valid when some or all conductor components are $K_D$-null.

## The branch-normal wedge with its actual zeros

The normalized conductor map $h:\widetilde T\to X$ is an immersion: the target conductor has only smooth branches, ordinary nodes, or ordinary spatial triple points. Its rank-two immersion normal bundle satisfies

$$
\det N_h\simeq\omega_{\widetilde T}.
$$

Let $M$ be the immersion normal bundle of $\widetilde B\to W$, and let $\sigma$ be the double-cover involution. Differentiating $q$ gives a generically injective line map $M\to\pi^*N_h$. At a resolved cusp this map may vanish; its zero is retained in the wedge. Let $\mathcal W$ be the zero divisor of

$$
M\otimes\sigma^*M\longrightarrow\pi^*\det N_h,
\qquad w=\deg\mathcal W.
$$

Then

$$
2\deg M=4G-w,
\qquad
\deg M=\deg K_{\widetilde B}-K_WB.
$$

Together with (6), this yields

$$
\boxed{K_WB=2G+r+\frac w2.}
\tag{7}
$$

All wedge multiplicities below are counted on the upstairs curve $\widetilde B$. In particular, an order-one wedge on an unramified target branch contributes two to $w$.

## The double-point cusp correction

The complete local equations are those in [Liu–Rollenske, *Two-dimensional semi-log-canonical hypersurfaces*, Table 1 and Propositions 3.1 and 4.1](https://www.uni-marburg.de/en/fb12/research-groups/acg/papers/slc_hypersurfaces.pdf). We calculate their new normal-map corrections directly.

For the smooth-target cusp

$$
x^2+y^2(z^2+y^{q-2})=0,\qquad q\ge3,
$$

adjoin $t=x/y$. The normalization is

$$
t^2+z^2+y^{q-2}=0.
$$

It is smooth for $q=3$ and otherwise has an $A_{q-3}$ singularity. Thus the exceptional chain consists of $q-3$ curves of square $-2$ and has $K_WC_p=0$; for $q=3$ the chain is empty. Write $u=t+iz$, $v=t-iz$, and $m=q-2$, so $uv=-y^m$. For $m\ge2$, an endpoint chart of the minimal resolution is

$$
u=s,\qquad y=s\eta,\qquad
v=-s^{m-1}\eta^m,
$$

with strict boundary $\eta=0$. The normal derivative in the original $(x,y)$ directions is a unit multiple of $(s^2/2,s)$. The other endpoint gives the conjugate direction. In the common target parameter $z$, the two normal vectors have the form

$$
z(iz,1),\qquad z(-iz,1),
$$

up to nonzero constant factors. Their wedge has order three. For $m=1$, use the smooth chart $y=-uv$; the same calculation gives the same order. There are two upstairs branches, hence

$$
w_p=6,\qquad K_WC_p=0.
\tag{8}
$$

For the nodal-target cusp $x^2+y^2z^2=0$, the normalization consists locally of the two smooth sheets $x=\pm iyz$. On either target conductor axis their normal vectors are $(\pm is,1)$, so the wedge has order one. There are two target axes and two lifts of each, giving

$$
w_p=4,\qquad C_p=0.
\tag{9}
$$

## The triple-point cusp correction

For the nodal-target cusp

$$
xyz+x^p=x(yz+x^{p-1})=0,\qquad p\ge3,
$$

normalization separates a smooth plane from an $A_{p-2}$ surface. The latter has a chain of $p-2$ curves of square $-2$. At either strict conductor endpoint, use

$$
y=t,\qquad x=st,\qquad z=-s^{p-1}t^{p-2},
$$

with strict boundary $s=0$. Its normal map is $t\partial_x$ modulo the target tangent. The plane branch has nonvanishing normal map in the complementary direction. The wedge has order one on each target axis, counted twice upstairs. Therefore

$$
w_p=4,\qquad K_WC_p=0,
\qquad BC_p=2,\qquad C_p^2=-2.
\tag{10}
$$

For the smooth-target cusp

$$
xyz+x^p+y^q=0,\qquad q\ge p\ge3,
$$

adjoin $u=x^{p-1}/y$ and $v=y^{q-1}/x$. They are integral, since

$$
u^2+zu+x^{p-2}y^{q-2}=0,\qquad v=-z-u.
$$

The normalization is the normal toric algebra with exponent generators

$$
(p-1,-1),\ (1,0),\ (0,1),\ (-1,q-1).
$$

Indeed, consecutive generators span unimodular cones in the character lattice, so they generate every lattice point of their cone. The resulting algebra is normal, finite over the original hypersurface algebra, and has the same fraction field.

Its minimal regular fan has successive rays

$$
(q-1,1),(q-2,1),\ldots,(1,1),(1,2),\ldots,(1,p-1).
$$

The exceptional chain is consequently

$$
(-2)^{q-3},\ -3,\ (-2)^{p-3},
$$

so $K_WC_p=1$, $C_p^2=-3$, and $BC_p=2$. Near one strict boundary branch, the chart is

$$
x=s^{q-1}t^{q-2},\qquad y=st,\qquad
z=-t-s^{pq-p-q}t^{(p-1)(q-2)-1}.
$$

The normal map along $s=0$ is $t\partial_y$. The opposite branch gives $t\partial_x$. The target wedge has order two and therefore

$$
w_p=4,\qquad K_WC_p=1.
\tag{11}
$$

The reduced full toric boundary is log crepant, so every exceptional component in (10)–(11) occurs in $C$ with coefficient one, as asserted in (3). The same coefficient follows from the pullback of $y=0$ in the double-point $A$-chain. All displayed corrections are independent of the cusp exponents.

## The full conductor boundary has nonnegative correction

Ordinary double and triple crossings contribute zero to $w$. A pinch contributes one, as in the earlier normal-line calculation. Let $N_{1d},N_{1t}$ count the smooth-target double and triple cusp families, and let $N_{2d},N_{2t}$ count their nodal-target counterparts. Equations (8)–(11) give

$$
\begin{aligned}
N_1&=N_{1d}+N_{1t},\\
N_2&=N_{2d}+N_{2t},\\
w&=r+6N_{1d}+4N_{1t}+4N_2,\\
K_WC&=N_{1t}.
\end{aligned}
\tag{12}
$$

Since $AC=0$ and $E$ is disjoint from $B+C$, equation (3) gives

$$
BC+C^2=-K_WC.
$$

Thus the square of the full boundary, including the exceptional curves over conductor points, is

$$
\begin{aligned}
\Gamma^2
&=B^2+2BC+C^2\\
&=2e-K_WB-K_WC\\
&=e+\frac\beta2-\frac r2-\frac w2-K_WC.
\end{aligned}
\tag{13}
$$

In the last step use (6)–(7). Substitute $\beta=6N_3+2N_1+4N_2$, eliminate $N_3$ using (5), and then use (12). This gives the exact identity

$$
\boxed{\Gamma^2=4e+\frac r2+6\ell+N_1\ge4e.}
\tag{14}
$$

Each smooth-target cusp contributes $+1$ after combining its wedge zero with its exceptional-boundary contribution. Each nodal-target cusp contributes zero. Bounding the strict conductor square alone would miss this cancellation.

## Hodge index and normality

If $e>0$, nef-big Hodge index and (4), (14) give

$$
4e^2=(A\Gamma)^2\ge d\Gamma^2\ge4de,
\qquad e\ge d.
$$

But the positive canonical section in (1) makes $K_W$ effective, and hence

$$
0\le AK_W=d-2e,
$$

contradicting $e\ge d>0$. If $e=0$, the nonzero effective divisor $\Gamma$ is orthogonal to the nef big class $A$. Its numerical class is nonzero, so Hodge index gives $\Gamma^2<0$, contrary to (14). Both cases are impossible.

Thus $D$ is normal. The resolution Leray sequence, together with (1), gives $R^1q_*\mathcal O_W=0$. A rational Gorenstein surface singularity is Du Val. This proves (2).

## The arbitrary-rank minimum-selector interface

Use the setup of [minimum-volume-castelnuovo-descent.md](minimum-volume-castelnuovo-descent.md): $X$ is a smooth strict Calabi–Yau threefold in a nonfibred smooth flop class, $L$ is a nef-big minimum-volume endpoint, and

$$
f:X\to Y,\qquad L=f^*H
$$

is the crepant full-section-ring contraction to the Gorenstein canonical ample model. Assume $V=L^3\ge730$ and $c_2(X)L\ge2V$. Let $D_Y\in|H|$ be general and put $S=f^*D_Y$.

The accepted minimum-volume argument makes $S$ an integral reduced Cartier divisor and gives that $(Y,D_Y)$ is log canonical. Crepancy gives

$$
K_X+S=f^*(K_Y+D_Y),
$$

so $(X,S)$ is log canonical and adjunction makes $S$ Gorenstein slc. Moreover

$$
K_S=L|_S\text{ is nef and big},\qquad K_S^2=V.
$$

The divisor sequence on $X$, nef-big vanishing, and strictness give

$$
h^1(S,\mathcal O_S)=0,\qquad
h^0(S,\omega_S)=h^0(X,L)-1=r-1.
$$

A resolution of the normalization of $S$ is birational to a resolution of the normalization of $D_Y$. The accepted arbitrary-rank Castelnuovo theorem gives the latter irregularity zero and geometric genus $r-1\ge243$. Thus (1) holds for $S$, and the new theorem makes $S$ normal Du Val. This step takes place on the smooth ambient $X$ and includes every $L$-null conductor component that could have appeared upstairs.

It remains to descend normality to the ample section. Since $Y$ is canonical,

$$
f_*\mathcal O_X=\mathcal O_Y,\qquad R^1f_*\mathcal O_X=0.
$$

Apply $f_*$ to $0\to\mathcal O_X(-S)\to\mathcal O_X\to\mathcal O_S\to0$. The projection formula and $\mathcal O_X(-S)=f^*\mathcal O_Y(-D_Y)$ give

$$
(f|_S)_*\mathcal O_S=\mathcal O_{D_Y}.
\tag{15}
$$

Since $S$ is normal, its Stein factor is normal; equation (15) identifies that factor with $D_Y$. Hence $D_Y$ is normal. Adjunction also gives

$$
K_S=(f|_S)^*K_{D_Y}.
$$

A resolution of the canonical surface $S$ therefore computes nonnegative discrepancies over $D_Y$, including discrepancy zero for curves contracted by $S\to D_Y$. Thus $D_Y$ is canonical and Gorenstein, hence Du Val.

Both general sections are now normal Du Val. Their minimal canonical surface has square $V$, so $\delta=0$, and the remaining numerical strip is

$$
0\le c_2(X)L-2V\le32.
$$

The absence of generic order-two base curves now includes curves of $L$-degree zero. General Du Val hypersurfaces have multiplicity at most two, so the complete base ideal also has point order at most two. These order statements do not control base-scheme thickness or prove freeness. The remaining problem is the large-volume regular canonical section with no free small-genus pencil, together with possible order-one base curves and isolated base points.

The [all-Chern source continuation](all-chern-canonical-section-normality.md) now verifies this theorem’s irregularity and canonical-section hypotheses for a general actual minimum-selector divisor in every Chern row. Its moving-resolution vanishing and direct adjunction argument remove the high-Chern restriction from the source application above; the local conductor theorem itself is unchanged.
