# Small transition on a general Schoen threefold

Research date: 2026-10-13. This is a new deduction from the nef-cone description of Grassi–Morrison, the nodal smoothing criterion, and conifold topology. It is pending independent mathematical review. No priority claim is made.

## Result

Let $X=S_1\times_{\mathbf P^1}S_2$ be a general smooth Schoen threefold: the $S_i$ are general rational elliptic surfaces with sections, their singular fibers are irreducible nodal curves, and their discriminant sets are disjoint. Then every nontrivial projective small contraction of $X$ contracts a rectangular collection

\[
C_{ij}=e_i\times_{\mathbf P^1}e'_j,
\qquad 1\leq i\leq a,\quad 1\leq j\leq b,
\qquad 1\leq a,b\leq9,
\tag{1}
\]

where the $e_i$ are pairwise disjoint sections on $S_1$ and the $e'_j$ are pairwise disjoint sections on $S_2$. These are $ab$ disjoint $(-1,-1)$-curves. Their numerical span has dimension $a+b-1$.

The contraction is smoothable exactly when $a,b\geq2$. Every resulting smooth projective smoothing $Y$ has

\[
\boxed{(h^{1,1}(Y),h^{2,1}(Y))=(20-a-b,\ 20+ab-a-b),}
\tag{2}
\]

and therefore

\[
\boxed{h^{1,1}(Y)+h^{2,1}(Y)=36+(a-2)(b-2)\leq85.}
\tag{3}
\]

Every primitive small contraction on $X$ has $a=b=1$ and is nonsmoothable. Thus the infinitely many primitive small rays in [small-ray-chern-obstruction.md](small-ray-chern-obstruction.md) do not themselves produce primitive small transitions.

## Nef support

The source inputs are [Grassi–Morrison, *Automorphisms and the Kähler cone of certain Calabi–Yau manifolds*, §1, Proposition 3.1 and Corollary 3.2](https://arxiv.org/pdf/alg-geom/9212004):

\[
\operatorname{Nef}(X)=p_1^*\operatorname{Nef}(S_1)+p_2^*\operatorname{Nef}(S_2),
\qquad \rho(X)=19.
\tag{4}
\]

The divisor space of $X$ is the sum of the two pullback spaces, with their common fiber class as the sole relation. On each $S_i$, the extremal curve rays are the sections and the elliptic fiber ray. Sections have self-intersection $-1$; the only other irreducible curves of negative self-intersection would be components of reducible fibers, which are excluded here.

Let $L$ be the pullback of an ample class from the target of a nontrivial small contraction. By (4), write

\[
L=p_1^*L_1+p_2^*L_2,\qquad L_i\text{ nef}.
\tag{5}
\]

The decomposition can be chosen rational and scaled to be integral: the proof of Proposition 3.1 starts with rational divisor classes and shifts them by a rational multiple of the common fiber. An irreducible curve is contracted exactly when both projected curves have degree zero against the respective $L_i$.

Both $L_i$ are big. Here is the point that rules out an unnoticed surface contraction. Suppose $L_1^2=0$. Bigness of $L$ and

\[
L^3=3L_1^2(L_2\cdot f_2)+3L_2^2(L_1\cdot f_1)
\tag{6}
\]

force $L_1\cdot f_1>0$ and $L_2^2>0$. The nef class $L_1$ is semiample: $L_1-K_{S_1}=L_1+f_1$ is nef and big, so the surface base-point-free theorem applies. Its morphism has one-dimensional image and fibers of $L_1$-degree zero covering $S_1$.

Any contracted curve on $X$ must project to a nonzero $L_2$-null curve on $S_2$. A curve mapping to a point of $S_2$ would project onto the elliptic fiber on $S_1$, whose $L_1$-degree is positive. Since $L_2$ is nef and big, its null curves are sections. For any such section $e'_j$, the surface $p_2^{-1}(e'_j)\simeq S_1$ is covered by curves of degree zero against $L$: its restriction is $L_1$. This contradicts smallness. The same argument applies with the indices exchanged. It also excludes $L_i=0$ or a multiple of the elliptic fiber, which already contradict (6).

## Exceptional grid

For a nef big $L_i$, its null curves have negative-definite intersection matrix by the surface Hodge index theorem. They are $(-1)$-sections, and two such sections in the null locus are disjoint: otherwise their $2\times2$ intersection matrix would fail to be negative definite. Their number is at most nine, since $\rho(S_i)=10$ and the null space of a big nef class is negative definite of dimension nine.

There is no contracted curve whose projection to one surface is a point, because $L_i\cdot f_i>0$ for a big nef class. The remaining contracted curves must project onto null sections on both surfaces. The fiber product of two sections is exactly one curve $C_{ij}\simeq\mathbf P^1$, so the exceptional locus is precisely (1). Distinct members are disjoint because the chosen sections are disjoint on each factor. Their normal bundles are

