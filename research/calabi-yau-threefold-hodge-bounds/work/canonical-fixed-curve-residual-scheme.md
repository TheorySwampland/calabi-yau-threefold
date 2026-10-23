# Canonical fixed curve and residual scheme

Date: 2026-10-23. Status: new consequences of the accepted minimum-selector volume and discrepancy bounds, pending separate independent mathematical review. The total positive degree of the canonical fixed part is at most two. If this fixed part is nonzero, its residual finite base scheme on the smooth canonical resolution has length at most two and is curvilinear. This also bounds actual embedded base structure wherever the original general section is smooth. Singular points of that section remain a separate descent issue.

## Setup

Retain the nonfibred high-Chern minimum-volume branch of [primary-canonical-image-scroll-exclusion.md](primary-canonical-image-scroll-exclusion.md), with

$$
V=L^3\ge730,\qquad j=\frac{c_2(X)L-2V}{4}\ge0.
$$

The general actual member $D\in|L|$ is normal Du Val by [nef-big-conductor-normality.md](nef-big-conductor-normality.md). Let $S\to D$ be its minimal resolution. Thus $S$ is smooth minimal, $q(S)=0$, and $K_S^2=V$. Write

$$
|K_S|=|N|+Z,
\qquad a=K_SZ,\qquad b=NZ,\qquad
Q=\sum_i m_i^2,
$$

where $Z$ is the full fixed divisor and the $m_i$ are the successive multiplicities resolving the finite base ideal of $|N|$. Both $K_S$ and $N$ are nef and big. The existing identities and bounds are

$$
\beta=a+b+Q\le5-j,
\qquad
t=b+\sum_i m_i(m_i+1),
\qquad Z\ne0\Longrightarrow b\in2\mathbf Z_{>0}.
\tag{1}
$$

For $s=10-j-\beta=5$, the accepted scroll bound gives $t\le6$. We use only this row of its sharper discrepancy table.

## Fixed degree and residual length

Assume $Z\ne0$. Equation (1) first gives $a\le3$. Hodge index for the nef big $K_S$ yields

$$
Z^2\le\frac{a^2}{V}<1.
$$

Since $Z^2=a-b$ is integral, it is nonpositive. Therefore $b\ge a$. Combining this with the even positivity of $b$ and $a+b\le5$ gives

$$
\boxed{a\le2.}
\tag{2}
$$

The initial bound on the residual point cost is $Q\le3$. A primary ideal in a regular two-dimensional local ring with order at least two has Hilbert–Samuel multiplicity at least four. The multiplicity of each local residual ideal equals the sum of the $m_i^2$ in its cluster. Thus every nonempty residual local ideal has order one. After choosing a regular parameter $u$ in it, its image in the discrete valuation ring modulo $u$ is principal. In analytic coordinates it is

$$
(u,v^m),\qquad m\ge1.
\tag{3}
$$

Its colength and multiplicity both equal $m$, and its point resolution has $m$ successive multiplicities equal to one. Hence the length of the entire residual scheme is exactly $Q$, and

$$
t=b+2Q.
\tag{4}
$$

If $Q=3$, equation (1) forces

$$
a=0,\quad b=2,\quad j=0,\quad\beta=5,\quad s=5.
$$

Equation (4) then gives $t=8$, contradicting $t\le6$. Consequently

$$
\boxed{Z\ne0\Longrightarrow
\operatorname{length}(\operatorname{Bs}|N|)=Q\le2.}
\tag{5}
$$

The residual scheme is therefore empty, one reduced point, two reduced points, or one curvilinear double point. This statement concerns the actual scheme on the smooth minimal surface, before its point resolution.

All numerical possibilities are contained in the following table. The table gives necessary conditions and does not assert realizability.

| $a$ | $b$ | $Z^2$ | Possible $Q$ | Further constraint |
| --- | --- | --- | --- | --- |
| $0$ | $2$ | $-2$ | $0,1,2$ | $j\le3-Q$ |
| $0$ | $4$ | $-4$ | $0,1$ | $j\le1-Q$ |
| $1$ | $2$ | $-1$ | $0,1,2$ | $j\le2-Q$ |
| $1$ | $4$ | $-3$ | $0$ | $j=0$ |
| $2$ | $2$ | $0$ | $0,1$ | $j\le1-Q$ |

The support of $Z$ has at most two connected components. Indeed, decompose $Z$ according to its disconnected supports as $\sum Z_\nu$. Adjunction parity gives $NZ_\nu\in2\mathbf Z$, because the other fixed components are disjoint from $Z_\nu$. If $NZ_\nu=0$, Hodge index for $N$ gives $Z_\nu^2<0$, contradicting $K_SZ_\nu=Z_\nu^2\ge0$. Thus every connected component costs at least two in $b\le4$. This counts connected blocks, not their irreducible curves.

## Actual embedded base structure on the smooth section

Let $B\subset X$ be the complete scheme-theoretic base locus of $|L|$, and assume $Z\ne0$. At a point $x\in D_{\mathrm{sm}}$, let $s$ be a local equation of $D$. Complete canonical restriction identifies the image of its base ideal with

$$
I_B/(s)=fJ\subset\mathcal O_{D,x},
\tag{6}
$$

