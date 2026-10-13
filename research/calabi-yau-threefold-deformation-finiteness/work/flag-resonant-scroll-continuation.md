# Further global continuations of the scroll fiber

## Result

The full tangent calculation in [flag-resonant-scroll-hull.md](flag-resonant-scroll-hull.md) produces actual global continuations, beyond the previous contraction of the long exterior path.

One direction integrates through seventeen new equations. It merges a degree-seventeen exterior component and a projective three-space into a normal degree-eighteen scroll cone. On \(ay\ne0\), the new full fiber has an exact five-cycle chart. Its existing four-cycle chart on \(ua\ne0\) remains unchanged.

A separate triple of tangent characters integrates over a three-parameter polynomial ring, with forty-two changed equations and one required mixed companion. This family changes both central rolling equations and the exterior scroll relations. At its fiber with all three parameters equal one, the complete first-order images at both remaining four-cycle attachment equations still vanish. Neither family gives an integral projective fiber.

## An exact exterior bend

Fix the apex-\(u\) scroll fiber at parameter one. Keep \(z_i=b_{i+3}\), \(d=b_{22}\), and \(y=a_2\). Over \(\mathbf k[\rho]\), replace exactly
\[
dz_i=\rho\, y z_{i+1}
\qquad(1\le i\le17),
\tag{1}
\]
and retain every other equation. These seventeen old products were unchanged nonedges before this continuation.

The correction character is \(\alpha=\deg p-\deg z_0\). Add a sufficiently large positive multiple of the \(z_0\)-degree functional to the old scroll monomial weights. This changes no old leading-term comparison, because the old equations are homogeneous for that grading. It makes every new right-hand monomial in (1) strictly smaller than its left-hand monomial. One explicit choice, used in the script, adds \(10{,}000\) times that functional.

The incremental certificate [flag-resonant-scroll-bend-calculation.py](flag-resonant-scroll-bend-calculation.py) checks exactly the \(646\) shared pairs whose old syzygy contains one of the changed equations, including old reductions that encounter such an equation internally. Every remainder vanishes over \(\mathbf Z[\rho]\). A pair outside this set retains its old reduction, and coprime pairs satisfy the product criterion.

Thus the complete projective family is flat with the same squarefree initial ideal. It remains reduced, Cohen–Macaulay, pure of dimension three, and of degree \(198\). This is an exact polynomial family, not only a lift modulo a power of \(\rho\).

On \(ua\ne0\), the identity \(y=Ta/u\) and the retained products \(Tz_j=0\) kill every right-hand side of (1). The exact four-cycle chart from the earlier scroll note is therefore unchanged.

## Five-cycle chart and merger

On \(ay\ne0\), set
\[
\xi=x-\frac{ap}{y}.
\]
The central equations eliminate
\[
\begin{aligned}
T&=pd/y,&v&=pd/a,&u&=apd/y^2,&q&=pd^2/y^2,\\
b&=\frac{p^2d(a^2-y^2)}{a^2y^2},&
c&=\frac{p^2d^2(a^2-y^2)}{ay^4},&
x&=\xi+ap/y.
\end{aligned}
\tag{2}
\]
Their sole remaining relation is \(d\xi=0\). The four other \(A\)-coordinates vanish because their products with the unit \(a\) are unchanged nonedges.

When \(\rho\ne0\), equation (1) gives
\[
z_i=\left(\frac d{\rho y}\right)^{i-1}z_1
\qquad(1\le i\le18).
\tag{3}
\]
All rational-normal-curve relations among \(z_1,\ldots,z_{18}\) become identities. The retained path and exterior equations reduce exactly to
\[
d\xi=pz_0=pz_1=\xi z_1=dz_0=0.
\]
Consequently the full localized homogeneous ring is
\[
\frac{\mathbf k[a^{\pm1},y^{\pm1},p,\xi,z_0,z_1,d]}
{(d\xi,pz_0,pz_1,\xi z_1,dz_0)}.
\tag{4}
\]
This is a product with the cone over the five-cycle in the order
\[
p-\xi-z_0-z_1-d-p.
\]

