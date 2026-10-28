# Galois branch support and tensor descent

Date: 2026-10-28. Status: new general deduction with complete proof below, pending separate mathematical review. The main result identifies the Kodaira dimension of a finite Galois cover of a smooth variety with trivial canonical bundle directly on the original variety. The tensor calculation explains why ramified descent does not contradict Bochner's theorem.

## Branch theorem

Let $X$ be a smooth connected complex projective variety of dimension $n$ with $K_X\simeq\mathcal O_X$. Put $F=\mathbf C(X)$, let $L/F$ be a finite Galois extension of degree $d$, and let

$$
q:Z\longrightarrow X
$$

be its finite normalization. For each prime divisor $D\subset X$, the ramification indices of the primes of $Z$ above $D$ agree; denote their common value by $r_D$. Define

$$
B=\sum_{r_D>1}D,
\qquad
\Delta=\sum_{r_D>1}\left(1-\frac1{r_D}\right)D.
\tag{1}
$$

Thus $B$ is the reduced divisorial branch support on the original smooth variety $X$. No simple-normal-crossing assumption is made about $B$, and no canonical-singularity assumption is made about $Z$.

**Theorem.** For every smooth projective model $Y$ of $L$,

$$
\boxed{\kappa(Y)=\kappa(X,B).}
\tag{2}
$$

Use $\kappa(X,0)=0$. If $B\ne0$ and $t=\operatorname{lct}(X,B)$, the following quantitative comparison also holds:

$$
\boxed{
d\left(\frac t2\right)^n\operatorname{vol}_X(B)
\ \le\ \operatorname{vol}(K_Y)
\ \le\ d\operatorname{vol}_X(\Delta)
\ \le\ d\operatorname{vol}_X(B).
}
\tag{3}
$$

In particular, $L$ is of general type exactly when $B$ is big. The constant $t$ in the lower volume estimate belongs to the particular branch divisor; no uniform lower bound for it is asserted.

## Upper bound

Fix a nowhere-zero volume form $\Omega_X$ on $X$. At every prime of $Z$ lying above $D$, its pullback has order $r_D-1$. Consequently, the canonical Weil divisor defined by this rational form satisfies

$$
K_Z^{\Omega}=\operatorname{div}_Z(q^*\Omega_X)
=q^*\Delta.
\tag{4}
$$

This proves, in particular, that $K_Z$ is $\mathbf Q$-Cartier. It does not prove that $Z$ has canonical singularities, and that conclusion is not needed.

Kodaira dimension and canonical volume are invariant under smooth projective birational modification, so choose a projective resolution $\mu:Y\to Z$. For every sufficiently divisible positive integer $m$, restriction of a regular pluriform to the common codimension-one locus gives an injection

$$
H^0(Y,mK_Y)\hookrightarrow H^0(Z,mK_Z).
\tag{5}
$$

Indeed, the two rational pluriforms live in the same one-dimensional vector space over $L$. Every prime-divisor regularity inequality on $Z$ also occurs on $Y$, since a resolution is an isomorphism over the smooth codimension-one locus of normal $Z$. Normality then gives (5). This argument allows the discrepancies of $Z$ to be negative.

Iitaka dimension is invariant under finite surjective pullback. One direct proof is to use a multiple for which the divisor is Cartier: the characteristic polynomial of multiplication by a section upstairs has coefficients which are sections of the corresponding powers downstairs. The section ring upstairs is therefore integral over the downstairs section ring, and the transcendence degrees agree. Applying this to (4) gives

$$
\kappa(Y)\le\kappa(Z,K_Z)=\kappa(X,\Delta)=\kappa(X,B).
\tag{6}
$$

The last equality follows from the same-support inequalities

$$
\tfrac12 B\le\Delta\le B
\tag{7}
$$

when $B\ne0$. For $B=0$, (5) immediately gives $\kappa(Y)\le0$. The volume version of (5), together with the finite-pullback formula for volume, gives the two upper bounds in (3).

## Lower bound and the full pullback

Replace $Y$ by a further smooth projective model if necessary and write $f=q\circ\mu:Y\to X$. The form

$$
\Omega=f^*\Omega_X
$$

is a nonzero regular $n$-form. In particular, $\kappa(Y)\ge0$.

Let $P$ be a prime divisor of $Y$, let $v$ be the primitive divisorial valuation of $F$ obtained by restriction of $\operatorname{ord}_P$, and let $r=r(P/v)$. If $A_X(v)$ denotes its log discrepancy over smooth $X$, the characteristic-zero ramification formula gives

$$
\operatorname{ord}_P\Omega=rA_X(v)-1.
\tag{8}
$$

To see the formula, represent $v$ on a smooth birational model of $X$. The order of $\Omega_X$ there is $A_X(v)-1$. Pullback multiplies this order by $r$ and adds the different exponent $r-1$.

