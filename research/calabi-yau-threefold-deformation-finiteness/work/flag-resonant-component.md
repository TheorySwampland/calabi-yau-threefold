# The degree-eighteen component and its reduced boundary

## Result

Fix \(s=1\) in [flag-resonant-continuation.md](flag-resonant-continuation.md), and let \(X\) be the full projective fiber. Let \(Z\) be the closure of its unique component meeting \(T\ne0\), and let \(W\) be the reduced union of all other components. Then \(Z\) is a normal rational threefold of degree \(18\), with Cohen–Macaulay homogeneous coordinate ring and Hilbert series
\[
\operatorname{Hilb}_{R_Z}(z)
=\frac{1+7z+9z^2+z^3}{(1-z)^4}.
\tag{1}
\]
Its sectional arithmetic genus is \(11\).

The scheme-theoretic intersection with the entire exterior is the reduced surface
\[
D=Z\cap W=V_Z(T,ub,vp).
\tag{2}
\]
It has nine irreducible components, degree \(16\), and
\[
\operatorname{Hilb}_{R_D}(z)
=\frac{1+7z+7z^2+z^3}{(1-z)^3},
\qquad \omega_D\cong\mathcal O_D.
\tag{3}
\]
Its ring is Cohen–Macaulay and Gorenstein. In particular \(H^1(D,\mathcal O_D)=0\); these are K3-type numerical and dualizing properties of a reducible surface, not a claim that \(D\) is a smooth K3 surface.

The hyperplane divisor \(T|_Z\) is thicker than this intersection:
\[
\operatorname{div}_Z(T)
=D+E_1+E_2,
\qquad
E_1=\mathbf P^2_{b,c,x},\quad
E_2=\mathbf P^2_{b,p,y}.
\tag{4}
\]
Thus exactly these two components occur twice in the hyperplane divisor, while every component occurs once in the actual intersection with \(W\). The canonical sheaf of \(Z\) has the exact ideal description
\[
\omega_Z\cong I_{D/Z}.
\tag{5}
\]
Since \(Z\) is normal, this identifies its canonical Weil divisor with \(-D\). In particular \(K_Z\cdot H^2=-16\), where \(H=\mathcal O_Z(1)\). It does not identify \(-K_Z\) with the given polarization.

## Component ideal

Use the eleven coordinates \(u,v,a,b,c,d,p,q,T,x,y\) of the resonant note. Let \(I_c\) be its eighteen displayed quadratic equations at \(s=1\), considered in the polynomial ring in just these eleven variables. Every other coordinate is killed by \(T\), so it vanishes on \(Z\).

The targeted saturation is particularly small:
\[
J=I_c:T^\infty=I_c+(xy-ap).
\tag{6}
\]
Thus \(J\) has nineteen quadratic generators. The known integral \(T\)-open chart implies that \(J\) is prime. Its ring has dimension four, degree \(18\), and resolution length seven over the eleven-variable polynomial ring, proving the Cohen–Macaulay assertion in (1).

The unsaturated induced ideal \(I_c\) has degree \(20\). Its two other components are precisely
\[
L_1=\mathbf P^3_{b,p,x,y},\qquad
L_2=\mathbf P^3_{a,p,x,y}.
\tag{7}
\]
All coordinates not listed are zero. The induced ring is reduced, so equivalently its ideal is the intersection of \(J\) and the two coordinate primes in (7). Both planes are actual components of the full fiber \(X\), since the full equations restrict identically to zero and \(X\) is pure of dimension three.

The exact saturation, Hilbert series, resolution length, boundary decomposition, and multiplicities are reproduced by [flag-resonant-component-calculation.m2](flag-resonant-component-calculation.m2):

~~~sh
M2 --script research/calabi-yau-threefold-deformation-finiteness/work/flag-resonant-component-calculation.m2
~~~

The targeted computations were performed in small working scripts: the saturation took about \(0.005\) seconds, the resolution about \(0.22\) seconds, and the nine boundary multiplicity calculations together less than one second. They do not repeat the full-family flatness calculation or a tangent-space enumeration. The durable script assembles those same calculations for reproduction.

## Boundary component

In the table, every coordinate not listed in the second column is zero. The fourth column is the generic multiplicity in \(T|_Z\). Write \(w*S\) for the projective cone over a listed surface \(S\), with the new coordinate \(w\) as vertex; all other exterior coordinates are zero.

