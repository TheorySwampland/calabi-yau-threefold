# Singularity forced in the section-zero residual

Date: 2026-10-14. Status: two proved restrictions within the residual ample-bundle configuration, pending independent review. Neither restriction eliminates a singular, excess-dimensional zero scheme or a generically nonreduced expected-dimensional zero scheme.

## Setup and result

Use the configuration of [the section-zero residual](ample-bundle-excess-two-section-zero-residual.md). Thus $Y$ is a smooth complex Fano variety of odd dimension $n=r+3\ge11$, with

$$
\operatorname{Pic}(Y)=\mathbf Z[H],\qquad
-K_Y=\frac{n-1}{2}H,\qquad
\iota_Y=n-1.
$$

The bundle $E$ is ample of rank $r$, with $\det E=-K_Y$. There is a nonzero section

$$
t\in H^0(Y,E(-H)),\qquad Z=Z(t),
$$

whose nonempty zero scheme has no divisor component. Every component has dimension between $3$ and $n-2$. The established nef comparison says that $2\xi-p^*H$ is nef on $\mathbf P_Y(E)$, where $\xi$ is the quotient tautological class.

The new conclusions are:

* $Z$ has no smooth connected component. In particular, the entire zero scheme cannot be smooth, including when it has excess dimension.
* If $\dim Z=3$, then $Z$ is a local complete intersection but cannot be reduced. Since it is Cohen–Macaulay, it must be nonreduced at the generic point of at least one irreducible component.

Here “smooth connected component” refers to the scheme structure induced by the zero section. A smooth reduced support with a thickening is not excluded by the first assertion. No assertion is made that every irreducible component of $Z_{\mathrm{red}}$ must be singular.

## A smooth zero component would have codimension two

Suppose that $S$ is a smooth connected component of $Z$, of dimension $k$ and codimension $c=n-k$. Set $q=r-c=k-3$. Smoothness as a zero scheme gives an exact sequence of vector bundles

$$
0\longrightarrow N_{S/Y}\longrightarrow E(-H)|_S
\longrightarrow R\longrightarrow0,
\qquad \operatorname{rk}R=q.
\tag{1}
$$

Indeed the components of $t$ generate the ideal of $S$ near $S$, so their classes surject onto its conormal bundle. Dualizing gives (1). If $q=0$, take $\det R=\mathcal O_S$.

The bundle $R(H)$ is a quotient of the ample bundle $E|_S$, hence is ample when $q>0$. Adjunction and (1) give

$$
-K_S=cH|_S+\det R(H).
\tag{2}
$$

In particular $S$ is Fano. Any rational curve $B\subset S$ satisfies $H\cdot B\ge2$, because its image is a rational curve in $Y$ and $\iota_Y=n-1=2i_Y$. On its normalization, ampleness gives $\det R(H)\cdot B\ge q$. Therefore

$$
\iota_S\ge2c+q=2c+k-3.
$$

The usual bound $\iota_S\le k+1$ forces $c\le2$. Since $Z$ has no divisor component, $c=2$, and equality forces $\iota_S=k+1$. The projective-space characterization of Cho–Miyaoka–Shepherd-Barron gives

$$
S\simeq\mathbf P^k,\qquad k=n-2\ge9.
\tag{3}
$$

