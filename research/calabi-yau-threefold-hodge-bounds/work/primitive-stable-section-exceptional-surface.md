# Primitive stable section and nonnormal exceptional surface

Research date: 2026-10-22. Status: new deductions from effective nonvanishing, stable-surface inequalities, and the unit's primitive birationality theorem; complete arguments below, pending separate mathematical review. No absolute Hodge bound or globally free primitive polarization is obtained.

Continuation: [the exceptional-normalization budget](exceptional-normalization-fibre-budget.md) bounds the total numerical weight of contracted prime divisors by four, so each has class $aL$ with $a\le4$, and there are at most four conductor components of degree greater than two. Their general contracted curves have arithmetic genus at most one. On the normalization fibration, the marked-section cover satisfies $2\le k\le11$ and the cover of the image curve has degree $\delta\le3a\le12$. The case $k=1$ is excluded: extension at the generic point of the marked base curve forces global descent and an impossible ambient pencil. The remaining obstruction is therefore full conductor compatibility already at that generic point, rather than an independent vertical or isolated indeterminacy problem.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold and let $L$ be an ample Cartier divisor. Put $d=L^3$ and $c=c_2(X)\cdot L$. Then

$$
\boxed{c\le10d+24.}
\tag{1}
$$

This applies without a Picard-rank assumption or freeness of $L$. It improves the available arbitrary-ample estimate $c\le36d+12$ for $d\ge2$.

For the geometric statements, assume $\rho(X)=1$, $L$ is numerically primitive, and $d\ge730$. Let $\mathfrak b$ be the complete base ideal of $|L|$, and let

$$
\phi:X\dashrightarrow Y\subset\mathbf P H^0(X,L)^*
$$

be its birational map, supplied by [primitive birationality](primitive-birationality-divisible-dual-span.md). The following hold.

* For every divisorial valuation $v$, one has $v(\mathfrak b)\le A_X(v)$. In particular, every base curve has generic vanishing order one or two, and every point has base order at most three.
* A general $D\in|L|$ is integral and Gorenstein stable. Its reduced nonnormal locus $T$ is exactly the union of the base-curve components having generic order two. Thus $D$ is normal exactly when all base curves have generic order one.
* If $B\subset T$ is integral and $e=L\cdot B$, then

    $$
    e\ge2g(B^\nu)-2+
    \sum_{p\in T_{\mathrm{sing}}}\mu_p(B).
    \tag{2}
    $$

    In particular, $e\le2$ implies $p_a(B)\le2$.
* If $B\subset T$ instead satisfies $L\cdot B>2$, then there is a **nonnormal prime divisor** $P\subset X$ containing $B$, swept by integral curves $C$ with $L\cdot C=2$, such that $\phi(P)$ is a curve and every general such $C$ is contracted. Each such $C$ meets the complete base locus at exactly one point $b\in B$, and every nonzero restricted section has zero divisor $2b$ on its normalization.

The last statement sharpens the previous pointwise inclusion $\operatorname{Bs}|L|\subset\bigcup_{L\cdot C\le2}C$. It does not replace that inclusion by an unsupported bound on the degree of every base-curve component.

## Stable section and Chern bound

