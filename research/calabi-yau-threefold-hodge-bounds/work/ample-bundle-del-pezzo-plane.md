# Polarized planes in the residual del Pezzo fiber

## Scope

Status: new internal deduction, pending independent review. This note closes the excess-one ample-bundle branch in all sufficiently large dimensions. It combines the new normalization and section-ring results with an elementary plane construction. The conservative dimension threshold is sufficient for boundedness; no optimal threshold is claimed.

Retain the setup of [the exceptional-degree calculation](ample-bundle-exceptional-degree.md): $n=r+3$, $r\ge8$, $\ell=r+1$, and the second contraction $\varphi:\mathbf P_Y(E)\to T$ is divisorial, with exceptional divisor $A$. Its relative degree over $Y$ is $b$. The previously established reductions leave, if $b>1$, only a general exceptional fiber of dimension

$$
m=r+2=n-1.
$$

By [the normalization argument](ample-bundle-del-pezzo-fiber-normalization.md), this fiber $(F,H)$ is normal and geometrically integral, with $H=\xi|_F$ ample, and

$$
\omega_F\simeq\mathcal O_F(-(m-1)H),\qquad
H^q(F,tH)=0\quad(0<q<m,\ t\in\mathbf Z),\qquad
\Delta(F,H)=g(F,H)=1.
\tag{1}
$$

The [weighted-model note](ample-bundle-del-pezzo-weighted-model.md) applies Fujita's ladder theorem with precisely these hypotheses. No canonical, log-canonical, or rational-singularity assumption is introduced.

## Elementary plane construction

Let $W\subset\mathbf P^N$ be the common zero scheme of homogeneous polynomials of positive degrees $d_1,\ldots,d_c$. Put

$$
T=\sum_{i=1}^c\frac{d_i(d_i+1)}2.
$$

If $N\ge T+2$, every closed point $p\in W$ lies on a linear plane contained in $W$. Neither smoothness nor the expected codimension is required.

Choose coordinates with $p=[1:0:\cdots:0]$. Since each defining polynomial vanishes at $p$, write it as

$$
f_i(x_0,x)=\sum_{j=1}^{d_i}x_0^{d_i-j}f_{ij}(x),
\qquad \deg f_{ij}=j,
$$

where $x=(x_1,\ldots,x_N)$. The common zero locus of the $\sum_i d_i$ forms $f_{ij}$ in $\mathbf P^{N-1}$ is nonempty: the number of forms is at most $T<N$, so the homogeneous ideal cannot have height $N$. Choose a point $[u]$ in this locus. Then the line spanned by $p$ and $[0:u]$ lies in $W$.

For each pair $(i,j)$, require the binary form $f_{ij}(a u+b v)$ to vanish identically. Its coefficient of $a^j$ is already zero. The remaining $j$ coefficients are homogeneous polynomials in $v$, of respective degrees $1,\ldots,j$. In total there are at most $T$ homogeneous equations on $[v]\in\mathbf P^{N-1}$. They all vanish at $[u]$, and their common zero locus has dimension at least

$$
N-1-T\ge1.
$$

Consequently it contains a point $[v]\ne[u]$. The independent vectors $(1,0)$, $(0,u)$, and $(0,v)$ span a plane on which every $f_i$ vanishes. This proves the assertion scheme-theoretically.

In particular, the sufficient ambient dimensions are $N\ge8$ for a cubic or two quadrics, $N\ge12$ for a quartic, and $N\ge23$ for a sextic.

## Degree at most four

Write $d=H^m$. The section-ring result gives the following models, including their stated polarization:

| Degree | Model | Sufficient dimension for a plane through a general point |
| --- | --- | --- |
| $d=1$ | Sextic in $\mathbf P(1^m,2,3)$ | $m\ge24$ |
| $d=2$ | Quartic in $\mathbf P(1^{m+1},2)$ | $m\ge12$ |
| $d=3$ | Cubic in $\mathbf P^{m+1}$ | $m\ge7$ |
| $d=4$ | Complete intersection of two quadrics in $\mathbf P^{m+2}$ | $m\ge6$ |

Here a plane means a finite morphism $h:\mathbf P^2\to F$ satisfying $h^*H\simeq\mathcal O_{\mathbf P^2}(1)$. In fact the constructions below are closed immersions.

