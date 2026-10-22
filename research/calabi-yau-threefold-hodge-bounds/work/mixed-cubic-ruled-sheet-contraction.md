# Contracting a ruled sheet of a mixed cubic branch

Date: 2026-10-23. Status: new deduction with a global simultaneous-contraction argument below, pending independent mathematical review. This treats a geometric subclass of the mixed cubic obstruction left by [cubic-rational-map-exceptional-contraction.md](cubic-rational-map-exceptional-contraction.md). The actual birational morphism from the finite normalization to the smooth source remains a hypothesis.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold and let $f:X\dashrightarrow Y$ be a dominant rational map of degree three to a normal projective rationally connected threefold. Let

$$
p:Z\longrightarrow Y
$$

be the normalization in $\mathbb C(X)$. Assume that the birational correspondence is a morphism $b:Z\to X$ and that the norm boundary $\Gamma$ is effective.

Call a prime $B\subset Y$ mixed if it has both an extracted prime over $X$ and a nonexceptional prime above it on $Z$. Let $D_1,\ldots,D_s\subset X$ be the genuine source divisors carried by the nonexceptional sheets of all mixed primes. Suppose that:

* Each $D_i$ is a smooth $\mathbf P^1$-bundle $\rho_i:D_i\to C_i$, with $g(C_i)\ge1$.
* The divisors $D_i$ are pairwise disjoint.

**Theorem.** There is a projective birational contraction $k:Y\to Y_1$ such that the normalization $Z_1\to Y_1$ in $\mathbb C(X)$ extracts no prime divisor over $X$. Consequently, after smooth projective flops of $X$, the composite $k\circ f$ becomes a proper generically finite morphism of degree three to the rationally connected $Y_1$.

In particular the original $X$ has an integral big movable divisor of volume at most $V(3)$ from [the bounded-degree morphism theorem](bounded-degree-rationally-connected-map.md). The class, including its smooth-deformation-and-smooth-Calabi–Yau-birational saturation, is birationally and Hodge bounded.

Both possible mixed ramification patterns are covered. A normal, smooth ruled source divisor is being required, not inferred from its birational ruledness. The theorem allows any number of disjoint mixed divisors; their number and genera are not bounded as hypotheses.

## The two extracted-image patterns

For a prime $B\subset Y$, the accepted norm formula gives

$$
\sum_{F\mid B}f_FA_X(F)\le3,
\qquad
\sum_{F\mid B}e_Ff_F=3.
\tag{1}
$$

If an extracted prime occurs above $B$, its log discrepancy over smooth $X$ is at least two. Therefore (1) leaves exactly the following possibilities:

* There is one prime above $B$, with residue degree one, ramification index three, and discrepancy two or three. This is the saturated case already treated by total ramification.
* There are two primes $F$ and $\widetilde D$ above $B$, both of residue degree one, with

$$
A_X(F)=2,\qquad A_X(\widetilde D)=1,\qquad
\{e_F,e_{\widetilde D}\}=\{1,2\}.
\tag{2}
$$

The second case is mixed. Its norm coefficient is zero. The extracted prime $F$ can be either the ramified or the unramified sheet. The image $D=b(\widetilde D)$ is a prime divisor on $X$.

The discrepancy-two valuation has a curve centre $C=b(F)$ and is the ordinary curve-blowup valuation at the generic point of $C$. Indeed a point-centred valuation on a smooth threefold has log discrepancy at least three. Blowing up the smooth generic point of a curve has log discrepancy two, and any further exceptional valuation centred in its exceptional divisor has strictly larger discrepancy. Thus $F$ is birationally a ruled surface over the normalization of $C$.

Because both residue degrees in (2) equal one and $p$ is finite, the normalizations of the sheets and of their image are canonically isomorphic:

$$
S:=F^\nu\simeq B^\nu\simeq\widetilde D^\nu.
\tag{3}
$$

In particular $D$ is birationally ruled. The remaining argument uses the stronger smooth-bundle hypothesis in the theorem to obtain a global contraction.

## An explicit simultaneous contraction on the source

Choose an ample Cartier divisor $H$ on $X$. Let $\ell_i$ be a ruling fibre of $D_i$, put $a_i=H\cdot\ell_i>0$, and set

