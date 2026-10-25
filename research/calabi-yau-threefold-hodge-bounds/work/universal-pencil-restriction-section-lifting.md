# Universal pencil restriction and section lifting

Date: 2026-10-25. Status: a new actual section-lifting criterion, pending separate mathematical review. Equality between the surface section count and the section count on a full double intersection forces those sections to come from the threefold. An integral parameter pencil removes the possible boundary torsion. In the free-selector setting, this excludes every literally descended two-section Lazarsfeld–Mukai series arising from a gonality pencil on a very general canonical curve.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model. Let $H$ be its actual integral nef-big minimum positive-volume movable selector, and put

$$
V=H^3,\qquad r=h^0(X,H)\ge3.
\tag{1}
$$

Let $B\in\operatorname{Pic}(X)$, with $e=H^2B<V$. Suppose that

$$
h^0(S,B|_S)\ge m
\quad\text{for a general }S\in|H|.
\tag{2}
$$

Choose a very general parameter pencil $\Lambda\simeq\mathbf P^1\subset|H|$ containing only integral members, and write its full scheme-theoretic base as

$$
C=S_0\cap S_1.
\tag{3}
$$

**Section-lifting criterion.** If $h^0(C,B|_C)=m$, then restriction is an isomorphism

$$
\boxed{H^0(X,B)\xrightarrow{\ \sim\ }H^0(C,B|_C).}
\tag{4}
$$

It is also an isomorphism onto $H^0(S,B|_S)$ for every member of $\Lambda$. Consequently, when $m\ge2$, the hypotheses contradict the minimum mixed-degree inequality. In particular, a persistent surface pencil of degree $0<e<V$ must satisfy

$$
\boxed{h^0(C,B|_C)\ge3.}
\tag{5}
$$

No normality of the members of $\Lambda$ is needed. The curve in (3) includes the complete base scheme of the chosen pencil; it is not replaced by the moving strict transform on a resolution.

## A parameter pencil with every member integral

The accepted strict section exclusion is

$$
h^0(X,H-D)\le1\qquad(D>0\text{ effective}),
\tag{6}
$$

