# Closed integration of the global zero-character direction

Date: 2026-10-14. Status: an exact flat projective family integrating the previously constructed 44-term tangent. Its general fiber is not integral. The new local complete-intersection stratum is smoothable affinely, but its projective smoothing remains unresolved.

## Closed family

The third-order lift in [flag-coupled-global-stratum.md](flag-coupled-global-stratum.md) extends to an algebraic family over
\[
\operatorname{Spec}\mathbf Z[t,(1+t)^{-1}].
\]
Set
\[
\lambda=1+t,\qquad h=\lambda^{-1},\qquad r=t/\lambda.
\]
Use the coordinates and full quadratic ideal of that note at \(g=1\). Replace precisely the following 21 equations by the displayed closed formulas, retaining every other equation:
\[
\begin{aligned}
ac&=u^2+(1-2h)T^2-tub+trbv-r^2v^2,\\
pc&=ub-tb^2+rbv,\\
ab&=(u-hv)p,\\
aq&=ud-tT^2+rvd+tv^2-t^2bv,\\
cd&=(u-hv)q,\\
bd&=T^2-v^2+tbv,\\
uv&=T^2+tbv-rv^2,\\
uy&=(a+p)T+(tb-rv)y,\\
vx&=hpT-bA+tbx,\\
yc&=(u-hv+b)T,\\
AC&=(b-v)B+tCx,\\
AE&=(b-v)C+tEx,\\
AT&=tup-rv(p+a),\\
Aq&=tuT-r(d+v)T,\\
Ap&=tpx-rpy,\\
Ac&=tcx-r(u+b-hv)T,\\
aA&=tax-ray,\\
uB&=(tb-rv)B,\\
uC&=(tb-rv)C,\\
uE&=(tb-rv)E,\\
uA&=tux-th^2pT+r(b-v)A-raT-trbx.
\end{aligned}
\tag{1}
\]
At \(t=0\) these are exactly the preceding gamma-unit fiber. Their Taylor expansions recover the 44-term first-order vector and the previously obtained second- and third-order companions. For example,
\[
pc=ub-tb^2+\frac{t}{1+t}bv,
\qquad
uv=T^2+tbv-\frac{t}{1+t}v^2.
\tag{2}
\]
The higher coefficients in these two equations are geometric series. The remaining coefficients require only denominators \(1+t\) and \((1+t)^2\). Formula (1) is a closed algebraic integration, rather than another finite-order prolongation.

## Exact flatness

There is one positive weight order in which every old quadratic head exceeds every term in its new tail. In the order
\[
(a_0,\ldots,a_7,b_0,\ldots,b_{22},p,q,T)
\]
the weights are
\[
\begin{gathered}
(4,9,10,11,1,1,2,1;\\
3,1,10,21,137,121,106,92,79,67,56,46,37,29,22,16,11,7,4,2,1,1,8;\\
5,4,3).
\end{gathered}
\tag{3}
\]
The [exact calculation](flag-coupled-rational-integration-calculation.py) reduces all \(6821\) S-pairs with intersecting heads to zero over \(\mathbf Q(t)\). Every displayed equation is monic, and every tail coefficient belongs to \(\mathbf Z[t,(1+t)^{-1}]\). Thus the same reductions take place over this smaller integral coefficient ring, with no additional coefficient inversion. The coefficient ring embeds in \(\mathbf Q(t)\), so zero there is the required integral identity. Pairs with coprime heads satisfy the product criterion.

Consequently the unchanged standard monomials form a free basis over \(\mathbf Z[t,(1+t)^{-1}]\). The family is flat, with the original Hilbert function in each degree. In particular its relative Proj is a flat projective family. This certificate proves the full equations, including the exterior coordinates, and not only the localized Pfaffian chart.

## Coordinate mechanism

