# Endpoint quadratic component span

Date: 2026-10-23. Status: proved linear-algebra restriction and small-degree nondegenerate-component exclusion under the established minimum-selector endpoint hypotheses; pending separate mathematical review. The results constrain extraneous fourfolds in the full quadratic hull without assuming that hull is pure or saturated.

## Result

Retain the nonfibred minimum-selector endpoint of [the projective-normality theorem](free-endpoint-projective-normality.md):

$$
Z\subset\mathbf P^{b+3},\qquad b\ge242,\qquad
\operatorname{Hilb}(\mathbf C[Z],t)
=\frac{1+bt+(b+4)t^2+bt^3+t^4}{(1-t)^4}.
\tag{1}
$$

Put $K=I_Z(2)$ and let $Q(Z)$ be the scheme cut out by $K$. If an integral fourfold $U\subset Q(Z)$ is degenerate in the ambient projective space, and its linear span is $\mathbf P^r$, then

$$
\boxed{3r<b+11,\qquad r\le\left\lfloor\frac{b+10}{3}\right\rfloor.}
\tag{2}
$$

In particular, a fourfold component in a hyperplane, or in any proper span larger than the bound in (2), is impossible. No assumption on $\deg U$, singularities of $U$, or other components of $Q(Z)$ is needed. The conclusion forces surviving degenerate fourfolds into relatively small spans; it does not force them to span the full ambient space or eliminate them.

There is also a degree restriction on the nondegenerate case:

$$
\boxed{
U\subset Q(Z)\text{ an integral nondegenerate fourfold}
\quad\Longrightarrow\quad
\deg U\ge\left\lfloor\frac{6b-6}{5}\right\rfloor+1\ge b+5.
}
\tag{2a}
$$

Consequently every integral fourfold in $Q(Z)$ of degree at most $b+4$ must be degenerate and satisfy (2). In particular this applies to every fourfold component when a general codimension-four section of the full quadratic scheme is finite of positive length at most $b+4$.

