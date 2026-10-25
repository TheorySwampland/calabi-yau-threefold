# Rank-eight conductor interpolation barrier

Date: 2026-10-25. Status: new normalization and intersection deductions, pending separate mathematical review. In the actual minimum-selector sector, the quadratic double-pair charge forces both a large positive-twist cohomology defect of the projected image and a growing degree for any conductor system with finite base. Conversely, bounded conductor degree and bounded fiber cardinality give an explicit volume bound. Neither bound on the conductor is asserted to follow from expected dimension of the relation scheme.

## Scope

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model. Let $H$ be its actual minimum positive integral movable-volume selector, and assume that $H$ itself is very ample. Eight independent sections give a morphism

$$
f:X\longrightarrow Q^6\subset\mathbf P^7,
\qquad f^*\mathcal O_{Q^6}(1)=\mathcal O_X(H).
\tag{1}
$$

Assume that $f$ is an immersion and that every two distinct branches at an image point meet transversely. It is finite, because $H$ is ample. The accepted [double-pair argument](rank-eight-secant-multiplication-defect.md#the-double-pair-charge) makes $f$ generically one-to-one, and its multiple image points are finite. Write $Y=f(X)$ with its reduced structure. Thus $f:X\to Y$ is the normalization.

Set

$$
V=H^3,\qquad c=c_2(X)H,\qquad
\ell=\left\lceil\frac{3V}{16}\right\rceil,\qquad
D_V=\ell(V-\ell)-12V.
\tag{2}
$$

If a multiple image point $p$ has $r_p$ preimages, put

$$
\delta=\sum_p\binom{r_p}{2},\qquad
Z=\left(f^{-1}\{p:r_p\ge2\}\right)_{\mathrm{red}},\qquad
s=\operatorname{length}Z=\sum_p r_p.
\tag{3}
$$

The minimum-selector ruling floor and immersed self-intersection calculation give

$$
\boxed{\delta\ge D_V\ge\frac{39}{256}V^2-12V.}
\tag{4}
$$

Every statement below retains these hypotheses. In particular, no selection of such an immersion from an arbitrary relation component is assumed.

## The normalization quotient

There is an exact sequence on $Y$

$$
0\longrightarrow\mathcal O_Y\longrightarrow f_*\mathcal O_X
\longrightarrow\mathcal Q\longrightarrow0,
\qquad \eta=\operatorname{length}\mathcal Q.
\tag{5}
$$

The quotient has finite support. At a point with exactly two transverse branches, the completed local ring is the fiber product of the two smooth local rings over their common residue field. Consequently its normalization quotient has length one. If all multiple fibers have cardinality two, then

$$
\boxed{\eta=\delta,\qquad s=2\delta.}
\tag{6}
$$

For a higher multiple fiber, equality between normalization length and unordered pair count is not used. Evaluation of the normalized local ring at the $r_p$ preimages maps the original local ring to the diagonal copy of $\mathbf C$. It therefore induces a surjection from the local normalization quotient onto $\mathbf C^{r_p}/\mathbf C$. If every fiber has cardinality at most $m$, with $m\ge2$, then

$$
\eta\ge\sum_p(r_p-1)\ge\frac{2\delta}{m},
\qquad
s\ge\frac{2\delta}{m-1}.
\tag{7}
$$

The second inequality follows from $r_p(r_p-1)\le(m-1)r_p$. These estimates apply without identifying the entire local conductor algebra at a higher multiple point.

Strictness, Kodaira vanishing and Serre duality give $H^1(X,tH)=H^2(X,tH)=0$ for every integer $t$. Twisting (5), using the projection formula and taking cohomology gives the exact interpolation identity

$$
\boxed{
h^1(Y,\mathcal O_Y(t))
=\eta-\operatorname{rank}\gamma_t,
\qquad
\gamma_t:H^0(X,tH)\longrightarrow H^0(Y,\mathcal Q(t)).
}
\tag{8}
$$

The target always has dimension $\eta$, and $\ker\gamma_t=H^0(Y,\mathcal O_Y(t))$. In particular,

$$
h^1(Y,\mathcal O_Y(t))=\eta\quad(t\le0),\qquad
H^2(Y,\mathcal O_Y(t))=0\quad(t\in\mathbf Z).
\tag{9}
$$

For $t=0$, the map from constants to the normalization quotient is zero; for $t<0$, both spaces of sections of the ample negative twist vanish.

## Positive-twist obstruction

Four general linear coordinates on $Y$ have no common zero and define a finite surjective map to $\mathbf P^3$. Their degree-$k$ polynomials give $\binom{k+3}{3}$ independent sections of $\mathcal O_Y(k)$. For $k\ge1$, Riemann–Roch and vanishing on $X$ therefore give

$$
\operatorname{rank}\gamma_k
\le \frac{k^3V}{6}+\frac{kc}{12}-\binom{k+3}{3}.
\tag{10}
$$

Together with (4), (7) and (8), this yields

$$
\boxed{
h^1(Y,\mathcal O_Y(k))
\ge\frac{2D_V}{m}
-\frac{k^3V}{6}-\frac{kc}{12}+\binom{k+3}{3}.
}
\tag{11}
$$

For only double fibers, take $m=2$. Thus if $c/V$ is bounded and $V$ grows, every fixed positive twist retains a quadratic cohomology defect. For example, if $c\le CV$ and $H^1(Y,\mathcal O_Y(k))=0$, then dropping the positive binomial term gives the explicit necessary bound

$$
\boxed{
V\le\frac{256}{39}
\left(12+\frac{mk^3}{12}+\frac{mCk}{24}\right).
}
\tag{12}
$$

This is a bounded-volume sector under a stated vanishing condition, not a proof of that condition.

There is an exact interpretation in terms of the regularity of the structure sheaf. Let $t_0$ be the first nonnegative integer for which $\gamma_{t_0}$ is surjective, taking $t_0=0$ if $\mathcal Q=0$. Such a degree exists by Serre vanishing. Choose a linear coordinate that does not vanish at any point of $\operatorname{Supp}\mathcal Q$. Multiplication by it is invertible on the quotient, so surjectivity persists in every degree at least $t_0$. Since $H^3(Y,\mathcal O_Y(t))=H^3(X,tH)$, the definition of Castelnuovo–Mumford regularity gives

$$
\boxed{\operatorname{reg}\mathcal O_Y=\max\{4,t_0+1\}.}
\tag{13}
$$

Indeed the degree-two cohomology vanishes identically, whereas $H^3(X,tH)$ vanishes exactly for positive $t$. Applying (10) at $t_0$, and discarding its positive binomial correction, shows that

$$
t_0^3+\frac{c}{2V}t_0
\ge\frac{117}{64m}V-\frac{144}{m}.
\tag{14}
$$

For $t_0=0$, there are no multiple fibers and the accepted embedding bound $V\le75$ applies. The right side of (14) is then nonpositive, so (14) still holds. For fixed $m$ and bounded $c/V$, an unbounded sequence in this sector would force $\operatorname{reg}\mathcal O_Y$ to grow at least on the order of $V^{1/3}$.

## A finite-base conductor system bounds volume

Suppose that, for some integer $k\ge1$, the linear system

$$
\left|\mathcal I_Z\otimes\mathcal O_X(kH)\right|
\tag{15}
$$

is nonempty and has finite base locus. Three general members meet properly in a zero-dimensional scheme of total length $k^3V$. Every point of the reduced scheme $Z$ belongs to this intersection. Hence

$$
s\le k^3V,\qquad
\boxed{\delta\le\frac{m-1}{2}k^3V.}
\tag{16}
$$

Combining this geometric upper bound with the actual minimum-selector lower bound gives

$$
\boxed{
V\le\frac{128}{39}(m-1)k^3+\frac{3072}{39}.
}
\tag{17}
$$

The sharper integral test is $2D_V\le(m-1)k^3V$. For only double fibers and $k=1$, (17) first gives $V\le82$; the sharper test excludes $V=81,82$, because then $\ell=16$ and $2D_V>V$. Thus this sector has $V\le80$.

This is genuinely a conductor-generation interface. Let $\mathfrak c=\operatorname{Ann}_{\mathcal O_Y}\mathcal Q$ be the conductor ideal. If the pullback conductor ideal $(\mathfrak c\mathcal O_X)(kH)$ is globally generated, its generators vanish at every point of $Z$ and have no base outside $Z$. They therefore supply a system as in (15). Generation of $\mathfrak c(k)$ on $Y$ is also sufficient after pullback. With only transverse double fibers, $\mathfrak c\mathcal O_X=\mathcal I_Z$.

Conversely, define $\kappa$ to be the least positive degree for which (15) has finite base. Such a degree exists. Equations (4) and (16) give

$$
\boxed{
\kappa^3\ge\frac{39}{128(m-1)}V-\frac{24}{m-1}.
}
\tag{18}
$$

Thus bounded fiber cardinality and unbounded actual minimum volume force every conductor system of fixed degree to be empty or to retain a positive-dimensional base locus. This locates a geometric obstruction beyond simply counting the double pairs.

## The remaining input

The full section ring $R=\bigoplus_{t\ge0}H^0(X,tH)$ and the projected coordinate subalgebra $B=\mathbf C[W]$ must be distinguished. Cohen–Macaulay or Gorenstein properties of $R$, and generation of $R$ as a $B$-module in bounded degree, do not by themselves establish surjectivity of $\gamma_k$, bounded regularity of $\mathcal O_Y$, or a finite-base conductor system in bounded degree. Moreover $B_k$ need not equal $H^0(Y,\mathcal O_Y(k))$ at an individual small degree; (8) uses the latter space exactly.

A useful next input would therefore be either a fixed-degree interpolation theorem for the normalization quotient or a bounded-degree conductor system with no base curve, derived from the actual minimum property or the special rank-eight relation. Formula (17) gives the quantitative outcome of the second input. No such production theorem has been proved here, and isolated nonnormal identifications are not treated as normal conifold singularities.
