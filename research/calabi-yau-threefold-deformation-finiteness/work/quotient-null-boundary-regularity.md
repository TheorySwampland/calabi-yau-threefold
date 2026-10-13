# The nonzero Hessian defect at the boundary

Date: 2026-10-14. Status: a new consequence of the accepted boundary maximizer and smooth foliation rigidity. In the residual case, the selected positive current cannot solve the unconstrained smooth-density two-Hessian equation. Its defect is necessarily nonzero, and the smooth two-admissible solution necessarily has an indefinite region. This identifies a genuine positivity constraint in the regularity problem.

## Setting

Retain the residual setting of [the coercivity note](quotient-null-hessian-coercivity.md). Fix a Kähler form \(\omega\in H\), put \(a=D^2H>0\), and let \(\mu\) be the smooth Calabi–Yau probability measure. The actual Ricci-flat potentials converge strongly in fixed-metric \(W^{1,2}\) to a bounded potential \(\phi_0\), and
\[
P_0=\theta_D+dd^c\phi_0\ge0
\]
is the unique normalized maximizer of the mixed two-Hessian energy over bounded positive currents in \(D\). The other accepted residual inputs are
\[
D^3=0,\qquad D^2=\kappa c_2(X),\quad\kappa>0,
\qquad W^G=0,\quad W=\ker(c_2(X)\cdot-),
\tag{1}
\]
and finite fundamental group.

