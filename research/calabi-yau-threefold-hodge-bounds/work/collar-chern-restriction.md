# Chern restriction on a boundary collar

## Status

This note gives a complete derivation, pending independent review, of a new topological restriction in the accepted smooth boundary-collar setting. It uses the curvature estimates established in [Collar adiabatic curvature](collar-adiabatic-curvature.md) as input. Those estimates are not re-audited here.

For every compact regular level \(H\) inside the active collar, the conclusion is

\[
\begin{aligned}
i_H^*c_2(X)&=0\quad\text{in }H^4(H,\mathbb R),\\
p_1(TH)&=0\quad\text{in }H^4(H,\mathbb R).
\end{aligned}
\tag{1}
\]

The same statements hold in rational cohomology. Integral torsion is not excluded. The proof uses neither convergence of the bundle metrics nor convergence of connections in a common gauge. It does not establish the existence of a smooth boundary representative, a bound on the Lorentz radical, or extension of the collar foliation.

## Setting and accepted input

Let \(X\) be the smooth projective Calabi–Yau threefold in the endpoint setting, and fix a Kähler form \(\omega\). Let \(\beta\) be the accepted smooth closed semipositive representative of a boundary class, with

\[
\beta^2=0,
\qquad
c_2(X)\cdot[\beta]=0.
\tag{2}
\]

Assume that \(\beta\) is localized in a regular collar \(N\subset X\). Thus \(h:N\to I\subset\mathbb R\) is a proper pluriharmonic submersion, \(\theta=2\partial h\) is nowhere zero, and

\[
\beta=\sqrt{-1}\,\chi(h)\theta\wedge\overline\theta
\quad\text{on }N,
\tag{3}
\]

where \(\chi\geq0\) is smooth and has compact support in \(I\). The form extends by zero outside \(N\). Choose an interval \(J\Subset I\) whose closure lies in \(\{\chi>0\}\), and put \(U=h^{-1}(J)\). Its compact levels are smooth closed oriented real five-manifolds. A component can be treated separately throughout.

For \(0<t\leq1\), set \(\omega_t=\beta+t\omega\). The accepted construction supplies Hermitian–Yang–Mills Chern connections \(D_t\) on \(E=\Omega_X^1\), with curvature \(F_t\), such that

\[
F_t^{0,2}=0,
\qquad
\operatorname{tr}F_t=0,
\qquad
\Lambda_{\omega_t}F_t=0.
\tag{4}
\]

Write \(h_t\) for the Hermitian bundle metric used by \(D_t\). It is not assumed comparable with a fixed bundle metric.

On the active collar, choose a local \(\omega\)-unitary coframe \(\zeta^1,\zeta^2,\zeta^3\) with \(\zeta^1=\theta/|\theta|_\omega\). The leaf tangent bundle is \(\ker\theta\), and indices \(a,b\in\{2,3\}\) refer to its complex directions. Define

\[
P_t=\sum_{a,b=2}^3\left\|(F_t)_{a\bar b}\right\|_{h_t}^2,
\qquad
M_t=\sum_{a=2}^3\left\|(F_t)_{1\bar a}\right\|_{h_t}^2.
\tag{5}
\]

The quantities are independent of the unitary choice of leaf frame. Unitarity of \(D_t\) controls the other mixed coefficients by those in \(M_t\). The estimates needed from the preceding note are, for every compact slab \(K\Subset U\),

\[
\int_K P_t\,dV_\omega\leq C_Kt,
\qquad
\int_K M_t\,dV_\omega\leq C_K.
\tag{6}
\]

They follow there from the global energy \(\int_X|F_t|_{h_t,\omega_t}^2dV_{\omega_t}=8\pi^2t\,c_2(X)\cdot[\omega]\) and the weights of the curvature components under \(\omega_t\). In particular, (6) gives no vanishing estimate for the mixed curvature and no boundedness estimate for the purely transverse coefficient.

## Curvature after wedging with the level differential

