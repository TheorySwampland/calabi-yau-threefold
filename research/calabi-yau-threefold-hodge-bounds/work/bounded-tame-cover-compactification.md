# A bounded compactification of a tame finite cover

Date: 2026-10-23. Status: new boundedness deduction from log resolution, the toroidal form of Abhyankar's lemma, and constructible cohomology, pending separate mathematical review. A bounded family of projective pairs and a bound on the covering degree give a uniform bound on the Betti numbers of a chosen smooth projective compactification of every cover unramified off the specified boundary. No bound on the defining equations of the covers is assumed.

## Result

Let $\mathscr P$ be a bounded algebraic family of pairs $(T,A)$ over $\mathbf C$, where $T$ is an integral projective variety of fixed dimension $n$ and $A\subsetneq T$ is a reduced closed subset containing $\operatorname{Sing}T$. Put $U=T\setminus A$. Fix a positive integer $e$.

For every field extension $K/\mathbf C(T)$ of degree at most $e$ whose normalization is finite étale over $U$, there is a smooth projective variety $W$ with function field $K$ such that

$$
\boxed{\sum_i b_i(W,\mathbf Q)\le C(\mathscr P,e).}
\tag{1}
$$

The variety $W$ can be chosen to compactify the given finite étale cover of $U$. The constant is existential. The statement concerns a chosen compactification; arbitrary subsequent blowups of its boundary need not satisfy the same bound.

The case needed here has $n=3$, $e=12$, $T\subset\mathbf P^5$ of degree at most $48$, and a reduced divisor support $B$ of degree at most $118817$, with

$$
A=B\cup\operatorname{Sing}T.
\tag{2}
$$

These data form a bounded family of pairs. In particular, the possibly divisorial singular locus of a nonnormal $T$ is included in the removed set.

## A bounded log resolution of the base pair

Choose a finite-type parameter family for $\mathscr P$. After finite stratification of its parameter, there are finitely many projective families of morphisms

$$
\pi:(Z,D)\longrightarrow(T,A)
\tag{3}
$$

whose fibres are log resolutions, with $Z$ smooth projective, $D=(\pi^{-1}A)_{\mathrm{red}}$ simple normal crossings, and $Z\setminus D\simeq U$.

For completeness, this bounded-family use of resolution does not require simultaneous resolution over the original parameter. Resolve the pair over the generic point of each irreducible parameter component in characteristic zero. Spread out its finite sequence of projective modifications. Shrinking the parameter makes the resulting morphism a fibrewise resolution, makes the source smooth over the parameter, and makes every boundary intersection smooth of the required relative codimension. Apply the same procedure to the closed complement. Noetherian induction gives finitely many such families. Finite covers of the parameter may be used to label geometrically irreducible boundary components; this does not affect the existence assertion for any complex fibre.

Each pair $(Z,D)$ has a finite stratification by the connected components of

$$
D_I^\circ=\left(\bigcap_{i\in I}D_i\right)
\setminus\bigcup_{j\notin I}D_j,
\tag{4}
$$

including $Z\setminus D$ for $I=\varnothing$. The finitely many resolved families have uniformly bounded topological complexity for all these strata. More explicitly, one can choose finite semialgebraic cell decompositions compatible with the strata and a constant $c(\mathscr P)$ such that

$$
\sum_S c(S)\le c(\mathscr P),
\tag{5}
$$

