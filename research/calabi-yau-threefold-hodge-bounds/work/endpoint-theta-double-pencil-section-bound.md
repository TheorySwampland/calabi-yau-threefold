# Endpoint theta double-pencil section bound

Date: 2026-10-25. Status: new complete curve and surface lemmas, pending separate mathematical review. A second application of higher Castelnuovo theory bounds the sections of twice a gonality pencil in every remaining endpoint band. The companion surface estimate extends the previous degree bound by one. The quadratic lifting and final endpoint integration are recorded separately.

## Double-pencil theorem

**Theorem.** Let $C$ be a smooth connected complex projective curve of even gonality $k\ge238$, and let $E$ be a gonality pencil. If

$$
g(C)\ge3k-5,
\tag{1}
$$

then

$$
\boxed{h^0(C,2E)\le\frac{k}{2}.}
\tag{2}
$$

The statement concerns an actual line bundle on the curve. No normal classes, vector-bundle splitting assumptions, or projective normality enter its proof.

Write $k=2h$, so $h\ge119$, and suppose that $h^0(2E)\ge h+1$. The basepoint-free complete series $|2E|$ gives a finite morphism to its integral image. Let $B$ be the normalization of that image and $\delta$ the degree of $C\to B$. The image is nondegenerate in a projective space of dimension at least $h$ and has degree $4h/\delta$. Thus

$$
1\le\delta\le4.
\tag{3}
$$

A general linear projection to $\mathbf P^h$, if needed, preserves the image's degree and normalization. We use the resulting nondegenerate curve to bound $g(B)$.

For a smooth curve of genus $\gamma$, the Brill–Noether existence theorem gives

$$
\operatorname{gon}(B)\le
\left\lfloor\frac{\gamma+3}{2}\right\rfloor.
\tag{4}
$$

Indeed, for degree $a=\lfloor(\gamma+3)/2\rfloor$, the pencil Brill–Noether number $2a-\gamma-2$ is nonnegative. Removing the fixed divisor from an existing pencil can only decrease its degree. A primary source is [Kleiman–Laksov, *Another proof of the existence of special divisors*, Acta Mathematica 132 (1974), 163–176](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6165-11511_2006_Article_BF02392112.pdf).

We first rule out $\delta>1$.

* If $\delta=2$, the projected image has degree $2h$ in $\mathbf P^h$. Castelnuovo's bound gives $g(B)\le h+1$. Consequently

    $$
    \operatorname{gon}(C)\le2\operatorname{gon}(B)
    \le2\left\lfloor\frac{h+4}{2}\right\rfloor
    \le h+4<2h=k.
    \tag{5}
    $$

* If $\delta=3$, the image has degree $4h/3$. Castelnuovo's quotient is one, so $g(B)\le h/3$. Therefore

    $$
    \operatorname{gon}(C)\le3\operatorname{gon}(B)
    \le\frac h2+\frac92<2h=k.
    \tag{6}
    $$

* If $\delta=4$, the image has degree $h$ in $\mathbf P^h$, so its normalization is rational. This gives $\operatorname{gon}(C)\le4<k$.

Each alternative contradicts the definition of $k$. Hence $|2E|$ is birational. After a general projection we obtain an integral nondegenerate curve

$$
C'\subset\mathbf P^h,\qquad \deg C'=4h,
\qquad \widetilde C'=C.
\tag{7}
$$

