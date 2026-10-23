# Endpoint quadratic component isolation

Date: 2026-10-23. Status: new consequence of the degree-sensitive quadratic Hilbert bound and the established fourfold exclusion; pending separate mathematical review. No hypothesis on the dimension, degree, reducedness, or saturation of a general Artinian quadratic section is imposed.

## Result

Retain the nonfibred minimum-selector endpoint

$$
Z\subset\mathbf P^{b+3},\qquad b\ge242,\qquad
\operatorname{Hilb}(\mathbf C[Z],t)
=\frac{1+bt+(b+4)t^2+bt^3+t^4}{(1-t)^4}.
\tag{1}
$$

Let $Q(Z)$ be the scheme cut out by $I_Z(2)$. Then

$$
\boxed{
Q(Z)\text{ contains no nondegenerate integral variety of dimension at least four.}
}
\tag{2}
$$

Consequently

$$
\boxed{Z\text{ is a three-dimensional irreducible component of }Q(Z).}
\tag{3}
$$

Statement (3) concerns the reduced support. It permits a nonreduced $Z$-primary component and other components of different dimensions. In particular it does not assert purity, generic reducedness, or the absence of degenerate components.

## A degree-sensitive Hilbert bound

Let $W\subset\mathbf P^{n-1}$ be an integral nondegenerate variety of dimension $d$, degree $k$, and codimension $c=n-1-d$. Its general zero-dimensional linear section $\Gamma\subset\mathbf P^c$ consists of $k$ reduced points in linear general position. This follows by taking an integral general curve section and then a general hyperplane section in characteristic zero. Hence

$$
h_\Gamma(2)\ge\min\{k,2c+1\}.
\tag{4}
$$

For the elementary interpolation step, any subset of at most $2c+1$ points imposes independent conditions on quadrics: to separate one point, divide the others into two groups of at most $c$ and multiply hyperplanes through the two groups that avoid the marked point.

At each preceding integral hyperplane-section stage, multiplication by the hyperplane equation is injective in the coordinate ring. Passing to the saturated coordinate ring of the section can only decrease the Hilbert function. All the sections remain nondegenerate. Thus repeated first differences give

$$
\boxed{
h_W(2)\ge
dn-\frac{d(d-1)}2+\min\{k,2c+1\}.
}
\tag{5}
$$