where $f$ cuts out the local fixed divisor and $J$ is the residual finite base ideal. At a point outside that residual scheme, $J$ is the unit ideal. At a residual point, (3) and (5) give $J=(u,v^m)$ with $m=1$ or $2$. Hence, in regular local coordinates on $X$,

$$
\boxed{I_B=(s,fu,fv^m),\qquad m\in\{1,2\}.}
\tag{7}
$$

If $f$ is a nonunit, the pure curve ideal is $(s,f)$. The finite embedded torsion of the base scheme is exactly

$$
H^0_{\mathfrak m_x}(\mathcal O_{B,x})
\simeq(f)/(fJ)\simeq\mathcal O_{D,x}/J.
\tag{8}
$$

For the first equality, use the exact sequence from $\mathcal O_D/(fJ)$ to $\mathcal O_D/(f)$; the last ring is Cohen–Macaulay of dimension one and has no finite-length submodule. If $f$ is a unit, the same local quotient is instead an isolated base point, with ideal $(s,u,v^m)$.

Summing (8) over the smooth locus of $D$ gives

$$
\boxed{
\text{total embedded-base length on }D_{\mathrm{sm}}
+\text{total isolated-base length on }D_{\mathrm{sm}}
\le2.
}
\tag{9}
$$

In particular, if an ambient base curve exists, isolated ambient base points have total length at most two and are complete intersections. The [isolated-base theorem](isolated-base-scheme-length-bound.md) already proves that a general $D$ is smooth at every such isolated point, so all isolated points are included in (9).

No equality between an ideal on a Du Val singularity and the pushforward of its pulled-back ideal is assumed. Formula (9) therefore does not bound embedded torsion supported at singular points of $D$. Nor does the at-most-two connected-block count bound the rank of a null ADE configuration.

## The genus-two row

If a positive-degree ambient base curve has normalization genus two, let $C\subset S$ be its strict transform. By (2), $K_SC\le2$, while Hodge index and adjunction give

$$
C^2\le0,\qquad
2\le p_a(C)=1+\frac{C^2+K_SC}{2}\le2.
$$

Thus $C$ is smooth of genus two, $K_SC=2$, and $C^2=0$. It occurs with multiplicity one in $Z$ and is the unique positive-degree component. Necessarily

$$
\boxed{a=b=2,\quad Z^2=0,\quad
\beta=4+Q,\quad Q\le1,\quad j\le1-Q.}
\tag{10}
$$

Write $Z=C+R$, where $K_SR=0$. If $R\ne0$, Hodge index first gives $R^2<0$, while $Z^2=C^2=0$ gives $R^2=-2CR$. Moreover $NC>0$: a nonzero effective curve with square zero cannot be orthogonal to the nef big $N$. Thus

$$
\boxed{R^2=-2,\qquad CR=NR=NC=1.}
\tag{11}
$$

In this nonzero-remainder case, the restriction of $H^0(S,N)$ to $C$ is nonzero because $|N|$ has no fixed component. A degree-one line bundle on a genus-two curve has at most one section, so this restriction has a base point on $C$. Equation (10) consequently forces $Q=1$, $j=0$ and $\beta=5$; the unique residual base point is reduced and lies on $C$.

The curve $C$ is nef, since it is a prime curve with square zero. This does not establish that any multiple of $C$ moves.

There is a further precise constraint in the clean case. Assume that the ambient genus-two curve is smooth and that, in a neighbourhood of its entire support, $B$ is exactly this reduced curve, with no other base component. Its first-order base sections globally generate

$$
E=(I_C/I_C^2)\otimes L|_C,
\qquad \deg E=2L\cdot C-\deg K_C=2.
$$

A globally generated line bundle of degree two on a genus-two curve is $K_C$, so $\det E=K_C$. Three general sections generate the rank-two bundle everywhere: the rank-drop condition has codimension two, greater than the curve dimension. They define a map to $\operatorname{Gr}(2,3)\simeq\mathbf P^2$. Its Plücker coordinates lie in the two-dimensional space $H^0(K_C)$, so its image is a line. The universal quotient bundle restricts on that line as $\mathcal O\oplus\mathcal O(1)$, and therefore

$$
E\simeq\mathcal O_C\oplus K_C.
\tag{12}
$$

A general $D$ is smooth along $C$, since a general section of the globally generated rank-two $E$ has no zero. In this clean case, any remaining fixed component is disjoint from $C$ and has $K_S$-degree zero. Equation (10) forces it to vanish: otherwise $R^2<0$ would contradict $Z^2=C^2+R^2=0$. Thus $Z=C$.

Set $T=\mathcal O_C(C)=K_C\otimes(L|_C)^{-1}$. The determinant identity in (12) gives $T^2\simeq\mathcal O_C$. Moreover $T$ is nontrivial. Indeed, a nonzero effective divisor contained in the fixed part of a complete linear system cannot move, so $h^0(S,\mathcal O_S(C))=1$. The sequence for $C$, together with $q(S)=0$, then gives $H^0(C,T)=0$. Consequently

$$
\boxed{
T\ne\mathcal O_C,\qquad T^2\simeq\mathcal O_C,
\qquad
N_{C/X}\simeq T\oplus(K_C\otimes T).
}
\tag{13}
$$

This identifies the normal bundle of the clean genus-two survivor. It supplies no unobstructed deformation of $C$ and no free pencil: higher neighbourhood and deformation obstructions remain. The unrestricted minimum-volume and Hodge-sum bounds are still open.
