# Bounded-defect double-pencil section bound

Date: 2026-10-25. Status: new abstract curve lemma and surface estimate, pending separate mathematical review. The second higher-Castelnuovo theorem has no upper degree restriction. Applying it to a further projection of the doubled gonality pencil lowers its section bound by any of the bounded defects needed here. This avoids invoking an unproved higher symmetric-position theorem.

## Curve theorem

**Theorem.** Let $C$ be a smooth connected complex projective curve of gonality $k\ge254$, and let $E$ be a gonality pencil. Fix an integer $a$ with $2\le a\le8$, and write $p\in\{0,1\}$ for the parity of $k$. If

$$
g(C)>3k+10a+5p-6,
\tag{1}
$$

then

$$
\boxed{h^0(C,2E)\le\left\lfloor\frac k2\right\rfloor-a.}
\tag{2}
$$

In particular, if $g(C)=3b+7+a$, the sufficient numerical condition

$$
b-k\ge3a-2
\tag{3}
$$

implies (1). The uniform condition $b-k\ge22$ works simultaneously for every $2\le a\le8$.

This theorem is about an actual pencil on a smooth curve. It does not assume that the curve arises from a Calabi–Yau threefold, that a residual series is birational, or that a theta characteristic is quadratically normal.

## A surface with a larger curve-degree offset

We first record the surface estimate needed in the proof. Suppose $S\subset\mathbf P^R$ is an integral nondegenerate complex projective surface and $T\subset S$ an integral nondegenerate curve, with

$$
R\ge119,\qquad d=\deg S\le R,\qquad
D=\deg T\le4R+34.
\tag{4}
$$

Then

$$
\boxed{\operatorname{gon}(\widetilde T)\le16.}
\tag{5}
$$

