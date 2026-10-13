# A projective endpoint obstruction to the beta slot

Date: 2026-10-14. Status: an exact first-order obstruction uniform over the indicated endpoint strata. It is not an unrestricted all-order obstruction to smoothing.

## Result

Write \(A=a_3,\ B=a_4,\ C=a_5,\ E=a_6,\ y=a_2\). Suppose a projective fiber with quadratic ideal contains the short-path relations
\[
AC=LB,\qquad AE=LC,\qquad BE=C^2,
\qquad yB=yC=yE=pE=0,
\tag{1}
\]
where \(L\) is a linear form that is a unit at \(P_b\) on \(b=1\).

For the coupled scroll fiber, the endpoint test surface is
\[
S_0=\operatorname{Proj}
\mathbf k[A,b,v,d]/(bd+v^2),
\tag{2}
\]
with every coordinate not listed equal to zero. Every degree-zero first-order deformation of the full projective fiber satisfies
\[
\phi(yE)|_{S_0}=0,\qquad
\phi(yB)|_{S_0}=0,
\tag{3}
\]
provided \(A=0\) and \(L=0\) have no common divisorial component on \(S_0\).

The choices \(L=b\) and \(L=\Delta=u-v+s b\), with \(s\ne0\), satisfy this condition. Thus moving the scroll apex from \(b\) to \(\Delta\) does not allow a local Kustin–Miller beta slot whose coefficient is a unit at \(P_b\).

The proof permits arbitrary quadratic companions on every equation, including the path equations in (1). It is not a calculation confined to an unmodified path.

## Divisibility argument

Let \(\phi:I\to R\) be a homogeneous map of degree zero representing a first-order embedded deformation, where \(R\) is the homogeneous ring of the fiber. There is the exact polynomial syzygy
\[
L^2(yB)-A^2(yE)+yL(AC-LB)+yA(AE-LC)=0.
\tag{4}
\]
Applying \(\phi\) and restricting to \(S_0\), where \(y=0\), gives
\[
L^2\phi(yB)|_{S_0}=A^2\phi(yE)|_{S_0}.
\tag{5}
\]
Terms involving the companions of \(AC-LB\) and \(AE-LC\) disappear because they are multiplied by \(y\).

The surface \(S_0\) is a normal integral projective quadric. The divisor \(A=0\) is Cartier, and \(L\) does not vanish identically along any of its irreducible components. At the generic point of every component of \(A=0\), equation (5) therefore forces \(\phi(yB)\) to vanish to at least the order of \(A^2\). Both \(\phi(yB)\) and \(A^2\) are sections of \(\mathcal O_{S_0}(2)\). Their quotient consequently has no divisorial poles. Normality makes it a global regular function, hence a scalar:
\[
\phi(yB)|_{S_0}=\lambda A^2.
\]
Equation (5), and integrality, then give
\[
\phi(yE)|_{S_0}=\lambda L^2.
\tag{6}
\]

The scalar is zero. The retained equations \(pE=yE=0\) have the syzygy
\[
y(pE)-p(yE)=0.
\tag{7}
\]
At \(P_b\), the linear classes of \(p\) and \(y\) in the cotangent space are independent. Apply \(\phi\) to (7) and reduce modulo the square of the local maximal ideal:
\[
y\,\phi(pE)(P_b)-p\,\phi(yE)(P_b)=0.
\]
Independence implies \(\phi(yE)(P_b)=0\). Since \(L(P_b)\ne0\), (6) forces \(\lambda=0\), proving (3).

The tangent-space independence can also be seen from the exact coupled chart in [flag-coupled-toric-chart.md](flag-coupled-toric-chart.md): \(y=\delta Y\), where \(\delta(P_b)=s\ne0\), and no defining equation has a linear term in \(p,Y\). Contracting the short path eliminates \(B,C\), and the gamma merger described below eliminates \(A\); neither elimination introduces a linear relation between \(p,Y\).

This is also a direct obstruction to the relevant local beta slot. On \(b=1\), write \(\delta=pc-v+s\) and \(Y=y/\delta\). A local Kustin–Miller beta perturbation prescribes
\[
\phi(YE)=-\beta_0 v,\qquad
\phi(yE)=-\delta\beta_0v.
\]
If \(\beta_0\) is a unit at \(P_b\), its restriction is nonzero in the local domain of \(S_0\), contradicting (3). The argument is unaffected by local changes of equation generators or by arbitrary companions whose restrictions vanish on the test surface.

## Why deforming only the endpoint quadric is insufficient

The same proof applies to
\[
S_\eta=\operatorname{Proj}
\mathbf k[A,b,v,d]/(bd+v^2-\eta A^2)
\tag{8}
\]
whenever the indicated test surface and path syzygy remain present. These are normal integral projective quadrics, and \(A=0\) still defines the same hyperplane class.

On \(b=1\), the new expression \(d=\eta A^2-v^2\) makes the quadratic section \(vd\) equal to \(\eta A^2v-v^3\). This does not supply an independent section equal to \(A^2v\). The global divisibility argument explains the limitation without a jet enumeration: a quadratic section divisible by \(A^2\) must be a scalar multiple of \(A^2\). Thus changing this single quadric, while retaining the endpoint and path geometry, cannot repair the beta-unit direction.

## The gamma endpoint merger

