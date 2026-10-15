# Closed buffer for the convex pencil domain

Date: 2026-10-16. Status: an actual admissible-comparison construction, with a quantified noncompact boundary cost. It absorbs the unbounded gradient in a localized convolution using positive closed forms. Its best bound here is a square root of the uniform potential error. This is weaker than the established null-Lagrangian Jensen estimate and does not produce a first regularity patch or remove the normalized concentration defect.

## Input and statement

Use the actual pencil \(P=(U,V,C)\), the polarization \(B\) of \(q=q_K\), and a convex calibration \(F_Q\) from [the convex-domain note](quotient-null-pencil-convex-domain.md), with \(Q\) nondegenerate. Write
\[
S=U+V,\qquad R=U\wedge V,\qquad I(T)=(T,T,0).
\]
All actual mixed pencil products are their classical absolutely continuous products by [the null-Lagrangian note](quotient-null-pencil-null-lagrangian.md). In particular,
\[
U^2=V^2=UC=VC=0,\qquad S^2=2R.
\tag{1}
\]
Fix concentric coordinate balls, with enough room for convolution, and a smooth \(0\le\chi\le1\) compactly supported in the smaller ball. Constants below depend on these fixed balls and cutoffs, on \(K\), and on a compact nondegenerate range for \(Q\).

Let \(u\) be a local potential triple, \(P_\varepsilon=dd^cu_\varepsilon\), and
\[
Y_\varepsilon=(1-\chi)P+\chi P_\varepsilon.
\]
There is a positive closed absolutely continuous \((1,1)\)-form \(H_{\varepsilon,\eta}\), for every \(\eta>0\), such that
\[
X_{\varepsilon,\eta}
=P+dd^c\!\left[\chi(u_\varepsilon-u)\right]
+I(H_{\varepsilon,\eta})
\tag{2}
\]
is closed, belongs pointwise almost everywhere to the interior \(\mathcal D\) of the finite domain, and satisfies
\[
\boxed{F_Q(X_{\varepsilon,\eta})\le F_Q(Y_\varepsilon).}
\tag{3}
\]
Thus it has finite energy. The calibration may be chosen with a smaller local jet ball than in the convex-domain construction; it retains all conclusions of that construction.

Put \(a=\max_i\|u_{i,\varepsilon}-u_i\|_\infty\), using the positive basis below. On slightly enlarged fixed balls, let
\[
M_1=\int S\wedge h_0^2,\qquad M_2=\int R\wedge h_0.
\]
The buffer has the calibrated cost
\[
\boxed{\displaystyle
-2\int B\bigl(P,I(H_{\varepsilon,\eta})\bigr)\,dV_0
\le C\left[\eta(aM_2+a^2M_1)
+(a+\eta^{-1})M_1\right].}
\tag{4}
\]
In particular, when \(M_1,M_2\) are bounded and \(0<a\le1\), the choice \(\eta=a^{-1/2}\) gives an \(O(\sqrt a)\) cost. Optimizing the two terms gives, when the masses are nonzero,
\[
C\left[\sqrt{aM_1M_2}+aM_1\right].
\tag{5}
\]
The buffer itself need not be compactly supported. This is the precise cost of that failure of support; (2) is not an exact fixed-boundary competitor.

## Positive form controlling the gradient

Choose the three positive pencil currents
\[
A_1=U,\qquad A_2=V,\qquad A_3=U+V+C,
\]
with bounded continuous plurisubharmonic potentials \(u_i\). They span the source coefficient space, so the original potential triple is a fixed linear combination of these potentials. Write
\[
v_i=u_{i,\varepsilon}-u_i,\qquad |v_i|\le a,
\]
and use \(d^c=\tfrac i2(\bar\partial-\partial)\). Define
\[
T_i=dd^c(v_i^2)+2a(A_i+A_{i,\varepsilon}),
\qquad T=\sum_iT_i.
\tag{6}
\]
The weak chain rule gives
\[
T_i=2\,dv_i\wedge d^cv_i
+2(v_i+a)A_{i,\varepsilon}+2(a-v_i)A_i
\ge2\,dv_i\wedge d^cv_i.
\tag{7}
\]
These are positive closed forms with \(L^1\) coefficients. Their positive potentials are not required to have bounded gradient.

The localization identity is
\[
P+dd^c\!\left[\chi(u_\varepsilon-u)\right]
=Y_\varepsilon+E_\varepsilon.
\tag{8}
\]
Each component of \(E_\varepsilon\) is a fixed linear combination of
\[
v_i\,dd^c\chi+d\chi\wedge d^cv_i+dv_i\wedge d^c\chi.
\]
Hermitian Young's inequality and (7) give, component by component,
\[
-L_{\varepsilon,\eta}\le E_{\varepsilon,j}
\le L_{\varepsilon,\eta},\qquad
L_{\varepsilon,\eta}
=C_\chi\left[\eta T+(a+\eta^{-1})h_0\right].
\tag{9}
\]
In particular \(L_{\varepsilon,\eta}\) is positive and closed. Set \(H_{\varepsilon,\eta}=c_Q L_{\varepsilon,\eta}\), with the fixed constant \(c_Q\) chosen in the next argument.

## The buffer decreases every supporting plane

