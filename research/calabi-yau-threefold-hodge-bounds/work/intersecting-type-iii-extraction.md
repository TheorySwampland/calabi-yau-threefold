# Disjoint extraction from a type-III contraction face

Research date: 2026-10-12. This note separates two situations. Smooth conic-bundle exceptional divisors whose primitive contraction rays lie in one birational face admit a uniformly bounded coloring. The full collection of such divisors need not admit any bounded coloring, even on one fixed polarized strict Calabi–Yau threefold with $c_2(X)H=36$.

The common-face theorem below is a deduction from Nikulin's diagram classification and elementary conic-bundle geometry. Its numerical corollaries use the existing disjoint-divisor estimates; they do not bound the entire Picard number.

## Common-face theorem

Let $X$ be a smooth strict projective Calabi–Yau threefold. Let $E_1,\ldots,E_m$ be distinct exceptional divisors of primitive type-III contractions, with distinct rays $R_i=\mathbf R_{\geq0}[F_i]$. Assume each $E_i$ is a smooth conic bundle over a smooth curve $C_i$, and $F_i$ is its general fibre. Assume also that all $R_i$ lie in the face contracted by one projective birational morphism $f:X\to Y$.

Equivalently, one may assume a common rational nef and big class annihilates the $F_i$: the base-point-free theorem supplies the birational morphism. There is no assumption that the contractions have a common base curve, that their intersection curves are sections, or that the intersection is transverse.

Form the graph with vertices $E_i$ and an edge when $E_i\cap E_j\ne\varnothing$. Then:

* The graph is three-colorable. Thus the collection is the union of three pairwise disjoint subcollections, and one subcollection has at least $\lceil m/3\rceil$ members.
* If every $g(C_i)\geq1$, the graph is a forest and is two-colorable. One obtains a pairwise disjoint subcollection of at least $\lceil m/2\rceil$ members.
* In the positive-genus case, suppose the singular fibres are ordinary unions of two $(-1)$-curves. Every vertex whose conic bundle has a singular fibre is a leaf or an isolated vertex. All these vertices are pairwise disjoint.
* The classes $[F_i]$ are linearly independent. Thus $m$ is also the dimension of their span in $N_1(X)$.

The morphism $f$ may have other exceptional components, including small exceptional curves. The theorem concerns the stated divisorial rays inside its face.

One primitive ruling is chosen for each distinct exceptional divisor. All counts below concern these divisors and the span of the chosen rays. A rational exceptional surface can support two primitive type-III rulings, so these constants are not asserted for the full set of rays with repeated exceptional divisors. For a positive-genus base, every rational curve in the surface is vertical; a second primitive ruling would therefore give the same ray, so this ambiguity does not occur.

## Intersection and diagram

Adjunction gives $E_iF_i=K_{E_i}F_i=-2$. Put

$$
m_{ij}=F_iE_j\in\mathbf Z_{\geq0}\qquad(i\ne j).
$$

Nikulin's directed graph has an arrow $i\to j$ exactly when $m_{ij}>0$. Its underlying undirected graph is the actual divisor-intersection graph here.

Indeed, let $\Gamma$ be an irreducible component of $E_i\cap E_j$. If it were vertical for both conic bundles, its nonzero numerical class would belong to both distinct extremal rays. Hence it is horizontal for at least one bundle, so at least one of $m_{ij},m_{ji}$ is positive. Conversely, positive intersection with a general fibre implies that the two divisors meet.

If both base genera are positive, every such $\Gamma$ is horizontal for both bundles. A vertical component has rational normalization, and every morphism from $\mathbf P^1$ to a positive-genus curve is constant. Verticality for one bundle would therefore imply verticality for both, which was excluded. Consequently

$$
E_i\cap E_j\ne\varnothing
\quad\Longleftrightarrow\quad
m_{ij}>0
\quad\Longleftrightarrow\quad
m_{ji}>0
\qquad(g(C_i),g(C_j)\geq1).
\tag{1}
$$

