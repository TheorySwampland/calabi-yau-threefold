# Nonnegative symmetric and alternating matrix presentation

Date: 2026-10-13. Status: complete format reduction, pending independent review. The surviving threefold families are classical; the deduction here removes a matrix-size bound and allows constant entries. It does not provide a matrix presentation of an arbitrary Calabi–Yau threefold.

## Statement

Let $E=\bigoplus_{i=1}^m\mathcal O_{\mathbf P^N}(a_i)$ and let $A$ be a section of either $\operatorname{Sym}^2E(t)$ or $\bigwedge^2E(t)$. Let $X=D_k(A)$ be the entire scheme defined by the rank condition, using minors in the symmetric case and Pfaffians in the alternating case. Assume that $X$ is a smooth connected threefold of positive expected codimension, with $K_X\simeq\mathcal O_X$.

Assume every allowed entry degree is nonnegative:

$$
a_i+a_j+t\ge0,
\quad
\begin{cases}
i\le j&\text{in the symmetric case},\\
i<j&\text{in the alternating case}.
\end{cases}
\tag{1}
$$

In the alternating case take $k$ even. Rank zero is allowed. No matrix-size, Picard-rank, primitivity, or arithmetically Gorenstein assumption is imposed.

**Theorem.** Every such $X$ belongs to one of the following nine smooth deformation families:

| Family | $h^{1,1}$ | $h^{2,1}$ |
| --- | --- | --- |
| Quintic in $\mathbf P^4$ | $1$ | $101$ |
| Complete intersection $(2,4)$ in $\mathbf P^5$ | $1$ | $89$ |
| Complete intersection $(3,3)$ in $\mathbf P^5$ | $1$ | $73$ |
| Complete intersection $(2,2,3)$ in $\mathbf P^6$ | $1$ | $73$ |
| Four quadrics in $\mathbf P^7$ | $1$ | $65$ |
| Degree-thirteen Pfaffian in $\mathbf P^6$ | $1$ | $61$ |
| Degree-fourteen Pfaffian in $\mathbf P^6$ | $1$ | $50$ |
| Codimension-seven linear section of $\operatorname{Gr}(2,7)$ | $1$ | $50$ |
| Reye congruence threefold | $1$ | $26$ |

In particular,

$$
\boxed{h^{1,1}(X)=1,\qquad h^{1,1}(X)+h^{2,1}(X)\le102.}
\tag{2}
$$

The symmetric rank-one Veronese presentation of four quadrics is included in the fifth row; its induced hyperplane class is twice the primitive class. The theorem concerns underlying smooth deformation families, and does not identify distinct polarized presentations.

## Deformation and constant elimination

Put $b_i=a_i+t/2$. These numbers are simultaneously integers or simultaneously half-integers, and entry degrees are $b_i+b_j$.

At a point of rank less than $k$, all first derivatives of the defining minors vanish in the symmetric case. The same holds for the defining Pfaffians at an alternating matrix of rank at most $k-2$. Smoothness and positive codimension therefore imply that the matrix has constant rank exactly $k$ along $X$.

Near such a point, an invertible principal block and the Schur complement give independent symmetric or alternating normal coordinates. Expected codimension and smoothness make their pullbacks transverse. Consequently the universal rank-locus family over the full affine coefficient space is smooth over a Zariski neighborhood of the given coefficient point: the failure of transversality and the lower-rank incidence are closed after projection from the projective ambient space. Shrinking that neighborhood also retains a nonempty three-dimensional fiber. Thus the given $X$ may be deformed to a matrix whose degree-zero entries are general. This does not assume that its original constant entries were nonzero. Triviality of the canonical bundle persists here: its first Chern class stays zero and $h^{3,0}=1$ stays constant; a nonzero canonical section with numerically trivial zero divisor cannot vanish on a projective fiber.

