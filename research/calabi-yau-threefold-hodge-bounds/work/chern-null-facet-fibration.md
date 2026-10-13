# A fibration from a nonbig nef facet

Date: 2026-10-13. Status: new deduction, pending independent review. The argument produces an effective rational nef divisor; it does not assume abundance for an arbitrary rational nef class.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with $n=\rho(X)\ge4$. Assume that its closed nef cone $C$ is rational polyhedral and that $X$ has no primitive small extremal contraction. If $C$ has a facet consisting entirely of nonbig classes, then $X$ admits a proper algebraic fibration.

More generally, under these same cone and contraction hypotheses, a geometrically reducible intersection cubic forces a proper algebraic fibration. The final section proves this stronger corollary using the same matrix construction.

More precisely, the proof constructs an effective nonzero rational divisor

$$
A=\sum_{i=1}^r v_iE_i,\qquad v_i\ge0,
\qquad A\text{ nef},\qquad A^3=0,
\tag{1}
$$

where the $E_i$ are exceptional divisors of primitive type-III contractions. Threefold log abundance makes a multiple of $A$ semiample, so the resulting image has dimension one or two.

For the Chern-null branch, suppose additionally that every class in

$$
F=C\cap c_2(X)^\perp
$$

is nonbig. If $X$ is nonfibred, then

$$
\boxed{\dim F\le\rho(X)-2.}
\tag{2}
$$