Every prime in the full support of $f^*B$ has positive order in (8):

* If its center on $X$ is a divisor $D\subset B$, Galoisness gives $r=r_D\ge2$ on every sheet, while $A_X(v)=1$.
* If its center on $X$ has codimension at least two, smoothness gives the integer inequality $A_X(v)\ge2$, while $r\ge1$.

Thus

$$
\operatorname{Supp}(f^*B)\subseteq\operatorname{Supp}\operatorname{div}_Y\Omega.
\tag{9}
$$

There is a positive rational number $c$ such that

$$
c f^*B\le\operatorname{div}_Y\Omega.
\tag{10}
$$

Monotonicity of Iitaka dimension and its invariance under positive rescaling and dominant generically finite pullback now give

$$
\kappa(X,B)=\kappa(Y,f^*B)
\le\kappa(Y,\operatorname{div}\Omega)=\kappa(Y).
\tag{11}
$$

Together with (6), this proves (2), including singular branch divisors and singular finite normalizations. The treatment of the divisors over codimension-two or higher centers is necessary: looking only at the ramification divisor of $Z\to X$ would not justify the full-pullback inclusion (9).

For the explicit constant in (3), take $B\ne0$ and let $t=\operatorname{lct}(X,B)>0$. At every prime in $f^*B$, the preceding two cases give $rA_X(v)\ge2$. Hence

$$
\begin{aligned}
\operatorname{ord}_P\Omega
&=rA_X(v)-1\\
&\ge\tfrac12rA_X(v)\\
&\ge\tfrac t2\,r\operatorname{ord}_v(B)
=\tfrac t2\operatorname{ord}_P(f^*B).
\end{aligned}
\tag{12}
$$

The log canonical threshold is the infimum of $A_X(v)/\operatorname{ord}_v(B)$ over valuations with positive denominator. At primes outside $f^*B$, the desired divisor inequality holds because $\Omega$ is regular. We therefore have

$$
\operatorname{div}_Y\Omega\ge\tfrac t2f^*B.
\tag{13}
$$

Taking volumes proves the lower bound in (3). This also exhibits the quantitative limitation of the argument: the threshold of a particular branch support enters before one can compare its volume uniformly with the canonical volume of its cover.

## Consequence for a Calabi–Yau threefold

Suppose now that $X$ belongs to the strict projective Calabi–Yau threefold class of the input. Its two structure-sheaf vanishings were not needed for (2).

Let $K\subset F$ have finite degree $e=[F:K]$, and let $L/K$ be its normal closure. The extension $L/F$ is Galois, so the theorem applies to its reduced branch divisor $B_X$ on $X$. It gives the exact source-level restatement

$$
\boxed{\kappa(L)=\kappa(X,B_X).}
\tag{14}
$$

The [non-general-type normal-closure theorem](non-general-type-normal-closure.md) therefore has the following equivalent branch formulation:

* If $\kappa(X,B_X)\in\{1,2\}$, a smooth projective Calabi–Yau flop model of $X$ is fibred over a base of that dimension.
* If $e\le M$, $K$ has a rationally connected projective model, and $B_X$ is not big, the Hodge sum of $X$ is bounded in terms of $M$.
* In the remaining branch of that argument, $B_X$ is big. This is equivalent to general type of the normal closure, not merely a necessary condition.

This deduction does not construct a suitable lower field $K$, bound the volume of $B_X$, or prove that a nonbig $B_X$ can always be obtained. Its benefit is to locate the unresolved condition on the original smooth Calabi–Yau threefold, with no choice of a rational target model in its definition.

## Non-Galois comparison

There is a precise version of the argument for an arbitrary finite extension $L/F$. Let $B_{\rm all}$ be the reduced sum of the prime divisors of $X$ above which every sheet ramifies, and let $B_{\rm any}$ be the reduced sum of those above which at least one sheet ramifies. Then

$$
\boxed{\kappa(X,B_{\rm all})\le\kappa(L)\le\kappa(X,B_{\rm any}).}
\tag{15}
$$

For the lower bound, use $B_{\rm all}$ in the full-pullback argument (8)–(11). Each prime over the generic point of one of its components has $r\ge2$, and every prime over a higher-codimension center still has $A_X(v)\ge2$.

For the upper bound, on the finite normalization the rational form $q^*\Omega_X$ defines the effective canonical Weil divisor $R_q$, whose coefficient at a prime above $D$ is $r_i-1$. Even if $K_Z$ is not $\mathbf Q$-Cartier, one has the coefficientwise inequality

$$
R_q\le q^*B_{\rm any}.
$$

Regular pluriforms on a resolution therefore satisfy the injections

$$
H^0(Y,mK_Y)
\hookrightarrow H^0(Z,\mathcal O_Z(mR_q))
\hookrightarrow H^0(Z,\mathcal O_Z(mq^*B_{\rm any})).
$$

