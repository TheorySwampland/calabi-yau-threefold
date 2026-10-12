# Gluing along the shared plane

## Result

The two degree-four components in [flag-escape-merger.md](flag-escape-merger.md) cannot merge along their generic common plane in a first-order deformation of their isolated union: its smoothing line bundle is \(\mathcal O_{\mathbf P^2}(-2)\), which has no section. The exterior components change this conclusion. Along the three boundary lines of the common plane, the full fiber has ordinary triple crossings, and its smoothing sheaf restricts to \(\mathcal O_{\mathbf P^2}(1)\) away from the three coordinate points.

Both identifications follow from the exact conormal presentations and local equations below. They explain why a further merger must involve the exterior attachments. They do not prove integrability or exclude a higher-order merger of the isolated core after other changes.

## Normal bundle

Normalize the four nonzero parameters of the merger family to one. Its two distinguished components are
\[
\begin{aligned}
Y_1&\subset\mathbf P^5_{u,p,a,b,T,x},
&ab&=up,&Tx&=up,\\
Y_2&\subset\mathbf P^5_{v,a,p,d,T,y},
&dp&=va,&Ty&=va.
\end{aligned}
\]
Their common plane is \(\Pi=\mathbf P^2_{a,p,T}\). Let
\[
\Pi^\circ=\Pi\setminus\{P_a,P_p,P_T\},
\]
where the three omitted points are its coordinate points. Both components are smooth along \(\Pi^\circ\), and the plane is a Cartier divisor there.

For \(Y_1\), the normal coordinates are \(u,b,x\). Restricting the two quadratic equations to first order in these coordinates gives the conormal presentation
\[
\mathcal O_{\Pi^\circ}(-2)^2
\xrightarrow{\left(\begin{smallmatrix}-p&-p\\a&0\\0&T\end{smallmatrix}\right)}
\mathcal O_{\Pi^\circ}(-1)^3
\longrightarrow I_{\Pi/Y_1}/I_{\Pi/Y_1}^{2}
\longrightarrow0.
\tag{1}
\]
The row \((aT,pT,ap)\) annihilates the displayed matrix. Its entries have no common zero on \(\Pi^\circ\), and the matrix has rank two there. Thus it identifies the cokernel with \(\mathcal O_{\Pi^\circ}(1)\). In particular,
\[
N_{\Pi/Y_1}|_{\Pi^\circ}\cong\mathcal O_{\Pi^\circ}(-1).
\]
For \(Y_2\), use normal coordinates \(v,d,y\). The corresponding matrix has columns \((-a,p,0)\), \((-a,0,T)\), and the quotient row is \((pT,aT,ap)\). It gives the same normal bundle:
\[
N_{\Pi/Y_2}|_{\Pi^\circ}\cong\mathcal O_{\Pi^\circ}(-1).
\tag{2}
\]

The isolated union \(Y_1\cup Y_2\) is an ordinary double crossing along \(\Pi^\circ\). For a local equation \(\xi_1\xi_2=0\), changing normal coordinates multiplies its smoothing coefficient by the product of the two normal transition functions. Its smoothing sheaf is therefore, directly from this equation,
\[
N_{\Pi/Y_1}\otimes N_{\Pi/Y_2}
\cong\mathcal O_{\Pi^\circ}(-2).
\tag{3}
\]
Sections of this line bundle extend across the three omitted points, because the plane is smooth and these points have codimension two. Since \(H^0(\Pi,\mathcal O_\Pi(-2))=0\), any global first-order deformation of the isolated union has zero generic smoothing coefficient along \(\Pi\). This statement permits arbitrary accompanying first-order changes of its two components; it does not merely fix their equations.

## Triple crossing

Let \(X\) denote the entire normalized fiber, including the 190 coordinate components. The following are exact affine-cone localizations of its full coordinate ring, not just equations of the two distinguished components:
\[
\begin{array}{c|c|c}
\text{Open set}&\text{Eliminated coordinates}&\text{Localized ring}\\\hline
pT\ne0&u=ab/p,\ x=ab/T,\ d=va/p,\ y=va/T
&\mathbf k[p^{\pm1},T^{\pm1},a,b,v]/(abv)\\
aT\ne0&b=up/a,\ v=dp/a,\ x=up/T,\ y=dp/T
&\mathbf k[a^{\pm1},T^{\pm1},p,u,d]/(pud)\\
ap\ne0&b=up/a,\ d=va/p,\ u=Tx/p,\ v=Ty/a
&\mathbf k[a^{\pm1},p^{\pm1},T,x,y]/(Txy).
\end{array}
\tag{4}
\]
To verify completeness, the unchanged monomial equations kill every coordinate outside the displayed variables and the four eliminated ones. For example, on \(pT\ne0\), \(p\) kills the other link vertex and \(q\), while \(T\) kills every remaining exterior vertex except \(x,y\), whose equations are among the four modified quadrics. The residual relations \(uv,uy,vx,bd\), and every other surviving monomial relation reduce to \((abv)\). The other two charts follow by the displayed substitutions in the same full generator set. Passing to a projective chart removes one Laurent coordinate from each row.

