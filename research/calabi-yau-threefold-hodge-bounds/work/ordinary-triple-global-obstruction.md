# Global obstruction to an isolated ordinary-triple transition

Status: complete scoped derivation, pending independent review. Batch 24, 2026-10-14. This note examines three concrete attempts to realize the only nonnodal local positive-loss type from [cdv-root-milnor-bound.md](cdv-root-milnor-bound.md). It proves obstructions within the stated classes; it does not exclude an arbitrary projective Calabi–Yau transition with one such point.

The relevant germ is

\[
uv=zt(z+t).
\tag{1}
\]

It has two exceptional components in a smooth small resolution and Milnor number four. If it is the only singular point of an actual small transition, the Hodge-sum loss is $2r-3$, where $r$ is the global rank of its exceptional curve classes. Positive loss requires $r=2$ and then equals one. Neither analytic existence of a small resolution nor existence of a smoothing supplies this global rank.

## One common cuspidal fiber

Let $S_i\to\mathbf P^1$ be smooth rational elliptic surfaces with sections. Suppose their sets of bad fibers meet at exactly one base point $b$, and both fibers over $b$ have Kodaira type II. Put

\[
Y=S_1\times_{\mathbf P^1}S_2.
\]

Then $Y$ has exactly one singular point, analytically of type (1), but it is algebraically locally factorial and admits no projective small resolution.

The local equation of a type-II elliptic surface map is $t=y^2-x^3$. Consequently the fiber product at the pair of cusp points has equation

\[
y_1^2-y_2^2=x_1^3-x_2^3.
\]

Factoring the quadratic and cubic over $\mathbf C$ identifies this with (1). At every other point at least one of the two maps to the base is smooth, so the fiber product is smooth. It is therefore normal.

