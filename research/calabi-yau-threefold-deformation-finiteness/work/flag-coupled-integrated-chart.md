# The local geometry of the integrated zero-character direction

Date: 2026-10-14. Status: exact elimination and component analysis for the closed family in [flag-coupled-rational-integration.md](flag-coupled-rational-integration.md). This continuation is not an integral smoothing.

## Coordinate change

Use the global coordinates of [flag-coupled-global-stratum.md](flag-coupled-global-stratum.md). Set
\[
\lambda=1+t,\qquad h=\lambda^{-1},\qquad r=t/\lambda.
\]
The closed quadratic tails permit the linear homogeneous changes
\[
U=u-tb+rv,\qquad a'=a-tp,\qquad D=d-tv,
\qquad W=A-tx+ry.
\tag{1}
\]
Most of the central and exterior relations recover their previous form in these coordinates. The new parameter remains in the attachments to \(x\); it is not removed by (1).

On \(b=1\), the unchanged exterior equations kill all long-path coordinates. The central equations give
\[
\begin{gathered}
U=pc,\qquad u=pc+t-rv,\qquad
a=p(pc+t-v),\qquad q=cv,\qquad
d=T^2-v^2+tv.
\end{gathered}
\tag{2}
\]
Define
\[
\delta=pc-v+\lambda,\qquad \ell=1-v,\qquad
Y=y/\delta,\qquad X=x+rY,\qquad k=cp+t.
\tag{3}
\]
Work on \(\delta\ell\ne0\). The rolling equation \(yc=T\delta\) eliminates \(T=cY\), and \(Ty=v(a+p)\) gives
\[
pv=cY^2.
\]
The deformed gamma relation is \(vx=h pT-A+tx\). Consequently the homogeneous coordinate \(W\) from (1) becomes
\[
W=kY-vX.
\tag{4}
\]
The short path satisfies
\[
WC=\ell B,\qquad WE=\ell C,\qquad BE=C^2,
\]
so it eliminates \(C=WE/\ell\), \(B=W^2E/\ell^2\). Here the terms involving \(y\) disappear because \(yE=yC=0\) remain equations of the full family.

The complete chart is therefore
\[
R_t=
\frac{\mathbf k[p,c,v,X,Y,E]}
{(pv-cY^2,\ cXY-p(cp+t),\ c((cp+t)Y-vX),\ pE,\ YE)}
[\delta^{-1},\ell^{-1}].
\tag{5}
\]
This is an equality with the full chart, not a subsystem. The [Macaulay2 calculation](flag-coupled-integrated-chart-calculation.m2) substitutes (2)–(4) in every one of the 46 defining equations involving the retained coordinates, includes the two inverse variables, and checks equality of ideals with (5). All remaining global variables are killed by their retained products with \(b\).

Equation (5) also retains the five-Pfaffian presentation, with the sole new entry highlighted here as \(k=cp+t\):
\[
\begin{pmatrix}
0&0&p&Y&0\\
0&0&cY&v&E\\
-p&-cY&0&0&cX\\
-Y&-v&0&0&k\\
0&-E&-cX&-k&0
\end{pmatrix}.
\tag{6}
\]
Thus the genuine global zero-character direction has a simple local mechanism: it shifts this Pfaffian entry. It differs from the separately proposed three-slot continuation of [flag-coupled-pfaffian-escape.md](flag-coupled-pfaffian-escape.md).

## Exact generic normal form

Suppose \(t\ne0,-1\), and further restrict to \(k\ne0\). Put
\[
\zeta=c/k,\qquad W=kY-vX,\qquad
L=t+\zeta^2vX^2.
\]
Then (5) is exactly isomorphic on this open set to
\[
\frac{\mathbf k[\zeta,W,E,v,X]}
{(\zeta W,\ E(W+vX))}
\left[L^{-1},(L+1-v)^{-1},(1-v)^{-1}\right].
\tag{7}
\]
The inverse formulas are
\[
c=\zeta L,\qquad
p=\frac{\zeta vX^2}{L},\qquad
Y=\frac{W+vX}{L},\qquad k=L.
\tag{8}
\]
For a direct derivation, \(cW=0\) gives \(\zeta W=0\). The second equation of (5) yields \(p=\zeta XY\), whence
\[
cp=\zeta^2X(kY)=\zeta^2X(W+vX)=\zeta^2vX^2.
\]
Thus \(k=L\). The equation \(YE=0\) is equivalent to \(E(W+vX)=0\). Conversely (8) satisfies all five equations of (5); for example the terms in \(pv-cY^2\) contain \(\zeta W\), and \(pE\) follows from the two equations in (7). The same calculation proves that the two coordinate maps are inverse. The script verifies their equality through polynomial graph ideals with the inverse variables included.

