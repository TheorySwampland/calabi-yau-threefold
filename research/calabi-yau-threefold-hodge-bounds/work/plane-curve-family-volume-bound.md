# Plane-curve family and actual volume

Date: 2026-10-25. Status: new structural volume criterion, pending separate mathematical review. A six-dimensional covering family of distinct plane-image curves forces the birational first image to span at most $\mathbf P^4$, and therefore bounds the actual nef polarization's volume by $30$. The genus-five edge of the free-double incidence argument produces such a family.

## Result

Let $X$ be a smooth projective Calabi–Yau threefold, and let $H$ be an integral nef-big divisor whose complete first system defines a birational rational map

$$
\phi_H:X\dashrightarrow Z\subset\mathbf P^{r-1},
\qquad r=h^0(X,H).
\tag{1}
$$

Suppose $X$ has an algebraic covering family of distinct integral curves of dimension at least six, such that the $\phi_H$-image of a general curve is an integral curve spanning a projective plane. Then

$$
\boxed{r\le5,\qquad H^3\le30.}
\tag{2}
$$

The image curves may be singular and their degrees are unrestricted. Freeness of $|H|$, minimum volume, and a small full-ring contraction are not needed for this criterion. The general curves meet the open set where $\phi_H$ is an isomorphism, so their image family is still a family of distinct curves with the same dimension.

## A geometric span bound

We prove the relevant statement for an arbitrary integral nonuniruled threefold

$$
Z\subset\mathbf P^N
\tag{3}
$$

whose image is nondegenerate. Let $B$ be a reduced irreducible family of distinct integral curves $\Gamma_b$ spanning planes $\Lambda_b$, and suppose the curves cover $Z$. We may work on dense open subsets of the curve and plane parameter spaces throughout.

The general $\Lambda_b$ is not contained in $Z$. Otherwise the planes themselves would cover $Z$, making it uniruled. Consequently $\Gamma_b$ is one of the finitely many integral curve components of the proper plane section $Z\cap\Lambda_b$. In particular, the span map from $B$ to the Grassmannian of planes has finite general fibers.

Mark three noncollinear points on $\Gamma_b$. The resulting incidence variety has dimension $\dim B+3$, and evaluation gives a map

$$
\alpha:\{(b,p,q,s):p,q,s\in\Gamma_b
\text{ are noncollinear}\}
\longrightarrow Z^3.
\tag{4}
$$

Its fibers are finite: the three image points determine their plane, and that plane has only finitely many integral curve components in its intersection with $Z$. Distinct curves are counted only once in $B$. If one uses normalizations to construct the marked incidence, the finitely many choices of preimages do not change this conclusion.

Since $\dim Z^3=9$, it follows that

$$
\dim B\le6.
\tag{5}
$$

If $\dim B\ge6$, equality holds and (4) is dominant. Therefore the plane through three general points $p,q,s$ of $Z$ contains an integral nonlinear curve of $Z$ passing through those points.

Project from the first general point:

$$
\pi_p:Z\dashrightarrow Z_p\subset\mathbf P^{N-1}.
\tag{6}
$$

The projection has three-dimensional image. Indeed, a positive-dimensional general fiber is contained in a line through $p$, and its closure is that line. Such fibers would cover $Z$ by rational curves, contrary to nonuniruledness.

For two further general points $q,s$, the curve supplied by (4) projects nonconstantly from its plane onto the line joining $\pi_p(q)$ and $\pi_p(s)$. It is not contained in a line through $p$, because it spans a plane. Its projected image is therefore dense in that joining line, and closedness of $Z_p$ gives

$$
\overline{\pi_p(q)\pi_p(s)}\subset Z_p.
\tag{7}
$$

The points $\pi_p(q),\pi_p(s)$ are general points of $Z_p$. Thus $Z_p$ contains the joining line of two general points. Taking closures gives the same property for all pairs, and iterating the operation shows that $Z_p$ equals its linear span. Projection of the nondegenerate $Z$ from $p$ remains nondegenerate, so this span is $\mathbf P^{N-1}$. Hence

$$
N-1=\dim Z_p=3,\qquad N=4.
\tag{8}
$$

This proves the geometric span assertion. It uses no smoothness or normality of the first image.

Apply it to (1). The image is nonuniruled because it is birational to $X$, and it is nondegenerate because the system is complete. Hence $r\le5$. Nef-big vanishing, Riemann–Roch, and nonnegativity of the Chern pairing give

$$
r=\frac{H^3}{6}+\frac{c_2(X)H}{12},
\qquad c_2(X)H\ge0,
\qquad H^3\le6r\le30.
\tag{9}
$$

This proves (2) for the original divisor $H$, rather than for a substituted polarization on a curve parameter space.

## The genus-five edge produces the family

Retain the actual minimum-selector interface of [low-genus exclusion on a free double](free-double-low-genus-exclusion.md): the full-ring contraction is small, $|2H|$ is free, $|H|$ is birational, and $V=H^3\ge730$. Then $r\ge122$.

Suppose an integral curve of normalization genus five occurs on a very general $T\in|2H|$. Choose an incidence component dominating $|2H|$ and let $W$ parametrize its distinct image curves on $X$.

The family cannot sweep a fixed divisor: the [prime-trace genus bound](free-multiple-prime-trace-genus.md#result) would give $5\ge r-4$. Nor can it sweep a fixed curve, since the system is free. Thus it covers $X$.

Let $\mu_2$ denote the rank of restriction of $H^0(X,2H)$ to a general normalized curve. Dominance of the containment incidence, the covering-family dimension bound, and the six-product restriction bound give

$$
6\le\mu_2\le\dim W\le g+1=6.
\tag{10}
$$

In particular, $\dim W=\mu_2=6$. Write

$$
s=\operatorname{rank}\bigl(H^0(X,H)\longrightarrow H^0(C,H|_C)\bigr).
\tag{11}
$$

Here $C$ denotes the normalization. The restricted rational map is birational onto a positive-genus curve, so $s\ge3$. The elementary product-space bound gives $\mu_2\ge2s-1$: choose a basis with strictly increasing vanishing orders at a point; the products of the first basis vector with every vector, followed by the products of the last vector with every vector except the first, have $2s-1$ distinct vanishing orders. Therefore (10) implies $s=3$.

The general first image of the curves in $W$ thus spans a plane. The six-dimensional family covers $X$, so the criterion (2) gives $V\le30$, a contradiction. Together with the previous exclusion through genus four, this proves

$$
\boxed{g(C^\nu)\ge6
\quad\text{for every integral curve }C\subset T
\text{ on a very general free double in the actual interface}.}
\tag{12}
$$

The substantive new implication is (2): an actual large family of plane-image curves bounds the ambient first-system dimension and the original volume. The genus-five incidence argument supplies such a family under the contrary hypothesis. The argument does not produce such a family from arbitrary curves of higher genus, and it does not yet produce a nef competitor or resolve the general volume problem.