For exactness, substitution of (2)–(3) satisfies every full equation. Conversely, the retained products \(pz_i=0\), \(xz_i=0\) for \(i\ge1\), and \(dz_0=0\) give the five displayed relations. For example, \(z_0z_j=u z_{j-1}\) vanishes on both sides: its left side is killed by \(dz_0\), and its right side by \(pz_1\). No further relation survives the elimination.

The projective merger is also explicit. Set every coordinate outside
\[
a,y,d,z_1,\ldots,z_{18}
\]
to zero. For \(\rho\ne0\), the remaining ideal is the rational normal scroll ideal from
\[
\begin{pmatrix}
\rho y&z_1&z_2&\cdots&z_{17}\\
d&z_2&z_3&\cdots&z_{18}
\end{pmatrix},
\tag{5}
\]
with the free coordinate \(a\). Thus it is the projective cone over \(S(1,17)\), with vertex at the \(a\)-point. It is normal and irreducible of dimension three, hence is an actual component of the full pure fiber. Its Hilbert series is
\[
\frac{1+17z}{(1-z)^4},
\qquad \deg=18.
\tag{6}
\]

At \(\rho=0\), this subfamily is the reduced union of the degree-seventeen component
\[
\operatorname{Proj}\bigl(\mathbf k[a,y]\otimes
\mathbf k[\text{rational normal curve of degree }17]\bigr)
\]
on \(d=0\), and the projective three-space with coordinates \(a,y,d,z_{18}\). Their degrees add to eighteen. This supplies an actual merger away from the original \(ua\)-chart, rather than only a different presentation of its four components.

## Coupling three tangent characters

Return to the scroll fiber before (1). Introduce independent parameters \(r,s,\tau\). Change the central equations to
\[
\begin{aligned}
aq&=ud+r z_{18}d,\\
ac&=u^2-T^2+r u z_{18},\\
uy&=Ta-r y z_{18}+s pT,\\
Ty&=va+s vp,\\
yq&=Td+s vT,\\
yc&=T(u-v)+s bT,
\end{aligned}
\tag{7}
\]
and change four exterior products to
\[
u a_j=-r a_jz_{18}
\qquad(3\le j\le6).
\tag{8}
\]
For \(1\le i\le16\), replace the old balanced scroll relation involving \(z_i z_{18}\) by
\[
z_i z_{18}
=z_{\lfloor(i+18)/2\rfloor}z_{\lceil(i+18)/2\rceil}
+\tau\,y z_{i+1}.
\tag{9}
\]
Finally the mixed companion is
\[
z_0z_j=u z_{j-1}+r\tau\,y z_j
\qquad(2\le j\le17).
\tag{10}
\]
In particular, the equation for \(z_0z_{18}\) remains \(z_0z_{18}=u z_{17}\). Retain every other equation of the scroll fiber.

There are forty-two changed equations in total. Their three linear correction characters are
\[
\deg z_{18}-\deg u,\qquad
\deg p-\deg a,\qquad
\deg u+\deg a-\deg z_0-\deg z_{18}.
\tag{11}
\]
Each has one-dimensional tangent space. The mixed term (10) is required when the first and third characters interact; it is not optional. No higher parameter term is needed.

The new certificate [flag-resonant-scroll-coupling-calculation.py](flag-resonant-scroll-coupling-calculation.py) verifies the full family over \(\mathbf Z[r,s,\tau]\). It adds the residual degree functional
\[
(100000,100000,0,0,0,0,300000,0,0)
\]
to the old weight in the coordinate order of the hull note. This preserves all old comparisons and makes the new tails smaller. It checks the \(1{,}319\) affected shared pairs, including old reductions that pass through a changed equation. Every remainder vanishes. Thus (7)–(10) give another global reduced, Cohen–Macaulay flat family of degree \(198\), with the same sphere initial ideal.

The family couples actual equations of the full threefold. It does not arise merely by modifying the local four-cycle ring. On \(T\ne0\), the path variables vanish, so the new rolling equation changes \(y\) to \(T(a+sp)/u\); the integral central open remains smooth. Globally, (8) changes how the exterior meets the locus formerly cut out by \(u=0\).

## Attachment at the coupled fiber

