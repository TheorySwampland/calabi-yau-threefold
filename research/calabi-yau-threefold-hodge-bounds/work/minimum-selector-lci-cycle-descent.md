# Lci curve descent for a minimum selector

Date: 2026-10-23. Status: new deduction, pending separate mathematical review. The nonreduced lci spinor calculation extends to an arbitrary-rank minimum movable-volume selector. An auxiliary ample divisor detects strict regeneration descent even on curves contracted by the nef selector. Combining descent with generic flatness excludes an entire pure lci curve as the general coordinate base of any rank-six relation component above volume $48$. The argument allows nilpotent structure and does not require nonnegative arithmetic genus.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model. Let $H$ be an integral nef divisor attaining the minimum positive integral closed-movable volume, and suppose its complete system is free and birational. Put

$$
d=H^3>0,
\qquad c=c_2(X)H\ge2d.
\tag{1}
$$

Fix an integral ample divisor $P$ on $X$. Suppose a genuine rank-six relation has three-dimensional coordinate image and its entire coordinate base is a nonempty pure lci curve $C$. The curve may be nonreduced, reducible or disconnected. Write $[C]$ for its fundamental cycle, including the generic scheme lengths, and set

$$
s=H[C]\ge0,
\qquad \lambda_P(C)=P[C]>0.
\tag{2}
$$

Then

$$
\boxed{d+3s\le48
\quad\text{or there is a genuine rank-six relation with }
\lambda_P(C_{\mathrm{new}})<\lambda_P(C).}
\tag{3}
$$

The one-dimensional support of the new base is contained in $C_{\mathrm{red}}$, every generic scheme length is nonincreasing, and at least one decreases. The new base need not be lci or pure and can contain isolated or embedded point structure. Its one-dimensional fundamental cycle is the one used in (3).

There are two selection consequences.

* A relation minimizing $\lambda_P$ among all genuine rank-six relations cannot have an entire pure lci curve base and three-dimensional coordinate image if $d>48$.
* More strongly, if an irreducible component of the exact-rank-six relation locus has general three-dimensional coordinate image and general entire base a nonempty pure lci curve, then at a general point

    $$
    \boxed{d+3H[C]\le48.}
    \tag{4}
    $$

The second conclusion applies to the reduced underlying component even when the relation scheme is generically nonreduced. The regeneration takes place inside the original component; a change of Hilbert polynomial prevents a strict cycle decrease there. It does not require successive regenerated bases to remain lci.

There is also a direct estimate retaining the nonreduced cohomology. For the two spinor hulls $E,F$, put

$$
u=\min\{h^0(E),h^0(F)\}-4,
\qquad t=h^0(C,\mathcal O_C).
$$

Then

$$
\boxed{s\le11+2u,
\qquad d\le81+12u+6t.}
\tag{5}
$$

Neither $t$ nor $u$ is asserted uniformly bounded here. Equation (5) records the exact additional global-function term that remains when negative arithmetic genus and nilpotent sections are allowed.

## Selector and local input

The established minimum-selector facts give

$$
h^0(X,H-D)\le1\quad(D>0\text{ effective}),
\tag{6}
$$

and every nonzero integral closed-movable class $M$ is big and satisfies

$$
H^2M\ge d^{2/3}\operatorname{vol}(M)^{1/3}\ge d.
\tag{7}
$$

