# Endpoint theta almost-minimal residual bound

Date: 2026-10-25. Status: a new unconditional restriction within the established endpoint, pending separate mathematical review. The second higher-Castelnuovo theorem and the classification of surfaces of almost minimal degree show that the boundary $f+\varepsilon=2$ has gonality at most six. This removes the remaining extra-section obstruction after the companion plane-net argument. The two actual normal classes are not proved dependent.

## Result

Let $C$ and its very ample theta characteristic $A$ satisfy

$$
K_C=2A,\qquad \deg A=3b+6,\qquad
g(C)=3b+7,\qquad h^0(A)=b+2,\qquad b\ge242.
\tag{1}
$$

For any gonality pencil $E$, put

$$
k=\deg E,\qquad F=\operatorname{Fix}|A-E|,\qquad
f=\deg F,\qquad M=A-E-F,
$$

$$
n=h^0(M),\qquad \varepsilon=2n+k-2b-4.
\tag{2}
$$

The accepted [residual theorem](endpoint-theta-residual-birationality.md) makes $M$ basepoint-free and birational. The [first refinement](endpoint-theta-residual-castelnuovo-refinement.md) gives $f+\varepsilon\le2$.

**Theorem.** For every such pencil,

$$
\boxed{f+\varepsilon=2\quad\Longrightarrow\quad k\le6.}
\tag{3}
$$

In particular, any endpoint with gonality at least seven satisfies $f+\varepsilon\le1$ for every gonality pencil. No rank-eight assumption is used.

## Curve on a surface of almost minimal degree

We need the following elementary consequence of the classification. Suppose $S\subset\mathbf P^r$ is an integral nondegenerate surface with $r\ge10$ and $\deg S=r$, and $B\subset S$ is an integral nondegenerate curve of degree $D$. Its normalization has gonality at most

$$
\operatorname{gon}(\widetilde B)\le
\left\lfloor\frac{2D}{r}\right\rfloor.
\tag{4}
$$

