# Mixed-sign split matrix boundedness

Date: 2026-10-14. Status: new deduction, pending independent review of the complete theorem; the specialization and canonical-module argument received an internal cross-check. This closes the negative-entry-degree loophole in the boundedness conclusion of [nonnegative-matrix-bound.md](nonnegative-matrix-bound.md). It does not extend that note's nine-family classification or its sharp numerical Hodge bound.

## Statement

Work over $\mathbf C$. Let

$$
E=\bigoplus_{i=1}^{m}\mathcal O_{\mathbf P^N}(a_i),
\qquad
A\in H^0\bigl(\mathbf P^N,\operatorname{Sym}^2E(t)\bigr)
\quad\text{or}\quad
A\in H^0\bigl(\mathbf P^N,\bigwedge^2E(t)\bigr).
$$

Let $X=D_k(A)$ be the entire rank-at-most-$k$ scheme, defined by all appropriate minors or Pfaffians. Assume that $X$ is a nonempty smooth connected threefold of positive expected codimension and that $\omega_X\simeq\mathcal O_X$. In the alternating case $k$ is even. No sign restriction is imposed on the allowed entry degrees $a_i+a_j+t$: negative degrees mean zero entries. Matrix size, degrees, Picard rank and the divisibility of the induced polarization are unrestricted.

**Theorem.** These threefolds form a bounded family of polarized smooth varieties. More explicitly:

* In the symmetric case $N\in\{4,9,31\}$.
* In the alternating case $N\in\{4,6,13,39\}$.
* Their homogeneous coordinate rings are Cohen–Macaulay and Gorenstein, with regularity four.
* Their degrees satisfy $\deg X\le740$; the symmetric case satisfies $\deg X\le464$.
* Only finitely many Hodge diamonds occur. A deliberately coarse explicit bound is

$$
\boxed{h^{2,1}(X)\le399\,600\,000.}
\tag{1}
$$

In particular, arbitrary growth of a signed split matrix format cannot produce a sequence of rank-one Calabi–Yau threefolds with unbounded complex moduli. Neither an inherited fibration nor a globally generated presenting bundle is needed for this obstruction.

## Adjunction

Set

$$
s=m-k,
\qquad b_i=a_i+t/2,
\qquad D=\sum_i b_i.
$$

All $b_i$ are integers or all are half-integers, so $2D$ is an integer. Write $\varepsilon=1$ for a symmetric form and $\varepsilon=-1$ for an alternating form. The expected codimension is

$$
c_0=\frac{s(s+\varepsilon)}2,
\qquad N=c_0+3.
$$

Smoothness and positive codimension force the rank to be exactly $k$ along $X$. Indeed, at smaller rank all first derivatives of the defining minors, or of the defining Pfaffians, vanish. Such a point would have the full ambient tangent space.

View $A$ as a bilinear form on $E^*$ with values in $\mathcal O(t)$. On $X$ its kernel $K$ has rank $s$, and its nondegenerate quotient $Q$ has rank $k$. Thus

$$
(\det Q)^2\simeq\mathcal O_X(kt),
\qquad
(\det K^*)^2\simeq\mathcal O_X(2D-st).
$$

The Schur complement at a rank-$k$ point identifies the normal bundle with $\operatorname{Sym}^2K^*(t)$ or $\bigwedge^2K^*(t)$. Its squared determinant is therefore

$$
(\det N_{X/\mathbf P^N})^2
\simeq\mathcal O_X\bigl(2(s+\varepsilon)D\bigr).
$$

Adjunction and $\omega_X\simeq\mathcal O_X$ give

$$
\boxed{(s+\varepsilon)(2D-s)=8.}
\tag{2}
$$

Here the exponent must vanish because $\mathcal O_X(1)$ is ample. This argument uses neither positivity nor nonvanishing of matrix entries. The positive integer $s+\varepsilon$ divides eight. Consequently