The polarized quadratic form is
\[
B(P,E)\,dV_0
=\left[-K(UE_U+VE_V)-CE_C
-\tfrac12(UE_V+VE_U)\right]\wedge h_0.
\tag{10}
\]
For every conic value \(P_A\), one has \(-S_A\le C_A\le S_A\), where \(S_A=U_A+V_A\). Consequently, if \(-L\le E_j\le L\) and \(L\ge0\),
\[
|B(P_A,E)|\,dV_0
\le(K+\tfrac32)S_A\wedge L\wedge h_0.
\tag{11}
\]
On the other hand,
\[
B(P_A,I(L))\,dV_0
=-(K+\tfrac12)S_A\wedge L\wedge h_0.
\tag{12}
\]
For a sufficiently large fixed \(c_Q\), every original conic supporting plane therefore decreases along \(E+I(c_QL)\).

The additional bounded family of jets in \(F_Q\) has the same property after its defining ball is reduced. Indeed, \(S_Q\) has rank two, and hence its wedge pairing with any positive \(L\) is bounded below by a positive multiple of \(\operatorname{tr}L\). Thus
\[
Dq(Q)\cdot I(L)\le-c_Q'\operatorname{tr}L.
\]
The nearby local jets retain this strict inequality. Their evaluation on \(E\) is at most \(C_Q\operatorname{tr}L\) by (9), and increasing the buffer constant absorbs it. Taking the supremum of these supporting planes proves (3).

The positive \(\eta^{-1}h_0\) term in (9), with a strict choice of buffer constant, also makes every degenerate-ray domain inequality strict. Since \(Y_\varepsilon\) belongs to the finite convex domain by Jensen's inequality, (2) belongs to \(\mathcal D\). No essential lower bound for the conditioning of \(P\) has been used.

## Pairing the buffer with the actual current

One must justify the new products; absolute continuity of two arbitrary positive currents would not suffice. Here the needed fact follows from the established full-pencil product identity.

For any positive pencil current \(J\), the products \(J\wedge A_i\) are classical by that identity, and \(J\wedge A_{i,\varepsilon}\) are classical because the second factor is smooth. Approximate the potentials in (6) uniformly by smooth ones. Integration by parts for a smooth potential difference \(w\) gives the weighted Dirichlet estimate
\[
\int\zeta\,J\wedge dw\wedge d^cw\wedge h_0
\le C\|w\|_\infty^2\!\int J\wedge h_0^2
+\|w\|_\infty\!\int\zeta J\wedge(A^++A^-)\wedge h_0,
\tag{13}
\]
where \(dd^cw=A^+-A^-\), and \(\zeta\) is a fixed nonnegative cutoff. The positive mixed masses on the right are uniformly bounded by their bounded-potential integration-by-parts estimates. Applying (13) to differences of two approximations proves convergence in this weighted Dirichlet norm. The limit agrees with the ordinary weak derivative almost everywhere because \(J\) has \(L^1\) coefficients.

It follows that the chain rule, paired with \(J\), is
\[
J\wedge dd^c(v_i^2)
=2v_iJ\wedge(A_{i,\varepsilon}-A_i)
+2J\wedge dv_i\wedge d^cv_i.
\tag{14}
\]
Every term is an actual \(L^1\) density. This also justifies integration by parts for the compactly supported term in (2), so
\[
\int B\!\left(P,dd^c[\chi(u_\varepsilon-u)]\right)\,dV_0=0.
\tag{15}
\]

For \(J=S\), equations (1) give
\[
S\wedge A_1=S\wedge A_2=R,
\qquad S\wedge A_3=2R.
\tag{16}
\]
Also,
\[
\int\zeta S\wedge A_{i,\varepsilon}\wedge h_0
=\int\zeta S\wedge A_i\wedge h_0
+\int v_iS\wedge dd^c\zeta\wedge h_0.
\tag{17}
\]
Using (6), integrating its squared-potential term by parts, and using (16)-(17), one obtains
\[
\int\zeta S\wedge T\wedge h_0
\le C(aM_2+a^2M_1).
\tag{18}
\]
Equations (9), (12), and (18) prove (4). The constants do not require a uniform bound for the rescaled Hölder seminorm: the dependence on that seminorm is confined to the actual number \(a\).

## The remaining scale obstruction

Integrating the supporting-plane inequality at \(P\), using (15), and then using (3) and convexity gives
\[
\int\chi q(P)
\le\int\chi F_Q(P_\varepsilon)
+C\left[\sqrt{aM_1M_2}+aM_1\right].
\tag{19}
\]
For a bounded-mass blowup sequence with excess \(e_j^2\), this buffer error is \(o(e_j^2)\) if \(a_j=o(e_j^4)\). At each fixed \(j\), one can achieve this by taking the convolution scale sufficiently small. Such a convolution can still retain the energy concentration. To obtain a smooth tangent-field comparison, the convolution scale must also be large enough relative to the concentration scale. No available estimate makes these two requirements compatible.

Moreover, the already established exterior null-Lagrangian identity directly gives
\[
\left|\int\chi\,[q(P)-q(P_\varepsilon)]\right|\le Ca
\tag{20}
\]
with the corresponding bounded local mass factors. Its normalized requirement is only \(a_j=o(e_j^2)\). Thus (19) does not improve the known Jensen control. Its additional content is an explicit closed finite-energy comparison that stays in the domain despite the unbounded cutoff gradient.

Finally, a nonzero compactly supported closed buffer cannot point inward everywhere: pairing it with each constant degenerate conic ray has integral zero by Stokes, while inwardness makes that pairing nonpositive. The degenerate rays span the coefficient space, so such a buffer must vanish. The construction above pays the boundary cost in (4); it does not evade this support obstruction or establish a first open regularity patch.
