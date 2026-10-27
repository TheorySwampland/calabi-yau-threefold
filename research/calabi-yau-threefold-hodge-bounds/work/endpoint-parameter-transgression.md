# Endpoint parameter transgression

Date: 2026-10-27. Status: conditional endpoint attachment lemma and a resolved obstruction configuration, pending separate mathematical review. A failure to lift the entire first-overflow cycle does not itself enlarge the complete base cluster. Lifts of parameter multiples can supply the missing transverse term. Varying the gluing of a general line bundle proves this in a finite-intersection situation, either with a codimension-one image or with a stronger divisibility condition on the top layer. The subsequent [exceptional-point theorem](endpoint-exceptional-point-equality.md#result) proves unrestricted endpoint equality; the earlier conditional argument is retained here.

## Result and exact scope

Let $F$ be a full minimal Francia core with a disjoint external $A_{N-1}$ chain $R_1,\ldots,R_{N-1}$, as in the [minimal-core parameter theorem](minimal-core-parameter-weight.md#result). Assume the actual normal character is trivial and its parameter length reaches the endpoint, $e_N=N\ge2$. Put

$$
C_N=NF+\sum_{i=1}^{N-1}(N-i)R_i,\qquad
B=F+R_1+\cdots+R_{N-1},\qquad A=C_N+B.
\tag{1}
$$

Thus $A$ is the first overflow cycle. It has canonical degree $N+1$, square $-N-3$, and arithmetic genus zero. Its positive prime has multiplicity $N+1$.

Suppose the actual curve under consideration has a presentation

$$
Z'=A\cup D,\qquad A,D\text{ have no common prime component},
\qquad T=A\cap D\text{ is finite}.
\tag{2}
$$

One may also start from a larger actual cycle if restriction to $Z'$ has separately been proved to preserve the relevant complete section spaces and the local curve near the core base point. Such a reduction is an additional hypothesis.

Let $H$ be a general line bundle of canonical multidegree on $Z'$, and write

$$
V=H^0(A,H|_A),\qquad
R=\operatorname{im}\bigl[H^0(Z',H)\to V\bigr],\qquad
U=\ker\bigl[V\to H^0(C_N,H|_{C_N})\bigr].
\tag{3}
$$

Assume restriction $H^0(Z',H)\to H^0(C_N,H)$ is onto on a nonempty open set of these Picard classes. For the global parameter $t$ on $A$ constructed below, impose either of the following additional conditions.

* The image $R$ has dimension $N+1$, and $U|_T\subset t\,H|_T$.
* The stronger divisibility $U|_T\subset t^2H|_T$ holds. No condition on the dimension of $R$ is required in this case.

Then the complete base cluster at the general core point has length

$$
\boxed{\ell\le N.}
\tag{4}
$$

The first divisibility holds where $t$ has transverse order one and the top layer vanishes along that reduced component. The stronger divisibility holds where the top layer has transverse order at least two. In particular the stronger condition holds at smooth attachment points of $F$ or of $R_i$ with $i\le N-2$. Multiple attachment points are allowed. The proof uses variation of the gluing unit of $H$; it does not assert the conclusion for every special Picard class.

The finite-intersection hypothesis does not remove additional overlapping copies of the core. In particular it directly concerns the first overflow thickness; it does not automatically replace a fixed multiplicity $m>N+1$ by $N+1$.

## The parameter exists on the overflow cycle

Let $p_0=F\cap R_1$. Triviality of the character gives

$$
\mathcal O_F(-F-R_1)\simeq\mathcal O_F,
\qquad \mathcal O_F(-C_N)\simeq\mathcal O_F(p_0).
\tag{5}
$$

The full core can be nonreduced; the contact $p_0$ is a smooth Cartier point of its positive prime. The structural divisor sequence is

$$
0\longrightarrow\mathcal O_B(-C_N)
\longrightarrow\mathcal O_A
\longrightarrow\mathcal O_{C_N}\longrightarrow0.
\tag{6}
$$

Its first line bundle has degree one on $F$ and degree zero on the rational tail. The genus-one calculation and the tail restriction therefore give $h^0=1$ and $h^1=0$ for that term. Since $C_N$ carries the actual endpoint parameter algebra $\mathbf C[t]/(t^N)$, that parameter lifts to a global function on $A$.

Every such lift vanishes on the full $F$ and each reduced tail component, hence on $B$. Consequently it annihilates the kernel in (6). Its generic vanishing order on the positive prime is one. Its $N$th power is nonzero there, while its $(N+1)$st power vanishes on all of $A$. Counting dimensions in (6) gives

$$
\boxed{H^0(A,\mathcal O_A)=\mathbf C[t]/(t^{N+1}).}
\tag{7}
$$

This algebra statement does not make $A$ a flat genus-one family over that algebra. In particular $\chi(\mathcal O_A)=1$.

For a general canonical-multidegree $H$, the [complete base-support theorem](coefficient-one-core-attachment-equality.md#the-support-of-the-general-base-scheme) identifies its core restriction as $H|_F\simeq\mathcal O_F(p)$, for a general smooth point $p\ne p_0$ away from $T$. Positive-degree vanishing and (6) give

$$
\begin{gathered}
h^0(A,H)=N+2,\qquad
H^0(C_N,H)\simeq\mathbf C[t]/(t^N),\\
U\simeq H^0\bigl(F,\mathcal O_F(p+p_0)\bigr),\qquad\dim U=2.
\end{gathered}
\tag{8}
$$

The identification on $C_N$ is as a free rank-one module after choosing a generator. It follows from the degree-one fibre calculation and the actual parameter family.

Choose $\sigma\in V$ lifting a generator on $C_N$. It is nonzero on the reduced tail. In the two-dimensional top space $U$, the kernels of evaluation at $p$ and at $p_0$ coincide: both consist of the section with zero divisor $p+p_0$. Therefore

$$
\boxed{\ker(U\to U|_p)=\mathbf C\,t^N\sigma.}
\tag{9}
$$

These top sections vanish on every tail component. The remaining direction in $U$ is nonzero at $p$ and supplies the intrinsic order-$N$ term.

## A long base cluster forces a fixed nilpotent subspace

Define the $N$-dimensional subspace

$$
V_0=t\,H^0(A,\mathcal O_A)\sigma\subset V.
\tag{10}
$$

It is independent of the chosen lift of a generator. Another such lift has the form $a(t)\sigma+\eta$ with $a(t)$ a unit and $\eta\in U$; the equality $tU=0$ makes (10) unchanged.

Suppose $R$ is onto the $N$-dimensional space on $C_N$ and has a base cluster of length greater than $N$ at $p$. Choose a section $\sigma_R\in R$ lifting a generator there. At $p$, $A$ has ring $\mathbf C[[x,t]]/(t^{N+1})$, and $\sigma_R$ has a simple reduced zero. The base ideal restricted to $A$ is then its principal ideal. The section has no other zero on $A$. Thus

$$
R\subset H^0(A,\mathcal O_A)\sigma_R.
\tag{11}
$$

The containing space in (11) has dimension $N+1$ and contains $V_0$. Its image in $V/V_0$ has dimension one. Thus a long base cluster always implies that the image of $R$ in $V/V_0$ has dimension one. If $R$ itself has dimension $N+1$, the two spaces in (11) are equal. In particular

$$
\boxed{
\ell>N\Longrightarrow\dim\operatorname{im}(R\to V/V_0)=1;
\qquad \dim R=N+1\Longrightarrow V_0\subset R.
}
\tag{12}
$$

Surjectivity onto $C_N$ supplies the nonzero bottom class in the first assertion. It also gives $\dim R\ge N$. Hence, even without the codimension-one hypothesis, a long base cluster forces the restriction-obstruction map on $V_0$ to have rank at most one.

## Varying the finite gluing unit

Fix general restrictions $H_A$ and $H_D$. Line bundles on the union (2) with these restrictions are obtained by gluing along $T$. Since a line bundle on a finite scheme is trivial, the gluing can be varied by every unit $g\in H^0(T,\mathcal O_T)^*$, modulo the units coming from the two pieces. This quotient does not restrict the argument below: units from a piece preserve its section image.

Trivialize $H_A|_T$ by the section $\sigma$, which can be chosen to be a unit on $T$. Let $\mathcal B=H^0(T,\mathcal O_T)$ and let $E\subset\mathcal B$ be the section image from $D$ in this trivialization before varying the gluing. The restriction image on $A$ is

$$
R_g=\{s\in V:s|_T\in gE\}.
\tag{13}
$$

First assume $\dim R_g=N+1$. If the general base length were greater than $N$, (12) would give $V_0|_T\subset gE$ for general units $g$. This containment is a closed algebraic condition on the irreducible unit group of the finite complex algebra $\mathcal B$, so it would hold for every unit. The linear span of unit multiples of a subspace is the ideal it generates. Consequently

$$
\mathcal B\,(V_0|_T)=(t)\subset E.
\tag{14}
$$

The equality uses that $V_0$ contains $t\sigma$ and that $\sigma$ is a unit on $T$. Multiplication by a unit preserves this ideal, so $(t)\subset gE$ for every gluing unit.

The divisibility $U|_T\subset(t)$ now gives $U\subset R_g$. Since $R_g$ is onto $H^0(C_N,H)$, this forces $\dim R_g\ge N+2$, contradicting its assumed dimension $N+1$. This proves the first case of (4).

## Two operators remove the image-dimension assumption

Now assume $U|_T\subset(t^2)$ and suppose again that the general base length is greater than $N$. By (12), the obstruction map on $V_0$ has rank at most one. Let $\pi:\mathcal B\to\mathcal B/E$ be the quotient map. In particular, for every general gluing unit $g$, the two vectors

$$
\pi(g^{-1}t),\qquad \pi(g^{-1}t^2)
\tag{15}
$$

are linearly dependent. The chosen trivialization makes $\sigma=1$ on $T$. Dependence is a polynomial condition, and units are dense in the finite algebra. Thus the linear operators

$$
\mathsf A(h)=\pi(ht),\qquad
\mathsf B(h)=\pi(ht^2)=\mathsf A(th)
\tag{16}
$$

have pointwise dependent values for every $h\in\mathcal B$.

For two linear operators with this property, if the first has rank at least two, polarization shows that the second is its scalar multiple. Indeed choose two vectors whose first images are independent; comparison on their sum makes the two proportionality scalars equal, and comparison with either of those vectors proves the same scalar for every other vector. Vectors in the first kernel also lie in the second kernel by comparison with both independent images. If the first operator has rank one, both images lie in that same line. The rank-zero case causes no exception here, since $\mathsf B=\mathsf A\circ m_t$.

If $\mathsf B=\lambda\mathsf A$, then $t(t-\lambda)\mathcal B\subset E$. For $\lambda\ne0$, nilpotence of $t$ makes $t-\lambda$ a unit, so in fact $t\mathcal B\subset E$. For $\lambda=0$, one has $t^2\mathcal B\subset E$. We obtain the dichotomy

$$
\boxed{
\dim\pi(t\mathcal B)\le1
\quad\text{or}\quad t^2\mathcal B\subset E.
}
\tag{17}
$$

In the second case, multiplication by every gluing unit preserves the ideal $t^2\mathcal B$. Therefore the whole top layer lies in $gE$ and lifts to $R_g$.

In the first case, the image of the ideal $t\mathcal B$ has dimension zero or one, independently of the gluing unit. If it is zero, the top again lifts. If it is one, the image of $V_0$ equals that line for general gluing: $\pi(g^{-1}t)$ is then a nonzero value of a nonzero linear map on the dense unit group. Since the top lies in $t^2\mathcal B\subset t\mathcal B$, every top section can consequently be adjusted by an element of $V_0$ to lie in $R_g$.

Choose a top direction outside $V_0$; it exists because $\dim U=2$ and $U\cap V_0=\mathbf C t^N\sigma$. The preceding adjustment supplies its nonzero class in the image of $R_g$ in $V/V_0$. Surjectivity onto $C_N$ supplies another class with nonzero bottom coefficient, independent of the top direction. The image in $V/V_0$ therefore has dimension at least two, contrary to (12). This proves (4) under the stronger divisibility, including the case $\dim R_g=N$.

## The three-step obstruction has a nonzero transgression

There is a concrete configuration illustrating why a missing kernel section is not a larger base cluster. This is a conditional calculation on an actual configuration if it occurs; no Calabi–Yau existence claim is made.

Take $N=3$, an integral elliptic $F$ of square $-1$, and the chain $R_1-R_2$. Let $C\simeq\mathbf P^1$ have $KC=1$, $C^2=-3$, and meet $R_1$ once, away from its other intersections, while $CF=CR_2=0$. Put

$$
Z_0=4F+4R_1+2R_2+C,\qquad
A=4F+3R_1+2R_2,\qquad Z'=A+C.
\tag{18}
$$

The extra $R_1$ in $Z_0$ is cohomologically neutral for canonical multidegree: $Z'R_1=1$, so the restriction sequence has first term $\mathcal O_{R_1}(-1)$. Thus

$$
H^0(Z_0,H)\simeq H^0(Z',H|_{Z'}).
\tag{19}
$$

The intersection $T=A\cap C$ is a length-three Cartier cluster at $q=C\cap R_1$. Here $t$ is a uniformizer: its restriction to $C_3$ has order one along $R_1$, and a lift correction has order two. Choose a global section $\sigma$ lifting a generator on $C_3$; it is a unit on the roots. The section $t^2\sigma$ on $A$ restricts to a nonzero order-two jet at $q$. Such a jet cannot come from $H|_C\simeq\mathcal O_{\mathbf P^1}(1)$.

Nevertheless $t^2\sigma|_{C_3}$ has a global lift $\sigma_2$ whenever general restriction onto $C_3$ is onto. The [general restriction theorem for $D_k$](interior-parameter-cutoff-bound.md#result), with $k=3$, supplies this in the actual large-volume source. The difference

$$
\sigma_2|_A-t^2\sigma\in U
\tag{20}
$$

cannot vanish at $p$. If it did, (9) would make it a multiple of $t^3\sigma$, whose restriction to $T$ is zero. The impossible order-two jet would then remain. Thus (20) is nonzero at $p$, and modulo the lifted local zero of $\sigma$ it supplies a nonzero $t^3$ term. The actual complete base length is at most three, despite the absence of a useful section in the kernel of restriction to $C_3$.

## Earlier scope and endpoint completion

The general lemma retains the finite-intersection presentation. It does not dispose of a residual cycle overlapping $A$ in positive dimension. When the image on $A$ has dimension $N$, it also retains the stronger divisibility condition $U|_T\subset(t^2)$; the weaker $(t)$ condition alone was proved sufficient only in codimension one.

At a smooth point of $R_i$ with $i\le N-2$, the parameter has order one because $C_N$ has multiplicity at least two there. At the last root, a local lift correction can alter the first leading coefficient. The order-one assertion at every actual last-root attachment is not assumed without proof.

The argument explains a specific mechanism by which positive attachments remove an apparent endpoint obstruction. The later [whole-block unit incidence](endpoint-unit-orbit-bound.md#the-incidence-argument-absorbs-the-overlap-boundary) retains additional core copies, and the [exceptional-point completion](endpoint-exceptional-point-equality.md#result) handles the last-root locus. Together these subsequent results identify the unrestricted endpoint quotient with its weighted core quotient; the finite-union hypotheses of the proof here are unchanged.
