# Comparison of nearby Ricci-flat metrics

Date: 2026-10-14. Status: actual finite-difference estimates for the residual Ricci-flat family. The new estimate is a uniform first-order Taylor remainder of order \(|h|^{3/2}\) in Dirichlet norm. It does not bound the acceleration source in \(L^2\) or prove asymptotic semipositivity of the harmonic variation.

## Setting

Use the notation and accepted identities of [the Ricci-flat energy note](quotient-null-ricci-energy.md) and the bounds of [the parameter note](quotient-null-ricci-parameter.md). Thus
\[
\omega_t=\theta_D+t\theta_H+dd^c\varphi_t,\qquad
Q(t)=(D+tH)^3=3at+3bt^2+ct^3,
\]
where \(a=D^2H>0\), \(b=DH^2\), \(c=H^3\), and
\[
\omega_t^3=Q(t)\mu,\qquad
\int_X\varphi_t\,d\mu=0,\qquad
v_t=t\dot\varphi_t,\qquad
\sup_t\|v_t\|_\infty\le M.
\tag{1}
\]
The probability measure \(\mu\) is fixed, and \(\mathbb E f=\int_Xf\,d\mu\). The metrics have nonnegative Ricci curvature and uniformly bounded diameter. No uniform spatial Hölder estimate for \(\varphi_t\) is assumed.

Write \(\ell=\log Q\) and use the nonpositive-spectrum operator \(\Delta_t=\Lambda_{\omega_t}dd^c\). Define its Dirichlet form by
\[
\mathcal D_t(f)=-\int_Xf\Delta_tf\,d\mu
=\frac3{Q(t)}\int_Xdf\wedge d^cf\wedge\omega_t^2.
\tag{2}
\]
This fixes the normalization of every energy estimate below. Constants are uniform for small \(t>0\) and \(0<|h|\le1/2\); both \(t\) and \(t(1+h)\) are required to lie in the parameter interval.

## Exact distortion identity

For \(s,t>0\), put \(\delta=s-t\) and \(S=\omega_t^{-1}\omega_s\). Its eigenvalues \(\lambda_i\) are positive. The fixed volume form and the intersection pairing give
\[
\det S=\frac{Q(s)}{Q(t)},\qquad
\mathbb E\operatorname{tr}S=3+\delta\ell'(t),\qquad
\mathbb E\operatorname{tr}S^{-1}=3-\delta\ell'(s).
\tag{3}
\]
Consequently
\[
\boxed{
\mathbb E\operatorname{tr}(S+S^{-1}-2I)
=\delta\bigl(\ell'(t)-\ell'(s)\bigr).
}
\tag{4}
\]
Indeed, the first trace integral is \(3\omega_s\omega_t^2/Q(t)\), and the inverse trace integral can be evaluated using \(\mu=\omega_s^3/Q(s)\).

Since
\[
\lambda+\lambda^{-1}-2
=4\sinh^2\!\left(\frac{\log\lambda}{2}\right)
\ge(\log\lambda)^2,
\]
equation (4) implies
\[
\mathbb E\sum_{i=1}^3(\log\lambda_i)^2
\le\delta\bigl(\ell'(t)-\ell'(s)\bigr),
\tag{5}
\]
and
\[
\mu\left\{\max_i|\log\lambda_i|>L\right\}
\le
\frac{\delta(\ell'(t)-\ell'(s))}{4\sinh^2(L/2)}.
\tag{6}
\]
Thus, outside a quantitatively small set, the actual metrics satisfy the two-sided comparison \(e^{-L}\omega_t\le\omega_s\le e^L\omega_t\). For \(s=rt\) with fixed \(r>0\), the right side of (4) is
\[
\frac{(r-1)^2}{r}+O(t^2).
\tag{7}
\]
For \(r=1+h\), it is uniformly \(O(h^2)\). The estimate gives no pointwise comparison on the exceptional set.

## Taylor remainder

**Proposition.** Put \(s=t(1+h)\) and
\[
R_{t,h}=\varphi_s-\varphi_t-hv_t.
\]
Then
\[
\boxed{
\mathcal D_t(R_{t,h})\le C|h|^3,
\qquad
\mathcal D_t\!\left(\frac{\varphi_{t(1+h)}-\varphi_t}{h}-v_t\right)
\le C|h|.
}
\tag{8}
\]
Moreover
\[
\sup_XR_{t,h}\le Ch^2,\qquad
\|R_{t,h}\|_{L^{3/2,\infty}(\mu)}\le Ch^2,
\qquad
\|R_{t,h}\|_\infty\le C|h|.
\tag{9}
\]