Consider the compatible gamma equations
\[
vx=pT-gbA,\qquad xd=aT+gAv,
\qquad g\ne0.
\tag{9}
\]
On the coupled \(b=1,\delta\ne0\) chart, set \(g=1\) by rescaling \(A\). The local Kustin–Miller equation eliminates
\[
A=cpY-vx.
\]
After eliminating the short path, the full local ring is
\[
\frac{\mathbf k[p,c,v,x,Y,E]}
{(pv-cY^2,\ c(xY-p^2),\ c(cpY-vx),\ pE,\ YE)}
[\delta^{-1}].
\tag{10}
\]
It is a codimension-three Gorenstein ring. A new direct resolution computation gives ranks \(1,5,5,1\), but the following Pfaffian presentation also explains the format without relying on the computation.

Keep the alpha and beta slots in the local Kustin–Miller family. The five equations after eliminating \(A\) are the four-by-four Pfaffians, up to signs, of
\[
\begin{pmatrix}
0&0&p&Y&-\beta\\
0&0&cY&v&E\\
-p&-cY&0&\alpha&cx\\
-Y&-v&-\alpha&0&cp\\
\beta&-E&-cx&-cp&0
\end{pmatrix}.
\tag{11}
\]
Explicitly they are
\[
\begin{gathered}
pv-cY^2,\quad pE+c\beta Y,\quad YE+\beta v,\\
c(xY-p^2)+\alpha\beta,\quad
c(cpY-vx)+\alpha E.
\end{gathered}
\tag{12}
\]
For \(\alpha\beta\ne0\), these give the smooth integral affine local fibers already described in [flag-coupled-local-smoothing.md](flag-coupled-local-smoothing.md).

The gamma merger changes the endpoint test surface, but leaves a projective replacement:
\[
S_g\subset\mathbf P^4_{A,b,v,d,x},\qquad
bd+v^2=gbA+vx=xd-gAv=0.
\tag{13}
\]
Every coordinate not listed is zero. These are the minors of
\[
\begin{pmatrix}b&v&x\\v&-d&-gA\end{pmatrix}.
\]
Thus \(S_g\) is the normal cubic scroll \(S(1,2)\). One parametrization in scroll coordinates is
\[
b=r^2q,\quad v=rsq,\quad d=-s^2q,\quad
x=rt,\quad A=-st/g.
\]
Here the \(s\) in the parametrization is a base coordinate, unrelated to the fixed coupling parameter.

The divisor \(A=0\) has two components, but neither is a component of \(b=0\) or \(\Delta=0\) when the fixed coupling parameter is nonzero. Indeed, \(A\) vanishes on \(s=0\) or \(t=0\), whereas on this surface
\[
\Delta=-v+s_{\mathrm{cpl}}b=rq(s_{\mathrm{cpl}}r-s).
\]
The divisibility proof uses multiplicities and does not require the hyperplane section \(A=0\) to be irreducible. It therefore applies to \(S_g\) as well: whenever (9) defines the full gamma fiber and the path relations remain, every global quadratic tangent still has zero restriction at \(yE\) on \(S_g\). The gamma merger supplies a simpler local Pfaffian format, but this specific projective beta obstruction survives it.

## Slot section at the Delta apex

For a general unit apex \(\ell=L/b\), the path gives
\[
C=AE/\ell,\qquad B=A^2E/\ell^2.
\]
Consequently the local slots force
\[
cC=-\frac{\alpha}{\ell}E^2,\quad
cB=-\frac{\alpha}{\ell}CE,\quad
yC=-\frac{\delta\beta}{\ell}Av,\quad
yB=-\frac{\delta\beta}{\ell^2}A^2v.
\tag{14}
\]
At \(L=\Delta\), take \(\alpha=\eta_\alpha\delta,\ \beta=\eta_\beta\delta,\ \gamma=\eta_\gamma\). The six visible corrections become homogeneous quadratics:
\[
\begin{aligned}
cA&=-\eta_\alpha\Delta E,&
yE&=-\eta_\beta\Delta(d+s_{\mathrm{cpl}}v),\\
vx-pT&=-\eta_\gamma bA,&
pA&=\eta_\alpha\eta_\beta\Delta y,\\
pE&=-\eta_\beta\Delta T,&
Tx-up&=-\eta_\alpha\eta_\beta\eta_\gamma\Delta^2.
\end{aligned}
\tag{15}
\]
The first three inner companions are also quadratic:
\[
cC=-\eta_\alpha E^2,\qquad
cB=-\eta_\alpha CE,\qquad
yC=-\eta_\beta A(d+s_{\mathrm{cpl}}v).
\]
The last one would require
\[
yB=-\eta_\beta\,\frac{A^2v}{b}.
\tag{16}
\]
This is precisely the failure detected intrinsically by (3). Choosing \(\gamma=\eta_\gamma/\delta\) is unnecessary for the product term: \(\Delta^2\) in (15) already has the correct degree, whereas that choice introduces a denominator into the visible \(vx\) equation.

The conclusion is confined to these projective endpoint configurations. A higher-order deformation can change the geometry required for the argument, and no claim is made that every possible later stratum retains the test surface, its polarization, or the path relations.

The later [closed global continuation](flag-coupled-rational-integration.md) changes several central and endpoint relations together. Its [explicit local complete intersection](flag-coupled-integrated-chart.md) provides a new stratum whose global smoothing image must be studied separately from the endpoint configurations covered here.