as recorded in [the minimum-selector annihilator argument](minimum-selector-pencil-annihilator-bound.md#the-two-minimum-selector-inputs). It follows from the strict movable-volume decrement and the actual minimum.

Every nonintegral member of $|H|$ has a decomposition $H=D+E$ with $D,E$ nonzero effective integral divisors. This includes a nonreduced member by splitting off one component with multiplicity one. Equation (6), applied first to $E$ and then to $D$, gives

$$
h^0(D)\le1,\qquad h^0(E)\le1.
\tag{7}
$$

Strictness gives $\operatorname{Pic}^0(X)=0$, so $\operatorname{Pic}(X)$ is countable. Each pair of line-bundle classes in (7) contributes at most one nonintegral member. Thus the set of nonintegral members consists of at most countably many parameter points.

Since $\dim|H|=r-1\ge2$, the lines through any one such point form a proper closed subset of the Grassmannian of parameter lines. A very general line avoids all of them. It can simultaneously satisfy any required generality condition on its base curve. If a very general integral $S_0$ has already been fixed, the same argument applies to very general lines through $S_0$.

This produces an entire projective pencil of integral surfaces. Using only a general integral member would not suffice for the section-lifting argument below.

## The full double intersection controls every fibre

Upper semicontinuity promotes (2) to every member of $|H|$, because the universal divisor family is proper and flat and the locus $h^0\ge m$ is closed.

The sections defining $S_0,S_1$ have no common prime divisor: both surfaces are integral and distinct. They form a regular sequence on smooth $X$, so $C$ is a Cartier divisor of class $H|_S$ on every integral member $S$ of $\Lambda$. Its restriction sequence is

$$
0\longrightarrow(B-H)|_S
\longrightarrow B|_S
\longrightarrow B|_C\longrightarrow0.
\tag{8}
$$

A nonzero section of $(B-H)|_S$ would give an effective Cartier divisor on integral $S$. Its degree against the nef divisor $H|_S$ would be nonnegative, whereas

$$
(H|_S)\bigl((B-H)|_S\bigr)=e-V<0.
\tag{9}
$$

Therefore $H^0(S,(B-H)|_S)=0$. Restriction in (8) is injective for every member, including special singular or nonnormal members. If $h^0(C,B|_C)=m$, semicontinuity and (8) give

$$
h^0(S,B|_S)=m\qquad(S\in\Lambda).
\tag{10}
$$

## The direct image is the constant section bundle

Let

$$
\mathcal S_\Lambda
=\{(x,[s])\in X\times\Lambda:s(x)=0\},
\qquad p:\mathcal S_\Lambda\to X,
\qquad q:\mathcal S_\Lambda\to\Lambda.
\tag{11}
$$

The regular-sequence description identifies $p$ with $\operatorname{Bl}_C X\to X$. The family $q$ is flat, its fibre over $[s]$ is the original Cartier surface $S$, and the base supplies a closed product $C\times\Lambda\subset\mathcal S_\Lambda$.

Set $\mathcal E=q_*p^*B$. This is a coherent torsion-free sheaf on the smooth curve $\Lambda$, hence a vector bundle. Its rank is the generic section count $m$. The degree-zero base-change map

$$
\mathcal E\otimes k([s])\longrightarrow H^0(S,B|_S)
$$

is injective: locally on $\Lambda$, apply $q_*$ to multiplication by a uniformizer on the flat line bundle $p^*B$. Both sides have dimension $m$ by (10), so this map is an isomorphism at every point. Thus no surjectivity of base change is being assumed at the boundary.

Restriction to $C\times\Lambda$ gives a bundle map

$$
\mathcal E\longrightarrow H^0(C,B|_C)\otimes\mathcal O_\Lambda.
\tag{12}
$$

Its fibre is the injective map in (8). Both bundles have rank $m$, and it is an isomorphism at every fibre. Hence (12) is an isomorphism globally.

Because $X$ is normal and $p$ is proper birational, $p_*\mathcal O_{\mathcal S_\Lambda}=\mathcal O_X$. Projection formula and (12) now give

$$
\begin{aligned}
H^0(X,B)
&=H^0(\mathcal S_\Lambda,p^*B)\\
&=H^0(\Lambda,\mathcal E)
=H^0(C,B|_C).
\end{aligned}
\tag{13}
$$

These identifications are the actual restriction maps, proving (4). If $m\ge2$, removing the fixed divisor from $|B|$ gives a nonzero integral movable class of mixed degree at most $e<V$, contradicting [the minimum mixed-degree theorem](minimum-selector-linear-pencil-transfer.md#the-mixed-degree-of-every-movable-divisor).

## Complete gonality and a literal surface extension

Suppose now that $H$ is free, and choose a very general smooth $S\in|H|$ and a very general smooth curve

$$
C\in|K_S|,\qquad K_S=H|_S.
$$

Restriction $H^0(X,H)\to H^0(S,K_S)$ is surjective because $H^1(X,\mathcal O_X)=0$. Thus $C$ is the full intersection $S\cap S'$ for a suitable $S'\in|H|$, and the associated parameter line may be chosen as above.

Choose $S$ outside the countable union of proper jumping loci for $h^0(S,B|_S)$, as $B$ runs over $\operatorname{Pic}(X)$. Any ambient $B$ with $h^0(S,B|_S)\ge2$ then satisfies (2) with $m=2$.

If $B|_C$ is a gonality line bundle, it has exactly two sections: three sections would leave a pencil after subtracting one point, contradicting minimal degree. Therefore, if

$$
0<H^2B<V,\qquad h^0(S,B|_S)\ge2,
\qquad B|_C\text{ computes gonality},
\tag{14}
$$

the section-lifting criterion produces the forbidden ambient moving series. This is an effective-section conclusion once the literal restriction in (14) is available.

## The two-section Lazarsfeld–Mukai branch

Retain the free-selector setting above. Let $E$ be a gonality pencil of degree $k$ on $C$, with $V>4k$. The accepted [surface instability construction](minimum-selector-linear-pencil-transfer.md#the-surface-kernel-needs-only-its-positive-cone) gives

$$
0\longrightarrow\mathcal O_S(-Q)
\longrightarrow\mathcal F
\longrightarrow\mathcal I_Z(Q-K_S)\longrightarrow0,
\qquad\mathcal F\subset\mathcal O_S^2,
\tag{15}
$$

where the two induced sections of $Q$ have no common curve, and

$$
0<K_SQ<V/2.
\tag{16}
$$

Assume that $Q$ literally equals $B|_S$ for an ambient line bundle $B$. Then

$$
\boxed{h^0(S,Q)\ge3.}
\tag{17}
$$

Indeed, suppose $h^0(S,Q)=2$. The two sections in (15) are the complete section space of $Q$, so their finite base scheme depends only on the line bundle $Q$. Since $q(S)=0$, its Picard group is countable. The free system $|K_S|$ admits a very general member avoiding the finite base schemes of every two-section line bundle with no fixed curve. This generality may be imposed before the destabilizing $Q$ is selected.

On that $C$, the two sections of $Q$ have no common zero. By the defining Lazarsfeld–Mukai evaluation sequence, their vector lies in

$$
\ker\bigl(\mathcal O_C^2\to E\bigr)\simeq E^{-1}.
$$

The map $Q^{-1}|_C\to\mathcal O_C^2$ is a subbundle inclusion because the two sections have no common zero. Its image equals the displayed kernel, so

$$
\boxed{Q|_C\simeq E,\qquad K_SQ=k,
\qquad h^0(C,Q|_C)=2.}
\tag{18}
$$

Now (14) applies and gives the contradiction. The argument allows $Q^2>0$; in that case its finite surface base is avoided by the very general curve. If $Q^2=0$, the two sections have no base points anywhere, so the same exclusion holds directly.

When restriction $\operatorname{Pic}(X)\to\operatorname{Pic}(S)$ is surjective, every such destabilizing $Q$ is subject to (17). One sufficient actual scope is free $H$ with a small full-ring model, where the [moving Noether–Lefschetz theorem](birational-moving-noether-lefschetz.md) gives literal class descent on very general $S$.

## The remaining distinction

The theorem closes an equality-of-section-spaces interface. It does not prove that every surface series stays complete after restriction to $C$. In particular, a surviving literally descended Lazarsfeld–Mukai series has at least three surface sections, so the chosen two-dimensional subspace can vary and its base on $C$ need not be the fixed base of a complete pencil.

For a nonfree selector, the full intersection (3) can contain the original curve base and nonreduced structure. Sections on a moving strict transform or on its normalization are not automatically sections of $B|_C$ on that full scheme. The separate [exceptional-correction descent theorem](exceptional-correction-residual-descent.md) treats integral corrections over the actual Du Val surface; it does not identify them with the full double-intersection section space required here.

Thus higher polynomial kernel variation cannot obstruct (4) once the complete restriction count agrees. The unresolved input is obtaining that equality, or literal descent, for the remaining surface series.