At \(r=s=\tau=1\), both product equations
\[
qz_0=0,\qquad xz_{18}=0
\tag{12}
\]
remain in the ideal. The full ideal is saturated, and all four degree-one classes remain nonzero, so this fiber is reducible.

The complete degree-zero first-order image at either equation in (12) is still zero, modulo its two factors. The calculation [flag-resonant-scroll-coupling-boundary-calculation.py](flag-resonant-scroll-coupling-boundary-calculation.py) allows every quadratic companion on this new fiber. There are \(117\) relevant characters for each target, with largest system size \(1{,}938\); the quotient target dimensions are \(225\) and \(221\), respectively. All projected kernel vectors vanish.

Here quotient reduction is performed by linear algebra on the actual ideal \((q,z_0)_2\) or \((x,z_{18})_2\). Some new normal forms are sums of monomials, so discarding every monomial appearing in those sums would be incorrect. The script retains their linear relations and projects to an actual quotient basis.

This confirms that the tested cubic-character continuation does not immediately expose a first-order opening at its endpoint. It does not exclude a later higher-order escape from that endpoint.

## Bilateral path experiment

There is also a global family that contracts the remaining \(A\)-path. Put
\[
A=a_3,\quad B=a_4,\quad C=a_5,\quad E=a_6,
\]
and use the coupled apices
\[
L_B=u+\lambda A,\qquad L_A=b+\mu z_0.
\]
Replace the apex \(u\) in the \(B\)-scroll by \(L_B\), and impose the \(A\)-scroll equations
\[
AC=L_A B,\qquad AE=L_A C,\qquad BE=C^2.
\tag{13}
\]
The two scroll leading systems involve disjoint path variables. Their mixed pairs satisfy the product criterion, while a shared pair with an old outside nonedge kills the interior path factor in its tail. The same monic argument therefore gives a flat family. The apices involve only variables with height zero in the respective path orders, so the leading monomials remain the old nonedges.

On the full chart \(b=1\), every \(B\)-path coordinate vanishes, so \(L_A=1\). Equations (13) eliminate \(C=AE\) and \(B=A^2E\). With \(z=pT-y\), the resulting exact chart is
\[
\frac{\mathbf k[p,c,v,T,x,z,A,E]}
{(T^2-pcv,Tx-p^2c,vx-Tp,cz-Tv,Tz-pv^2,
pA,pE,TA,TE,cA,zE)}.
\tag{14}
\]
This reduces the four surviving exterior coordinates of the earlier \(b\)-chart to two. On \(ua\ne0\), the retained equation \(uA=0\) forces \(A=0\), so \(L_B=u\) and the existing four-cycle remains unchanged.

The new-fiber calculation [flag-resonant-bilateral-calculation.py](flag-resonant-bilateral-calculation.py) gives zero complete images at \(qz_0\), \(xz_{18}\), and \(Ta_3\) for \(\lambda=\mu=1\), and at \(qz_0\) for \((\lambda,\mu)=(1,-1)\). These tests use all companions and the same actual quotient-basis reduction described above. The bilateral family changes the exterior configuration, but the tested couplings do not open a central attachment to first order.

## Reproduction and limit

The exact new-family checks and the coupled-fiber images are reproduced by

~~~sh
uv run python research/calabi-yau-threefold-deformation-finiteness/work/flag-resonant-scroll-bend-calculation.py
uv run python research/calabi-yau-threefold-deformation-finiteness/work/flag-resonant-scroll-coupling-calculation.py
uv run python research/calabi-yau-threefold-deformation-finiteness/work/flag-resonant-scroll-coupling-boundary-calculation.py
uv run python research/calabi-yau-threefold-deformation-finiteness/work/flag-resonant-scroll-coupling-boundary-calculation.py --opposite
~~~

The two new Gröbner checks took approximately \(0.3\) and \(0.4\) seconds. They add only affected pairs to the established scroll certificate. The additional tangent calculations concern changed fibers.

These families give further exact global mergers and a compatible nonlinear interaction among tangent directions. Together with the complete second-order delay in the hull note, they narrow the next step: an integral smoothing must escape the remaining product equations beyond the tested orders or pass through a different deformation stratum. No all-order obstruction or smooth projective Calabi–Yau realization is established here.
