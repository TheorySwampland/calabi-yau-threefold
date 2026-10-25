# Endpoint theta general-star rank gap

Date: 2026-10-23. Status: new exclusion of every rank-seven member in a general fixed-section theta family; pending separate mathematical review. The proof uses the actual birational residual series and linear general position of its general hyperplane section.

## Result

Retain the endpoint curve notation

$$
2A=K_C,\qquad \deg A=V=3b+6,\qquad h^0(A)=b+2,
\qquad b\ge242.
$$

Choose any gonality pencil $E$ of degree $k$, and put

$$
T=H^0(C,A-E),\qquad n=\dim T,\qquad
F=\operatorname{Fix}|A-E|,\qquad f=\deg F,
\qquad M=A-E-F.
$$

The [residual-series theorem](endpoint-theta-residual-birationality.md) gives birationality of $|M|$ and

$$
\varepsilon=2n+k-2(b+2)\ge0,
\qquad k+f+\varepsilon\le b+6.
\tag{1}
$$

For a sufficiently general fixed nonzero $s\in T$, every $t\notin\mathbf Cs$ satisfies

$$
\boxed{\deg(s,t)_0\le f+n-2<V-2k.}
\tag{2}
$$

Consequently the lifted theta quadric $q(s,t)$ never has rank seven. Every nonzero member of this general fixed-$s$ linear family has rank five, six, or eight. If it contains no rank-at-most-six member, the entire projective family has constant rank eight.

For every rank-eight member in this family, its two pushforward ruling charges satisfy

$$
\boxed{
a_1=k,\qquad
a_2-k\ge
\Delta:=2b+6-\frac{3k+\varepsilon}{2}-f
\ge\frac b2-3+\frac f2+\varepsilon>0.
}
\tag{3}
$$

Thus these rank-eight charges are uniformly unequal throughout the general star, including its special members with extra common zeros. The conclusion does not assert that a rank-six degeneration exists.

## Common zeros of a general residual section

Factor a section of $A-E$ by the canonical section of its fixed divisor $F$. This identifies $T$ with the complete section space $H^0(C,M)$, of dimension $n$. The morphism

$$
\varphi_M:C\longrightarrow C_M\subset\mathbf P^{n-1}
$$

is finite and birational onto an integral nondegenerate curve. A general hyperplane avoids the finitely many points where normalization is not an isomorphism and meets $C_M$ transversely. Its inverse image is therefore a reduced divisor $D$ on $C$, disjoint from $\operatorname{Supp}F$.

Choose $s$ so that its moving zero divisor is such a general $D$. The points of $D$, viewed in its hyperplane $H_s\cong\mathbf P^{n-2}$, are in linear general position. This is the general-hyperplane uniform-position theorem in characteristic zero; the symmetric-position formulation and its implication to linear general position are recalled in [Petrakiev, *A step in Castelnuovo theory via Gröbner bases*, §2.1, p. 4](https://arxiv.org/pdf/math/0604517#page=4).

For $t\notin\mathbf Cs$, its hyperplane $H_t$ is distinct from $H_s$. Their intersection is a proper hyperplane of $H_s$, so it contains at most $n-2$ of the points of $D$. Because $D$ is reduced and disjoint from $F$, all multiplicities in the common zero divisor are accounted for exactly as

$$
(s,t)_0=F+\sum_{\substack{p\in D\\t/F\text{ vanishes at }p}}p.
$$

This proves the first inequality of (2), simultaneously for every independent $t$. No generality condition on $t$ is needed.

Using $n=b+2-k/2+\varepsilon/2$, its difference from the rank-seven threshold is

$$
\begin{aligned}
(V-2k)-(f+n-2)
&=2b+6-\frac{3k+\varepsilon}{2}-f\\
&\ge\frac b2-3+\frac f2+\varepsilon>0,
\end{aligned}
\tag{4}
$$

where the second line uses (1). This proves all of (2).

## Exclude the second gonality pencil in this star

The [exact theta charge identity](endpoint-theta-rank-eight-charge.md#rank-seven-charge-and-the-generic-rank-dichotomy) says that every rank-seven member has complete support base

$$
\Xi=(s,t)_0,
\qquad \deg\Xi=V-2k.
\tag{5}
$$

Equations (2) and (5) contradict one another. Hence the general fixed-$s$ star has no rank-seven member, even on its special parameter locus.

Equivalently, a hypothetical rank-seven pair would give a second gonality pencil

$$
E'=A-E-\Xi,\qquad \deg E'=k,
\qquad A=E+E'+\Xi.
$$

After removing $\Xi$, the two sections $s,t$ generate $E'$ without base points. Minimality of gonality makes this a complete pencil: three sections in degree $k$ would give two sections after subtracting a point, contradicting minimality. Its fixed divisor inside $|A-E|$ would have degree $V-2k$. The general-position calculation proves that no such subpencil can contain the chosen general $s$.

This does not exclude second gonality pencils obtained from special $s$. Every member of such a special subpencil can lie in the proper locus of residual hyperplanes whose section is not in linear general position.

## Rank-eight consequence and limitation

For rank eight, the same exact-base theorem gives $\Xi=(s,t)_0$ and ruling charges

$$
\{k,V-k-\deg\Xi\}.
$$

Substituting (2) proves (3). In particular the smaller charge remains exactly $k$ throughout the general star.

The existing spinor pencil inequality uses that smaller charge and gives $V\le(k+1)^2$. The new strict gap between the two charges does not itself improve that inequality. The precise residual alternative is a constant-rank-eight general star, or one with rank-at-most-six degenerations; the present curve argument does not eliminate the first alternative.

## Birationality and multiplication continuation

The [one-point boundary theorem](endpoint-theta-rank-eight-birationality.md) now proves that a general rank-eight member maps birationally onto its six-quadric image. The independent [boundary-bubble argument](endpoint-theta-boundary-bubble-birationality.md) obtains the same conclusion from a degree-one ruling-plane component in the graph specialization. Generic rank eight suffices; constancy of rank on the entire star is unnecessary. These conclusions do not prove that the image is smooth or that the map is an embedding, so the volume inequality above remains unchanged.

The [boundary multiplication criterion](endpoint-theta-boundary-multiplication-defect.md#conditional-hodge-closure) supplies a different conditional closure. Put $M=A-E-F$ and $P=E+F$, where $F$ is the residual fixed divisor. If $h^0(P)=2$ and the cokernel of $H^0(M)\otimes H^0(K_C-P)\to H^0(K_C+M-P)$ has dimension at most one, then every lifted theta determinant, including special pairs, has rank at most six. The established full-family rank-six closure then applies. No such cokernel bound is proved. The [Steiner completion limit](endpoint-theta-steiner-completion-limit.md) shows why the fixed-isotropic matrix and actual curve-pencil columns alone do not supply it: constant-rank-eight formal completions exist exactly when $k\ge8+\varepsilon$.
