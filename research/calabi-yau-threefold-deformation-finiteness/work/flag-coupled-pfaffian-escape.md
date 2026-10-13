# A flat Pfaffian continuation with a remaining crossing

Date: 2026-10-14. Status: exact affine equations and flatness; no claim that their parameter directions extend to the projective fiber.

## Family

Use the gamma-unit chart and notation of [flag-coupled-endpoint-divisibility.md](flag-coupled-endpoint-divisibility.md). The five-slot skew matrix is
\[
M=\begin{pmatrix}
0&\rho&p&Y&-\beta\\
-\rho&0&cY+\kappa&v&E\\
-p&-cY-\kappa&0&\alpha&cx+\sigma\\
-Y&-v&-\alpha&0&cp\\
\beta&-E&-cx-\sigma&-cp&0
\end{pmatrix}.
\]
Its four-by-four Pfaffians, with signs chosen for later use, generate
\[
\begin{aligned}
f_1&=pv-cY^2-\kappa Y-\rho\alpha,\\
f_2&=c(xY-p^2)+\sigma Y+\alpha\beta,\\
f_3&=cvx-c^2pY-\kappa cp+\sigma v-\alpha E,\\
f_4&=pE+\beta(cY+\kappa)-\rho(cx+\sigma),\\
f_5&=YE+\beta v-\rho cp.
\end{aligned}
\tag{1}
\]
All five form a monic Groebner basis over \(\mathbf Z[\rho,\kappa,\sigma,\alpha,\beta]\). Give \((p,c,v,x,Y,E)\) weights \((2,1,2,4,1,5)\), give the parameters weight zero, and refine by lexicographic order in the displayed variable order. The initial monomials are
\[
pv,\quad cxY,\quad cvx,\quad pE,\quad YE.
\tag{2}
\]
The quotient is consequently free over the parameter ring, with basis the standard monomials of (2). The integral statement follows because the displayed equations are monic with integral coefficients: the Buchberger reductions use no coefficient denominators. The accompanying [calculation](flag-coupled-pfaffian-escape-calculation.m2) verifies the basis and Pfaffian identities.

If \(\rho\) is a unit, the fiber is the complete intersection defined by \(f_1,f_4,f_5\). Indeed,
\[
p f_5-Yf_4-\beta f_1=\rho f_2,
\qquad
(cY+\kappa)f_5-vf_4+Ef_1=\rho f_3.
\tag{3}
\]
Thus the three exact equations on this chart are
\[
YE+\beta v=\rho cp,\qquad
pE+\beta(cY+\kappa)=\rho(cx+\sigma),\qquad
pv-Y(cY+\kappa)=\rho\alpha.
\tag{4}
\]

## Residual crossing

Set \(\alpha=\beta=0\), keep \(\rho\ne0\), and write \(e=E/\rho\). On the nonempty open set \(c\ne0\), the first two equations eliminate
\[
p=Ye/c,\qquad x=(Ye^2-\sigma c)/c^2.
\]
The remaining equation is
\[
Y(ev-c^2Y-c\kappa)=0.
\tag{5}
\]
Therefore the proposed \((\rho,\kappa,\sigma)\) continuation is reducible for every constant \(\kappa,\sigma\), including when all three parameters are nonzero. One component is \(p=Y=0,\ cx=-\sigma\). The two components meet along \(Y=0,\ ev=c\kappa\); where \(e\ne0\), this is an ordinary transverse crossing. Nonzero \(\kappa\) does not remove the crossing: at its intersection the two relevant Jacobian rows become dependent.

The same issue remains for the coordinate-scaled slots needed by the prospective homogeneous formulas. Put
\[
\delta=pc-v+s,\qquad
\kappa=\kappa_0\delta,\qquad
\sigma=\sigma_0\delta^2,
\qquad s\ne0.
\]
After the same elimination,
\[
\delta=Ye-v+s,\qquad
x=(Ye^2-\sigma_0 c\delta^2)/c^2,
\]
and (5) becomes
\[
Y\bigl((e+c\kappa_0)v-(c^2+c\kappa_0e)Y-c\kappa_0s\bigr)=0.
\tag{6}
\]
The crossing meets the intended \(\delta\ne0\) chart. For example, choose \(c,e,e+c\kappa_0\ne0\), set \(Y=0\), and take
\[
v=\frac{c\kappa_0s}{e+c\kappa_0},\qquad
\delta=\frac{se}{e+c\kappa_0}\ne0.
\]
The derivative of the second factor of (6) with respect to \(v\) is nonzero there. The variant \(\sigma=\sigma_0\delta\) has the same residual equation, since \(\sigma\) occurs only in the eliminated \(x\).

## Further opening

