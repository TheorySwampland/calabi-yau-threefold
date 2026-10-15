# Decaying first-order deformations of a product elliptic end

Date: 2026-10-16. New author calculation, awaiting review. This note proves a linear statement on the exact product model. It does not construct a holomorphic fibration for an actual perturbed end. The separate [Hartogs reduction](primitive-tale-hartogs-reduction.md) concerns extension of holomorphic functions once they have been constructed on the end.

## Statement

Put

\[
U_R=\{z\in\mathbb C^2:|z|>R\},\qquad
E=\mathbb C/\Lambda,\qquad X_0=U_R\times E,
\]

with the product complex structure and fixed flat product metric. The coordinate \(w\) on \(\mathbb C\) supplies globally defined translation-invariant fields and forms \(\partial_w,dw\) on \(E\). Write \(r=|z|\).

Let

\[
\mu\in A^{0,1}(X_0,T^{1,0}X_0),\qquad \bar\partial\mu=0
\tag{1}
\]

be a smooth infinitesimal complex-structure deformation. Assume that some \(\tau>0\) satisfies

\[
\left|\partial_z^I\partial_E^J\mu\right|
\leq C_{I,J}r^{-\tau-|I|}
\tag{2}
\]

for all real horizontal multiindices \(I\) and all vertical derivatives \(J\), in the fixed product frame. Uniform decay, rather than the displayed derivative rates, is enough for the vanishing argument; the derivative hypotheses record the corresponding control of the gauge below.

**Proposition.** There is a smooth horizontal vector field

\[
v=v^1\partial_{z^1}+v^2\partial_{z^2}
\tag{3}
\]

whose coefficients have zero fiber mean and satisfy (2), such that the gauge-equivalent infinitesimal deformation

\[
\mu'=\mu-\bar\partial v
\tag{4}
\]

has horizontal-output component equal to the pullback of a tensor

\[
\nu\in A^{0,1}(U_R,T^{1,0}U_R),\qquad
\bar\partial_{U_R}\nu=0.
\tag{5}
\]

Equivalently, after this decaying infinitesimal coordinate change, the product projection \(p:X_0\to U_R\) is holomorphic to first order when the base is deformed by \(\nu\). The conclusion allows a transverse complex-structure deformation; it does not assert that the base deformation is gauge-trivial or that the end has two holomorphic coordinate functions close to \(z^1,z^2\).

## Proof

For each horizontal output \(a=1,2\), write the corresponding scalar \((0,1)\)-form as

\[
\mu^a=
\sum_{j=1}^{2} A^a_j(z,w)\,d\bar z^j
+B^a(z,w)\,d\bar w.
\tag{6}
\]

Because the product tangent frame is holomorphic, equation (1) implies

\[
\partial_{\bar z^j}B^a
=\partial_{\bar w}A^a_j.
\tag{7}
\]

Let \(dA_E\) be the fixed flat area form and put

\[
h^a(z)=\frac{1}{\operatorname{Area}(E)}
\int_E B^a(z,w)\,dA_E.
\tag{8}
\]

Differentiating under the integral and using (7) gives

\[
\partial_{\bar z^j}h^a
=\frac{1}{\operatorname{Area}(E)}
\int_E\partial_{\bar w}A^a_j\,dA_E=0.
\tag{9}
\]

The last equality is integration of a derivative of a periodic smooth function. Thus \(h^a\) is holomorphic on \(U_R\). By (2), it tends uniformly to zero at infinity. Hartogs extension across the closed ball makes it an entire function on \(\mathbb C^2\). The extension is bounded, so Liouville's theorem makes it constant; its limit at infinity makes that constant zero. Consequently

\[
\int_E B^a(z,w)\,dA_E=0
\quad\text{for every }z\in U_R.
\tag{10}
\]

On the fixed elliptic curve, the equation

\[
\partial_{\bar w}v^a=B^a,
\qquad \int_E v^a\,dA_E=0
\tag{11}
\]