This is the [low-sectional-genus ruling argument](endpoint-theta-low-sectional-genus-ruling.md#surface-theorem) with a larger allowed curve-degree offset. The actual inequalities establishing the extension are as follows.

Nondegeneracy gives $R-1\le d\le R$. A general hyperplane section $\Gamma$ is an integral nondegenerate curve in $\mathbf P^{R-1}$, and Castelnuovo's bound gives

$$
p_a(\Gamma)\le d-R+1\le1.
\tag{6}
$$

The reduced one-dimensional part of $\operatorname{Sing}(S)$ has degree at most one: choose the hyperplane to avoid the finite non-Cohen–Macaulay locus; every intersection with a singular curve is singular on $\Gamma$ and contributes at least one to its total normalization defect. Therefore the nondegenerate curve $T$ cannot lie in $\operatorname{Sing}(S)$ and lifts birationally to a resolution $X\to S$.

For $L=\pi^*\mathcal O_S(1)$, one has $L^2=d\ge118$ and sectional genus at most one. Contracting all $L$-null $(-1)$-curves preserves the globally generated nef-big line bundle and the morphism to $S$. Since $K_XL<0$, $p_g(X)=0$ and Noether's formula gives $K_X^2\le9$. On the resulting smooth pair,

$$
(K_X+L)^2=K_X^2+4g(X,L)-4-d\le9-d<0.
\tag{7}
$$

The surface cone theorem then gives a $\mathbf P^1$-bundle over a smooth curve $B$ with $g(B)=g(X,L)\le1$ and $L$ of fibre degree one. Birational extremal contractions would require another $L$-null $(-1)$-curve; the contraction to a point would force degree at most four. This is precisely the adjunction step proved in the previous ruling note, with the primary formulation in [Beltrametti–Knutsen–Lanteri–Novelli, *Geometry of rays-positive manifolds*, Proposition 1.2](https://arxiv.org/pdf/1108.0897#page=4).

The strict curve has the same normalization and $L$-degree $D$. Its degree $u$ over $B$ is positive. If $u=1$, its normalization has gonality at most two. If $u\ge2$, adjunction and Riemann–Hurwitz give

$$
(u-1)(2D-ud)
=2p_a(T_0)-2-u(2g(B)-2)\ge0.
\tag{8}
$$

Consequently

$$
u\le\left\lfloor\frac{2D}{d}\right\rfloor
\le\left\lfloor8+\frac{76}{R-1}\right\rfloor=8.
\tag{9}
$$

Composing with a pencil of degree at most two on $B$ proves (5). Thus the offset $34$ causes no increase in the gonality bound. No normality, linear normality or smoothness in codimension one of $S$ was assumed.

## The doubled pencil is birational in the contradictory range

Suppose, contrary to (2), that

$$
q:=h^0(2E)\ge\left\lfloor\frac k2\right\rfloor-a+1.
$$

Set

$$
R=\left\lfloor\frac k2\right\rfloor-a\ge119,
\qquad c=4a+2p\in[8,34].
\tag{10}
$$

The basepoint-free series $|2E|$ defines a morphism whose image is nondegenerate in a projective space of dimension at least $R$. Let $B$ be its normalized image and $\delta$ the degree of $C\to B$. A general projection of the image to $\mathbf P^R$ preserves degree and normalization. The resulting image has degree

$$
e=\frac{2k}{\delta}=\frac{4R+c}{\delta}.
$$

Since a nondegenerate curve in $\mathbf P^R$ has degree at least $R$ and $c<R$, one has $1\le\delta\le4$.

For any smooth curve of genus $\gamma$, Brill–Noether existence gives gonality at most $\lfloor(\gamma+3)/2\rfloor$. This is the pencil case of [Kleiman–Laksov, *Another proof of the existence of special divisors*, Acta Mathematica 132 (1974), 163–176](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6165-11511_2006_Article_BF02392112.pdf). Pulling a pencil back from $B$ therefore gives

$$
k\le\delta\operatorname{gon}(B)
\le\delta\left\lfloor\frac{g(B)+3}{2}\right\rfloor.
\tag{11}
$$

All composite possibilities violate (11):

* If $\delta=2$, then $e=2R+c/2$. Castelnuovo's quotient is two and its remainder is $c/2+1$, so $g(B)\le R+c+1$. Thus

    $$
    \operatorname{gon}(C)\le R+c+4<2R+\frac c2=k.
    $$

    The strict inequality uses $R\ge119$ and $c\le34$.

* If $\delta=3$, Castelnuovo's quotient is one and $g(B)\le e-R=(R+c)/3$. Therefore

    $$
    \operatorname{gon}(C)\le\frac{R+c+9}{2}<2R+\frac c2=k.
    $$

* If $\delta=4$, integrality of $e$ requires $c$ to be divisible by four. The quotient-one bound gives $g(B)\le c/4=a\le8$, so $\operatorname{gon}(C)\le20<k$.

These bounds use the ordinary Castelnuovo formula for the arithmetic genus of the projected image, which also bounds its normalization genus; see [Petrakiev, *A step in Castelnuovo theory via Gröbner bases*, §2.1](https://arxiv.org/pdf/math/0604517#page=4).

It follows that $\delta=1$. We have obtained an integral nondegenerate curve

$$
C'\subset\mathbf P^R,\qquad \deg C'=2k=4R+c,
\qquad\widetilde C'=C.
\tag{12}
$$

## The second higher-Castelnuovo theorem

For the second higher-Castelnuovo bound of $C'$, the quotient, remainder and correction term are

$$
\lambda_2=\left\lfloor\frac{4R+c-1}{R+1}\right\rfloor=4,
\qquad t_2=c-5,
\qquad\mu_2=\max\left\{0,\left\lfloor\frac{c-R-1}{2}\right\rfloor\right\}=0.
\tag{13}
$$

The bounds in (10) justify these exact values. [Petrakiev, formula (9)](https://arxiv.org/pdf/math/0604517#page=7) now gives

$$
\begin{aligned}
\pi_2(4R+c,R)
&=6(R+1)+4(c-3)\\
&=6R+4c-6\\
&=3k+10a+5p-6.
\end{aligned}
\tag{14}
$$

By hypothesis,

$$
p_a(C')\ge g(C)>\pi_2(4R+c,R).
\tag{15}
$$

[Petrakiev, Theorem 2.16(a)](https://arxiv.org/pdf/math/0604517#page=7) requires only ambient dimension at least eight and curve degree at least $2R+3$. Both hold. In particular, that theorem places **no upper bound** on the curve degree. It puts $C'$ on an integral nondegenerate surface of degree at most $R$.

Now $\deg C'=4R+c\le4R+34$, so (5) gives $k\le16$, contrary to $k\ge254$. This proves (2).

Finally, if $g(C)=3b+7+a$ and (3) holds, then

$$
g(C)-\bigl(3k+10a+5p-6\bigr)
=3(b-k)+13-9a-5p\ge7-5p\ge2.
\tag{16}
$$

This proves the stated sufficient condition and its uniform version.

## Residual numerical interface

The intended application has $K_C=2A$, $\deg A=3b+6+a$, $h^0(A)=b+2$, a gonality pencil $E$, and

$$
F=\operatorname{Fix}|A-E|,\quad f=\deg F,\quad M=A-E-F,
\quad \varepsilon=2h^0(M)+k-2b-4\ge0.
$$

Suppose separately that $M$ is birational, and put $r=h^0(M)-1=b+1-k/2+\varepsilon/2$. The theorem supplies exactly the section estimate needed for its quadratic hyperplane bound. Indeed,

$$
h^0(2M)=\deg A-2k-2f+h^0(2E+2F)
\le\deg A-2k+h^0(2E).
\tag{17}
$$

For a general hyperplane section $\Gamma$ of the residual image,

$$
\begin{aligned}
h_\Gamma(2)
&\le h^0(2M)-(r+1)\\
&\le2b+4+a-\frac{3k}{2}-\frac\varepsilon2
 +\left\lfloor\frac k2\right\rfloor-a\\
&\le2r+2.
\end{aligned}
\tag{18}
$$

Thus the fixed divisor cancels, and the bounded defect no longer enlarges the quadratic Hilbert allowance. The generic Petri exclusion producing (3), residual birationality, the small-quadratic-Hilbert lifting theorem, and the source volume consequence belong to the separate free-row integration. The abstract theorem here makes none of those additional assumptions implicitly.
