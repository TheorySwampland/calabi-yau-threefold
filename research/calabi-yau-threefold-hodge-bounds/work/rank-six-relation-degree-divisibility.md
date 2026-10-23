# Rank-six relation from degree divisibility

Date: 2026-10-23. Status: new deduction from symmetric determinantal degree and an odd-rank determinant line, pending separate mathematical review. This closes the rank-five-only alternative in the high-Chern minimum-selector branch: an actual positive-dimensional family of rank-six quadratic relations exists. The argument permits excess intersection and nonreduced relation schemes. It does not control the coordinate base of a produced relation.

## Result

Let $S$ be an $n$-dimensional complex vector space, let $K\subset\operatorname{Sym}^2S$ be a linear subspace, and write $a=\operatorname{codim}K$. Assume that no nonzero element of $K$ has rank at most four. Put

$$
e=6n-16-a,
\qquad
w_n=s_2(n-3)+s_2(n-2)+s_2(n-1)-5,
\tag{1}
$$

where $s_2(t)$ is the number of ones in the binary expansion of the nonnegative integer $t$. For $n\ge6$,

$$
\boxed{e>w_n\quad\Longrightarrow\quad
K\text{ contains an element of rank exactly six}.}
\tag{2}
$$

An irreducible family whose general member has rank six then has dimension at least $e$. In particular,

$$
\boxed{n\ge19,\quad a\le5n
\quad\Longrightarrow\quad
\text{a rank-six family of dimension at least }n-16\text{ exists}.}
\tag{3}
$$

No genericity, expected-dimension, reducedness, or transversality assumption on $K$ is used.

For the research selector, let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth birational model, and let $H$ be an integral nef representative of the minimum positive integral movable volume. Put

$$
V=H^3,\quad c=c_2(X)H\ge2V,\quad
r=h^0(X,H)=\frac{2V+c}{12},\quad j=3r-V\ge0,
\tag{4}
$$

and let $\delta$ be the cokernel dimension of multiplication in degree two. If $r\ge19$, the quadratic relation space contains an actual rank-six family of dimension at least

$$
\boxed{r+j+\delta-16.}
\tag{5}
$$

In particular this holds throughout the $V\ge730$ high-Chern branch, including every free selector considered in [free-minimum-reduced-vertex-bound.md](free-minimum-reduced-vertex-bound.md). The production argument also applies to a nonfree minimum selector; freeness is not needed here.

## An odd-rank family has an even hyperplane class

Let $T$ be a reduced projective scheme parametrizing symmetric forms of constant odd rank $2k+1$ in $\mathbf P(\operatorname{Sym}^2S)$. The universal form induces a symmetric map

$$
q:S^*\otimes\mathcal O_T\longrightarrow
S\otimes\mathcal O_T(1).
\tag{6}
$$

Constant rank makes its kernel and its quotient

$$
Q=(S^*\otimes\mathcal O_T)/\ker q
\tag{7}
$$

locally free. To see this also on a singular reduced $T$, use an invertible $(2k+1)$-minor locally; every larger minor vanishes as a function because it vanishes at every point of the reduced scheme. The usual matrix elimination then gives a locally free kernel and quotient.

The symmetric form descends to a nondegenerate pairing on $Q$ with values in $\mathcal O_T(1)$, hence

$$
Q\simeq Q^*\otimes\mathcal O_T(1),\qquad
(\det Q)^2\simeq\mathcal O_T(2k+1).
\tag{8}
$$

Therefore the actual line bundle

$$
M=\det Q\otimes\mathcal O_T(-k)
\quad\text{satisfies}\quad
\boxed{M^2\simeq\mathcal O_T(1).}
\tag{9}
$$

No finite cover or division in a rational Picard group is involved. It follows that every integral $d$-dimensional closed subvariety $A\subset T$ has degree divisible by $2^d$:

$$
\deg A
=\int_Ac_1(\mathcal O_T(1))^d
=2^d\int_Ac_1(M)^d
\in2^d\mathbf Z.
\tag{10}
$$

The same divisibility holds for the degree of every integral-coefficient $d$-cycle supported on $T$. In the application, $2k+1=5$.

## A cycle survives an excess linear intersection

Let $W\subset\mathbf P^N$ be an integral projective variety of dimension $m$ and degree $D$, and let $\Lambda$ be a linear subspace of codimension $a\le m$. There is an effective integral-coefficient cycle

$$
Z\text{ of pure dimension }m-a,
\qquad \operatorname{Supp}Z\subset W\cap\Lambda,
\qquad \deg Z=D.
\tag{11}
$$

Here is an elementary construction which does not require a proper intersection. Write $\Lambda=H_1\cap\cdots\cap H_a$ and begin with $[W]$. At the $i$-th step, apply the following operation to each positive-dimensional integral component of the current cycle.

* If it is not contained in $H_i$, take its proper hyperplane-section cycle with $H_i$.
* If it is contained in $H_i$, intersect it with a general auxiliary hyperplane instead. This section is still contained in $H_i$ because the whole component was.