**Lemma.** On each compact slab \(K\Subset U\), the scalar five-form \(dh\wedge\operatorname{tr}(F_t\wedge F_t)\) satisfies

\[
\left\|dh\wedge\operatorname{tr}(F_t\wedge F_t)\right\|_{L^1(K,\omega)}
\leq C_K\bigl(t+t^{1/2}\bigr).
\tag{7}
\]

**Proof.** Work first in the adapted coframe above, and write \(\eta=\operatorname{Im}\zeta^1\). Since \(h\) is real, \(dh=\operatorname{Re}\theta\) is a positive smooth multiple of \(\operatorname{Re}\zeta^1\). Modulo differential forms having \(dh\) as a factor, the curvature has the form

\[
F_t\equiv F_t^{\mathrm{leaf}}+\eta\wedge B_t
\pmod{dh},
\tag{8}
\]

where \(F_t^{\mathrm{leaf}}\) has two leaf covectors and \(B_t\) has one leaf covector. The purely transverse term is a multiple of \(\zeta^1\wedge\overline{\zeta^1}\), so it is killed by wedging with \(dh\). Every surviving mixed term contains the same one-form \(\eta\). Consequently \( (\eta\wedge B_t)\wedge(\eta\wedge B_t)=0\), also for matrix-valued \(B_t\).

Cyclicity of the trace for two-forms now gives

\[
\begin{aligned}
dh\wedge\operatorname{tr}(F_t\wedge F_t)
={}&dh\wedge\operatorname{tr}\bigl(F_t^{\mathrm{leaf}}\wedge F_t^{\mathrm{leaf}}\bigr)\\
&+2dh\wedge\operatorname{tr}\bigl(F_t^{\mathrm{leaf}}\wedge\eta\wedge B_t\bigr).
\end{aligned}
\tag{9}
\]

Use the Hilbert–Schmidt norm for the actual metric \(h_t\). The matrix inequality \(|\operatorname{tr}(AB)|\leq\|A\|_{h_t}\|B\|_{h_t}\) has a constant independent of \(h_t\). The fixed background metric and adapted frame therefore give

\[
\left|dh\wedge\operatorname{tr}(F_t\wedge F_t)\right|_\omega
\leq C_K\left(P_t+\sqrt{P_tM_t}\right).
\tag{10}
\]

A finite frame cover makes \(C_K\) uniform. Integrating (10), applying Cauchy–Schwarz to its second term, and using (6) proves (7). No estimate for \((F_t)_{1\bar1}\) enters the argument. \(\square\)

## Restriction theorem

**Theorem.** For every \(s\in J\), with inclusion \(i_s:H_s=h^{-1}(s)\hookrightarrow X\),

\[
i_s^*c_2(X)=0\quad\text{in }H^4(H_s,\mathbb R).
\tag{11}
\]

Moreover, \(c_2(X)|_U=0\) in \(H^4(U,\mathbb R)\).

**Proof.** Properness and regularity give a smooth product trivialization \(U\simeq H_s\times J\). Orient the levels consistently with \(dh\) and the orientation of \(X\). Let \(\gamma_s\) be any closed real one-form on \(H_s\). Pulling it back through the product projection gives a closed one-form \(\gamma\) on \(U\) extending \(\gamma_s\).

Choose \(\rho\in C_c^\infty(J)\) with \(\int_J\rho(u)\,du=1\). The form \(\rho(h)dh\) has compact support in \(U\). With the trace convention in (4), the Chern–Weil representative is

\[
c_t=\frac{1}{8\pi^2}\operatorname{tr}(F_t\wedge F_t),
\qquad
[c_t]=c_2(E)=c_2(X).
\tag{12}
\]

The scalar form \(c_t\wedge\gamma\) is closed on \(U\), so Stokes' theorem on the compact region between any two levels makes its fiber integral independent of the level. The represented characteristic class also makes this integral independent of \(t\). Thus