Write $K=\mathbf C(t)$ and $E_i/K$ for the generic elliptic fibers. They are not isogenous over $K$. Indeed isogeny preserves the places of good reduction; a primary reference is [Serre–Tate, *Good reduction of abelian varieties*, Corollary 2, printed p. 493](https://wstein.org/papers/bib/Serre-Tate-Good_Reduction_of_Abelian_Varieties.pdf). Isogeny would make the two bad-fiber sets identical, hence equal to $\{b\}$. But a rational elliptic surface has Euler characteristic $12$, while its single putative type-II fiber contributes only $2$; smooth elliptic fibers contribute zero. Each surface must have another bad fiber. Thus

\[
\operatorname{Hom}_K(E_1,E_2)=0.
\tag{2}
\]

We now prove factoriality by extending divisors. On $E_1\times E_2$, every line bundle is a tensor product of pullbacks of line bundles on the two factors. To see the absence of an extra term, first normalize a line bundle along the two zero-section slices; the remaining line bundle defines a homomorphism $E_1\to\operatorname{Pic}^0(E_2)=E_2$, which is zero by (2). The zero sections ensure this argument is over $K$.

Let $D$ be any Weil divisor on $Y$. Restrict it to the smooth generic fiber. Decompose the resulting line bundle as above and represent its two factor line bundles by divisors on $E_i$. Their closures in the smooth surfaces $S_i$ are Cartier. Subtract their pullbacks from $D$ and then subtract a rational function realizing the generic linear equivalence. The resulting Weil divisor is vertical.

Every vertical prime on $Y$ is Cartier. Away from $b$, one elliptic surface has smooth irreducible fiber; a vertical prime is the pullback of a fiber component on the other smooth surface. Over $b$, both type-II fibers are irreducible and reduced, so their product is the whole reduced fiber, a Cartier divisor. Hence $D$ is Cartier. This proves the claim for every Weil divisor, and therefore algebraic local factoriality.

If $f:X\to Y$ were a projective small resolution, choose an $f$-ample line bundle on $X$ and represent it by a Cartier divisor $H$. The Weil divisor $f_*H$ is Cartier on $Y$. Since $f$ has no exceptional divisor,

\[
H=f^*(f_*H)
\]

as divisors, so $H$ has degree zero on every exceptional curve. This contradicts relative ampleness.

Such targets do exist and are smoothable. For example, take general Weierstrass equations $y^2=x^3+tA_3(t)x+tB_5(t)$, with the subscript indicating the polynomial degree and $A_3(0)B_5(0)\ne0$. The discriminant is a nonzero constant times $t^2(4tA_3^3+27B_5^2)$: it has a cusp at zero, ten simple nodal roots elsewhere, and a smooth fiber at infinity for general coefficients. Choose two such surfaces with the ten remaining bad-fiber sets disjoint. A small change of the base identification separates all bad fibers and gives a smooth fiber product. The canonical bundle formula gives $K_Y\simeq\mathcal O_Y$. Relative Künneth gives

\[
R^0\pi_*\mathcal O_Y=\mathcal O_{\mathbf P^1},\quad
R^1\pi_*\mathcal O_Y=\mathcal O_{\mathbf P^1}(-1)^{\oplus2},\quad
R^2\pi_*\mathcal O_Y=\mathcal O_{\mathbf P^1}(-2),
\]

so $H^1(\mathcal O_Y)=H^2(\mathcal O_Y)=0$. The singularity is thus not a smoothing obstruction. Its algebraic factoriality obstructs the desired projective small resolution despite the analytic local resolution.

For comparison with the literature, [Druel–Guenancia, *A decomposition theorem for smoothable varieties with trivial canonical class*, Example 8.2](https://archive.numdam.org/item/10.5802/jep.65.pdf) cites Namikawa’s Example 5.9 for a smoothable $\mathbf Q$-factorial fiber product with this single analytic singularity. The divisor argument here proves the stated factoriality directly under the explicit common-fiber hypothesis.

## Quotient of the six-cusp self-product

Let $S\to\mathbf P^1$ be a rational elliptic surface with six type-II fibers, and set $Y=S\times_{\mathbf P^1}S$. The six singular points all have type (1). Its projective small resolutions have two global exceptional curve directions, shared by all six fibers.

The exact primary source is [Grassi–Weigand, *Elliptic threefolds with high Mordell–Weil rank*, Theorem 2.6 and Propositions 3.4–3.5](https://arxiv.org/pdf/2105.02863#page=7). They give a Néron–Severi basis consisting of 19 factor classes and two CM graph classes. On every exceptional pair the factor classes have degree zero, and the graph classes have degree vectors $(-1,0)$ and $(0,-1)$. In particular the two-dimensional relative divisor space

\[
W=\bigl(\operatorname{Cl}(Y)/\operatorname{Pic}(Y)\bigr)\otimes\mathbf Q
\]

is the CM correspondence space, and all six pairs represent the same two independent global curve classes. A projective contraction cannot retain five pairs while contracting the sixth: vanishing of a nef divisor on either shared class is simultaneous at all six points.

We now exclude a specific quotient strategy that would otherwise reduce six points to one.

**Quotient hypothesis.** Let a finite group $G$ act freely on $Y$, preserve its holomorphic volume form, and permute the six singular points transitively. Assume that every group element is induced by automorphisms of the two elliptic surfaces over one common base automorphism, possibly composed with interchange of the factors. Allow translations by sections. If $Y/G$ has a projective small resolution, its relative Picard rank is at most one.

This hypothesis includes the usual factorwise free fiber-product quotient construction. It makes no assertion about arbitrary automorphisms mixing the factors through a general matrix, or quotients with stabilizers at the singular points.

First, the action on the base is faithful. A base-trivial element fixes the unique pair of cusp points in each common cuspidal fiber, so cannot act freely. The action on the six singular points is free and transitive, whence $|G|=6$. By Cauchy’s theorem $G$ contains an involution $\gamma$. Its base action is a nonidentity Möbius involution and has two fixed base points. Neither is cuspidal, since that would fix a singular point of $Y$.

Suppose first that $\gamma$ preserves the two factors. At a fixed smooth base fiber, its two elliptic-curve actions have linear characters $\epsilon_1,\epsilon_2\in\{1,-1\}$, because $\gamma^2=1$. Translations do not affect these characters. In local coordinates the volume form is a nonvanishing multiple of

\[
dt\wedge\omega_1\wedge\omega_2.
\]

The derivative of the base involution at the fixed point is $-1$. Preservation of the volume form forces

\[
-\epsilon_1\epsilon_2=1.
\tag{3}
\]

On the relative CM space, a factorwise action sends a correspondence $\varphi$ to $g_2\varphi g_1^{-1}$. Translations are trivial on this relative numerical space. The ratio of the two linear actions is a constant CM unit on the generic fiber; evaluating at the fixed smooth fiber identifies it with $\epsilon_2/\epsilon_1$. Equation (3) makes this ratio $-1$, so $\gamma$ acts by $-I$ on $W$ and $W^G=0$.

Suppose instead that $\gamma$ interchanges the factors. On the mixed correspondence space, factor interchange induces complex conjugation in $\mathbf Q(\zeta_3)$, up to multiplication by a CM unit. This also follows by representing a divisor on the generic product by a Hermitian $2\times2$ matrix and interchanging its off-diagonal entries. Multiplication by a CM unit has rational determinant one; complex conjugation has determinant minus one. Thus the involution on $W$ is a reflection and has a one-dimensional fixed space. In this case

\[
\dim W^G\le1.
\tag{4}
\]

Finally, pull back any projective small resolution of $Y/G$ along the finite étale cover $Y\to Y/G$. This produces a projective small resolution of $Y$ with a free $G$-action. Rational cohomology descends by taking invariants; exactness of invariants identifies the downstairs relative divisor space with $W^G$. Equations (3)–(4) prove the claimed rank bound.

Since a nontrivial projective contraction has positive relative rank, any such downstairs resolution must have $r=1$. Its unique ordinary-triple point then gives

\[
S(X)-S(X')=2r-3=-1
\]

whenever an actual smoothing exists. Thus this free quotient strategy cannot realize the positive-loss case $r=2$. It may fail to admit a projective small resolution altogether; the argument does not assert existence when the upper bound is one.

## Factorized double cover

There is a separate obstruction outside the fiber-product construction.

Let $B$ be a smooth projective threefold, put $L=-K_B$, and assume a chosen section $F\in H^0(B,L)$ cuts out a smooth connected K3 surface $T$. For example, one may take a smooth Fano threefold with a smooth anticanonical member. Choose globally generated line bundles $A_1,A_2,A_3$ with

\[
A_1\otimes A_2\otimes A_3\simeq L^{\otimes2},
\]

and sections $a_i\in H^0(B,A_i)$. Consider the compact double cover

\[
Y:\quad w^2=F^2+a_1a_2a_3.
\tag{5}
\]

Assume that $Y$ has only isolated singularities of node or ordinary-triple type, and that all its singularities arise on $F=0$ from pairwise intersections of the $a_i=0$. Assume the restricted zero divisors $D_i=(a_i|_T=0)$ meet transversely in pairs, with a node where exactly two meet and an ordinary-triple suspension where all three meet. These are explicit hypotheses on this construction, not consequences of merely writing (5).

Then one ordinary-triple point forces additional singularities with total effective node count at least six. In particular, this model cannot have just one ordinary-triple point and no other singularity.

The key elementary K3 fact is

\[
\boxed{A\cdot B\ne1\quad\text{for globally generated line bundles $A,B$ on a K3 surface}.}
\tag{6}
\]

To prove it, take a general member of $|A|$. If the intersection is positive this member is nonempty; Bertini makes it smooth, possibly disconnected. Each connected component $C$ is a smooth curve, disjoint from the other components. Global generation makes $A$ nef, so

\[
C^2=A\cdot C\ge0.
\]

Adjunction gives $g(C)=1+C^2/2\ge1$. The restriction $B|_C$ is globally generated and has nonnegative degree. It cannot have degree one: a globally generated degree-one line bundle would give a degree-one morphism of $C$ onto a projective line, forcing $C\simeq\mathbf P^1$. Consequently the sum of these degrees cannot be one, proving (6).

At an ordinary-triple point every pair $D_i,D_j$ meets with local intersection multiplicity one. Therefore each global intersection number $D_iD_j$ is positive. By (6),

\[
D_1D_2\ge2,\qquad D_1D_3\ge2,\qquad D_2D_3\ge2.
\tag{7}
\]

Let $N_1$ count the nodes and $N_3$ the ordinary-triple points of (5). Under the stated transversality and singular-locus hypotheses, counting pairwise intersections on $T$ gives

\[
N_{\mathrm{eff}}:=N_1+3N_3
=D_1D_2+D_1D_3+D_2D_3
\ge6.
\tag{8}
\]

The weight three is exactly $(n+\mu)/2=(2+4)/2$ for the ordinary-triple germ; a node has weight one. Thus, if a projective small resolution of this model has relative rank $r\le2$ and admits an actual smoothing, its Hodge-sum loss satisfies

\[
S(X)-S(X')=2r-N_{\mathrm{eff}}\le-2.
\tag{9}
\]

The condition $r\le2$ is explicit: it holds when the two independent factor Weil-divisor classes generate the entire relative space, but that generation is not asserted for every special member of (5). The impossibility of a target with exactly one ordinary-triple point follows from (7) independently of any rank assumption.

## Remaining scope

These results close three natural routes: one shared cusp gives a factorial target; a free quotient of the six-cusp CM self-product cannot preserve the required rank two; and globally generated factorized double covers on a smooth anticanonical K3 section force additional singularities. None excludes a different compact projective realization of the one-point rank-two transition, a quotient with singular-point stabilizers followed by further birational modifications, or constructions whose factor divisors have base loci. No growing projective circuit family or global starting-rank bound is claimed.
