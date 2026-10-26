# Trace splitting excludes the degree eight source branch

Date: 2026-10-27. Status: new general minimum-source deduction, pending separate mathematical review. The actual intermediate curve cover supplies a trace splitting of the doubled-pencil section bundle. A rank-two Clifford bound then excludes the only even-degree configuration that could dominate the refined integral-dimension estimate.

## Result

Retain the smooth nonfibred minimum-selector source of the [integral stabilizer theorem](integral-stabilizer-source-volume-bound.md), with

$$
V=H^3,\qquad c=c_2(X)H,\qquad
d=\max\{0,(2V-c)/4\}.
\tag{1}
$$

Then the stronger general bound is

$$
\boxed{
V\le\max\left\{
729,\
\left\lfloor\frac{100d+1176}{3}\right\rfloor,\
\left\lfloor\frac{380d+3744}{11}\right\rfloor
\right\}.}
\tag{2}
$$

In particular,

$$
\boxed{c\ge2V-40\ \Longrightarrow\ V\le729,\qquad
\limsup_{V\to\infty}c/V\le\frac{179}{95}.}
\tag{3}
$$

For $V\ge1793$, the explicit inequality is

$$
\boxed{95c\le179V+3744.}
\tag{4}
$$

These assertions have no gonality-parity restriction. The general Hodge-bound proposition remains unresolved.

## A section bound on the intermediate curve

Let a gonality map $\pi:C\to\mathbf P^1$ of degree $k$ factor through a finite map $\psi:C\to B$ of degree $N$, where $B$ is smooth and connected. Put $F=\mathbf C(B)$ and let $P$ be the line bundle on $B$ pulled back from $\mathcal O_{\mathbf P^1}(1)$. Write

$$
\delta=\deg P,\qquad k=N\delta,\qquad E=\psi^*P.
\tag{5}
$$

Then $\operatorname{gon}(B)=\delta$: a smaller pencil on $B$ would pull back to a smaller pencil on $C$.

Let $\tau$ be the $F$-dimension spanned by the ratios of all sections of $2E$, after dividing by the square of a nonzero section of the original pencil. If $\tau\le3$ and $\delta\ge5$, then

$$
\boxed{h^0(C,2E)\le2\delta+9.}
\tag{6}
$$

This is an estimate for an actual finite cover and its complete series, rather than for an arbitrary field subspace.

### Trace splitting

Let $\mathcal M\subset\psi_*\mathcal O_C$ be the saturated subbundle with generic fibre equal to that $F$-span. It contains the unit section, and the normalized trace gives

$$
\mathcal M=\mathcal O_B\oplus\mathcal M_0,\qquad
\operatorname{rk}\mathcal M_0=\tau-1.
\tag{7}
$$

Every global section of $\psi_*\mathcal O_C\otimes2P$ lies in $\mathcal M\otimes2P$ by construction and saturation. Thus

$$
h^0(C,2E)=h^0(B,2P)+h^0(B,\mathcal M_0\otimes2P).
\tag{8}
$$

Every subbundle of $\psi_*\mathcal O_C$ has nonpositive degree. To see this directly, take a smooth Galois closure $D\to B$. The conjugate evaluations give a generically invertible morphism

$$
(\psi_*\mathcal O_C)|_D\longrightarrow\mathcal O_D^{\oplus N}.
\tag{9}
$$

It is injective as a morphism of bundles on the integral curve. Pull back a subbundle and take its determinant to obtain the degree assertion. Consequently every subbundle of

$$
Q=\mathcal M_0\otimes2P
\tag{10}
$$

has slope at most $2\delta$.

### Rank two section estimate

Write $g_B=g(B)$. The classical gonality estimates give

$$
g_B\ge2\delta-3,\qquad \operatorname{Cliff}(B)\ge\delta-3.
\tag{11}
$$

Every line bundle $L$ of degree at most $2\delta$ therefore satisfies

