# An optimized point replacement at the source minimum

Date: 2026-10-28. Assigned baseline: bd9e8da. Status: new actual point-model replacement, explicit integer rounding, and a necessary capacity scale at an attained adjoint minimum; pending separate mathematical review. The high-weight complement remains open.

## Result and scope

Let $(X,H)$ be the actual residual nef minimum on a smooth strict projective Calabi–Yau threefold, outside the inherited Hodge-sum-$42$ alternative. Put

$$
V=H^3,\qquad x=V^{1/4}.
$$

The accepted [source-minimum positivity theorem](minimum-degree-production.md#producing-the-nef-comparison-class) gives

$$
\epsilon(H;1)_{\rm vg}\ge V^{1/3}/3.
\tag{1}
$$

This is used on the original smooth Calabi–Yau source. No source atomicity or curve floor is transferred to a blowup.

For $x\ge1600$, there are explicitly selected integers $w,n$ and an actual blowup $\pi':T'\to X$ of $n$ very general points for which

$$
A'=\pi'^*H-w\sum_{j=1}^nF_j,
\qquad
L'=A'+K_{T'}^\Omega=\pi'^*H-(w-2)\sum_{j=1}^nF_j
\tag{2}
$$

are integral nef-big and

$$
\boxed{(L')^3<8V^{3/4}+32V^{5/8}.}
\tag{3}
$$

The selected weights and point counts satisfy

$$
w=x+O(\sqrt x),\qquad
n=x+O(\sqrt x),\qquad
(A')^3=(2+O(x^{-1/2}))w^3.
\tag{4}
$$

In particular, suppose an actual point presentation

$$
L=\pi^*H-\sum_i(r_i-2)E_i,
\qquad A=L-K_T^\Omega=\pi^*H-\sum_i r_iE_i
\tag{5}
$$

attains $\mu_{\rm adj}(X)$, with at least one centre, where both classes are integral nef-big and $r_i\ge2$. If $M=\max_i r_i$, then

$$
\boxed{
M>\frac{6x}{8+32/\sqrt x+48/x}
\ge\frac34x-3\sqrt x-\frac92.
}
\tag{6}
$$

Thus, for every fixed $\beta<3/4$, all sufficiently large configurations with $M\le\beta V^{1/4}$ admit a strict objective decrease by (2). This includes balanced configurations close to their volume capacity, for which the [previous fixed-maximum-weight test](point-model-replacement.md) can have zero distribution deficit.

The construction changes both the point count and the weight. It uses the independent source-minimum lower bound (1), which can exceed the largest weight of the old configuration. It retains the source trace $H$ and verifies both new nef-big conditions.

## The positivity certificate

For a proposed integer weight $w$ and point count $n\ge2$, [Küchle's Theorem 1.1](https://www.numdam.org/item/10.5802/aif.1506.pdf#page=4), together with (1), proves nefness of $A'$ whenever

$$
w\le V^{1/3}/3,
\qquad
\frac{n^3}{(n-1)^2}\le\frac V{w^3}.
\tag{7}
$$

The second inequality is the third term in the multipoint Seshadri bound; the additional term $V^{1/3}/2$ is larger than the first bound in (7).

The old fixed-weight choice sacrificed approximately three or four point volumes. Joint selection below arranges

$$
\frac V{w^3}=n+2+\delta,
\qquad
\frac1{\sqrt x}\le\delta<\frac{19}{\sqrt x}.
\tag{8}
$$

This leaves enough positive margin for (7), while reducing its asymptotic volume loss to two point volumes.

## Explicit integer selection

Set

$$
k=\lceil x\rceil,\qquad J=\lceil\sqrt x\rceil,
\qquad \eta=x^{-1/2},\qquad
F(u)=V/u^3+3u.
\tag{9}
$$

On $u\ge x$,

$$
F'(u)=3-3x^4/u^4\ge0,
\qquad
F''(u)=12x^4/u^5.
$$

For $u\in[x,x+\sqrt x+2]$ and $x\ge1600$,

$$
6/x\le F''(u)\le12/x,
\qquad
0\le F'(u)\le18/\sqrt x.
\tag{10}
$$

The derivative bound follows from $1-(1+z)^{-4}\le4z$ and $u-x\le\sqrt x+2\le(3/2)\sqrt x$.

Since $F'(x)=0$, the curvature estimates give

$$
F(k+J)-F(k)\ge3-6/x>2.
\tag{11}
$$

Indeed $k+J\ge x+\sqrt x$, while $k\le x+1$. Every successive integer step in this interval changes $F$ by at most $18\eta$.

Let $a=\lceil F(k)\rceil$, and choose the smallest integer $w\in[k,k+J]$ such that

$$
F(w)\ge a+\eta.
\tag{12}
$$

Existence follows from (11). Minimality and the step bound give

$$
a+\eta\le F(w)<a+19\eta.
\tag{13}
$$

Since $19\eta<1$, the fractional part of $F(w)$ lies in $[\eta,19\eta)$. The number $3w$ is integral, so $V/w^3$ has the same fractional part. Define

$$
\alpha=V/w^3,\qquad n=\lfloor\alpha\rfloor-2,
\qquad \delta=\alpha-\lfloor\alpha\rfloor.
\tag{14}
$$

This proves (8). Also

$$
w\le x+\frac32\sqrt x,
\qquad
\alpha\ge x-3\sqrt x-6,
\qquad n\ge x/2.
\tag{15}
$$

For the middle inequality use $(1+z)^{-3}\ge1-3z$; the last follows for $x\ge1600$.

Now

$$
\frac{n^3}{(n-1)^2}
=n+2+\frac3{n-1}+\frac1{(n-1)^2},
$$

and (15) gives

$$
\frac3{n-1}+\frac1{(n-1)^2}
\le\frac{10}{x}\le\eta\le\delta.
\tag{16}
$$

Thus the second condition of (7) holds. The first holds because $w\le x+(3/2)\sqrt x\le x^{4/3}/3=V^{1/3}/3$ in the stated range. This proves actual nefness of $A'$.

## Both final nef-big conditions and the objective

Equation (8) gives

$$
(A')^3=V-nw^3=(2+\delta)w^3>0,
\tag{17}
$$

so $A'$ is big. The other class is $L'=A'+2\sum F_j$. On a curve outside the exceptional planes this has nonnegative intersection; on $F_j$ its restriction is $\mathcal O_{\mathbf P^2}(w-2)$. Hence $L'$ is nef, and its effective difference from $A'$ makes it big.

Its exact cube is

$$
\begin{aligned}
(L')^3
&=V-n(w-2)^3\\
&=V\left[1-(1-2/w)^3\right]
+(2+\delta)(w-2)^3.
\end{aligned}
\tag{18}
$$

Using $w\ge x$, (13), and (15),

$$
(L')^3
<6x^3+(2+19\eta)x^3(1+3\eta/2)^3.
$$

For $0<\eta\le1/40$, direct expansion gives

$$
(2+19\eta)(1+3\eta/2)^3<2+32\eta.
$$

This proves (3). The new tuple may be chosen disjoint from every old point by imposing an additional open condition. The birational replacement consequently discards all old point-exceptional valuations and introduces the new ones, as required by the earlier midpoint obstruction.

## The strict decrease range

For the old pair (5), put $\omega=A^3>0$. Monotonicity of $(1-2/r)^3$ for $r\ge2$ gives

$$
\begin{aligned}
\nu=L^3
&=V-\sum_i(r_i-2)^3\\
&\ge V-(V-\omega)(1-2/M)^3\\
&\ge V\left[1-(1-2/M)^3\right].
\end{aligned}
\tag{19}
$$

If $M<x/2$, then

$$
\nu\ge12x^3-48x^2+64x
>8x^3+32x^{5/2}
\qquad(x\ge1600).
$$

The new model is strictly smaller. At an attained minimum one must therefore have $M\ge x/2$. In that range, (19) implies

$$
\nu\ge\frac{6x^4}{M}-48x^2.
\tag{20}
$$

Since a minimum is no larger than the actual candidate (3), rearranging (20) proves (6). The last inequality there uses $(1+u)^{-1}\ge1-u$ with $u=4/\sqrt x+6/x$.

For a fixed $0<\beta<3/4$, put $\Delta_\beta=6/\beta-8>0$. One explicit sufficient scope for strict decrease from every $M\le\beta x$ is

$$
\boxed{
x>\max\left\{1600,
\frac{24}{\beta^2\Delta_\beta},
\left(\frac{64}{\Delta_\beta}\right)^2\right\}.
}
\tag{21}
$$

This also follows directly by comparing (19) with (3). No distribution-deficit hypothesis is needed. In particular, the case of equal old weights is included.

## What full optimization of this certificate can and cannot do

Let $C(V)$ be the minimum of $V-n(w-2)^3$ over integers $w\ge3$, $n\ge2$ satisfying (7). These are exactly the equal-weight candidates under consideration whose nefness is certified by the accepted source bound and this multipoint inequality. Then

$$
\boxed{C(V)=(8+o(1))V^{3/4}.}
\tag{22}
$$

The upper bound follows from the constructed integers. For the lower bound, (7) gives

$$
V-nw^3>2w^3,
$$

and hence

$$
V-n(w-2)^3>
V\left[1-(1-2/w)^3\right]+2(w-2)^3.
\tag{23}
$$

Consider a sequence for which the objective divided by $V^{3/4}$ remains bounded. Equation (23) forces $w\to\infty$ and keeps $y=w/V^{1/4}$ bounded above and away from zero: small $y$ makes its first term unbounded after normalization, and large $y$ makes the residual cube unbounded. Passing to a subsequence,

$$
\liminf\frac{V-n(w-2)^3}{V^{3/4}}
\ge\frac6y+2y^3\ge8.
$$

The final inequality has equality at $y=1$. This proves (22).

The lower bound in (22) concerns this positivity certificate, not the actual invariant $\mu_{\rm adj}$. For a hypothetical actual balanced configuration with $\omega=O(1)$ and $M/V^{1/4}\to\infty$,

$$
\nu=\omega+(V-\omega)\left[1-(1-2/M)^3\right]
\sim6V/M=o(V^{3/4}).
\tag{24}
$$

Such a configuration would already beat every candidate in (22). In particular, the balanced regime $V<8M^3$ has this asymptotic form. No existence of an unbounded family of these configurations is asserted; (24) explains why optimizing the present global certificate cannot exclude them.

## The residual cube also controls the source Chern pairing

There is a useful charge refinement on the same actual point model. Put

$$
J=\sum_i r_i^2,\qquad R=\sum_i r_i,
\qquad c=c_2(X)H.
$$

The fat-point sequence and source vanishing give $H^2(T,A)=H^3(T,A)=0$, and Riemann–Roch gives

$$
\chi(T,A)=\frac\omega6+\frac c{12}-\frac J2-\frac R3.
$$

Since $\chi(A)\le h^0(A)\le\omega+3$ by the [proved nef-big section bound](adjoint-small-volume.md#the-section-surplus-on-the-canonical-divisor),

$$
\boxed{c\le6J+4R+10\omega+36.}
\tag{25}
$$

For balanced weight $M$, this becomes the exact estimate

$$
\boxed{
c\le\left(\frac6M+\frac4{M^2}\right)(V-\omega)
+10\omega+36.
}
\tag{26}
$$

Thus small residual cube and high balanced weight force a smaller Chern budget, of order $V/M$. This can be supplied to the separate same-model Hodge construction. No surface proof is repeated here. Neither this upper bound nor the established full-Hodge $O(V^{3/4})$ estimate is a reverse inequality bounding $V$.

## Remaining geometric change

The new point model gives a true strict decrease in the explicit range (6) or (21), including a balanced near-capacity range missed by the fixed-maximum test. Its integer choices, distinct new centres, and both nef-big conditions are all constructed.

The high-weight balanced complement requires a different positivity mechanism or class/model change. The brief alternative check using the elliptic-conductor second-jet gap supplied no new nef divisor: extra section vanishing does not establish either required global nef condition, and the fixed generated-target obstruction is already recorded elsewhere. No new artifact or conclusion is attached to that unsuccessful check.

The original source minimum and the general adjoint minimum remain unbounded parameters. No absolute Hodge bound is proved.