\[
N_{C_{ij}/X}=N_{e_i/S_1}\oplus N_{e'_j/S_2}
\simeq\mathcal O_{\mathbf P^1}(-1)^{\oplus2}.
\tag{7}
\]

Each connected exceptional fiber therefore consists of one such curve and contracts to an ordinary double point. Connected fibers follow from the usual Stein factorization of the contraction; the target is normal.

Conversely, any two nonempty disjoint section sets determine such a projective small contraction. Blow down each set on its rational elliptic surface and pull back an ample divisor from each resulting smooth surface. The sum of their pullbacks to $X$ is nef and big by (6), and its null locus is exactly the stated grid. A base-point-free multiple defines the contraction. In particular every pair of integers $1\leq a,b\leq9$ occurs, by selecting subsets of the nine disjoint exceptional sections in cubic-pencil presentations of the two surfaces.

## Relation and smoothing

The projection map

\[
N_1(X)_{\mathbf R}\longrightarrow N_1(S_1)_{\mathbf R}\oplus N_1(S_2)_{\mathbf R}
\]

is injective by the divisor-space assertion following (4), and sends $[C_{ij}]$ to $([e_i],[e'_j])$. The sections in either disjoint set are linearly independent, as their intersection matrix is minus the identity. Consequently

\[
\sum_{i,j}\lambda_{ij}[C_{ij}]=0
\quad\Longleftrightarrow\quad
\sum_j\lambda_{ij}=0\text{ for every }i,
\quad \sum_i\lambda_{ij}=0\text{ for every }j.
\tag{8}
\]

The space of relations has dimension $(a-1)(b-1)$, and the span of the $ab$ curves has dimension $a+b-1$. Numerical and real homological relations agree here: on a strict projective Calabi–Yau threefold every class in $H^2(X,\mathbf R)$ is a real divisor class, and Poincaré duality detects $H_2$ by pairing with it.

Friedman's criterion, together with unobstructedness, says that all nodes can be smoothed exactly when a relation exists with every coefficient nonzero. See the proof and statements of [Rollenske–Thomas, *Smoothing nodal Calabi–Yau n-folds*, Theorems 1.2–1.3 and §3](https://arxiv.org/html/0810.0141v3). Equation (8) forbids such a relation if $a=1$ or $b=1$. If $a,b\geq2$, choose nonzero real numbers $u_i,v_j$ with $\sum_i u_i=\sum_jv_j=0$; then $\lambda_{ij}=u_iv_j$ gives the required relation.

The smoothing is projective. The nodal target has rational singularities and $H^2(\mathcal O)=0$, so an ample line bundle extends over a small smoothing disk and remains ample. The trivial canonical bundle and the strict cohomological vanishings persist. This is the same Picard-extension argument used in [bounded-small-target.md](bounded-small-target.md).

The source has Hodge pair $(19,19)$. The conifold formula for $n$ nodes and exceptional-curve rank $k$ gives $(h^{1,1},h^{2,1})=(19-k,19+n-k)$. Substituting $n=ab$ and $k=a+b-1$ proves (2)–(3); the formula is [Rossi, *Homological Type of Geometric Transitions*, Theorem 4.1](https://arxiv.org/pdf/1001.0457).

## Consequence and limit

For $a=b=2$, this gives an actual projective transition

\[
(19,19)\longrightarrow(16,20),\qquad \Delta(h^{1,1}+h^{2,1})=-2.
\tag{9}
\]

This recovers the example already constructed directly in [small-face-factorization-obstruction.md](small-face-factorization-obstruction.md). There is no conflict with the nondecreasing sign for smoothable primitive small transitions: this contraction has relative Picard rank three, while every primitive small contraction of the original $X$ is nonsmoothable. Thus a simultaneous smoothable small contraction cannot automatically be replaced by a sequence of smoothable primitive small contractions starting from the same source. The new conclusion here is the classification of all small contractions on the stated general Schoen model. For $a=b=9$, the familiar bicubic transition gives $(2,83)$ and attains the bound $85$.

The marked-family persistence and Gromov–Witten argument of [small-source.md](small-source.md) also excludes smoothable primitive small contractions on every fiber of a connected smooth projective family whose very general fiber is a general Schoen threefold of the above kind. Every special small ray persists on that very general fiber and has the same local sequence $(n_j)$; there the sequence is $n_1=1$, $n_j=0$ for $j>1$, and transition complexity is two. Such a contraction cannot admit a projective smoothing. This statement does not require that each special fiber retain a fiber-product presentation.

The grid classification is asserted on the original general Schoen model, not on arbitrary flops. The latter are subject to the cone theorem of [Gachet–Lin–Stenger–Wang, *The effective cone conjecture for Calabi–Yau pairs*, Theorems 1.4 and 1.6, Corollary 1.7](https://arxiv.org/html/2406.07307v2), but that theorem alone does not identify their small contractions with grids. No unrestricted Hodge bound follows from this example.
