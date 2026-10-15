# Primitive low-rank quadric bound

Date: 2026-10-16. Status: new geometric deduction, pending review. This note bounds the Chern number when a quadric of rank five or six containing the threefold has vertex disjoint from it. It also identifies why the dimension count producing such low-rank quadrics does not complete the general argument.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold with $\operatorname{Pic}(X)=\mathbf ZH$, where $H$ is very ample and primitive. Use its complete embedding, and put

$$
d=H^3,\qquad c=c_2(X)H,\qquad r=h^0(X,H)=\frac{2d+c}{12},\qquad a=r-4.
$$

If a quadric $Q$ of rank five or six contains $X$ and $\operatorname{Sing}(Q)\cap X=\varnothing$, then

$$
\boxed{c\le d+48.}
\tag{1}
$$

In particular, in the branch $c\ge2d$, this condition forces $d\le48$ and $a\le12$.

On the other hand, if $d=3a+t$ and $a\ge t$, the space of quadrics through $X$ necessarily contains a nonempty projective locus of rank at most six, of dimension at least $a-t$. No projective-normality assumption is required. Every quadric through $X$ has rank at least five.

Consequently, in the remaining strip $c\ge2d$, $a>12$, $5\le t\le12$ from [the near-Castelnuovo deduction](near-castelnuovo-canonical-curve-exclusion.md), **every** rank-five or rank-six quadric through $X$ has vertex meeting $X$, although the locus of such quadrics has dimension at least $a-t>0$.

The last statement is a geometric reduction, not a contradiction. Vertex intersection can persist throughout an irreducible component of the low-rank locus.

## Primitive zero-Segre section bound

The following strengthens the completed [rank-two section bound](nonsquare-zero-segre-exclusion.md) by using primitive determinant.

**Lemma.** Let $X$ be a smooth projective threefold with $\operatorname{Pic}(X)=\mathbf ZH$, where $H$ is ample and primitive. Let $E$ be a globally generated rank-two vector bundle with $\det E=\mathcal O_X(H)$. If

$$
\int_X s_3(E)=0,\qquad \int_X s_2(E)H>0,
$$

then $h^0(X,E)\le4$. Here $s_2(E)=c_1(E)^2-c_2(E)$ and $s_3(E)=c_1(E)^3-2c_1(E)c_2(E)$.

The cited section bound gives $h^0(E)\le5$. Suppose equality holds. Write $V=H^0(E)$. The tautological morphism $\mathbf P(E)\to\mathbf P(V^*)=\mathbf P^4$ has a nondegenerate irreducible threefold image $Y$, while evaluation gives a finite map

$$
f:X\longrightarrow Z\subset\operatorname{Gr}(2,V),
$$

where $Z$ is a three-dimensional covering family of lines on $Y$. Finiteness follows from the ample Plücker pullback $f^*\mathcal O_{\operatorname{Gr}}(1)=\det E$.

