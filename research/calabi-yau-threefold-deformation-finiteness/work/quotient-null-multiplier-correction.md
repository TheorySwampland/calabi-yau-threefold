# A vanishing correction to the multiplier source

Date: 2026-10-14. Status: an explicit signed correction gives every actual approximate multiplier the exact limiting source. The correction tends to zero in mass and in the mass of its first derivative, and its contact with the boundary current tends to zero. It does not give a bounded-mass positive multiplier.

## Setting

Use the actual family and its accepted convergence from [the multiplier note](quotient-null-ricci-multiplier.md) and [the coercivity note](quotient-null-hessian-coercivity.md):

\[
\omega_t=\theta_D+t h+dd^c\phi_t>0,\qquad
P_0=\theta_D+dd^c\phi_0\ge0,\qquad
\delta_t=\phi_t-\phi_0.
\tag{1}
\]

The potentials are uniformly bounded, and

\[
\delta_t\longrightarrow0\quad\text{strongly in }W^{1,2}(X,h),
\tag{2}
\]
\[
I_t=\int_Xd\delta_t\wedge d^c\delta_t
\wedge h\wedge(\omega_t+P_0+t h)\longrightarrow0.
\tag{3}
\]

Set \(a=D^2H\), \(b=DH^2\), \(c=H^3\), and

\[
a_t=a+2bt+ct^2,\qquad
\rho_t=a_t\mu-h\wedge\omega_t^2,\qquad
\rho=a\mu-h\wedge P_0^2.
\tag{4}
\]

The actual smooth positive multiplier satisfies

\[
dd^c\Sigma_t=\rho_t,\qquad
\int_XP_0\wedge\Sigma_t\longrightarrow0.
\tag{5}
\]

