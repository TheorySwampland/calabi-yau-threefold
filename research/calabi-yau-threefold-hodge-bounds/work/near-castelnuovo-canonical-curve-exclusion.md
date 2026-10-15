# Near-Castelnuovo canonical curve exclusion

Date: 2026-10-16. Status: new geometric deduction, pending independent review. This note excludes three near-Castelnuovo cases. It does not bound the remaining branch, including $c_2(X)H=2H^3$.

## Result

Let $X$ be a smooth complex projective threefold with

\[
K_X\simeq\mathcal O_X,\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0,
\qquad \operatorname{Pic}(X)=\mathbf ZH,
\]

where $H$ is primitive and very ample. Set

\[
d=H^3,\qquad c=c_2(X)H,\qquad r=h^0(X,H)=\frac{2d+c}{12},\qquad a=r-4.
\]

Then

\[
\boxed{a>12\quad\Longrightarrow\quad d\notin\{3a+2,\,3a+3,\,3a+4\}.}
\tag{1}
\]

The accepted [canonical-surface Picard argument](canonical-surface-negative-tangent-bound.md) gives, for a very general smooth $S\in|H|$,

\[
K=K_S=H|_S,\qquad \operatorname{Pic}(S)=\mathbf ZK,\qquad q(S)=0,
\qquad K^2=d,\qquad p_g(S)=a+3.
\]

A general $C\in|K|$ is a smooth curve embedded by $L=K|_C$ in $\mathbf P^{a+1}$, with

\[
\deg L=d,\qquad g(C)=d+1,\qquad h^0(C,L)=a+2,\qquad 2L=K_C.
\tag{2}
\]

The proof below only needs the resulting curve data and $\operatorname{Pic}(S)=\mathbf ZK$.

In the branch $c\ge2d$, Castelnuovo's canonical-surface inequality and Riemann–Roch give $d=3a+t$ with $2\le t\le12$. Thus (1) reduces this to $5\le t\le12$ when $a>12$, equivalently

\[
0\le c-2d\le28.
\tag{3}
\]

When $a\le12$, the same branch already has $d\le3r\le48$. Neither alternative supplies a global degree bound.

## Primitive Picard gonality bound

Every basepoint-free pencil $A$ of degree $k>0$ on a smooth $C\in|K|$ satisfies

\[
\boxed{d\le4k.}
\tag{4}
\]

Indeed, choose its generating two-dimensional space $V$ and define the rank-two Lazarsfeld–Mukai bundle by

\[
0\longrightarrow E^\vee\longrightarrow V\otimes\mathcal O_S
\longrightarrow i_*A\longrightarrow0.
\]

Then $c_1(E)=K$, $c_2(E)=k$, and the two sections of $E$ obtained by dualizing generate $E$ away from $C$. If $E$ were unstable with respect to $K$, its saturated destabilizing line bundle would be $\mathcal O_S(mK)$ with $m\ge1$, and its quotient would have the form

\[
Q=I_Z((1-m)K).
\]

The two displayed sections induce a nonzero global section of $Q$, because they generate it at the generic point of $S$. Ampleness excludes $m>1$. For $m=1$, the existence of a nonzero section of $I_Z$ forces $Z=\varnothing$, since global functions on $S$ are constant. The Chern-class formula would then give $c_2(E)=0$, contradicting $k>0$. Hence $E$ is slope stable. The rank-two Bogomolov–Gieseker inequality gives $4k-d\ge0$.

Consequently a ruling that produces a pencil of bounded degree on $C$ gives an actual degree bound, without lifting the ruling to $S$.

## Surface supplied by the curve theorem