Here is the precise external classification used. In [Nikulin, §4.1, printed p. 35](https://arxiv.org/pdf/alg-geom/9401010v2#page=35), smooth Calabi–Yau threefolds belong to his class LT. His type (II) means a divisor contracted to a curve, which is type III in this note. A collection in a birational face is elliptic in his terminology; see Lemma 1.2.7 and Theorem 2.2.6. With distinct exceptional divisors, the excluded type $B_2$ pair does not occur. Theorem 2.2.6 gives connected graph types (A), (B), (C), (E), or (E'). Their underlying graphs are respectively a finite Dynkin tree, a tree of chains, a triangle with an attached chain, or a triangle. For type (A), the finite Dynkin assertion is Theorem 4.2.1.1(a). These graphs are three-colorable. When (1) holds there are no single arrows, so only type (A) occurs, giving a forest.

For reference, the relevant locations are [Nikulin, printed pp. 7, 25–28, 35–36](https://arxiv.org/pdf/alg-geom/9401010v2). The printed statement of case (C) has an arrow-index typo; its proof on pp. 27–28 describes the triangle on the first three vertices and the remaining chain. The coloring conclusion uses only that underlying graph.

The same common-face ellipticity supplies positive real numbers $a_i$ satisfying

$$
2a_i>\sum_{j\ne i}m_{ij}a_j
\qquad\text{for every }i.
\tag{2}
$$

One can read this certificate from Nikulin's Definition 2.2.1 and common-face result; it also follows from the exceptional-divisor negativity used in Proposition 1.2.1. The matrix $2I-(m_{ij})$ is strictly diagonally dominant after scaling column $i$ by $a_i$, and hence is nonsingular. Its entries are $-F_iE_j$, proving the claimed numerical independence.

## Reducible-fibre leaf

Assume the bases have positive genus. If an ordinary reducible fibre on $E_i$ has components $L,L'$, then $L^2=L'^2=-1$ on $E_i$ and

$$
E_iL=K_{E_i}L=-1,\qquad E_iF_i=-2.
$$

Primitivity puts both components on $R_i$, so $[L]=[L']=[F_i]/2$ in $N_1(X)$. Thus every $m_{ij}=E_jF_i$ is even.

If $j$ is adjacent to this $i$, equation (1) gives $m_{ij}\geq2$ and $m_{ji}\geq1$. Applying (2) to $j$ gives $2a_j>a_i$. Two neighbors of $i$ would consequently imply

$$
2a_i>\sum_jm_{ij}a_j\geq2\sum_{j\text{ adjacent to }i}a_j>2a_i,
$$

a contradiction. Hence the degree of $i$ is at most one. If two vertices with reducible fibres were adjacent, both directional weights would be at least two; (2) would give both $a_i>a_j$ and $a_j>a_i$. Such vertices are therefore pairwise disjoint.

This assertion uses positive genus. With rational bases, a one-way arrow need not have a positive reverse weight, so this argument does not apply.

## Transfer of a disjoint budget

Let $H$ be an integral ample divisor and $c=c_2(X)H>0$. Any bound $B(c)$ for the size of a pairwise disjoint subcollection in a class of divisors transfers to $3B(c)$ for that class inside one birational face. The factor improves to two when all bases have positive genus. Each numerical statement below assumes the corresponding hypotheses of its linked source note.

For smooth rational conic bundles with $0\leq N_i\leq7$ ordinary reducible fibres, [the adjoint conic estimate](adjoint-conic-budget.md) gives, on each nonempty color class,

$$
W=4n_0+\sum_{1\leq N_i\leq7}(8-N_i)<\frac32c.
$$

At $c=12$, the integral weight on each color class is at most $17$. Consequently the whole common-face collection has total weight at most $51$, and in particular at most $51$ members. If all $N_i=2$, each color class has at most two members, so the whole collection has at most six. These constants illustrate the transfer; no new estimate for a single divisor is used.

For smooth $\mathbf P^1$-bundles with positive-genus bases, [the ruled estimate](ruled-type-iii-budget.md) gives fewer than $9c/5$ members in each color class. Thus at $c=12$ a common-face collection has at most $2\cdot21=42$ members.

For positive-genus conic bundles with ordinary singular fibres, the reducible-fibre leaf assertion gives a stronger reduction: the entire subcollection with $N_i>0$ is already disjoint. Write

$$
A_i=-HE_i^2,\qquad M_i=H^2E_i.
$$

The general weighted estimate in [adjoint-conic-budget.md](adjoint-conic-budget.md#general-conic-weight) therefore applies directly to that subcollection, without a coloring factor:

$$
\sum_{N_i>0,\ A_i>0}\frac{A_i^2}{M_i}\leq\frac32c.
\tag{3}
$$

At most one member of this subcollection has $A_i\leq0$. A uniform positive lower bound for the remaining weights is still missing. Likewise, the rational range $N_i\geq8$ is not covered by the positive count above.

## Fixed Chern degree with an unbounded global graph

The common-face assumption cannot be dropped. Choose a smooth Enriques surface $T$ containing infinitely many smooth rational curves, let $\pi:S\to T$ be its canonical K3 double cover with involution $\sigma$, and let $A$ be an elliptic curve. Set

$$
X=(S\times A)/\langle(\sigma,-1)\rangle,
\qquad p:X\longrightarrow T.
\tag{4}
$$

Such Enriques surfaces and the associated type-III contractions are supplied by [Uehara, Example 4.3(i) and Proposition 4.1(i)](https://arxiv.org/pdf/math/0312498#page=20). The action in (4) is free because $\sigma$ is free. It preserves the product holomorphic three-form, while acting by minus one on the relevant holomorphic one-form and two-form. Thus $X$ is smooth projective with $K_X\simeq\mathcal O_X$ and $h^1(\mathcal O_X)=h^2(\mathcal O_X)=0$.

For every smooth rational curve $R\subset T$, its étale inverse image is a pair of disjoint rational curves exchanged by $\sigma$. It follows that

$$
E_R=p^{-1}(R)\simeq\mathbf P^1\times A.
$$

Contract the two inverse-image $(-2)$-curves on $S$ equivariantly, take the product with $A$, and pass to the quotient. This gives a projective contraction of $E_R$ to $A$. The two relative divisor directions upstairs are exchanged by the involution, so the relative Picard number downstairs is one. These are primitive type-III contractions.

Let $Z\simeq T$ be the zero section of $p$, and let $B$ be an ample divisor on $T$. The line bundle $\mathcal O_X(3Z)$ is relatively very ample, since it has degree three on every elliptic fibre. Hence

$$
H=3Z+mp^*B
$$

is very ample for sufficiently large integer $m$. For the étale double cover $q:S\times A\to X$, one has $q^*Z=S\times\{0\}$ and $q^*p^*B=\operatorname{pr}_S^*\pi^*B$. Therefore

$$
2c_2(X)Z=\int_Sc_2(S)=24,
\qquad c_2(X)p^*B=0,
\qquad\boxed{c_2(X)H=36.}
\tag{5}
$$

Fix one such very ample $H$. The intersection graph of the $E_R$ is exactly the graph of the rational curves $R\subset T$, and its directional weight is

$$
E_RF_Q=R\cdot Q.
$$

A disjoint collection of rational curves on $T$ has size at most nine: their classes are orthogonal vectors of square $-2$ in $\operatorname{Num}(T)_\mathbf R$, which has signature $(1,9)$. Infinite Ramsey theory applied to the infinitely many rational curves therefore gives an infinite pairwise-intersecting subcollection. The same conclusion also follows from Uehara's Lemma 1.4(iii).

Thus clique number, chromatic number, and maximum degree are all unbounded on this one fixed polarized threefold with the fixed value (5). Edge weights are unbounded as well. Otherwise finite-color Ramsey would give arbitrarily many distinct rational curves whose pairwise intersection is a fixed integer $r\geq0$. Their Gram matrix would be $rJ-(r+2)I$, of rank $n$ for $n>3$, contradicting the rank ten of $\operatorname{Num}(T)$ when $n>10$.

This construction has infinite fundamental group and uses elliptic ruled divisors. It gives no counterexample for $c=12$, for finite fundamental group, or for bases of genus at least two. The arbitrarily large cliques are numerically dependent; the example does not contradict a proposed bound for independent directions. It establishes that an unrestricted coloring argument cannot provide that bound. A common birational face, or another geometric restriction serving its role, is essential to the extraction theorem proved here.
