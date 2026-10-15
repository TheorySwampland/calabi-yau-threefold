# Nonsquare Segre equality obstruction

## Status

New exploration result, 2026-10-16; the argument is complete below and awaits human or separately commissioned review. It excludes the growing numerical branch left by [Nonsquare primitive flat factor bound](nonsquare-primitive-flat-factor-bound.md). The new step uses an actual determinant surface and the projective conormal sequence. The previous batch's reduction is taken as established.

## Conormal lemma

Every smooth projective strict Calabi–Yau threefold $X\subset\mathbf P^N$, with $H=\mathcal O_X(1)$ and normal bundle $N$, satisfies

$$
\boxed{H^1(X,N^*)=0.}
$$

Consequently there is no exact sequence

$$
0\longrightarrow\mathcal O_X^{\oplus k}
\longrightarrow\bigoplus_j A_j
\longrightarrow N
\longrightarrow0
$$

with $k>0$ and all $A_j$ ample line bundles. No simple-connectivity, Picard-rank, primitivity, or linear-normality assumption is needed for this lemma.

To prove the vanishing, restrict the Euler sequence:

$$
0\longrightarrow\Omega^1_{\mathbf P^N}|_X
\longrightarrow\mathcal O_X(-H)^{\oplus(N+1)}
\longrightarrow\mathcal O_X
\longrightarrow0.
$$

Its connecting map identifies $H^1(\Omega^1_{\mathbf P^N}|_X)$ with $\mathbf C$, since $H^0(\mathcal O_X(-H))=H^1(\mathcal O_X(-H))=0$. The latter vanishing follows from Serre duality and Kodaira vanishing. The natural map

$$
H^1(\Omega^1_{\mathbf P^N}|_X)\longrightarrow H^1(\Omega_X^1)
$$

sends the generator to $c_1(H)$, which is nonzero since $H^3>0$. The map is therefore injective. Since $H^0(\Omega_X^1)=0$, the conormal long exact sequence proves $H^1(N^*)=0$.

The proposed extension by $\mathcal O_X^{\oplus k}$ would then split, because

$$
\operatorname{Ext}^1(N,\mathcal O_X^{\oplus k})
=H^1(N^*)^{\oplus k}=0.
$$

Its middle bundle would have a trivial quotient. This is impossible because $H^0(X,A_j^{-1})=0$ for every ample $A_j$.

## Theorem

Let $X\subset\mathbf P^N$ be a smooth simply connected projective Calabi–Yau threefold, and put $H=\mathcal O_X(1)$ and $d=H^3$. There is no globally generated vector bundle $W$ of rank $b\ge3$ such that

$$
\det W=\mathcal O_X(2H),\qquad
\int_Xc_2(W)H=2d,\qquad
\int_Xc_3(W)=2d,
\tag{1}
$$

and

$$
N_{X/\mathbf P^N}(-H)\simeq W^{\oplus2}.
\tag{2}
$$

The theorem itself does not require Picard rank one, primitivity, or linear normality. Those assumptions enter the prior reduction to (1) and (2).

Under the hypotheses of [Nonsquare primitive flat factor bound](nonsquare-primitive-flat-factor-bound.md), it follows that

$$
a=2,\quad b\ge600
\quad\Longrightarrow\quad
(h^{1,1}(X),h^{2,1}(X))=(1,1).
\tag{3}
$$

In particular this argument bounds the Hodge numbers of the entire conditional class with smaller residual rank $a=2$. The companion [zero Segre exclusion](nonsquare-zero-segre-exclusion.md) also excludes the remaining $(1,1)$ case for $b\ge600$; together the two arguments give $b\le599$, $N\le1201$, and $d\le7211$, hence bounded embedded families under the prior hypotheses.

## Determinant surface

Choose $b$ general global sections of $W$, giving a map

$$
\sigma:\mathcal O_X^{\oplus b}\longrightarrow W.
\tag{4}
$$

Its determinant is a section of $\mathcal O_X(2H)$. The divisor

$$
D=\{\operatorname{rank}\sigma\le b-1\}
\tag{5}
$$

is smooth, and $\operatorname{rank}\sigma=b-1$ everywhere on $D$.

Here is the transversality argument needed for this assertion. Since $W$ is globally generated, evaluation from the parameter space $H^0(X,W)^{\oplus b}$ onto the space of $b$-by-$b$ matrices in each fiber is surjective. The universal evaluation map is therefore a submersion along that fiber space. The stratum of matrices of rank $b-1$ is smooth of codimension one, whereas the locus of rank at most $b-2$ has codimension four. Generic smoothness gives a smooth inverse image of the first stratum for a general parameter; the second has empty inverse image because $\dim X=3$. A general determinant is not identically zero, since evaluation is surjective at any chosen point.

The divisor $D$ is nonempty because $\mathcal O_X(2H)$ is ample. It is connected: the sequence for $D$ and Kodaira vanishing with Serre duality give

$$
H^0(D,\mathcal O_D)=\mathbf C.
$$

Thus $D$ is a smooth connected surface. Locally reducing (4) to the matrix $\operatorname{diag}(1,\ldots,1,f)$ shows that its cokernel is the pushforward of a line bundle $L$ on $D$:

$$
0\longrightarrow\mathcal O_X^{\oplus b}
\longrightarrow W
\longrightarrow i_*L
\longrightarrow0,
\qquad i:D\hookrightarrow X.
\tag{6}
$$

Let $\pi:\mathbf P_X(W)\to X$ use the quotient convention, and write

$$
z=c_1(\mathcal O_{\mathbf P(W)}(1)),\qquad h=\pi^*H.
$$

