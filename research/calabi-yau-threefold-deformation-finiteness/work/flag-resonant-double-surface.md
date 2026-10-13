# The attachment coefficient has negative divisorial degree

## Result

Let \(X\) be the apex-\(u\) scroll fiber of [flag-resonant-scroll.md](flag-resonant-scroll.md), and retain \(u=a_0,a=a_1,c=a_7,x=b_2,z_0=b_3\). Its central attachment surface is the quadric cone
\[
D=\{ac=u^2\}\subset\mathbf P^3_{u,a,c,x}.
\tag{1}
\]
This note concerns this one irreducible double surface, rather than the entire reduced boundary of the central component.

The equation \(qz_0\) induces a map from the intrinsic first-order deformation sheaf
\[
\mathcal T_X^1\longrightarrow\mathcal O_D(2).
\tag{2}
\]
Let \(\mathcal J\) be its image. Define the two ruling lines
\[
L_a=\{u=c=0\}\subset D,
\qquad
L_c=\{u=a=0\}\subset D.
\tag{3}
\]
The subscripts indicate the surviving conic coordinate. The reflexive hull of the image is exactly
\[
\mathcal J^{**}
\cong\mathcal O_D(2)(-2L_a-3L_c).
\tag{4}
\]
If \(L\) denotes a ruling class, then the hyperplane class is \(2L\), so (4) has class \(-L\). Consequently
\[
H^0(D,\mathcal J^{**})=0,
\qquad
\operatorname{im}\bigl(H^0(X,\mathcal T_X^1)
\longrightarrow H^0(D,\mathcal O_D(2))\bigr)=0.
\tag{5}
\]
This is an intrinsic sheaf-level restriction. It explains the earlier vanishing of the embedded homogeneous tangent image without relying on the global ideal-homomorphism calculation. It does not prove all-order persistence of the double surface.

## First ruling chart

On \(ax\ne0\), put
\[
w=xy-ap.
\]
There is an exact isomorphism of the full localized homogeneous ring
\[
R[(ax)^{-1}]
\cong
\frac{\mathbf k[a^{\pm1},x^{\pm1},u,p,w,z_0]}
{(uw,pz_0)}.
\tag{6}
\]
Here \(w\) has homogeneous degree two; the isomorphism respects the resulting grading. Every coordinate outside the central coordinate set and \(z_0\) vanishes. The central substitutions are
\[
\begin{aligned}
y&=(w+ap)/x,&T&=up/x,&v&=up^2/x^2,\\
q&=u^2p/x^2,&d&=aup/x^2,\\
c&=\frac{u^2}{a}\left(1-\frac{p^2}{x^2}\right),&
b&=\frac{up}{a}\left(1-\frac{p^2}{x^2}\right).
\end{aligned}
\tag{7}
\]

To derive the elimination, use the retained equations \(xT=up\), \(xv=Tp\), \(xq=uT\), \(xd=aT\), \(ac=u^2-T^2\), and \(ab=(u-v)p\). The equation \(uy=aT\) becomes \(uw=0\). The four remaining \(A\)-coordinates vanish because their products with the unit \(a\) are unchanged nonedges; every \(z_i\), \(i\ge1\), vanishes because its product with the unit \(x\) is an unchanged nonedge. The retained equation \(pz_0=0\) is the other displayed relation. Substitution satisfies every equation of the full fiber, proving that no additional relation survives.

The surface \(D\) in this chart is \(p=w=z_0=0\). Its ruling \(L_a\) has local parameter \(u\). The identity
\[
qz_0=\frac{u^2}{x^2}(pz_0)
\tag{8}
\]
holds after the elimination. In the deformation module, changes to the eliminated expression for \(q\) contribute multiples of \(z_0\), which vanish on \(D\). Therefore the image of (2) is exactly the ideal \((u^2)\) at the generic point of \(L_a\). Exactness follows because the complete intersection (6) permits an arbitrary local first-order correction of \(pz_0\).

## Second ruling chart