[Kawamata, *On effective non-vanishing and base-point-freeness*, Proposition 4.2, p. 9](https://arxiv.org/pdf/math/0003169v2#page=9), proves that for a complete threefold with Gorenstein canonical singularities, $K_X\sim0$ and an ample Cartier divisor $L$, a general $D\in|L|$ exists and the pair $(X,D)$ is log canonical. In particular, $D$ is semi-log-canonical.

In the smooth setting, $D$ is a Cartier hypersurface and hence Gorenstein. Adjunction gives

$$
\omega_D\simeq L|_D,\qquad K_D^2=d.
\tag{3}
$$

Its canonical line bundle is ample. It is connected: the divisor sequence and Kodaira vanishing give $H^0(D,\mathcal O_D)=\mathbf C$. Thus $D$ is a connected Gorenstein stable surface, whether or not it is normal or irreducible.

Strictness and the sequence $0\to\mathcal O_X\to L\to\omega_D\to0$ give

$$
p_g(D)=h^0(X,L)-1=\frac d6+\frac c{12}-1.
\tag{4}
$$

[Liu–Rollenske, *Geography of Gorenstein stable log surfaces*, Theorem 4.1, p. 10](https://arxiv.org/pdf/1307.1999#page=10), gives $p_g(D)<K_D^2+2$ for a connected Gorenstein stable surface with empty boundary. Integrality therefore gives $p_g(D)\le d+1$. Substitution in (4) proves (1).

This application uses the stable-surface inequality rather than applying the classical smooth Noether inequality to a possibly nonnormal member of $|L|$. No novelty is claimed for the cited inputs.

## Base order and normality

Resolve the complete base ideal and then choose a general member of its moving linear system. For every exceptional prime $E$, the multiplicity of that member along $E$ is $v_E(\mathfrak b)$. Log canonicity of $(X,D)$ gives

$$
\boxed{v_E(\mathfrak b)\le A_X(E).}
\tag{5}
$$

Equivalently, the ideal $\mathfrak b$ has log canonical threshold at least one. The inequality holds for all divisorial valuations, not only those occurring on the first blowup.

The blowup of a smooth generic point of a curve in a smooth threefold has log discrepancy two; the blowup of a point has log discrepancy three. Consequently

$$
\operatorname{ord}_B(\mathfrak b)\le2,
\qquad
\operatorname{ord}_x(\mathfrak b)\le3.
\tag{6}
$$

In the primitive rank-one setting, every effective member of $|L|$ is integral: an effective decomposition would express the primitive numerical coefficient one as a sum of positive integers. Since $h^0(L)\ge d/6>2$, the complete system has no fixed divisor.

Bertini makes a general $D$ smooth outside the base locus. At the generic point of a base curve of order one, a general defining section has a nonzero linear normal term, so $D$ is smooth there. At a base curve of order two, every section has zero differential at its generic point, so $D$ is singular along that curve. Since $D$ is an integral Cartier surface, it satisfies $S_2$, and normality is equivalent to regularity in codimension one. This proves the asserted normality criterion. Its nonnormal locus is reduced because $D$ is semi-log-canonical.

The order statement is not a bound on the thickness of the base scheme. For example, in a regular transverse two-dimensional formal local ring, the ideals

$$
J_N=(xy,x^N,y^N)\subset\mathbf C[[x,y]],\qquad N\ge3,
\tag{7}
$$

have order two, log canonical threshold one, and colength $2N-1$. The containment $(xy)\subset J_N$ gives threshold at least one, while the first blowup gives the reverse inequality. A general member has a nondegenerate quadratic term $xy$ and hence is a node. This is a local ideal calculation, not a construction of a global Calabi–Yau family; it shows exactly why (5)–(6) alone cannot bound base-scheme length or blowup defects.

## Conductor inequality

Let $T\subset D$ be the reduced nonnormal locus. [Liu–Rollenske, *Pluricanonical maps of stable log surfaces*, Lemmas 4.6–4.7, pp. 17–19](https://arxiv.org/pdf/1211.1291v4#page=17), describe its singularities as ordinary multi-nodes and bound the canonical degree of every conductor subcurve. Applied to an integral $B\subset T$ and (3), their inequality is exactly (2).

The arithmetic-genus consequence uses the ambient embedding. An ordinary $\mu$-multi-node has embedding dimension $\mu$; since $T$ is a closed curve in the smooth threefold $X$, one has $\mu_p(T)\le3$. The same source gives

$$
p_a(B)=g(B^\nu)+\sum_{p\in B_{\mathrm{sing}}}(\mu_p(B)-1).
\tag{8}
$$

When $e\le2$, equation (2) gives $g\le2$. If $g=2$, then $e=2$ and the sum in (2) vanishes, so $B$ is smooth. If $g=1$, its singularity budget is at most two, allowing at most one ordinary double point. If $g=0$, that budget is at most four, allowing at most two ordinary double points or one ordinary triple point. Equation (8) gives $p_a(B)\le2$ in every case. Smooth branches of $B$ meeting another conductor component also use the budget in (2), so they do not weaken the conclusion.

## A high-degree conductor forces contracted degree-two curves

Let $B\subset T$ be integral with $L\cdot B>2$. Choose $b\in B$ general enough that $B$ is smooth there, no other base-curve component passes through it, and every section of $L$ lies in $\mathcal I_B^2$ near $b$.

The [local freeness consequence](primitive-birationality-divisible-dual-span.md#base-locus-and-bounded-branch) produces an integral curve $C$ through $b$ with $e=L\cdot C\le2$. It cannot be contained in the complete base locus: the only base-curve component through $b$ is $B$, whose degree is greater than two. Some section of $L$ therefore restricts nontrivially to $C$.

On the normalization $\nu:C^\nu\to C$, the zero divisor of every nonzero restricted section has degree $e$, while its contribution over $b$ is at least $2\operatorname{mult}_b(C)$. Consequently

$$
e=2,\qquad\operatorname{mult}_b(C)=1,
\qquad\operatorname{div}(\nu^*s)=2b.
\tag{9}
$$

Thus $C$ is smooth at $b$, all nonzero restrictions are proportional, and $\phi$ contracts $C$. Moreover

$$
C\cap\operatorname{Bs}|L|=\{b\}
\quad\text{set-theoretically}.
\tag{10}
$$

The degree-at-most-two Chow spaces are of finite type. Since they supply such a curve through every sufficiently general $b\in B$, an irreducible incidence component dominates $B$. Choose a one-parameter subfamily still dominating $B$. Its curves are distinct because $B$ itself has degree greater than two. Their union therefore closes to a prime surface $P$ containing $B$. The curves cover $P$ and are contracted, so $\dim\phi(P)\le1$.

No prime divisor of $X$ can be contracted to a point by this primitive system. Indeed, write $P\equiv aL$, $a\ge1$. The restriction map

$$
H^0(X,L)\longrightarrow H^0(P,L|_P)
$$

has kernel $H^0(X,L-P)$, of dimension at most one. For $a>1$ it is zero by negativity; for $a=1$ a nonzero section of the numerically trivial line bundle would trivialize it. A constant rational image of $P$ would make the restriction image at most one-dimensional, forcing $h^0(X,L)\le2$, contrary to $d\ge730$. Thus

$$
\dim\phi(P)=1.
\tag{11}
$$

## The exceptional surface is nonnormal

Suppose, for a contradiction, that the surface $P$ just constructed is normal. Its singular locus is finite. If its general family member $C$ meets that locus, one singular point $p$ belongs to every general member of an irreducible subfamily covering $P$. The marked point $b$ varies along $B$, so (10) forces $p\notin\operatorname{Bs}|L|$. The rational map $\phi$ is therefore regular at $p$. Since each $C$ is contracted and contains $p$, all these curves have the same image $\phi(p)$, contradicting (11).

Hence a general $C$ avoids $\operatorname{Sing}(P)$ and is a Cartier divisor on $P$. Write $P\equiv aL$. The ample divisor $L|_P$ has square $ad$, and Hodge index gives

$$
C^2\le\frac{(L\cdot C)^2}{ad}=\frac4{ad}<1.
\tag{12}
$$

The moving curves have nonnegative self-intersection and integral Cartier intersection, so $C^2=0$. This use of Hodge index on a normal surface can be seen by pulling back the Cartier classes to a resolution; a general $C$ is disjoint from the exceptional locus.

The divisor sequence on $X$ and Kodaira vanishing give $H^1(P,\mathcal O_P)=0$. The Cartier members of a connected curve family are therefore linearly equivalent. Two distinct general members have intersection zero and hence are disjoint. They generate a free pencil

$$
f:P\longrightarrow\mathbf P^1
$$

with fibre class $C$. Its degree against the normal divisor is

$$
C\cdot P|_P=2a<\sqrt{a^3d}-1=\sqrt{P^3}-1.
\tag{13}
$$

Indeed, $d>9$ already suffices for (13), uniformly in $a\ge1$.

[Paoletti, Theorem 3.1(i)](https://arxiv.org/pdf/alg-geom/9303005#page=9), applies to a reduced irreducible ample divisor in a smooth threefold; smoothness of the divisor is not required. It extends $f$ to a nonconstant morphism $X\to\mathbf P^1$, as in [the existing pencil-extension argument](rank-eight-ruling-pencil-extension-bound.md#surface-lemma). This contradicts $\rho(X)=1$, because a fibre divisor is nonzero nef and has zero square against an ample divisor. Therefore $P$ is nonnormal.

The high-degree conductor alternative has thus been reduced to a nonnormal ample divisor contracted onto a curve and covered by degree-two curves with the exact base intersection (9)–(10). The proof does not eliminate such divisors, bound the number of small conductor components, or control the order-one part of the base ideal. Those are the remaining geometric issues before primitive birationality can be promoted to a free or very ample model useful in the quadric argument.
