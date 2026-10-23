# The quartic obstruction on the cubic zero locus

Date: 2026-10-23. Status: new conditional integration criterion, pending separate mathematical review. The Euler gauge identity still constrains the quartic obstruction when the cubic obstruction survives. It gives an actual extension if the tangent dimension exceeds an explicit combined generator bound. At most two cubic generators leave no quartic obstruction. The argument retains ordinary derivatives throughout; it does not assert that the inequality $g_3<v_1$ alone suffices in every dimension.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold, and let $H$ be very ample. Write

$$
R_k=H^0(X,kH),\qquad B_k=H^1(X,\Omega_X^1(kH)),\qquad
V_i=H^1(X,T_X(-iH)),\qquad v=\dim V_1.
$$

Work at a point of a smooth locally complete ordinary polarized deformation family where the finite-weight Picard-marked cohomology and the multiplication maps used below have locally constant rank and commute with base change. The relative Kuranishi interpretation is specified in the next section. Assume

$$
V_i=0\quad(i\ge2),\qquad
B_2=R_1B_1+R_2B_0.
\tag{1}
$$

Define

$$
G_3=B_3/(R_1B_2+R_3B_0),\qquad
D_4=B_4/(R_1^2B_2+R_4B_0),\qquad
g=\dim G_3,\quad d=\dim D_4.
\tag{2}
$$

Here $R_1^2B_2$ is the span of products $stb$ with $s,t\in R_1$ and $b\in B_2$. It is not silently replaced by $R_2B_2$. No projective-normality assumption is made.

The negative Kuranishi equations consist of a cubic
$P:V_1\to G_3^*$ and a quartic $Q:V_1\to Q_4^*$, where $Q_4=B_4/(R_4B_0)$. On the cubic zero locus, the quartic takes values in the smaller subspace

$$
\boxed{P(x)=0\quad\Longrightarrow\quad Q(x)\in D_4^*.}
\tag{3}
$$

Moreover, actual conormal and Koszul sequences on Lefschetz pencils imply

$$
\boxed{d=0\text{ if }g\le2;\qquad d\le2g-1\text{ if }g\ge3.}
\tag{4}
$$

Consequently a normal canonical Gorenstein Fano fourfold extension with normal bundle $H$ exists under the sufficient condition

$$
\boxed{v>g+d.}
\tag{5}
$$

In particular, (1) gives such an extension in each of the following cases:

* $g=0$ and $v>0$;
* $g\in\{1,2\}$ and $v>g$;
* $g\ge3$ and $v\ge3g$.

More precisely, if a projective component of $\{P=0\}\subset\mathbf P(V_1)$ has dimension at least $d$, it contains an actual integrable direction. If $g\le2$, every cubic zero is integrable. The first statement permits a larger-than-expected cubic component; smoothness of that component is unnecessary.

## The actual ordinary family

Let $T$ be a local smooth base of ordinary polarized deformations. Its Kodaira–Spencer map identifies

$$
T_T\simeq\mathcal V_0,
\qquad (\mathcal V_0)_z=H^1(U_z,\mathcal A_z)_0,
$$