The Segre theorem used in the cited note makes $Y$ either a quadric or a threefold covered by a curve of planes. Its primary source is reproduced in [Mezzetti–Portelli, Introduction, pp. 1–2](https://arxiv.org/pdf/math/0003213). The following deals explicitly with the additional five-section boundary.

For a plane ruling, let $\nu:\mathbf P_B(A)\to Y$ be the birational universal plane family on the normalization $B$ of its parameter curve, with $A$ globally generated of rank three and $V\hookrightarrow H^0(B,A)$. If a general line of $Z$ is transverse to the ruling, its degree-one lift implies $B=\mathbf P^1$ and

$$
A=\mathcal O(a_1)\oplus\mathcal O(a_2)\oplus\mathcal O(a_3),\qquad 0\le a_i\le1.
$$

These assertions are exactly the transverse-line argument in the cited note: a summand of degree at least two cannot contribute to any quotient of tautological degree one, so transverse lines would fail to cover. Since $h^0(A)\ge5$, the possibilities are $(a_1,a_2,a_3)=(1,1,1)$ or $(1,1,0)$, up to order. In the first case transverse lines form only a two-dimensional family, too small for $Z$. In the second case $V=H^0(A)$, and the image is the rank-four quadric cone in $\mathbf P^4$.

If the general line lies in the ruling planes, the boundary argument in the cited note gives a dominant rational map $X\dashrightarrow B$ defined outside finitely many points. Two general fiber divisors then intersect only at those points, contradicting $\rho(X)=1$ and positive ample intersection. That argument does not depend on the ambient projective dimension being at least five.

Thus only quadric images remain. An integral singular quadric threefold in $\mathbf P^4$ has rank three or four. In rank three every line other than the vertex line lies in its ruling plane. In rank four a general line projects to a line in one of the two rulings of the smooth base quadric surface, and therefore lies in a plane of the corresponding plane ruling; lines through the vertex point form only a two-dimensional family. Thus in either case the general member of $Z$ lies in a ruling plane. The same ruling-boundary contradiction excludes both singular cases.

It remains that $Y$ is a smooth quadric threefold. Its Fano variety of lines is $\mathbf P^3$, so $Z$ equals this variety. The Plücker line bundle of this line family is $\mathcal O_{\mathbf P^3}(2)$. Here is a direct way to see the factor two. Realize $Y$ as the Lagrangian Grassmannian of two-planes in a symplectic four-dimensional vector space $W$. A line on $Y$ is specified by a line $\ell\subset W$, and parametrizes the Lagrangian planes between $\ell$ and $\ell^\perp$. Over $\mathbf P(W)$, put

$$
N=\ell^\perp/\ell,\qquad c_1(N)=0.
$$

The rank-two bundle of ambient linear forms on the corresponding lines is $N^*\otimes\mathcal O_{\mathbf P(W)}(1)$, with determinant $\mathcal O(2)$. Thus

$$
\mathcal O_X(H)=f^*\mathcal O_{\mathbf P^3}(2),
$$

contradicting primitivity of $H$. This proves the lemma.

## Spinor pair from a vertex-free quadric

If $Q$ has rank six and its vertex avoids $X$, projection from the vertex gives a morphism

$$
\phi:X\longrightarrow Q^4\subset\mathbf P^5,
\qquad \phi^*\mathcal O_{Q^4}(1)=\mathcal O_X(H).
$$

It is finite onto its image, since the pullback is ample. Identify $Q^4$ with $\operatorname{Gr}(2,4)$. Its universal rank-two subbundle $U$ and quotient bundle $T$ give two globally generated rank-two bundles

$$
E=\phi^*U^*,\qquad F=\phi^*T,
\qquad \det E=\det F=\mathcal O_X(H),
$$

and exact sequences

$$
0\longrightarrow E^*\longrightarrow\mathcal O_X^{\oplus4}\longrightarrow F\longrightarrow0,
\qquad
0\longrightarrow F^*\longrightarrow\mathcal O_X^{\oplus4}\longrightarrow E\longrightarrow0.
\tag{2}
$$

The two sequences are dual. A rank-five quadric gives the same construction using a smooth hyperplane section $Q^3\subset Q^4$.

In either case,

$$
c_2(E)H=c_2(F)H=d/2.
\tag{3}
$$

Indeed, in the rank-six case the finite image of $X$ is a divisor of class $k\mathcal O_{Q^4}(1)$, so $\phi_*[X]=ekH_{Q^4}$. On $Q^4$, both $c_2(U^*)H_{Q^4}^2$ and $c_2(T)H_{Q^4}^2$ have degree one, whereas $H_{Q^4}^4=2$. In the rank-five case $\phi_*[X]=eH_{Q^4}$, and the same intersection calculation applies.

Consequently both bundles have $s_3=0$ and $s_2H=d/2>0$. The primitive section lemma gives

$$
h^0(E)\le4,\qquad h^0(F)\le4.
\tag{4}
$$

Also $H^0(E^*)=H^0(F^*)=0$. For example, the injection $E^*\hookrightarrow\mathcal O_X^4$ takes any global section to a constant vector; a nonzero such section is nowhere zero. It would give a surjective quotient $E\to\mathcal O_X$ with line-bundle kernel, forcing $c_2(E)=0$, contrary to (3). Thus (2) actually gives $h^0(E)=h^0(F)=4$.

The cohomology of (2), strictness, and Serre duality now imply

$$
h^2(E)=h^1(E^*)=h^0(F)-4=0,\qquad h^3(E)=h^0(E^*)=0.
$$

Riemann–Roch for $E$, using its rank two, $c_1(E)=H$, $c_2(E)H=d/2$, and $c_3(E)=0$, is

$$
\chi(X,E)=\frac d6-\frac12c_2(E)H+\frac c{12}
=\frac{c-d}{12}.
$$

Since $\chi(E)=4-h^1(E)\le4$, this proves (1). It also shows $d\equiv0\pmod4$: the integral values of $\chi(E)$ and $r$ differ by $d/4$.

This proof makes no connectedness assertion about the zero curve of a spinor section. Such connectedness cannot simply be assumed when the bundle is pulled back by a finite map.

## Existence of low-rank quadrics

Let $I_2=H^0(\mathbf P^{r-1},\mathcal I_X(2))$. Riemann–Roch and Kodaira vanishing give

$$
h^0(X,2H)=d+2r,
\qquad
\dim I_2\ge\binom{r+1}{2}-d-2r.
$$

The projective variety of symmetric forms of rank at most six has codimension $(r-6)(r-5)/2$ in the projective space of all quadrics. Therefore the projective dimension theorem gives

$$
\dim\bigl(\mathbf P(I_2)\cap\{\operatorname{rank}\le6\}\bigr)
\ge4r-d-16=a-t
\tag{5}
$$

whenever the right side is nonnegative. A failure of quadratic normality only increases $\dim I_2$, so it causes no gap in this argument.

No nonzero quadric through $X$ has rank at most four. Every divisor in $|H|$ is integral, by primitive Picard rank one. A rank-four relation would be $s_1s_2=s_3s_4$ among four independent sections. Equality of the resulting sums of integral primitive divisors forces the factors to pair up, contradicting independence. For a rank-three relation $s_1s_2=s_3^2$, the same argument forces all three divisors equal. Rank one or two is impossible on an integral nondegenerate variety.

Thus (5) genuinely supplies rank-five or rank-six quadrics. Equation (1) proves that their vertices must meet $X$ throughout the large-degree strip.

## Remaining geometric gap

Projection from a vertex meeting $X$ is only rational. The spinor pullbacks may require reflexive extension, and the globally generated bundle sequences (2) do not automatically survive. The primitive zero-Segre lemma cannot be applied without those hypotheses.

Moreover, vertex intersection need not disappear after choosing a general quadric in a component. The [companion local-persistence analysis](rank-six-quadric-vertex-persistence.md) gives an actual mechanism keeping a clean vertex point on $X$ under rank-six deformations, together with a smooth Calabi–Yau example exhibiting a whole such component. A proof of unrestricted boundedness by this route must control those components or their sheaf defects; the dimension count (5) alone cannot produce a vertex-free quadric.

For a finite reduced vertex intersection, [the clean-vertex calculation](clean-vertex-spinor-defect.md) makes the defect exact. If its two local spinor types occur $n_+$ and $n_-$ times, then the reflexive hulls have $s_3(E)=n_+$, $s_3(F)=n_-$ and

$$
\chi(E)=\chi(F)=\frac{c-d}{12}+\frac{n_++n_-}{4}.
$$

Their canonical four sections have complementary skyscraper cokernels. Neither global generation of both hulls nor the zero-Segre vector-bundle hypothesis follows, so this exact formula does not extend (1) to the vertex-intersecting case.
