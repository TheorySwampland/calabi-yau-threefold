# Rank-free Picard bound for ample-bundle zero loci

Date: 2026-10-13. Status: complete deduction from the cited Fano theorems and the existing ample-bundle adjunction argument; pending independent review. The second Hodge number remains unbounded by this argument.

## Statement

Let $X$ be a smooth strict Calabi–Yau threefold that is the entire zero scheme of a regular section of an ample vector bundle $E$ of rank $r\ge1$ on a smooth connected projective variety $Y$ of dimension $r+3$. There is no bound on $r$, and no splitting or global-generation hypothesis.

Then

$$
h^{1,1}(X)\le16.
\tag{1}
$$

The bound is sharp. More precisely:

| Presenting rank $r$ | Bound for $h^{1,1}(X)$ |
| --- | --- |
| $1$ | $16$ |
| $2$ | $5$ |
| $3$ | $3$ |
| $4,5$ | $2$ |
| $r\ge6$ | $1$ |

Thus the unbounded-rank issue in [ample-bundle-zero-locus-bound.md](ample-bundle-zero-locus-bound.md) affects only $h^{2,1}$, and its genuinely unbounded-rank tail has Picard number one.

## Pseudoindex reduction

The established adjunction and Lefschetz argument in [ample-bundle-zero-locus-bound.md](ample-bundle-zero-locus-bound.md) gives

$$
Y\text{ smooth Fano},\qquad \det E\simeq -K_Y,\qquad
h^{1,1}(X)=\rho(Y).
\tag{2}
$$

For every rational curve $C\subset Y$, pull $E$ back to its normalization $\nu:\mathbf P^1\to C$. Ampleness and the splitting theorem on $\mathbf P^1$ give

$$
\nu^*E\simeq\bigoplus_{j=1}^r\mathcal O_{\mathbf P^1}(a_j),
\qquad a_j\ge1.
$$

Consequently the pseudoindex $\iota_Y$, the minimum of $-K_Y\cdot C$ over rational curves, satisfies

$$
\iota_Y\ge r.
\tag{3}
$$

