# The actual variational inequality at the null boundary

Date: 2026-10-14. Status: exact Euler–Lagrange inequality for the accepted boundary maximizer, with a quantitative gap and an obstruction to replacing it by a mixed-Hessian equation. The obstruction uses the actual zero-cube class, without an auxiliary local model.

## The constrained derivative

Retain the bounded normalized current selected in [quotient-null-hessian-coercivity.md](quotient-null-hessian-coercivity.md):
\[
P_0=\theta_D+dd^c\phi_0\ge0,\qquad
D^3=0,\qquad a=D^2H>0.
\tag{1}
\]
Here \(\omega>0\) represents \(H\), and \(\mu\) is the fixed smooth probability volume of the Ricci-flat family. The potential \(\phi_0\) is the unique normalized bounded maximizer of the second-Hessian energy functional on the domain of bounded \(\theta_D\)-psh potentials.

For another bounded positive current
\[
Q=\theta_D+dd^c\phi=P_0+dd^cv,\qquad v=\phi-\phi_0,
\]
write the functional relative to \(P_0\):
\[
J_{P_0}(v)=
\frac13\int_Xv\,(Q^2+Q\wedge P_0+P_0^2)\wedge\omega
-a\int_Xv\,d\mu.
\tag{2}
\]
Changing the reference current changes the functional by a constant, so maximality means \(J_{P_0}(v)\le J_{P_0}(0)=0\).

Define the signed measure
\[
\rho_\omega=P_0^2\wedge\omega-a\mu,\qquad
\rho_\omega(X)=0.
\tag{3}
\]
Every product in (2)–(3) is a bounded-potential Bedford–Taylor product.

**Proposition.** Maximality is equivalent to
\[
\boxed{
\int_X(\phi-\phi_0)\,d\rho_\omega\le0
\quad\text{for every bounded }\theta_D\text{-psh }\phi.
}
\tag{4}
\]

**Proof.** The affine segment \(P_0+s(Q-P_0)\), \(0\le s\le1\), is positive. Differentiation of its energy at \(s=0\) gives
\[
\left.\frac d{ds}\right|_{s=0}J_{P_0}(sv)
=\int_Xv\,d\rho_\omega.
\]
The derivative must be nonpositive at a maximizer. Conversely, the functional is concave on this segment, so its endpoint value is at most its value at zero plus the derivative at zero. Thus (4) implies maximality. \(\square\)

This is an inequality on the cone of admissible differences. It is not the statement that \(\rho_\omega\) annihilates every smooth function.

## The quantitative gap

There is an exact formula behind (4):
\[
\boxed{
J_{P_0}(v)
=\int_Xv\,d\rho_\omega
-\frac13\int_Xdv\wedge d^cv\wedge(Q+2P_0)\wedge\omega.
}
\tag{5}
\]
Indeed,
\[
Q^2+Q P_0-2P_0^2=(Q-P_0)(Q+2P_0),
\]
and bounded-potential integration by parts applies. Consequently, if
\[
\operatorname{Gap}(Q)=J_{P_0}(0)-J_{P_0}(v),
\]
then
\[
\operatorname{Gap}(Q)\ge
\frac13 I_\omega(P_0,Q),\qquad
I_\omega(P_0,Q)=
\int_Xdv\wedge d^cv\wedge(P_0+Q)\wedge\omega.
\tag{6}
\]
Combining (6) with the accepted fixed-metric coercivity gives, on a set with uniformly bounded potential oscillation and after fixing the mean,
\[
\|v\|_{W^{1,2}}^2
\le C\left(\operatorname{Gap}(Q)
+\sqrt{\operatorname{Gap}(Q)}\right).
\tag{7}
\]
Thus the variational inequality already has a quantitative stability consequence, even without a measure equality.

