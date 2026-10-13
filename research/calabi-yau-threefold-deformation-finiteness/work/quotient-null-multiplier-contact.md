# Defect annihilation and multiplier contact

Date: 2026-10-14. Status: the actual Ricci-flat family proves unconditional annihilation of every bounded admissible potential difference by the boundary defect. A finite limit of the actual positive multipliers is normal and has a well-defined positive contact measure with every bounded positive current in \(D\); all these contact measures vanish.

## Setting

Retain the notation and proved estimates of [the multiplier note](quotient-null-ricci-multiplier.md):

\[
\omega_t=\theta_D+t h+dd^c\phi_t,\qquad
\omega_t^3=Q(t)\mu,
\]
\[
P_0=\theta_D+dd^c\phi_0\ge0,\qquad
a=D^2H>0,\qquad b=DH^2,
\]
\[
Q(t)=3at+3bt^2+H^3t^3,\qquad
a_t=\frac{Q'(t)}3.
\tag{1}
\]

All potentials under consideration are bounded. The actual positive multipliers and their source are

\[
\Sigma_t=(\dot\phi_t-\min_X\dot\phi_t)\omega_t^2\ge0,
\qquad
\rho_t=dd^c\Sigma_t=a_t\mu-h\wedge\omega_t^2.
\tag{2}
\]

The accepted conclusions needed here are

\[
\rho_t\longrightarrow\rho:=a\mu-h\wedge P_0^2,
\tag{3}
\]

including convergence against every fixed bounded \(D\)-psh potential, and

\[
\mathcal D_t(t\dot\phi_t)\longrightarrow0,\qquad
\mathcal A_t
:=
\int_Xd\dot\phi_t\wedge d^c\dot\phi_t\wedge\omega_t^2
=\frac{Q(t)}{3t^2}\mathcal D_t(t\dot\phi_t)
\le M_t,
\tag{4}
\]
\[
M_t=\int_Xh\wedge\Sigma_t,\qquad
K_t=\int_XP_0\wedge\Sigma_t\longrightarrow0.
\tag{5}
\]

The [boundary regularity note](quotient-null-boundary-regularity.md) proves \(\rho\ne0\) in the residual case. The result below therefore does not identify the defect with the zero measure.

## Unconditional defect annihilation

**Theorem.** For every bounded positive current

\[
P_\psi=\theta_D+dd^c\psi\ge0
\]

in \(D\), the bounded difference \(v=\psi-\phi_0\) satisfies

\[
\boxed{\int_Xv\,d\rho=0.}
\tag{6}
\]

No boundedness assumption on \(M_t\) is needed.

**Proof.** Since \(dd^cv=P_\psi-P_0\), bounded-potential integration by parts gives

\[
\begin{aligned}
E_t(v)
&:=\int_Xdv\wedge d^cv\wedge\omega_t^2\\
&=-\int_Xv(P_\psi-P_0)\wedge\omega_t^2\\
&\le\|v\|_\infty
\int_X(P_\psi+P_0)\wedge\omega_t^2\\
&=2\|v\|_\infty D(D+tH)^2\\
&=2\|v\|_\infty(2at+bt^2).
\end{aligned}
\tag{7}
\]

The two currents in the third line are positive, and the last line uses \(D^3=0\). Thus \(E_t(v)=O(t)\).

By (2), another integration by parts and Cauchy–Schwarz yield

\[
\begin{aligned}
\left|\int_Xv\,d\rho_t\right|^2
&=\left|\int_Xdv\wedge d^c\dot\phi_t\wedge\omega_t^2\right|^2\\
&\le E_t(v)\mathcal A_t\\
&\le
2\|v\|_\infty(2a+bt)\frac{Q(t)}{3t}
\mathcal D_t(t\dot\phi_t)
\longrightarrow0.
\end{aligned}
\tag{8}
\]

Here \(Q(t)/t\) remains bounded. Weighted source convergence in (3), applied separately to \(\psi\) and \(\phi_0\), passes the left side to \(\left|\int_Xv\,d\rho\right|^2\). This proves (6). \(\square\)

Thus the boundary first variation vanishes on every difference of bounded admissible potentials. This strengthens the previously available variational inequality. It does not permit arbitrary compactly supported test functions: positivity still restricts the admissible potentials.

## Normality of a finite actual limit

Suppose \(t_j\downarrow0\) and \(\sup_jM_{t_j}<\infty\). Pass to a subsequence with

\[
\Sigma_{t_j}\rightharpoonup\Sigma\ge0.
\tag{9}
\]

Then \(\Sigma\) is normal: both \(\Sigma\) and \(d\Sigma\) have measure coefficients. In addition,

\[
dd^c\Sigma=\rho
\tag{10}
\]

has measure coefficients.

Indeed,

\[
d\Sigma_t=d\dot\phi_t\wedge\omega_t^2.
\]

For every smooth real one-form \(\xi\), the pointwise Cauchy–Schwarz inequality for the positive form \(\omega_t^2\) gives

\[
|\langle d\Sigma_t,\xi\rangle|
\le C_h\|\xi\|_{C^0(h)}
\sqrt{\mathcal A_t}
\sqrt{\int_Xh\wedge\omega_t^2}
\le C\|\xi\|_{C^0(h)}\sqrt{M_t}.
\tag{11}
\]

The constant is independent of derivatives of \(\xi\). Equation (11) is therefore a bound on the total variation of \(d\Sigma_t\). Weak compactness of these vector-valued measures, together with distributional convergence in (9), proves that \(d\Sigma\) has finite mass. Since \(\Sigma\) is of pure type, \(d^c\Sigma\) also has measure coefficients. Equation (10) follows from (3).

This assertion uses the actual multiplier structure in (2). Positivity and a measure-valued \(dd^c\) alone are not being used as a general normality criterion.

## A local product for normal multipliers

**Lemma.** Let \(S\) be a positive current with measure coefficients, and suppose \(dS\), \(d^cS\), and \(dd^cS\) also have measure coefficients. For a bounded plurisubharmonic function \(u\) on a coordinate ball, define

\[
\boxed{
dd^cu\wedge S
:=
dd^c(uS)-d(u\,d^cS)+d^c(u\,dS)+u\,dd^cS.
}
\tag{12}
\]

Then (12) is a well-defined positive current. It is the limit of \(dd^cu_j\wedge S\) for any local decreasing smooth plurisubharmonic regularization \(u_j\downarrow u\).

**Proof.** Every multiplication on the right of (12) is multiplication of a measure by a bounded Borel function. For smooth \(u\), the relevant Leibniz identities, using \(d^cd=-dd^c\), are

\[
\begin{aligned}
dd^c(uS)
&=dd^cu\wedge S-d^cu\wedge dS
+du\wedge d^cS+u\,dd^cS,\\
d(u\,d^cS)
&=du\wedge d^cS+u\,dd^cS,\\
d^c(u\,dS)
&=d^cu\wedge dS-u\,dd^cS.
\end{aligned}
\tag{13}
\]

Substitution proves that the right side of (12) is exactly the usual smooth product.

On each smaller coordinate ball, a decreasing smooth plurisubharmonic regularization is uniformly bounded and converges pointwise to \(u\). Dominated convergence applies separately to

\[
u_jS,\qquad u_jdS,\qquad u_jd^cS,\qquad u_jdd^cS.
\]

Their distributional derivatives therefore converge as well. Formula (12) is consequently the limit of the positive currents \(dd^cu_j\wedge S\), and is positive. The formula also proves independence of the regularization. \(\square\)

For a bounded positive current \(P_\psi=\theta_D+dd^c\psi\), this gives the global positive measure

\[
\begin{aligned}
P_\psi\wedge\Sigma
:={}&\theta_D\wedge\Sigma+dd^c(\psi\Sigma)
-d(\psi\,d^c\Sigma)\\
&+d^c(\psi\,d\Sigma)+\psi\rho.
\end{aligned}
\tag{14}
\]

To see positivity, write \(\theta_D=dd^cg\) locally with \(g\) smooth and apply the lemma to the bounded psh function \(g+\psi\). The smooth Leibniz formula also shows independence of the choice of representative \(\theta_D\).

Integrating (14) over the compact manifold gives

\[
\int_XP_\psi\wedge\Sigma
=\langle\theta_D,\Sigma\rangle+\int_X\psi\,d\rho
=\mathcal C_\Sigma(P_\psi).
\tag{15}
\]

Thus the generalized global pairing is the mass of an actual positive local product for these normal multipliers.

## Universal contact

**Corollary.** Every finite limit (9) of the actual multipliers satisfies

\[
\boxed{P_\psi\wedge\Sigma=0}
\tag{16}
\]

as a positive measure, for every bounded positive current \(P_\psi\in D\).

**Proof.** The accepted fixed complementarity (5) and weighted source convergence give \(\mathcal C_\Sigma(P_0)=0\). Theorem (6) then gives

\[
\mathcal C_\Sigma(P_\psi)
=\mathcal C_\Sigma(P_0)+\int_X(\psi-\phi_0)\,d\rho=0.
\]

By (15), the positive measure in (16) has zero total mass. \(\square\)

More generally, the same conclusion holds for any positive normal current \(\Sigma\) satisfying (10) and \(\mathcal C_\Sigma(P_0)=0\); actual approximation is needed above to supply normality automatically.

On an open set where one such \(P_\psi\) is smooth of rank two, (16) has the usual pointwise null-direction interpretation. In a frame diagonalizing \(P_\psi\) as \(\operatorname{diag}(\lambda_1,\lambda_2,0)\) with \(\lambda_1,\lambda_2>0\), positivity and zero contraction force the first two diagonal coefficients of the dual matrix of \(\Sigma\) to vanish. Positivity then kills the associated off-diagonal coefficients. Thus \(\Sigma\) lies in the one-dimensional positive ray generated by \(P_\psi^2\) on that open set. This statement asserts neither existence of a smooth rank-two locus nor a global foliation.

## Full support in the finite-limit case

**Corollary.** If the actual multipliers have a bounded-mass subsequence, then

\[
\boxed{\operatorname{supp}(P_0^2)=X.}
\tag{17}
\]

**Proof.** Let \(U\) be an open set on which \(P_0^2\) vanishes, and let \(\xi\) be a smooth one-form compactly supported in \(U\). Choose a nonnegative smooth cutoff \(\zeta\) supported in \(U\) and equal to one near \(\operatorname{supp}\xi\). The localized version of (11) gives

\[
|\langle d\Sigma_{t_j},\xi\rangle|^2
\le C\|\xi\|_{C^0(h)}^2
\mathcal A_{t_j}
\int_X\zeta\,h\wedge\omega_{t_j}^2.
\tag{18}
\]

The energies \(\mathcal A_{t_j}\) are bounded by (4). Source convergence (3) gives

\[
\int_X\zeta\,h\wedge\omega_{t_j}^2
\longrightarrow
\int_X\zeta\,h\wedge P_0^2=0.
\]

Hence \(d\Sigma=0\) on \(U\), proving

\[
\operatorname{supp}(d\Sigma)
\subseteq\operatorname{supp}(P_0^2).
\]

Taking another derivative and using (10) gives

\[
\operatorname{supp}\rho
\subseteq\operatorname{supp}(P_0^2).
\tag{19}
\]

But on \(U\) the source is \(\rho=a\mu\), which is nonzero on every nonempty open set because \(a>0\) and \(\mu\) is a smooth positive volume measure. Thus \(U\) must be empty. \(\square\)

Equivalently, if \(\operatorname{supp}(P_0^2)\ne X\), then \(M_t\to\infty\) as \(t\downarrow0\). Otherwise a bounded-mass sequence would contradict (17).

The principal theorem (6) holds without a finite multiplier limit. The local contact conclusion (16) applies when such a limit exists; no bounded-mass subsequence or positive renormalization is constructed here.
