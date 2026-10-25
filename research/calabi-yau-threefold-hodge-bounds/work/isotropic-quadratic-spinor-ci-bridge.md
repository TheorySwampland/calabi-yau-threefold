# An isotropic quadratic jet forces a complete-intersection spinor point

Date: 2026-10-25. Status: new local structure theorem, pending separate mathematical review. The actual quadratic-jet selection has a sharp geometric consequence when its exceptional-plane system is free: the coordinate ideal is a three-generator complete intersection, one spinor hull is free, and the other is canonically generated with three generators. Every remaining isolated bad point must retain quadratic base on the first exceptional plane. This supplies a structure theorem, not a new local example or an additional relation-selection assertion.

## Result

Let $p$ be an isolated coordinate-base point on the smooth threefold source, let $R=\mathcal O_{X,p}$ with maximal ideal $\mathfrak m$, and trivialize $H$. Write the actual six coordinates as $p_{ij}$, so

$$
p_{12}p_{34}-p_{13}p_{24}+p_{14}p_{23}=0,
\qquad J=(p_{ij})\subseteq\mathfrak m^2.
\tag{1}
$$

Assume the tensor of their quadratic initial forms is zero as in the [actual quadratic-jet selection](rank-six-quadratic-jet-selection.md#source-and-finite-quadratic-jet-condition). Equivalently, their coefficient image in the six-dimensional Plücker space is totally isotropic. Suppose also that those initial forms have no common zero in $\mathbf P(T_pX)$.

Then, up to exchanging the hulls,

$$
\boxed{
J=(a,b,c),\quad \ell(R/J)=e(J)=8,\quad
E_p\simeq\operatorname{coker}[R\xrightarrow{(a,b,c)}R^3],
\quad F_p\simeq R^2.
}
\tag{2}
$$

The quadratic initial forms of $a,b,c$ are a regular sequence. Canonical evaluation generates $E_p$, its residue rank is three, and the opposite residue rank is one. In particular

$$
t_{E,p}=8,\qquad t_{F,p}=0.
\tag{3}
$$

For a general canonical Serre section, the local curve is lci, it is Cartier on a general compatible determinant surface, and its restricted coordinate ideal is principal. Thus this selected point satisfies the local curve conditions needed by the spinor net argument, despite having zero first coordinate jet. No global integrality assertion for the full Serre curve is added.

## From the isotropic plane to the actual module

A totally isotropic subspace of the nonsingular six-dimensional Plücker quadratic space has dimension at most three. Two or fewer homogeneous forms cannot cut an empty subscheme of $\mathbf P^2$, so the freeness hypothesis forces dimension exactly three.

Every maximal isotropic plane in $\operatorname{Gr}(2,4)$ is of one of its two ruling types: its two-planes either contain a fixed vector or lie in a fixed three-dimensional space. A constant change of frame in $\mathbb C^4$, and an exchange of the two spinor labels if necessary, therefore put the coordinates in the form

$$
a=p_{12},\quad b=p_{13},\quad c=p_{14},\qquad
d=p_{23},\quad e=p_{24},\quad f=p_{34},
$$

where $a,b,c$ have independent quadratic initial forms without a common projective zero, and $d,e,f\in\mathfrak m^3$.

The initial regular sequence makes $a,b,c$ a regular sequence in $R$. The actual relation is

$$
af-be+cd=0.
$$

Exactness of its Koszul complex gives $u,v,w\in R$ such that

$$
d=ub-va,\qquad e=uc-wa,\qquad f=vc-wb.
\tag{4}
$$

Consequently the full, untruncated Plücker vector factors as

$$
(1,u,v,w)\wedge(0,a,b,c).
\tag{5}
$$

The first vector is primitive. After eliminating it from $R^4$, the other vector is precisely $(a,b,c)$ in a free module of rank three. Since $(a,b,c)$ has height three, its rank-two cokernel is reflexive. The complementary kernel is free of rank two. These are the canonical spinor hulls, since they agree with the ordinary spinor construction off the coordinate base and extend reflexively. Formula (4) also gives $J=(a,b,c)$, with no omitted higher-order generator.

The initial regular sequence of three quadrics gives length $2\cdot2\cdot2=8$. Dualizing its length-one presentation identifies $T_E=R/(a,b,c)$; the partner is free. This proves (2)–(3).

## The Serre curve and the complete base

A general canonical section of the generated hull has a primitive lift. After changing its three generators, write that section as $e_3$ and the relation as $(a',b',c')$. Then

$$
I_C=(a',b'),\qquad J_C=(c')\subset R/(a',b').
\tag{6}
$$

The third element is a nonzerodivisor on this complete-intersection curve. A second canonical section with independent residue gives a primitive linear combination of $a',b'$ as determinant. It makes $C$ Cartier on the corresponding determinant surface. The free partner has a nonzero canonical residue and a general section avoids the fixed point. These statements apply simultaneously at any prescribed finite set of such points.

There is also exact local agreement with an order-two complete base. If the complete ideal $I_p$ satisfies

$$
J\subseteq I_p\subseteq\mathfrak m^2,
$$

then all three ideals have multiplicity eight and the same integral closure. Indeed, on the ordinary blowup of $p$, the three quadratic initial forms generate $\mathcal O_{\mathbf P^2}(2)$ everywhere. Thus the pullback of $J$ is $\mathcal O(-2E)$, exactly as for $\mathfrak m^2$. This identifies their integral closures; the intermediate ideal has the same closure as well. This statement concerns ambient integral closure. The actual curve principality in (6) was proved separately, without transferring principality through integral closure.

## The residual alternative

At a point selected by the quadratic-jet theorem, the following dichotomy is now explicit:

* If the quadratic system is free on the first exceptional plane, (2) applies and excludes higher-generator and rank-zero-evaluation failure there.
* Otherwise the selected subsystem retains a nonempty base on that plane, or all its quadratic terms vanish. The isotropic rank bound alone does not remove that residual base.

For an isolated primary coordinate ideal, the second alternative gives a modest multiplicity upgrade. A quadratic basepoint makes the ordinary blowup fail to principalize $J$ as $\mathcal O(-2E)$, so $J$ cannot have the integral closure of $\mathfrak m^2$. The equality criterion for multiplicities of nested primary ideals in the regular local ring therefore gives

$$
e(J)\ge9.
\tag{7}
$$

If all quadratic terms vanish, the stronger inclusion $J\subseteq\mathfrak m^3$ gives $e(J)\ge27$. These are coordinate-base charges; they are not separate lower bounds for either individual hull's third Chern class or CM type.

The [residual trace and type budget](serre-residual-trace-budget.md) continues to control any non-Cartier or non-lci curve point that remains. The selected relation need not make the exceptional quadratic system free, and no global exclusion of its remaining base has been proved. In particular, the local conclusion above does not lower the unrestricted Chern-ratio coefficient by itself.