[Lee–Park, *Genus bound of curves on surfaces of almost minimal degree*, Theorem 1.6(2)(a)](https://www.sciencedirect.com/science/article/abs/pii/S0022404925000301), states that an integral nondegenerate curve of degree $d$ and arithmetic genus $g$ in $\mathbf P^n$, with $n\ge8$ and $d\ge2n+3$, lies on a surface of minimal degree or on a del Pezzo surface if

\[
g>\pi_0(d,n+1)+1.
\tag{5}
\]

Here their del Pezzo terminology means a degree-$n$ arithmetically Cohen–Macaulay surface; normality is not assumed. The theorem statement was retrieved from the publisher's indexed primary text. The article is *Journal of Pure and Applied Algebra* **229** (2025), 107891.

For $n=a+1$, $a>12$, and $d=3a+t$, the values are

| $t$ | $g=d+1$ | $\pi_0(d,a+2)$ | $g-\pi_0(d,a+2)$ |
| --- | --- | --- | --- |
| $2$ | $3a+3$ | $3a-1$ | $4$ |
| $3$ | $3a+4$ | $3a+1$ | $3$ |
| $4$ | $3a+5$ | $3a+3$ | $2$ |

Thus (5) applies in all three cases. The containing surface $T$ has degree $a$ or $a+1$.

## Projected surface alternative

The degree-$n$ surface classification is stated in [Coskun, *The Enumerative Geometry of Del Pezzo Surfaces via Degenerations*, Theorem 2.5, p. 6](https://homepages.math.uic.edu/~coskun/revdelp.pdf#page=6). For $n>9$, the alternatives remaining are a projection of a rational normal surface scroll of degree $n$ in $\mathbf P^{n+1}$, or a cone over an elliptic normal curve of degree $n$.

The projected-scroll alternative cannot contain our smooth $C$. To include nonnormal ACM surfaces carefully, use [Brodmann–Park, *On varieties of almost minimal degree I: Secant loci of rational normal scrolls*, Proposition 3.2, Corollary 3.4, and Remark 6.1(B)](https://www.math.uzh.ch/d.php/publication/551). Their description supplies a finite birational normalization

\[
\nu:\widetilde T\longrightarrow T,
\qquad \widetilde T\subset\mathbf P^{n+1}
\]

from a minimal-degree surface. For a nonnormal ACM surface, the nonnormal locus is a line. In particular, the nondegenerate curve $C$ is not contained in it. The strict inverse image $\widetilde C$ is therefore finite and birational over $C$. As $C$ is smooth and hence normal, this finite birational morphism is an isomorphism.

The degree of $\widetilde C$ in $\mathbf P^{n+1}$ remains $d$. It is nondegenerate: otherwise a hyperplane section of $\widetilde T$, of degree $n$, would contain the curve of degree $d>n$. Castelnuovo's bound in $\mathbf P^{n+1}$ would give $g\le\pi_0(d,n+1)$, contrary to the table above. Therefore the degree-$a+1$ case reduces to an elliptic cone.

## Rational scroll calculation

A minimal-degree surface in $\mathbf P^{a+1}$ is a rational normal scroll when $a>12$; the Veronese alternative has degree four. Allow a cone and work on its ruled resolution. Let $A$ be the pullback of the hyperplane class and $F$ a ruling fiber. Then

\[
A^2=a,\qquad A\cdot F=1,\qquad F^2=0,
\qquad K_{\widetilde T}=-2A+(a-2)F.
\]

The strict transform of $C$ maps isomorphically to $C$: the map is proper and birational, with finite fibers on this curve, and its target is smooth. Write its numerical class as $mA+bF$. The induced map $C\to\mathbf P^1$ has degree $m>0$. Adjunction and $d=am+b$ give

\[
g=\frac{(m-1)(2d-am-2)}2.
\]

Substituting $d=3a+t$ and $g=d+1$ yields

\[
a(m-3)(m-4)=2(t-1)m-4t.
\tag{6}
\]

For $t=2$, equation (6) factors as $(m-4)(a(m-3)-2)=0$, so $m=4$ when $a>12$. Equation (4) gives $d\le16$, contradicting $d=3a+2\ge41$.

For $t=3$, it factors as $(m-3)(a(m-4)-4)=0$, so $m=3$. Equation (4) gives $d\le12$, again impossible.

For $t=4$, the equation becomes $a(m-3)(m-4)=6m-16$. There is no solution with $1\le m\le4$. For $m\ge5$, it forces

\[
a=\frac{6m-16}{(m-3)(m-4)}\le7,
\]

also impossible.

## Elliptic cone calculation

Put $n=a+1$. The ruled resolution of an elliptic cone of degree $n$ has

\[
A^2=n,\qquad A\cdot F=1,\qquad K_{\widetilde T}\equiv-2A+nF.
\]

Again the strict transform of $C$ is isomorphic to $C$. Write it numerically as $mA+bF$. The ruling maps $C$ onto the elliptic base with degree $m>0$, and

\[
g=1+\frac{(m-1)(2d-nm)}2.
\]

As $d=3n+(t-3)$, substitution gives

\[
n(m-3)(m-4)=2(t-3)(m-2).
\tag{7}
\]

For $t=2$, equation (7) has no positive integral solution when $n\ge14$: for $m=1$ it would give $6n=2$, for $m=2$ it gives $2n=0$, for $m=3,4$ the right side is nonzero, and for $m\ge5$ the two sides have opposite signs.

For $t=3$, it gives $m=3$ or $m=4$. Compose $C\to B$ with a degree-two map from the elliptic base $B$ to $\mathbf P^1$. This produces a pencil of degree at most eight. Equation (4) gives $d\le32$, whereas $d=3a+3\ge42$.

For $t=4$, there is no solution for $m\le4$, and $m\ge5$ would imply

\[
n=\frac{2(m-2)}{(m-3)(m-4)}\le3,
\]

contrary to $n\ge14$. This finishes the proof of (1).

## Remaining theorem gap

[Petrakiev, *A step in Castelnuovo theory via Gröbner bases*, Theorems 2.7 and 2.16](https://arxiv.org/pdf/math/0604517), contains the precise low-index Eisenbud–Harris results and additional cases. Its theorem gives a surface of degree at most $a+3$ for $t=5$. This note does not pursue that separate case.

For general $2\le t\le12$ and $a>12$, direct substitution in the Eisenbud–Harris function gives

\[
\lambda_{t-1}=2,\qquad \epsilon_{t-1}=a-t+1,\qquad \mu_{t-1}=0,
\qquad \pi_{t-1}(3a+t,a+1)=3a+t-1=g-2.
\]

The conjectural Eisenbud–Harris statement at $\alpha=t-1$ would therefore place $C$ on a surface of degree at most $a+t-2$. Its degree hypothesis $d\ge2(a+1)+2(t-1)-1$ holds because $a\ge t-1$.

The boundary $c=2d$ is exactly $t=12$. It consequently asks for the case $\alpha=11$, with a containing surface of degree at most $a+10$. The searches found no applicable theorem for this case. The general symmetric-position assertion is still stated as a conjecture in [Han–Kwak–Lee, arXiv:2512.14454v2, Conjecture 1.4](https://arxiv.org/html/2512.14454v2); their general Theorem D requires an exponential degree threshold, which does not cover $d=3a+12$ as $a$ grows. Even after obtaining such a surface, one must justify a bounded-gonality consequence before applying (4).

One tempting shortcut is not available: [Reid, *Quadrics through a canonical surface*, §1.6](https://mreid.warwick.ac.uk/Reprint/quads.pdf#page=7), labels the inequality $K^2\ge4p_g+q-12$ for surfaces generically cut out by quadrics as a consequence of Conjecture 1.5. It is conditional in that source, not an unconditional theorem. No claim of boundedness for the full $c\ge2d$ branch is made here.