The exact pseudoindex form used here, as well as the upper bound, is recorded in [Watanabe, introduction and Theorem 2.4(i)](https://arxiv.org/pdf/2309.03438). No identification of index and pseudoindex on $Y$ is used.

Write $H|_S=\mathcal O_{\mathbf P^k}(a)$. A line in $S$ is a rational curve in $Y$, so $a\ge2$. Evaluating (2) on a line and using $q=k-3$ gives

$$
k+1=2a+\deg\det R(H)\ge2a+k-3.
$$

Consequently $a=2$ and $\det R(H)=\mathcal O(q)$. An ample rank-$q$ bundle with this determinant restricts to $\mathcal O(1)^{\oplus q}$ on every line; therefore

$$
R(H)=\mathcal O(1)^{\oplus q},\qquad
\det N_{S/Y}=\mathcal O.
\tag{4}
$$

For completeness, the equal-splitting assertion needs no classification theorem. Twist by $\mathcal O(-1)$, blow up one point of $\mathbf P^k$, and use the projection to $\mathbf P^{k-1}$. The pulled-back bundle is trivial on every fiber of this $\mathbf P^1$-bundle, so it descends by cohomology and base change. Its restriction to the exceptional section is the fixed fiber at the blown-up point, hence is trivial. Descent and pushforward to $\mathbf P^k$ give triviality of the original twist.

## The codimension-two case contradicts intersection positivity

Let $h=c_1(\mathcal O_{\mathbf P^k}(1))$ and $N=N_{S/Y}$. Since $H|_S=\mathcal O(2)$, the nef comparison makes

$$
B=E|_S\otimes\mathcal O(-1)
$$

nef. Twisting (1) by $\mathcal O(1)$, and using (4), gives

$$
0\longrightarrow N(1)\longrightarrow B
\longrightarrow\mathcal O^{\oplus q}\longrightarrow0.
\tag{5}
$$

The kernel of a trivial vector bundle quotient of a nef bundle is nef. One can check this on any smooth projective curve: a negative-degree quotient line bundle of the kernel would, by pushout, give a vector bundle quotient of the original nef bundle whose determinant has negative degree. This contradicts nefness of its determinant.

Thus $N(1)$ is a nef rank-two bundle on $\mathbf P^k$, with $c_1=2h$. [Ohno, Theorem 6.5](https://arxiv.org/pdf/1409.4191) gives

$$
N(1)=\mathcal O(2)\oplus\mathcal O
\quad\text{or}\quad
N(1)=\mathcal O(1)^{\oplus2}.
\tag{6}
$$

Here is the exclusion of the other cases of that theorem. Its three additional quotient presentations have total Chern classes

$$
\frac{1+h}{1-h},\qquad
\frac1{(1-h)^2},\qquad
\frac1{1-2h}.
$$

Their third Chern classes are respectively $2h^3$, $4h^3$, and $8h^3$, impossible for a rank-two bundle on $\mathbf P^k$ with $k\ge9$. The last exceptional case of the theorem occurs only on $\mathbf P^3$.

It follows that $N=\mathcal O(1)\oplus\mathcal O(-1)$ or $N=\mathcal O^{\oplus2}$, and hence

$$
\int_Y[S]^2H^{n-4}
=\int_Sc_2(N)(2h)^{n-4}
\in\{-2^{n-4},0\}.
\tag{7}
$$

The equality is the self-intersection formula for a smooth codimension-two subvariety.

On the other hand this intersection number is strictly positive. Since $Y$ is Fano, $H^{2,0}(Y)=0$, and since $\rho_Y=1$, $H^2(Y,\mathbf R)=\mathbf R[H]$. The Lefschetz decomposition of $\alpha=[S]\in H^{2,2}(Y,\mathbf R)$ is therefore

$$
\alpha=aH^2+\alpha_{\mathrm{prim}}.
$$

The two summands are orthogonal for the form $\int_Y(-)(-)H^{n-4}$. Hodge–Riemann gives positivity on the real primitive $(2,2)$ part, while $\int_YH^n>0$. Since $[S]\ne0$, this yields

$$
\int_Y[S]^2H^{n-4}>0,
$$

contradicting (7). The precise Lefschetz and sign statements are [Voisin, §2.2, Theorems 2.11–2.12](https://www.cmls.polytechnique.fr/perso/voisin/Articlesweb/template.pdf). This proves the first assertion.

## A reduced expected-dimensional zero scheme is impossible

Now assume only $\dim Z=3$. Every irreducible component has codimension $r$. Since the ideal is locally generated by $r$ functions in the smooth ambient variety, those generators form a regular sequence. Thus $Z$ is a pure three-dimensional Gorenstein local complete intersection and

$$
\omega_Z\simeq
(K_Y\otimes\det E(-H))|_Z
\simeq\mathcal O_Z(-rH).
\tag{8}
$$

Suppose for contradiction that $Z$ is reduced. Write its normalization as a disjoint union

$$
\nu:\coprod_{j=1}^sN_j\longrightarrow Z,
\qquad H_j=\nu^*H|_{N_j},\qquad d_j=H_j^3\ge1,
\qquad d=\sum_jd_j.
$$

The normalization is finite and birational on each irreducible component. There is an exact sequence

$$
0\longrightarrow\mathcal O_Z\longrightarrow
\nu_*\mathcal O_{\coprod N_j}\longrightarrow Q\longrightarrow0,
$$

where $\dim\operatorname{Supp}Q\le2$. Write

$$
\chi(Q(tH))=\frac e2t^2+O(t),\qquad e\ge0;
$$

when the support has dimension at most one, set $e=0$.

Put $P_Z(t)=\chi(Z,\mathcal O_Z(tH))$. Serre duality and (8) imply $P_Z(t)=-P_Z(-r-t)$. Since its leading coefficient is $d/6$, comparison of the quadratic coefficient gives

$$
P_Z(t)=\frac d6t^3+\frac{rd}{4}t^2+O(t).
\tag{9}
$$

Define the sectional genus by the Hilbert polynomial in the rising-factorial basis, as in [Höring, introduction and Theorem 1.1](https://math.univ-cotedazur.fr/~hoering/articles/a12-sect-genus.pdf). Formula (9) gives

$$
g(Z,H)=1-\frac{(r-2)d}{2}.
$$

Comparing the quadratic coefficients in the normalization sequence gives

$$
\sum_{j=1}^sg(N_j,H_j)
=s-1+g(Z,H)-e
=s-\frac{(r-2)d}{2}-e.
\tag{10}
$$

Each $(N_j,H_j)$ is an integral polarized projective variety. Höring's theorem makes every term on the left nonnegative. But $d\ge s$, $e\ge0$, and $r\ge8$ make the right side strictly negative. This contradiction excludes reduced $Z$.

A local complete intersection is Cohen–Macaulay and has no embedded associated prime. If it were generically reduced on every irreducible component, it would consequently be reduced. Thus at least one component of this expected-dimensional zero scheme is generically nonreduced, proving the second assertion.

## What the jumping-curve calculation leaves open

The [local jumping-curve model](jumping-curve-local-nonreduced-model.md) puts the pulled-back section near a type $(3,1,\ldots,1)$ curve in the form

$$
q^*t=(z,a_1,\ldots,a_{r-1}),
$$

where the $a_j$ are the functions defining the splitting-jump locus on the deformation base. A simple zero in the curve coordinate $z$ does not force the transverse functions $a_j$ to vanish to first order. Explicit nonproper models realize $a_j=b_j^k$, $k\ge2$, while retaining smooth evaluation and both prescribed splitting types.

Consequently the actual global residual must have a nonsmooth zero scheme. If its dimension is three, it must have generic nilpotent structure somewhere. If it has excess dimension, the present argument does not exclude a reduced singular scheme. The local example establishes that reducedness cannot be inferred solely from free evaluation and the simple intersection of an individual jumping curve; properness, global positivity, or the exceptional contraction would have to provide the missing input.