Put \(E=a_6\). On \(cx\ne0\), there is another exact full-ring presentation
\[
R[(cx)^{-1}]
\cong
\frac{\mathbf k[c^{\pm1},x^{\pm1},u,b,E,z_0]}
{(uE,bz_0)}.
\tag{9}
\]
The nonzero central substitutions are
\[
\begin{aligned}
p&=ub/c,&T&=u^2b/(cx),&q&=u^3b/(cx^2),\\
v&=u^3b^2/(c^2x^2),\\
a&=u^2/c-u^4b^2/(c^3x^2),\\
d&=u^4b/(c^2x^2)-u^6b^3/(c^4x^4),\\
y&=u^3b/(c^2x)-u^5b^3/(c^4x^3).
\end{aligned}
\tag{10}
\]
Besides \(E,z_0\), every exterior coordinate vanishes. For the inverse elimination use \(cp=ub\), \(xT=up\), \(xq=uT\), \(cv=bq\), \(ac=u^2-T^2\), \(cd=(u-v)q\), and \(cy=T(u-v)\). The unit \(c\) kills \(a_3,a_4,a_5\), while \(x\) again kills \(z_1,\ldots,z_{18}\). The remaining nonedges include \(uE\) and \(bz_0\). All full equations hold after (10), giving the reverse map.

Here \(D\) is \(b=E=z_0=0\), with \(u\) a local parameter for \(L_c\). The identity
\[
qz_0=\frac{u^3}{cx^2}(bz_0)
\tag{11}
\]
shows that the image of (2) is exactly \((u^3)\) at the generic point of \(L_c\).

The new calculation [flag-resonant-double-surface-calculation.py](flag-resonant-double-surface-calculation.py) evaluates all \(329\) full equations in each of (6) and (9), using exact Laurent polynomials modulo the two indicated products. Both substitutions give zero for every equation. These checks establish the new boundary charts; they do not repeat the previous scroll-flatness or tangent-image certificate.

## Divisor class and vanishing

The map (2) is intrinsic because every ambient derivation sends \(qz_0\) into \((q,z_0)\), which vanishes on \(D\). The two complete-intersection charts compute its image at the generic points of both ruling lines. Away from these lines, \(u\ne0\), and the exact chart from the scroll note is
\[
\mathbf k[u^{\pm1},a^{\pm1},x,q,z_0,z_{18}]/(qz_0,xz_{18}).
\]
Thus (2) has unit image at every other codimension-one point of \(D\). Since \(D\) is normal, this proves (4); possible additional restrictions at finitely many points do not change its reflexive hull.

The divisor identities on the quadric cone are
\[
\operatorname{div}(u)=L_a+L_c,
\qquad
\operatorname{div}(a)=2L_c,
\qquad
\operatorname{div}(c)=2L_a.
\tag{12}
\]
Ratios of these degree-one sections show \(L_a\sim L_c\), and a hyperplane section has class \(2L\). Therefore
\[
2H-2L_a-3L_c\sim -L.
\tag{13}
\]
Equivalently, its intersection with the ample hyperplane class is
\[
(2H-2L_a-3L_c)\mathbin{\cdot}H
=4-2-3=-1.
\tag{14}
\]
A nonzero global section of this rank-one reflexive sheaf would give an effective Weil divisor of that class, contradicting (14). The natural inclusion \(\mathcal J\hookrightarrow\mathcal J^{**}\) then proves (5).

## Limit of the obstruction

The new result excludes even a global section of the intrinsic first-order deformation sheaf with nonzero coefficient along \(D\); the earlier homogeneous tangent calculation only tested sections coming from global embedded deformations.

The other factors in (6) and (9) are relevant to higher order. A deformation of \(uw=0\), for example, can merge the two branches of the local double locus \(pz_0=0\). A deformation coefficient initially supported on the \(u=0\) branch can then propagate toward the branch containing \(D\). Thus (4) is not automatically a line bundle on a persisting family of copies of \(D\). Neither a ramified deformation arc nor a moving double locus is excluded by (5).

An all-order argument would need to control those coupled deformations or establish a persistent global subscheme carrying the negative divisorial class. The exact second-order calculation and the cubic probes address some of these couplings separately; the negative degree alone does not close that gap.

## Reproduction

~~~sh
uv run python research/calabi-yau-threefold-deformation-finiteness/work/flag-resonant-double-surface-calculation.py
~~~