The admissible maximum operation supplies further genuine tests. For every \(c\in\mathbb R\),
\[
\phi_c=\max\{\phi_0,\phi-c\}
\]
is bounded and \(\theta_D\)-psh. Applying (4) gives
\[
\boxed{\int_X(v-c)_+\,d\rho_\omega\le0.}
\tag{8}
\]
These integrated upper-tail inequalities do not imply equality of the two measures in (3). The corresponding minimum operation is not generally plurisubharmonic, so the opposite test is not automatically admissible.

## Local rigidity of the admissible domain

Every bounded positive current \(P_\phi\in D\) has
\[
P_\phi^3=0
\tag{9}
\]
as a measure: the measure is positive and its total mass is \(D^3=0\).

**Lemma.** Let \(U\Subset X\) be a coordinate ball. If two bounded \(\theta_D\)-psh potentials agree near \(X\setminus U\), they agree everywhere.

**Proof.** Add a common smooth local potential for \(\theta_D\) on a slightly larger coordinate neighborhood. The resulting bounded plurisubharmonic functions have zero Monge–Ampère measure by (9), and their difference is zero near \(\partial U\). The bounded Bedford–Taylor uniqueness theorem makes them equal on \(U\). The primary source is [Bedford–Taylor, *A new capacity for plurisubharmonic functions*, Corollary 4.4, p.17](https://www.math.stonybrook.edu/~ebedford/PapersForM655/BTNewCapacity.pdf#page=17). \(\square\)

Thus the positive-current domain admits no nonzero variation supported in a coordinate ball. This obstruction applies to every bounded potential in the class, including the selected maximizer.

## A positive obstacle bump is erased

For a bounded obstacle \(f\), write
\[
\mathcal P_D(f)=
\left(\sup\{u\in\operatorname{PSH}(X,\theta_D):u\le f\}\right)^*
\tag{10}
\]
whenever the competitor set is nonempty. Consider a nonnegative smooth function \(h\) supported compactly in a coordinate ball. For every \(s\ge0\),
\[
\boxed{\mathcal P_D(\phi_0+s h)=\phi_0.}
\tag{11}
\]

To prove this, let \(u\le\phi_0+s h\) be any competitor. Replacing \(u\) by \(\max\{u,\phi_0\}\) preserves admissibility and the obstacle bound. The replacement is bounded and agrees with \(\phi_0\) outside the support of \(h\). The lemma makes it equal to \(\phi_0\) everywhere. Hence all competitors lie below \(\phi_0\), which itself is a competitor, proving (11).

Choose the ball and \(h\) so that
\[
\int_Xh\,P_0^2\wedge\omega>0;
\]
this is possible because the positive measure has mass \(a>0\). Equation (11) then gives
\[
\int_X
\bigl(\phi_0+s h-\mathcal P_D(\phi_0+s h)\bigr)
P_{\mathcal P_D(\phi_0+s h)}^2\wedge\omega
=s\int_Xh\,P_0^2\wedge\omega>0
\tag{12}
\]
for \(s>0\).

Therefore the mixed second-Hessian contact orthogonality identity fails for this plurisubharmonic envelope in the actual residual class. Top-degree Monge–Ampère orthogonality is vacuous here because of (9). An envelope taken over the larger \(2\)-admissible domain is a different construction and does not preserve semipositivity of the resulting \((1,1)\)-current.

## Consequence for the next equation

The correct established stationarity statement is (4), with the quantitative estimate (7) and the admissible tests (8). It cannot be upgraded by inserting arbitrary local test functions or by importing mixed-Hessian contact orthogonality into (10).

[quotient-null-ricci-multiplier.md](quotient-null-ricci-multiplier.md) constructs positive approximate multipliers directly from the Ricci-flat family and gives their bounded-mass and unbounded-mass alternatives. [quotient-null-boundary-regularity.md](quotient-null-boundary-regularity.md) compares the constrained maximizer with the smooth \(2\)-admissible solution; the latter does not automatically belong to the positive-current domain.