In both cases dimension drops by one, degree is unchanged, coefficients remain positive integers, and support remains in all the preceding hyperplanes as well as $H_i$. After $a$ steps this proves (11). Equivalently these operations represent the integral Cartier-divisor intersection class; see [Stacks Project, Definition 82.22.1 and Lemma 82.22.4](https://stacks.math.columbia.edu/tag/0ER0).

Let $\Sigma_6\subset\mathbf P(\operatorname{Sym}^2S)$ denote the projective variety of symmetric matrices of rank at most six. It is integral and has dimension $6n-16$. Apply (11) to $W=\Sigma_6$ and $\Lambda=\mathbf P K$. If $e\ge0$, it produces an $e$-cycle of degree $\deg\Sigma_6$ supported on the actual intersection, even when that intersection is excessive or nonreduced.

Suppose now that $K$ has no rank-six element. The hypothesis excluding ranks at most four makes

$$
T=(\Sigma_6\cap\mathbf P K)_{\mathrm{red}}
\tag{12}
$$

a constant-rank-five projective scheme. Equations (9)–(11) therefore imply the necessary divisibility

$$
\boxed{2^e\mid\deg\Sigma_6.}
\tag{13}
$$

The key point is that excess dimension does not remove this divisibility: the cycle in (11) has the required dimension and retains the full degree.

## Exact binary valuation of the determinantal degree

Write $D_n=\deg\Sigma_6$. The Harris–Tu symmetric determinantal degree formula, reproduced in [Friedland–Krattenthaler, *2-adic valuations of certain ratios of products of factorials and applications*, Linear Algebra and its Applications 426 (2007), printed p. 3, equation (1.3)](https://mat.univie.ac.at/~kratt/artikel/friekrat.html), gives

$$
D_n=\prod_{i=0}^{n-7}
\frac{\binom{n+i}{n-6-i}}{\binom{2i+1}{i}}.
\tag{14}
$$

For $n=6$ the product is empty and $D_6=1$. The following specialization is an exact identity:

$$
\boxed{\nu_2(D_n)=s_2(n-3)+s_2(n-2)+s_2(n-1)-5=w_n.}
\tag{15}
$$

For completeness, put $b=n-6$ and write $s(t)=s_2(t)$ and $S(t)=\sum_{v=1}^t s(v)$, with $S(0)=0$. Legendre's formula $\nu_2(t!)=t-s(t)$, together with $s(2i+6)=s(i+3)$ and $s(2i+1)=s(i)+1$, gives the valuation of the $i$-th factor of (14) as

$$
s(b-i)+s(i+3)-s(n+i)-s(i+1)+1.
\tag{16}
$$

For $b\ge1$, summing over $0\le i\le b-1$ gives

$$
\begin{aligned}
\nu_2(D_n)
={}&b+S(b)+s(b+1)+s(b+2)-2\\
&-S(2b+5)+S(b+5).
\end{aligned}
\tag{17}
$$

The elementary binary identity $S(2b+5)=2S(b+2)+b+3$ reduces this to

$$
S(b+5)-S(b+2)-5
=s(n-3)+s(n-2)+s(n-1)-5.
\tag{18}
$$

The case $n=6$ agrees directly with (15). Thus (13) implies $e\le w_n$, proving (2).

There is a uniform threshold useful for the selector. Put $t=\lfloor\log_2(n-1)\rfloor$. Each of the three binary sums in (15) is at most $t+1$, so

$$
w_n\le3t-2.
\tag{19}
$$

For $27\le n\le32$, the right side is ten and is less than $n-16$. For $n\ge33$, one has $t\ge5$ and $n\ge2^t+1$; the inequality $2^t-13>3t$ starts at $t=5$ and persists by induction. This again gives $w_n<n-16$.

For the remaining eight values $19\le n\le26$, the exact values from (15) are respectively

$$
0,\ 2,\ 2,\ 3,\ 3,\ 5,\ 4,\ 4,
\tag{20}
$$

all strictly below $n-16$. These finite integer evaluations finish the proof of (3); they concern the general determinantal formula, not Calabi–Yau example data. No optimality assertion for the threshold nineteen is needed.

Finally, a rank-six point lies in the smooth stratum of $\Sigma_6$. Intersecting with $a$ linear equations gives local dimension at least $6n-16-a=e$. An irreducible component through such a point has a nonempty open rank-six locus and dimension at least $e$. This proves the family assertion.

## Application to the minimum selector

Take $S=H^0(X,H)$ and

$$
K=\ker\left(\operatorname{Sym}^2S\longrightarrow H^0(X,2H)\right).
\tag{21}
$$

Nef-big vanishing and Riemann–Roch give $h^0(X,2H)=V+2r=5r-j$. Consequently

$$
a=\operatorname{codim}K=5r-j-\delta,
\qquad e=r+j+\delta-16.
\tag{22}
$$

The [minimum-selector ruling-pencil argument](rank-six-complete-base-selection-obstruction.md#a-minimum-movable-selector-has-no-rank-at-most-four) excludes every nonzero relation of rank at most four. Since $j,\delta\ge0$, equations (2)–(3) apply for $r\ge19$ and give (5). In the research range $V\ge730$, equation (4) gives $r\ge244$, well inside that range.

This proves existence of a genuine rank-six family, rather than merely existence of a rank-five-or-six relation. Rank-five components of the relation scheme may still exist; what is excluded is their accounting for the entire rank-at-most-six intersection.

## Consequence for the remaining base geometry

The rank-six vertex-incidence analysis can now be applied to an actual family in every high-volume high-Chern minimum-selector case. In the free branch, [free-minimum-reduced-vertex-bound.md](free-minimum-reduced-vertex-bound.md#maximal-isotropic-incidence) implies that above its reduced-vertex threshold every such family has a dominating vertex component whose total evaluation differential has generic rank at most two. The separate finite-base and curve-base results can therefore be used without an additional rank-five-to-six production hypothesis.

The degree argument does not make the relation scheme generically reduced, remove its tangent excess, or make a coordinate base finite, locally complete intersection, reduced, or integral. It supplies the missing rank-six family and leaves the geometry of its necessarily defective coordinate base as the next problem. It does not itself prove an absolute minimum-volume bound or settle the original Hodge-sum proposition.