When \(\beta=0\) and \(\rho\alpha\ne0\), equation (5) becomes
\[
Y(ev-c^2Y-c\kappa)=\rho\alpha c.
\tag{7}
\]
Thus the alpha slot opens this crossing wherever \(c\ne0\). It does not alone smooth the whole affine fiber. For constant parameters, the complete fiber with \(\rho\alpha\ne0\) is smooth precisely when \(\sigma\ne0\); \(\kappa\) is unrestricted.

For the smoothness assertion, put \(a=\rho\alpha\), \(D=p^2-xY\), and \(Q=pv-\kappa Y-a\). The equation \(pv-cY^2-\kappa Y=a\) implies that the opens \(p\ne0\) and \(Y\ne0\) cover. If \(\sigma\ne0\), their coordinate rings are respectively
\[
\mathbf k[p^{\pm1},x,Y,D^{-1}],\qquad
\mathbf k[Y^{\pm1},p,v,Q^{-1}].
\tag{8}
\]
For the first chart, the eliminated coordinates are
\[
c=\sigma Y/D,\quad e=\sigma p/D,\quad
v=(\sigma Y^3/D+\kappa Y+a)/p.
\]
Here \(D\) is a unit because \(cD=\sigma Y\), and \(D=0\) would force \(Y=0\) and then \(p=0\). For the second chart they are
\[
c=Q/Y^2,\quad x=p^2/Y-\sigma Y^2/Q,\quad e=Qp/Y^3.
\]
The same equations force \(Q\) to be a unit. These charts are smooth and integral; their intersection is nonempty, so the whole fiber is integral as well.

If \(\sigma=0\), the \(Y\)-unit chart is instead
\[
\frac{\mathbf k[Y^{\pm1},p,x,v]}{QD}.
\tag{9}
\]
Both factors define smooth components. Their intersection is smooth because \(D\) has a nonzero \(x\) derivative, while \(Q\) is independent of \(x\) and has nonzero differential on \(Q=0\), since \(a\ne0\). This crossing is nonempty for every \(\kappa\). Its intrinsic description is
\[
c=e=0,\qquad p^2=xY,\qquad pv-\kappa Y=a.
\]
The \(p\)-unit chart has equation \(cD=0\), and its crossing lies in the \(Y\)-unit chart. Thus these account for every singularity in this case.

One coordinate-dependent alpha slot is also locally effective. Keep \(\rho,\kappa,\sigma\) constant, put \(\alpha=k_0\delta\), and assume \(q=\rho k_0\), \(s\), and \(\sigma\) are nonzero. The chart localized at \(\delta\) is smooth for every \(\kappa\). Indeed, on \(cY\ne0\), eliminate \(e,x\). The remaining hypersurface in \((p,c,Y,v)\) is
\[
F=(p+q)v-c(Y^2+qp)-\kappa Y-qs=0.
\tag{10}
\]
Vanishing of its gradient forces
\[
p=-q,\quad Y=\eta q,\quad c=s/(2q),\quad v=s/2,
\quad \kappa=-\eta s,\qquad \eta\in\{1,-1\}.
\]
Every such point has \(\delta=0\). If \(c=0\), the equations give \(pe=\sigma\), \(Y=0\), and \((p+q)v=qs\); hence \(p+q\ne0\), and the \(v\) derivative of (10) gives smoothness in the appropriate elimination chart. If \(c\ne0,Y=0\), they give \(p=0,v=s\), and hence \(\delta=0\); these points are also smooth before localization because the \(v\) derivative after eliminating \(p,x\) is \(q\). This proves the assertion on the whole localized chart. The exceptional unlocalized points are ordinary double points: writing \(u=p+q\), \(w=v-qc\), \(t=Y-\eta q\), and \(d=c-s/(2q)\), equation (10) becomes
\[
uw-t\bigl((2\eta q+t)d+\tfrac{s}{2q}t\bigr)=0,
\]
whose quadratic part is nondegenerate in characteristic zero.

These are local possibilities only. The projective companion equations impose additional restrictions. In particular, the apparent quadratic alpha companions at apex \(L=\Delta\) do not suffice: the relation involving the original homogeneous coordinate \(q\) and \(C\) would require a term proportional to \(vE^2/b\). Here that homogeneous coordinate is unrelated to the scalar \(q=\rho k_0\) used in (10). Availability of a local slot must therefore be determined from the full projective deformation equations. The local flat family (1) by itself supplies neither a projective smoothing nor a resolution of that obstruction.

A separate actual global tangent has since been [integrated algebraically](flag-coupled-rational-integration.md). Its [local chart](flag-coupled-integrated-chart.md) shifts the entry \(cp\) to \(cp+t\), a different slot from the five in this note, and becomes a five-component complete intersection near a moving section.