| Surface | Coordinates and equation | Degree | Multiplicity in \(T|_Z\) | An exterior component containing it |
|---|---|---:|---:|---|
| \(S_u\) | \((u,a,c,d,q)\): \(ac=u^2,\ ud=aq,\ cd=uq\) | 3 | 1 | \(b_{21}*S_u\) |
| \(S_v\) | \((v,b,c,d,q)\): \(bd=-v^2,\ bq=vc,\ cd=-vq\) | 3 | 1 | \(a_6*S_v\) |
| \(Q_x\) | \((u,a,c,x)\): \(ac=u^2\) | 2 | 1 | \(b_3*Q_x\) |
| \(E_1\) | \((b,c,x)\): a plane | 1 | 2 | \(\mathbf P^3_{a_6,b,c,x}\) |
| \(\Pi_x\) | \((b,p,x)\): a plane | 1 | 1 | \(L_1\) |
| \(\Pi_d\) | \((a,d,y)\): a plane | 1 | 1 | \(\mathbf P^3_{b_{21},a,d,y}\) |
| \(Q_y\) | \((v,b,d,y)\): \(bd=-v^2\) | 2 | 1 | \(a_3*Q_y\) |
| \(E_2\) | \((b,p,y)\): a plane | 1 | 2 | \(L_1\) |
| \(Q_{ap}\) | \((a,p,x,y)\): \(ap=xy\) | 2 | 1 | \(L_2\) |

The two cubic surfaces are rational normal scrolls of type \((1,2)\), as seen from the minors of
\[
\begin{pmatrix}a&u&d\\u&c&q\end{pmatrix},
\qquad
\begin{pmatrix}b&v&c\\v&-d&q\end{pmatrix}.
\]
The surfaces \(Q_x,Q_y\) are quadric cones with vertices at the coordinate points of \(x,y\), while \(Q_{ap}\) is a smooth quadric. The remaining surfaces are planes.

The minimal-prime decomposition of \(J+(T)\) gives exactly these nine surfaces. Its degree is \(18\); the reduced support has degree
\[
3+3+2+1+1+1+2+1+2=16.
\]
The two additional units of degree are exactly the multiplicities of \(E_1,E_2\) in the fourth column. There is an exact ideal equality
\[
\sqrt{J+(T)}=J+(T,ub,vp).
\tag{8}
\]

Each exterior component in the last column is checked directly in the full equations. For example, the vertex \(a_6\) is adjacent to every displayed coordinate of \(S_v\), and all its nonneighbors vanish on \(S_v\). Adding \(a_6\) freely therefore gives the stated cone inside \(X\). The same argument works for \(b_{21},b_3,a_3\). Each cone is irreducible of dimension three, and is consequently a component of the pure threefold \(X\). The eight distinct components in that column account for all nine surfaces; \(L_1\) meets \(Z\) in two planes.

More explicitly,
\[
Z\cap L_1=V_{L_1}(xy)=\Pi_x\cup E_2,
\qquad
Z\cap L_2=V_{L_2}(xy-ap)=Q_{ap}
\tag{9}
\]
scheme-theoretically. For the four exterior vertices used above, the entire union of components meeting that vertex has the following exact intersection ideal on \(Z\):

| Vertex | Ideal added to \(J\) |
|---|---|
| \(a_3\) | \((u,a,c,p,q,T)\) |
| \(a_6\) | \((u,a,p,T,y)\) |
| \(b_3\) | \((v,b,d,p,q,T)\) |
| \(b_{21}\) | \((v,b,p,T,x)\) |

These ideals include any smaller-dimensional intersections as well as the surfaces in the first table. To see exactness, localize the full ring at the chosen exterior coordinate \(w\). Its nonneighbors vanish. After setting them to zero, no remaining equation involves \(w\), so saturation by \(w\) is exactly the ideal obtained by adjoining its nonneighbors. Restricting to \(Z\) gives the table.

## Exact intersection with the exterior

Let \(R\) be the homogeneous ring of the full fiber, and let \(P\subset R\) be the prime defining \(Z\). By (6), \(P\) is generated by the twenty-three coordinates outside the central eleven and by
\[
F_0=xy-ap.
\]
The three elements \(T,ub,vp\) annihilate \(P\). For the exterior coordinates, this follows directly from the unchanged nonedges: \(T\) kills all of them; \(u\) kills \(a_3,\ldots,a_6\), while \(b\) kills \(b_3,\ldots,b_{21}\); and \(p\) kills the first group, while \(v\) kills the second.