Finite-pullback invariance of Iitaka dimension proves the upper bound in (15). The convention $\kappa(0)=0$ is compatible with both bounds because $\Omega$ is nonzero and regular.

Galoisness makes $B_{\rm all}=B_{\rm any}$ and hence turns (15) into equality. Without it, a branch prime can have an unramified sheet. On that sheet $r=A_X(v)=1$, so the right side of (8) is zero while the coefficient in the pullback of $B_{\rm any}$ is positive. This is exactly why the stronger full-pullback inclusion fails. Passing to a normal closure before invoking (14) is consequently a substantive step.

## Local tensor descent

The branch theorem also clarifies the differential-tensor obstruction. Work near the generic point of a branch divisor, after an unramified base change, in coordinates

$$
z=t^r,\qquad y_2,\ldots,y_n\text{ unchanged}.
\tag{16}
$$

Consider a covariant tensor monomial with $a$ normal factors $dt$, together with arbitrary tangential factors. Under the inertia generator $t\mapsto\zeta t$, an invariant holomorphic coefficient $t^k$ must satisfy

$$
k+a\equiv0\pmod r.
\tag{17}
$$

The smallest permissible nonnegative $k$ is $k_0=r\lceil a/r\rceil-a$. Since $dt=r^{-1}t^{1-r}dz$, the invariant holomorphic monomial with this coefficient descends, up to a nonzero constant, to a tensor containing

$$
z^{\lceil a/r\rceil-a}(dz)^{\otimes a}.
\tag{18}
$$

Its pole order is therefore

$$
\boxed{a-\lceil a/r\rceil=\lfloor a(1-1/r)\rfloor.}
\tag{19}
$$

Every invariant holomorphic tensor satisfies this upper bound on the pole order of the corresponding monomial, and (18) attains the bound locally. The calculation is the integral-tensor version of the local orbifold differential construction in [Campana–Păun, §1.1, pp. 837–838](https://www.numdam.org/item/10.5802/aif.2945.pdf).

For exterior differential forms, $a\le1$, so the bound is zero. Their traces across a finite cover extend regularly across a smooth base. For tensor powers, symmetric powers, and pluricanonical powers, normal factors can repeat and a pole can appear. Averaging over the group only enforces (17); it does not force $k\ge a(r-1)$, which would be needed for ordinary regular descent.

In particular, an $H=\operatorname{Gal}(L/F)$-invariant regular $m$-pluriform on a smooth equivariant model $Y$ descends to a rational pluriform on $X$ with

$$
H^0(Y,mK_Y)^H
\hookrightarrow
H^0\!\left(X,mK_X+\lfloor m\Delta\rfloor\right).
\tag{20}
$$

Additional conditions at exceptional divisors on $Y$ may shrink the image. Equality is not asserted. The local calculation proves the inclusion at every prime of $X$, and smoothness extends the resulting section globally.

For $K_X\simeq\mathcal O_X$, the right side of (20) is the section space of an effective divisor supported on $B$. The subspace whose descended pluriform is regular on $X$ is exactly

$$
\mathbf C\cdot(f^*\Omega_X)^m.
\tag{21}
$$

Equivalently, at a prime $P$ above a divisor of $X$, regular descent requires the stronger inequality

$$
\operatorname{ord}_P(s)\ge m(r_D-1).
\tag{22}
$$

Holomorphy upstairs only requires $\operatorname{ord}_P(s)\ge0$. This gap is the precise place where a proposed contradiction from many holomorphic pluriforms upstairs can fail.

## Scope of Bochner's theorem

For a compact Kähler manifold with trivial canonical bundle, a Ricci-flat metric exists and every regular holomorphic tensor is parallel. The needed statement is [Kobayashi, *First Chern class and holomorphic tensor fields*, Theorem 1(3), p. 7](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0027763000018602). Evaluation at any point is therefore injective and gives, for example,

$$
h^0\!\left(X,(\Omega_X^1)^{\otimes m}\right)\le n^m.
\tag{23}
$$

For a strict threefold, $H^0(X,\Omega_X^1)=H^0(X,\Omega_X^2)=0$ and $H^0(X,K_X)=\mathbf C\Omega_X$. Traces of ordinary exterior forms consequently yield only these fixed spaces. Tensor and pluricanonical constructions of higher degree are governed by (19)–(22), so they cannot be inserted into those ordinary spaces until their poles have been removed.

No assumption of simple connectedness or full holonomy $\mathrm{SU}(3)$ is part of the input. Thus blanket vanishing of every positive symmetric cotangent power is not used. Even when stronger holonomy-based vanishings are available, they apply to regular tensors; the pole obstruction remains.

The proved conclusion is a branch-support criterion and an exact descent obstruction. The original unrestricted Hodge-number bound remains unresolved.