An invertible constant block can be eliminated globally by a graded congruence operation. If the block is $C$ and the remaining blocks are $B,D$, the remaining matrix is the Schur complement $D-B^{\mathsf t}C^{-1}B$, with the appropriate alternating sign convention. The inverse of $C$ is constant. Every corrected entry has its original homogeneous degree, so this is a polynomial operation and gives an isomorphic rank-locus scheme. Both the matrix size and the rank threshold decrease by the rank of $C$; the corank stays fixed.

In the symmetric case (1) includes the diagonal and forces every $b_i\ge0$. Degree-zero entries form exactly the symmetric block on the indices $b_i=0$. A general such block is invertible, so eliminate all its indices. Every remaining allowed entry degree is strictly positive.

In the alternating case (1) allows at most one negative $b_i$. If all $b_i\ge0$, a general alternating block on the zero-weight indices has the largest possible even rank. Eliminate it, leaving at most one zero weight, so every remaining off-diagonal degree is positive. If $b_1<0$, then $b_j\ge-b_1>0$ for every $j>1$. Zero degrees occur only between index $1$ and indices with $b_j=-b_1$. If such an index exists, a general corresponding constant entry is nonzero. Eliminate that two-by-two alternating block. All remaining weights are positive. If no such index exists, all off-diagonal degrees were already positive.

The eliminated rank cannot exceed $k$: that would make the entire rank locus empty, contrary to the retained nonempty smooth fiber. We have reduced to either a positive-degree matrix with positive remaining rank, or remaining rank zero.

This reduction uses nonnegativity for the whole format. It does not apply to a sparse presentation in which negative allowed degrees force certain entries to be zero.

## Rank zero

At remaining rank zero, the locus is cut out by all independent matrix entries. Their number is the expected codimension. On projective space, this is a regular sequence because the codimension is the number of equations and the coordinate ring is Cohen–Macaulay. Hence $X$ is a smooth ordinary complete intersection of positive degrees $d_1,\ldots,d_c$.

Adjunction gives

$$
\sum_i d_i=N+1=c+4,
\qquad \sum_i(d_i-1)=4.
$$

After removing the linear equations, the partitions of four give exactly the first five rows of the table. Lefschetz gives $h^{1,1}=1$. The total Chern formula gives

$$
e(X)=\left(\prod_i d_i\right)
\frac{N+1-\sum_i d_i^3}{3},
$$

which yields the stated $h^{2,1}=1-e(X)/2$. Their smooth parameter spaces are connected. No additional higher-codimension complete-intersection family survives the degree identity.

## Positive alternating rank

Write $s=m-k\ge2$ and $D=\sum_i b_i$. Expected codimension is $s(s-1)/2$, so $N=s(s-1)/2+3$.

Along $X$ let $K$ be the kernel of $A:E^*\to E(t)$ and $Q$ its rank-$k$ quotient. The induced alternating form gives $Q\simeq Q^*(t)$, hence $(\det Q)^2\simeq\mathcal O_X(kt)$. The Schur-complement normal bundle is

$$
N_{X/\mathbf P^N}\simeq\bigwedge^2K^*(t).
$$

Since $\det(\bigwedge^2K^*)=(\det K^*)^{s-1}$, squaring adjunction and using ampleness of $H=\mathcal O_X(1)$ gives

$$
\boxed{(s-1)(2D-s)=8.}
\tag{3}
$$

Every off-diagonal sum is at least one. Summing over pairs gives $D\ge m/2$, even though an individual $b_i$ could be negative. Hence

$$
k(s-1)\le8,\qquad s-1\mid8.
\tag{4}
$$

The positive integer $k$ is even. Thus only $s=2,3,5$ remain; $s=9$ would force $k\le1$.

For $s=2$, (3) gives $D=5$ and $N=4$. The rank condition is the full Pfaffian of an even matrix. Every term has degree $D=5$, so any smooth member is a quintic. A separate enumeration of its several possible matrix sizes is unnecessary.

For $s=3$, (3) gives $D=7/2$, and (4) gives $k=2$ or $4$, hence $m=5$ or $7$. After ordering $b_1\le\cdots\le b_m$, the inequalities $b_j\ge1-b_1$ for $j>1$ give

