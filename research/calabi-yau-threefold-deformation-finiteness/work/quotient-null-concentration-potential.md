# Potential estimate for the concentration remainder

Date: 2026-10-16. Status: proved local potential and calibration-boundary estimates for the actual blowup sequence, using its established elliptic decomposition and the [endpoint potential truncation](quotient-null-endpoint-truncation.md). Positive-current mass monotonicity is essential. The remainder itself is not assumed positive, and its absolute-value measure is not assumed closed. The estimate is an input to the convex comparison argument; this note does not independently assert the resulting regularity iteration.

## Input

Work in fixed nested Euclidean balls in \(\mathbf C^3\), identified with \(\mathbf R^6\). All sets on which an estimate is used have a fixed positive distance from the boundary of a larger ball on which the decomposition holds. Constants may depend on these fixed margins. Let
\[
P_j=Q_j+h_j+r_j,
\qquad r_j=dd^c\psi_j,
\qquad \psi_j=K_j*n_j,
\qquad m_j=e_j^2\longrightarrow0.
\tag{1}
\]
Here \(P_j=(U_j,V_j,C_j)\) is an actual closed pencil, \(Q_j\) lies in a fixed compact subset of the nondegenerate cone, and \(h_j\) is a smooth closed coefficient triple with
\[
\|h_j\|_{L^\infty}\le Ce_j.
\tag{2}
\]
The second-order potential parametrix has uniformly bounded kernels of order \(-2\); in particular, on the relevant fixed region,
\[
|\psi_j|\le C I_2|n_j|+Cm_j,
\qquad \|n_j\|_{L^1}\le Cm_j,
\tag{3}
\]
where
\[
I_2\mu(x)=\int\frac{d\mu(y)}{|x-y|^4}.
\]
The harmless smooth-kernel term in (3) can be omitted for a homogeneous whole-space parametrix. The source \(n_j\) is localized in a fixed larger compact region.

The elliptic decomposition and actual conic excess give
\[
\left|\{|r_j|>t\}\right|\le\frac{Cm_j}{t}
\quad(t>0),
\tag{4}
\]
and
\[
\int_{\{|P_j-Q_j|>1\}}|P_j-Q_j|\le Cm_j.
\tag{5}
\]
Equation (5) follows from the all-cone relative coercivity recorded in [the defect note](quotient-null-pencil-defect.md), uniformly for the indicated \(Q_j\).

The positive closed current
\[
S_j=U_j+V_j
\tag{6}
\]
controls the coefficient norm of \(P_j\). Its local potential is \(C^\alpha\), where \(0<\alpha\le1\). Write \(H_j\ge1\) for a bound on the rescaled Hölder seminorm, enlarged by a fixed constant. Thus, uniformly for all centers under consideration and all sufficiently small \(t\),
\[
\mu_{S_j}(B_t(x))\le CH_jt^{4+\alpha},
\qquad \mu_{S_j}=S_j\wedge h_0^2.
\tag{7}
\]
For the actual blowup radii \(\rho_j\downarrow0\), the available bounds are
\[
H_j\le C(1+\rho_j^{\alpha-2}),
\qquad m_j\le C\rho_j^{2s},
\qquad 0<s<\alpha/2.
\tag{8}
\]
The latter is the almost-everywhere excess rate from the fractional estimate in [the null-Lagrangian note](quotient-null-pencil-null-lagrangian.md). Its role below is logarithmic; a uniform rescaled Hölder bound is not required.

## Strong mass from a weak bound and the actual tail

Set
\[
L_j=1+\log(1/m_j),\qquad M_j=Cm_jL_j,
\tag{9}
\]
for sufficiently small \(m_j\). Then, on each fixed interior ball,
\[
\boxed{\|r_j\|_{L^1}\le M_j.}
\tag{10}
\]

To prove this, suppress \(j\). On \(\{|r|>2\}\), (2) gives \(|P-Q|>1\) for large \(j\), and \(|r|\le2|P-Q|\). Therefore (5) bounds this part of the integral by \(Cm\). On the remaining set, integrate (4) between levels \(m\) and \(2\), and use the finite volume bound below level \(m\):
\[
\int\min\{|r|,2\}
\le Cm+Cm\int_m^2\frac{dt}{t}
\le Cm(1+\log(1/m)).
\]
This proves (10). A weak \(L^1\) estimate alone would not justify it; the actual far-tail estimate is used at the upper end.

## Optimized small-ball mass