There is no nonzero rank-at-most-four quadratic relation in $H^0(X,H)$. These are the [divisor-section exclusion](free-minimum-reduced-vertex-bound.md#divisor-section-exclusion), [mixed minimum inequality](minimum-volume-birationality.md#a-mixed-intersection-bound-from-the-actual-minimum), and [low-rank exclusion](rank-six-complete-base-selection-obstruction.md#a-minimum-movable-selector-has-no-rank-at-most-four). In particular, no six-dimensional coordinate system has a fixed divisor, so its base always has dimension at most one.

The local lci normal form and duality in [the nonreduced lci calculation](nonreduced-lci-vertex-cycle-descent.md#structure-on-the-entire-lci-curve) require neither reducedness nor a Picard-rank assumption. They give locally free rank-two hulls $E,F$ of determinant $H$, canonical image sheaves $E',F'$, and invertible sheaves $A,B$ on the entire scheme $C$, with

$$
0\longrightarrow F^*\longrightarrow\mathcal O_X^4
\longrightarrow E\longrightarrow i_*A\longrightarrow0,
$$

$$
0\longrightarrow E^*\longrightarrow\mathcal O_X^4
\longrightarrow F\longrightarrow i_*B\longrightarrow0,
\qquad A\otimes B\simeq\omega_C.
\tag{8}
$$

Both $H|_C\otimes A^{-1}$ and $H|_C\otimes B^{-1}$ are globally generated on $C$ itself. This assertion includes the nilpotent directions.

Set

$$
\chi_0=\chi(\mathcal O_C),\quad
\epsilon=\chi(A),\quad
\alpha=c_2(E)H,\quad\beta=c_2(F)H.
$$

The accepted scheme-theoretic Chern identities are

$$
\alpha+\beta=d-s,
\qquad\beta-\alpha=2\epsilon,
\qquad
\chi(E)+\chi(F)=\frac{c-d+3s}{6}.
\tag{9}
$$

The blowup may be nonnormal. Its moving Cartier class and exceptional Cartier divisor pull back to a smooth resolution, where the existing intersection calculation reads

$$
V=L^3=d-3s-2\chi_0>0,
\qquad b=L^2Z=2s+2\chi_0\ge0,
\qquad d=V+s+b.
\tag{10}
$$

Here $V>0$ uses the three-dimensional image hypothesis. The arithmetic genus is $1-\chi_0$, which can be negative. No replacement by the genus of $C_{\mathrm{red}}$ is made.

## Stability and canonical section

The [movable-quotient stability criterion](minimum-selector-integral-curve-vertex-bound.md#stability-from-movable-quotients) applies to $E,F$ without any reducedness hypothesis. Their canonical sections generate off codimension two, and a dual section would place the coordinate image in a spinor plane, contradicting its dimension. Thus every torsion-free rank-one quotient has a nonzero integral movable determinant $D$ satisfying $H^2D\ge d$.

For a fixed ample divisor $P_0$, pseudoeffectivity gives $D(H+\varepsilon P_0)^2\ge d$, while the slope of either hull tends to $d/2$. Consequently both bundles are stable for all sufficiently small positive rational $\varepsilon$, and Bogomolov followed by the limit gives

$$
\alpha\ge d/4,
\qquad\beta\ge d/4,
\qquad s\le d/2.
\tag{11}
$$

The same quotient argument excludes a subpencil in either hull. This is the rank-independent replacement for every primitive-Picard stability input of the older nonreduced calculation.

On the smooth resolution of the coordinate map, the two pulled-back spinors are globally generated, have determinant $L$, and satisfy $Lc_2=V/2>0$ and $s_3=0$. A fifth section would produce a rank-three or rank-four relation by [the rank-independent zero-Segre theorem](rank-six-complete-base-selection-obstruction.md#an-extra-zero-segre-section-produces-lower-rank). Multiplication by the fixed exceptional section would give that relation in $H^0(X,H)$, which is excluded. Therefore the two pulled-back bundles have exactly four sections. The canonical images inject into their direct images, so

$$
h^0(E')=h^0(F')=4.
\tag{12}
$$

No normality assertion for the original blowup is needed. Cohomology of (8), (12), and local freeness gives

$$
H^2(E)=H^2(F)=H^3(E)=H^3(F)=0.
\tag{13}
$$

In particular, if both hulls have only four sections, (9), (13), and $c\ge2d$ give $d+3s\le48$. If this numerical alternative fails, at least one hull has an extra global section.

## Auxiliary ample cycle descent

Assume $h^0(E)>4$, exchanging the two hulls if necessary. By (12), an extra section maps nontrivially into $H^0(C,A)$. Since $C$ is pure Cohen–Macaulay and $A$ is invertible, it is nonzero at the generic associated point of some irreducible component of $C_{\mathrm{red}}$. It can be nilpotent there; nonvanishing on the reduced generic fibre is not required.

At a generic point $\eta_i$ of a reduced component $C_i$, put $R_i=\mathcal O_{X,\eta_i}$. This is a regular local ring of dimension two. The lci normal form gives

$$
E'_{\eta_i}=R_i\oplus I_i\subset E_{\eta_i}\simeq R_i^2,
\qquad I_i\text{ a parameter ideal},
\qquad\mu_i=\ell_{R_i}(R_i/I_i).
\tag{14}
$$

The full global evaluation has image $R_i\oplus J_i$, with $I_i\subseteq J_i$, and at least one inclusion is strict. The [strict local colength lemma](nonreduced-lci-vertex-cycle-descent.md#strict-local-colength-descent) gives, for the determinant ideal of a general four-section evaluation,

$$
0\le\mu_i^{\mathrm{new}}\le\mu_i,
\qquad \mu_j^{\mathrm{new}}<\mu_j\text{ for at least one }j.
\tag{15}
$$

Its decisive input is $e(I_i)=\ell(R_i/I_i)$ for a parameter ideal. After retaining a unit column, three general bottom entries generate the determinant ideal. A two-element reduction of $J_i$ has colength $e(J_i)\le e(I_i)$; if a third generator is needed, it strictly lowers colength. If $J_i$ itself is a parameter ideal properly containing $I_i$, its colength is already strictly smaller. This is a length statement, not a claim that Samuel multiplicity always decreases.

The no-subpencil [five-section determinant lemma](global-section-quadric-regeneration.md#five-sections-produce-six-independent-determinants) makes the six determinants of a general four-space independent. They therefore define a genuine rank-six relation. The [general evaluation argument](global-section-quadric-regeneration.md#general-evaluation-removes-every-movable-curve) creates no curve support outside $C_{\mathrm{red}}$, because the original canonical sections already generate $E$ there. The finitely many conditions in (15) and these two generality conditions hold simultaneously on a nonempty open set.

The new one-dimensional fundamental cycle is consequently

$$
[C_{\mathrm{new}}]=\sum_i\mu_i^{\mathrm{new}}[C_i],
\qquad [C]=\sum_i\mu_i[C_i].
$$

Since $PC_i>0$ for every reduced component, (15) yields

$$
\boxed{P[C_{\mathrm{new}}]<P[C].}
\tag{16}
$$

This proves (3). Unlike the earlier very ample selector argument, it does not require $HC_i>0$. A strict decrease supported entirely on an $H$-null component still contributes positively to (16).

The same regenerated hull is $E$: its canonical image agrees with $E$ off codimension two, and reflexive extensions across that complement are unique. The complementary hull and the new base need not remain in the original lci class. Thus (16) is not used as an unconditional iteration theorem.

## Component consequence

Fix $X,H$ and let $\mathcal R_6$ be the reduced underlying exact-rank-six locus in the projective space of quadratic relations. The rank-six support is a rank-six vector bundle over this locus. Its evaluation defines the universal coordinate-base scheme in $X\times\mathcal R_6$.

Let $\mathcal T$ be an irreducible component with general three-dimensional coordinate image and general entire base a nonempty pure lci curve. By [generic flatness](https://stacks.math.columbia.edu/tag/052A), choose a dense open $\mathcal T^\circ$ on which the universal base is flat, and remove all intersections with the other irreducible components. The Hilbert polynomial for $P$ is constant on this open. Its linear coefficient is $P$ intersected with the one-dimensional fundamental cycle.

Choose a point $[Q]\in\mathcal T^\circ$ whose base is the pure lci curve $C$. Suppose $d+3H[C]>48$. The preceding argument supplies an extra section of one locally free hull $E$. Keep this bundle fixed and let

$$
\mathcal U\subset\operatorname{Gr}(4,H^0(X,E))
\tag{17}
$$

be the open set where the six determinants are independent. It is nonempty and irreducible and contains the original canonical four-space $u_0$. The Plücker relation on each four-space gives a regular morphism

$$
\Phi:\mathcal U\longrightarrow\mathcal R_6,
\qquad\Phi(u_0)=[Q].
\tag{18}
$$

The closure of its irreducible image lies in an irreducible component containing $[Q]$. By the choice of $[Q]$, that component is uniquely $\mathcal T$. Thus $\Phi^{-1}(\mathcal T^\circ)$ is a nonempty open subset of $\mathcal U$.

Intersect this open with the nonempty open of four-spaces satisfying the strict decrease (16) and creating no new curve support. At a point of the intersection, the regenerated base lies in the same flat family as $C$, so it has the same Hilbert polynomial and the same linear coefficient $P[C]$. Equation (16) contradicts that coefficient equality. This proves (4).

New isolated points or embedded point structure cannot compensate for the decrease: they affect only the constant term of a curve's Hilbert polynomial. Nor is generic reducedness of the relation scheme required. The parameter $\mathcal U$ is reduced, so its morphism to that scheme factors through the reduced underlying locus used above. Smoothness of $[Q]$ is unnecessary; uniqueness of its irreducible component and membership in the flat open suffice.

## A numerical estimate retaining nilpotents

The global generation on the whole curve in (8) gives a useful replacement for normalization estimates. Let $J=H|_C$. A general section of the globally generated line bundle $J\otimes B^{-1}$ is a nonzerodivisor on $C$: it avoids the finitely many generic associated points, and $C$ has no embedded associated points. Multiplication therefore embeds $B$ into $J$.

Similarly, a general section of $J$ is a nonzerodivisor and gives

$$
0\longrightarrow\mathcal O_C\longrightarrow J
\longrightarrow Q\longrightarrow0,
\qquad\ell(Q)=\deg J=s.
\tag{19}
$$

Consequently

$$
\boxed{h^0(C,A)\le s+t,
\qquad h^0(C,B)\le s+t,
\qquad t=h^0(C,\mathcal O_C).}
\tag{20}
$$

This remains valid when $s=0$, and makes no reducedness or arithmetic-genus assumption. For a connected reduced curve, $t=1$. More generally, $t$ is the number of connected components of $C_{\mathrm{red}}$ plus the dimension of the global nilpotent functions. Thus (20) retains precisely the global-function contribution that restriction to the reduction would lose.

Exchange the hulls so that $h^0(E)=4+u$. The no-subpencil determinant estimate, together with nef-big vanishing and Riemann–Roch, gives

$$
h^0(F)\le\frac{r+3}{2},
\qquad r=h^0(H)=\frac{2d+c}{12}.
$$

Using (9) and (13) and clearing denominators yields

$$
\frac{c-d+3s}{6}\le4+u+\frac{r+3}{2},
\qquad
3(c-2d)+12s\le132+24u.
\tag{21}
$$

Since $c\ge2d$, this gives $s\le11+2u$. On the other hand, (8), (12), and (20) give $h^0(F)\le4+s+t$. Hence

$$
\frac{d+3s}{6}
\le\chi(E)+\chi(F)
\le8+u+s+t,
$$

so

$$
d\le48+6u+3s+6t
\le81+12u+6t.
\tag{22}
$$

This proves (5). It improves the normalization-based component count when $t$ is small, while retaining the nilpotent contribution for a nonreduced curve. It does not infer a uniform bound from negative arithmetic genus.

## Remaining obstruction

For $d>48$, a rank-six component with three-dimensional general projection cannot have an entire pure lci general coordinate base. Together with the already bounded finite-base and surface-image alternatives, this directs the remaining component analysis to non-lci curve structure or additional point defects.

The result does not say that a special pure lci relation cannot occur above volume $48$. Regeneration from such a point can leave its special Hilbert-polynomial stratum. Nor does the global cycle minimum force that minimizing base to be lci. The strict local lemma uses a parameter ideal at its starting point, so its failure for general three-generator ideals remains a substantive obstruction after reconstruction. The original unrestricted Hodge bound is not concluded.