By [Brodmann–Schenzel, *Arithmetic properties of projective varieties of almost minimal degree*, Theorem 1.2 and Corollary 6.10](https://arxiv.org/pdf/math/0506277#page=2), either $S$ is normal and arithmetically Gorenstein, or its normalization is the finite birational projection of a minimal-degree surface $\widehat S\subset\mathbf P^{r+1}$. In the latter case, the locus where normalization is not an isomorphism is empty or a linear subspace of dimension at most one.

Consider the projection case first. The curve $B$ is not contained in that linear exceptional locus. Its strict lift to $\widehat S$ is therefore birational to $B$, and has the same degree $D$, because the pullback of the hyperplane bundle is the hyperplane bundle. Since $r\ge10$, the classification of minimal-degree surfaces makes $\widehat S$ a rational normal scroll, possibly a cone.

Write its ruled resolution with negative section $C_0$ and fibre $G$ as

$$
C_0^2=a_0-a_1,\qquad
H=C_0+a_1G,\qquad
a_0+a_1=r,\qquad 0\le a_0\le a_1.
$$

The strict curve has numerical class $uC_0+vG$. It is distinct from $C_0$ and a fibre: their images span a proper linear subspace, whereas $B$ is nondegenerate in $\mathbf P^r$. Nonnegative intersection with $C_0$ gives

$$
v\ge u(a_1-a_0),\qquad
D=ua_0+v\ge ua_1\ge\frac{ur}{2}.
\tag{5}
$$

The ruling gives a degree-$u$ map to $\mathbf P^1$, proving (4).

In the normal arithmetically Gorenstein case, $S$ is linearly normal and has $\omega_S=\mathcal O_S(-1)$ by [Brodmann–Schenzel, Theorem 6.2](https://arxiv.org/pdf/math/0506277#page=21). The classical classification says that such a normal surface either has degree at most nine or is a cone over a smooth elliptic normal curve. See [Calabri–Ciliberto–Flamini–Miranda, *On the $K^2$ of degenerations of surfaces and the multiple point formula*, Theorem 5.20](https://annals.math.princeton.edu/wp-content/uploads/annals-v165-n2-p01.pdf#page=25). We apply that classification only to the normal, arithmetically Gorenstein case; nonnormal surfaces were already treated by normalization.

Thus $S$ is an elliptic cone. On its ruled resolution over an elliptic curve $B_0$, the exceptional section $C_0$ and a fibre $G$ satisfy

$$
C_0^2=-r,\qquad H\equiv C_0+rG.
$$

For the strict curve, write its numerical class as $uC_0+vG$. It is neither the exceptional section nor a fibre. Hence

$$
D=H(uC_0+vG)=v,\qquad v-ur\ge0.
\tag{6}
$$

The ruling restricts to a map of degree $u$ from $\widetilde B$ to $B_0$. Compose it with a degree-two map $B_0\to\mathbf P^1$ to obtain gonality at most $2u\le2D/r$. This finishes the proof of (4).

We also use the already established minimal-degree analogue: if $\deg S=r-1$ and $r\ge6$, then

$$
\operatorname{gon}(\widetilde B)\le
\left\lfloor\frac{2D}{r-1}\right\rfloor.
\tag{7}
$$

Its ruled-surface calculation is the same as (5), with $a_0+a_1=r-1$; see [the first refinement](endpoint-theta-residual-castelnuovo-refinement.md#a-curve-on-a-minimal-degree-surface-has-a-short-ruling).

## First higher-Castelnuovo range

Assume $f+\varepsilon=2$ and set

$$
z=k-\varepsilon,\qquad
r=n-1=b+1-\frac z2,\qquad
D=\deg M=3b+4-z.
\tag{8}
$$

The parity relation $\varepsilon\equiv k\pmod2$ makes $z$ even and $r$ integral. The accepted estimate $k+f+\varepsilon\le b+6$ gives

$$
0\le z\le b+4,\qquad r\ge120.
\tag{9}
$$

The normalization of the residual image $C_M\subset\mathbf P^r$ is $C$, so $p_a(C_M)\ge3b+7$.

Suppose first that $z\le b-1$. For the first higher-Castelnuovo bound, the quotient and remainder are

$$
q_1=\left\lfloor\frac{D-1}{r}\right\rfloor=3,
\qquad t_1=\frac z2.
$$

The formula of [Petrakiev, *A step in Castelnuovo theory via Gröbner bases*, §2.3, formula (9)](https://arxiv.org/pdf/math/0604517#page=7) gives

$$
\pi_1(D,r)
=3r+3(t_1+1)+
\max\left\{0,\left\lfloor\frac{3-r+t_1}{2}\right\rfloor\right\}
=3b+6.
\tag{10}
$$

Indeed, the expression in the last floor is $(2-b+z)/2\le1/2$. We have $r\ge4$ and $D\ge2r+1$. The strict inequality $p_a(C_M)>\pi_1(D,r)$ therefore puts $C_M$ on a minimal-degree surface by Petrakiev's Theorem 2.7(a). Equation (7) yields

$$
k\le\left\lfloor\frac{2(3b+4-z)}{b-z/2}\right\rfloor
\le\left\lfloor8+\frac{12}{b+1}\right\rfloor
=8.
\tag{11}
$$

The middle estimate follows because the displayed ratio increases with $z$.

## Second higher-Castelnuovo range

The remaining integers have $z=b+j$ with $0\le j\le4$. In this range

$$
r=\frac b2+1-\frac j2,\qquad D=4r+j.
\tag{12}
$$

For the second higher-Castelnuovo bound,

$$
q_2=\left\lfloor\frac{D-1}{r+1}\right\rfloor=3,\qquad
t_2=r+j-4,
$$

and the same defining formula gives

$$
\begin{aligned}
\pi_2(D,r)
&=3(r+1)+3(t_2+2)+
 \max\left\{0,\left\lfloor\frac{4-r+t_2}{2}\right\rfloor\right\}\\
&=3b+3+\left\lfloor\frac j2\right\rfloor
\le3b+5<3b+7.
\end{aligned}
\tag{13}
$$

Here $r\ge8$ and $D\ge2r+3$. [Petrakiev, Theorem 2.16(a)](https://arxiv.org/pdf/math/0604517#page=7) therefore puts $C_M$ on a surface of degree at most $r$. Choose an integral component containing $C_M$; it is nondegenerate, so its degree is $r-1$ or $r$.

If its degree is $r-1$, equation (7) gives

$$
k\le\left\lfloor8+\frac{2(j+4)}{r-1}\right\rfloor=8.
$$

If its degree is $r$, equation (4) gives

$$
k\le\left\lfloor8+\frac{2j}{r}\right\rfloor=8.
\tag{14}
$$

Both conclusions contradict $k=z+\varepsilon\ge b\ge242$. Thus this second range cannot occur.

Combining the two ranges gives $k\le8$. Consequently $z\le8<b-1$, so the first range applies again with its sharper numerical value. Equation (11) now becomes

$$
k\le
\left\lfloor6+\frac{z+8}{b-z/2}\right\rfloor
\le\left\lfloor6+\frac{16}{b-4}\right\rfloor
=6.
\tag{15}
$$

This proves (3).

## Consequence and remaining issue

The earlier [plane-net reduction](endpoint-theta-extra-section-plane-reduction.md) leaves an extra section only when $f=2$, $\varepsilon=0$ and $h^0(E+F)=3$. The theorem makes its gonality at most six. The [companion plane-net continuation](endpoint-theta-extra-net-double-cover-exclusion.md) excludes that case using the genus of a plane curve and the section bound for a very ample theta characteristic on a double cover. In particular the extra-section alternative cannot persist merely because the gonality pencil is chosen within the same net.

The theorem concerns the endpoint curve and does not assert that every low-gonality case already satisfies the full theta-family rank-six hypothesis. Its immediate role is to remove the extra-section obstruction and reduce any still-unbounded-gonality branch to $f+\varepsilon\le1$. The actual normal-class rank bound in the [mixed Gaussian factorization](endpoint-theta-normal-gaussian-factorization.md) remains open.