For the remaining generator, the rolling relations give
\[
TF_0=a(vx-Tp)=0,
\qquad
vpF_0=p^2Ty-vap^2=0.
\]
For \(ubF_0\), use \(ub=pc\), \(cy=T(u-v)\), \(Tx=up\), and \(ab=(u-v)p\):
\[
ubxy=pcxy=p(Tx)(u-v)=up^2(u-v)=ubap.
\tag{10}
\]
Thus \((T,ub,vp)\subset\operatorname{ann}_R P\).

Because \(X\) is reduced, \(\operatorname{ann}_R P\) is the ideal defining the union \(W\) of its other components. Its image in \(R_Z\) is therefore the scheme-theoretic intersection ideal \(I_{Z\cap W}\), and this image contains \((T,ub,vp)R_Z\). Equality of supports follows from the nine explicit exterior attachments in the first table, together with the fact that all of \(W\) lies in \(T=0\). The contained ideal is radical by (8). An ideal containing a radical ideal and having the same radical must equal it. Consequently
\[
I_{Z\cap W}=(T,ub,vp)R_Z,
\]
which proves the full scheme-theoretic assertion (2), including possible contributions from the rest of the exterior. In particular the doubled hyperplane components do not remain doubled in this intersection.

## Normality and rationality

The Cohen–Macaulay ring of \(Z\) satisfies Serre’s \(S_2\) condition. Its \(T\)-open set is smooth. At the generic point of each of the seven multiplicity-one boundary surfaces, the one-dimensional local ring has quotient of length one by \(T\); hence its maximal ideal is generated by \(T\), so it is a discrete valuation ring.

The two doubled surfaces also have regular generic points. Near the generic point of \(E_1\), the coordinates \(b,c,x\) are units. The equations give
\[
p=ub/c,\qquad T=u^2b/(cx).
\tag{11}
\]
All other coordinates are then regular expressions in \(u\) and these units. For instance
\[
v=u^3b^2/(c^2x^2),\quad q=u^3b/(cx^2),\quad
a=(u^2-T^2)/c,\quad d=Ta/x,\quad y=T(u-v)/c.
\]
Thus the generic local parameter is \(u\), and \(T\) has order two there.

Near the generic point of \(E_2\), the coordinates \(b,p,y\) are units. The relations \(pd=Ty\), \(bd=T^2-v^2\) give
\[
v^2+(by/p)T-T^2=0.
\tag{12}
\]
The derivative with respect to \(T\) is a unit at \(T=v=0\). All remaining coordinates eliminate regularly using
\[
u=-\frac{pTv}{by-pT},\qquad
a=\frac{p(u-v)}b,\qquad x=ap/y,\qquad
c=ub/p,\quad q=T^2/p,\quad d=Ty/p.
\]
The denominator \(by-pT\) is a unit at this generic point. Hence the local ring is a discrete valuation ring with parameter \(v\), and \(T\) again has order two. This proves \(R_1\), and therefore normality, without computing a Jacobian ideal or normalization.

Rationality is already visible on the projective chart \(T=1\), \(a\ne0\):
\[
\mathbf k[u^{\pm1},p^{\pm1},a^{\pm1}],
\qquad c=(u^2-1)/a.
\tag{13}
\]
It is a dense three-dimensional torus. The complementary chart [flag-resonant-cycle-chart.md](flag-resonant-cycle-chart.md) gives more information about the exterior: on \(ua\ne0\), the full fiber is a product with the cone over a \(21\)-cycle, and \(Z\) corresponds to the cycle edge \(\{x,q\}\). Its own localized ring is \(\mathbf k[u^{\pm1},a^{\pm1},x,q]\). This exhibits the two adjacent exterior branches along that part of its boundary. No classification as a del Pezzo fibration or named Fano model is asserted here.

## Canonical ideal

The full ring \(R\) is Gorenstein with \(\omega_R\cong R\), because it has the same Gorenstein sphere initial ideal and \(a\)-invariant zero. The quotient \(R_Z=R/P\) is Cohen–Macaulay of the same dimension. Canonical-module duality in codimension zero therefore gives
\[
\omega_{R_Z}\cong\operatorname{Hom}_R(R/P,R)
=\operatorname{ann}_R P.
\tag{14}
\]
The natural map from this annihilator to \(R_Z\) is injective: its kernel is the intersection of the ideals of \(W\) and \(Z\), which is zero in the reduced ring \(R\). Its image is exactly \(I_D\), already computed above. This proves (5), rather than inferring it only from numerical symmetry.