The cubic and two-quadric cases follow immediately from the elementary construction. For degree two, use weight-one coordinates $x_0,\ldots,x_m$ and a weight-two coordinate $y$. A general point $p$ has at least one nonzero weight-one coordinate. Choose a quadratic form $q(x)$ whose value at a representative of $p$ equals its $y$-coordinate. The weighted graph

$$
\mathbf P^m\longrightarrow\mathbf P(1^{m+1},2),
\qquad [x]\longmapsto[x:q(x)]
$$

is a closed immersion, pulls back $\mathcal O(1)$ to $\mathcal O_{\mathbf P^m}(1)$, and contains $p$. Restricting the weighted quartic equation to this graph gives an ordinary quartic equation on $\mathbf P^m$. If it vanishes identically, the entire graph lies in $F$. Otherwise the elementary construction supplies a plane through $p$ when $m\ge12$.

For degree one, choose quadratic and cubic forms $q(x),c(x)$ matching the weight-two and weight-three coordinates of a general point. The graph

$$
\mathbf P^{m-1}\longrightarrow\mathbf P(1^m,2,3),
\qquad [x]\longmapsto[x:q(x):c(x)]
$$

again preserves the polarization. The defining equation restricts to a sextic. The bound $m-1\ge23$, equivalently $m\ge24$, gives a plane through the chosen point. These graphs are entirely in the locus where some weight-one coordinate is nonzero, so the polarization has no Cartier-index ambiguity on them.

## Degree at least five

For $d\ge3$, Fujita's ladder theorem and the section-ring result make $H$ very ample and normally generated. Since $F$ is normal, its embedding is arithmetically normal. From $h^0(F,H)=d+m-1$, its codimension is $d-2$, so it is a variety of almost minimal degree.

The classification of arithmetically normal varieties of almost minimal degree implies that a noncone member of codimension at least three has dimension at most six. A precise primary account is [Brodmann–Schenzel, *On varieties of almost minimal degree in small codimension*, §1, Remark 3.4(B), and the following proof paragraph](https://arxiv.org/pdf/math/0506279). The noncone convention is imposed in §1. The proof paragraph explicitly gives the bound six for codimension at least three and four for codimension at least four, citing Fujita's classification; the former also agrees with their Theorem 2.2. The displayed four in the first sentence of Remark 3.4(B) is inconsistent with that theorem and its proof, and is not the bound used here.

Split off all cone variables from the homogeneous coordinate ring. The remaining embedded base is still integral and arithmetically normal, has the same degree and codimension, and is not a cone. Thus for $d\ge5$ its dimension $q$ is at most six. The original $F$ is a cone with linear vertex of dimension

$$
v=m-q-1.
$$

For $m\ge10$, one has $v\ge3$. The join of this vertex with any point of the base is a linear space of dimension $v+1$, and these spaces cover $F$. Through each point outside the vertex choose a plane in the corresponding join. This supplies the required polarized plane. The argument allows elliptic cones and other noncanonical singularities; excluding them is unnecessary.

## Excess-one consequence

Every normal fiber satisfying (1) with $m\ge24$ is covered by polarized planes. Since general exceptional fibers cover a dense subset of $A$, and $A$ dominates $Y$, one of these planes passes through a point above the general open subset required by [the linear-space criterion](ample-bundle-excess-one-linear-fiber.md#linear-space-criterion).

In the residual case,

$$
\dim\varphi(A)=r-1,
\qquad r+2-2=r>r-1.
$$

Thus the criterion with $k=2$ applies and forces $b=1$, contradicting the residual assumption. Combining this with the previously completed smaller-fiber and maximal-fiber branches proves:

> For $n\ge25$, an excess-one pair in this setup has $b=1$ and hence $E\simeq M^{\otimes2}\oplus M^{\oplus(r-1)}$, with $-K_Y=(r+1)M$.

The bundle splitting is the established degree-one reduction, not a consequence inferred from the singular-fiber classification alone.

The associated smooth strict Calabi–Yau threefold zero loci therefore form an algebraically bounded class throughout the excess-one branch, without a rank bound. Indeed the cases $n\le24$ have $r\le21$ and are covered by [the bounded-rank theorem](ample-bundle-zero-locus-bound.md), while $n\ge25$ is covered by [the split Mukai reduction](mukai-split-bundle-rank-reduction.md). The threshold is only a finite-rank cutoff; it need not be sharp.

This closes one residual branch of the ample-bundle presentation problem. The excess-two branch with a birational second contraction and higher-degree minimal rational curves remains outside this conclusion.