$$
L=H+\sum_{i=1}^s\frac{a_i}{2}D_i.
\tag{4}
$$

This rational divisor is nef and big. Its degree-zero curves are exactly the ruling fibres of the $D_i$.

To prove the assertion, adjunction gives $D_i|_{D_i}=K_{D_i}$. Since the divisors are disjoint,

$$
L|_{D_i}=H|_{D_i}+\frac{a_i}{2}K_{D_i}
=\rho_i^*M_i
\tag{5}
$$

for a rational line bundle $M_i$ on $C_i$. The fibre degree vanishes because $H\cdot\ell_i=a_i$ and $K_{D_i}\cdot\ell_i=-2$. The ruled-surface intersection formula gives

$$
\boxed{
\deg M_i
=\frac{(H|_{D_i})^2}{2a_i}+a_i\bigl(g(C_i)-1\bigr)>0.
}
\tag{6}
$$

For example, write $D_i=\mathbf P(V_i)$, $H|_{D_i}=a_i\xi+\rho_i^*N_i$, and use $K_{D_i}=-2\xi+\rho_i^*(K_{C_i}+\det V_i)$. Formula (6) follows immediately. Positivity uses ampleness of $H|_{D_i}$ and $g(C_i)\ge1$.

Thus $L$ has nonnegative degree on curves inside $D_i$, with equality exactly on its fibres. If a curve is contained in none of the $D_i$, every $D_i$ has nonnegative intersection with it, so its $L$-degree is at least its positive $H$-degree. This proves nefness and the claimed zero locus. Finally, $L-H$ is effective, so $L$ is big.

