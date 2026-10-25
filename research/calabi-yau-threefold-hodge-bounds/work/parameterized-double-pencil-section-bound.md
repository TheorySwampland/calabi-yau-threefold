# Parameterized double-pencil section bound

Date: 2026-10-25. Status: a new parameterized curve theorem, pending separate mathematical review. The bounded-defect double-pencil argument extends to every integer defect at least two with a linear gonality threshold. The exact sufficient threshold is $\max\{10a,24\}$; in particular, $10a$ suffices whenever $a\ge3$. The proof retains the actual doubled-pencil map and allows its possible degree-five composite case.

## Curve theorem

**Theorem.** Let $C$ be a smooth connected complex projective curve of gonality $k$, and let $E$ be a gonality pencil. Let $a\ge2$ be an integer, and put $p=k\bmod2\in\{0,1\}$. Assume

$$
k\ge\max\{10a,24\},\qquad
g(C)>3k+10a+5p-6.
\tag{1}
$$

Then

$$
\boxed{h^0(C,2E)\le\left\lfloor\frac k2\right\rfloor-a.}
\tag{2}
$$

Thus $k\ge10a+4$ is a sufficient single linear threshold for every $a\ge2$, while $k\ge10a$ is sufficient for every $a\ge3$. No fixed upper bound on $a$ is imposed.

This extends [the bounded-defect theorem](bounded-defect-double-pencil-section-bound.md), which treated $2\le a\le8$ using the fixed threshold $k\ge254$. No residual-series birationality, quadratic normality or Calabi–Yau realization is assumed here.

## Surface estimate at the smaller ambient threshold

**Lemma.** Let $S\subset\mathbf P^R$ be an integral nondegenerate complex projective surface and $T\subset S$ an integral nondegenerate curve. If

$$
R\ge10,\qquad s=\deg S\le R,\qquad
D=\deg T\le5R+2,
\tag{3}
$$

then

$$
\boxed{\operatorname{gon}(\widetilde T)\le20.}
\tag{4}
$$