The $b$ chosen sections cut a surface $S$ in $\mathbf P(W)$ with class $z^b$. Over a point outside $D$ there is no quotient annihilating the sections. Over a point of $D$ there is exactly one, namely the quotient by their rank-$b-1$ image. The same local diagonal form proves scheme-theoretically that

$$
S\simeq D,\qquad
\mathcal O_{\mathbf P(W)}(1)|_S\simeq L,\qquad
h|_S=H|_D.
\tag{7}
$$

## Equality on the surface

The projective bundle formula gives

$$
\begin{aligned}
\int_{\mathbf P(W)}z^b h^2
&=\int_Xc_1(W)H^2=2d,\\
\int_{\mathbf P(W)}z^{b+1}h
&=\int_X\bigl(c_1(W)^2-c_2(W)\bigr)H=2d,\\
\int_{\mathbf P(W)}z^{b+2}
&=\int_X\bigl(c_1(W)^3-2c_1(W)c_2(W)+c_3(W)\bigr)=2d.
\end{aligned}
\tag{8}
$$

Consequently, on the smooth surface $D$,

$$
(H|_D)^2=c_1(L)\,H|_D=c_1(L)^2=2d.
\tag{9}
$$

The class $M=c_1(L)-H|_D$ satisfies $M\,H|_D=0$ and $M^2=0$. Since $H|_D$ is ample, the Hodge index theorem implies $M=0$ in numerical cohomology. One precise statement of this classical equality case is [Yuan–Zhang, Appendix A, Theorem A.1](https://web.math.princeton.edu/~shouwu/publications/hodge-I-version2.pdf).

The homotopy Lefschetz theorem for a smooth ample divisor gives

$$
\pi_1(D)\simeq\pi_1(X)=0.
\tag{10}
$$

The classical primary reference for the homotopy version is [Bott, “On a theorem of Lefschetz”](https://doi.org/10.1307/mmj/1028998225). Thus $H^2(D,\mathbf Z)$ has no torsion, by the universal coefficient theorem, and $H^1(D,\mathcal O_D)=0$. The first Chern class map from $\operatorname{Pic}(D)$ is injective. Hodge index gives $c_1(L(-H))=0$ in real cohomology, and torsion freeness therefore gives

$$
L\simeq\mathcal O_D(H).
\tag{11}
$$

This is a surface argument with the ample class $H|_D$. It does not apply a big-and-nef proportionality conclusion to $h$ on all of $\mathbf P(W)$, where $h$ is not big.

## Bundle resolution

Pull (6), with (11), back along the natural quotient

$$
\mathcal O_X(H)\longrightarrow i_*\mathcal O_D(H).
$$

The resulting middle bundle $\widetilde W$ lies in the two exact sequences

$$
0\longrightarrow\mathcal O_X^{\oplus b}
\longrightarrow\widetilde W
\longrightarrow\mathcal O_X(H)
\longrightarrow0
\tag{12}
$$

and

$$
0\longrightarrow\mathcal O_X(-H)
\longrightarrow\widetilde W
\longrightarrow W
\longrightarrow0.
\tag{13}
$$

Since

$$
\operatorname{Ext}^1(\mathcal O_X(H),\mathcal O_X)
=H^1(X,\mathcal O_X(-H))=0
$$

by Serre duality and Kodaira vanishing, (12) splits. We obtain

$$
\boxed{
0\longrightarrow\mathcal O_X(-H)
\longrightarrow\mathcal O_X^{\oplus b}\oplus\mathcal O_X(H)
\longrightarrow W
\longrightarrow0.}
\tag{14}
$$

No claim is needed that the $b$ linear entries in the first map have empty common zero locus. Local freeness only requires that these entries and its quadratic entry do not vanish simultaneously.

## Conormal obstruction

Twisting (14) by $H$ and taking two copies, as required by (2), gives

$$
0\longrightarrow\mathcal O_X^{\oplus2}
\longrightarrow
\mathcal O_X(H)^{\oplus2b}\oplus\mathcal O_X(2H)^{\oplus2}
\longrightarrow N_{X/\mathbf P^N}
\longrightarrow0.
\tag{15}
$$

The conormal lemma excludes this extension, because its kernel is a nonzero trivial bundle and every summand of its middle bundle is ample. This proves the theorem.

Equivalently, dualizing (15) directly gives $h^1(N^*)=2$ from the vanishing of $H^0$ and $H^1$ of its negative line-bundle terms, contradicting the lemma.

## Consequence and scope

The previous reduction gives, for $a=2$ and $b\ge600$, exactly two necessary possibilities:

$$
\begin{array}{c|c|c|c}
(c_2(W)/H^2,c_3(W)/H^3)&d&c_2(X)H&e(X)\\ \hline
(2,0)&6b+12&2d&0\\
(2,2)&6b+12&2d&-4d.
\end{array}
$$

The second row satisfies (1) and is now excluded geometrically. The first row has Hodge pair $(1,1)$ because the original hypothesis is $\operatorname{Pic}(X)=\mathbf Z[H]$. It is excluded for $b\ge600$ by the separate [zero Segre argument](nonsquare-zero-segre-exclusion.md).

For $b<600$, linear normality and the prior positive second-Chern pairing give

$$
d<6(2b+4)\le7212.
$$

Thus the degree-dependent Hodge bound already proved in the unit bounds the Hodge numbers in this finite-rank range as well. Combined with (3), this proves Hodge boundedness of the entire stated $a=2$ class.

The geometric restriction is essential. Bundles with the resolution (14) and the Chern data (1) do exist independently of a normal-bundle presentation: choose $b\ge4$ sections of $H$ with no common zero and any quadratic section, and take the displayed cokernel. The contradiction arises from identifying two copies of its twist with the actual projective normal bundle. It is not a prohibition on globally generated bundles with these Chern classes.
