# Hodge monotonicity for a quadric section of a nodal quartic

Date: 2026-10-14. Status: new deduction and explicit construction, pending independent review. The nodal-quintic Hilbert estimate is accepted input. The present result concerns a specified class of complete intersections, not every nodal complete intersection of type $(2,4)$.

## Result

Let $D\subset\mathbf P^5$ be a quartic hypersurface with exactly $N>0$ ordinary double points and no other singularities. Let $Q\subset\mathbf P^5$ be a smooth quadric containing $\Sigma=\operatorname{Sing}D$. Assume that

$$
Z=Q\cap D
$$

is a threefold whose singularities are exactly ordinary double points at $\Sigma$. If $X\to Z$ is a projective small resolution and $k=\rho(X/Z)$, then

$$
\boxed{N>2k,\qquad 1\le k\le35.}
\tag{1}
$$

A smoothing is a smooth complete intersection $Y$ of type $(2,4)$, with Hodge pair $(1,89)$. Therefore

$$
(h^{1,1}(X),h^{2,1}(X))=(k+1,89-N+k),
\qquad
\boxed{h^{1,1}(X)+h^{2,1}(X)\le89<90=S(Y).}
\tag{2}
$$

Thus the transition loss $2k-N$ is strictly negative in this complete-intersection class. The proof imposes no Gorenstein condition on the finite node scheme. A concrete member below has $N=80$, $k=10$, and a projective small resolution with Hodge pair $(11,19)$.

## Defect identification

Write $S=\mathbf C[x_0,\ldots,x_5]$, let $I_\Sigma$ be the saturated node ideal, and put

$$
\delta_j=N-\dim(S/I_\Sigma)_j.
$$

The decisive additional hypothesis is that the nodes of $Z$ are already nodes of the ambient quartic $D$. If $q$ and $f$ define $Q$ and $D$, then at every node

$$
dq\ne0,\qquad df=0.
$$

In the Cayley hypersurface $y_1q+y_2f=0$ in $\mathbf P(\mathcal O(2)\oplus\mathcal O(4))$, the node over $p$ consequently has fiber coordinate $(y_1:y_2)=(0:1)$. Kloosterman's defect formula evaluates sections of bidegree $(0,1)$, namely $y_1S_2\oplus y_2S_4$, at those Cayley nodes. Its evaluation map is therefore ordinary quartic evaluation at $\Sigma$, up to independent nonzero rescalings of the target coordinates. Hence

$$
b_4(Z)-b_2(Z)=\delta_4.
\tag{3}
$$

