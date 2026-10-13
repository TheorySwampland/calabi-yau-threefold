# Action control and parameter changes for the multiplier

Date: 2026-10-14. Status: a new action estimate for the actual positive multiplier, together with exact laws for changing its representative, scale, and parameter. The estimate controls the fourth power of its renormalized mass in logarithmic time. It does not establish a bounded-mass subsequence or a finite complementary multiplier.

## Setting

Use the notation and accepted conclusions of [quotient-null-ricci-multiplier.md](quotient-null-ricci-multiplier.md):
\[
\omega_t=\theta_D+t h+dd^c\phi_t,
\qquad \omega_t^3=Q(t)\mu,
\qquad \int_X\phi_t\,d\mu=0,
\]
\[
v_t=t\dot\phi_t,\qquad
\varepsilon_t=-\min_Xv_t,\qquad
\Sigma_t=(\dot\phi_t-\min_X\dot\phi_t)\omega_t^2\ge0.
\tag{1}
\]
Here \(h\in H\) is Kähler, \(a_t=(D+tH)^2H=Q'(t)/3\), and
\[
\mathcal D_t=-\int_Xv_t\Delta_tv_t\,d\mu,
\qquad
\mathcal A_t=\frac{Q(t)}{3t^2}\mathcal D_t.
\]
The exact mass and source formulas are
\[
M_t:=\int_Xh\wedge\Sigma_t
=\mathcal A_t+\frac{a_t}{t}\varepsilon_t,
\qquad
dd^c\Sigma_t=a_t\mu-h\wedge\omega_t^2.
\tag{2}
\]
The accepted positive action theorem gives
\[
\int_0^{t_0}\mathcal D_t\,\frac{dt}{t}<\infty,
\qquad
\int_0^{t_0}\mathcal A_t\,dt<\infty,
\tag{3}
\]
and the multiplier note proves \(\mathcal D_t\to0\) and \(\int_XP_0\wedge\Sigma_t\to0\) for the whole family.

## A sharper estimate for the negative minimum

**Proposition.** For all sufficiently small \(t>0\),
\[
\boxed{\varepsilon_t\le C\mathcal D_t^{1/4}.}
\tag{4}
\]

**Proof.** Let \(L_t=-\Delta_t\) on mean-zero functions in \(L^2(\mu)\), and let \(P_{t,\tau}=e^{-\tau L_t}\). The normalized heat-kernel bound and uniform spectral gap established in [the parameter note](quotient-null-ricci-parameter.md#a-normalized-poisson-estimate-through-collapse) imply
\[
\int_{2\tau}^{\infty}(p_{t,s}(x,x)-1)\,ds
\le C\tau^{-2},\qquad 0<\tau\le1.
\tag{5}
\]
Indeed, the six-dimensional small-time bound is \(p_{t,s}(x,x)\le Cs^{-3}\), while the mean-zero kernel decays exponentially for large \(s\), with uniform constants. Integrating these two bounds proves (5).

For a smooth mean-zero function \(v\), the spectral expansion and Cauchy–Schwarz give
\[
\begin{aligned}
|P_{t,\tau}v(x)|^2
&\le\langle L_tv,v\rangle_{L^2(\mu)}
\sum_{j\ge1}\frac{e^{-2\tau\lambda_{t,j}}}{\lambda_{t,j}}
|e_{t,j}(x)|^2\\
&=\langle L_tv,v\rangle_{L^2(\mu)}
\int_{2\tau}^{\infty}(p_{t,s}(x,x)-1)\,ds.
\end{aligned}
\tag{6}
\]
Thus
\[
\|P_{t,\tau}v_t\|_\infty
\le C\tau^{-1}\sqrt{\mathcal D_t}.
\tag{7}
\]
The first-variation equation gives
\[
\Delta_tv_t=tQ'(t)/Q(t)-t\operatorname{tr}_{\omega_t}h\le C.
\]
Positivity of the heat operator therefore yields
\[
v_t=P_{t,\tau}v_t-\int_0^\tau P_{t,s}\Delta_tv_t\,ds
\ge- C\tau^{-1}\sqrt{\mathcal D_t}-C\tau.
\]
Take \(\tau=\mathcal D_t^{1/4}\) when \(0<\mathcal D_t\le1\). If \(\mathcal D_t=0\), mean-zero normalization gives \(v_t=0\). This proves (4). \(\square\)

## The integrated mass estimate

Since \(Q(t)/t\) and \(a_t\) are bounded above and below by positive constants, (2) and (4) imply
\[
\boxed{tM_t\le C\mathcal D_t^{1/4},\qquad
\int_0^T(tM_t)^4\,\frac{dt}{t}
\le C\int_0^T\mathcal D_t\,\frac{dt}{t}
\longrightarrow0.}
\tag{8}
\]
The first inequality is stated near zero, where \(\mathcal D_t\le1\). There is also the useful unnormalized form
\[
M_t\le\mathcal A_t+C t^{-3/4}\mathcal A_t^{1/4}.
\tag{9}
\]
Consequently, for \(0<s<T\le t_0\), after reducing \(t_0\) if necessary,
\[
\boxed{\displaystyle
\int_s^T M_t\,dt
\le B(s,T)+C\bigl(\log(T/s)\bigr)^{3/4}B(s,T)^{1/4},
\qquad
B(s,T)=\int_s^T\mathcal A_t\,dt.}
\tag{10}
\]
This is Hölder's inequality applied to (9). The logarithmic factor prevents taking \(s=0\) in (10). Neither (8) nor (10) proves \(\int_0^T M_t\,dt<\infty\), and neither gives a bounded-mass subsequence.

## A change of Kähler representative

Let \(h'=h+dd^cf>0\), normalizing \(\int_Xf\,d\mu=0\). The Ricci-flat metrics in \(D+tH\) are unchanged, and their normalized potentials relative to the new representative are
\[
\phi'_t=\phi_t-tf.
\]
Put \(y_t=\dot\phi_t\), \(m_t=\min_Xy_t\), \(m'_t=\min_X(y_t-f)\), and \(b_t=m_t-m'_t\). Then
\[
\boxed{\Sigma'_t-\Sigma_t=(b_t-f)\omega_t^2,
\qquad \min_Xf\le b_t\le\max_Xf.}
\tag{11}
\]
In particular,
\[
-\operatorname{osc}(f)\omega_t^2
\le\Sigma'_t-\Sigma_t
\le\operatorname{osc}(f)\omega_t^2.
\tag{12}
\]
Its mass against the fixed form \(h\) changes by \(O(1)\). The natural masses \(M'_t=\int_Xh'\wedge\Sigma'_t\) also satisfy
\[
|M'_t-M_t|=O(1).
\tag{13}
\]
Indeed, use (12) for the \(h\)-pairing and
\[
\int_Xdd^cf\wedge\Sigma'_t
=\int_X f\,(a_t\mu-h'\wedge\omega_t^2),
\]
whose absolute value is uniformly bounded. The complementarity masses change by only \(O(t)\), since
\[
\left|\int_XP_0\wedge(\Sigma'_t-\Sigma_t)\right|
\le\operatorname{osc}(f)\,D(D+tH)^2
=\operatorname{osc}(f)\,(2D^2H\,t+DH^2\,t^2).
\tag{14}
\]
Thus changing the representative within \(H\) cannot turn mass divergence into bounded mass.

## Scaling and reparameterization

Display the dependence by writing \(\Sigma^{D,h}_t\) and \(M^{D,h}_t=\int_Xh\wedge\Sigma^{D,h}_t\). Ricci-flat uniqueness and homogeneity give the exact laws
\[
\begin{array}{c|c|c}
\text{change}&\text{multiplier}&\text{natural mass}\\\hline
h\mapsto c h
&\Sigma^{D,ch}_t=c\Sigma^{D,h}_{ct}
&M^{D,ch}_t=c^2M^{D,h}_{ct}\\
D\mapsto\lambda D
&\Sigma^{\lambda D,h}_t=\lambda^2\Sigma^{D,h}_{t/\lambda}
&M^{\lambda D,h}_t=\lambda^2M^{D,h}_{t/\lambda}
\end{array}
\qquad c,\lambda>0.
\tag{15}
\]
For example, the potentials in the second row are \(\lambda\phi_{t/\lambda}\), whose parameter derivatives are \(\dot\phi_{t/\lambda}\). These fixed rescalings preserve the existence or failure of a bounded-mass subsequence.

If \(t=t(s)\) is increasing and differentiable with \(t'(s)>0\), the multiplier formed from \(\partial_s\phi_{t(s)}\) is
\[
\widehat\Sigma_s=t'(s)\Sigma_{t(s)},
\qquad
dd^c\widehat\Sigma_s=t'(s)
\bigl(a_{t(s)}\mu-h\wedge\omega_{t(s)}^2\bigr).
\tag{16}
\]
Dividing by \(t'(s)\) to retain the original source returns exactly \(\Sigma_{t(s)}\). A slower parameter alone therefore does not supply a finite multiplier for that source.

## Positive parameter averaging

Let \(\nu_j\) be probability measures supported in \((0,T_j]\), with \(T_j\downarrow0\), and suppose the positive-current averages are defined. Their masses satisfy
\[
\overline\Sigma_j=\int\Sigma_t\,d\nu_j(t)\ge0,
\qquad
\int_Xh\wedge\overline\Sigma_j
=\int M_t\,d\nu_j(t)
\ge\inf_{0<t\le T_j}M_t.
\tag{17}
\]
If these average masses stay bounded, one can already choose \(t_j\le T_j\) with \(M_{t_j}\) bounded. In particular, if \(M_t\to\infty\), every such positive average has diverging mass. Ordinary positive probability averaging does not weaken the bounded-mass subsequence hypothesis in the multiplier note.

The actual new estimate is (8), with its interval form (10). A finite complementary multiplier still requires control beyond this logarithmic-time integrability, or a positive renormalization that preserves the nonzero limiting source and removes the closed second-Chern divergence.