All norms of currents below use the fixed smooth metric \(h\). For a signed order-zero current, its mass means the total variation of its coefficient measures, up to the fixed equivalent norm supplied by \(h\). Bounded-potential products and integrations by parts use the framework already fixed in the cited notes, in particular [Boucksom–Eyssidieux–Guedj–Zeriahi, Theorem 1.14](https://arxiv.org/pdf/0812.3674#page=14).

## An explicit correction

The smooth top-degree forms \(\theta_D\wedge h^2-b\mu\) and \(h^3-c\mu\) have integral zero. Solving the ordinary scalar Poisson equation for the fixed Kähler metric \(h\), choose smooth real functions \(r,s\) such that

\[
dd^c r\wedge h^2=\theta_D\wedge h^2-b\mu,\qquad
dd^c s\wedge h^2=h^3-c\mu.
\tag{6}
\]

Put

\[
T_t=h\wedge(\omega_t+P_0),\qquad
q_t=\phi_t+\phi_0+2r+t s,
\tag{7}
\]
\[
\boxed{Z_t=\delta_t T_t+tq_t h^2.}
\tag{8}
\]

The current \(T_t\) is positive and closed; both coefficient functions in (8) are bounded uniformly. Hence \(Z_t\) is a well-defined signed order-zero current.

**Proposition.** The corrected multiplier

\[
\widehat\Sigma_t=\Sigma_t+Z_t
\]

has the exact source

\[
\boxed{dd^c\widehat\Sigma_t=\rho.}
\tag{9}
\]

Moreover,

\[
\boxed{
\|Z_t\|_{\mathrm{mass}}+\|dZ_t\|_{\mathrm{mass}}
\longrightarrow0,\qquad
\int_XP_0\wedge Z_t\longrightarrow0.
}
\tag{10}
\]

The products in the last integral are explicitly bounded coefficients times bounded-potential Bedford–Taylor products.

**Proof of the source identity.** From (1),

\[
\begin{aligned}
dd^c(\delta_t T_t)
&=(\omega_t-P_0-t h)\wedge h\wedge(\omega_t+P_0)\\
&=h\wedge(\omega_t^2-P_0^2)
-t h^2\wedge(\omega_t+P_0).
\end{aligned}
\tag{11}
\]

Equations (6)–(7) give

\[
dd^c q_t\wedge h^2
=h^2\wedge(\omega_t+P_0)-(2b+ct)\mu.
\tag{12}
\]

Adding \(t\) times (12) to (11) proves

\[
dd^cZ_t
=h\wedge(\omega_t^2-P_0^2)-(2bt+ct^2)\mu
=\rho-\rho_t.
\tag{13}
\]

This proves (9).

## Mass convergence

Let \(\alpha_t\) denote either \(\omega_t\) or \(P_0\), and let \(\psi_t\) be its potential relative to the corresponding uniformly bounded smooth background \(\vartheta_t\). The functions \(\psi_t\) have uniformly bounded fixed \(W^{1,2}\) norm. This follows for \(\phi_t\) from (2), and for \(\phi_0\) from bounded quasi-plurisubharmonicity.

Integration by parts gives

\[
\begin{aligned}
0\le\int_X\delta_t^2\,\alpha_t\wedge h^2
&=\int_X\delta_t^2\,\vartheta_t\wedge h^2
-2\int_X\delta_t\,d\delta_t\wedge d^c\psi_t\wedge h^2\\
&\le C\|\delta_t\|_{L^2(h)}^2
+C\|\delta_t\|_\infty
\|d\delta_t\|_{L^2(h)}\|d\psi_t\|_{L^2(h)}.
\end{aligned}
\tag{14}
\]

The right side tends to zero by (2). Define

\[
J_t=\int_X\delta_t^2\,h^2\wedge(\omega_t+P_0)\longrightarrow0.
\tag{15}
\]

The positive measures \(h^2\wedge(\omega_t+P_0)\) have uniformly bounded cohomological masses. Cauchy–Schwarz therefore yields

\[
\|\delta_tT_t\|_{\mathrm{mass}}
\le C\int_X|\delta_t|\,h^2\wedge(\omega_t+P_0)
\le C\sqrt{J_t}\longrightarrow0.
\tag{16}
\]

Uniform boundedness of \(q_t\) gives \(\|tq_t h^2\|_{\mathrm{mass}}=O(t)\). This proves the first mass assertion in (10).

The integrations by parts in (14) use the bounded difference \(\delta_t\) and its quadratic chain rule. They can equally be obtained by bounded-potential regularization followed by the Dirichlet Cauchy–Schwarz estimate; they do not assume that the trace measures in (15) have smooth densities.

## First derivative convergence

Because \(T_t\) is closed,

\[
dZ_t=d\delta_t\wedge T_t+t\,dq_t\wedge h^2.
\tag{17}
\]

For a smooth real test one-form \(\xi\), positivity of \(T_t\) gives

\[
\left|\int_Xd\delta_t\wedge\xi\wedge T_t\right|
\le C
\left(\int_Xd\delta_t\wedge d^c\delta_t\wedge T_t\right)^{1/2}
\left(\int_X|\xi|_h^2\,h\wedge T_t\right)^{1/2}.
\tag{18}
\]

The first factor squared is at most \(I_t\), while the second is bounded by \(C\|\xi\|_{C^0}\). Thus \(d(\delta_tT_t)\) is a measure-valued current with

\[
\|d(\delta_tT_t)\|_{\mathrm{mass}}\le C\sqrt{I_t}.
\tag{19}
\]

The functions \(q_t\) have uniformly bounded fixed \(W^{1,2}\) norm. The remaining term in (17) has mass \(O(t)\). Consequently

\[
\boxed{\|dZ_t\|_{\mathrm{mass}}\le C\sqrt{I_t}+Ct\longrightarrow0.}
\tag{20}
\]

The same conclusion holds for \(d^cZ_t\). Thus the correction vanishes in the normal-current norm consisting of mass plus boundary mass.

## Contact convergence

The energy of the fixed bounded potential \(\phi_0\) against \(h\wedge\alpha_t\) is uniformly bounded:

\[
\int_Xd\phi_0\wedge d^c\phi_0\wedge h\wedge\alpha_t\le C.
\tag{21}
\]

Indeed, integrate by parts using \(dd^c\phi_0=P_0-\theta_D\), then use boundedness of \(\phi_0\), positivity, and the fixed cohomological masses.

Another integration by parts, followed by (21), gives

\[
\begin{aligned}
0\le\int_X\delta_t^2\,P_0\wedge h\wedge\alpha_t
&=\int_X\delta_t^2\,\theta_D\wedge h\wedge\alpha_t
-2\int_X\delta_t\,d\delta_t\wedge d^c\phi_0
\wedge h\wedge\alpha_t\\
&\le C J_t+C\sqrt{I_t}\longrightarrow0.
\end{aligned}
\tag{22}
\]

Both \(\alpha_t=\omega_t\) and \(\alpha_t=P_0\) are covered, since their Dirichlet terms for \(\delta_t\) occur in (3). Their positive product measures in (22) have bounded cohomological mass. Hence

\[
\int_X|\delta_t|\,P_0\wedge h\wedge(\omega_t+P_0)
\longrightarrow0.
\tag{23}
\]

The second term of \(P_0\wedge Z_t\) is \(O(t)\), by boundedness of \(q_t\). This proves the last assertion in (10).

## What the correction preserves

The corrected current need not be positive. Its failure of positivity is explicitly dominated by

\[
N_t=\delta_t^-T_t+tq_t^-h^2\ge0,\qquad
\widehat\Sigma_t\ge-N_t,\qquad
\|N_t\|_{\mathrm{mass}}\longrightarrow0.
\tag{24}
\]

Thus any bounded-mass weak limit of \(\widehat\Sigma_t\) is positive. The mass of its signed difference from \(\Sigma_t\) tends to zero, so the correction supplies no bound when the original mass diverges.

The generalized contact pairing for the exact source,

\[
\mathcal C_{\widehat\Sigma_t}(P_0)
=\langle\theta_D,\widehat\Sigma_t\rangle+\int_X\phi_0\,\rho,
\]

satisfies

\[
\mathcal C_{\widehat\Sigma_t}(P_0)
=\int_XP_0\wedge\Sigma_t+\int_XP_0\wedge Z_t
\longrightarrow0.
\tag{25}
\]

Here (13) and bounded-potential integration by parts identify the correction to the pairing with the explicit product in (10).

Equations (9), (10), and (25) remove variation of the source by a signed correction that vanishes in mass, boundary mass, and contact. A finite complementary multiplier still requires a finite-mass positive limit; none is asserted by this correction.
