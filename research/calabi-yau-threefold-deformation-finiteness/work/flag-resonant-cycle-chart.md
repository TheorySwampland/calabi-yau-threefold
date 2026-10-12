# A residual twenty-one-cycle on the resonant fiber

## Result

Let \(R\) be the \(s=1\) fiber of [flag-resonant-continuation.md](flag-resonant-continuation.md). Retain \(u=a_0\), \(a=a_1\), \(x=b_2\), and the preparation vertex \(q\). There is an exact isomorphism of the full localized homogeneous ring
\[
R[(ua)^{-1}]
\cong
\mathbf k[u^{\pm1},a^{\pm1}]\otimes_{\mathbf k}\mathbf k[C_{21}],
\tag{1}
\]
where the cycle has the cyclic vertex order
\[
x=b_2,\ b_3,\ b_4,\ \ldots,\ b_{21},\ q.
\tag{2}
\]
Under this isomorphism,
\[
T=\frac{xq}{u}.
\tag{3}
\]

Consequently, in this chart the closure \(Z\) of the unique component meeting \(T\ne0\) is the component belonging to the edge \(\{x,q\}\). The other twenty cycle edges give twenty distinct exterior components, each meeting this chart. The boundary \(T=0\) restricts to \(xq=0\) on the central component.

This identifies an explicit remaining attachment to \(Z\): its intersection with the component of the neighboring edge \(\{x,b_3\}\) lies along the \(x\)-axis. Similarly its intersection with the component of \(\{b_{21},q\}\) lies along the \(q\)-axis. Thus a deformation of \(qb_3=0\), with a nonzero coefficient along the \(x\)-axis, would locally merge the central component with the first exterior component. The full tangent calculation in [flag-resonant-exterior.md](flag-resonant-exterior.md) proves that this correction cannot be induced to first order by a global projective deformation, even with arbitrary accompanying corrections.

## Elimination

The eighteen changed equations of the resonant fiber include
\[
uv=pq=T^2,\quad xq=uT,\quad Tx=up,\quad
ac=u^2-T^2,\quad pc=ub,\quad aq=ud,\quad uy=Ta.
\]
On \(ua\ne0\), these eliminate all variables except those on the right of (1):
\[
\begin{aligned}
T&=xq/u,&v&=x^2q^2/u^3,&p&=x^2q/u^2,\\
c&=(u^2-x^2q^2/u^2)/a,&
b&=pc/u,&d&=aq/u,&y&=xqa/u^2.
\end{aligned}
\tag{4}
\]
Here \(b=b_1\), \(c=a_7\), \(d=b_{22}\), and \(y=a_2\). The four coordinates \(a_3,a_4,a_5,a_6\) vanish because their products with the unit \(u\) are unchanged nonedges.

All central and rolling equations reduce identically under (4). For example,
\[
\begin{aligned}
ab&=(u-v)p,&cd&=(u-v)q,&bd&=T^2-v^2,\\
vx&=Tp,&xd&=Ta,&yq&=Td,&yc&=T(u-v).
\end{aligned}
\]
Thus these equations impose no further relation on \(u,a,x,q\).

Among the remaining coordinates in (2), the original unchanged edges form the path
\[
x-b_3-b_4-\cdots-b_{21}-q.
\]
The old nonedge \(xq\) has been replaced by \(xq=uT\), so eliminating \(T\) makes \(xq\) unrestricted. The unchanged nonedges among the remaining coordinates are therefore exactly those of the cycle \(C_{21}\).

For completeness, the equations involving an eliminated coordinate also reduce to this cycle ideal. Let \(w=b_j\) with \(3\le j\le21\). The only surviving neighbors of \(x\) in (2) are \(b_3,q\), and those of \(q\) are \(b_{21},x\). Therefore
\[
xqw=0
\tag{5}
\]
in the cycle ring for every such \(w\): at \(w=b_3\), use \(qw=0\); at \(w=b_{21}\), use \(xw=0\); at all other \(w\), either relation suffices.

The unchanged equations \(Tw=0\), \(pw=0\), and \(bw=0\), whenever required, become multiples of (5). The equations \(vw=0\) are also multiples of (5). An unchanged equation \(dw=0\) occurs exactly for \(3\le j\le20\), where \(qw=0\), and reduces to a unit multiple of \(qw\). Neither \(a\) nor \(c\) has an unchanged nonedge with one of these \(w\); \(y\) is an \(A\)-coordinate and is also adjacent to them. Equations involving one of \(a_3,\ldots,a_6\) vanish after those coordinates have been eliminated. The remaining relations among eliminated coordinates are either already in the displayed central system or follow by direct substitution from (4).

Hence the substitution defines a homomorphism from the full localized ring to the right side of (1). The surviving coordinates define its inverse, since all eliminated coordinates are recovered by (4). This proves (1) without a new computer-algebra calculation.

## Component and boundary

The minimal primes of a cycle Stanley–Reisner ring are indexed by its edges. For an edge \(e\), the corresponding component is its coordinate affine plane, obtained by setting every cycle coordinate outside \(e\) to zero. There are twenty-one such components in (1).

The product \(xq\) is nonzero on only the component \(e=\{x,q\}\). It follows from (3) that exactly this component meets \(T\ne0\). Its localized ideal is
\[
(b_3,\ldots,b_{21}),
\]
and its ring is
\[
\mathbf k[u^{\pm1},a^{\pm1},x,q].
\tag{6}
\]
Thus the closure \(Z\) is smooth on this entire chart, including the two boundary branches \(x=0\) and \(q=0\). Their intersection \(x=q=0\) is also smooth on \(Z\); the singularity of the full fiber there comes from the other cycle components.

The exterior component belonging to \(\{x,b_3\}\) has ring
\[
\mathbf k[u^{\pm1},a^{\pm1},x,b_3].
\tag{7}
\]
It meets (6) along \(\mathbf k[u^{\pm1},a^{\pm1},x]\), where \(q=b_3=0\). On \(x\ne0\), all other cycle variables vanish, so the full local ring is
\[
\mathbf k[u^{\pm1},a^{\pm1},x^{\pm1},q,b_3]/(qb_3).
\tag{8}
\]
This is an ordinary double crossing. The other endpoint has the symmetric description with \(q\) inverted and equation \(xb_{21}=0\).

On the projective chart \(u=1\), formula (1) loses one Laurent coordinate and becomes
\[
\mathbf k[a^{\pm1}]\otimes\mathbf k[C_{21}].
\tag{9}
\]
The cycle-cone vertex times \(\mathbf G_m\) is therefore an actual curve of the projective threefold where all twenty-one local components meet.

## Scope

The cycle in (1) is the boundary geometry of the new resonant fiber, rather than a claim that the full global threefold is a product with a cycle cone. The chart proves that substantial exterior geometry remains after the smooth integral \(T\)-open has formed. Local smoothability of the cycle cone alone does not give a global smoothing, while a restriction on selected tangent directions would not by itself give an all-order obstruction.

The actual exterior family \(a_3a_5=a_4L\) in [flag-resonant-exterior.md](flag-resonant-exterior.md) leaves (1) unchanged: the three coordinates \(a_3,a_4,a_5\) are still killed by the unit \(u\). Thus that family merges exterior branches away from this chart and does not remove the attachment obstruction recorded here.

The degree and global projective closure of \(Z\) are treated separately in [flag-resonant-component.md](flag-resonant-component.md). No earlier Gröbner certificate or tangent enumeration is repeated here.