Clear denominators. Since $K_X\sim0$, the nef-and-big base-point-free theorem makes $L$ semiample; one primary formulation is [Fujino, *Fundamental theorems for semi log canonical pairs*, Theorem 1.16](https://content.algebraicgeometry.nl/2014-2/2014-2-011.pdf#page=5), applied to the smooth klt pair $(X,0)$. Its ample model gives a projective birational morphism

$$
g:X\longrightarrow X_0
\tag{7}
$$

with connected fibres, contracting precisely the ruling fibres of the $D_i$. In particular it contracts each $D_i$ to a curve and is an isomorphism away from their union.

The compatible volume form has zero divisor on $X_0$, so $X_0$ is Gorenstein canonical and (7) is crepant. No $\mathbb Q$-factoriality claim for $X_0$ is needed below.

## The two rulings agree globally

Fix a mixed prime $B$ and its source divisor $D=D_i$. The common normalization (3) carries morphisms

$$
a:S\longrightarrow C^\nu,
\qquad
t:S\longrightarrow D,
\tag{8}
$$

where $a$ is induced by $b|_F$ and $t$ is induced by $b|_{\widetilde D}$. The general fibre of $a$ is $\mathbf P^1$, and $t$ is birational. Let $\rho:D\to C_i$ be the assumed ruled-surface projection.

The map $\rho\circ t$ is constant on the general $\mathbf P^1$-fibre of $a$, since $g(C_i)\ge1$. It therefore factors through a dominant map $C^\nu\to C_i$. Riemann–Hurwitz shows that $g(C^\nu)\ge1$. Applying the same argument to the birational inverse of $t$ gives the inverse map of base curves. Hence there is an isomorphism

$$
\iota:C^\nu\xrightarrow{\sim} C_i,
\qquad
\rho\circ t=\iota\circ a.
\tag{9}
$$

The equality, first obtained generically, holds on all of $S$ because both sides are morphisms to a separated curve.

The contraction $g|_D$ factors through $\rho$, by (5). Therefore both morphisms from the two sheets to $X_0$ factor through the same curve $C^\nu$:

$$
(g\circ b)|_{F^\nu}=\alpha\circ a,
\qquad
(g\circ b)|_{\widetilde D^\nu}=\beta\circ\iota\circ a
\tag{10}
$$

for suitable maps $\alpha:C^\nu\to X_0$ and $\beta:C_i\to X_0$. This is a global alignment of the two rulings. It does not require that the two sheets be disjoint upstairs or that $B$ be normal or smooth.

## Contracting the mixed target divisor

Apply the fibre-cycle construction to the actual birational morphism

$$
g\circ b:Z\longrightarrow X_0.
$$

It gives a morphism

$$
c_0:Y\longrightarrow\operatorname{Sym}^3X_0.
\tag{11}
$$

The construction in [the cycle contraction lemma](cubic-rational-map-exceptional-contraction.md#a-general-cycle-contraction) uses only regular conjugate maps on the Galois closure and finite quotient descent. This part is valid for the normal projective $X_0$; the smooth-target argument identifying a final small model is not needed here.

Over a general point of a mixed $B$, use (3) to identify the two residue-degree-one lifts with the same $s\in S$. Formula (10) gives

$$
c_0(p(s))
=e_F[\alpha(a(s))]
+e_{\widetilde D}[\beta(\iota(a(s)))].
\tag{12}
$$

Thus the image of $B$ under $c_0$ has dimension at most one, for either ordering of the ramification indices. This is precisely the dimension reduction that failed before the source divisor $D$ was contracted: its two-dimensional contribution to the cycle support has been replaced by its ruling base.

For a saturated extracted-image prime, there is one totally ramified sheet $F$ by (1). Its cycle is $3[(g\circ b)(z)]$ over a general point of $B$. Since $F$ was already exceptional over $X$, this image also has dimension at most one. Consequently

$$
\dim c_0(p(F))\le1
\quad\text{for every prime }F\subset Z\text{ extracted over }X.
\tag{13}
$$

## Removing every extracted prime

Take the Stein factorization of (11),

$$
Y\xrightarrow{k}Y_1\longrightarrow\operatorname{Sym}^3X_0.
$$

Because $g\circ b$ is birational, distinct general finite fibres still give distinct cycles. Hence $k$ is projective and birational. The target $Y_1$ is normal and rationally connected.

Next take the Stein factorization

$$
Z\xrightarrow{q}Z_1\xrightarrow{p_1}Y_1
\tag{14}
$$

of $k\circ p$. The finite map $p_1$ has degree three, and $Z_1$ is the normalization in $\mathbb C(X)$. If $F$ is extracted over $X$, (13) and finiteness of $p_1$ imply

$$
\dim q(F)=\dim k(p(F))\le1.
$$

Thus $q$ contracts every extracted prime of the original finite source. Every prime on $Z_1$ has a strict transform on $Z$, and that transform is therefore nonexceptional over the original smooth $X$. In other words, $Z_1$ extracts no prime over $X$.

Apply [the divisorial base criterion](rational-map-divisorial-base-criterion.md#proof-of-the-divisorial-base-criterion) to the rational map $k\circ f:X\dashrightarrow Y_1$. It gives smooth projective flops $X\dashrightarrow X^+$ and a proper generically finite morphism $X^+\to Y_1$ of degree three. The accepted morphism theorem and movable-volume invariance under flops prove the stated bound on the original $X$.

This argument does not identify the Hodge numbers of $X$ with any naive intersection-cohomology or smoothing invariant of $X_0$. The divisorial contraction (7) is used to construct the new map; boundedness is applied to a smooth flop model of the original threefold.

## Remaining geometric obstruction

The discrepancy and residue data imply birational ruledness of $D$, but they do not imply the smooth $\mathbf P^1$-bundle hypothesis. For a nonnormal divisor with normalization $\nu:D^\nu\to D$, normalized adjunction can give, on a general ruling fibre,

$$
\nu^*D\cdot\ell=-2+\operatorname{Cond}\cdot\ell.
$$

Conductor intersections can therefore remove the negative normal degree used in (5). Degenerate ruling fibres and intersections among different $D_i$ likewise introduce terms not controlled by (4)–(6). In genus zero, the ruling is not birationally unique, so the two sheet maps need not align as in (9).

The theorem supplies a sufficient mixed-sheet contraction mechanism, not an automatic consequence of $\Gamma\ge0$. It also does not produce the original morphism $b:Z\to X$. These are the remaining hypotheses for this geometric route. No bounded cover-family assertion is made from boundedness of the norm pair.