$$
h^0(L)\le\frac{\delta+5}{2}\qquad(\delta\ge5).
\tag{12}
$$

Indeed, if $h^0(L)\le1$ this is immediate. If $h^1(L)\le1$, Riemann–Roch gives $h^0(L)\le5$. Otherwise the Clifford inequality gives (12).

For a rank-two bundle $Q$ with maximal slope at most $2\delta$, we claim

$$
h^0(Q)\le\frac{3\delta+13}{2}.
\tag{13}
$$

If $Q$ is unstable, its two line-bundle Harder–Narasimhan factors both have degree at most $2\delta$. Equation (12) gives $h^0(Q)\le\delta+5$, which is smaller than (13).

If $Q$ is semistable, take an effective divisor $D$ of degree four. The bundle $Q'=Q(-D)$ is semistable of slope at most $2\delta-4\le g_B-1$. The rank-two Clifford estimate

$$
\operatorname{Cliff}_2(B)\ge
\min\left\{\operatorname{Cliff}(B),\frac{d_4(B)}2-2\right\}
\ge\frac{\delta-1}{2}
\tag{14}
$$

is [Lange–Newstead, *Clifford indices for vector bundles on curves*, arXiv:0811.4680v3, Theorem 5.2, page 22](https://arxiv.org/pdf/0811.4680v3#page=22). Here $d_4(B)$ is the minimum degree of a line bundle with at least five sections; $d_4(B)\ge\delta+3$. The index in (14) is defined using semistable rank-two bundles with at least four sections and slope at most $g_B-1$.

If $h^0(Q')\ge4$, this yields

$$
h^0(Q')\le\frac{\deg Q'}2+2-\frac{\delta-1}{2}
\le\frac{3\delta-3}{2}.
\tag{15}
$$

Adding four points costs at most eight sections, proving (13). If $h^0(Q')\le3$, then $h^0(Q)\le11$, also within (13). The rank-zero and rank-one versions follow from (12). Combining (8), (12), and (13) proves (6).

## The only potentially largest even configuration

Use the high-gonality source notation of the [integral stabilizer theorem](integral-stabilizer-source-volume-bound.md#retained-curve-interface):

$$
s=d+12,\quad b>5s,\quad w\le s,\quad w\ge4,\quad
k\ge\max\{24,6w\}.
\tag{16}
$$

In the even-extension quotient-five branch, write $N=[L:F]$, $\delta=[F:K]$, and $\alpha=\dim_F(FU)$. The proved inequalities are

$$
(\alpha-1)\delta\le w-1-\frac{3\epsilon}{2},\qquad
(7N-12\alpha)\delta\le34w-76-6\epsilon.
\tag{17}
$$

Unless $(N,\alpha)=(8,2)$, they imply

$$
\boxed{k\le\frac{170}{23}(w-1).}
\tag{18}
$$

For $\alpha=2$, degree six contradicts $k\ge6w$ by the first inequality in (17), while every even $N\ge10$ has $N/(7N-24)\le5/23$ and satisfies (18).

For $\alpha\ge3$, if $N\le(170/23)(\alpha-1)$, the first inequality in (17) proves (18). Otherwise $N\ge5\alpha$: for $\alpha\ge4$ this follows from $(170/23)(\alpha-1)\ge5\alpha$, and for $\alpha=3$ evenness gives $N\ge16$. Thus $N/(7N-12\alpha)\le5/23$, and the second inequality proves (18).

The quotient-five genus bound now gives, outside the exceptional configuration,

$$
3b\le\frac52k+14w-41
\le\frac{747w-1368}{23},
\qquad
\boxed{V\le\frac{770s-1368}{23}.}
\tag{19}
$$

## Exclusion of the degree eight configuration

Suppose $(N,\alpha)=(8,2)$. The integral field-product inequality gives $\tau=\dim_F(FT)\le3$. In fact $\tau=3$: if $\tau\le2$, then the actual lower bound

$$
q\ge4\delta+\frac{3\epsilon}{2}+3-w
\tag{20}
$$

and $q-2\le2\delta$ would give $k=8\delta\le4w-4<6w$.

The intermediate map $C\to B$ is an actual degree-eight cover, and its complete doubled pencil has exactly the generic section span used in (6). If $\delta\ge5$, equations (6) and (20) imply

$$
2\delta+\frac{3\epsilon}{2}\le w+6.
\tag{21}
$$

Since $8\delta=k\ge6w$, this gives $w\le12$ and $\delta\le9$. The quotient-five genus estimate gives

$$
3b\le20\delta+14w-41\le307,
\tag{22}
$$

so $b\le102$. Then $b>5s$ implies $s\le20$, and $V\le3b+s\le326$, contradicting $V\ge730$.

If $\delta\le4$, then $k\le32$ and $w\le5$. The same genus estimate gives $3b\le109$, contradicting $b>5s\ge60$. Thus this configuration is absent from every large-volume source in (16).

## Source synthesis

Put

$$
A(s)=\frac{100s-24}{3},\qquad
B(s)=\frac{380s-816}{11}.
\tag{23}
$$

The retained low-gonality branch is bounded by $A(s)$, and the odd-extension quotient-five branch by $B(s)$. The other branches from the integral stabilizer theorem obey

$$
V\le16s,\qquad
V\le34s-59,\qquad
V\le\frac{220s-432}{7},
\tag{24}
$$

or the nonexceptional even bound (19). Every expression in (24) and (19) is at most $\max\{A(s),B(s)\}$ for $s\ge12$. For $34s-59$, use $A$ when $s\le27$ and $B$ when $s\ge28$. For (19), use $A$ when $s=12,13$ and $B$ when $s\ge14$. The other comparisons are immediate linear inequalities.

The exceptional even configuration has been excluded. Thus $V\le\max\{\lfloor A(s)\rfloor,\lfloor B(s)\rfloor\}$ for $V\ge730$. Substitution $s=d+12$ proves (2).

At $d=10$ the two affine terms are $725$ and $685$, so $d\le10$ gives $V\le729$. At $d=42$ both terms are at most $1792$. Hence $V\ge1793$ forces $d\ge43$, where

$$
B(d+12)-A(d+12)=\frac{40d-1704}{33}>0.
\tag{25}
$$

Now $11V\le380d+3744$ and $d=(2V-c)/4$ give (4), then the asymptotic statement in (3).

## Composite doubled pencil

The same descent has a useful consequence independent of the source synthesis. Let $E$ be a gonality pencil on any smooth complex curve. If its complete doubled series is not birational, then

$$
\boxed{h^0(2E)\le\max\left\{9,\frac{k+10}{4}\right\}.}
\tag{26}
$$

Indeed, take $B$ to be the normalization of the image of $|2E|$. The doubled series contains the ratios of the original pencil, so the pencil factors through $B$. Let its map degree be $N\ge2$, and put $\delta=k/N$. All doubled-section ratios lie in $F=\mathbf C(B)$, so $\tau=1$ and $h^0(2E)=h^0(B,2P)$. For $\delta\ge5$, (12) gives $h^0(2E)\le(\delta+5)/2\le(k+10)/4$. For $\delta\le4$, the elementary degree bound gives at most $2\delta+1\le9$.

Consequently the actual residual lower bound $q\ge k/2+3-w$ would prove doubled-pencil birationality already at $k\ge\max\{32,4w\}$. Applying this lower threshold to the source requires the corresponding residual-birationality and higher-Castelnuovo range to be assembled; the source theorem (2) still uses the already established threshold in (16).

The lower-Chern source is still not bounded absolutely. The new cover theorem controls actual section bundles on the intermediate curve but supplies neither a threefold fibration nor an ambient divisor of smaller volume.
