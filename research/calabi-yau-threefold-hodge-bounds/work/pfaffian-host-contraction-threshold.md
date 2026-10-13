# Contraction threshold for the Pfaffian host

Date: 2026-10-14. Status: deductions with complete arguments below, pending independent review. Scope: the normal corank-five host in [Mori contraction obstruction](pfaffian-host-mori-obstruction.md). The corank-nine case is not covered.

The remaining Mori contractions have a more restricted form than the previous note established. A divisor exceptional for both morphisms maps finitely onto a product of an eight-dimensional non-klt component and a curve. A small contraction has only point centers and nefvalue at most eight. If the host is also $\mathbf Q$-factorial, the adjoint divisor $K_W+8L$ is nef and semiample. None of these statements proves that the host is klt.

## Setup

Retain the notation of the preceding note, and assume that $Y$ is not klt. Thus $Y\subset\mathbf P^{13}$ is a normal integral Gorenstein tenfold with $-K_Y=7H$, and its intrinsic corank-five locus $X$ is a smooth threefold. The canonical modification and its discrepancy divisor satisfy

$$
\mu:W\longrightarrow Y,\qquad L=\mu^*H,
\qquad K_W=-7L-E.
\tag{1}
$$

Here $W$ is canonical, $L$ is nef and big Cartier, $E$ is a nonzero effective $\mathbf Q$-Cartier divisor, and $K_W$ is $\mu$-ample. The morphism $\mu$ is an isomorphism near $X$, where $W$ has the local product singularity $\mathbf C^3\times\operatorname{Cone}(\operatorname{Gr}(2,5))$. In particular,

$$
X\subset\operatorname{Sing}W,\qquad
X\cap E=\varnothing.
\tag{2}
$$

Let $R$ be any $K_W$-negative extremal ray with $E\cdot R>0$, and let $\varphi:W\to B$ be its contraction. The preceding note proves that $\varphi$ is birational and $\varphi|_X$ is finite. Both $E$ and $L$ are $\varphi$-ample. Set

$$
\tau=7+\frac{E\cdot R}{L\cdot R}>7.
\tag{3}
$$

