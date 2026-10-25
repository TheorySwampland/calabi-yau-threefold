# Jacobian and branch cost at an elliptic point centre

Date: 2026-10-25. Status: new restrictions, pending separate mathematical review. An actual cubic coordinate target with sufficiently small singular-locus span has an effective source Jacobian divisor in the minimum class. This gives an exact valuation identity and a bound of three, counted with multiplicity, on its positive-degree prime components. For the ordinary homogeneous-pencil point mechanism, the two quadric rulings give a separate bound on its number of plane Rees branches. These statements restrict the point alternative in [the varying elliptic source-cost theorem](nonisotrivial-elliptic-source-cost.md); they do not exclude it.

Current role: the [canonical moving-volume theorem](canonical-moving-volume-bound.md) now bounds the entire actual minimum-selector range $c_2(X)H\ge2H^3-8$ by $H^3\le254016$, independently of the point mechanism studied here. Its survival as a local possibility is therefore not a remaining obstruction in this high-Chern branch. The note supplies structural restrictions and no global Calabi–Yau realization.

## Setting

Let $X$ be a smooth strict projective Calabi–Yau threefold, and let $H$ be a free birational minimum movable-volume selector. Write

$$
d=H^3\ge730,\qquad c_2(X)H\ge2d,\qquad
r=h^0(X,H)=\frac{2d+c_2(X)H}{12}\ge\frac d3.
\tag{1}
$$

Let six independent sections of $H$ give the actual rational coordinate map

$$
\phi:X\dashrightarrow T\subset Q^4\subset\mathbf P^5,
\qquad T\in|\mathcal O_{Q^4}(3)|,
\qquad e=[\mathbf C(X):\mathbf C(T)].
\tag{2}
$$

Assume that $T$ is normal. The coordinate sections have no fixed divisor. Denote their base ideal in a local trivialization of $H$ by $I$.

For the global Jacobian statement, make the additional hypothesis

$$
\text{every irreducible component of }\operatorname{Sing}T
\text{ is contained in a linear }\mathbf P^3.
\tag{3}
$$

This holds in particular for the [recorded cubic obstruction target](cubic-noncartier-kernel-obstruction.md), whose singular locus is a line. Condition (3) is retained as an explicit hypothesis for other cubic targets.

When the residual budget of [null curve and nonplane charge](null-curve-nonplane-charge-bound.md) also applies, its moving cube and base-cycle degree satisfy

$$
V=6e,\qquad 6e+4s\le48,\qquad e\le8.
\tag{4}
$$

The Jacobian identity below does not require the generic-lci and full-evaluation assumptions used to obtain (4).

## An effective Jacobian in the minimum class

There is a nonzero effective divisor

$$
R_X\in|H|
\tag{5}
$$

which agrees with the ordinary ramification divisor wherever $\phi$ is defined and has image in $T_{\rm sm}$.

Indeed, the minimum-selector divisor-section exclusion gives

$$
h^0(X,H-D)\le1\qquad(D>0\text{ effective}).
\tag{6}
$$

A prime divisor whose coordinate image lies in a linear $\mathbf P^3$ would make two independent linear combinations of the six coordinate sections vanish along that prime, contradicting (6). In view of (3), no source prime maps into $\operatorname{Sing}T$. Removing the coordinate base and the inverse image of $\operatorname{Sing}T$ therefore removes a set of codimension at least two from $X$.

On the remaining open set, adjunction for the complete intersection of degrees two and three gives

$$
\omega_T\simeq\mathcal O_T(-1).
\tag{7}
$$

The determinant of the differential is a regular section of

$$
\omega_X\otimes\phi^*\omega_T^{-1}\simeq\mathcal O_X(H).
\tag{8}
$$

It is nonzero because the function-field extension is finite and separable. Since $X$ is smooth and the omitted set has codimension at least two, the section extends over $X$. Its zero divisor is (5).

## Exact valuation identity

Let $F$ be a divisorial valuation of $\mathbf C(X)$, normalized to have value group $\mathbf Z$, and suppose its restriction to $\mathbf C(T)$ is $r_Fv_E$, where $E$ is a normalized divisorial valuation over $T$ and $r_F$ is the ramification index. Put