$$
b_1\ge\frac{m-1-D}{m-2}.
$$

For $m=5$ or $7$ this is positive. The odd number of weights and their sum $7/2$ force the half-integer parity, and therefore every $b_i\ge1/2$. The only multisets are

$$
(3/2,1/2,1/2,1/2,1/2),\qquad (1/2)^7.
$$

They give the classical degree-thirteen and degree-fourteen Pfaffian formats. Their Hodge pairs and numerical identification are given in [Kanazawa, Definition 2.4](https://arxiv.org/pdf/1006.0223#page=5) and [Rødland, Proposition 2](https://arxiv.org/pdf/math/9801092#page=2). These are the ordinary-projective rows already used in [the Pfaffian surface-extension note](pfaffian-extension.md); no Picard-rank assumption is needed here.

For $s=5$, (3) gives $D=7/2$, and (4) forces $k=2,m=7$. The same minimum-weight argument leaves $(b_i)=(1/2)^7$. All entries are linear. Their common zero would be a rank-zero point with full ambient tangent space, so smoothness excludes it. The linear entries therefore embed $\mathbf P^{13}$ into $\mathbf P(\bigwedge^2\mathbf C^7)=\mathbf P^{20}$. Rank two is the Plücker Grassmannian, and $X$ is its codimension-seven linear section.

For completeness its Hodge numbers can be computed without a mirror claim. If $x,y$ are the Chern roots of the dual tautological rank-two bundle and $h=x+y$, then

$$
c(TX)=\frac{(1+x)^7(1+y)^7}{(1-(x-y)^2)(1+h)^7},
\qquad c_3(X)=-7xyh.
$$

Integration on $\operatorname{Gr}(2,7)$ is coefficient extraction $\int f=[x^6y^5](x-y)f$. Thus

$$
H^3=\binom{10}{5}-\binom{10}{4}=42,
\qquad e(X)=-7\left(\binom84-\binom83\right)=-98.
$$

Lefschetz gives $h^{1,1}=1$, hence $h^{2,1}=50$. Adjunction and Kodaira vanishing give the strict Calabi–Yau cohomology. The same Chern formula gives $c_2H=84$.

For the two Pfaffian formats the Buchsbaum–Eisenbud complex gives a constant Hilbert polynomial on the expected-codimension locus. For the Grassmannian format, the incidence description does the same. Their nonempty smooth loci in their affine coefficient spaces are open and irreducible. Hence the conclusions cover special smooth matrices as well as general ones.

## Positive symmetric rank

The positive-degree symmetric calculation is already complete in [symmetric-determinantal-primitive.md](symmetric-determinantal-primitive.md), including the branch before primitivity is imposed. Its corresponding adjunction equation is

$$
(s+1)(2D-s)=8.
$$

The two corank-one formats give necessarily singular quintic symmetroids. The remaining smooth formats are the linear $5\times5$ rank-at-most-two Reye family with Hodge pair $(1,26)$, and the linear $8\times8$ rank-one locus, which is the second Veronese embedding of four quadrics with Hodge pair $(1,65)$.

The present theorem does not impose primitive $H$, so it retains that Veronese case. Its underlying variety is already in the complete-intersection list. The constant-block deformation above extends this positive-format result to every symmetric format satisfying (1).

## Scope

The result gives an absolute Hodge bound for arbitrary-size split symmetric and alternating rank loci with nonnegative allowed degrees in ordinary projective space. In particular, increasing the number of constant rows cannot create an unbounded-Hodge sequence: a nearby smooth matrix cancels those rows.

Negative allowed degrees, nonsplit presenting bundles, weighted projective ambient spaces, additional equations imposed on a rank locus, and unexpected codimension remain outside this theorem. Constant elimination is a deformation argument; it need not transform the original special matrix itself into a positive one. The original universal Calabi–Yau Hodge-bound proposition remains unresolved.
