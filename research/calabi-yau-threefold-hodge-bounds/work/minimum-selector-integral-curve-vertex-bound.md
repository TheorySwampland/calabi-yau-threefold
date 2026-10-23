# Minimum selector with an integral curve vertex

Date: 2026-10-23. Status: new deduction, pending separate mathematical review. A free birational minimum movable-volume selector whose entire rank-six coordinate base is a reduced integral locally complete-intersection curve has cube at most $123$, at arbitrary Picard rank. The curve can be singular or have zero degree against the nef selector. The new input is a quotient criterion transferring spinor stability from primitive Picard rank one to the actual minimum movable selector.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model. Let $H$ be an integral nef divisor attaining the minimum positive integral movable volume in its smooth birational class, and assume its complete system is free and birational. Put

$$
d=H^3>0,\qquad c=c_2(X)H\ge2d.
\tag{1}
$$

Suppose a genuine rank-six quadratic relation has six-dimensional support $W\subset H^0(X,H)$ whose entire scheme-theoretic base is a nonempty reduced integral lci curve $C$. There are no additional isolated or embedded components. Then

$$
\boxed{H^3\le123.}
\tag{2}
$$

The coordinate projection has three-dimensional image. Both spinor hulls are vector bundles stable for every sufficiently small ample rational perturbation $H+\varepsilon P$ of $H$, and both pulled-back spinors on a smooth resolution have exactly four sections.

The [bounded movable-volume reduction](bounded-birational-cy-model.md) consequently gives a uniform Hodge-sum bound in this class. The former numerical estimate $38d$ for a primitive very ample polarization is not asserted for the present nef polarization.

## Minimum-selector input

