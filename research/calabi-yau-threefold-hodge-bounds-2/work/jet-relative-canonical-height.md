# Bounded coefficient degree for the actual jet canonical algebra

Date: 2026-10-28. Starting state: bd9e8da. Status: new multiplication-table presentation and source-section homogenization, with proofs below, pending separate mathematical review. The coefficient and source-degree bounds are independent of the geometric genus. The number of variables is not bounded, and no bounded-height rational-descent coordinates or global relative-generation theorem is concluded.

## Actual pencil and result

Let $X$ be the original smooth strict projective Calabi–Yau threefold, let $H$ be the actual selector, and let $s_0,s_1\in H^0(X,H)$ define the retained jet pencil with no fixed prime divisor. Resolve the pencil and its base ideal:

$$
\mu:W\longrightarrow X,
\qquad f:W\longrightarrow\mathbf P^1,
\qquad t=s_1/s_0.
$$

The smooth geometric generic surface $S$ has $q(S)=0$, $p=p_g(S)\ge30$, and canonical volume $v>0$. In the active application its complete canonical map has degree four, although the result below does not require this degree. Write

$$
E_n=f_*\omega_{W/\mathbf P^1}^{\otimes n},
\qquad
\mathcal R_\eta=\bigoplus_{n\ge0}H^0(S,nK_S),
\qquad k=\mathbf C(t).
\tag{1}
$$

The ring in (1) is understood over $k$; geometric base change computes the same ranks and generation bounds. No normality or Du Val assumption is made on a raw pencil member or on the pencil graph.

**Theorem.** Choose splitting bases for $E_1,\ldots,E_8$ on $\mathbf P^1$. Then:

1. The actual generic canonical ring $\mathcal R_\eta$ has a presentation using variables from all these eight graded pieces and their multiplication-table equations. Every variable has canonical weight at most eight. Every equation is quadratic-linear in the variables, has canonical weight at most eight, and has coefficients polynomial in $t$ of degree at most sixteen.

2. If $\Omega$ is the distinguished degree-one generic canonical form induced by the volume form of $X$, the dehomogenized variables are actual functions

    $$
    y_{n,j}=e_{n,j}/\Omega^n
    =\frac{\sigma_{n,j}}{s_0^{b_{n,j}}},
    \qquad
    \boxed{\sigma_{n,j}\in H^0(X,b_{n,j}H),
    \quad 0\le b_{n,j}\le2n.}
    \tag{2}
    $$

    The functions with $n\le4$ generate $F=\mathbf C(X)$ over $k$, so their source degrees are at most eight. The variables through degree eight used to present their relations have source degrees at most sixteen.

3. The table equations homogenize in the actual global sections $s_0,s_1$ to equations among the $\sigma_{n,j}$ with constant complex coefficients and source-$H$ degree at most sixteen. At every retained point at which $s_0,s_1$ vanish to order at least $m$,

    $$
    \boxed{\operatorname{ord}_{q}\sigma_{n,j}
    \ge b_{n,j}m-2n.}
    \tag{3}
    $$

    In particular, the field generators have jet order at least $b_{n,j}m-8$, and the auxiliary relation variables have jet order at least $b_{n,j}m-16$.

The full presentation uses at most

$$
\boxed{84v+8p+7\le88v+23}
\tag{4}
$$

variables, while the degree-at-most-four generating pieces use at most $10v+4p+3$ variables. The count includes redundant top-slope variables that can be set equal to one after dehomogenization.

This is a presentation of the actual generic canonical ring and function field. It is not an assertion that the same unsaturated algebra equals every relative graded piece over the bad fibres.

## The slope bounds used in the construction

