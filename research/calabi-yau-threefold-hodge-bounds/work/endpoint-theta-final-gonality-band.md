# Endpoint theta final gonality band

Date: 2026-10-25. Status: a new reduction of the established nonfibred minimum-selector theta endpoint, pending separate mathematical review. Higher Castelnuovo theory closes every fixed-divisor or pencil-defect branch and all but three gonality values in the remaining branch. The closure applies to the entire theta family of a chosen pencil. The final rank-eight band remains open.

## Result

Use the established endpoint notation

$$
K_C=2A,\qquad \deg A=3b+6,\qquad
g(C)=3b+7,\qquad h^0(A)=b+2,\qquad b\ge242.
$$

For any gonality pencil $E$, set

$$
k=\deg E,\quad F=\operatorname{Fix}|A-E|,\quad f=\deg F,\quad
M=A-E-F,\quad n=h^0(M),\quad
\varepsilon=2n+k-2b-4.
\tag{1}
$$

The source is the accepted nonfibred minimum-selector threefold, so the [rank-eight ruling-charge inequality](endpoint-theta-rank-eight-charge.md#result) is available.

**Theorem.** For every choice of $E$, either its entire lifted theta family has rank at most six, and the accepted [full-family Hodge closure](endpoint-theta-rank-six-closure.md#result) applies, or

$$
\boxed{F=0,\qquad \varepsilon=0,\qquad
k\in\{b+2,b+3,b+4\},\qquad k\text{ even}.}
\tag{2}
$$

Thus the only remaining rank-eight possibilities have a basepoint-free residual series and no pencil-trick defect. The parity condition leaves $k=b+2,b+4$ when $b$ is even, and $k=b+3$ when $b$ is odd.

In this band the Artinian middle dimension is respectively

$$
s=b+6-k\in\{4,3,2\}.
\tag{3}
$$

This is a branch reduction, not a proof that the band exists or that its actual two normal classes are dependent.

## Geometric input

The [almost-minimal residual bound](endpoint-theta-almost-minimal-residual-bound.md) gives $f+\varepsilon=2\Rightarrow k\le6$. Its [extra-net consequence](endpoint-theta-extra-net-double-cover-exclusion.md) proves $h^0(E+F)=2$ for every gonality pencil. Consequently the [Artinian multiplication theorem](endpoint-theta-artinian-multiplication-obstruction.md) gives

$$
f+\varepsilon\le2,\qquad k+f\le b+4.
\tag{4}
$$

We also use the following consequence of the [low-sectional-genus ruling theorem](endpoint-theta-low-sectional-genus-ruling.md). Let an integral nondegenerate curve $B\subset\mathbf P^r$, with $r\ge119$ and degree $D\le4r+6$, lie on an integral nondegenerate surface of degree at most $r+1$. Then

$$
\operatorname{gon}(\widetilde B)\le16.
\tag{5}
$$

The companion proof permits singular and nonnormal surfaces. A general hyperplane section has arithmetic genus at most two. The curve lifts birationally to a resolution, because every curve component of the surface's singular locus has degree at most two. On the resolved surface, adjunction and a surface Mori contraction give a ruled model with hyperplane degree one on each fibre, over a base of genus at most two. If the strict curve has ruling degree $u\ge2$, its arithmetic adjunction formula and Riemann–Hurwitz give $u\le2D/\deg S\le8$. Composing with a pencil on the base proves (5). The note records the full argument rather than assuming that the containing surface is normal or smoothly embedded.

The numerical higher-Castelnuovo function used below is

$$
q_\alpha=\left\lfloor\frac{D-1}{r-1+\alpha}\right\rfloor,\quad
t_\alpha=D-1-q_\alpha(r-1+\alpha),
$$

$$
\pi_\alpha(D,r)=
\binom{q_\alpha}{2}(r-1+\alpha)+q_\alpha(t_\alpha+\alpha)
+\max\left\{0,\left\lfloor
\frac{\alpha-r+2+t_\alpha}{2}\right\rfloor\right\}.
\tag{6}
$$

For $\alpha=2$, genus greater than $\pi_2$ and $D\ge2r+3$ give a surface of degree at most $r$. For $\alpha=3$, genus greater than $\pi_3$ and $2r+5\le D\le4r+6$ give a surface of degree at most $r+1$. These are [Petrakiev, *A step in Castelnuovo theory via Gröbner bases*, Theorem 2.16(a)–(b), with formula (9)](https://arxiv.org/pdf/math/0604517#page=7).

## The boundary with one unit of defect

Assume $f+\varepsilon=1$ and put $z=k-\varepsilon$. The residual image is birational, with

$$
r=n-1=b+1-\frac z2,\qquad
D=\deg M=3b+5-z,\qquad z\le b+3.
\tag{7}
$$

The last inequality follows from $z=k+f-1$ and (4). All these ambient dimensions are at least $120$.

If $z\le3$, then $k=z+\varepsilon\le4$. Suppose $4\le z\le b$. For $\alpha=2$,

$$
q_2=3,\qquad t_2=\frac z2-2,\qquad
\pi_2(D,r)=3b+6<3b+7.
\tag{8}
$$

Here the final floor contribution in (6) is zero because $1-b+z\le1$. Since $D\ge2r+3$, the residual image lies on a surface of degree at most $r$. Its degree also satisfies $D\le4r+6$, so (5) gives $k\le16$.

The remaining range is $z=b+j$, $1\le j\le3$. It has

$$
D=4r+j+1,\qquad q_3=3,\qquad t_3=r+j-6,
$$

$$
\pi_3(D,r)=3b+3+
\left\lfloor\frac{j-1}{2}\right\rfloor
\le3b+4<3b+7.
\tag{9}
$$

Both degree hypotheses for the $\alpha=3$ theorem hold. It therefore gives a containing surface of degree at most $r+1$, and (5) again gives $k\le16$.

We have proved the sufficient bound

$$
f+\varepsilon=1\quad\Longrightarrow\quad k\le16.
\tag{10}
$$

The companion ruling note additionally refines this to $k\le6$ by returning to the almost-minimal range after this first bound. Only (10) is needed for the threefold consequence.

## The zero-defect range

Suppose $f=\varepsilon=0$. Then

$$
r=b+1-\frac k2,\qquad
D=3b+6-k,\qquad k\le b+4.
\tag{11}
$$

If $k\le7$, it is already bounded as required. For $8\le k\le b+1$, formula (6) with $\alpha=3$ gives

$$
q_3=3,\qquad t_3=\frac k2-4,\qquad
\pi_3(D,r)=3b+6<3b+7.
\tag{12}
$$

Indeed the last floor contribution is $\max\{0,\lfloor(k-b)/2\rfloor\}=0$. The degree satisfies $2r+5\le D\le4r+6$, so (5) applies once more. Hence

$$
f=\varepsilon=0,\quad k\le b+1
\quad\Longrightarrow\quad k\le16.
\tag{13}
$$

The only numerical alternatives not reached by these arguments are the three values in (2).

## Why the entire theta family closes

The preceding curve arguments show that every pencil outside (2) has $k\le16$: use the almost-minimal theorem for $f+\varepsilon=2$, (10) for $f+\varepsilon=1$, and (13) for $f=\varepsilon=0$.

Suppose any lifted theta relation for such a pencil had rank eight. The accepted ruling-charge theorem, which applies to every actual rank-eight member and retains its full finite-base multiplicity, would give

$$
3b+6\le(k+1)^2\le17^2=289.
\tag{14}
$$

This contradicts $3b+6\ge732$.

Fix any nonzero first theta parameter. Its star has generic rank either six or eight by the accepted rank-six-or-eight dichotomy. Rank eight has just been excluded for every member, so the maximum is at most six. Since the first parameter was arbitrary, all theta pairs have rank at most six. Therefore the exact hypothesis of the accepted full-family closure holds. No conclusion is being inferred from a single isolated rank-six relation.

This proves the theorem.

## The remaining actual normal problem

In the remaining band, $P=E$, $M=A-E$, and the [normal-Gaussian factorization](endpoint-theta-normal-gaussian-factorization.md) has no fixed-divisor modification. The [moving-gonality annihilator](endpoint-theta-moving-gonality-annihilator.md), for its explicitly chosen general relative pencil, places the two actual normal classes in the dual of

$$
Q_{\mathrm{mov}}=
\frac{H^0(A+2M)}
{\operatorname{im}\bigl(H^0(M)\otimes H^0(A+M)\bigr)
+\operatorname{im}\bigl(H^0(A)\otimes H^0(2M)\bigr)}.
\tag{15}
$$

The relevant Artinian module has Hilbert vector $(2,b-2,s,b-2,2)$ with $s=4,3,2$. At $s=2$, the previously proved multiplication cokernel remains large, of dimension $b-n$; the branch reduction does not invalidate that calculation. The target is dependence of the two classes distinguished by the global threefold inside this quotient.

The current proof supplies neither that dependence nor an absolute upper bound for $b$ in (2). It does close all other endpoint alternatives by the established full theta-family mechanism.

## Subsequent closure

The [Petri quadratic-quotient theorem](endpoint-theta-petri-quadratic-closure.md) now excludes every band in (2): actual quadratic normal generation of $A$ forces $h^0(2E)\le9$, while the residual quadratic Hilbert function forces $h^0(2E)\ge119$. The independent [quadratic-hull argument](endpoint-theta-quadratic-hull-closure.md) reaches the same exclusion through the doubled gonality series and a containing surface. Consequently the alternative in the theorem is always the full rank-at-most-six theta family, and the established Hodge closure applies to this endpoint. This does not assert a rank bound for arbitrary formal normal-class pairs.

