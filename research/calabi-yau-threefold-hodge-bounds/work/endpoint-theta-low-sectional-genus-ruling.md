# Endpoint theta low-sectional-genus ruling

Date: 2026-10-25. Status: a complete new argument within the established endpoint, pending separate mathematical review. An elementary adjunction argument controls curves on arbitrary integral surfaces of degree at most ambient dimension plus one, including nonnormal projections. It gives gonality at most sixteen in the needed range and strengthens the residual boundary $f+\varepsilon=1$ to $k\le6$.

## Surface theorem

**Theorem.** Let $S\subset\mathbf P^r$ be an integral nondegenerate complex projective surface, and let $T\subset S$ be an integral nondegenerate curve. Assume

$$
r\ge119,\qquad d=\deg S\le r+1,\qquad D=\deg T\le4r+6.
\tag{1}
$$

Then the normalization $\widetilde T$ satisfies

$$
\boxed{\operatorname{gon}(\widetilde T)\le16.}
\tag{2}
$$

The proof does not assume that $S$ is normal, linearly normal, smooth in codimension one, or a cone. It does not use a classification of singular surfaces of delta genus two.

## Hyperplane section and singular locus

A general hyperplane section $\Gamma\subset\mathbf P^{r-1}$ of $S$ is integral and nondegenerate, with degree $d$. The minimal-degree inequality gives $d\ge r-1$. Castelnuovo's bound, with quotient one and remainder $d-r+1$, gives

$$
0\le g(\widetilde\Gamma)\le p_a(\Gamma)\le d-r+1\le2.
\tag{3}
$$