The Hilbert series provides a useful consistency identity:
\[
\operatorname{Hilb}_{I_D}(z)
=\frac{z+9z^2+7z^3+z^4}{(1-z)^4}
=\operatorname{Hilb}_{\omega_{R_Z}}(z).
\tag{15}
\]
The resolution of \(R_D\) has length eight and final rank one over the eleven-variable polynomial ring. Together with (3), this proves that it is Gorenstein with \(a\)-invariant zero, hence \(\omega_D\cong\mathcal O_D\).

Finally the Hilbert numerator in (1) gives sectional genus
\[
g=1+\sum_i(i-1)h_i=11.
\]
The canonical ideal also gives \(K_Z\cdot H^2=-\deg D=-16\), consistent with \(2g-2=(K_Z+2H)H^2\). The numerator \((1,7,9,1)\) is not palindromic: this embedding is not arithmetically Gorenstein, and its polarization must not be identified with the anticanonical class.

## A non-Cartier boundary point

There is a specific point where the reduced boundary is not Cartier. Let \(P_b\) be the coordinate point with \(b=1\) and every other coordinate zero. This point lies on \(Z\), on both doubled planes, and on \(D\). On the affine chart \(b=1\), four equations give the exact eliminations
\[
u=pc,\qquad a=p^2c-vp,\qquad q=vc,\qquad d=T^2-v^2.
\tag{16}
\]
The local maximal ideal at \(P_b\) is consequently generated by \(p,c,v,T,x,y\), and the boundary ideal becomes
\[
I=(T,pc,pv).
\tag{17}
\]

All three generators are needed locally. To see this without a local resolution, map the local ring to
\[
S=\mathbf k[p,c,v]/(p,c,v)^3
\]
by setting
\[
b=1,\quad u=pc,\quad a=-vp,\quad q=vc,\quad d=-v^2,
\qquad T=x=y=0.
\tag{18}
\]
Every one of the nineteen equations in (6) vanishes in \(S\). The four eliminations in (16) hold modulo the cube of the maximal ideal; every other nonzero expression has degree at least three in \(p,c,v\). The image of \(I\) is \((pc,pv)\), while the image of \(\mathfrak m_{P_b}I\) is zero. Since \(pc,pv\) are independent quadratic monomials in \(S\), their classes in \(I/\mathfrak m_{P_b}I\) are independent.

Independence of the remaining generator follows from the second local map
\[
\mathcal O_{Z,P_b}\longrightarrow\mathbf k[\epsilon]/(\epsilon^2),
\qquad b\longmapsto1,\quad T\longmapsto\epsilon,
\]
with every other coordinate sent to zero. Again all nineteen equations vanish. This sends \(I\) to \((\epsilon)\) and \(\mathfrak m_{P_b}I\) to zero, while both \(pc,pv\) map to zero. Thus
\[
\dim_{\mathbf k}I/\mathfrak m_{P_b}I=3.
\tag{19}
\]
By Nakayama's lemma, the rank-one ideal \(I\) is not locally principal. Hence \(D\) is not Cartier at \(P_b\). By (5), the canonical module of \(\mathcal O_{Z,P_b}\) is not invertible, so this local ring is not Gorenstein.

This assertion concerns the intersection point \(P_b\), not the generic points of the doubled planes. Those generic points remain smooth on \(Z\), and \(D\) is principal there as shown above. No assertion about the \(\mathbf Q\)-Cartier index is made.

## Scope

This determines the central component, its complete hyperplane boundary, and its scheme-theoretic intersection with the entire remaining fiber. It identifies eight actual exterior components that meet it along surfaces. It does not classify every component of \(W\), prove that all exterior mergers integrate, or give a smoothing of the full threefold. The normality argument is confined to the required codimension-one charts; no large singular-locus or normalization calculation was used.

The ring of \(Z\) is arithmetically Cohen–Macaulay and is not arithmetically Gorenstein. Separately, the local argument at \(P_b\) proves that the projective scheme is not Gorenstein there and that \(D\) is not Cartier there; these conclusions do not follow merely from the asymmetric Hilbert numerator. The identity \(K_Z+D\sim0\) is established in the canonical Weil-divisor and dualizing-sheaf sense. The reducible AG K3-type surface \(D\) is therefore not a smooth anticanonical Cartier K3 boundary, and this pair does not satisfy the smooth Fano/K3 hypotheses of a gluing theorem requiring them.