therefore has a unique smooth solution. Indeed, the cokernel of \(\bar\partial_E\) on scalar functions is spanned by the constant form \(d\bar w\), and (10) is precisely orthogonality to that cokernel. The inverse on the mean-zero subspace is a fixed elliptic operator of order \(-1\). Its fiber estimates and commutation with derivatives in the parameter \(z\) prove smoothness and (2) for \(v^a\).

For \(v\) as in (3), the horizontal-output coefficients of (4) are

\[
B'^a=0,\qquad
A'^a_j=A^a_j-\partial_{\bar z^j}v^a.
\tag{12}
\]

Because \(\bar\partial\mu'=0\), the analogue of (7) now gives

\[
\partial_{\bar w}A'^a_j=0.
\tag{13}
\]

For fixed \(z\), the coefficient \(A'^a_j\) is a holomorphic function on the compact curve \(E\), hence is independent of \(w\). Define

\[
\nu=\sum_{a,j=1}^{2}
A'^a_j(z)\,d\bar z^j\otimes\partial_{z^a}.
\tag{14}
\]

The remaining horizontal-horizontal components of \(\bar\partial\mu'=0\) give \(\bar\partial_{U_R}\nu=0\). Equations (12)–(14) prove the proposition. The vertical-output component of \(\mu'\) is unrestricted by this conclusion and does not obstruct the projection at first order. \(\square\)

## What the calculation removes

For a product fiber \(E_z=\{z\}\times E\), its normal bundle is

\[
N_{E_z/X_0}\simeq\mathcal O_E^{\oplus2},\qquad
H^1(E_z,N_{E_z/X_0})\simeq\mathbb C^2.
\tag{15}
\]

The standard sufficient hypothesis \(H^1(E,N)=0\) in [Kodaira's stability theorem](https://doi.org/10.2307/2373187) is therefore unavailable. In the product coordinates, the two components of the first-order obstruction induced by \(\mu\) are precisely the fiber-cohomology classes represented by \(B^a(z,w)d\bar w\). Their harmonic representatives have coefficients \(h^a(z)\). Equations (8)–(10) show that decay on the entire exterior domain removes these particular obstruction classes, even though the obstruction space itself is nonzero.

This uses the complex dimension two of the transverse exterior domain. It is stronger than smallness on an individual neighborhood of a fiber: there is no reason for the average of a general small perturbation there to vanish. It is also a statement on the exact product model, without a Kähler or Ricci-flat assumption.

## The nonlinear local step remains open here

For an actual Beltrami tensor, integrability has a quadratic Maurer–Cartan term, schematically

\[
\bar\partial\mu=\tfrac12[\mu,\mu]
\tag{16}
\]

up to the convention for the bracket. Averaging the mixed components of (16) does not directly reproduce (9): the bracket contributes terms which have not been shown to vanish. The proposition supplies neither a nonlinear weighted right inverse nor an iteration with convergence and control of the elliptic-fiber obstruction. It therefore does not produce actual compact holomorphic fibers, an actual holomorphic base, or actual holomorphic functions on a perturbed end.

The primary local compactification theorem checked in [Haskins–Hein–Nordström, Theorem 3.1](https://arxiv.org/pdf/1212.6929) treats an integrable complex structure exponentially asymptotic to a fixed product cylinder \(\mathbb R^+\times S^1\times D\), and extends it across \(\{0\}\times D\) after a diffeomorphism. Its fixed cylindrical metric hypothesis does not hold for the end \((\mathbb C^2\setminus B)\times E\): writing \(r=e^t\) still leaves the \(S^3\) directions expanding. The theorem does not supply the missing nonlinear step in the present geometry. This search found no directly applicable primary theorem asserting that polynomial decay to the product elliptic end, by itself, gives a holomorphic elliptic fibration.

The precise next analytic target is to upgrade (4)–(5) to an actual decaying coordinate change which makes the projection holomorphic to a possibly deformed transverse complex surface. Even after that upgrade, constructing a finite proper-at-infinity collection of holomorphic base functions is a separate task. No vanishing of the transverse deformation \(\nu\), and no theorem accomplishing either nonlinear task, is asserted here.