The geometric input beyond (1) is the established [minimum-selector relation obstruction](rank-six-complete-base-selection-obstruction.md#a-minimum-movable-selector-has-no-rank-at-most-four):

$$
K\text{ contains no nonzero quadratic form of rank at most four}.
\tag{3}
$$

## Quadratic Hilbert lower bound

An integral nondegenerate fourfold $U\subset\mathbf P^r$ satisfies

$$
h_U(2)\ge5r-5,
\tag{4}
$$

where $h_U$ denotes the homogeneous coordinate-ring Hilbert function, without assuming projective normality.

For completeness, take successive general hyperplane sections down to an integral curve and then a finite point scheme. The positive-dimensional sections are integral by Bertini. A hyperplane section of an integral projective variety is nondegenerate in that hyperplane: in the ideal-sheaf restriction sequence, the possible linear equations of the section inject into $H^1(\mathcal I_U)=0$, the latter vanishing following from $H^0(\mathcal O_U)=\mathbf C$. This applies at every positive-dimensional stage.

If $W'$ is such a hyperplane section of $W$, multiplication by its equation is injective in the coordinate ring of $W$, while passing to the saturated coordinate ring of $W'$ can only decrease its Hilbert function. Therefore

$$
h_W(2)\ge h_W(1)+h_{W'}(2).
\tag{5}
$$

The final point scheme $\Gamma\subset\mathbf P^{r-4}$ is nondegenerate, so $h_\Gamma(1)=r-3$. Its Hilbert function is nondecreasing, using a linear form avoiding its finite support as a nonzerodivisor, and hence $h_\Gamma(2)\ge r-3$. Applying (5) four times gives

$$
h_U(2)\ge(r+1)+r+(r-1)+(r-2)+(r-3)=5r-5.
\tag{6}
$$

## Low-rank family in the span ideal

Let $V$ be the ambient linear-form space, of dimension $n=b+4$. Let $L\subset V$ be the linear equations of the span of $U$, and write

$$
c=\dim L=n-r-1>0,\qquad J=L\cdot V\subset\operatorname{Sym}^2V.
\tag{7}
$$

The space $J$ is the quadratic part of the span ideal and has dimension $cn-\binom c2$.

For $c\ge2$, the rank-at-most-four locus in $\mathbf P(J)$ has a closed irreducible subvariety of dimension

$$
2n+2c-6.
\tag{8}
$$

Indeed, consider the projective incidence bundle

$$
\mathcal E=\{(W,[q]):W\in\operatorname{Gr}(2,L),\ q\in W\cdot V\}.
\tag{9}
$$

Its fibre has dimension $2n-2$, since $\dim(W\cdot V)=2n-1$, and its base has dimension $2c-4$. Every form in its image is expressible as $q=\ell_1m_1+\ell_2m_2$, and therefore has rank at most four.

The map $\mathcal E\to\mathbf P(J)$ is generically one-to-one. Choose $m_1,m_2$ with linearly independent classes modulo $L$, which is possible since $\dim(V/L)=r+1\ge5$. For a general such form, its support, meaning the image of its symmetric linear map $V^*\to V$, is

$$
\operatorname{Supp}(q)=\langle\ell_1,\ell_2,m_1,m_2\rangle,
\qquad
\operatorname{Supp}(q)\cap L=W.
\tag{10}
$$

If the same rank-four form belongs to $W'\cdot V$ for a two-plane $W'\subset L$, rank four forces $W'\subset\operatorname{Supp}(q)$. Equation (10) then gives $W'=W$. Thus the image has the full dimension of $\mathcal E$, proving (8). The image is closed because the incidence bundle is projective.

## Dimension obstruction

Since $K\subset I_U(2)$ and $J\subset I_U(2)$, elementary linear algebra gives

$$
\begin{aligned}
\operatorname{codim}_J(K\cap J)
&\le\dim I_U(2)-\dim K\\
&=h_Z(2)-h_U(2).
\end{aligned}
\tag{11}
$$

Equation (1) gives $h_Z(2)=5b+14=5n-6$. Using (4) and $r=n-c-1$, we obtain

$$
\operatorname{codim}_J(K\cap J)\le5c+4.
\tag{12}
$$

If $c=1$, all nonzero forms in $J$ have rank at most two. Thus (3) gives $K\cap J=0$, and (12) would say $n=\dim J\le9$, contrary to $n\ge246$.

Suppose $c\ge2$. A projective linear subspace of codimension at most $5c+4$ meets every projective variety of dimension at least $5c+4$ in the same projective space. Applying this to (8), (12) and $\mathbf P(K\cap J)$ would produce a forbidden form in (3) if

$$
2n+2c-6\ge5c+4.
\tag{13}
$$

Consequently $2n-10<3c$. Substitution of $c=n-r-1$ yields $3r<n+7=b+11$, proving (2).

## A small-degree nondegenerate scroll

Suppose now that $U\subset Q(Z)$ is a nondegenerate integral fourfold of degree $k\le b+4=n$. The [small-degree fourfold scroll lemma](small-degree-fourfold-scroll-model.md) proves that there is a smooth curve $B$ of genus at most four and a rank-four vector bundle $E$, generated by the ambient linear-form space $V$, with a birational morphism

$$
\mathbf P_B(E)\longrightarrow U,
\qquad \mathcal O_{\mathbf P(E)}(1)=\text{pullback of }\mathcal O_U(1),
\qquad \deg E=k.
\tag{14}
$$

This statement allows singular and nonnormal $U$ and an incomplete embedding. Its geometric proof uses the Ciliberto–Russo surface theorem, a codimension-two linear-section incidence calculation, and the dimension-four case of Segre's covering-line theorem. The latter is stated for all integral varieties in [Mezzetti–Portelli, *On threefolds covered by lines*, introduction, page 2](https://arxiv.org/pdf/math/0003213#page=2): maximal covering line-family dimension five forces a fourfold to be a quadric or a scroll in three-planes, while dimension six forces a linear fourfold. Nondegeneracy in the present ambient space excludes the linear and quadric cases.

Write $e=h^0(B,E)-n\ge0$ for the deficiency of the ambient system. Since $E$ is globally generated, three general global sections are everywhere independent on the curve and give an exact sequence

$$
0\longrightarrow\mathcal O_B^{\oplus3}
\longrightarrow E\longrightarrow\det E\longrightarrow0.
\tag{15}
$$

Indeed, the rank-drop condition for three sections of a generated rank-four bundle has codimension two, so a general choice avoids it on the one-dimensional base. The elementary bound $h^0(B,D)\le\deg D+1$ for an effective line bundle implies

$$
h^0(B,E)\le3+h^0(B,\det E)\le k+4\le n+4,
\qquad 0\le e\le4.
\tag{16}
$$

Choose a basepoint-free pencil $\langle f,g\rangle\subset H^0(B,M)$ of degree

$$
1\le d=\deg M\le g(B)+1\le5.
\tag{17}
$$

Such a pencil follows from Riemann–Roch applied to an effective divisor of degree $g(B)+1$, followed by removal of the fixed divisor and choice of a general two-dimensional generating subspace. Define

$$
T=\{s\in H^0(B,E\otimes M^{-1}):fs\in V,\ gs\in V\}.
\tag{18}
$$

Twisting down by an effective divisor in $|M|$ loses at most $4d$ sections of $E$. The two conditions in (18) impose at most $2e$ further linear conditions. Hence

$$
\dim T\ge h^0(B,E)-4d-2e=n-e-4d\ge n-24.
\tag{19}
$$

This is the step retaining the possible incompleteness of the embedding; one cannot assume all products $fs$ and $gs$ belong to the ambient system without imposing (18).

## A linear space of determinantal quadrics

Fix a nonzero $s\in T$. For $t\in T$, set

$$
q_t=(fs)(gt)-(gs)(ft)\in\operatorname{Sym}^2V.
\tag{20}
$$

The form $q_t$ vanishes on every ruling three-plane of $U$, because on a fibre the scalar factors $f$ and $g$ are the same in both terms. Thus $q_t\in I_U(2)$. Its rank is at most four.

The linear map $T\to I_U(2)$ defined by (20) has kernel exactly $\mathbf C s$. To see this, the forms $a=fs$ and $b=gs$ are linearly independent: any linear relation would give a relation between the independent sections $f,g$ after multiplication by the nonzero vector-bundle section $s$. If $q_t=0$, unique factorization in the polynomial ring $\operatorname{Sym}V$ applied to $a(gt)=b(ft)$ gives $ft=\lambda a$ and $gt=\lambda b$ for a scalar $\lambda$. Multiplication by the nonzero section $f$ is injective on vector-bundle sections, so $t=\lambda s$.

Consequently $I_U(2)$ contains a linear subspace $D_s$ consisting entirely of forms of rank at most four, with

$$
\dim D_s=\dim T-1\ge n-25=b-21.
\tag{21}
$$

Applying (4) to the now nondegenerate $U\subset\mathbf P^{b+3}$ gives $h_U(2)\ge5b+10$. Since $K\subset I_U(2)$ and $h_Z(2)=5b+14$,

$$
\operatorname{codim}_{I_U(2)}K
=h_Z(2)-h_U(2)\le4.
\tag{22}
$$

Equations (21)–(22) force $\dim(D_s\cap K)\ge b-25>0$. This contradicts (3) and proves the small-degree exclusion.

The same proof gives the quantitative bound in (2a). Suppose instead that

$$
5k\le6b-6.
\tag{23}
$$

For $b\ge242$, this implies $3k\le4b-5$, so the general form of the linked scroll lemma applies and gives $g(B)\le k-b$. Equations (16)–(19), without specializing $k$ or the genus, become

$$
e\le k-b,\qquad d\le k-b+1,\qquad
\dim T\ge n-5(k-b)-4.
\tag{24}
$$

The determinant construction therefore gives

$$
\dim D_s\ge n-5(k-b)-5=6b-5k-1\ge5.
\tag{25}
$$

Its intersection with $K$ is nonzero by (22), again contradicting (3). Thus (23) is impossible, which is exactly (2a).

## Relation to the saturation obstruction

The [quadratic saturation obstruction](endpoint-quadratic-saturation-obstruction.md) proves that a sufficiently small finite general quadratic section must retain irrelevant torsion. It thereby excludes lifting a saturated small point ring to a pure fourfold hull. The present result applies directly to the full hull and constrains its possible extraneous fourfolds even when that torsion is present and purity fails.

The small-degree nondegenerate case is now excluded by (2a); degenerate fourfolds within the bound (2), as well as nondegenerate fourfolds of larger degree, remain possible. Neither these results nor their combination with the saturation obstruction bounds $b$ or proves an absolute Hodge-number bound.

## Intersection with the endpoint

Every degenerate fourfold $U\subset Q(Z)$ has

$$
\dim(U\cap Z)\le1.
\tag{26}
$$

Indeed, the [minimum-selector divisor restriction](free-endpoint-projective-normality.md#divisorial-normalization-is-excluded) says that every prime surface $D\subset Z$ has at most one independent ambient linear equation, so its span has dimension at least $b+2$. If $U\cap Z$ contained such a surface, its span would lie inside the span of $U$, whose dimension is at most $\lfloor(b+10)/3\rfloor<b+2$ by (2), a contradiction. The three-dimensional possibility is also impossible because $Z$ is nondegenerate and $U$ is degenerate.

Consequently a general double-hyperplane curve of $Z$ is disjoint from the surface sections of all degenerate fourfold components of $Q(Z)$: their finitely many intersections with $Z$ have dimension at most one, and two general hyperplanes avoid them. This is a separation statement inside a general linear section of the quadratic hull. It does not establish a connectedness theorem for that hull.