**Proof.** Differentiation of the fixed-volume Monge–Ampère equation gives
\[
\Delta_t\dot\varphi_t=\ell'(t)-\operatorname{tr}_{\omega_t}\theta_H.
\]
Subtract this identity from the equation for \(\varphi_s-\varphi_t\). All terms involving \(\theta_H\) cancel, leaving the exact equation
\[
\Delta_tR_{t,h}=\operatorname{tr}S-3-\delta\ell'(t).
\tag{10}
\]
Let
\[
\rho=Q(s)/Q(t),\qquad
q_{s,t}=\operatorname{tr}S-3\rho^{1/3}\ge0,
\]
\[
A(s,t)=\mathbb E q_{s,t}
=3+\delta\ell'(t)-3\rho^{1/3}.
\tag{11}
\]
The inequality is the pointwise arithmetic–geometric mean inequality for the positive eigenvalues of \(S\). Equations (10)–(11) give
\[
\Delta_tR_{t,h}=q_{s,t}-A(s,t),\qquad
\mathbb E R_{t,h}=0.
\tag{12}
\]
The constant and linear terms in \(h\) cancel in (11). Since \(Q(t)=t(3a+3bt+ct^2)\), its remaining derivatives in the relative parameter are uniformly bounded. Therefore
\[
0\le A(t(1+h),t)\le Ch^2.
\tag{13}
\]
More explicitly, for fixed \(r>0\), \(A(rt,t)\to r+2-3r^{1/3}\), whose expansion at \(r=1+h\) begins with \(h^2/3\).

The normalized Green estimate proved in the parameter note, applied to (12), proves the first two bounds in (9). The final bound follows directly from (1):
\[
\|\varphi_s-\varphi_t\|_\infty
\le M|\log(s/t)|\le C|h|.
\]
Finally, integration by parts in (12) gives
\[
\mathcal D_t(R_{t,h})
=-\mathbb E(R_{t,h}q_{s,t})
\le-\inf_XR_{t,h}\,A(s,t)
\le C|h|^3.
\]
This proves (8). \(\square\)

The source in (12) is the nonnegative arithmetic–geometric mean defect of two actual Ricci-flat metrics. The estimate does not replace it by an abstract function with the same moments.

## Monge–Ampère interpolation

There is also an estimate for the affine interpolation itself. For \(0\le\theta\le1\), set
\[
a_\theta=(1-\theta)t+\theta s,\qquad
\beta_\theta=(1-\theta)\omega_t+\theta\omega_s,
\]
\[
\Psi_\theta=(1-\theta)\varphi_t+\theta\varphi_s-\varphi_{a_\theta},
\qquad
F_\theta=\frac{\beta_\theta^3}{Q(a_\theta)\mu}.
\]
Thus \(\beta_\theta-\omega_{a_\theta}=dd^c\Psi_\theta\), and \(\mathbb E F_\theta=1\). Concavity of the cube root of the determinant gives
\[
F_\theta\ge m_\theta
:=\frac{\bigl((1-\theta)Q(t)^{1/3}+\theta Q(s)^{1/3}\bigr)^3}{Q(a_\theta)}.
\tag{14}
\]
In particular \(m_\theta\le1\), and
\[
\boxed{
\|F_\theta-1\|_{L^1(\mu)}\le2(1-m_\theta)
\le C\theta(1-\theta)h^2.
}
\tag{15}
\]
The last estimate is the one-variable Jensen remainder for \(Q^{1/3}\); on \([t/2,3t/2]\), its second derivative has absolute value at most \(Ct^{-2}Q(t)^{1/3}\).

The velocity bound also gives
\[
\operatorname{osc}\Psi_\theta
\le C\theta(1-\theta)|h|.
\tag{16}
\]
The exact mixed energy identity is
\[
\begin{aligned}
I_\theta
&:=\int_Xd\Psi_\theta\wedge d^c\Psi_\theta
\wedge\bigl(\beta_\theta^2+\beta_\theta\omega_{a_\theta}
+\omega_{a_\theta}^2\bigr)\\
&=-\int_X\Psi_\theta
\bigl(\beta_\theta^3-\omega_{a_\theta}^3\bigr).
\end{aligned}
\tag{17}
\]
The signed measure on the last line has total mass zero. Equations (15)–(16) therefore imply
\[
0\le\frac{I_\theta}{Q(a_\theta)}
\le\operatorname{osc}\Psi_\theta\,(1-m_\theta)
\le C\theta^2(1-\theta)^2|h|^3.
\tag{18}
\]
Positivity gives \(\beta_\theta^2\ge(1-\theta)^2\omega_t^2\) and \(\beta_\theta^2\ge\theta^2\omega_s^2\). Since the nearby volume ratios are bounded, (18) controls the same interpolation error in each endpoint metric:
\[
\mathcal D_t(\Psi_\theta)\le C\theta^2|h|^3,
\qquad
\mathcal D_s(\Psi_\theta)\le C(1-\theta)^2|h|^3.
\tag{19}
\]
Dividing the first inequality by \(\theta^2\) and letting \(\theta\downarrow0\) gives another proof of (8), because \(\Psi_\theta/\theta\to R_{t,h}\) smoothly for each fixed \(t>0\).

## Remaining limit

The comparison identities (4), (12), and (17) use the actual Ricci-flat metrics, positivity, and their common normalized volume. The scalar intersection polynomial supplies the uniform constants. These estimates do not yet exploit \(D^2=\kappa c_2\) beyond the already established residual setting.

In particular, \(\mathcal D_t(R_{t,h})=O(|h|^3)\) controls one spatial derivative of the Taylor remainder. Dividing by \(h^4\), as would be needed for a direct second-parameter-derivative estimate, gives only an \(O(|h|^{-1})\) bound. Neither an \(L^2\) bound for \(\Delta_t(t^2\ddot\varphi_t)\) nor smallness of the negative eigenvalues of \(B_t\) follows. The argument makes no uniform spatial Hölder assumption and no claim that the exceptional set in (6) is harmless for curvature-weighted integrals.