$$
q_F=v_F(I).
\tag{9}
$$

Then

$$
\boxed{
v_F(R_X)=q_F+r_FA_T(E)-A_X(F).
}
\tag{10}
$$

Here $A_X$ and $A_T$ are log discrepancies, so a prime divisor on a smooth variety has log discrepancy one.

To check the formula, choose a general hyperplane divisor $D$ of $T$ which does not contain the centre of $E$. Choose a rational top form $\omega$ with $\operatorname{div}_T(\omega)=-D$, and a nowhere-vanishing top form $\Omega$ on $X$. Write

$$
\phi^*\omega=u\Omega.
\tag{11}
$$

On a model containing $E$, the order of $\omega$ at $E$ is $A_T(E)-1$, because $v_E(D)=0$. At the corresponding DVR extension, the differential contributes order $r_F-1$. Consequently

$$
v_F(u)
=r_F\bigl(A_T(E)-1\bigr)+(r_F-1)-\bigl(A_X(F)-1\bigr)
=r_FA_T(E)-A_X(F).
\tag{12}
$$

The chosen target hyperplane corresponds to a general coordinate section $s_D\in H^0(X,H)$, and $v_F(s_D)=q_F$. The Jacobian section is $u\,s_D$, proving (10).

In particular, for a discrepancy-zero exceptional valuation of a simple elliptic target singularity,

$$
\boxed{
A_T(E)=0
\quad\Longrightarrow\quad
q_F\ge A_X(F),\qquad
v_F(R_X)=q_F-A_X(F).
}
\tag{13}
$$

This is a lower cost on the base order at every valuation supplying that target exceptional divisor. It is not an upper bound on the order.

For the ordinary blow-up of a smooth source point $p$, one has $A_X(F)=3$. If this valuation restricts to the target valuation in (13), then

$$
\operatorname{ord}_p(I)\ge3,\qquad
\operatorname{mult}_p(R_X)=\operatorname{ord}_p(I)-3.
\tag{14}
$$

Equality in the order bound says that the Jacobian section is a unit at $p$. A point of the cDV ample model need not be a smooth source point, so the numerical value three in (14) is asserted only in this ordinary smooth-point sector. Formula (13), expressed using the actual discrepancy, has no such restriction.

## Three positive-degree ramification components

Write $R_X=\sum m_iD_i$. The [positive-prime degree theorem](minimum-selector-positive-prime-degree.md) gives $H^2D_i\ge r-3$ whenever $H^2D_i>0$. Hence

$$
\boxed{
\sum_{H^2D_i>0}m_i
\le\left\lfloor\frac d{r-3}\right\rfloor
\le3.
}
\tag{15}
$$

For the last inequality, $r\ge d/3$ gives $d/(r-3)\le3d/(d-9)<4$ once $d>36$.

Every source prime which maps onto a surface of $T$ has positive $H^2$-degree. Indeed, $H$ is pulled back from the ample model, and a prime of zero $H^2$-degree maps to a curve there; all six coordinate sections factor through that same model. Its coordinate image therefore has dimension at most one.

At the generic point of a source prime mapping onto a target surface, the coefficient in $R_X$ is the ramification index minus one. It follows that there are at most three ramified source primes of this kind, with their ramification multiplicities counted, and each has ramification index at most four. Every branch surface outside the surface images of divisors exceptional over $X$ is accounted for in this way.

The zero-$H^2$-degree components of $R_X$ are not bounded by (15). Nor does (15) bound the degrees of the target branch surfaces. In particular, counting these components does not supply the bounded branch-support degree needed by a tame-cover argument.

## The ordinary homogeneous-pencil sector

Here is a conditional restriction on the whole point mechanism used in the source-cost note. It uses actual incidence in $Q^4$ and the actual covering degree, rather than the number of local generators alone.

Let $p\in X$ be a smooth isolated coordinate-base point. Assume that the initial forms of order $a$ span a pencil of homogeneous plane forms $f,g$ of degree $a$, with $a^2$ distinct transverse base points. Assume also that, after blowing up $p$, the weak coordinate ideal is the maximal ideal at each of these points, and blowing them up resolves the coordinate map in a neighbourhood of the exceptional fibre. The latter assumption holds when the next-order generators supply a nonzero radial coordinate at every pencil base point.