The measure \(|r_j|\,dV_0\) need not satisfy any monotonicity formula. Instead, the decomposition and the boundedness of \(Q_j+h_j\) give the two domination estimates
\[
|r_j|\,dV_0\le C\mu_{S_j}+C\,dV_0,
\qquad
\mu_{S_j}\le C(|r_j|+1)\,dV_0.
\tag{11}
\]
For a positive closed \((1,1)\)-current in complex dimension three, the ratio
\[
t\longmapsto\frac{\mu_S(B_t(x))}{t^4}
\]
is nondecreasing. This is the trace-mass form of Lelong monotonicity; see Demailly, *Complex Analytic and Differential Geometry*, Chapter III, (5.7)-(5.8), [page 159](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=159).

Fix a center with the required margin and choose \(0<t\le R\) smaller than that margin. Equations (10)-(11) give
\[
\mu_{S_j}(B_R(x))\le C(R^6+M_j).
\]
Applying monotonicity to \(S_j\), then using the first inequality in (11), yields
\[
\int_{B_t(x)}|r_j|
\le Ct^4\left(R^2+\frac{M_j}{R^4}\right)+Ct^6.
\tag{12}
\]
Choose
\[
R_j=M_j^{1/6},\qquad A_j=M_j^{1/3}.
\]
For large \(j\), these radii respect every fixed margin. Equation (12) becomes
\[
\boxed{\displaystyle
\int_{B_t(x)}|r_j|\le CA_jt^4
\qquad(0<t\le R_j).}
\tag{13}
\]

The Hölder estimate (7), together with (11), also gives
\[
\int_{B_t(x)}|r_j|
\le C(H_jt^{4+\alpha}+t^6)
\le CH_jt^{4+\alpha}
\qquad(0<t\le1).
\tag{14}
\]
For completeness, (7) follows directly by inserting a cutoff equal to one on \(B_t(x)\) into \(dd^cu_j\wedge h_0^2\), integrating twice by parts, and subtracting \(u_j(x)\). The potential oscillation is at most \(H_jt^\alpha\), while the cutoff Hessian and volume contribute \(t^{-2}t^6\).

## Uniformly small Newton potential

Let \(K\) be a fixed compact subset of an interior ball and put
\[
d\nu_j=\mathbf1_K|r_j|\,dV_0.
\]
Then
\[
\boxed{\displaystyle
\sup_{x\in\mathbf R^6} I_2\nu_j(x)
\le C M_j^{1/3}
\left[1+\log H_j+|\log M_j|\right].}
\tag{15}
\]
The constants depend on fixed margins around \(K\). In particular, no assertion about the residual outside these local regions is needed.

To prove (15), first consider centers in a fixed neighborhood of \(K\), where all balls used in (13)-(14) lie in the larger domain. Layer-cake integration for the kernel \(|x-y|^{-4}\) bounds the potential by a fixed outer-mass term and
\[
C\int_0^{R_j}\frac{\nu_j(B_t(x))}{t^5}\,dt
+C\int_{R_j}^{O(1)}\frac{M_j}{t^5}\,dt.
\tag{16}
\]
The second integral is at most \(CM_j/R_j^4=CA_j\). For the first, use the minimum of (13) and (14), splitting at
\[
\delta_j=(A_j/H_j)^{1/\alpha}.
\]
Since \(H_j\ge1\), \(0<\alpha\le1\), and \(M_j\) is small, one has \(\delta_j\le R_j\). Thus the first integral is at most
\[
C\left[H_j\delta_j^\alpha
+A_j\log(R_j/\delta_j)\right]
\le CA_j[1+\log H_j+|\log M_j|].
\]
For centers outside that fixed neighborhood of \(K\), the distance to \(K\) is bounded below and the potential is at most \(CM_j\). This proves the global supremum in (15) while using only local current information.

For the actual sequence, (8) implies
\[
\log H_j\le C+C\log(1/m_j).
\tag{17}
\]
Indeed \(m_j\le C\rho_j^{2s}\) gives \(\log(1/\rho_j)\le C+(2s)^{-1}\log(1/m_j)\), in the needed direction. Consequently,
\[
\boxed{\displaystyle
\beta_j:=\sup I_2\nu_j
\le C m_j^{1/3}L_j^{4/3}\longrightarrow0.}
\tag{18}
\]
The power-law upper bound for the rescaled Hölder constant is used only through (17).

## Pairing the potential with the remainder