This is also [Reid, *Quadrics through a canonical surface*, Proposition 1.4(i), pp. 4–5](https://mreid.warwick.ac.uk/Reprint/quads.pdf#page=4), written in coordinate-ring notation. It requires neither normality nor projective normality of $W$.

Using only $k\ge c+1$ in (5) yields the familiar minimum-degree Hilbert estimate

$$
h_W(2)\ge(d+1)n-\frac{d(d+1)}2.
\tag{6}
$$

## Every nondegenerate fourfold would have small degree

Equation (1) gives

$$
h_Z(2)=5b+14.
\tag{7}
$$

If $U\subset Q(Z)$ is an integral fourfold, then $I_Z(2)\subseteq I_U(2)$, and therefore

$$
h_U(2)\le h_Z(2).
\tag{8}
$$

Suppose that $U$ is nondegenerate in $\mathbf P^{b+3}$. Apply (5) with $n=b+4$, $d=4$, $c=b-1$, and $k=\deg U$:

$$
4b+10+\min\{k,2b-1\}
\le h_U(2)\le5b+14.
\tag{9}
$$

Since $2b-1>b+4$, equation (9) forces

$$
\boxed{\deg U\le b+4.}
\tag{10}
$$

The [nondegenerate fourfold exclusion](endpoint-quadratic-component-span.md#a-small-degree-nondegenerate-scroll) already proves that no such $U$ can occur: more precisely, every nondegenerate fourfold in $Q(Z)$ would have degree at least $\lfloor(6b-6)/5\rfloor+1>b+4$. That proof uses the genuine scroll bundle and a linear space of rank-at-most-four determinantal quadrics, retaining the possible incompleteness of the embedding.

Thus there is no nondegenerate integral fourfold anywhere in $Q(Z)$. The earlier finite-small-section assumption served to bound component degrees; (9) now supplies that bound directly for every nondegenerate fourfold.

## Higher dimension and isolation

Suppose $W\subset Q(Z)$ is nondegenerate of dimension $d\ge5$. The expression

$$
f(d)=(d+1)n-\frac{d(d+1)}2
$$

is increasing for $5\le d\le n-1$, since $f(d+1)-f(d)=n-d-1\ge0$. Equation (6) consequently gives

$$
h_W(2)\ge f(5)=6n-15=6b+9>5b+14=h_Z(2),
\tag{11}
$$

contrary to $I_Z(2)\subseteq I_W(2)$. This proves (2).

An irreducible component of $Q(Z)$ containing the nondegenerate threefold $Z$ is itself nondegenerate and has dimension at least three. By (2) its dimension is exactly three, so its reduced support equals $Z$. This proves (3), independently of any Artinian section hypothesis.

## Canonical surface consequence

Let $S\in|L|$ be general and let $\Sigma\subset\mathbf P^{b+2}$ be its canonical image, a general hyperplane section of $Z$. The established projective normality and Cohen–Macaulayness identify

$$
Q(\Sigma)=Q(Z)\cap\mathbf P^{b+2}.
\tag{12}
$$

Because $Z$ is a component and the hyperplane is general with respect to the finitely many other components, $\Sigma$ is an irreducible component of $Q(\Sigma)$. It follows from two primary surface results that

$$
\boxed{
S\text{ is not even and has no pencil of trigonal curves or plane quintic curves.}
}
\tag{13}
$$

Here an even surface means $w_2(S)=0$, equivalently that a line bundle $A$ satisfies $K_S=2A$. Indeed, $p_g(S)=b+3$, $q(S)=0$, and $K_S^2=3p_g(S)-3<4p_g(S)-12$. Konno's Theorem 8.4 would place an even surface in a three-dimensional component of its canonical quadratic hull. His Theorem 8.3 gives the same conclusion when the surface has a pencil whose general curve is trigonal or a plane quintic. The proof of the pencil statement allows base points to be resolved. Both conclusions contradict the preceding component statement. See [Konno, *Even canonical surfaces with small $K^2$, I*, Theorems 8.3–8.4, p. 143](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/5ACEB730F3B46DD0C71F1DA880875E40/S0027763000004347a.pdf/even-canonical-surfaces-with-small-k2-i.pdf#page=29).

The evenness hypothesis is not implied by adjunction $K_S=L|_S$ and is not being imposed on the endpoint. Statement (13) is a necessary restriction, not an elimination of all canonical surfaces with these invariants. No bound on $b$ or on the remaining component multiplicity is obtained.

## Every free high-Chern row

The component-isolation conclusion extends to every free high-Chern minimum selector. Assume

$$
V=L^3\ge730,\qquad c_2(X)L\ge2V,\qquad |L|\text{ free},
\qquad
j=\frac{c_2(X)L-2V}{4}\in\{0,\ldots,6\}.
\tag{14}
$$

Put $h^0(X,L)=b+4$ and $\delta=10-j\le10$. The established birationality makes the complete first image $Z_1\subset\mathbf P^{b+3}$ integral and nondegenerate. Since $V=3b+12-j$, one has $b\ge240$. Vanishing and Riemann–Roch give

$$
h_{Z_1}(2)\le h^0(X,2L)=V+2h^0(X,L)
=5b+20-j=5b+10+\delta.
\tag{15}
$$

Here the inequality is sufficient; equality, projective normality, and Cohen–Macaulayness of the first image are unnecessary. The [minimum-selector rank obstruction](rank-six-complete-base-selection-obstruction.md#a-minimum-movable-selector-has-no-rank-at-most-four) still says that $K=I_{Z_1}(2)$ contains no nonzero form of rank at most four.

If $U\subset Q(Z_1)$ is an integral nondegenerate fourfold of degree $k$, equations (5) and (15) yield

$$
4b+10+\min\{k,2b-1\}\le5b+10+\delta.
\tag{16}
$$

Because $2b-1>b+\delta$, this gives $k\le b+\delta$. In particular

$$
3k\le3b+3\delta\le4b-5.
\tag{17}
$$

The [fourfold scroll model](small-degree-fourfold-scroll-model.md) therefore supplies a birational model $\mathbf P_B(E)\to U$, with $E$ of rank four and generated by the ambient linear-form space $V_1$, where

$$
n:=\dim V_1=b+4,\qquad
g(B)\le k-b\le\delta,\qquad
e:=h^0(B,E)-n\le k-b\le\delta.
\tag{18}
$$

Choose a basepoint-free pencil $\langle f,g\rangle\subset H^0(B,M)$ of degree $d\le g(B)+1\le\delta+1$, and define

$$
T=\{s\in H^0(B,E\otimes M^{-1}):fs,gs\in V_1\}.
\tag{19}
$$

Twisting down by a divisor in $|M|$ loses at most $4d$ sections, and the two ambient-membership conditions lose at most $2e$ more. Thus $\dim T\ge n-e-4d$. Fixing a nonzero $s\in T$, the [determinantal construction](endpoint-quadratic-component-span.md#a-linear-space-of-determinantal-quadrics)

$$
t\longmapsto(fs)(gt)-(gs)(ft)
$$

has kernel $\mathbf Cs$ and gives a linear subspace $D_s\subset I_U(2)$ of rank-at-most-four forms, with

$$
\dim D_s\ge n-e-4d-1\ge b-1-5\delta.
\tag{20}
$$

By (6), $h_U(2)\ge5b+10$. Consequently

$$
\operatorname{codim}_{I_U(2)}K
=h_{Z_1}(2)-h_U(2)\le\delta.
\tag{21}
$$

Equations (20)–(21) force

$$
\dim(D_s\cap K)\ge b-1-6\delta>0,
\tag{22}
$$

contradicting the minimum-selector rank obstruction. Thus there is no nondegenerate integral fourfold in $Q(Z_1)$.

For a nondegenerate subvariety of dimension at least five, (11) gives the equally impossible inequality

$$
6b+9\le h_W(2)\le5b+10+\delta,
\tag{23}
$$

since $b>\delta+1$. Every component containing $Z_1$ is nondegenerate, so

$$
\boxed{
Z_1\text{ is a three-dimensional irreducible component of }Q(Z_1)
\text{ in every free high-Chern row.}
}
\tag{24}
$$

This extension uses only the upper quadratic Hilbert bound in (15), the genuine scroll model, and the rank obstruction. It imposes no normality or Cohen–Macaulay hypothesis on $Z_1$ and makes no claim about its remaining normalization defect.