Let $E$ be the strict transform of the initial exceptional plane and $F_1,\ldots,F_{a^2}$ the exceptional planes of these next point blow-ups. On this local resolution,

$$
I\mathcal O_Y
=\mathcal O_Y\!\left(-aE-(a+1)\sum_iF_i\right),
\qquad
K_Y=\pi^*K_X+2E+4\sum_iF_i.
\tag{16}
$$

Thus

$$
q_E=a,\quad A_X(E)=3,
\qquad
q_{F_i}=a+1,\quad A_X(F_i)=5.
\tag{17}
$$

The coordinate image of $E$ is the line $\ell$ of the initial pencil. The coordinate system restricts to three independent linear forms on each $F_i$, so $F_i$ maps isomorphically to a plane $\Pi_i\subset T$. Its intersection with $E$ maps onto $\ell$, so every $\Pi_i$ contains $\ell$.

A smooth $Q^4$ has exactly two planes through a fixed line $\ell\subset Q^4$. In linear algebra terms, the isotropic two-dimensional subspace representing $\ell$ has a nondegenerate two-dimensional orthogonal quotient, with exactly two isotropic lines. Write the two planes as $\Pi_+$ and $\Pi_-$.

At the generic point of either target plane, the DVR degree formula is

$$
\sum_{F\ {\rm over}\ \Pi_\pm}
r_F[\mathbf C(F):\mathbf C(\Pi_\pm)]=e.
\tag{18}
$$

Each $F_i$ contributes its positive ramification index, since its residue-field degree is one. The two sums therefore imply

$$
\boxed{a^2\le2e\le16.}
\tag{19}
$$

This is a bound on the simple-pencil resolution mechanism. It is not a bound on arbitrary point-centred Rees configurations.

If the general member of the plane pencil is smooth, its genus is $(a-1)(a-2)/2$. A positive-genus member and (19) leave only $a=3$ or $a=4$. The cubic case is an elliptic pencil; the quartic case has genus three. A genus-three source fibre is not itself elliptic, although a finite map from it to an elliptic target fibre is not excluded by its genus.

## Additional consequence at a discrepancy-zero lift

For the following sharper statements, assume explicitly that the valuation of the initial $E$ in (16) restricts to the discrepancy-zero elliptic valuation of $T$. The coordinate image $g(E)=\ell$ alone is not used as a substitute for this valuation condition.

When $a=3$, (14) makes $R_X$ a unit at $p$, so $v_{F_i}(R_X)=0$. Since the generic point of the target plane is smooth, formula (10) and (17) give

$$
0=(a+1)+r_{F_i}-5=r_{F_i}-1.
\tag{20}
$$

Thus every one of the nine plane Rees branches is unramified at the generic point of its image. The degree budget then gives

$$
\boxed{a=3\quad\Longrightarrow\quad5\le e\le8,\qquad r_{F_i}=1.}
\tag{21}
$$

When $a=4$, (19) forces $e=8$. Each of the two target planes receives exactly eight of the sixteen displayed valuations; every displayed ramification index is one, and there is no additional valuation above the generic point of either plane. If the residual budget (4) applies, it also forces $s=0$ and exhaustion of that budget by the moving cube.

Under the discrepancy-zero lift assumption, (14) gives $\operatorname{mult}_p(R_X)=1$, while (10) gives $v_{F_i}(R_X)=1$. Hence the strict transform of $R_X$ on the first point blow-up avoids every pencil base point. Equivalently, the linear initial form of its local equation is nonzero at all sixteen of those points.

## Remaining point alternative

The exact obstruction supplied by the source is now (13), together with the finite ordinary branch count (15). The ordinary simple-pencil mechanism is reduced to the cubic elliptic case, or a quartic positive-genus cover mechanism, subject to the further restrictions above.

No argument here bounds arbitrary point-centred plane coefficients, proves rationality of the normalized graph, or excludes the cubic point mechanism. In particular, comparing the self-intersection of its elliptic resolution curve with that of a target simple elliptic singularity requires a justified finite map between the appropriate transverse resolutions. Such a comparison is not assumed in this note.
