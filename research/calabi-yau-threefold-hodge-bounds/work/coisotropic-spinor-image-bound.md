# Coisotropic spinor image bound

Date: 2026-10-27. Status: new bounded branch and geometric reduction for moving spinor curves, pending separate mathematical review. A Chow-curve image is impossible for an actual minimum selector. A Hurwitz image with normal contact surface has Hodge sum at most $42$, with no restriction on the six-coordinate base. Above that bound, a coisotropic image requires nonnormal contact surfaces and a surviving divisorial contact over their singular curves. General moving spinor curves do not automatically produce a foliation or an absolute source deficit bound.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold in the nonfibred minimum-selector setting. Let $H$ be its integral nef-big minimum positive closed-movable-volume class, put $V=H^3$, and assume an actual genuine rank-six relation supplies six independent sections of $H$. They define

$$
f:X\dashrightarrow Q^4\simeq\operatorname{Gr}(2,4)
=\operatorname{Gr}(1,\mathbf P^3).
\tag{1}
$$

The coordinate base can have arbitrary curve and point structure. Suppose the image $Y$ has dimension three and is coisotropic: at a general smooth point its normal homomorphism has rank one. Equivalently, its tangent hyperplane in the four-dimensional Grassmannian tangent space is null for the determinant quadratic form.