\[
\begin{aligned}
I_t
&:=\int_U\rho(h)\,dh\wedge c_t\wedge\gamma\\
&=\int_{H_s}i_s^*c_t\wedge\gamma_s\\
&=\left\langle i_s^*c_2(X)\smile[\gamma_s],[H_s]\right\rangle.
\end{aligned}
\tag{13}
\]

The support of \(\rho(h)\) lies in a compact slab \(K\Subset U\), on which \(\gamma\) and \(\rho(h)\) are bounded in the fixed background metric. The lemma gives

\[
|I_t|\leq C_{\rho,\gamma,K}\bigl(t+t^{1/2}\bigr)\longrightarrow0.
\tag{14}
\]

The last expression in (13) is fixed, hence it vanishes. Since \([\gamma_s]\) ranges over all of \(H^1(H_s,\mathbb R)\), Poincaré duality between \(H^4\) and \(H^1\) on the closed oriented five-manifold \(H_s\) proves (11). The product trivialization identifies \(H^4(U,\mathbb R)\) with \(H^4(H_s,\mathbb R)\), proving the assertion on \(U\). For a disconnected level, the same argument tests one component at a time. \(\square\)

Here \(\rho(h)dh\) is the compactly supported Thom form in the interval direction. Its primitive on \(J\) has different limiting constants at the two ends, so it is not exact with compact support. Consequently (13) is a genuine restriction pairing; its vanishing does not follow merely from the ordinary exactness of \(dh\). The argument also avoids inferring any curvature estimate on one prescribed level from a volume integral.

## Pontryagin consequence

The normal real line of \(H_s\subset X\) is trivial, since \(dh\) never vanishes. Thus

\[
TX_{\mathbb R}|_{H_s}\simeq TH_s\oplus\mathbb R.
\tag{15}
\]

For a complex bundle with formal Chern roots \(x_j\), its first Pontryagin class is \(\sum_jx_j^2=c_1^2-2c_2\). Since \(c_1(X)=0\), stability of Pontryagin classes and (11) yield

\[
p_1(TH_s)
=i_s^*p_1(TX_{\mathbb R})
=-2i_s^*c_2(X)
=0
\quad\text{in }H^4(H_s,\mathbb R).
\tag{16}
\]

These are rational characteristic classes because they originate from integral classes on the compact manifold \(H_s\). Vanishing over \(\mathbb R\) therefore also implies vanishing over \(\mathbb Q\), but need not imply vanishing over \(\mathbb Z\).

## Localization of a de Rham representative

Let \(K=h^{-1}([a,b])\Subset U\) be any prescribed smaller closed subcollar. Choose a global smooth closed four-form \(\kappa\) representing \(c_2(X)\). The restriction theorem supplies a smooth three-form \(a_U\) on \(U\) with \(da_U=\kappa|_U\). Choose \(\psi\in C_c^\infty(U)\) equal to one near \(K\), and extend \(\psi a_U\) by zero to \(X\). Then

\[
\kappa'=\kappa-d(\psi a_U)
\tag{17}
\]

is a global smooth closed representative of \(c_2(X)\) that vanishes on a neighborhood of \(K\). This is a statement about a de Rham representative. No positivity or algebraic-cycle representation is asserted for \(\kappa'\).

## Remaining gap

The new obstruction tests the restriction of the entire degree-four class against every one-dimensional cohomology class of a collar level. Its mechanism is that wedging with \(dh\) removes the uncontrolled transverse curvature, while the surviving mixed terms cannot wedge with one another.

The mixed curvature may still have a nonzero limit, and the purely transverse curvature may diverge. The bundle metrics may degenerate without uniform comparison, and no control of transverse derivatives or compatible gauges has been obtained. Consequently the theorem does not produce a flat connection, extend the foliation or its conormal bundle across \(X\setminus U\), or force a compact leaf. A contradiction with the endpoint geometry would require an independent reason that one of these collar levels has nonzero rational \(c_2(X)\) restriction or nonzero rational \(p_1\), or a further mechanism converting the topological vanishing into global geometry. That step remains open.