The primary reference is [Kloosterman, *Nodal complete intersection threefold with defect*, Lemma 4.1, Proposition 4.3, and Proposition 4.7](https://arxiv.org/pdf/1503.05420#page=5). The Calabi–Yau equality $2+4=6$ makes its bidegree $(D-w,m-1)$ equal to $(0,1)$.

Nodal complete-intersection Lefschetz gives $b_2(Z)=1$. Collapsing the exceptional curves of a small resolution preserves fourth homology. Poincaré duality on the smooth projective $X$ then identifies its second Betti number with $b_4(Z)$. Since $H^2(X,\mathcal O_X)=0$, the exceptional homological rank is its numerical rank. Consequently

$$
\boxed{k=\delta_4.}
\tag{4}
$$

For a general nodal $(2,4)$ target, the Cayley-node fiber coordinate need not be $(0:1)$. Formula (4) is not asserted for that broader class.

## Postulation bound

Dimca's theorem applies to a nodal quartic hypersurface in $\mathbf P^5$. In its notation $n=5=2n_1+1$, $n_1=2$, and $d=4$. Thus

$$
H^5(K^*(f))_m=0\quad\text{for }m\le3\cdot4-2-1=9.
$$

It follows that $\operatorname{mdr}(D)\ge5$, and the coincidence threshold satisfies $\operatorname{ct}(D)=\operatorname{mdr}(D)+d-2\ge7$. Since $T=(n+1)(d-2)=12$, the node defect vanishes in degrees at least $T-\operatorname{ct}(D)\le5$. In particular,

$$
\boxed{\delta_j=0\quad(j\ge5).}
\tag{5}
$$

These substitutions use [Dimca, *On the syzygies and Hodge theory of nodal hypersurfaces*, Theorem 1.2](https://arxiv.org/pdf/1310.5344#page=2), together with [Dimca–Sticlaru, equations (1.2)–(1.3)](https://arxiv.org/pdf/1111.1533#page=2). The theorem requires only that the ambient quartic have ordinary double points and no other singularities.

Choose a linear form $\ell$ whose hyperplane avoids $\Sigma$, and set

$$
A=S/(I_\Sigma,\ell),\qquad a_i=\dim A_i.
$$

This is an Artinian quotient of a polynomial ring in five variables. The point-ring multiplication sequence, (4), and (5) give

$$
N=\sum_{i=0}^{5}a_i,\qquad a_5=k.
\tag{6}
$$

The normalized Hilbert-function lemma in [nodal-quintic-hodge-monotonicity.md](nodal-quintic-hodge-monotonicity.md) gives

$$
N\ge\frac{5+5}{5}a_5=2k.
$$

Equality in that lemma, since $a_0=1$, would require $A_i$ to have the full polynomial-ring dimension through degree five. But the nonzero restriction of $q$ is already a quadratic relation. The inequality is strict, proving the first part of (1).

For the rank bound, the six cubic partial derivatives of $f$ have no common zero on the hyperplane $\ell=0$, because it avoids all singular points of $D$. The restricted quadric and four general linear combinations of these cubics form a regular sequence in the five-variable polynomial ring. They all belong to the defining ideal of $A$. Thus

$$
k=a_5\le[t^5](1+t)(1+t+t^2)^4=35.
\tag{7}
$$

Here the choice of the four cubics is justified by successive avoidance of components of the restricted quadric: the cubic system is base point free, so after four choices the projective intersection is empty. No assertion of sharpness or attainment of $35$ is made.

## Hodge calculation

For a smooth $(2,4)$ complete intersection, Lefschetz gives $h^{1,1}(Y)=1$. Its total Chern class is

$$
c(TY)=\frac{(1+H)^6}{(1+2H)(1+4H)},\qquad c_3(TY)=-22H^3,\qquad H^3=8.
$$

Hence $e(Y)=-176$ and $h^{2,1}(Y)=89$. Replacing each node by an exceptional $\mathbf P^1$ increases the Euler characteristic by two relative to smoothing it. Therefore $e(X)=e(Y)+2N$, giving (2). The integrality of $N>2k$ gives $S(X)\le89$. The rank bound also gives $h^{1,1}(X)\le36$.

The smoothing used here is an actual deformation of the defining equations to a general $(2,4)$ complete intersection. It does not follow from a partial relation among exceptional curves or from a factorization into primitive contractions.

## An explicit eighty-node example

In coordinates $[x_0:y_1:\cdots:y_5]$ on $\mathbf P^5$, put

$$
q=\sum_{i=1}^{5}y_i^2-3x_0^2,
\qquad
f=\sum_{i=1}^{5}y_i^4-2x_0^2\sum_{i=1}^{5}y_i^2+3x_0^4.
\tag{8}
$$

The quadric $Q=(q=0)$ is smooth. The complete intersection $Z=(q=f=0)$ can equivalently be written

$$
\sum y_i^2=3x_0^2,\qquad \sum y_i^4=3x_0^4.
\tag{9}
$$

### Node calculation

On $x_0=1$, the critical equations of $f$ are $4y_i(y_i^2-1)=0$. Its critical value is zero precisely when exactly three coordinates are nonzero. Thus $D=(f=0)$ has

$$
\binom53 2^3=80
$$

affine singular points, all with coordinates $y_i\in\{0,1,-1\}$. They all lie on $Q$. The affine Hessian of $f$ is diagonal, with entries $8$ on nonzero coordinates and $-4$ on zero coordinates, so these are nodes. At $x_0=0$, the partial derivatives with respect to the $y_i$ are $4y_i^3$, excluding any singular point of $D$ there.

To determine the singularities of $Z$ independently, the affine Lagrange-multiplier equations for the two equations in (9) force all nonzero $y_i^2$ to have one value $a$. If there are $m$ nonzero coordinates, then $ma=3$ and $ma^2=3$, so $m=3$ and $a=1$. At infinity the same equations, including the possibility of a linear dependence with a zero coefficient, have no projective solution: otherwise all nonzero $y_i^2$ again equal $a$, and $ma=0$ forces $a=0$.

At each of the eighty points, the Hessian of $f$ restricts nondegenerately to $T_pQ$. Indeed, the squared norm of $dq=(2y_i)$ under the inverse Hessian is $3\cdot4/8=3/2\ne0$. Thus $Z$ has exactly those eighty nodes. In particular it satisfies every geometric hypothesis of the result.

### Defect calculation

The sign-change group $(\mathbf Z/2)^5$ decomposes polynomial evaluation on the node set into parity characters indexed by subsets $J\subset\{1,\ldots,5\}$. For a fixed $J$, divide the character component by $\prod_{j\in J}y_j$ on the nodes where it is nonzero, and write $z_i=y_i^2$. Its functions become polynomials in the $z_i$ on the three-element supports containing $J$.

For degree at most four, the dimensions are as follows. A polynomial of degree at most four on the affine node set is the same as a homogeneous quartic evaluated at $x_0=1$.

| Size of $J$ | Number of characters | Dimension for one character | Reason |
| --- | ---: | ---: | --- |
| $0$ | $1$ | $10$ | Quadratic square-free functions on the ten three-element supports span all functions. |
| $1$ | $5$ | $4$ | Affine-linear functions on the six two-element subsets of the remaining four positions have dimension four. |
| $2$ | $10$ | $3$ | Affine-linear functions distinguish the three possible remaining positions. |
| $3$ | $10$ | $1$ | There is only one support containing $J$. |
| $4$ or $5$ | $6$ | $0$ | No support contains $J$. |

For the first row, each indicator of a three-element support $T$ is $(1-z_a)(1-z_b)$, where $\{a,b\}$ is its complement. The linear-function dimension in the second row follows from the sole affine equation $\sum z_i=2$ on two-element subsets of four positions.

Consequently quartic evaluation has rank

$$
10+5\cdot4+10\cdot3+10=70,
\qquad \boxed{\delta_4=80-70=10.}
\tag{10}
$$

In degree five, the size-one character gains quadratic functions and its dimension becomes six: the products $z_a z_b$ are the six support indicators. All other dimensions remain as above. This also verifies degree-five surjectivity directly. The full point-ring Hilbert function through stabilization is

$$
(1,6,20,45,70,80,80,\ldots),
$$

and the Artinian difference sequence is $(1,5,14,25,25,10)$.

### Projective resolution

The group generated by permutations and independent sign changes of the $y_i$ preserves $Z$ and acts transitively on its eighty nodes. Positive defect plus this transitivity proves projective small resolvability, as follows.

For a nodal complete-intersection threefold, [Kloosterman, Remark 3.5](https://arxiv.org/pdf/1503.05420#page=5) identifies the defect with $\operatorname{rank}(\operatorname{Cl}(Z)/\operatorname{Pic}(Z))$. The map from this quotient to the sum of completed local class groups is injective: a rank-one reflexive sheaf whose completion is free is locally free by faithful flatness. Thus defect ten gives a global Weil divisor with a nonzero local class at some node.

Move that divisor by the transitive automorphism group. Every node then has a global Weil divisor whose local class there is nonzero. A generic rational linear combination of these finitely many divisors avoids every coordinate hyperplane in the sum of local class groups. Clearing denominators produces one integral Weil divisor $B$ with nonzero local class at every node.

The completed local class group of an ordinary threefold node is $\mathbf Z$. For a class $a\ne0$, the strict transform has degrees $a$ and $-a$ on the exceptional curves of its two small resolutions. Choose at every node the ruling giving positive degree, and glue these local small resolutions over the smooth locus. The resulting compact small resolution has a divisor positive on every exceptional curve. [Werner, *Small resolutions of special three-dimensional varieties*, Theorem 11.1, printed p. 75](https://arxiv.org/pdf/2208.01383#page=83) proves that such a small resolution of a projective threefold is projective. This theorem is stated for general projective threefolds with isolated singularities admitting small resolutions; it is not limited to hypersurfaces or double solids.

Hence an actual projective small resolution $X$ exists. It is crepant, has $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$, and satisfies

$$
\boxed{(h^{1,1}(X),h^{2,1}(X))=(11,19),\qquad S(X)=30.}
\tag{11}
$$

The smoothing has Hodge pair $(1,89)$ and sum $90$. This example confirms that the stated complete-intersection class contains actual projective small transitions. No claim of novelty for the example, optimal node count, or large minimal circuit support is made.

## Remaining scope

For general nodal Calabi–Yau complete intersections, the defect is the cokernel of weighted evaluation on the Cayley node set. It cannot in general be replaced by the ordinary Hilbert function of the projected nodes. The special vanishing $df|_\Sigma=0$ is what removes that obstruction here. In particular, this note does not settle monotonicity for every anticanonical divisor in a smooth quadric fourfold, for intersections of two cubics, or for arbitrary Calabi–Yau complete intersections.

The independent broader class of nodal double octics is treated in [nodal-double-octic-hodge-monotonicity.md](nodal-double-octic-hodge-monotonicity.md), where the bound is $N>4k$.