[Kohn, Theorem 14 and Example 18](https://arxiv.org/pdf/1607.05932#page=13), identifies such an irreducible hypersurface as a Chow hypersurface of a curve or a Hurwitz hypersurface of a surface. In the first case, the parametrized lines meet the curve. In the second, they are tangent to the surface at a smooth point. Then

$$
\boxed{Y\text{ cannot be a Chow hypersurface of a curve},}
\tag{2}
$$

and

$$
\boxed{Y=\operatorname{Hur}(S),\ S\subset\mathbf P^3\text{ normal}
\quad\Longrightarrow\quad
h^{1,1}(X)+h^{2,1}(X)\le42.}
\tag{3}
$$

More generally, (3) requires only that the actual rational contact map $g:X\dashrightarrow S$ meet $\operatorname{Sing}S$ in codimension at least two on $X$. Normality of the surface implies that condition by the argument below.

The existing [surface-projection theorem](minimum-selector-surface-projection-bound.md#result) already gives the same bound for a two-dimensional six-coordinate image, with arbitrary coordinate base. Thus the new conclusion addresses a three-dimensional image rather than imposing a finite-base reduction.

## No source prime has plane coordinate image

The accepted minimum-selector consequences are

$$
h^0(X,H-D)\le1\quad(D>0\text{ effective}),
\tag{4}
$$

and

$$
P\ne0\text{ integral closed movable}
\quad\Longrightarrow\quad
P\text{ big},\qquad
H^2P\ge V^{2/3}\operatorname{vol}(P)^{1/3}\ge V.
\tag{5}
$$

The coordinate base of (1) has codimension at least two by (4). At the generic point of every prime divisor $D\subset X$, the coordinate map is therefore defined. If its image lies in a fixed projective plane in $\mathbf P^5$, three independent linear equations of that plane give three independent sections of $H-D$, contrary to (4). Hence

$$
\boxed{\text{no prime divisor of }X\text{ has coordinate image in a plane}.}
\tag{6}
$$

In particular this excludes either type of maximal plane on $Q^4$: lines through a fixed point of $\mathbf P^3$, or lines contained in a fixed plane of $\mathbf P^3$.

## The Chow case

For a general line in the Chow hypersurface of an integral curve $C\subset\mathbf P^3$, its intersection point with $C$ is unique. It gives a dominant rational contact map $Y\dashrightarrow C$ and hence $X\dashrightarrow C$. A general contact fibre contains a prime divisor of $X$: the map is defined on a dense open set, and that fibre has dimension two there.

The coordinate image of such a divisor consists of lines through one fixed point of $C$. It lies in the corresponding maximal plane on $Q^4$, contradicting (6). This proves (2). The same argument applies after Grassmannian duality, using the other type of maximal plane.

## A normal contact surface gives a global cotangent line

Suppose $Y=\operatorname{Hur}(S)$ for an integral surface $S\subset\mathbf P^3$ of degree $d\ge2$. The generic rank-one conormal recovers its contact point, giving the actual rational map

$$
g:X\dashrightarrow S.
\tag{7}
$$

Both $f$ and $g$ extend over generic points of source prime divisors by properness of their targets. Their graph satisfies the closed incidence condition that the contact point belongs to the parametrized line.

If $S$ is normal, its singular locus is finite. A source prime mapping to a singular point $p$ under $g$ would have coordinate image among lines through $p$, contradicting (6). Thus, after deleting a subset of codimension at least two, both maps are morphisms and $g$ lands in $S_{\mathrm{reg}}$. The same big open set is available under the more general contact hypothesis stated after (3).

Let $D$ be the line bundle on $X$ extending $g^*\mathcal O_S(1)$ from this big open set. The four point coordinates extend to global sections of $D$ and have no common divisor. Since $g$ dominates a surface,

$$
D\text{ is a nonzero integral movable class.}
\tag{8}
$$

Use the convention that $\mathbf P(T_{S_{\mathrm{reg}}})$ parametrizes lines in the tangent bundle, and write $\zeta=c_1\mathcal O(1)$, where $\mathcal O(-1)$ is the tautological line. The tangent line through a smooth contact point gives a lift to this projective bundle. Its Plücker line bundle is

$$
\mathcal O_{\operatorname{Gr}}(1)=\mathcal O(\zeta+2h),
\qquad h=\mathcal O_S(1).
\tag{9}
$$

Indeed, the underlying two-dimensional vector subspace has one line $\mathcal O_S(-1)$ representing the point; its quotient is $\mathcal O_S(-1)\otimes\mathcal O(-1)$ representing the tangent direction. Taking the dual determinant gives (9).

The annihilator of the tautological tangent direction is a line subbundle

$$
\mathcal O(p^*K_{S_{\mathrm{reg}}}-\zeta)
\longrightarrow p^*\Omega^1_{S_{\mathrm{reg}}}.
\tag{10}
$$

Pull it back along the lift, then use the differential of the dominant contact map. The resulting map is nonzero generically. Adjunction for the surface hypersurface gives $K_{S_{\mathrm{reg}}}=(d-4)h$, and (9) gives $\zeta=H-2D$ on the big open set. Consequently (10) extends across codimension two to

$$
\boxed{\mathcal O_X((d-2)D-H)\hookrightarrow\Omega_X^1.}
\tag{11}
$$

The extension uses reflexivity of $\Omega_X^1$ and the line bundle on its left. There is no divisorial coordinate-base correction on $X$, and the contact hypothesis is exactly what prevents a pole along a singular contact curve.

## The degree and equality alternatives

The cotangent bundle of a smooth projective variety with trivial canonical bundle is slope polystable of slope zero for every ample polarization, by the Ricci-flat metric. Taking the nef limit to $H$ in (11) gives

$$
(d-2)H^2D\le V.
\tag{12}
$$

By (5) and (8), $H^2D\ge V$. Therefore

$$
\boxed{d\le3.}
\tag{13}
$$

If $d=3$, equality holds throughout, and $\operatorname{vol}(D)=V$. The supporting-tangent volume inequality at $H$ and the movable Brunn–Minkowski inequality give

$$
2V^{1/3}\le\operatorname{vol}(H+D)^{1/3}
\le\frac{H^2(H+D)}{V^{2/3}}=2V^{1/3}.
\tag{14}
$$

Strict log concavity on big movable classes makes $D$ numerically proportional to $H$, and their equal volume gives

$$
D\equiv H.
\tag{15}
$$

This is the equality argument already used in [the surface-projection theorem](minimum-selector-surface-projection-bound.md#equality-and-the-hodge-bound); the general proportionality statement is [Lehmann–Xiao, Theorem 7.5](https://epiga.episciences.org/3779/pdf#page=21).

Thus the line bundle $D-H$ in (11) is numerically trivial. Since $q(X)=0$, it is torsion. Its cyclic finite étale cover trivializes it, and pullback of (11) gives a nonzero holomorphic one-form on that cover.

The accepted Beauville decomposition argument, also recorded in the linked surface-projection theorem, gives a further finite étale cover which is either an abelian threefold or a product of an elliptic curve and a K3 surface. Their respective Hodge pairs $(h^{1,1},h^{2,1})$ are $(9,9)$ and $(21,21)$. Finite étale pullback is injective on each Hodge space. Hence

$$
\boxed{d=3\quad\Longrightarrow\quad
h^{1,1}(X)+h^{2,1}(X)\le42.}
\tag{16}
$$

No simply connectedness assumption is used, and no flatness conclusion is drawn merely from a nef Chern-class equality.

## The quadric contact case has a forbidden rank-three relation

It remains to exclude $d=2$. An integral quadric surface is smooth or a quadric cone. Choose coordinates so its quadratic form is respectively $\operatorname{diag}(1,1,1,1)$ or $\operatorname{diag}(1,1,1,0)$.

Write $p_{ij}$ for the six Plücker coordinates. The Klein equation is

$$
K=2(p_{12}p_{34}-p_{13}p_{24}+p_{14}p_{23})=0.
\tag{17}
$$

A line is tangent to the contact quadric precisely when the determinant of its restricted quadratic form is zero. For the smooth quadric this Hurwitz equation is

$$
B=\sum_{i<j}p_{ij}^2=0.
\tag{18}
$$

Directly,

$$
\boxed{
B\pm K=(p_{12}\pm p_{34})^2
+(p_{13}\mp p_{24})^2
+(p_{14}\pm p_{23})^2.
}
\tag{19}
$$

Each member has rank three. For a quadric cone the Hurwitz equation is already

$$
\boxed{B=p_{12}^2+p_{13}^2+p_{23}^2=0.}
\tag{20}
$$

Pullback gives a nonzero rank-three quadratic relation among the six independent sections of $H$. This contradicts the accepted [minimum-selector exclusion of rank at most four](rank-six-complete-base-selection-obstruction.md#a-minimum-movable-selector-has-no-rank-at-most-four). Thus $d=2$ is impossible, completing (3).

## Why a moving ruling is not independent hull data

For a fixed relation, let $U$ be its four-dimensional canonical section space for one spinor hull $E$. The low triples are

$$
A_v=v\wedge U,\qquad [v]\in\mathbf P(U)\simeq\mathbf P^3.
\tag{21}
$$

If $F$ is the companion spinor hull and $\ell_v=\mathbf Cv$, the reflexive low-triple hull satisfies

$$
\boxed{F_{A_v}\simeq F\otimes\ell_v^*.}
\tag{22}
$$

To see this, project the canonical kernel $F^*\to U\otimes\mathcal O_X$ modulo $\ell_v$. The resulting kernel of the low-triple evaluation agrees with $F^*\otimes\ell_v$ outside codimension two. Both kernels are reflexive, so they agree everywhere, proving (22). The section $v$ has no divisorial zero, since otherwise its three independent wedges would violate (4).

Thus the whole ruling has one fixed companion hull, up to a parameter line. Universally this is $F\boxtimes\mathcal O_{\mathbf P^3}(1)$. After choosing a complement to the four canonical sections of $F$, its extra-section quotient bundle is

$$
\mathcal O_{\mathbf P^3}(2)
\oplus\mathcal O_{\mathbf P^3}(1)^{h^0(F)-4}.
\tag{23}
$$

In particular, a positive-dimensional family of moving charged curves can still have only one extra class at each low triple. Varying the ruling does not by itself produce balanced ranks for [the new Fitting-cycle budget](complete-base-fitting-cycle-budget.md#numerical-consequence-and-its-limit).

## The tangent-direction test for a foliation

At a general point where the coordinate map has differential rank three, write its tangent image as a hyperplane

$$
L\subset\operatorname{Hom}(K_x,E_x)\simeq\operatorname{Mat}_{2\times2},
\tag{24}
$$

where $K_x$ is the kernel of the canonical evaluation $U\to E_x$. A canonical $E$-section passing through $x$ is indexed by $[v]\in\mathbf P(K_x)$, and its tangent line is the kernel of

$$
L\longrightarrow E_x,\qquad A\longmapsto A(v).
\tag{25}
$$

Their projectivized regular tangent directions lie on the plane section

$$
\mathbf P(L)\cap\{\det A=0\}.
\tag{26}
$$

If this is a smooth conic, the directions sweep that conic and span all of $T_xX$. Hence the general curves of that ruling cannot all be tangent to a proper distribution. A degenerate section means that $\mathbf P(L)$ is tangent to the determinant quadric, equivalently that the conormal homomorphism has rank one. This is precisely the coisotropic case addressed above.

This is a necessary condition for a foliation argument. A degenerate conic alone is not an integrability theorem. In that case the two rulings generically sweep the two lines of the conic; considering both rulings still need not leave a proper tangent subspace.

## The remaining contact boundary

Normality was used only to make the singular contact set finite and exclude its divisorial inverse image through (6). If the contact surface is nonnormal, a singular curve can have a source divisor above it. Its coordinate lines run through varying points of that curve, so their image need not lie in a fixed plane. Pulling the tangent-line parametrization from the normalization can also acquire a divisorial common-zero correction above this locus. The cotangent line in (11) can then lose a divisor, and (12) is not established without retaining that correction.

[Kohn's duality theorem](https://arxiv.org/pdf/1607.05932#page=14) exchanges the two contact descriptions. If the dual contact variety is a curve, (2) applies after Grassmannian duality. If it is a normal surface, (3) applies there. Consequently a coisotropic image above Hodge sum $42$ would require two nonnormal dual contact surfaces, with a surviving divisorial singular-contact locus in each applicable description.

This closes the Chow and normal-contact coisotropic branches. It does not prove that an arbitrary actual rank-six image is coisotropic, remove the nonnormal conductor correction, produce a rank-six relation in every source, or bound the absolute deficit $\delta=V-3r$. The unrestricted Hodge-bound question remains open.