[Novelli–Occhetta, Theorem 4.5](https://arxiv.org/pdf/0905.4388) proves $\rho(Y)(\iota_Y-1)\le\dim Y$ when $\iota_Y\ge(\dim Y+3)/3$. Their Theorem 5.2 proves the same inequality in dimension five without that additional restriction.

For $r\ge3$, the numerical hypothesis follows from $r\ge(r+6)/3$. For $r=2$, use their dimension-five theorem. Hence

$$
\rho(Y)(r-1)\le r+3\qquad(r\ge2),
\qquad
\rho(Y)\le\left\lfloor1+\frac4{r-1}\right\rfloor.
\tag{4}
$$

This proves every row of the table except the rank-one row. It also proves directly that $r\ge6$ forces $\rho(Y)=1$. It does not imply that the Fano index is at least $r$: the pseudoindex and divisibility index are different invariants.

## Rank-one endpoint

When $r=1$, $X$ is a smooth anticanonical divisor in a smooth Fano fourfold $Y$. [Casagrande, Theorem 1.1, *Fano 4-folds with $b_2>12$ are products of surfaces*, Inventiones Mathematicae 236 (2024)](https://doi.org/10.1007/s00222-024-01236-6) proves that $\rho(Y)>12$ forces

$$
Y\simeq S\times T
$$

for smooth del Pezzo surfaces $S,T$. Only this published threshold is needed here.

Write $d_S=(-K_S)^2$ and $d_T=(-K_T)^2$. Kodaira vanishing gives $h^1(\mathcal O_S)=h^2(\mathcal O_S)=0$; Noether's formula and topological Gauss–Bonnet give

$$
\rho(S)=b_2(S)=10-d_S,
\qquad
\rho(T)=10-d_T.
\tag{5}
$$

The crucial extra restriction is that a degree-one factor prevents a smooth anticanonical divisor in the product. Here is a proof requiring no classification of anticanonical base loci.

Suppose $d_S=1$. Riemann–Roch and Kodaira vanishing give $h^0(S,-K_S)=2$. Choose a basis $s_0,s_1$. These two sections have a common zero $p$: otherwise they generate $-K_S$ and define a morphism to $\mathbf P^1$, which would force $(-K_S)^2=0$.

Every section of $-K_{S\times T}=(-K_S)\boxtimes(-K_T)$ has the form

$$
s=s_0\boxtimes t_0+s_1\boxtimes t_1,
\qquad t_0,t_1\in H^0(T,-K_T).
$$

The two $t_j$ also have a common zero $q$, since two sections cannot generate an ample line bundle of positive square on a projective surface. This includes the dependent and zero-section cases. At $(p,q)$ all four local functions vanish, so

$$
s(p,q)=0,\qquad ds(p,q)=0.
$$

The zero divisor is singular there. Thus a smooth $X$ requires $d_S,d_T\ge2$. Equations (2) and (5) yield

$$
h^{1,1}(X)=\rho(Y)=20-d_S-d_T\le16.
\tag{6}
$$

If $\rho(Y)\le12$, the asserted bound already holds. This completes the proof of (1).

## Sharpness and upper Picard stratum

Take two smooth degree-two del Pezzo surfaces. For example, each can be realized as the double cover of $\mathbf P^2$ branched along a smooth quartic; its anticanonical bundle is the pullback of $\mathcal O_{\mathbf P^2}(1)$, hence ample and globally generated. Their product has ample globally generated anticanonical bundle, so Bertini gives a smooth anticanonical threefold $X$.

Adjunction gives $K_X\simeq\mathcal O_X$. The sequence

$$
0\longrightarrow K_Y\longrightarrow\mathcal O_Y\longrightarrow\mathcal O_X\longrightarrow0
$$

and Kodaira vanishing with Serre duality show that $X$ is connected and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. Lefschetz gives $h^{1,1}(X)=8+8=16$.

The second Hodge number can also be calculated for every product case. Put $a=c_1(S)$, $b=c_1(T)$ and $D=a+b$. The tangent sequence for $X\in|D|$ gives

$$
e(X)=\int_Y\bigl(Dc_3(Y)-D^2c_2(Y)\bigr).
$$

Since

$$
c_2(Y)=c_2(S)+ab+c_2(T),\qquad
c_3(Y)=c_2(S)b+ac_2(T),
$$

the terms involving either surface's $c_2$ cancel, leaving

$$
e(X)=-2d_Sd_T,\qquad
h^{2,1}(X)=20-d_S-d_T+d_Sd_T.
\tag{7}
$$

In particular the sharp example has Hodge pair $(16,20)$. Moreover, if any ample-bundle zero locus in this note has $h^{1,1}>12$, equation (4) forces $r=1$, and Casagrande's theorem forces the product case. Up to exchanging the factors, the possibilities are exactly:

| $(d_S,d_T)$ | $(h^{1,1},h^{2,1})$ |
| --- | --- |
| $(2,2)$ | $(16,20)$ |
| $(2,3)$ | $(15,21)$ |
| $(2,4)$ | $(14,22)$ |
| $(3,3)$ | $(14,23)$ |
| $(2,5)$ | $(13,23)$ |
| $(3,4)$ | $(13,25)$ |

All occur: smooth del Pezzo surfaces of these degrees have globally generated anticanonical bundles, and the same Bertini and Lefschetz argument applies.

## Remaining rank problem

The entire subfamily with $h^{1,1}(X)\ge2$ is algebraically bounded: every one of its ample-bundle presentations has $r\le5$, so the earlier theorem applies with $R=5$. In particular, both Hodge numbers are bounded on that subfamily without specifying the presenting rank in advance.

The previous bounded-rank theorem already bounds both Hodge numbers whenever $r$ is bounded. Combining it with (4), an Hodge-unbounded sequence within the ample-bundle class would have a subsequence with

$$
r\longrightarrow\infty,\qquad h^{1,1}(X)=1,\qquad
h^{2,1}(X)\longrightarrow\infty.
\tag{8}
$$

More precisely, the minimum possible rank of an ample-bundle presentation would have to tend to infinity along such a subsequence. Merely choosing presentations of larger rank for a bounded collection of threefolds does not evade the bounded-rank theorem.

No general splitting theorem or bound on this minimum rank is obtained here. High pseudoindex proves the rank-one Picard reduction, but replacing it by high Fano index or assuming that a normalized bundle is globally generated would introduce additional hypotheses. The corank-three classification cited in the earlier note still does not cover the corank-four pair $(Y,E)$ here.

The consequence for the full research problem is conditional on the existence of this ample-bundle presentation. In particular, a strict Calabi–Yau threefold with $h^{1,1}>16$ admits no presentation of the specified kind at any rank. This restriction is stronger than excluding every individually fixed rank and does not require a classification of the presenting bundle.