where $U_z$ is the punctured cone and $\mathcal A_z$ is the simultaneous Atiyah sheaf for the Picard marking. Indeed, $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$ identifies ordinary marked polarized deformations with ordinary deformations of $X$ locally. The latter are unobstructed. These identifications and the cohomology base-change construction are recorded in [generic-moduli-primary-obstruction.md](generic-moduli-primary-obstruction.md#cohomology-at-a-general-polarized-point).

Use the formal neighborhood of this ordinary locus in the full marked Kuranishi presentation. Its nonpositive tangent coordinates are $(z,x)$, with $z\in T$ and $x\in\mathcal V_1$, and the ordinary locus is $x=0$. Weightwise splittings over the constant-rank neighborhood give this presentation with cohomology bundles as obstruction targets. This is an actual relative Kuranishi family retaining the ordinary base and its Kodaira–Spencer directions, rather than a separate fiberwise transfer with those directions omitted. The full transferred gauge vector fields may move $z$.

Write $\mathcal K(z,x)$ for its curvature. Its negative equations of weight $k$ are homogeneous of degree $k$ in $x$. The linear equation is zero throughout $T$, including its ordinary derivatives. The degree-two hypothesis in (1), together with the [Euler first-surviving-equation argument](euler-action-higher-negative-obstruction.md#first-surviving-equation), kills the quadratic equation identically on the same neighborhood. Thus the only possible negative equations are

$$
P(z,x)=\kappa_3(z,x),\qquad Q(z,x)=\kappa_4(z,x).
\tag{6}
$$

The very ample jet cutoff kills every target of weight at least five. The same Euler identity gives $R_1P=0$ identically, so $P$ takes values in the subbundle $G_3^*\subset Q_3^*$. Local constant rank of the multiplication maps makes this a genuine subbundle and allows it to be differentiated along the ordinary family.

## The retained derivative identity

For $f\in R_1$, lift the actual vector field $f\mathcal E$ to a marked Atiyah section $a_f$ of weight $+1$. Its gauge vector on the nonpositive tangent chart has the form

$$
\mathcal G_f(z,x)=(A_f(z,x),C_f(z,x)),
\tag{7}
$$

where $A_f$ is an ordinary tangent vector linear in $x$, and $C_f$ is a $V_1$ tangent vector quadratic in $x$. There is no positive tangent component: a term of positive tangent weight would have to be independent of $x$, whereas $a_f$ is closed along the ordinary locus and its gauge vector there is zero. There is no more negative tangent component by (1).

For the transferred brackets, curvature covariance reads

$$
d\mathcal K_y(\mathcal G_{a_f}(y))
=\pm\sum_{r\ge0}\frac1{r!}l_{r+2}(a_f,\mathcal K(y),y^r).
\tag{8}
$$

It follows from the curved identity $(l_1^y)^2(a_f)=\pm l_2^y(a_f,\mathcal K(y))$; see the full derivation in [euler-action-higher-negative-obstruction.md](euler-action-higher-negative-obstruction.md#gauge-covariance-of-curvature). In local cohomology frames, its weight-minus-three component has the form

$$
D_zP[A_f]+D_xP[C_f]
=-4\,fQ+L_f(z,x)P,
\tag{9}
$$

up to an overall sign convention. Here $L_f$ is linear in $x$ and records the term with one additional negative input and any corresponding change of local frame. Ordinary inputs have been incorporated by twisting along $z$. The coefficient $-4$ is the actual cohomological adjoint action of $f\mathcal E$ on weight-minus-four obstruction cohomology.

Let $Z=\{P=0\}$ in this full ordinary-family chart. On $Z$, equation (9) becomes

$$
-4\,fQ=dP(\mathcal G_f).
\tag{10}
$$

In particular, $P=0$ does not make the right side zero. It still contains both its ordinary and negative directional derivatives.

For a local section $h\in R_1$, the identity $hP=0$ holds throughout the neighborhood. Differentiate that identity in the direction $\mathcal G_f$. Terms differentiating the multiplication map are multiplied by $P$ and hence vanish on $Z$. Therefore

$$
h\,dP(\mathcal G_f)=0\quad\text{on }Z.
$$

Combining with (10) proves

$$
\boxed{hfQ=0\quad\text{on }Z\text{ for every }f,h\in R_1.}
\tag{11}
$$

The Serre dual of multiplication by $hf$ is the map $hf:B_2\to B_4$. The marking already kills $R_4B_0$. This proves (3). The calculation also works modulo the ideal generated by the components of $P$: derivatives of $hP=0$ differ from the desired identity by multiples of $P$. Thus the quotient reduction is compatible with the cubic zero scheme, not just its reduced closed points.

## Pencil bound for the residual quartic target

The [conormal–Koszul argument](euler-action-higher-negative-obstruction.md#automatic-generation-in-degree-four) gives

$$
V_2=0\quad\Longrightarrow\quad B_4=sB_3+tB_3
\tag{12}
$$

whenever $C=(s=t=0)$ is a smooth complete-intersection curve. The proof extends to reduced nodal curves by the exact normalization calculation in [lefschetz-pencil-obstruction-generator-bound.md](lefschetz-pencil-obstruction-generator-bound.md#nodal-complete-intersection). In brief, $H^1(C,\Omega_X^1(4H)|_C)=0$ for such curves, and the Koszul source controlling the cokernel in (12) is a subspace of $H^2(X,\Omega_X^1(2H))=V_2^*=0$.

Multiplication by any section of $R_1$ induces a well-defined map $G_3\to D_4$: it sends $R_1B_2$ into $R_1^2B_2$ and $R_3B_0$ into $R_4B_0$. Consequently (12) implies

$$
D_4=sG_3+tG_3.
\tag{13}
$$

Fix any smooth hyperplane section $S=(s=0)$. Its canonical bundle is $H|_S$, and $R_1\to H^0(S,K_S)$ is surjective. Choose a Lefschetz pencil in this canonical embedding and lift it to a two-dimensional subspace $W\subset R_1$. Every curve $S\cap(t=0)$ in that pencil is smooth or nodal. The characteristic-zero Lefschetz embedding theorem and its applicability without replacing $H$ by a multiple are recorded in the preceding pencil note.

Set $D_s=D_4/(sG_3)$. Equation (13) gives an everywhere surjective vector-bundle map

$$
\mathcal O_{\mathbf P(W)}(-1)\otimes G_3
\longrightarrow\mathcal O_{\mathbf P(W)}\otimes D_s,
\qquad \mathbf P(W)\simeq\mathbf P^1.
\tag{14}
$$

If $g>0$, equal positive source and target ranks are impossible: the determinant would be a nowhere-vanishing section of $\mathcal O_{\mathbf P^1}(g)$. Hence

$$
\dim D_s\le g-1,\qquad
d=\dim(sG_3)+\dim D_s\le2g-1.
\tag{15}
$$

If $g=0$, equation (13) directly gives $d=0$.

## A small cubic generator space

The needed geometric lemma is stronger than a statement about a general pencil:

$$
\boxed{\begin{gathered}
K\subset H^0(X,H),\quad\operatorname{codim}K\le2\\
\Longrightarrow\quad\exists\,s,t\in K\text{ with }(s=t=0)
\text{ a reduced smooth or nodal complete-intersection curve.}
\end{gathered}}
\tag{16}
$$

To prove it, replace $K$ by a codimension-two subspace contained in it. In the complete very ample embedding, this is the subsystem of all hyperplanes containing a fixed ambient line $L$.

First suppose $L\not\subset X$. Its base locus $X\cap L$ has finite support. At each base point $p$, the differentials of hyperplanes through $L$ have image in $T_p^*X\otimes H_p$ of rank at least two: their common tangent kernel is $T_pX\cap T_pL$, of dimension at most one. Therefore two general sections have independent differentials at all those finitely many points. Bertini away from the base locus, first for the surface and then for the curve, gives a smooth complete-intersection curve. This remains valid when the finite base scheme is nonreduced.

Now suppose $L\subset X$. Ambient linear equations through $L$ generate $\mathcal I_{L/X}(H)$, hence generate the rank-two bundle
$N_{L/X}^*\otimes H|_L$. A general section of a generated rank-two bundle on the curve $L$ has no zero. Thus a general hyperplane section $S$ through $L$ is smooth along $L$; Bertini gives smoothness away from $L$ as well.

On this smooth surface, the same subsystem generates the invertible sheaf

$$
\mathcal I_{L/S}(H|_S)=\mathcal O_S(H|_S-L).
$$

Its general residual divisor $D$ is smooth and meets $L$ transversely. This uses Bertini for the generated subsystem itself, not an unproved surjectivity onto the full space of global sections. Since $K_S=H|_S$ and $H\cdot L=1$, adjunction gives

$$
L_S^2=-3,\qquad D\cdot L=(H|_S-L)\cdot L=4.
$$

The restricted subsystem on $L\simeq\mathbf P^1$ is basepoint free of degree four, so a general member has simple zeros there in characteristic zero. Its complete-intersection curve is $L\cup D$, smooth away from the transverse intersections and nodal at those intersections. This proves (16).

For any nonzero $\lambda\in D_4^*$, consider the multiplication map

$$
\mu_\lambda:R_1\longrightarrow G_3^*,\qquad
\mu_\lambda(s)(b)=\lambda(sb).
\tag{17}
$$

If $\operatorname{rank}\mu_\lambda\le2$, the kernel in (17) contains a pair supplied by (16). Equation (13) then says $D_4=sG_3+tG_3$, but $\lambda$ annihilates both summands by construction. This contradicts $\lambda\ne0$. Consequently

$$
\boxed{0\ne\lambda\in D_4^*\quad\Longrightarrow\quad
\operatorname{rank}\mu_\lambda\ge3.}
\tag{18}
$$

Since the target in (17) has dimension $g$, it follows that $D_4=0$ for $g\le2$, proving the first part of (4). In particular, the one-generator conclusion follows independently of any proposed generic net of surface sections. The proof uses only the explicitly constructed curves through an ambient line and the already established nodal degree-four restriction vanishing.

## Integration and the component criterion

Fix the ordinary fiber. Choose any linear projection $Q_4^*\to D_4^*$ restricting to the identity on $D_4^*$. By (3), the full negative Maurer–Cartan locus has the same closed points as the common zero locus of the $g$ cubic coordinates of $P$ and the $d$ quartic coordinates of the projected $Q$. All these equations are homogeneous of positive degree in the $v$ tangent coordinates. If $v>g+d$, the height theorem gives a nonzero common zero. At that zero both actual equations (6) vanish; no higher obstruction target survives.

Alternatively, let $Z_0$ be any projective component of $\{P=0\}\subset\mathbf P(V_1)$. The restricted quartic is a section of $D_4^*\otimes\mathcal O_{Z_0}(4)$. If $\dim Z_0\ge d$, its $d$ homogeneous coordinates have a common zero on $Z_0$, by the projective dimension theorem. This supplies the more precise component criterion. A variable pointwise rank of the quartic value does not replace $d$ in this argument; one needs a fixed smaller linear target to improve that count.

The compatible formal solution, positive-grading algebraization and ample-extension theorem from [negative-weight-extension-integration.md](negative-weight-extension-integration.md) then produce the claimed actual canonical Gorenstein Fano fourfold with normal bundle $H$. This proves (5) and its stated consequences. For $g\le2$, (4) and (3) show directly that every cubic zero has zero quartic obstruction.

## Tangency and the remaining gap

Equation (12) implies $B_4=R_1B_3$, so the maps $f:Q_4^*\to Q_3^*$ for all $f\in R_1$ are jointly injective. Therefore (10) gives an exact geometric test at a cubic zero:

$$
\boxed{Q=0\quad\Longleftrightarrow\quad
\mathcal G_f\text{ is tangent to the cubic zero scheme for every }f\in R_1.}
\tag{19}
$$

A smooth cubic-zero component dominating the ordinary base does not by itself prove this tangency. Dominance supplies some tangent lift of each ordinary direction; (19) concerns the specific lift $\mathcal G_f$ supplied by the actual Euler action, including its quadratic negative component.

Likewise, ordinary parameter corrections along an arc do not erase a nonzero leading quartic. If $x(t)=tx_0+O(t^2)$ and $z(t)=z_0+O(t)$, then

$$
Q(z(t),x(t))=t^4Q(z_0,x_0)+O(t^5).
$$

Changing the higher coefficients of $z(t)$ or $x(t)$ cannot cancel this leading coefficient. One must find an actual common zero, prove the tangency in (19), or establish a sharper target bound.

Finally, replacing $f\mathcal E$ by $h\mathcal E$ for $h\in R_j$, $j\ge2$, introduces possible positive tangent components through $l_2(h\mathcal E,x)$ of weight $j-1$. The nonpositive-slice vanishing does not control derivatives in those directions. Thus this proof establishes the $R_1^2$ annihilation in (11), not arbitrary $R_2$ or $R_3$ annihilation.

The new criterion needs no full degree-three generation hypothesis, but the general gap between $g<v$ and $v>g+d$ remains when $g\ge3$. Neither this note nor the pencil argument forces a nonzero $V_1$ when $g=0$, proves (1) for every polarization, or turns a merely nef-big selector into a very ample one. The unrestricted Hodge-sum proposition remains unresolved.

The follow-up [quadratic-zero Euler rank criterion](quadratic-zero-euler-rank-closure.md) permits a nonzero primary quadratic map without assuming $C_2=0$. For very ample $H$, $V_i=0$ for $i\ge2$, and the stated actual ordinary-family and constant-rank hypotheses, suppose the primary map's common radical forms a subbundle of codimension $a$. Then $a+g\le2$ and $v>a+g$ give an actual normal-$H$ canonical Gorenstein Fano extension. The common radical must vary as a subbundle over the ordinary family; a special-fiber rank drop is insufficient. A geometric reason forcing small $a$ remains open.