In the first row, \(Y_1,Y_2\) are respectively the branches \(v=0\) and \(b=0\); the exterior branch is \(a=0\). In the second row they are \(d=0\) and \(u=0\), with exterior branch \(p=0\). In the third row they are \(y=0\) and \(x=0\), with exterior branch \(T=0\). Thus the exterior meets the plane along the reduced divisor
\[
D=(a=0)+(p=0)+(T=0).
\tag{5}
\]
The three charts cover \(\Pi^\circ\). At a generic point of each line in (5), the full fiber has three components rather than two.

## Smoothing sheaf

The correction from (3) to the full smoothing sheaf is determined by the local triple-crossing equation. In \(w\xi_1\xi_2=0\), a regular first-order perturbation \(w\xi_1\xi_2=\epsilon f\) induces the double-crossing coefficient \(f/w\) away from \(w=0\). It allows a simple pole along the triple locus. Applying this transition calculation to the three charts in (4) gives the exact line-bundle identification
\[
\mathcal T^1_X\otimes_{\mathcal O_X}\mathcal O_{\Pi^\circ}
\cong
N_{\Pi/Y_1}\otimes N_{\Pi/Y_2}\otimes\mathcal O_{\Pi^\circ}(D)
\cong\mathcal O_{\Pi^\circ}(1).
\tag{6}
\]
Here the left side means the first cotangent cohomology sheaf restricted to the plane. Each chart is a hypersurface, so its \(\mathcal T^1\) is the quotient by the three partial derivatives; restriction to the plane is free of rank one. This verifies that (6) is the actual restriction sheaf, not only a proposed space of allowable poles. No assertion at the three omitted points is included.

There is also an explicit relation with the ambient correction \(uv\mapsto M\). The conormal quotient rows in (1)–(2) send
\[
u\longmapsto aT\,\nu_1,\qquad
v\longmapsto pT\,\nu_2,
\]
where \(\nu_i\) is a local generator of \(\mathcal O_\Pi(1)\). Thus the intrinsic double-crossing coefficient is represented rationally by
\[
\frac{M|_\Pi}{apT^2}.
\tag{7}
\]
A section of (6) has the form \(L/(apT)\), where \(L\) is linear in \(a,p,T\). Comparing with (7) gives
\[
M|_\Pi=T L.
\tag{8}
\]
The same divisibility follows directly on the third chart: \(uv=T^2xy/(ap)\), while a regular smoothing of the full triple crossing perturbs \(Txy\), so its contribution to \(uv\) has a factor \(T\).

Finally, the remote \(q\)-syzygy in [flag-escape-merger.md](flag-escape-merger.md#a-restriction-on-the-next-merger) forces the \(T^2\) coefficient of \(M|_\Pi\) to vanish. In the line-bundle notation this is
\[
L(P_T)=0,\qquad L\in\operatorname{span}\{a,p\}.
\tag{9}
\]
It is an additional global compatibility condition at the boundary of \(\Pi^\circ\), not a consequence of the SNC line bundle alone.

The next remote condition removes the \(a\) term as well. Let \(N\) be the correction to \(dx\), and use the notation \(G=ab-up\), \(H=dp-va\), \(K=Tx-up\). The exact identity
\[
dK-T(dx)+uH+a(uv)=0
\]
gives \(TN|_\Pi=aM|_\Pi\). Thus \(M|_\Pi=T(\alpha a+\beta p)\) requires
\[
N|_\Pi=\alpha a^2+\beta ap.
\]
Take \(c=b_4\). The unchanged syzygy
\[
c(dx)-d(xc)=0
\]
restricts on the surviving coordinate line \(\mathbf P^1_{a,c}\) to \(cN=0\). Its coordinate ring is a domain, so \(N\) vanishes on that line and \(\alpha=0\). This argument permits arbitrary simultaneous corrections to the other equations. In the smoothing-sheaf description, the two remote conditions are
\[
L(P_T)=L(P_a)=0,\qquad L\in\mathbf k\,p.
\tag{10}
\]
The direct continuation in [flag-nonbinomial-direction.md](flag-nonbinomial-direction.md) supplies the compatible correction for the surviving \(Tp\) direction; the line-bundle calculation alone does not supply that lift.

There is a geometric reason this direction is only a partial merger. On the second chart of (4), its local first-order equation is
\[
pud-\epsilon\beta aTp
=p(ud-\epsilon\beta aT)=0.
\tag{11}
\]
The section \(L=\beta p\) vanishes on the attachment line \(p=0\). Equation (11) gives a smoothing direction for the factor \(ud\), while retaining the exterior factor \(p\) at this order. It is not an obstruction to subsequent higher-order or other global changes.

## Scope

The normal-bundle and smoothing-sheaf identifications are proved on \(\Pi^\circ\); the statements at the omitted points are limited to the necessary conditions (9)–(10). No independent large calculation was used. In particular, the positive degree of (6) does not by itself produce a global deformation: exterior syzygies still have to be solved, and a first-order lift still has to integrate.

The isolated core and the full fiber consequently have different continuation problems. Perturbing the two complete intersections while treating their union as a separate flat component cannot give a first-order merger along the generic common plane. A deformation using (6) necessarily involves the exterior branches in (4), which is the relevant setting for the next nonbinomial continuation.