There is a moving section
\[
b=1,\qquad u=t,\qquad
a=y=A=B=C=E=c=v=x=d=p=q=T=z_i=0.
\tag{9}
\]
For \(t\ne0,-1\), it belongs to the open set used above, since \(k=t\), \(\delta=1+t\), and \(\ell=1\). Its completed local ring is
\[
\mathbf k[[\zeta,W,E,v,X]]/(\zeta W,E(W+vX)).
\tag{10}
\]
In particular the nonzero parameter fibers have the same germ along this section.

## Component and singular locus

Before localization, the ideal in (7) has the exact prime decomposition
\[
\begin{aligned}
(\zeta W,E(W+vX))={}&(\zeta,E)\cap(\zeta,W+vX)
\cap(W,E)\\
&\cap(W,v)\cap(W,X).
\end{aligned}
\tag{11}
\]
Each component is a smooth affine threefold. The indicated localization gives a nonempty open subset of each: all five contain the origin, where the three inverted functions take the nonzero values \(t,1+t,1\). Thus the generic projective fiber has a reduced open subset with five distinct branches. It is not integral and is singular along the section (9).

There is also an immediate global check of nonintegrality. The equation \(pE=0\) is retained, while the flat standard monomial basis retains \(p,E,b^np,b^nE\) for every \(n\ge0\). Hence neither factor becomes zero after restricting to \(b\ne0\), even over the generic parameter field.

The reduced singular locus of (7) consists of seven smooth surfaces. Six have ideals
\[
(W,a,b),\qquad \{a,b\}\subset\{\zeta,E,v,X\},\quad a\ne b,
\tag{12}
\]
where the symbols \(a,b\) in (12) denote a chosen pair from the displayed set, not the original homogeneous coordinates. The seventh has ideal
\[
(\zeta,E,W+vX).
\tag{13}
\]
To see completeness, the two Jacobian rows in the order \((\zeta,W,E,v,X)\) are
\[
(W,\zeta,0,0,0),\qquad(0,E,W+vX,EX,Ev).
\]
If one row is zero, the equations yield six of the surfaces in (12)–(13). If both are nonzero but dependent, they force \(W=v=X=0\), giving the remaining surface. The script verifies that the radical of the complete-intersection Jacobian ideal is exactly the intersection of the seven stated prime ideals.

The simpler local models away from the common origin are also explicit. Where \(\zeta\ne0\), eliminate \(W\), obtaining \(EvX=0\). Where \(E\ne0\), eliminate \(W=-vX\), obtaining \(\zeta vX=0\). These are unions of three coordinate hyperplanes, including their smoother open strata. Where \(v\ne0\) or \(X\ne0\), take \(Z=W+vX\) as a coordinate; the model becomes
\[
(\zeta W,EZ)=0,
\]
a product of two nodal curves with a smooth factor. In particular each of the seven singular surfaces is generically an ordinary double crossing. At the common origin all five components meet. On the component \((\zeta,E)\), the two attaching divisors \(W=0\) and \(W+vX=0\) have the same tangent plane only at that origin.

## A local opening without constant terms

The new complete intersection is locally smoothable. In fact, both correction terms can vanish at the origin:
\[
\zeta W=\varepsilon v,\qquad
E(W+vX)=\varepsilon\zeta.
\tag{14}
\]
This is a flat affine family over \(\mathbf k[\varepsilon]\). The first equation is irreducible, the second is a nonzero divisor modulo the first, and the special fiber has codimension two. Thus the total ring is a complete intersection, and \(\varepsilon\) is a nonzero divisor. After inverting \(\varepsilon\), the primitive linear polynomial in (15) shows that the total ring is a domain. The original ring embeds in this domain, hence is torsion-free over \(\mathbf k[\varepsilon]\), proving flatness.

For \(\varepsilon\ne0\), eliminate \(v=\zeta W/\varepsilon\). The remaining hypersurface is
\[
\zeta(EWX-\varepsilon^2)+\varepsilon EW=0.
\tag{15}
\]
It is integral: its two coefficients as a linear polynomial in \(\zeta\) are coprime in \(\mathbf k[E,W,X]\). It is smooth as well. At a putative singular point, the \(\zeta\) derivative gives \(EWX=\varepsilon^2\), so \(E,W,X\) are units. The \(E\) and \(W\) derivatives then force \(\zeta X+\varepsilon=0\), hence \(\zeta\ne0\), contradicting the \(X\) derivative \(\zeta EW=0\).

This is a local construction, with no assertion that its two linear corrections extend to the projective fiber. It shows why excluding constant terms in global tangent images, though useful, does not alone exclude even an unramified smoothing through linear terms. For this integrated family, failure of integral smoothing is proved by (11). For deformations of its new generic stratum, the unresolved question is the image of the full global deformation space in the local complete-intersection deformation space.

## Full local first-order image

The [complete local-module calculation](flag-coupled-local-deformation.md) now proves that every global degree-zero tangent at \(t=1\) has zero image in the germ's entire \(T^1\), including higher local terms. The exact calculation covers all 343 relevant characters. This is not an all-order nonsmoothability theorem: ramified and mixed higher-order paths remain unexcluded.