Use the actual resolution and adjunction argument of [the low-sectional-genus ruling theorem](endpoint-theta-low-sectional-genus-ruling.md#surface-theorem). Its numerical starting point is

$$
s\in\{R-1,R\},\qquad
p_a(\Gamma)\le s-R+1\le1
\tag{5}
$$

for a general hyperplane section $\Gamma$ of $S$. The reduced one-dimensional singular locus of $S$ has degree at most one: a general hyperplane avoids the finite non-Cohen–Macaulay locus, and every intersection with a singular curve contributes at least one to the normalization defect of $\Gamma$. Since a nondegenerate curve in $\mathbf P^R$ has degree at least $R$, the curve $T$ is not contained in that locus. It therefore lifts birationally to a resolution.

On the resolution let $L$ be the pullback of the hyperplane bundle, and contract all $L$-null $(-1)$-curves. Global generation, nefness and bigness descend; $L^2=s$, and the sectional genus $q=g(X,L)$ satisfies $q\le s-R+1$. As in the cited proof, $K_XL<0$ implies $p_g(X)=0$ and $K_X^2\le9$.

The smaller threshold in (3) works because the degree and genus bounds in (5) are coupled:

$$
\begin{array}{c|c|c}
s&q&(K_X+L)^2=K_X^2+4q-4-s\\ \hline
R-1&0&\le6-R<0\\
R&\le1&\le9-R<0.
\end{array}
\tag{6}
$$

The accepted extremal-ray argument therefore gives a $\mathbf P^1$-bundle over a smooth curve $B$ of genus at most one, with $L$ of fibre degree one. A birational extremal contraction would require another $L$-null $(-1)$-curve. A contraction to a point would force $X=\mathbf P^2$ with $L=\mathcal O(1)$ or $\mathcal O(2)$, contrary to $s\ge9$. Thus no low-degree exception remains.

The strict image $T_0$ has normalization $\widetilde T$ and $L$-degree $D$. Let $u$ be its degree over $B$. Nondegeneracy excludes $u=0$; if $u=1$, its normalization is $B$ and already has gonality at most two. For $u\ge2$, adjunction and Riemann–Hurwitz give

$$
(u-1)(2D-us)
=2p_a(T_0)-2-u(2g(B)-2)\ge0.
\tag{7}
$$

Consequently

$$
u\le\left\lfloor\frac{2D}{s}\right\rfloor
\le\left\lfloor10+\frac{14}{R-1}\right\rfloor\le11.
\tag{8}
$$

If $s=R-1$, the base $B$ is rational by (5), so its ruling already gives gonality at most eleven. If $s=R$, use the sharper estimate

$$
u\le\left\lfloor\frac{2D}{R}\right\rfloor
\le\left\lfloor10+\frac4R\right\rfloor=10.
$$

Composing with a pencil of degree at most two on $B$ gives gonality at most twenty. This proves (4). The argument covers nonnormal surfaces and does not require linear normality.

## Birationality of the doubled pencil

Suppose that (2) fails. Put

$$
R=\left\lfloor\frac k2\right\rfloor-a,
\qquad c=4a+2p,
\qquad k=2R+\frac c2.
\tag{9}
$$

Then $h^0(2E)\ge R+1$. The threshold (1) gives

$$
R\ge10,\qquad c\le R+2.
\tag{10}
$$

Indeed, for $a\ge3$ one has $R\ge4a\ge12$; for $a=2$, the condition $k\ge24$ gives $R\ge10$. For even $k$, the inequality $k\ge10a$ gives $R\ge4a=c$, while for odd $k$ it gives $R\ge4a=c-2$.

The basepoint-free complete series $|2E|$ maps $C$ finitely to its image. Let $B$ be the normalization of that image and $\delta=\deg(C\to B)$. A general projection to $\mathbf P^R$ preserves the image degree and its normalization. The projected image has degree

$$
e=\frac{2k}{\delta}=\frac{4R+c}{\delta}.
\tag{11}
$$

Nondegeneracy gives $e\ge R$, so (10) implies $\delta\le5$. For every smooth curve $B$, Brill–Noether existence supplies

$$
\operatorname{gon}(B)\le
\left\lfloor\frac{g(B)+3}{2}\right\rfloor.
\tag{12}
$$

We exclude each composite case using ordinary Castelnuovo bounds for the projected image, which also bound $g(B)$.

* If $\delta=2$, then $e=2R+c/2$. The Castelnuovo quotient is two and the remainder is $c/2+1$, so $g(B)\le R+c+1$. Pullback of a pencil gives

    $$
    k\le2\operatorname{gon}(B)\le R+c+4<2R+c/2=k.
    \tag{13}
    $$

    For $a\ge3$, the strict inequality follows from $R\ge4a>2a+p+4=c/2+4$. For $a=2$, it follows from $R\ge10>8+p$. These same bounds justify the claimed Castelnuovo quotient.

* If $\delta=3$, then $R\le e\le(5R+2)/3\le2R-2$, so the quotient is one and $g(B)\le e-R=(R+c)/3$. Thus

    $$
    k\le3\operatorname{gon}(B)
    \le\frac{R+c+9}{2}<2R+c/2=k,
    \tag{14}
    $$

    since $R\ge10$.

* If $\delta=4$, integrality requires $p=0$. Then $e=R+a$, and the quotient-one bound gives $g(B)\le a$. Hence

    $$
    k\le4\operatorname{gon}(B)\le2a+6<2R+2a=k.
    \tag{15}
    $$

* If $\delta=5$, nondegeneracy requires $c\ge R$. Since $c-R\in\{0,1,2\}$ and $4R+c=5R+(c-R)$ is divisible by five, one must have $c=R$. Then $e=R$, so $B$ is rational and $k\le5$, again impossible.

Therefore $\delta=1$. The projected doubled-pencil image is an integral nondegenerate curve

$$
C'\subset\mathbf P^R,\qquad
\deg C'=4R+c,\qquad\widetilde C'=C.
\tag{16}
$$

## The second higher-Castelnuovo bound

Because $a\ge2$, one has $c\ge8$. Together with (10), this gives the exact quotient, remainder and correction term in the second higher-Castelnuovo formula:

$$
\lambda_2=\left\lfloor\frac{4R+c-1}{R+1}\right\rfloor=4,
\qquad t_2=c-5,
\qquad
\mu_2=\max\left\{0,\left\lfloor\frac{c-R-1}{2}\right\rfloor\right\}=0.
\tag{17}
$$

Thus [Petrakiev, *A step in Castelnuovo theory via Gröbner bases*, formula (9)](https://arxiv.org/pdf/math/0604517#page=7) gives

$$
\begin{aligned}
\pi_2(4R+c,R)
&=6(R+1)+4(c-3)\\
&=6R+4c-6\\
&=3k+10a+5p-6.
\end{aligned}
\tag{18}
$$

The genus hypothesis gives $p_a(C')\ge g(C)>\pi_2(4R+c,R)$. The dimension and degree hypotheses of [Petrakiev, Theorem 2.16(a)](https://arxiv.org/pdf/math/0604517#page=7) hold: $R\ge10\ge8$ and $4R+c\ge2R+3$. That theorem has no upper degree restriction. It places $C'$ on an integral nondegenerate surface of degree at most $R$.

Now $\deg C'=4R+c\le5R+2$, so the surface lemma gives

$$
k=\operatorname{gon}(C)\le20,
$$

contrary to $k\ge24$. This proves the theorem.

## Endpoint and application scope

The restriction $a\ge2$ avoids a genuine numerical endpoint in the use of Theorem 2.16(a). For $a=1$ and even $k$, one has $c=4$ and

$$
\lambda_2=3,\qquad t_2=R,\qquad\mu_2=2,
\qquad\pi_2(4R+4,R)=3k+5.
\tag{19}
$$

The corresponding proposed genus hypothesis $g>3k+4$ permits equality with this higher-Castelnuovo bound. Increasing $k$ does not remove that equality case. No assertion for that endpoint is needed or made here; it can be handled separately with stronger genus input or the third higher-Castelnuovo theorem.

For the intended source application the chosen shift is at least twenty-one, so the simple condition $k\ge10a$ applies. Establishing the genus inequality, choosing the shift from a source defect budget, and transferring the resulting gonality bound to source volume are separate steps. This note supplies the parameterized actual-curve theorem with no further source assumption.
