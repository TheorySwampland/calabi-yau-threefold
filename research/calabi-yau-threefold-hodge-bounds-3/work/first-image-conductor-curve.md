# Actual conductor curve and a four-unit contact budget

Date: 2026-11-01. Eighth-batch continuation from `32a76b3`. The positive-dimensional raw nonnormal locus on an actual exceptional plane separates into transverse-ramification lines, intersections with other actual plane images, and genuine extra normalization curves. The whole plane is nonnormal precisely when its quadratic point-jet map is zero or another actual exceptional plane has the same raw image. The half-canonical relation matrix has a smaller, binary-cubic residual row. Independently, a two-dimensional actual quadratic-normal image bounds the total contact of all second-subtraction obstructions by four, except for the specified order-four diagonal pencil. These are new deductions, pending separate mathematical review; they do not prove a uniform Hodge bound.

## Actual scope

Retain the ample minimum-selector, reduced-base, smooth genus-saturated witness scope of [the plane-curve note](elliptic-plane-curve.md). Thus the complete first map is birational, section atomicity holds, and the ordinary graph has a small morphism to the normal first image:

$$
\beta:G=\operatorname{Bl}_{B_0}X\longrightarrow X,
\qquad b:G\longrightarrow Y,
\qquad \nu:Y\longrightarrow Y_0\subset\mathbf P^{r-1}.
$$

The positive-dimensional $b$-fibres have finitely many images. For a selected smooth elliptic witness $C=C_p$, write $E_p^G\simeq\mathbf P^2$ for the point exceptional plane, $\overline\Pi_p=b(E_p^G)$ for its actual image in $Y$, and $\Pi_p=\nu(\overline\Pi_p)$ for its raw projective image. Both displayed plane maps are isomorphisms onto their images. Let $q\in\Pi_p$ be the tangent point of $C$.

The proved source identity is

$$
U_2=H^0(X,HI_C^2)=H^0(X,H\mathfrak m_p^2),
\qquad \dim U_2=r-3.
\tag{1}
$$

Use point coordinates $(t,x,y)$ whose linear terms come from three actual complete sections and in which the quadratic point jets of $U_2$ are binary forms in $x,y$. Put

$$
J_p\subset\mathbf C[x,y]_2
\tag{2}
$$

for that actual jet image. The half-canonical module $N$ and the raw and normalized rings $C_0\subset A$ are those of [the endomorphism-ring note](first-image-endomorphism.md). The notation $C_0$ here distinguishes the raw ring from the witness curve. The accepted presentation is

$$
F_1\longrightarrow S\oplus S(-2)^g\longrightarrow N\longrightarrow0,
\tag{3}
$$

with relation columns of total degree two or three. Its degree-two columns vanish over $C_0$. The cubic columns have a cubic unit row and linear quadratic-generator rows. Also $A=\operatorname{End}_{C_0}(N)$, and, away from the finite positive-fibre image set, the trace of $N$ is the normalization conductor.

## The whole-plane and curve alternatives

**Theorem.** The raw image is nonnormal at the generic point of $\Pi_p$ if and only if at least one of the following holds:

* $J_p=0$.
* Some other actual point exceptional plane has raw image equal to $\Pi_p$.

If neither holds, every positive-dimensional component of the raw nonnormal locus on $\Pi_p$ belongs to one of the following types:

* A line through $q$ on which all forms in $J_p$ vanish. There are at most two such lines.
* A line $\Pi_p\cap\Pi_{p'}$ for a distinct raw exceptional plane image.
* The image of an actual noncontracted source curve in $\operatorname{Bs}(U_2)$, arising from a one-dimensional extra normalization component over $\Pi_p$.

The alternatives can overlap. In particular every nonlinear curve component must occur in the third type.

**Proof.** Away from finitely many points, $b$ is an isomorphism near $E_p^G$. The calculation in [the ruled-quadric note](elliptic-ruled-quadric.md) identifies the transverse differential of $\nu b$ along this plane with the evaluations of $J_p$. Its rank drops exactly on their common zero scheme. If $J_p=0$, the map has rank two at every general plane point and the raw image cannot be normal there. If $J_p\ne0$, its positive-dimensional common zero support consists of at most two lines through $q$; each is contained in the nonnormal locus by that same differential calculation.

Distinct actual planes with the same raw image give two normalization branches over its generic point, so also force generic nonnormality.

Conversely, suppose $J_p\ne0$ and no other raw plane coincides with $\Pi_p$. Every divisorial component of $\nu^{-1}(\Pi_p)$ is an actual point exceptional plane: any other such component would lift to a source prime contained in the base of $U_2$, contrary to atomicity and $\dim U_2\ge2$. At a general point of $\Pi_p$, the only normalization branch is consequently the selected plane branch, and its transverse differential is nonzero. Its finite scheme fibre is one reduced point. For a finite algebra $R\subset B$ with this fibre, the unit generates $B/\mathfrak m_RB$; Nakayama applied to $B/R$ gives $B=R$. Thus the normalization is an isomorphism there.

The same argument at a general point of a curve on $\Pi_p$ shows that, away from the ramification lines, nonnormality requires another normalization branch. If that branch is contained in an actual plane, its raw image is an intersection line with another raw plane. Otherwise it is a one-dimensional component of $\nu^{-1}(\Pi_p)$ outside the plane divisors. Its lift through the small graph is a genuine noncontracted source curve in $\operatorname{Bs}(U_2)$, as in the plane-curve note. $\square$

This is a support classification. It does not equate the quadratic multiplicity of a ramification line with its conductor multiplicity. Higher transverse coefficients still control the latter.

## A binary residual relation matrix

Use the high-ratio reduced genus-one scope in which

$$
N/A=\bigoplus_{p'}I_{q_{p'},\Pi_{p'}}(-1)
\tag{4}
$$

is the exact graded quotient, with distinct actual planes retained as separate summands even when raw images coincide. Choose quadratic module generators so that their residues on the selected plane are $x,y,0,\ldots,0$. Denote them by $q_1,\ldots,q_g$. Subtracting raw quadratics from these generators kills every quadratic Taylor term at $p$, without changing their linear residues.

Every cubic relation restricts in its first two quadratic-generator rows to

$$
(a y,-a x),\qquad a\in\mathbf C.
\tag{5}
$$

Indeed its residue is the polynomial identity $l_1x+l_2y=0$ with $l_1,l_2$ linear. If every $a$ is zero, the restricted presentation has rank at most $g-1$ and the whole plane is nonnormal. Otherwise constant column operations leave precisely one column with nonzero pair (5).

Delete this one column and the first two quadratic-generator rows. The residual matrix $\Psi_p$ has $g-1$ rows: one cubic unit row and $g-2$ linear rows. Cofactor expansion gives

$$
\boxed{
\operatorname{Fitt}_1(N)|_{\Pi_p}
=(x,y)I_{g-1}(\Psi_p).
}
\tag{6}
$$

All restricted minors omitting the unit row vanish: they include both proportional rows in (5). The remaining minors are $x$ or $y$ times maximal minors of $\Psi_p$. Equation (6) retains the finite correction at $q$; it is not an equality of the Fitting ideal with the conductor.

**Proposition.** After the preceding actual generator adjustment, the cubic row of $\Psi_p$ lies in $\mathbf C[x,y]_3$. Consequently, unless the whole plane is nonnormal, the homogeneous gcd $f_p$ of its nonzero maximal minors satisfies

$$
\boxed{
\deg f_p\le g+1,\qquad
\deg f_p-\operatorname{mult}_q(f_p)\le g-2.
}
\tag{7}
$$

The reduced divisor of $f_p$ is the positive-dimensional raw nonnormal support on $\Pi_p$, up to the previously separated finite set.

**Proof.** A cubic relation is an actual identity of source sections. The order-two Taylor term is precisely (5). Subtract the corresponding actual coordinate sections from its first two coefficients. Their remaining quadratic Taylor terms belong to $J_p\subset\mathbf C[x,y]_2$ by (1). The quadratic Taylor terms of all $q_i$ have already been killed. Moreover $q_i$ for $i>2$ have zero linear term at $p$ and now start in order at least three. The order-three term of the actual relation therefore expresses the restricted unit cubic as a sum of $x$ and $y$ times binary quadratics. It is binary as asserted.

A maximal minor of $\Psi_p$ has degree $3+(g-2)=g+1$ and degree at most $g-2$ in the tangent coordinate $t$. These bounds pass to every common factor, since polynomial degree in $t$ is additive under multiplication. For a homogeneous plane polynomial of degree $d$,

$$
\deg_t f=d-\operatorname{mult}_{[1:0:0]}(f).
$$

This proves (7). The Fitting normality criterion away from the finite set and (6) identify the support. $\square$

For $g=2$, every such component is a line through $q$, and their total gcd multiplicity is at most three. For $g=3$, at most one component is not a line through $q$; its projection from $q$ has degree one, so it is rational. For general $g$, (7) bounds the intersection of the gcd divisor away from $q$ with a general line through $q$ by $g-2$. It does not bound $g$, nor does it make an extra normalization curve into a ramification line.

There is also a useful exact algebra retaining all branches. Put $T=C_0/I_{\Pi_p}$ and $D=A\otimes_{C_0}T$. Restriction to the selected actual plane gives an algebra retraction $D\to T$ of the unit inclusion, so

$$
D=T\oplus J,\qquad J\simeq(A/C_0)\otimes_{C_0}T.
\tag{8}
$$

The quadratic and cubic normalization generators can be adjusted by raw polynomials to vanish on that plane and then generate the augmentation ideal $J$. The restricted conductor annihilates $J$. This includes both nilpotent ramification and extra branch components; $J$ need not be square-zero, and the support equation $f_p$ need not annihilate it.

## Four units of actual contact

Now assume the split non-two-torsion normal type

$$
N_{C/X}=P\oplus P^{-1},\qquad P^2\ne\mathcal O_C.
$$

On $W=\operatorname{Bl}_C X$, let $E$ be the curve exceptional ruled surface, put $Q=\pi^*H-2E$, and let

$$
I=\operatorname{im}\{U_2\to H^0(C,L\operatorname{Sym}^2N_{C/X}^*)\},
\qquad L=\mathcal O_C(p).
$$

Use the established basis $A_2=ax^2$, $B_2=\sigma xy$, $D_2=cy^2$ of this three-dimensional target. Suppose

$$
\dim I\ge2,
\qquad
\text{not }(P\text{ has order four and }I=\langle A_2,D_2\rangle).
\tag{9}
$$

For every integral base curve $D\ne C$ downstairs, write $D'\subset W$ for its strict transform and $m_D=E D'$, the full normalized contact with $C$.

**Theorem.** Two general members $S_1,S_2\in|Q|$ have a proper effective intersection cycle. If $a_D$ is its multiplicity along $D'$, then

$$
\boxed{\sum_{D\ne C}a_Dm_D\le4,\qquad a_D\ge1.}
\tag{10}
$$

In particular, if $D_1,\ldots,D_s$ are all the curves obstructing the second threshold, then

$$
\boxed{
\sum_{i=1}^s m_{D_i}\le4,
\qquad
\sum_{i=1}^s HD_i\le8-s\le7,
\qquad s\le4.
}
\tag{11}
$$

No normality or canonical-member assumption is used.

**Proof.** Atomicity excludes a fixed source prime from $U_2$. Since $I\ne0$, $E$ is not a fixed prime of $|Q|$ either. Two general members therefore have no common surface component, and their proper intersection is an effective one-cycle.

The classification in [the quadratic-boundary note](elliptic-quadratic-boundary.md) says that, under (9), the restricted system on $E$ has no fixed curve except possibly a single horizontal section in the exact pencil $I=\langle A_2,B_2\rangle$ or its exchanged version. That horizontal section $\Gamma$ has $E\Gamma=0$, because its tautological degree comes from a degree-zero summand of $N_{C/X}$. Thus every curve component of $S_1S_2$ contained in $E$ contributes zero to intersection with $E$. Every other component has nonnegative intersection with the effective Cartier divisor $E$.

The actual blowup calculation is

$$
E Q^2=E(\pi^*H-2E)^2=4,
$$

using $E(\pi^*H)^2=0$, $E^2\pi^*H=-HC=-1$, and $E^3=0$. Each fixed curve $D'$ occurs with positive intersection multiplicity $a_D$. Removing the other nonnegative contributions proves (10).

An obstruction satisfies $HD_i<2m_{D_i}$, so integrality gives $HD_i\le2m_{D_i}-1$. Ampleness makes $HD_i\ge1$, and the contact is positive. Summing proves (11). $\square$

The contact in (10) is the degree on the normalization, including tangency and repeated contact; it is not a count of intersection points. All extra normalization-sheet curves that obstruct threshold two are included. Their raw image degrees are at most their $H$-degrees, so the sum of degrees of their distinct image curves is at most seven as well. This bounds the obstructing part of the conductor, not every conductor component.

In the excluded order-four pencil the fixed fibre $F\subset E$ has $EF=-1$. If its complete-intersection multiplicity is $a_F$, the same argument gives only

$$
\sum_{D\ne C}a_Dm_D\le4+a_F.
\tag{12}
$$

The quadratic restriction alone does not bound $a_F$; replacing (12) by (10) in that case would discard a negative intersection contribution.

## The remaining doubled curve and the moving-crossing improvement

If the general member of $|Q|$ is singular at the generic point of an off-$E$ base curve $D'$, every section vanishes to order at least two along that smooth generic curve. In the two-dimensional regular local ring transverse to it, two general such equations have intersection multiplicity at least four. Thus $a_D\ge4$.

Under (9), (10) consequently gives a sharp residual statement:

$$
\boxed{
m_D>0\text{ and generic double vanishing along }D'
\Longrightarrow
m_D=1,\ a_D=4,
}
\tag{13}
$$

and every other off-$E$ base curve has zero contact with $C$. There can be only one such doubled positive-contact curve. If it also obstructs threshold two, then $HD=1$.

The ruled-boundary classification makes (13) still more specific. A general boundary is smooth except for the fixed crossing of $I=\langle A_2,B_2\rangle$, or the two crossings in the order-four diagonal case. In every smooth-boundary case, a general member is already smooth along $E$, so no generically doubled base curve can meet $E$.

In the order-four diagonal case, the two crossings move on its fixed fibre $F$ as the member varies. The finitely many base curves outside $E$ meet $E$ in a fixed finite set. A general member places both crossings outside that set. It is then generically smooth on every base curve meeting $E$, including $F$, and Bertini makes it smooth off the base. A singular curve meeting $E$ is therefore impossible. A general integral member is a Cartier hypersurface, hence satisfies $S_2$; absence of a codimension-one singular locus near $E$ gives normality there. Its crossing singularities have the nondegenerate quadratic block described in the quadratic-boundary note and are Du Val $A_n$ singularities.

Thus, for every split non-two-torsion actual image of dimension at least two, a general integral member is automatically Du Val on a neighborhood of $E$, except possibly the exact one-axis pencil $I=\langle A_2,B_2\rangle$ or its exchanged version. In that remaining pencil, any nonnormal curve meeting $E$ must be the unique curve in (13), through the fixed crossing over $p$. The bound does not rule it out; the local model

$$
f_1=u^2+e t^2,\qquad f_2=ut,
\qquad E=(e=0)
$$

has the fixed horizontal curve $(u=e=0)$ and intersection multiplicity four along $(u=t=0)$, illustrating why the contact bookkeeping alone cannot exclude the residual geometry.

## Remaining global gate

The whole-plane criterion now distinguishes vanishing quadratic jets from coincident actual plane images. Away from those cases, nonlinear conductor components have actual source curves, and the binary residual matrix constrains their plane equation. When (9) holds, every conductor curve relevant to failure of the second threshold lies in a total source-degree budget of seven. The local canonical-member problem near the chosen exceptional ruled surface is reduced further to the one-axis pencil and its unique possible doubled contact curve.

The argument does not prove generic smoothness or canonical singularities on base curves disjoint from $E$, eliminate the doubled curve, or recover a new complete Cartier polarization on a smooth CY model. The order-four fixed-fibre multiplicity in (12) is also retained. No unrestricted volume or Hodge bound follows from these reductions.