Write $N$ for the non-Gorenstein locus of $W$. Canonical singularities are Gorenstein in codimension two, so $\dim N\le7$; see [Clemens–Kollár–Mori, *Higher dimensional complex geometry*, Corollary 6.13](https://www.numdam.org/item/AST_1988__166__1_0.pdf#page=45). Also $N\subset E$, since $\mu$ is an isomorphism over the canonical locus of the Gorenstein variety $Y$.

We use two inputs from [Beltrametti–Höring–Novelli, Section 2](https://arxiv.org/html/1309.5342#S2). Every positive-dimensional fiber component has dimension at least $\lfloor\tau\rfloor$. If all components of a chosen fiber have dimension at most $\lfloor\tau\rfloor$ and one meets the Gorenstein locus, their Lemma 2.1 gives $\tau=\lfloor\tau\rfloor$. The floor in the first statement is essential.

## Divisorial center

**Proposition 1.** Every $\varphi$-exceptional prime divisor $D$ has $\dim\varphi(D)\le1$.

**Proof.** The fiber bound and $\dim D=9$ give $\dim\varphi(D)\le2$. Suppose equality holds. Over a general point of the two-dimensional center, every component of the full $\varphi$-fiber has dimension at most seven: an eight-dimensional component over a dense part of the center would make the proper closed subset $\varphi^{-1}(\varphi(D))$ have dimension at least ten. Thus every component has dimension seven and $\lfloor\tau\rfloor=7$.

The generic point of the prime divisor $D$ is regular on the normal variety $W$. A general fiber of $D\to\varphi(D)$ therefore meets the Gorenstein locus of $W$. Lemma 2.1 gives $\tau=7$, a contradiction. $\square$

**Proposition 2.** Suppose that a $\varphi$-exceptional prime divisor $D$ is also $\mu$-exceptional. Put $S=\mu(D)$ and $C=\varphi(D)$, with their reduced structures. Then

$$
\dim S=8,\qquad \dim C=1,
\qquad D\longrightarrow S\times C
\text{ is finite and surjective},
\qquad 7<\tau\le8.
\tag{4}
$$

**Proof.** The map $(\mu,\varphi)|_D$ has no positive-dimensional fiber. Such a fiber would contain a curve on which $L$ is both zero, because the curve is $\mu$-contracted, and positive, because it is $\varphi$-contracted. Properness makes this map finite onto its image.

Since $D$ is $\mu$-exceptional, $\dim S\le8$. Proposition 1 gives $\dim C\le1$. Finiteness and $\dim D=9$ force both equalities and show that the image is the whole irreducible product $S\times C$. The image $S$ is an eight-dimensional component of $\operatorname{Nklt}(Y)$, which has dimension at most eight because $Y$ is normal.

Over a general point of $C$, every component of the full fiber has dimension at most eight. The divisor $D$ supplies an eight-dimensional component meeting the Gorenstein locus. The fiber lower bound gives $\tau<9$. If $\tau>8$, all components have dimension eight and Lemma 2.1 forces $\tau=8$, a contradiction. $\square$

Consequently, if $Y$ is $\mathbf Q$-factorial and $\dim\operatorname{Nklt}(Y)\le7$, every such $\varphi$ is small. Indeed, the preceding note proves that $\mathbf Q$-factoriality makes every $\varphi$-exceptional divisor $\mu$-exceptional, and Proposition 2 would require an eight-dimensional non-klt component.

There must also be a $\mu$-exceptional divisor which is not $\varphi$-exceptional. Otherwise $E$ would be an effective $\varphi$-exceptional $\varphi$-nef divisor, contrary to the negativity lemma. Equivalently,

$$
\varphi_*E\ne0.
\tag{5}
$$

This uses only birationality of $\varphi$ and its relative ampleness of $E$; see [Fujino, *Fundamental theorems for the log minimal model program*, Lemma 4.16](https://www.math.kyoto-u.ac.jp/~fujino/fundamental12.pdf), which recalls the negativity lemma of Kollár–Mori, Lemma 3.39. It does not require $\mathbf Q$-factoriality of either source or target.

## Small contraction

**Proposition 3.** If $\varphi$ is small, then

$$
7<\tau\le8,\qquad
\varphi(\operatorname{Exc}\varphi)\text{ is finite}.
\tag{6}
$$

At $\tau=8$, all positive-dimensional fiber components have dimension eight. For $7<\tau<8$, any fiber whose components all have dimension seven lies entirely in $N\subset E$. Mixed fibers with seven- and eight-dimensional components are not excluded.

**Proof.** Smallness bounds all exceptional components by dimension eight. The fiber bound first gives $\tau<9$. If $\tau>8$, every component of each positive-dimensional fiber has dimension eight. Such a component cannot lie in $N$, since $\dim N\le7$. Lemma 2.1 gives $\tau=8$, a contradiction.

Every exceptional component has dimension seven or eight, and its image has dimension at most one. Suppose an exceptional component maps onto a curve. It must have dimension eight. Over a general point of that curve every component of the full fiber has dimension at most seven; an eight-dimensional component sweeping out the curve would give an exceptional divisor. The eight-dimensional exceptional component is not contained in $N$, so a general fiber meets the Gorenstein locus. Lemma 2.1 would again give $\tau=7$. Thus every exceptional component maps to a point.

When $\tau=8$, the upper and lower fiber bounds agree. When $7<\tau<8$, applying Lemma 2.1 to a pure seven-dimensional fiber shows that it cannot meet the Gorenstein locus. $\square$

## Conditional adjoint

**Proposition 4.** If $Y$ is $\mathbf Q$-factorial, then

$$
A:=K_W+8L=L-E
\tag{7}
$$

is nef and semiample.

**Proof.** Every $K_W$-negative extremal ray has $L\cdot R>0$, because $K_W$ is $\mu$-ample. If $E\cdot R\le0$, then $A\cdot R=(L-E)\cdot R>0$. If $E\cdot R>0$, its contraction is birational by the preceding note. If it has an exceptional divisor, that divisor is $\mu$-exceptional by $\mathbf Q$-factoriality of $Y$, so Proposition 2 gives $\tau\le8$. If it is small, Proposition 3 gives the same bound. Hence $A\cdot R=(8-\tau)L\cdot R\ge0$ in either case.

On the $K_W$-nonnegative part of the cone of curves, $A=K_W+8L$ is nonnegative as well. The cone theorem proves nefness. Choose a positive integer $m$ with $mA$ Cartier. Then

$$
mA-K_W=(m-1)A+8L
\tag{8}
$$

is nef and big. The base-point-free theorem for klt varieties applies because $W$ is canonical, and yields semiampleness of $mA$, hence of $A$. Here the standard input is Kollár–Mori, Theorem 3.3, also identified in [Fujino, Section 2](https://www.math.kyoto-u.ac.jp/~fujino/fundamental12.pdf). $\square$

Semiampleness does not give a uniform generating multiple here, nor does it bound the dimension of its section space. In particular, Proposition 4 supplies no degree or Hodge-number bound by itself.

## Local sharpness

The small-contraction threshold is sharp for canonical Gorenstein local models. Specialize [Fujino–Sato, *Notes on toric varieties from Mori theoretic viewpoint, II*, Example 3.3.2](https://www.math.kyoto-u.ac.jp/~fujino/notes-on-toric-II-ver16.pdf#page=17) to $(n,k,a)=(10,2,2)$. An explicit description is the positive GIT quotient of $\mathbf A^{11}$ with weights

$$
(2,2,2,2,2,2,2,2,2,-1,-1).
\tag{9}
$$

Its stable locus has $(x_1,\ldots,x_9)\ne0$. The contraction to the affine invariant quotient has exceptional zero section $\mathbf P^8$, and is small. On a chart $x_i\ne0$, choosing a square root leaves a residual sign action on the two negative-weight coordinates, giving

$$
\mathbf A^8\times(\mathbf A^2/\{\pm1\}).
\tag{10}
$$

Thus the source is canonical and Gorenstein. The character-two line bundle $L_0$ is Cartier and restricts to $\mathcal O_{\mathbf P^8}(1)$. The sum of the weights is $16$, so

$$
-K=8L_0.
\tag{11}
$$

The divisor $E_0=(x_9=0)$ belongs to $|L_0|$, and formally $K=-7L_0-E_0$. This example does not supply a morphism $\mu$ for which $E_0$ is exceptional and $L_0=\mu^*H$. It is therefore a sharp local contraction model, not a counterexample to the Pfaffian host statement.

## Remaining intersection problem

The finite product map in Proposition 2 does not contradict the two intersection signs. On $S\times C$, a divisor

$$
p_S^*P-p_C^*Q,
\qquad P\text{ ample on }S,\quad Q\text{ ample on }C,
\tag{12}
$$

is positive along fibers of the projection to $C$ and negative along fibers of the projection to $S$. Finite pullback preserves these signs. They agree with the required behavior of $E|_D$ under $\varphi$ and $\mu$.

At the generic point of $S$, the canonical modification is a modification of a Gorenstein surface, and its source has canonical surface singularities. Surface adjunction still allows nonrational exceptional configurations. For example, if a smooth surface source has a sole smooth exceptional curve $\Gamma$ with discrepancy divisor $a\Gamma$, then

$$
2g(\Gamma)-2=(1-a)\Gamma^2.
\tag{13}
$$

The coefficient $a=1$ allows genus one, and $a>1$ allows larger genus. With multiple components, their intersections enter the adjunction formula. No rationality assertion follows merely from the algebraic $\mathbf Q$-factoriality assumption on $Y$.

Equation (5) identifies the missing incidence: some discrepancy component survives on $B$ and may contribute positive intersection along the fibers inside $D$. No argument here controls its intersections with $D$ or forces the resulting multisections over $S$ to be constant. The small case likewise requires compatibility with the second birational morphism $\mu$; canonicality and the local length bound alone cannot exclude it.

The normality and klt gaps in the host boundedness route therefore remain open.