Compute the third higher-Castelnuovo bound using [Petrakiev, *A step in Castelnuovo theory via Gröbner bases*, §2.3, formula (9)](https://arxiv.org/pdf/math/0604517#page=7). Its quotient, remainder and final correction are

$$
\lambda_3=\left\lfloor\frac{4h-1}{h+2}\right\rfloor=3,
\qquad t_3=h-7,\qquad
\mu_3=\max\left\{0,\left\lfloor\frac{5-h+t_3}{2}\right\rfloor\right\}=0.
$$

Thus

$$
\pi_3(4h,h)=3(h+2)+3(h-4)=6h-6.
\tag{8}
$$

But

$$
p_a(C')\ge g(C)\ge6h-5>\pi_3(4h,h).
\tag{9}
$$

The degree hypotheses $2h+5\le4h\le4h+6$ hold, so [Petrakiev, Theorem 2.16(b)](https://arxiv.org/pdf/math/0604517#page=7) puts $C'$ on an integral nondegenerate surface of degree at most $h+1$. The established [low-sectional-genus ruling theorem](endpoint-theta-low-sectional-genus-ruling.md#surface-theorem), with ambient dimension $h\ge119$ and curve degree $4h$, yields

$$
k=\operatorname{gon}(C)\le16,
$$

contrary to $k\ge238$. This proves (2).

## Application to the remaining band

Use the [remaining endpoint band](endpoint-theta-final-gonality-band.md):

$$
K_C=2A,\qquad \deg A=3b+6,\qquad
g(C)=3b+7,\qquad h^0(A)=b+2,\qquad b\ge242,
$$

$$
F=0,\qquad\varepsilon=0,\qquad
k=b+j,\quad j\in\{2,3,4\},\quad k\text{ even}.
\tag{10}
$$

Here $k\ge244$ and

$$
g(C)=3k+7-3j\ge3k-5.
$$

The theorem therefore gives, for every pencil in this band,

$$
\boxed{q:=h^0(2E)\le\frac k2.}
\tag{11}
$$

For $M=A-E$, set

$$
r=h^0(M)-1=b+1-\frac k2,\qquad
D=\deg M=3b+6-k=4r+j+2.
\tag{12}
$$

Riemann–Roch and $K_C-2M=2E$ give

$$
h^0(2M)=2D-g(C)+1+q
=2r-j+4+q\le3r+3,
\tag{13}
$$

because $k/2=r+j-1$. This is the numerical input needed to bound the quadratic Hilbert function of a general hyperplane section of the residual image by $2r+2$. Passing from that Hilbert bound to a containing surface requires the separate generalized-Castelnuovo and quadratic-lifting argument; (13) alone does not assert the existence of that surface.

## One higher surface degree

**Theorem.** Let $S\subset\mathbf P^r$ be an integral nondegenerate complex projective surface, and $T\subset S$ an integral nondegenerate curve. If

$$
r\ge119,\qquad d=\deg S\le r+2,\qquad
D=\deg T\le4r+6,
\tag{14}
$$

then

$$
\boxed{\operatorname{gon}(\widetilde T)\le24.}
\tag{15}
$$

Here is the extension of the proof in the [low-sectional-genus ruling note](endpoint-theta-low-sectional-genus-ruling.md). We include the changed bounds and the treatment of singular surfaces.

Nondegeneracy gives $d\ge r-1$. A general integral hyperplane section $\Gamma\subset\mathbf P^{r-1}$ has Castelnuovo quotient one and hence

$$
p_a(\Gamma)\le d-r+1\le3.
\tag{16}
$$

Choose the hyperplane to avoid the finite non-Cohen–Macaulay locus of $S$. At a singular point of $S$ lying on $\Gamma$, the section is singular: regularity of the one-dimensional local quotient would imply regularity of the two-dimensional local ring. Thus the reduced one-dimensional part of $\operatorname{Sing}(S)$ has degree at most

$$
\sum_x\delta_x(\Gamma)=p_a(\Gamma)-g(\widetilde\Gamma)\le3.
\tag{17}
$$

The curve $T$, being nondegenerate and of degree at least $r$, is not contained in this locus. It therefore lifts birationally to a resolution $X\to S$. Put $L=\pi^*\mathcal O_S(1)$. Then $L$ is globally generated, nef and big, with

$$
L^2=d\ge118,\qquad p=g(X,L)=g(\widetilde\Gamma)\le3,
\qquad K_XL=2p-2-d<0.
\tag{18}
$$

Contract all $L$-null $(-1)$-curves. The resulting smooth pair retains these properties and the morphism to $S$. Since $K_XL<0$, we have $p_g(X)=0$; Noether's formula gives $K_X^2\le9$. Consequently

$$
(K_X+L)^2=K_X^2+4p-4-d\le17-d<0.
\tag{19}
$$

As in the previous note, a $(K_X+L)$-negative extremal contraction can neither be birational nor have point image. It gives a $\mathbf P^1$-bundle over a smooth curve $B$, with $L$ of fibre degree one. Thus

$$
(X,L)\simeq(\mathbf P_B(V),\mathcal O_{\mathbf P_B(V)}(1)),
\qquad g(B)=p\le3.
\tag{20}
$$

The same primary source applies: [Beltrametti–Knutsen–Lanteri–Novelli, *Geometry of rays-positive manifolds*, Proposition 1.2](https://arxiv.org/pdf/1108.0897#page=4). In dimension two the other outcomes have degree at most four. In particular, the step uses the strict inequality $d>17$; no new classification of degree-$r+2$ singular surfaces is assumed.

The strict image $T_0$ has the same normalization and $L$-degree $D$. If its fibre degree $u$ is zero, its image is a line, contradicting nondegeneracy. If $u=1$, its normalization is $B$ and has gonality at most three. For $u\ge2$, the numerical adjunction identity remains

$$
2p_a(T_0)-2-u\bigl(2g(B)-2\bigr)
=(u-1)(2D-ud).
\tag{21}
$$

Riemann–Hurwitz on the normalization makes the left side nonnegative. Therefore

$$
u\le\left\lfloor\frac{2D}{d}\right\rfloor
\le\left\lfloor8+\frac{20}{r-1}\right\rfloor=8.
\tag{22}
$$

A curve of genus at most three has gonality at most three, by (4), or directly from its canonical model. Composing its pencil with $\widetilde T\to B$ yields (15).

## Role in the endpoint argument

The two independent outputs are the actual double-pencil bound (11) and the singular-surface estimate (15). The [quadratic-hull closure](endpoint-theta-quadratic-hull-closure.md) now establishes the containing surface, including its global component-lifting argument. The resulting gonality bound $k\le24$ directly contradicts $k\ge244$ in every remaining band. Combining that exclusion with the accepted final-band reduction closes the full theta family. The [Petri quadratic-quotient proof](endpoint-theta-petri-quadratic-closure.md) supplies a shorter independent exclusion through actual multiplication; both conclusions remain pending separate mathematical review.
