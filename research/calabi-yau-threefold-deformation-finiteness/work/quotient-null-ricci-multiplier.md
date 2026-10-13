# Positive multipliers for the Ricci-flat boundary limit

Date: 2026-10-14. Status: proved estimates for the actual Ricci-flat family. The moving Dirichlet energy tends to zero at every parameter. Positive approximate multipliers have vanishing complementarity. A bounded-mass subsequence gives a generalized multiplier for the boundary maximizer; an unbounded-mass subsequence gives a positive closed current on the \(c_2\) ray after normalization.

## Setting

Use the actual family and its unique boundary limit from [the action note](quotient-null-ricci-action.md) and [the coercivity note](quotient-null-hessian-coercivity.md):

\[
\omega_t=\theta_D+t h+dd^c\phi_t>0,
\qquad
\omega_t^3=Q(t)\mu,
\qquad
\int_X\phi_t\,d\mu=0,
\]
\[
P_0=\theta_D+dd^c\phi_0\ge0,
\qquad
\int_X\phi_0\,d\mu=0.
\tag{1}
\]

Here \(h\) is a fixed Kähler form with class \(H\), \(\mu\) is the fixed Calabi–Yau probability measure, and all potentials in (1) are uniformly bounded. Put

\[
a=D^2H>0,\qquad b=DH^2,\qquad c=H^3,
\]
\[
Q(t)=3at+3bt^2+ct^3,
\qquad
a_t=(D+tH)^2H=a+2bt+ct^2=\frac{Q'(t)}3.
\tag{2}
\]

The accepted conclusions needed below are

\[
v_t=t\dot\phi_t,\qquad
\varepsilon_t=-\min_Xv_t=\|v_t^-\|_\infty\longrightarrow0,
\tag{3}
\]

and, on writing

\[
Q_t^0=P_0+t h,\qquad
\delta_t=\phi_t-\phi_0,
\]

the energy convergence

\[
I_t:=\int_Xd\delta_t\wedge d^c\delta_t
\wedge h\wedge(\omega_t+Q_t^0)\longrightarrow0.
\tag{4}
\]

Let

\[
\mathcal E_t^0(\delta)
=\frac13\int_X\delta\,h\wedge
\bigl((Q_t^0+dd^c\delta)^2
+(Q_t^0+dd^c\delta)\wedge Q_t^0+(Q_t^0)^2\bigr).
\]

The cocycle identity for the mixed Hessian energy and the convergence of the boundary functional give

\[
e_t:=\mathcal E_t^0(\delta_t)\longrightarrow0.
\tag{5}
\]

Indeed, \(\delta_t\) has zero \(\mu\)-mean, so \(e_t\) is the difference of the two \(J_t\)-values at \(\phi_t\) and \(\phi_0\), expressed using their common background. Both values converge to the boundary maximum. No sign for \(e_t\) is assumed.

All bounded-potential integrations by parts below use [Boucksom–Eyssidieux–Guedj–Zeriahi, Theorem 1.14, p.14](https://arxiv.org/pdf/0812.3674#page=14), with empty exceptional set.

## An actual positive multiplier

Define the smooth positive \((2,2)\)-form

\[
\boxed{
\Sigma_t=\frac{v_t+\varepsilon_t}{t}\,\omega_t^2
=\bigl(\dot\phi_t-\min_X\dot\phi_t\bigr)\omega_t^2.
}
\tag{6}
\]

Differentiating the volume equation in (1) gives

\[
3(h+dd^c\dot\phi_t)\wedge\omega_t^2=Q'(t)\mu.
\]

Since \(\omega_t^2\) is closed, (6) therefore satisfies

\[
\boxed{
dd^c\Sigma_t=a_t\mu-h\wedge\omega_t^2.
}
\tag{7}
\]

Its complementarity with the moving metric is explicit:

\[
\boxed{
\int_X\omega_t\wedge\Sigma_t
=\frac{Q(t)}t\,\varepsilon_t\longrightarrow0.
}
\tag{8}
\]

The sign in (7) is the multiplier sign for maximizing the boundary functional. Its first variation is \(h\wedge P_0^2-a\mu\), so the multiplier has the opposite \(dd^c\).

Write

\[
\mathcal D_t(v_t)=-\int_Xv_t\Delta_tv_t\,d\mu,
\qquad
\Delta_t=\Lambda_{\omega_t}dd^c,
\]
\[
\mathcal A_t=\int_Xd\dot\phi_t\wedge d^c\dot\phi_t\wedge\omega_t^2
=\frac{Q(t)}{3t^2}\mathcal D_t(v_t).
\tag{9}
\]

Integration by parts in the differentiated volume equation, using \(\int_X\dot\phi_t\,d\mu=0\), also gives

\[
\mathcal A_t=\int_X\dot\phi_t\,h\wedge\omega_t^2.
\]

Consequently the \(h\)-mass of the multiplier is

\[
\boxed{
M_t:=\int_Xh\wedge\Sigma_t
=\mathcal A_t+\frac{a_t}{t}\varepsilon_t
=\frac{Q(t)}{3t^2}\mathcal D_t(v_t)
+\frac{a_t}{t}\varepsilon_t.
}
\tag{10}
\]

In particular, \(\mathcal A_t\le M_t\).

## Dirichlet decay at every parameter

The fixed current \(P_0\) is positive and \(\Sigma_t\) is smooth positive, so

\[
K_t:=\int_XP_0\wedge\Sigma_t\ge0.
\]

Using \(P_0=\omega_t-t h-dd^c\delta_t\), equations (7)–(10), and \(\int_X\delta_t\,d\mu=0\), one obtains

\[
\begin{aligned}
K_t
&=\frac{Q(t)}t\varepsilon_t-tM_t
+\int_X\delta_t\,h\wedge\omega_t^2\\
&=(2a+bt)\varepsilon_t
-\frac{Q(t)}{3t}\mathcal D_t(v_t)+L_t,
\end{aligned}
\qquad
L_t:=\int_X\delta_t\,h\wedge\omega_t^2.
\tag{11}
\]

The energy cocycle has the elementary positive remainder

\[
e_t-L_t
=\frac13\int_Xd\delta_t\wedge d^c\delta_t
\wedge h\wedge(Q_t^0+2\omega_t)\ge0.
\tag{12}
\]

Thus (11) gives the actual estimate

\[
\boxed{
0\le\mathcal D_t(v_t)
\le\frac{3t}{Q(t)}
\bigl((2a+bt)\varepsilon_t+e_t\bigr)
\longrightarrow0.
}
\tag{13}
\]

The prefactor is bounded, while (3) and (5) make the expression tend to zero. This is convergence for the whole family, not only along a sequence furnished by finite action. The same formulas imply

\[
\boxed{
K_t\longrightarrow0,\qquad tM_t\longrightarrow0.
}
\tag{14}
\]

Indeed, \(0\le K_t\le(2a+bt)\varepsilon_t+e_t\), and (10) proves the second limit. Thus the approximate multipliers are complementary to the fixed boundary current as well as to the moving metric. Equation (14) permits mass growth \(M_t=o(t^{-1})\); it does not assert a uniform mass bound.

## Weighted convergence of the multiplier source

For every fixed bounded potential \(\psi\) with \(P_\psi=\theta_D+dd^c\psi\ge0\),

\[
\boxed{
\int_X\psi\,h\wedge\omega_t^2
\longrightarrow\int_X\psi\,h\wedge P_0^2.
}
\tag{15}
\]

To prove this, first subtract the product with \((Q_t^0)^2\). Integration by parts and Cauchy–Schwarz give

\[
\begin{aligned}
\left|\int_X\psi\,h\wedge
\bigl(\omega_t^2-(Q_t^0)^2\bigr)\right|
&=\left|\int_Xd\psi\wedge d^c\delta_t
\wedge h\wedge(\omega_t+Q_t^0)\right|\\
&\le C_\psi\sqrt{I_t}.
\end{aligned}
\tag{16}
\]

The energy of \(\psi\) against \(h\wedge(\omega_t+Q_t^0)\) is uniformly bounded: use \(dd^c\psi=P_\psi-\theta_D\), boundedness of \(\psi\), positivity, and the fixed cohomological masses. The remaining replacement of \(Q_t^0=P_0+t h\) by \(P_0\) is a polynomial in \(t\) with bounded positive masses. This proves (15). The same argument applies to any fixed smooth test function, and therefore

\[
dd^c\Sigma_t\longrightarrow
\rho:=a\mu-h\wedge P_0^2
\quad\text{as distributions}.
\tag{17}
\]

The measures on both sides of (7) have uniformly bounded mass.

## A bounded-mass subsequence

Suppose \(t_j\downarrow0\) and \(M_{t_j}\) remains bounded. After passing to a subsequence, positivity gives

\[
\Sigma_{t_j}\rightharpoonup\Sigma\ge0,
\qquad
dd^c\Sigma=\rho.
\tag{18}
\]

A wedge product \(P_0\wedge\Sigma\) is not asserted: \(\Sigma\) need not be closed, and boundedness of the potential of \(P_0\) alone does not define that product. There is, however, a canonical global complementarity pairing on bounded positive currents in \(D\):

\[
\mathcal C_\Sigma(P_\psi)
:=\langle\theta_D,\Sigma\rangle+\int_X\psi\,\rho.
\tag{19}
\]

Changing the smooth representative \(\theta_D\) and changing \(\psi\) accordingly leaves (19) unchanged, by distributional integration by parts. Adding a constant to \(\psi\) also leaves it unchanged because \(\int_X\rho=0\). Equations (15) and (18) show that

\[
\mathcal C_\Sigma(P_\psi)
=\lim_j\int_XP_\psi\wedge\Sigma_{t_j}\ge0.
\]

By (14),

\[
\boxed{
\mathcal C_\Sigma(P_\psi)\ge0
\quad\text{for every bounded positive }P_\psi\in D,
\qquad
\mathcal C_\Sigma(P_0)=0.
}
\tag{20}
\]

These are generalized multiplier and complementarity identities. In particular,

\[
\int_X(\psi-\phi_0)
\bigl(h\wedge P_0^2-a\mu\bigr)\le0,
\]

which has exactly the sign of the boundary maximizing variational inequality.

## An unbounded-mass subsequence

Suppose instead that \(t_j\downarrow0\) and \(M_{t_j}\to\infty\). Normalize

\[
S_j=\frac{\Sigma_{t_j}}{M_{t_j}},
\qquad
\int_Xh\wedge S_j=1.
\tag{21}
\]

Every current cluster \(S\ge0\) is closed, not merely \(dd^c\)-closed. Indeed,

\[
d\Sigma_t=d\dot\phi_t\wedge\omega_t^2.
\]

For every fixed smooth real one-form \(\xi\), Cauchy–Schwarz against \(\omega_t^2\) and the bounded mass \(\int_Xh\wedge\omega_t^2=a_t\) give

\[
|\langle d\Sigma_t,\xi\rangle|
\le C_\xi\sqrt{\mathcal A_t}
\le C_\xi\sqrt{M_t}.
\tag{22}
\]

Dividing by \(M_t\) proves \(dS=0\). Its mass remains one.

Moreover \(\langle\theta_D,\Sigma_t\rangle\) is bounded: write it as

\[
\langle\theta_D,\Sigma_t\rangle
=K_t-\int_X\phi_0\,dd^c\Sigma_t,
\]

and use (14), boundedness of \(\phi_0\), and the uniform total variation in (7). Hence

\[
D\cdot[S]=\lim_j
\frac{\langle\theta_D,\Sigma_{t_j}\rangle}{M_{t_j}}=0.
\tag{23}
\]

In the residual geometry, \(D\) lies in the relative interior of the nef face spanning \(W=\ker(c_2(X)\cdot-)\). Positivity and closedness of \(S\) make its pairing with every nef class nonnegative. Since \(D\pm\epsilon u\) remains in that face for sufficiently small \(\epsilon>0\), equation (23) implies \(u\cdot[S]=0\) for every \(u\in W\). Poincaré duality and the mass normalization in (21) therefore give

\[
\boxed{
S\ge0,\qquad dS=0,\qquad
[S]=\frac{c_2(X)}{c_2(X)\cdot H}.
}
\tag{24}
\]

Thus failure of bounded multiplier mass produces an actual positive closed current on the second-Chern ray. No laminarity or harmonicity of this new current is inferred.

The dichotomy applies after taking a subsequence of any sequence of parameters tending to zero. Existence of a finite multiplier without a subsequence hypothesis still requires a bounded-mass estimate, or a justified positive renormalization that removes the \(c_2\)-current divergence.

## Twenty-sixth continuation

The [finite positive seed](quotient-null-multiplier-seed.md) solves the stationary source equation with a strict positive contact gap. The [parameter estimate](quotient-null-multiplier-parameter.md) bounds the negative minimum by the fourth root of the action and controls logarithmic integrability of the renormalized mass, without establishing a finite complementary limit.