The order \(-2\) bound (3), Fubini's theorem, and (15) give
\[
\begin{aligned}
\int_K|\psi_j|\,|r_j|
&\le C\int I_2|n_j|\,d\nu_j+Cm_jM_j\\
&=C\int I_2\nu_j\,|n_j|+Cm_jM_j\\
&\le Cm_j\beta_j+Cm_jM_j=o(m_j).
\end{aligned}
\tag{19}
\]
This uses ordinary nonnegative kernel estimates. There is no multiplication of two arbitrary absolutely continuous currents in this step.

## The full localized calibration boundary

Take the potential truncation \(\psi_{j,\lambda}\) supplied by [the endpoint truncation note](quotient-null-endpoint-truncation.md). Write
\[
\Delta\psi_j=\psi_{j,\lambda_j}-\psi_j,
\qquad
\widehat P_j=P_j+dd^c\Delta\psi_j
=Q_j+h_j+dd^c\psi_{j,\lambda_j}.
\tag{20}
\]
The input bounds needed here are
\[
\begin{gathered}
\|\Delta\psi_j\|_{L^1}
\le Cm_j(m_j/\lambda_j)^{1/3},\\
\|\psi_{j,\lambda_j}\|_{L^\infty}
\le Cm_j^{1/3}\lambda_j^{2/3},\qquad
\|D^2\psi_{j,\lambda_j}\|_{L^\infty}\le C\lambda_j.
\end{gathered}
\tag{21}
\]
Choose, for example, \(\lambda_j=m_j^{1/4}\). Then \(e_j\ll\lambda_j\ll1\) and \(m_j/\lambda_j\to0\).

For a fixed smooth compactly supported cutoff \(\chi\), the localized calibration term is
\[
\mathcal B_j
=\int\chi\,Dq(P_j)\cdot(\widehat P_j-P_j)\,dV_0.
\]
Closedness and integration by parts give
\[
\mathcal B_j
=2\int B\bigl(P_j,\Delta\psi_j\,dd^c\chi\bigr)\,dV_0.
\tag{22}
\]
Here a scalar potential triple multiplied by \(dd^c\chi\) is interpreted componentwise. Therefore, on a fixed compact set containing \(\operatorname{supp}dd^c\chi\),
\[
\begin{aligned}
|\mathcal B_j|
&\le C\int_K|\Delta\psi_j|\,(|Q_j+h_j|+|r_j|)\\
&\le Cm_j(m_j/\lambda_j)^{1/3}
+Cm_j\beta_j+Cm_jM_j
+CM_jm_j^{1/3}\lambda_j^{2/3}.
\end{aligned}
\tag{23}
\]
Dividing by \(m_j\) and using (9), (18), and (21) proves
\[
\boxed{\displaystyle
|\mathcal B_j|=o(m_j)=o(e_j^2).}
\tag{24}
\]
For the displayed choice of \(\lambda_j\), the principal bounds after division by \(m_j\) are
\[
C\left[m_j^{1/4}
+m_j^{1/3}L_j^{4/3}
+m_j^{1/2}L_j\right],
\]
which tend to zero. In particular, the constant \(Q_j\) contribution is controlled by the precise \(L^1\) truncation estimate in (21). The cruder bound \(\|\psi_{j,\lambda_j}\|_\infty\le C\lambda_j\) together with bad-set measure alone would give only an \(O(m_j)\) bound for that contribution.

To justify (22) without an unproved product identification, observe first that the potential \(\psi_j\) has a local continuous representative: its \(dd^c\) is the actual Hölder-potential pencil minus smooth closed forms, so the difference from those potentials is pluriharmonic. Products of \(P_j\) with the actual pencil are the established classical Bedford–Taylor products. Products with \(\widehat P_j\) are also classical: its potential is \(C^{1,1}\) plus a smooth function, and its bounded Hessian can be mollified with a uniform coefficient bound. Almost-everywhere coefficient convergence and \(P_j\in L^1\) give dominated convergence of the products, while uniform potential convergence gives their distributional Bedford–Taylor limit. Thus
\[
P_j\wedge dd^c\Delta\psi_j=dd^c(\Delta\psi_jP_j)
\]
has precisely the classical density used in the left side of (22). Testing this equality against \(\chi\) proves (22). This argument does not assume a general theorem equating products of arbitrary absolutely continuous currents.

The estimate (24) supplies the complete boundary control required by the convex comparison. It depends on actual positivity, the actual conic far tail, and the actual fractional excess rate; omitting any of these would leave one of the estimates above unjustified.
