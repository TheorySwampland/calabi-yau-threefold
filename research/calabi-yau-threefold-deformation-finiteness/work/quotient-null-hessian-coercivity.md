# Fixed-metric coercivity on the null face

## Result

The residual geometry gives an actual fixed-metric coercivity estimate for differences of bounded positive potentials. Its input is a smooth \(2\)-admissible representative of the null class. The representative need not be semipositive as a \((1,1)\)-form, but its product with a fixed Kähler form is a strictly positive \((2,2)\)-form.

Let \(D\) be the accepted relative-interior null class and let \(H\) be a Kähler class, represented by a Kähler form \(\omega\). The residual assumptions give
\[
D^3=0,\qquad D^2H>0,\qquad D^2\cdot S>0
\quad\text{for every prime surface }S\subset X.
\tag{1}
\]
The last assertion, and its use on a resolution of \(S\), are recorded in [quotient-null-extremal.md](quotient-null-extremal.md). Nefness and the surface Hodge index theorem imply
\[
DH^2>0,\qquad DH\cdot S>0
\quad\text{for every such }S.
\tag{2}
\]

**Theorem.** There is a smooth closed real \((1,1)\)-form \(\eta\in D\) such that
\[
\sigma=\eta\wedge\omega
\tag{3}
\]
is strictly positive. Fix a bound for the oscillations of the potentials of positive closed currents \(P,Q\in D\). If \(Q-P=dd^cv\), put
\[
I_\omega(P,Q)=
\int_Xdv\wedge d^cv\wedge(P+Q)\wedge\omega.
\tag{4}
\]
Then
\[
\boxed{\displaystyle
\int_Xdv\wedge d^cv\wedge\sigma
\le I_\omega(P,Q)+C\sqrt{I_\omega(P,Q)}.}
\tag{5}
\]
After fixing the mean of \(v\) against any smooth probability volume, this controls its ordinary \(W^{1,2}\) norm:
\[
\|v\|_{W^{1,2}}^2
\le C'\bigl(I_\omega(P,Q)+\sqrt{I_\omega(P,Q)}\bigr).
\tag{6}
\]
The constants are uniform on the specified bounded-potential set. They can also be chosen uniformly for the classes \(D+tH\), \(0\le t\le t_0\).

## A strictly positive complementary form