[Fu–Zhang–Zhang, Theorem 1.5](https://arxiv.org/html/2607.11296v1) supplies a smooth closed representative \(\eta\in D\) satisfying
\[
\eta^2\wedge\omega=a\mu,
\qquad\eta\in\Gamma_2(\omega).
\tag{2}
\]
As established in the coercivity note,
\[
\eta\wedge\omega\ge c\omega^2
\tag{3}
\]
for some \(c>0\). This positivity does not mean \(\eta\ge0\): eigenvalues \((-1,3,3)\) have positive first and second elementary symmetric functions. This is only a pointwise illustration of the cone distinction.

Choose a bounded real global potential \(\chi\) such that
\[
P_0=\eta+dd^c\chi.
\tag{4}
\]
All products below are defined by bounded-potential Bedford–Taylor theory and smooth multiplication. Although \(\eta\) need not be positive, every energy current used for positivity is a sum of \(P_0\wedge\omega\ge0\) and \(\eta\wedge\omega>0\).

## Smooth positivity would close the residual case

**Lemma.** No smooth semipositive representative \(\eta\in D\) satisfying (2) exists in the residual case.

**Proof.** Semipositivity makes \(\eta^3\) a nonnegative smooth measure of total mass \(D^3=0\). Hence \(\eta^3=0\) everywhere. Equation (2) gives rank at least two everywhere, so \(\eta\) has constant rank two.

The smooth foliation theorem in [quotient-null-smooth.md](quotient-null-smooth.md#compact-smooth-continuation) makes \(\ker\eta\) holomorphic. Its residual exclusion applies after checking invariance of the kernel; the original orbit-current order comparison is not needed for this check. For each \(g\in G\),
\[
\int_X\eta^2\wedge g^*\eta
=D^2\cdot g^*D
=\kappa c_2(X)\cdot g^*D=0.
\tag{5}
\]
The last equality follows from invariance of \(c_2(X)\) and \(c_2(X)\cdot D=0\). Both forms are semipositive, so the integrand in (5) vanishes pointwise. At a point where \(\eta\) has eigenvalues \((\lambda_1,\lambda_2,0)\) with \(\lambda_1,\lambda_2>0\), this says that \(g^*\eta\) vanishes on the null line of \(\eta\). Its rank is also two, hence the two kernels coincide. Thus the holomorphic kernel is \(G\)-invariant.

Now \([\eta^2]=\kappa c_2(X)\), so the accepted Bott-connection argument in that note puts the invariant class \(c_1(K_{\ker\eta})\) in \(W^G=0\). The tangent line becomes trivial on the finite simply connected cover, and its inclusion in the tangent bundle contradicts Bochner vanishing exactly as in the accepted smooth residual exclusion. \(\square\)

In particular, the solution (2) has a negative eigenvalue on a nonempty open set. A \(\Gamma_2\) form in dimension three has at most one negative eigenvalue, so \(\eta^3<0\) there. Since \(\int_X\eta^3=0\), it also has \(\eta^3>0\) on a nonempty open set. Thus cohomological cubic vanishing is realized by cancellation for this smooth representative; it does not give pointwise rank two.

## The actual equation defect

Define the signed measure
\[
\rho_H=P_0^2\wedge\omega-a\mu,
\qquad\int_X\rho_H=0.
\tag{6}
\]

**Proposition.** In the residual case,
\[
\boxed{\rho_H\ne0.}
\tag{7}
\]

**Proof.** If \(\rho_H=0\), equations (2) and (4), followed by bounded-potential integration by parts, give
\[
\begin{aligned}
0
&=\int_X\chi\,(P_0^2-\eta^2)\wedge\omega\\
&=-\int_Xd\chi\wedge d^c\chi\wedge(P_0+\eta)\wedge\omega.
\end{aligned}
\tag{8}
\]
The last integrand defines a nonnegative energy, and (3) controls the ordinary Dirichlet energy from below. Therefore \(d\chi=0\), and \(P_0=\eta\) is a smooth semipositive solution of (2), contrary to the lemma. \(\square\)

The same argument shows more generally that any bounded positive current in \(D\) solving the equation in (2) would equal \(\eta\). Thus (7) is a positivity obstruction to that equation, rather than a failure to prove that the canonical maximizer solves it.

The bounded potential \(\chi\) itself detects the defect:
\[
-\int_X\chi\,d\rho_H
=\int_Xd\chi\wedge d^c\chi\wedge(P_0+\eta)\wedge\omega>0.
\tag{8a}
\]

The correct first-variation statement is a variational inequality. For every bounded admissible potential \(\phi\), with \(P_\phi=\theta_D+dd^c\phi\ge0\), the segment from \(\phi_0\) to \(\phi\) is admissible, and maximality gives
\[
\boxed{\displaystyle
\int_X(\phi-\phi_0)\,d\rho_H\le0.}
\tag{9}
\]
These test directions are constrained globally. Replacing them by arbitrary smooth test functions would assert \(\rho_H=0\), which (7) excludes.

## The strict energy gap

Using the smooth reference \(\eta\), define the same polynomial energy by
\[
J_\eta(\chi)
=\frac13\int_X\chi\,(P_0^2+P_0\wedge\eta+\eta^2)\wedge\omega
-a\int_X\chi\,d\mu.
\tag{10}
\]
Changing the reference for the mixed energy changes its value by a constant independent of the endpoint. Hence the constrained maximizing property of \(P_0\) is unchanged by this notation. Equation (2) yields the exact identity
\[
\boxed{\displaystyle
J_\eta(0)-J_\eta(\chi)
=\frac13\int_Xd\chi\wedge d^c\chi
\wedge(P_0+2\eta)\wedge\omega>0.}
\tag{11}
\]
Indeed,
\[
P_0^2+P_0\wedge\eta-2\eta^2
=(P_0-\eta)\wedge(P_0+2\eta),
\]
and integration by parts proves (11). Positivity follows from (3); equality would give \(P_0=\eta\), excluded above. In particular, the right side is at least
\[
\frac{2c}{3}\int_Xd\chi\wedge d^c\chi\wedge\omega^2.
\tag{12}
\]
Thus the smooth unconstrained solution has strictly larger energy than the positive-current maximizer. It is excluded by the semipositivity constraint itself.

## Local maximality

There is also a local obstruction to an ordinary Euler equation. Every bounded positive current \(P\in D\), not only \(P_0\), satisfies
\[
P^3=0
\tag{13}
\]
as a Bedford–Taylor measure: it is nonnegative with cohomological mass \(D^3=0\). Its local bounded plurisubharmonic potential is therefore maximal by the Bedford–Taylor comparison principle.

More concretely, if two bounded admissible global potentials agree outside a compact subset of one coordinate ball, their local plurisubharmonic potentials have identical zero Monge–Ampère measures and agree near the boundary. [Bedford–Taylor, *A new capacity for plurisubharmonic functions*, Corollary 4.4, p.17](https://www.math.stonybrook.edu/~ebedford/PapersForM655/BTNewCapacity.pdf#page=17) makes them equal inside as well. Maximality follows by applying this observation to the local maximum with any bounded plurisubharmonic competitor that lies below the given potential near the boundary.

Consequently there are no nontrivial bounded admissible variations supported in such a ball. The constrained maximization cannot be localized by holding the potential fixed outside a ball and varying it freely inside.

## Regularity scope

The smooth solvability theorem used in (2) concerns \(\Gamma_2\)-admissibility. It does not preserve semipositivity, and the lemma proves that it cannot do so in this residual branch. Similarly, the continuous-solution statements in [Pang–Sun–Wang–Zhou, Theorems 1.1–1.2](https://arxiv.org/html/2512.07084v1) assume the corresponding Hessian equation. Their nef-class Theorem 1.6 also requires positive sup-slope; in the Kähler case, Remark 1.8 identifies this assumption with positive top self-intersection, which fails for \(D^3=0\).

Thus these results do not upgrade the selected \(P_0\) to a continuous potential or an absolutely continuous current. Strong \(W^{1,2}\) convergence and boundedness remain the established regularity. Any further argument must retain the nonzero variational defect (6), or exploit additional information in the actual Ricci-flat approximation; replacing the constrained problem by (2) is impossible under the residual assumptions.