The hypothesis that $F$ is nonbig must not be dropped: a big nef Chern-null divisor gives a birational $c_2$-contraction, rather than a fibration. The classification consequence recorded in [nef-lattice-budget.md](nef-lattice-budget.md#geometry-of-the-null-face) guarantees that $F$ is nonbig when $\rho(X)>36$. Thus (2) applies in the nonfibred, no-small-contraction, rational-polyhedral branch of Picard rank greater than forty.

## The unique nonbig facet

Let $V=N^1(X)_{\mathbb R}$ and let $\Phi(v)=v^3$ be the intersection cubic. Write the given facet as

$$
G=C\cap L,\qquad L=\ker\ell,
$$

where $\ell$ is rational, nonzero, and nonnegative on $C$. Since $G$ spans $L$ and $\Phi$ vanishes throughout $G$, polynomial division gives

$$
\Phi=\ell Q
\tag{3}
$$

for a rational quadratic form $Q$. The cubic is nonconical: if $T(v,-,-)=0$ for its polarized trilinear form $T$, then $T(H,v,-)=0$ for an ample $H$, and Hodge index forces $v=0$.

Since $n\ge4$, (3) cannot split into three linear factors, even over $\mathbb C$: such a cubic would depend on at most three linear coordinates and would be conical. Thus $\ell$ is the unique linear factor. Every other facet of $C$ contains a big nef class. Otherwise its supporting linear equation would give a second linear factor of $\Phi$.

Every other facet therefore defines a primitive birational contraction. One way to see this is to choose a rational big class in its relative interior and apply base-point freeness; the contracted curve face is precisely the dual extremal ray. This is the usual contractibility of big nef faces, stated in [Nikulin–Shokurov, §4.1, pp. 34–35](https://arxiv.org/pdf/alg-geom/9401010v2).

The rank calculation for (3) in [reducible-cubic-contraction-finiteness.md](reducible-cubic-contraction-finiteness.md#rank-two-hessian-locus) shows that there is no type-II contraction and that every type-III exceptional divisor $E$ satisfies

$$
\ell(E)=0,\qquad E^3=0.
\tag{4}
$$

For clarity, the ingredients are that $\ell(e)\ne0$ forces $\operatorname{rank}T(e,-,-)\ge n-1$, while a type-II divisor has rank one and positive cube and a type-III divisor has rank two. Since small contractions are excluded, all the other facets are type III.

Denote their dual extremal rays by $\mathbb R_{\ge0}f_i$, their exceptional primes by $E_i$, and their number by $r$. Normalize $f_i$ as the whole general conic fibre, so $f_i(E_i)=-2$. The whole dual cone is

$$
\overline{\operatorname{NE}}(X)
=\operatorname{cone}(\ell,f_1,\ldots,f_r).
\tag{5}
$$

A pointed full-dimensional polyhedral cone in dimension $n$ has at least $n$ facets. Consequently,

$$
r\ge n-1.
\tag{6}
$$

## The exceptional intersection matrix

For each type-III divisor, including a nonnormal one, the factor identity of [type-iii-positive-sign-finiteness.md](type-iii-positive-sign-finiteness.md) gives

$$
q_{E_i}:=T(E_i,-,-)
=\frac14(f_i\otimes\gamma_i+\gamma_i\otimes f_i),
\qquad \gamma_i\in\overline{\operatorname{NE}}(X)\setminus\{0\},
\tag{7}
$$

with $f_i(E_i)=-2$ and $\gamma_i(E_i)=-E_i^3=0$. These identities follow from relative Picard number one and Cartier intersection; no normality assumption on $E_i$ is needed. The geometric input $E_if_i=-2$ and the two-dimensional numerical restriction space is recorded in [Uehara, notation (v) and Fact (iii), pp. 4 and 6](https://arxiv.org/pdf/math/0312498).

On the other hand, polarizing (3) and using $\ell(E_i)=0$ writes $q_{E_i}$ as a symmetric product with one factor $\ell$. The two factors of this rank-two quadratic form are unique. Because $f_i(E_i)=-2$ and $\ell(E_i)=0$, the $\ell$ factor cannot be $f_i$. Hence

$$
\gamma_i=a_i\ell,\qquad a_i>0.
\tag{8}
$$

Positivity follows by evaluating both covectors on an ample class. The exceptional primes $E_i$ are distinct: if two contractions had the same exceptional prime, (7)–(8) would identify their remaining factor $f_i$ and hence their extremal ray.

Fix an integral ample $H$ and set

$$
S_{ij}=HE_iE_j,\qquad k_i=\frac{a_i\ell(H)}4>0.
$$

Equations (4), (7), and (8) give

$$
\boxed{S_{ij}=k_i f_i(E_j).}
\tag{9}
$$

Thus $S$ is a symmetric integral matrix with negative diagonal $S_{ii}=-2k_i$ and nonnegative off-diagonal entries. For $i\ne j$, a general fibre of $E_i$ is not contained in the distinct effective prime $E_j$, so $f_i(E_j)\ge0$.

The restriction of the Hodge form $q_H$ to $L$ has signature $(1,n-2)$. Indeed, $G$ contains two independent nonzero nef classes. If one has positive $q_H$-square, then $L$ already contains a positive vector. If both have square zero, their sum has positive square by the Lorentzian Hodge index theorem. A hyperplane containing a positive vector in a space of signature $(1,n-1)$ has signature $(1,n-2)$.

All the $E_i$ lie in $L$. Therefore $S$ cannot be negative definite: if it were, the $E_i$ would be linearly independent and span a negative definite subspace of dimension $r\ge n-1$, whereas the negative index of $q_H|_L$ is only $n-2$. It follows that

$$
\lambda_{\max}(S)\ge0.
\tag{10}
$$

## A rational effective nef class

Choose $t$ large enough that $S+tI$ has all entries nonnegative. Perron–Frobenius supplies a nonzero vector $v\ge0$ with

$$
Sv=\lambda_{\max}(S)v\ge0.
$$

The eigenvector itself need not be rational. However, the feasible set

$$
\left\{w\in\mathbb R^r:
w\ge0,\quad Sw\ge0,\quad\sum_iw_i=1\right\}
\tag{11}
$$

is a nonempty rational polytope and therefore has a rational point. Use such a rational vector $v$ in (1). The resulting $A$ is an effective nonzero rational divisor, since $H^2E_i>0$ and some $v_i>0$.

By (4), $\ell(A)=0$. By (9),

$$
f_i(A)=\frac{(Sv)_i}{k_i}\ge0
\qquad\text{for every }i.
$$

Equation (5) now makes $A$ nef. Equation (3) gives $A^3=\ell(A)Q(A)=0$.

After clearing denominators, threefold log abundance applies to $(X,\delta A)$ for a sufficiently small positive rational $\delta$: the pair is klt and $K_X+\delta A=\delta A$ is nef. Thus a multiple of $A$ is semiample; this effective-nef semiampleness consequence is recalled in [Uehara, Fact (iv), p. 6](https://arxiv.org/pdf/math/0312498#page=6). Since $H^2A>0$ and $A^3=0$, its morphism has base dimension one or two. This proves the theorem.

## The reducible cubic

Assume the same rational-polyhedral and no-small-contraction hypotheses, with $n\ge4$, and suppose only that the intersection cubic is geometrically reducible. The nonconicality argument gives a factorization $\Phi=\ell Q$ over $\mathbb Q$ with a unique linear factor; see [reducible-cubic-contraction-finiteness.md](reducible-cubic-contraction-finiteness.md#nonconicality-and-factorization).

If a nonbig nef facet exists, the theorem already applies. Suppose no such facet exists. Every facet then contains a big nef class and defines a primitive type-III contraction: small contractions are excluded by hypothesis and type II by the rank calculation above. Write the dual cone as

$$
\overline{\operatorname{NE}}(X)=\operatorname{cone}(f_1,\ldots,f_r),
\qquad r\ge n.
\tag{12}
$$

Again $\ell(E_i)=0$ and $\gamma_i=a_i\ell$. Orient $\ell$ to have $\ell(H)>0$; this is possible because each $\gamma_i(H)>0$, and then every $a_i>0$. In particular $\ell$ is itself in the Mori cone, although it need not be extremal.

The exceptional primes are distinct for the same unique-factor reason as before, and their symmetric matrix $S_{ij}=HE_iE_j$ still satisfies (9). This time it is enough to observe

$$
\operatorname{rank}S\le
\dim\operatorname{span}\{E_1,\ldots,E_r\}
\le n-1<r.
$$

Thus $S$ is singular and cannot be negative definite. Its nonnegative Perron vector, followed by the rational-polytope replacement (11), yields a nonzero effective rational $A=\sum_i v_iE_i$ with $f_i(A)\ge0$ for every $i$. Equation (12) makes $A$ nef, while $\ell(A)=0$ gives $A^3=0$. Log abundance again produces the fibration.

Consequently,

$$
\boxed{\rho\ge4,\quad C\text{ rational polyhedral},\quad
\text{no small contraction},\quad\Phi\text{ reducible}
\ \Longrightarrow\ X\text{ admits a proper fibration}.}
\tag{13}
$$

No Chern-positivity hypothesis is used in (13). Combining (13) with an independently established rational-polyhedral reduction removes the whole reducible-cubic case of that reduction.

## Remaining scope

The construction uses every extremal ray in (5). Rational polyhedrality is essential to that finite list, and absence of small contractions is essential to realizing every remaining ray by an exceptional prime with the sign pattern (9).

The conclusion removes a Chern-null facet once that facet is known to be nonbig, and the corollary removes the reducible-cubic branch under the same cone hypotheses. It does not eliminate a Chern-null face of codimension two or more in the irreducible-cubic case, and it does not make an arbitrary rational Chern-null nef class effective. It supplies no uniform Hodge bound on its own.