Some apparent changes of the central equations can be removed by a homogeneous linear coordinate transformation:
\[
U=u-tb+rv,\qquad a'=a-tp,\qquad D=d-tv,
\qquad W=A-tx+ry.
\tag{4}
\]
It is invertible over the same coefficient ring. The central equations become
\[
\begin{gathered}
a'c=U^2-T^2,\qquad pc=bU,\qquad a'b=(U-v)p,\\
a'q=UD,\qquad pq=T^2,\qquad pD=a'v,\\
cD=(U-v)q,\qquad bq=cv,\qquad bD=T^2-v^2,
\qquad Uv=T^2.
\end{gathered}
\tag{5}
\]
These recover the previous central toric relations. The short path becomes
\[
WC=(b-v)B,\qquad WE=(b-v)C,\qquad BE=C^2,
\]
and its exterior equations include
\[
cW=pW=a'W=UW=0,\qquad UB=UC=UE=0.
\tag{6}
\]
The long scroll has apex \(U\), since \(b\) and \(v\) annihilate all its path coordinates. The rolling equations have the same form with parameter \(\lambda\):
\[
Ty=(a'+\lambda p)v,\quad
 yq=(D+\lambda v)T,\quad
 yc=(U-v+\lambda b)T,\quad
 Uy=(a'+\lambda p)T.
\tag{7}
\]
The attachments involving \(x\) retain the genuine new deformation. Locally, its simplest description is a shift of one Pfaffian entry, as follows.

## General fiber

The complete elimination and singularity calculation are in [flag-coupled-integrated-chart.md](flag-coupled-integrated-chart.md). On the indicated open subset of \(b=1\), put
\[
\delta=pc-v+1+t,\qquad Y=y/\delta,\qquad X=x+rY.
\]
The six-variable local Pfaffian presentation is the previous one with its entry \(cp\) replaced by \(cp+t\):
\[
\frac{\mathbf k[p,c,v,X,Y,E]}
{(pv-cY^2,\ cXY-p(cp+t),\ c((cp+t)Y-vX),\ pE,\ YE)}
[\delta^{-1},(1-v)^{-1}].
\tag{8}
\]
For \(t\ne0,-1\), the moving section \(b=1,u=t\), with every other coordinate zero, lies in the open set \(cp+t\ne0\). There is an exact change of coordinates there to
\[
\frac{\mathbf k[\zeta,W,E,v,X]}
{(\zeta W,E(W+vX))}
\left[L^{-1},(L+1-v)^{-1},(1-v)^{-1}\right],
\qquad L=t+\zeta^2vX^2.
\tag{9}
\]
Its five minimal primes are
\[
(\zeta,E),\quad(\zeta,W+vX),\quad(W,E),\quad(W,v),\quad(W,X).
\tag{10}
\]
All five are smooth three-dimensional components meeting the moving section. Hence the general projective fiber of (1) is singular and nonintegral. The new integration reduces the local Pfaffian format to a complete intersection, but does not itself yield a Calabi–Yau smoothing.

## Global tangent at the new stratum

A fresh calculation at \(t=1\), allowing all global quadratic companions, tests the two constant terms of the local complete intersection. Since
\[
cW=f_{cA}+\tfrac12f_{cy},
\tag{11}
\]
where \(f_g=g-\operatorname{tail}_g\), the first constant term is tested by
\[
\bigl(\phi(f_{cA})+\tfrac12\phi(f_{cy})\bigr)(P_1).
\]
The second is tested by \(\phi(f_{yE})(P_1)\), up to a nonzero unit. The residual character coordinates remain \((u,E,z_0,z_{18},p)\). Only the two displayed characters can contribute to these evaluations, because only \(u,b\) are nonzero at \(P_1\), and both have character \(u\).

| Local constant | Character | Quadratic unknown | Hom dimension | Derivation rank | \(T^1\) dimension | Image |
|---|---|---:|---:|---:|---:|---|
| First equation | \(0\) | 776 | 75 | 71 | 4 | Zero |
| Second equation | \(2u-E-p\) | 283 | 12 | 12 | 0 | Zero |

These are full homogeneous solution spaces at the new fiber. They do not prescribe the remaining companions. They show that neither constant opening of this local complete intersection is supplied by a first-order global quadratic deformation at \(t=1\).

The limitation of this result is concrete: the local complete intersection has the smooth integral affine deformation
\[
\zeta W=\varepsilon v,\qquad E(W+vX)=\varepsilon\zeta,
\tag{12}
\]
whose corrections have zero constant term. Its flatness and smoothness are proved in the local chart note. Therefore vanishing of the constant images is not a nonsmoothability theorem.

One can also test the first linear correction in this particular local smoothing without a further homogeneous solve. At \(t=1\), all four chosen global zero-character \(T^1\) representatives satisfy
\[
\phi(f_{cA})+\tfrac12\phi(f_{cy})=0
\tag{13}
\]
as a quadratic polynomial. Ambient derivations of \(cW\) vanish along the curve \(c=W=E=X=0\). In projective coordinates that curve has
\[
b=1,\qquad u=1-\tfrac12v,\qquad d=v-v^2,
\]
with all other coordinates zero. Thus the coefficient of \(v\) in the local first equation is also zero for every global tangent of its required character. The particular local path (12) consequently does not begin with an available global tangent. Its second linear term has a different character, \(3u-E-2p\); it has not been tested, since the first term already fails.

This excludes only these specified constant and linear openings. Other local smoothing directions, mixed-character higher-order combinations, and later global strata remain open. The completed task here is the exact algebraic integration of the actual 44-term direction and the determination of its remaining local geometry.

To reproduce the new computations from this directory:

```sh
uv run --with sympy python flag-coupled-rational-integration-calculation.py
uv run --with sympy python flag-coupled-rational-integration-calculation.py --tangent
```

The first command certifies the closed family. The second computes the two constant images at the new \(t=1\) fiber. Neither command repeats the earlier finite-order lifting searches.