The analytic input is [Fu–Zhang–Zhang, *A Numerical Criterion for the 2-Hessian Equation on Compact Kähler Manifolds*, Theorem 1.5](https://arxiv.org/html/2607.11296v1), a preprint dated 13 July 2026. In complex dimension three, the numerical inequalities (1)–(2) imply that \(D\) has a smooth representative \(\eta\) whose eigenvalues relative to \(\omega\) belong to the cone
\[
\Gamma_2=\{(\lambda_1,\lambda_2,\lambda_3):
\sigma_1(\lambda)>0,\ \sigma_2(\lambda)>0\}.
\tag{7}
\]
Indeed the theorem solves the \(2\)-Hessian equation with any smooth positive density of the prescribed total mass.

Every pair sum \(\lambda_i+\lambda_j\) is positive for a vector in \(\Gamma_2\). To see this, suppose \(s=\lambda_i+\lambda_j\le0\). The inequality \(\sigma_1>0\) gives \(\lambda_k>-s\), whereas
\[
\sigma_2=\lambda_i\lambda_j+s\lambda_k
\le \frac{s^2}{4}-s^2\le0
\]
when \(s<0\); if \(s=0\), then \(\sigma_2=\lambda_i\lambda_j\le0\) as well. This contradicts (7). Thus \(\eta\wedge\omega\) is strictly positive. Compactness gives
\[
\sigma\ge c\,\omega^2
\tag{8}
\]
for some \(c>0\), with the harmless coefficient depending on wedge conventions.

For completeness, the surface inequality in (2) follows without requiring a smooth surface. Pull \(D|_S\) and \(H|_S\) to a resolution. The first is nef and has positive square by (1); the second is nef with positive square. Their intersection is positive by the surface Hodge index inequality. Also, \(DH^2>0\) follows from nefness and \(D^2H>0\).

## The energy estimate

Choose the bounded global potential \(\chi\) satisfying
\[
\eta=P+dd^c\chi.
\tag{9}
\]
Its oscillation is controlled by the fixed smooth representative and the assumed potential bound for \(P\). For \(T=P,Q\), let
\[
A_T=\int_Xd\chi\wedge d^c\chi\wedge T\wedge\omega.
\]
These nonnegative energies are uniformly bounded. In fact, integration by parts and (9) give
\[
A_T=-\int_X\chi(\eta-P)\wedge T\wedge\omega.
\]
Subtracting a constant from \(\chi\) does not change this expression. Choose \(|\chi|\le M_\chi\) after normalization and \(-C_0\omega\le\eta\le C_0\omega\). Positivity of \(P,T,\omega\) gives
\[
A_T\le M_\chi\bigl(C_0DH^2+D^2H\bigr).
\tag{10}
\]

Write
\[
I_P=\int_Xdv\wedge d^cv\wedge P\wedge\omega,\qquad
I_Q=\int_Xdv\wedge d^cv\wedge Q\wedge\omega.
\]
Both are nonnegative and \(I_P+I_Q=I_\omega(P,Q)\). A second integration by parts gives
\[
\begin{aligned}
\int_Xdv\wedge d^cv\wedge\sigma
&=I_P+\int_Xdv\wedge d^cv\wedge dd^c\chi\wedge\omega\\
&=I_P+\int_Xdv\wedge d^c\chi\wedge(Q-P)\wedge\omega.
\end{aligned}
\tag{11}
\]
Cauchy–Schwarz for the positive currents \(P\wedge\omega\) and \(Q\wedge\omega\), followed by (10), yields
\[
\begin{aligned}
\int_Xdv\wedge d^cv\wedge\sigma
&\le I_P+\sqrt{I_PA_P}+\sqrt{I_QA_Q}\\
&\le I_\omega(P,Q)+C\sqrt{I_\omega(P,Q)}.
\end{aligned}
\]
This proves (5). These integrations by parts are the bounded-potential Bedford–Taylor energy identities already used in [quotient-null-interior-rigidity.md](quotient-null-interior-rigidity.md); in particular no product of arbitrary distributions is involved. Equation (8) and the ordinary Poincaré inequality prove (6).

For \(D+tH\), use \(\eta_t=\eta+t\omega\). Its complementary form satisfies
\[
\eta_t\wedge\omega=\sigma+t\omega^2\ge\sigma.
\]
All cohomological masses in (10) remain bounded for \(0\le t\le t_0\). The same proof therefore gives the asserted uniformity. \(\square\)

## Strict concavity of the boundary energy

Fix a positive bounded-potential current \(P\in D\). For bounded \(P\)-psh \(\psi\), put \(P_\psi=P+dd^c\psi\), and define
\[
E_{2,\omega,P}(\psi)=
\frac13\int_X\psi\,
(P_\psi^2+P_\psi\wedge P+P^2)\wedge\omega.
\tag{12}
\]
For any fixed smooth probability measure \(\mu\), the functional
\[
J(\psi)=E_{2,\omega,P}(\psi)-D^2H\int_X\psi\,d\mu
\tag{13}
\]
is invariant under adding constants.

If \(\psi_0,\psi_1\) are two admissible bounded potentials, the affine segment remains admissible. Direct differentiation of (12), or the bounded-potential energy identity, gives
\[
J\!\left(\frac{\psi_0+\psi_1}{2}\right)
-\frac{J(\psi_0)+J(\psi_1)}2
=\frac18 I_\omega(P_{\psi_0},P_{\psi_1}).
\tag{14}
\]
Indeed the second derivative along the segment is
\[
-2\int_Xd(\psi_1-\psi_0)\wedge d^c(\psi_1-\psi_0)
\wedge P_{(1-s)\psi_0+s\psi_1}\wedge\omega,
\]
which is affine in \(s\); its midpoint gap is exactly (14).

Equations (5) and (14) show that \(J\) is strictly concave modulo constants on the bounded \(P\)-psh domain. In particular, it has at most one bounded maximizer with a specified smooth-volume mean. Moreover, an energy gap tending to zero controls the ordinary \(W^{1,2}\) distance of the corresponding bounded potentials.

## The actual Ricci-flat boundary limit

Write the actual normalized Ricci-flat family as
\[
\omega_t=\theta_D+t\omega+dd^c\phi_t,\qquad
\int_X\phi_t\,d\mu=0,
\]
where \(\mu\) is the fixed Calabi–Yau probability measure. Let \(P=\theta_D+dd^c\phi_P\) be the fixed bounded positive reference. The family \(\phi_t\) is uniformly bounded. Equation (31) of [quotient-null-ricci-action.md](quotient-null-ricci-action.md#the-selected-boundary-maximizer) proves that every \(L^1\) cluster \(\phi_\infty\) gives a maximizer \(\phi_\infty-\phi_P\) of (13). That argument includes the upper semicontinuity step for the varying background.

**Corollary.** There is a unique bounded normalized potential \(\phi_0\) selected by this boundary variational problem, and
\[
\boxed{\displaystyle
\phi_t\longrightarrow\phi_0
\quad\text{strongly in }W^{1,2}(X)
\text{ for any fixed smooth background metric}.}
\tag{15}
\]
In particular,
\[
\omega_t\longrightarrow
P_0=\theta_D+dd^c\phi_0\ge0
\tag{16}
\]
as currents, without passing to a subsequence.

**Proof.** The standard \(L^1\) compactness of normalized quasi-psh potentials gives at least one cluster, and the uniform bound makes every cluster bounded. Equation (14) and (5) show that two normalized maximizers coincide. Thus every cluster is the same \(\phi_0\), proving convergence of the whole family in \(L^1\).

For strong convergence, set
\[
\chi_t=\phi_t-\phi_P,\qquad
\chi_0=\phi_0-\phi_P,\qquad
\Omega_t=P+t\omega,\qquad
Q_t^0=P_0+t\omega.
\]
Both \(\chi_t\) and \(\chi_0\) are admissible for the background \(\Omega_t\). Let \(J_t\) be the functional (29) in the action note. Its argument proves
\[
J_t(\chi_t)\longrightarrow J_0(\chi_0).
\]
The fixed-potential polynomial in \(t\) gives the same limit for \(J_t(\chi_0)\). The midpoint potentials converge in \(L^1\) to \(\chi_0\), remain uniformly bounded, and satisfy the same varying-background positivity. The upper semicontinuity argument in that note therefore gives
\[
\limsup_{t\downarrow0}J_t\!\left(\frac{\chi_t+\chi_0}{2}\right)
\le J_0(\chi_0).
\]
The exact midpoint identity consequently implies
\[
I_\omega(\omega_t,Q_t^0)
=8\left[
J_t\!\left(\frac{\chi_t+\chi_0}{2}\right)
-\frac{J_t(\chi_t)+J_t(\chi_0)}2
\right]\longrightarrow0.
\tag{17}
\]
Apply the uniform \(D+tH\) version of (6) to \(v=\phi_t-\phi_0\). Its mean is zero. This proves (15), and (16) follows distributionally. \(\square\)

The positive current \(P_0\) is unique as the limit of this Ricci-flat family and as the normalized boundary maximizer. This does not assert uniqueness of all positive currents in the class \(D\). It also does not prove continuity or smoothness of \(\phi_0\), nor fixed-metric control of the acceleration Hessian or of the CR defect of the measured line.

## Subsequent development

[Canonical current](quotient-null-canonical.md) proves that this boundary maximizer is independent of the Kähler approach, homogeneous in \(D\), and automorphism-equivariant on the stated domain of relative-interior null classes admitting bounded positive representatives. [Canonical square](quotient-null-canonical-square.md) upgrades the strong Sobolev convergence here to whole-family square convergence and defines the corresponding canonical \(c_2\)-current. For integral or rational \(D\), [woven square](quotient-null-woven-square.md) additionally proves that every bounded positive representative has a woven square; no irrational-class extension or equality with the orbit square is asserted.

The maximizer remains constrained by positivity. [Boundary obstacle](quotient-null-boundary-obstacle.md) gives its exact variational inequality, while [boundary regularity](quotient-null-boundary-regularity.md) proves that its mixed-Hessian defect is nonzero for every Kähler approach form in the residual setting. Thus the smooth \(\Gamma_2\) solution cannot be identified with this positive maximizer. [Ricci multiplier](quotient-null-ricci-multiplier.md) supplies positive approximate multipliers and bounded-mass or normalized closed-\(c_2\)-current alternatives; it does not establish a finite multiplier or regularity of \(P_0\).