Here one can use the usual arithmetic-genus version of [Petrakiev, *A step in Castelnuovo theory via Gröbner bases*, §2.1, Theorem 2.5](https://arxiv.org/pdf/math/0604517#page=4).

We must justify lifting $T$ birationally to a resolution of $S$. Let $Z$ be the reduced union of the one-dimensional components of $\operatorname{Sing}(S)$. A general hyperplane meets $Z$ in $\deg Z$ distinct points, and its section $\Gamma$ is singular at every one of them. Indeed, if the local quotient $\mathcal O_{S,x}/(h)$ were a regular one-dimensional local ring, then

$$
\operatorname{edim}\mathcal O_{S,x}\le
\operatorname{edim}(\mathcal O_{S,x}/(h))+1=2,
$$

so the two-dimensional local ring $\mathcal O_{S,x}$ would itself be regular. The hyperplane is chosen to avoid the finite non-Cohen–Macaulay locus, so this ordinary integral curve section has no embedded-point issue. Thus

$$
\deg Z\le\sum_{x\in\operatorname{Sing}\Gamma}\delta_x(\Gamma)
=p_a(\Gamma)-g(\widetilde\Gamma)\le2.
\tag{4}
$$

Every integral nondegenerate curve in $\mathbf P^r$ has degree at least $r$. Therefore $T$ cannot be contained in $\operatorname{Sing}(S)$.

Take a projective resolution $\pi:X\to S$, factoring through the normalization, and put

$$
L=\pi^*\mathcal O_S(1),\qquad p=g(X,L).
$$

The line bundle $L$ is globally generated, nef and big, with $L^2=d$. A general member of the pulled-back hyperplane system is smooth and integral by Bertini and is birational to $\Gamma$. Consequently

$$
p=g(\widetilde\Gamma)\le2,\qquad
K_XL=2p-2-d<0.
\tag{5}
$$

The strict lift of $T$ is birational to $T$ and has $L$-degree $D$.

## Adjoint reduction to a scroll

We prove the following statement in a slightly broader form.

**Lemma.** Let $X$ be a smooth projective complex surface and $L$ a globally generated, nef and big line bundle. If

$$
L^2=d\ge14,\qquad g(X,L)=p\le2,
\tag{6}
$$

then, after contracting finitely many $L$-null $(-1)$-curves, the resulting polarized pair is

$$
(X_0,L_0)=(\mathbf P_B(V),\mathcal O_{\mathbf P_B(V)}(1)),
\qquad g(B)=p\le2,
\tag{7}
$$

where $V$ is a rank-two bundle and $\deg V=d$. The original morphism given by $L$ factors through $X_0$.

To prove the lemma, first note that $K_XL=2p-2-d<0$. Since $L$ is nef, $K_X$ cannot be effective, so $p_g(X)=0$. Noether's formula and $b_2(X)\ge1$ give the elementary bound

$$
K_X^2=12\chi(\mathcal O_X)-c_2(X)
=10-8q(X)-b_2(X)\le9.
\tag{8}
$$

Contract $L$-null $(-1)$-curves until there are none. This terminates because the Picard number decreases. For each contraction $\sigma$, the condition $LE=0$ implies $L=\sigma^*L'$ by the Picard decomposition for a blow-up. Global generation, nefness and bigness descend, and $L^2$ and $K_XL$ are unchanged. The resulting smooth surface still satisfies (8). Relabel the pair $(X,L)$.

Now

$$
(K_X+L)^2=K_X^2+4p-4-d\le13-d<0.
\tag{9}
$$

Thus $K_X+L$ is not nef. The surface cone theorem produces a $K_X$-negative extremal ray $R$ on which $K_X+L$ is negative. The contraction cannot be birational: a birational extremal curve is a $(-1)$-curve $E$, and the absence of $L$-null such curves gives

$$
(K_X+L)E=-1+LE\ge0.
$$

If the contraction has point image, then $X\simeq\mathbf P^2$ and $L=\mathcal O_{\mathbf P^2}(a)$ with $0<a<3$, giving $d\le4$, contrary to (6). Otherwise it is a $\mathbf P^1$-bundle over a smooth curve $B$. For a fibre $G$,

$$
-2+LG=(K_X+L)G<0.
$$

Nefness and bigness exclude $LG=0$, so $LG=1$. Therefore $L$ is the tautological bundle of $V=p_*L$ on $\mathbf P_B(V)$. A general smooth member of $|L|$ maps to $B$ with degree one, proving $g(B)=p$ and the lemma.

For a primary-source formulation of precisely the extremal-ray step, see [Beltrametti–Knutsen–Lanteri–Novelli, *Geometry of rays-positive manifolds*, Proposition 1.2 and the surface observation in the introduction](https://arxiv.org/pdf/1108.0897#page=4): a nef-big surface pair with no $L$-null $(-1)$-curve is rays-positive, and an $L$-positive extremal ray with $-K_XR/LR>1$ yields a scroll or the degree-at-most-four exceptions. The argument above spells out the surface case and the contractions that allow its application.

## Multisection estimate

Return to the curve $T$ and let $T_0$ be its strict image on $X_0=\mathbf P_B(V)$. The contracted curves are $L$-null, whereas $LT=D>0$, so $T_0$ is birational to $T$ and still has degree $D$. Write

$$
q=g(B)\le2,\qquad G=\text{a fibre},\qquad u=T_0G.
$$

If $u=0$, then $T_0$ is a fibre, whose image under $L$ is a line. Nondegeneracy of $T$ excludes this. If $u=1$, its normalization is $B$, hence has gonality at most two.

Suppose $u\ge2$. In the numerical divisor group,

$$
T_0\equiv uL+(D-ud)G,\qquad
K_{X_0}\equiv-2L+(d+2q-2)G.
\tag{10}
$$

It follows that

$$
T_0^2=2uD-u^2d,\qquad
K_{X_0}T_0=-2D+u(d+2q-2),
$$

and adjunction gives

$$
2p_a(T_0)-2-u(2q-2)=(u-1)(2D-ud).
\tag{11}
$$

The normalization map to $B$ has degree $u$. By Riemann–Hurwitz, the left side of (11) equals its nonnegative ramification degree plus $2\bigl(p_a(T_0)-g(\widetilde T)\bigr)$. Therefore

$$
u\le\left\lfloor\frac{2D}{d}\right\rfloor.
\tag{12}
$$

Compose $\widetilde T\to B$ with a map of degree at most two from $B$ to $\mathbf P^1$. Since $d\ge r-1$ and $r\ge119$,

$$
u\le\left\lfloor\frac{2(4r+6)}{r-1}\right\rfloor
=\left\lfloor8+\frac{20}{r-1}\right\rfloor=8,
\qquad \operatorname{gon}(\widetilde T)\le2u\le16.
\tag{13}
$$

This proves the surface theorem, including its singular and nonnormal cases.

## Residual boundary consequence

Let the endpoint curve and its very ample theta characteristic satisfy

$$
K_C=2A,\qquad \deg A=3b+6,\qquad
g(C)=3b+7,\qquad h^0(A)=b+2,\qquad b\ge242.
\tag{14}
$$

For a gonality pencil $E$, use the notation

$$
k=\deg E,\qquad F=\operatorname{Fix}|A-E|,\qquad
f=\deg F,\qquad M=A-E-F,
$$

$$
n=h^0(M),\qquad \varepsilon=2n+k-2b-4.
\tag{15}
$$

The accepted [residual theorem](endpoint-theta-residual-birationality.md) makes $M$ basepoint-free and birational. We use the established bounds $\varepsilon\ge0$ and $k+f+\varepsilon\le b+6$ from the [first residual refinement](endpoint-theta-residual-castelnuovo-refinement.md). Assume

$$
f+\varepsilon=1.
$$

Then, setting $z=k-\varepsilon$, we have

$$
z\equiv0\pmod2,\qquad z\le b+5,\qquad
r=n-1=b+1-\frac z2\ge120,\qquad
D=\deg M=3b+5-z.
\tag{16}
$$

**Corollary.** Under these assumptions,

$$
\boxed{f+\varepsilon=1\quad\Longrightarrow\quad k\le6.}
\tag{17}
$$

For $z\le2$, this is immediate from $\varepsilon\le1$. For $4\le z\le b$, the quotient and remainder defining the second higher-Castelnuovo bound are

$$
\lambda_2=3,\qquad t_2=\frac z2-2.
$$

Using [Petrakiev, formula (9)](https://arxiv.org/pdf/math/0604517#page=7),

$$
\begin{aligned}
\pi_2(D,r)
&=3(r+1)+3(t_2+2)
+\max\left\{0,\left\lfloor\frac{4-r+t_2}{2}\right\rfloor\right\}\\
&=3b+6<3b+7\le p_a(C_M).
\end{aligned}
\tag{18}
$$

Here $D\ge2r+3$, so Petrakiev's Theorem 2.16(a) puts the residual image $C_M$ on an integral nondegenerate surface of degree $r-1$ or $r$. The previously proved [minimal and almost-minimal gonality estimates](endpoint-theta-almost-minimal-residual-bound.md#curve-on-a-surface-of-almost-minimal-degree) yield

$$
k\le\left\lfloor\frac{2D}{r-1}\right\rfloor
=\left\lfloor6+\frac{z+10}{b-z/2}\right\rfloor\le8.
\tag{19}
$$

The last ratio increases with $z$ and, at $z=b$, equals $8+20/b<9$.

The remaining range is $z=b+j$ with $1\le j\le5$. Now

$$
D=4r+j+1,\qquad
\lambda_3=3,\qquad t_3=r+j-6,
$$

and the same formula gives

$$
\pi_3(D,r)=3b+3+\left\lfloor\frac{j-1}{2}\right\rfloor
\le3b+5<3b+7\le p_a(C_M).
\tag{20}
$$

The inequalities $2r+5\le D\le4r+6$ hold. Petrakiev's Theorem 2.16(b) therefore places $C_M$ on an integral nondegenerate surface of degree at most $r+1$. The surface theorem gives $k\le16$, contradicting $k\ge z>b\ge242$. Thus this last range is empty.

Consequently $k\le8$ in all cases. If $z\ge4$, apply (19) again with $z\le k\le8$ to obtain

$$
k\le\left\lfloor6+\frac{18}{b-4}\right\rfloor=6.
\tag{21}
$$

Together with the already trivial range $z\le2$, this proves (17).

## Scope

The surface theorem also applies to other higher-Castelnuovo reductions that produce $d\le r+1$ and $D\le4r+6$ in ambient dimension at least $119$. Its use in the remaining $f=\varepsilon=0$ branch and the resulting theta-family/Hodge consequence are recorded in the [final gonality-band reduction](endpoint-theta-final-gonality-band.md). The corollary here is independent of any rank-eight assumption and uses only the older residual numerical range, so later improvements of that range are unnecessary for its validity.