We use the established minimum-selector facts from [the rank-six selection note](rank-six-complete-base-selection-obstruction.md#a-minimum-movable-selector-has-no-rank-at-most-four) and [the free-selector note](free-minimum-reduced-vertex-bound.md#divisor-section-exclusion):

* Every nonzero integral closed movable class $B$ is big and has $\operatorname{vol}(B)\ge d$.
* The first mixed-intersection inequality gives $H^2B\ge d$ for each such $B$.
* There is no nonzero quadratic relation of rank at most four in $H^0(X,H)$.
* A section of $H$ cannot contain two nonzero moving fibre divisors. Indeed, $H=A+D_1+D_2$ with $A\ge0$ and nonzero integral movable $D_i$ would give $\operatorname{vol}(H)\ge(\operatorname{vol}(D_1)^{1/3}+\operatorname{vol}(D_2)^{1/3})^3\ge8d$.

The mixed bound follows directly from differentiability and concavity of the cube root of volume at the nef big $H$. These facts concern movable classes, not a rank-one divisor lattice.

## Local structure retained

The regular-sequence argument of [the integral lci vertex theorem](integral-lci-curve-vertex-degree-bound.md#normal-form-at-a-singular-point) applies without any polarization or Picard-rank hypothesis. It puts the local Plücker tuple into $(a,b,0,0,0,0)$, where $(a,b)=I_C$ is a regular sequence. Thus the two reflexive spinor hulls $E,F$ are locally free rank-two bundles with determinant $H$. Their four canonical sections generate off $C$, and there are invertible sheaves $A,B$ on $C$ such that

$$
0\longrightarrow F^*\longrightarrow\mathcal O_X^4
\longrightarrow E\longrightarrow i_*A\longrightarrow0,
$$

$$
0\longrightarrow E^*\longrightarrow\mathcal O_X^4
\longrightarrow F\longrightarrow i_*B\longrightarrow0,
\qquad A\otimes B\simeq\omega_C.
\tag{3}
$$

Write

$$
s=H\cdot C\ge0,\qquad g=p_a(C)\ge0,
\qquad \alpha=c_2(E)H,\quad\beta=c_2(F)H,
\quad\epsilon=\chi(C,A).
$$

The inequalities $s\ge0$ and $g\ge0$ use nefness and integrality respectively; $s>0$ is not required. The canonical rank-one images on $C$ make $H|_C\otimes A^{-1}$ and $H|_C\otimes B^{-1}$ globally generated. Hence

$$
\deg A,\deg B\le s.
\tag{4}
$$

The local exact sequences give

$$
\alpha+\beta=d-s,\qquad \beta-\alpha=2\epsilon,
\qquad \chi(E)+\chi(F)=\frac{c-d+3s}{6}.
\tag{5}
$$

No point-defect term occurs at a singular point of the lci curve.

Let $\pi_0:Y_0=\operatorname{Bl}_C X\to X$, with exceptional Cartier divisor $Z_0$. This blowup is normal by the existing lci argument. Its exceptional divisor is a projective-line bundle over $C$, and the six divided coordinates generate

$$
L_0=\pi_0^*H-Z_0.
$$

Every geometric ruling fibre maps linearly to a line in $Q^4\subset\mathbf P^5$. On a smooth resolution $Y\to Y_0$, retain the pullback notation $\overline H,Z,L$. The intersection identities are

$$
V=L^3=d-3s+2g-2,
\qquad b=L^2Z=2s-2g+2\ge0,
\qquad d=V+s+b.
\tag{6}
$$

These are the arithmetic-genus identities from [the integral lci calculation](integral-lci-curve-vertex-degree-bound.md#intersection-and-chern-identity).

## Projection dimension

Let $T$ be the image of the six-coordinate map. It is integral and nondegenerate in $\mathbf P^5$. A curve image is impossible: a hyperplane through two general image points, without containing $T$, pulls back to a section of $H$ containing two nonzero moving fibre divisors. The minimum-selector exclusion applies. A point image contradicts independence of the six sections.

Suppose $T$ is a surface. The exceptional surface $Z_0$ must dominate it. Otherwise choose a general image point away from $f(Z_0)$ and a complete fibre curve through a general point of $Y_0$ where both $\pi_0$ and the complete morphism of $H$ are isomorphisms. This curve is disjoint from $Z_0$ and satisfies $L_0\Gamma=0$, hence $\pi_0^*H\Gamma=0$. Its image is a curve meeting the complete-map isomorphism locus, so its $H$-degree is positive. This contradiction replaces the ampleness step in the earlier proof.

The ruling fibres of $Z_0\to C$ therefore give a one-dimensional family of lines covering $T$. A general point of the nonplane $T$ lies on a unique member of this family. The elementary line-incidence argument in [the smooth-curve theorem](smooth-curve-vertex-degree-bound.md#the-image-cannot-be-a-surface) proves this: two lines through a general point would make general family members pairwise intersect, forcing a plane or a concurrent family, neither giving two lines through a general nonvertex point of $T$.

The line parameter gives a rational map from $X$ to a curve. A hyperplane containing two general ruling lines contains the corresponding two nonzero moving fibre divisors of $X$. It cannot contain the nondegenerate $T$. This again contradicts the minimum-selector exclusion. Thus

$$
\boxed{\dim T=3.}
\tag{7}
$$

Writing $T\in|\mathcal O_{Q^4}(a)|$ and $e=[\mathbf C(X):\mathbf C(T)]$, nondegeneracy gives $a\ge2$ and

$$
V=2ae\ge4.
\tag{8}
$$

## Stability from movable quotients

The following criterion is useful beyond this curve case. Let $G$ be a rank-two reflexive sheaf on $X$ with determinant $H$, generated by specified global sections outside codimension two, and assume $H^0(G^*)=0$. Then $G$ is slope-stable for $H+\varepsilon P$ for every sufficiently small positive rational $\varepsilon$, where $P$ is any fixed ample divisor.

Indeed, let $Q$ be any torsion-free rank-one quotient. Write $Q=I_U(D)$, where $D$ is its determinant divisor. The specified sections generate $Q$ at the generic point of every prime divisor, so $D$ is an integral movable class. It is nonzero numerically. Otherwise its induced nonzero section would make $D$ linearly trivial, and a nonzero constant section of $I_U$ would force $I_U=\mathcal O_X$. The quotient would give a nonzero section of $G^*$, a contradiction.

The minimum mixed bound therefore gives $H^2D\ge d$. Since $D$ is pseudoeffective and $H,P$ are nef,

$$
D(H+\varepsilon P)^2\ge DH^2\ge d.
\tag{9}
$$

On the other hand,

$$
\mu_{H+\varepsilon P}(G)
=\frac12H(H+\varepsilon P)^2<d
\tag{10}
$$

for all sufficiently small $\varepsilon>0$, independently of the quotient. Thus every rank-one quotient has slope greater than that of $G$, proving stability. This argument does not require stability on a boundary polarization to persist by an unstated openness assertion.

Apply the criterion to $E,F$. A dual section would be a fixed nonzero vector in a universal spinor kernel and would put the three-dimensional projection image in a maximal plane, which is impossible. Characteristic-zero Bogomolov for the ample rational polarizations $H+\varepsilon P$, followed by $\varepsilon\to0$, gives

$$
\boxed{\alpha\ge d/4,\qquad\beta\ge d/4,\qquad s\le d/2.}
\tag{11}
$$

This uses the same accepted Bogomolov theorem as [the smooth-curve argument](smooth-curve-vertex-degree-bound.md#stability-and-the-four-sections), now with an explicit ample perturbation.

There is also no subpencil in either hull. A saturated line subsheaf $J\subset E$ has $H^2J=d-H^2D\le0$ by the quotient argument. If $h^0(J)\ge2$, removing its fixed divisor leaves a nonzero integral movable class $J_0$ with $H^2J\ge H^2J_0\ge d$, impossible. The same applies to $F$.

## Four canonical sections

Pull the two spinors back to the smooth $Y$, obtaining globally generated bundles $\mathcal E,\mathcal F$ with determinant $L$. Their universal sequences give

$$
Lc_2(\mathcal E)=Lc_2(\mathcal F)=V/2>0,
\qquad s_3(\mathcal E)=s_3(\mathcal F)=0.
\tag{12}
$$

Their duals have no section, and $q(Y)=0$. The [rank-independent zero-Segre argument](rank-six-complete-base-selection-obstruction.md#an-extra-zero-segre-section-produces-lower-rank) says that a fifth section produces a rank-three or rank-four relation in $H^0(Y,L)$. Multiplication by the fixed section of $Z$ injects this space into $H^0(X,H)$ and preserves the relation's rank. The minimum-selector exclusion therefore yields

$$
h^0(Y,\mathcal E)=h^0(Y,\mathcal F)=4.
\tag{13}
$$

The canonical image sheaves $E',F'$ inject into the respective direct images and already have four independent sections. Hence $h^0(E')=h^0(F')=4$. Cohomology of (3) gives $H^1(E^*)=H^1(F^*)=0$; local freeness and Serre duality then give $H^2(E)=H^2(F)=0$, while the absence of dual sections gives $H^3(E)=H^3(F)=0$.

Consequently

$$
\frac{c-d+3s}{6}\le8+h^0(C,A)+h^0(C,B).
\tag{14}
$$

The no-subpencil determinant estimate gives $h^0(E)+h^0(F)\le h^0(H)+3$. Nef-big vanishing gives $h^0(H)=(2d+c)/12$, so

$$
c\le4d-6s+36,\qquad d\ge3s-18.
\tag{15}
$$

## Numerical conclusion

Both $L$ and $\overline H$ are nef and big on $Y$. Their mixed-intersection inequality and (6) give

$$
(d-s)^2\ge dV,
\qquad d\le V+2b+\frac{b^2}{V},
\qquad s\le b+\frac{b^2}{V}.
\tag{16}
$$

If both $A$ and $B$ have a section, multiplication into $H^0(\omega_C)$ has no zero products because $C$ is integral. Hence $h^0(A)+h^0(B)\le g+1$. Equations (14)–(15) give

$$
d+3s\le6g+54,\qquad 0\le b\le26.
\tag{17}
$$

Using $g=s+1-b/2$ and (16), one obtains

$$
V^2+2bV-60V-2b^2\le0.
$$

Since $b\le26$, this forces $V\le60$. Equation (11) also gives $d\le2(V+b)$. For $V\le26$, therefore $d\le104$. For $26\le V\le60$, equation (16) gives

$$
d\le V+52+\frac{676}{V}
\le60+52+\frac{676}{60}
=\frac{1849}{15}<124.
\tag{18}
$$

If one section space vanishes, exchange the labels so that $h^0(A)=0$. Gorenstein duality and Riemann–Roch on the integral curve give $\epsilon=-h^0(B)$, while (4) gives $h^0(B)\le s-g+1$. Thus

$$
d+3s\le48-6\epsilon,\qquad d\le3s+54-6g.
$$

From (5) and $\beta\ge d/4$,

$$
\epsilon=\beta-\frac{d-s}{2}\ge-\frac d4+\frac s2.
$$

The preceding inequalities yield

$$
s\le\frac d{12}+8,
\qquad d\le104-8g\le104.
\tag{19}
$$

In every case the integer $d$ is at most $123$. Neither very ampleness nor positive $H$-degree of $C$ was used.

## Remaining issue

The result closes the entire reduced integral lci curve-base branch for the free birational minimum selector at arbitrary Picard rank. It does not establish that a low-rank relation can be chosen with this base. Reducible curves can retain the complementary-section multiplication defect described in [the integral lci note](integral-lci-curve-vertex-degree-bound.md#connected-reducible-defect). The separate [surface-projection theorem](minimum-selector-surface-projection-bound.md) bounds every surface image with arbitrary coordinate base. In the three-dimensional-image branch, nonreduced or non-lci curve structure and extra isolated or embedded points remain unresolved. No further independent review of unchanged local identities was undertaken.

## General-component follow-up

The [lci cycle descent](minimum-selector-lci-cycle-descent.md) now treats every entire pure lci curve, including nonreduced, reducible and disconnected schemes. For an individual relation it gives volume at most forty-eight or a strict decrease of the base cycle against an auxiliary ample divisor. Generic flatness within a relation component therefore gives the sharper bound forty-eight when its general entire base is pure lci. This general-component statement has an additional selection hypothesis compared with the bound 123 above. The [generic curve budget](minimum-selector-generic-curve-defect-budget.md) permits arbitrary finite bad points and identifies precisely the residual point charge; it does not require regenerated bases to remain lci.