where $S$ ranges over the connected strata and $c(S)$ is its number of cells. Apply compatible Hardt triviality to the finite collection of relative boundary intersections and their complements, then triangulate one representative of each of the finitely many resulting fibre types. The precise compatible triviality statement is [Basu, *Combinatorial Complexity in O-Minimal Geometry*, Theorem 3.2 and Remark 3.3, PDF p.12](https://www.math.purdue.edu/~sbasu/om.pdf#page=12); its semialgebraic origin is [Hardt, *Semi-Algebraic Local-Triviality in Semi-Algebraic Mappings*](https://www.jstor.org/stable/2374240).

## Only finitely many transverse covering types

Normalize $Z$ in $K$ and write

$$
\nu:V\longrightarrow Z.
\tag{6}
$$

This is finite of degree at most $e$ and is finite étale over $Z\setminus D$. The [toroidal Abhyankar lemma, Abramovich–Denef–Karu, Lemma 3.3, PDF p.7](https://arxiv.org/pdf/1010.6171v3#page=7), makes $V$ with its reduced inverse-image boundary a toroidal embedding and makes $\nu$ toroidal. The lemma does not require a Galois cover.

The local lattice bound is particularly transparent over $\mathbf C$. At a point of a codimension-$r$ stratum, choose a sufficiently small transverse polydisc. Its complement of the boundary is

$$
(\Delta^*)^r\times\Delta^{n-r},
\qquad \pi_1\simeq\mathbf Z^r.
\tag{7}
$$

Every connected component of the local cover corresponds to a sublattice

$$
\Lambda\subset\mathbf Z^r,
\qquad [\mathbf Z^r:\Lambda]\le e.
\tag{8}
$$

The sum of these local indices is the global covering degree. Its normalized extension across the coordinate boundary has transverse toric cone $\mathbf R_{\ge0}^r$ in the lattice $\Lambda$, times the smooth stratum directions. This is also the elementary analytic explanation of the toroidal assertion.

There are finitely many sublattices of $\mathbf Z^r$ of index at most $e$, as follows directly from Hermite normal form. Since $r\le n$, there are only finitely many transverse cones and finite collections of such cones with total local degree at most $e$. No Galois closure or factorial degree enlargement is necessary.

## A chosen projective toroidal resolution has bounded local fibres

Choose the canonical projective toroidal resolution

$$
\rho:W\longrightarrow V,
\qquad f=\nu\circ\rho:W\longrightarrow Z.
\tag{9}
$$

The precise input is [Włodarczyk, *Functorial Resolution Except for Toroidal Locus. Toroidal Compactification*, arXiv v1, Theorem 6.5.1, PDF p.54](https://arxiv.org/pdf/2007.13846v1#page=54). It gives a smooth source, projectivity, toroidal normalized blowups, and compatibility with smooth morphisms. Its [Theorem 4.6.1, PDF p.40](https://arxiv.org/pdf/2007.13846v1#page=40) gives the compatible regular subdivisions of cones. The cited numbering is for that specified version.

The resolution restricts to the identity on the open cover of $Z\setminus D$, so $W$ is the required smooth projective compactification. Locality and smooth functoriality make its transverse local resolution depend only on the cone in (8); smooth stratum directions contribute a product. Applying this fixed resolution rule to the finite list of transverse cones gives a finite list of resolved local fibres. In particular there is a constant $M(n,e)$ such that

$$
\sum_q\dim H^q(f^{-1}(z),\mathbf Q)\le M(n,e)
\quad\text{for every }z\in Z.
\tag{10}
$$

The bound includes the at most $e$ local covering components. Each local fibre is proper, since $f$ is proper. This argument uses a fixed compatible toroidal resolution; it does not assert a bound for arbitrary resolutions.

Along each stratum $S$ of (4), the transverse cover and its chosen resolution are analytically locally products. Consequently

$$
\mathcal H^q_S=(R^qf_*\mathbf Q)|_S
\tag{11}
$$

is a local system, and proper base change together with (10) gives

$$
\sum_q\operatorname{rank}\mathcal H^q_S\le M(n,e).
\tag{12}
$$

Monodromy may permute sheets and act on the cohomology of the toric fibres. Neither trivial monodromy nor a global product decomposition is needed.

## Constructible cohomology gives the global bound

If $\mathcal L$ is any rational local system of rank $a$ on a stratum $S$ with a finite compatible cell decomposition, then

$$
\sum_p\dim H_c^p(S,\mathcal L)\le a\,c(S).
\tag{13}
$$

Indeed, the restriction to each open cell is constant. Its compact-support cohomology has total dimension $a$, concentrated in the cell dimension. The filtration by cell dimension and its long exact sequences give (13). This works for arbitrary local-system monodromy.

Apply proper Leray, the finite filtration by boundary strata, and the hypercohomology spectral sequence on each stratum. They give

$$
\begin{aligned}
\sum_i b_i(W)
&=\sum_i\dim H_c^i(Z,Rf_*\mathbf Q)\\
&\le\sum_{S,p,q}\dim H_c^p(S,\mathcal H^q_S)\\
&\le\sum_S c(S)\sum_q\operatorname{rank}\mathcal H^q_S\\
&\le M(n,e)c(\mathscr P).
\end{aligned}
\tag{14}
$$

Here $W$ is projective, so ordinary and compact-support cohomology agree. Equation (14) proves (1). It also shows why bounded ordinary Betti numbers of the base strata alone would have been insufficient: the argument needs a uniform cell bound to handle every local system appearing in (11).

## Application to the threefold projection

For projective subvarieties in a fixed projective space, bounded degree of reduced supports gives a finite-type Chow parameter family; stratifying the universal supports gives algebraic families of the pairs. Thus integral threefolds $T\subset\mathbf P^5$ of degree at most $48$ and reduced surfaces $B\subset T$ of total degree at most $118817$ give a bounded family. Formation of the fibrewise smooth locus is algebraic after the usual flat stratification, so adjoining $\operatorname{Sing}T$ preserves this boundedness.

The [nonuniruled projection branch-support argument](minimum-selector-nonuniruled-branch-support.md) supplies precisely these degree bounds and a field extension of degree at most twelve that is finite étale over $T_{\mathrm{sm}}\setminus B$. Applying (1) supplies a smooth projective model of that field with uniformly bounded $b_2$ and $b_3$.

If the same function field has a smooth projective Calabi–Yau threefold model $X$, the [low-degree birational Hodge injection](birational-calabi-yau-low-degree-hodge-injection.md) then gives

$$
b_2(X)\le b_2(W),\qquad b_3(X)\le b_3(W).
\tag{15}
$$

For a strict Calabi–Yau threefold this uniformly bounds $h^{1,1}(X)=b_2(X)$ and $h^{2,1}(X)=(b_3(X)-2)/2$. This closes the compactification implication for that projection branch. Applicability to the original unrestricted problem still requires the separately established reductions to supply the stated bounded pair and bounded-degree unramified cover.