[Popa–Schnell, *On direct images of pluricanonical bundles*, Theorem 1.4](https://www.math.stonybrook.edu/~cschnell/pdf/papers/pluricanonical.pdf#page=3), applied over $\mathbf P^1$, makes each $E_n$ globally generated. Write

$$
E_n\simeq\bigoplus_{j=1}^{P_n}\mathcal O_{\mathbf P^1}(a_{n,j}).
$$

Since $W$ is birational to $X$,

$$
h^0(\mathbf P^1,E_n(-2n))=h^0(W,nK_W)=1.
$$

Consequently

$$
\boxed{0\le a_{n,j}\le2n,}
\tag{5}
$$

with exactly one summand of degree $2n$. The product of the top degree-one line with itself $n$ times identifies that top line with $\Omega^n$; its scalar normalization is fixed accordingly.

The stronger splitting $E_1=\mathcal O(2)\oplus\mathcal O(1)^{p-1}$ is already part of [the exact source-pencil trace](zero-irregularity-trace.md#exact-canonical-trace-to-the-source-pencil). It is used as inherited information, rather than as a new result of this note. The higher-degree construction only needs (5) and the distinguished top lines.

The ranks are

$$
\boxed{
P_1=p,
\qquad
P_n=p+1+\frac{n(n-1)}2v\quad(n\ge2).
}
\tag{6}
$$

Indeed the canonical ring is unchanged on passing to the smooth minimal surface. Its canonical class is nef and big; Kawamata–Viehweg vanishing and surface Riemann–Roch give (6), since $\chi(\mathcal O_S)=p+1$.

## Generation and relation degree on the actual generic surface

Noether's inequality gives $v\ge2p-4\ge56$. On the smooth minimal model, Reider's base-point theorem makes $|2K|$ free: its two possible obstructions have $(K\cdot D,D^2)=(1,0)$ or $(0,-1)$, both incompatible with the adjunction parity $D^2+K\cdot D\in2\mathbf Z$.

[Konno, *Relations in the Canonical Algebras on Surfaces*, Theorem A, printed p. 228](https://ems.press/content/serial-article-files/43718#page=2), now applies. For a regular minimal surface with free bicanonical system, its canonical ring is generated in degrees at most four and has relations in degrees at most eight, except for the stated low-invariant cases $(p_g,K^2)=(2,1)$ and possibly $(0,3)$. Neither occurs here. The theorem used is Theorem A; it imposes no additional absence-of-Francia-cycles hypothesis.

These bounds hold for $\mathcal R_\eta$ over $k$. Surjectivity of its multiplication maps, and generation of the kernel in the stated degrees, can be checked after faithfully flat extension to $\bar k$. Thus they are bounds for this actual field model, not only for an unrelated geometric surface.

## A presentation without solving for minimal generators

For each $1\le n\le8$, introduce one variable $x_{n,j}$ for every splitting-frame element of $E_n$, with canonical weight $n$. Over $k$, impose every relation

$$
x_{i,j}x_{\ell,r}
=\sum_s c_{i,j;\ell,r}^{\,s}(t)x_{i+\ell,s},
\qquad i,\ell\ge1,\quad i+\ell\le8,
\tag{7}
$$

coming from the actual multiplication $E_i\otimes E_\ell\to E_{i+\ell}$.

The summand map

$$
\mathcal O(a_{i,j}+a_{\ell,r})
\longrightarrow\mathcal O(a_{i+\ell,s})
$$

is a binary form of degree

$$
D=a_{i+\ell,s}-a_{i,j}-a_{\ell,r}.
$$

It is zero if $D<0$. Otherwise, in the chart with coordinate $t$, it is a polynomial of degree at most $D$, and (5) gives

$$
\boxed{0\le D\le2(i+\ell)\le16.}
\tag{8}
$$

The equations (7) present the entire generic ring, despite using no basis of a relation kernel. To see this, first note that in every canonical degree $n\le8$, repeated use of (7) reduces a monomial to a linear combination of the variables $x_{n,j}$. Those variables map to a basis of $H^0(S,nK_S)$, so the quotient in degree $n$ is exactly that vector space.

Next start with generators through degree four. By Konno, their kernel is generated through degree eight. Adding all the redundant variables of degrees five through eight adds defining equations only in those same degrees: each added variable has an expression in the lower generators. Hence the kernel of the enlarged polynomial algebra is still generated through degree eight. In those degrees it has just been identified with the ideal generated by (7), which proves the claim in all degrees.

The expressions for redundant variables are used only to prove the generation degree. They are not used as coefficients of the presentation. Thus Gaussian elimination, its determinants, and their potentially large degrees in $t$ do not enter (7)–(8).

Summing (6) gives

$$
\sum_{n=1}^8P_n=84v+8p+7,
\qquad
\sum_{n=1}^4P_n=10v+4p+3.
$$

Noether's inequality $p\le v/2+2$ gives the second bound in (4). The growing number of variables is retained explicitly.

## Homogenizing the actual functions on X

Let $F_\infty=f^*(\infty)$, where $\infty$ is the point $s_0=0$. Choose the canonical divisor on $W$ to be the zero divisor of the pulled-back volume form of $X$:

$$
K_W=K_{W/X}\ge0.
$$

It is exceptional over $X$. The corresponding top relative canonical section has divisor $K_W+2F_\infty$.

For a summand $\mathcal O(a_{n,j})\subset E_n$, take its standard section which is a frame on the affine base chart and vanishes to order $a_{n,j}$ at $\infty$. Its evaluation on $W$ is a relative $n$-canonical section $\xi_{n,j}$ with divisor at least $a_{n,j}F_\infty$. Therefore the actual rational function

$$
y_{n,j}=\xi_{n,j}/\Omega^n
$$

satisfies

$$
\operatorname{div}_W(y_{n,j})
+nK_{W/X}+b_{n,j}F_\infty\ge0,
\qquad b_{n,j}=2n-a_{n,j}.
\tag{9}
$$

Push this inequality to the normal smooth source $X$. The canonical divisor in (9) is exceptional, while $F_\infty$ pushes forward to the actual pencil member $(s_0=0)\in|H|$. Thus $y_{n,j}$ has no source poles except those bounded by $b_{n,j}(s_0=0)$. It follows that

$$
\sigma_{n,j}=y_{n,j}s_0^{b_{n,j}}
\in H^0(X,b_{n,j}H),
$$

proving (2). If $b_{n,j}=0$, this is a constant function; these are exactly the distinguished top-line contributions.

Divide (7) by $\Omega^{i+\ell}$. On the affine base chart the result is an equation among the $y$ variables with the same polynomial coefficients. Let $C_{i,j;\ell,r}^{\,s}(s_0,s_1)$ be the homogeneous binary form of degree $D$ corresponding to that coefficient. Since

$$
b_{i,j}+b_{\ell,r}
=D+b_{i+\ell,s},
$$

clearing powers of $s_0$ gives the actual global identity

$$
\boxed{
\sigma_{i,j}\sigma_{\ell,r}
=\sum_s C_{i,j;\ell,r}^{\,s}(s_0,s_1)
\sigma_{i+\ell,s}.
}
\tag{10}
$$

Every term is a section of $(b_{i,j}+b_{\ell,r})H$, with

$$
b_{i,j}+b_{\ell,r}\le2(i+\ell)\le16.
$$

The coefficients of these binary forms are complex constants. This is an actual homogeneous source-section presentation, after the stated generic localization, not merely a collection of rational $t$-dependent coordinates with an unspecified denominator.

Since the canonical ring is generated through degree four and its canonical model is birational to the generic surface, the functions $y_{n,j}$ with $n\le4$ generate $F$ over $k$. The degree-one functions retain the original canonical image subfield. The equations through degree eight present their function field after setting the distinguished top variable equal to one.

## The retained jet order and the full base divisor

Let $B_{\rm pen}$ be the divisor of the actual resolved two-section pencil ideal. Then

$$
\mu^*(s_0=0)=F_\infty+B_{\rm pen}.
$$

Combining this equality with (9) gives the stronger valuation statement

$$
\boxed{
\operatorname{div}_W(\mu^*\sigma_{n,j})
+nK_{W/X}-b_{n,j}B_{\rm pen}\ge0.
}
\tag{11}
$$

For the first exceptional divisor over a retained smooth point $q$, its coefficient in $K_{W/X}$ is two and its pencil-base order is at least $m$. Thus (11) yields (3). The resolution can be chosen to extract those first point divisors before resolving the rest of the base ideal.

Other exceptional valuations still impose all their inequalities in (11). Nothing replaces the full pencil base divisor by the prescribed point multiplicities, and nothing identifies the raw graph's dualizing sheaf with the resolved canonical sheaf. The source-degree and jet bounds survive these additional corrections because they were obtained from sections already regular on $W$.

## The remaining saturation and selection issue

The table equations define the actual ring over $k=\mathbf C(t)$. Over the entire base, the algebra generated by $E_1,\ldots,E_8$ can differ from the full relative canonical algebra in higher degrees. The unsaturated table algebra can also have vertical torsion. The presentation theorem asserts neither their absence nor global generation of the relative canonical algebra through degree four. Finite-degree torsion estimates are separate and do not turn this generic statement into an all-degree assertion.

The bounded coefficient degree does not by itself bound the coefficients produced by elimination from a matrix whose rank grows with $p$. For example, a matrix with linear entries on $\mathbf P^1$ can have maximal minors of arbitrarily large degree as its size grows. Consequently selecting a ruling, a rational parameter, or an invariant subfield from (7) still needs a rank-independent geometric argument. The number of variables in (4) is precisely where that issue remains.

What is now available is an actual global list of source sections in degrees at most eight, auxiliary sections and multiplication equations in degrees at most sixteen, and the exact jet inequalities (11). Any descent operation that uses these data with a uniformly bounded algebraic degree would inherit a uniform source-degree and jet-defect budget. Such a rational-descent operation is not constructed here, and no bound for the horizontal canonical fixed divisor, source extraction, or the unrestricted Hodge sum follows from the presentation alone.