$$
\begin{array}{c|c|c|c}
\text{form}&s&c_0&N\\
\hline
\text{symmetric}&1,3,7&1,6,28&4,9,31\\
\text{alternating}&2,3,5,9&1,3,10,36&4,6,13,39.
\end{array}
\tag{3}
$$

The extra positivity argument in the nonnegative-format note classified the surviving matrices. For boundedness alone, (3) already fixes the ambient dimension; the remaining issue is to control the Hilbert polynomial without bounding the signed weights.

## Specialization

Let $S=\mathbf C[x_0,\ldots,x_N]$, and let $I\subset S$ be the ideal of the specified minors or Pfaffians. It is homogeneous, even with negative-degree zero entries. Since $\operatorname{Proj}(S/I)=X$ has dimension three, $I$ has the expected height $c_0$.

Introduce one independent variable $z_\alpha$ for each allowed position of a generic symmetric or alternating matrix, and let $J$ be its generic rank ideal. If the number of variables is $M$, the ring

$$
B=S[z_1,\ldots,z_M]/J
$$

is Cohen–Macaulay of dimension $N+1+M-c_0$. The generic symmetric determinantal and Pfaffian Cohen–Macaulay theorems apply to all rank thresholds under consideration. For a direct primary statement covering the symmetric case, use [Gorla, Proposition 1.7](https://arxiv.org/pdf/0809.4337#page=7), specializing the ladder to the whole matrix. The Pfaffian fact is recorded in [Ghorpade–Krattenthaler, §1](https://arxiv.org/pdf/math/0105151#page=1).

Write $f_\alpha(x)$ for the actual matrix entry, including $f_\alpha=0$ when its degree is negative. Substitution is the graph quotient

$$
B/(z_\alpha-f_\alpha(x):1\le\alpha\le M)\simeq S/I.
\tag{4}
$$

The quotient has dimension $N+1-c_0$, exactly $M$ less than $B$. Locally along the graph, its ideal therefore has height $M$ and is generated by $M$ elements in a Cohen–Macaulay ring. Those elements form a regular sequence there. Hence $S/I$ is Cohen–Macaulay. This is the graph form of generic perfection; it does not require a flat interpolation from the given sparse matrix to a matrix with every entry nonzero.

For completeness, the height assertion is local: every minimal component of the homogeneous graph quotient is the affine cone over a component of $X$, so has dimension four. The cone vertex cannot be an additional minimal component because it belongs to these cones. Polynomial finite-type rings are catenary, so each graph component has codimension $M$ in $B$; localization at a point of the graph retains the expected height.

Put $R=S/I$. Its depth is four. In particular $I$ is saturated and

$$
R_n=H^0(X,\mathcal O_X(n))
\quad\text{for every integer }n.
\tag{5}
$$

There is no hidden nonnormal projection in the presenting projective space: after removing linear equations, the embedding is given by the complete linear system of $\mathcal O_X(1)$. The same depth statement gives $H^1(X,\mathcal O_X(n))=H^2(X,\mathcal O_X(n))=0$ for every $n$. In particular, the strict Calabi–Yau cohomology follows from the hypotheses.

## Hilbert series

The graded canonical module of a Cohen–Macaulay section ring is

$$
\omega_R=\bigoplus_{n\in\mathbf Z}H^0(X,\omega_X(n)).
$$

Using (5) and the trivialization of $\omega_X$ identifies $\omega_R$ with $R$, with no grading shift. Thus $R$ is Gorenstein with $a$-invariant zero and regularity $\dim R+a(R)=4$.

Remove the linear equations, and write

$$
c=h^0(X,\mathcal O_X(1))-4\le N-3=c_0\le36.
$$

An Artinian reduction by four general linear forms is a standard graded Gorenstein algebra of embedding dimension $c$ and socle degree four. Its Hilbert vector is

$$
(1,c,q,c,1),
\qquad 0\le q\le\binom{c+1}{2}.
$$

The upper bound is simply the dimension of degree two in a polynomial ring on $c$ variables. Therefore

$$
\operatorname{Hilb}_R(z)
=\frac{1+cz+qz^2+cz^3+z^4}{(1-z)^4},
\qquad
d:=\deg X=2+2c+q
\le\frac{(c+1)(c+4)}2.
\tag{6}
$$

This gives $d\le740$ when $c\le36$ and $d\le464$ when $c\le28$. The bounds deliberately avoid any additional Chern-class positivity input.

In fact, (6) is stronger than a degree bound: it gives finitely many possible Hilbert series and hence finitely many Hilbert polynomials. For reference the polynomial is

$$
P_X(n)=\frac{2+2c+q}{6}n^3
+\frac{8c+44-2q}{12}n.
\tag{7}
$$

The finite disjoint union of the corresponding Hilbert schemes in the finitely many projective spaces (3) is of finite type. Its smooth locus carries a smooth proper universal family. There are finitely many connected components, and Hodge numbers are constant in such a family. This proves the boundedness assertion and the finiteness of the possible Hodge diamonds.

## Explicit complex-moduli bound

The preceding finite-type argument is already sufficient. The following elementary estimate makes boundedness of $h^{2,1}$ numerical without estimating the topology of a Hilbert scheme.

Let $\overline R$ be the Artinian reduction above. It has length $d\le740$ and is a quotient of a polynomial ring in $c\le36$ variables. Because its socle degree is four, its defining ideal is generated in degrees at most five. Reduction by a regular linear sequence preserves the graded Betti numbers, so the same degree bound holds for the saturated ideal of $X$ in its linear span.

Let $g$ be the number of its minimal generators. The first Koszul homology computes $\operatorname{Tor}_1(\overline R,\mathbf C)$; the entire degree-one Koszul term has vector-space dimension $cd$. Hence

$$
g\le cd\le36\cdot740=26\,640.
$$

If the generator degrees are $d_j\le5$, the induced conormal surjection and its dual give

$$
\bigoplus_{j=1}^{g}\mathcal O_X(-d_j)
\twoheadrightarrow I_X/I_X^2,
\qquad
N_{X/\mathbf P^{c+3}}
\hookrightarrow\bigoplus_{j=1}^{g}\mathcal O_X(d_j).
$$

The normal bundle appears here because $X$ is smooth. Multiplication by a nonzero section of the required power of $\mathcal O_X(1)$ bounds every $h^0(\mathcal O_X(d_j))$ by $h^0(\mathcal O_X(5))$. From (6),

$$
h^0(X,\mathcal O_X(5))=60+45c+20q\le15\,000.
$$

The Euler sequence restricted to $X$ gives $H^1(T_{\mathbf P^{c+3}}|_X)=0$, using the already proved vanishings of $H^1(\mathcal O_X(1))$ and $H^2(\mathcal O_X)$. The normal sequence therefore gives

$$
h^{2,1}(X)=h^1(T_X)
\le h^0(N_{X/\mathbf P^{c+3}})
\le cd(60+45c+20q)
\le399\,600\,000.
$$

The equality $h^{2,1}=h^1(T_X)$ uses contraction with the nowhere-vanishing holomorphic three-form. The estimate is not intended to approximate the largest realizable Hodge number in these formats.

## Scope

The new obstruction concerns the geometry of the resulting threefold, not the size of its redundant matrix presentation. It allows constant entries, negative weights, forced zero blocks and failure of global generation of $\operatorname{Sym}^2E(t)$ or $\bigwedge^2E(t)$.

The essential remaining escape routes are a nonsplit presenting bundle, a weighted or otherwise different ambient space, extra equations on a larger rank locus, or failure of expected codimension. A component chosen from a reducible rank locus is also outside the statement. In those situations either the corank adjunction identity or the polynomial-ring specialization argument no longer supplies the two uniform controls used here.

This result does not give a presentation theorem for arbitrary rank-one Calabi–Yau threefolds. The universal Hodge-bound question remains open in this research unit.
