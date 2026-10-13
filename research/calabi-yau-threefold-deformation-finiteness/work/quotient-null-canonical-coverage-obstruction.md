# An obstruction to canonical-square Green coverage

Date: 2026-10-14. Status: two explicit countermechanisms delimit the missing coverage argument. A local example has a full Green-type hypersurface carrier, full support of both curve currents, and a common laminar curve family, but their trace measures are mutually singular. A compact projective product has an actual approach-independent Ricci-flat boundary limit whose square gives positive mass to an open set on which both actual Green currents vanish. Neither example satisfies the residual threefold hypotheses, and neither disproves the desired residual coverage theorem.

## Local transverse measure

Work on the polydisc \(\Omega=\Delta_2^3\), where \(\Delta_2=\{|z|<2\}\), and set
\[
\beta_j=dd^c|z_j|^2,\qquad h_0=\beta_1+\beta_2+\beta_3.
\tag{1}
\]
Choose a sequence \(r_n\in(0,2)\) dense in that interval and put
\[
u(z)=\sum_{n\ge1}2^{-n}r_n\log^+\frac{|z|}{r_n},
\qquad \nu=dd^cu.
\tag{2}
\]
Each summand is subharmonic. Its Lipschitz constant is at most \(2^{-n}\), and its supremum on \(\Delta_2\) is at most \(2^{-n}r_n\log(2/r_n)\). The latter quantities are summable because \(r\log(2/r)\) is bounded on \((0,2)\). Thus \(u\) is bounded, Lipschitz, and subharmonic.

With the harmless common constant determined by the convention for \(dd^c\), the measure \(\nu\) is the sum of the uniform circle measures on \(\{|z|=r_n\}\), weighted by \(2^{-n}r_n\). Consequently \(\nu\) is singular with respect to planar area and has full support in \(\Delta_2\). Write \(\nu_1\) for its pullback from the first coordinate and define
\[
U=\beta_1,\qquad P=\nu_1+\beta_2.
\tag{3}
\]
These are positive closed currents with locally bounded potentials; in fact their displayed potentials are Lipschitz. Products use the bounded-potential Bedford–Taylor definition. Dependence on only two coordinates gives
\[
U^2=P^3=U\wedge P^2=0,
\qquad
P^2=2\nu_1\wedge\beta_2,
\qquad
U\wedge P=\beta_1\wedge\beta_2.
\tag{4}
\]
For example, \(\nu_1^2=0\) follows by regularizing its one-variable potential, so no undefined product of singular measures is involved.

The current \(U\) is uniformly laminar in the hypersurfaces
\[
H_a=\{z_1=a\},\qquad a\in\Delta_2,
\tag{5}
\]
with planar area as transverse measure. Every such hypersurface is supported, so this carrier fills \(\Omega\). Both currents in the last two expressions of (4) are uniformly laminar in the identical curve family
\[
\Gamma_{a,b}=\{z_1=a,\ z_2=b\}.
\tag{6}
\]
Their transverse measures are respectively \(2\nu\otimes\beta_2\) and \(\beta_1\otimes\beta_2\). Both have full support, and every plaque is contained in a supported hypersurface (5).

Nevertheless,
\[
\boxed{
P^2\wedge h_0\ \perp\ U\wedge P\wedge h_0.
}
\tag{7}
\]
Indeed the first measure is concentrated on
\[
\left(\bigcup_{n\ge1}\{|z_1|=r_n\}\right)\times\Delta_2^2,
\]
which has zero mass for the second, smooth measure. This set is dense, explaining why both currents still have full support.

Thus bounded potentials, zero triple products, uniform laminarity, complete hypersurface coverage, a shared curve family, and full topological support do not imply absolute continuity or local domination of \(P^2\) by \(U\wedge P\). The missing input must control transverse measures. The example is local and carries no assertion that \(U\) is a global dynamical Green current or that \(P\) is canonical.

## An actual Ricci-flat product

The primary dynamical input is [Cao, *Dynamics on projective K3 surfaces: Herman rings*, arXiv:2609.38013v1, Theorem A and Corollary 1.6](https://arxiv.org/html/2609.38013v1). It gives a smooth projective K3 surface \(Y\), an automorphism \(g\) of positive entropy, and a nonempty invariant rotation biannulus \(B\subset Y\). Both Green currents \(T_+,T_-\) vanish on \(B\). This is also the input already recorded in [the support-limit note](quotient-null-support-limit.md).

Let \(E\) be an elliptic curve, let \(\eta\) be a flat Kähler form on it with \(\int_E\eta=1\), and let \(\kappa\) be the Ricci-flat Kähler form in a chosen Kähler class on \(Y\). Set
\[
X=Y\times E,\qquad V=\int_Y\kappa^2>0,
\]
\[
P=\pi_Y^*\kappa,\qquad e=\pi_E^*\eta,
\qquad D=[P],\qquad h=P+e,
\tag{8}
\]
and normalize the smooth Calabi–Yau volume by
\[
\mu=V^{-1}P^2\wedge e.
\tag{9}
\]
The manifold \(X\) is smooth and projective with trivial canonical bundle. For every \(t>0\), the form
\[
\boxed{\omega_t=(1+t)P+t e}
\tag{10}
\]
is Kähler, belongs to \(D+t[h]\), and is Ricci-flat because it is the product of scaled Ricci-flat metrics. Its volume is exactly
\[
\omega_t^3=3t(1+t)^2P^2\wedge e
=3Vt(1+t)^2\mu.
\tag{11}
\]
Thus (10) is the actual normalized Ricci-flat family in those classes, by uniqueness. In particular,
\[
\omega_t\longrightarrow P,
\qquad \omega_t^2\longrightarrow P^2
\tag{12}
\]
smoothly, and the boundary square has full support.

This limit is also independent of the Kähler approach. Since \(H^1(Y,\mathbb R)=0\), every Kähler class on \(X\) splits uniquely as
\[
H'=\pi_Y^*A+b[e],\qquad b>0,
\]
where \(A\) is Kähler on \(Y\), as seen by restriction to the two factors. If \(\kappa_t\) is the Ricci-flat metric in \([\kappa]+tA\), the unique Ricci-flat metric on \(X\) in \(D+tH'\) is
\[
\pi_Y^*\kappa_t+tb e.
\tag{13}
\]
The Kähler classes on \(Y\) stay in its Kähler cone, so smooth dependence of their Ricci-flat metrics gives \(\kappa_t\to\kappa\). Consequently every approach has the same boundary limit \(P\).

The relevant null identities are present. Since \(\int_Yc_2(Y)=24\),
\[
D^3=c_2(X)\cdot D=0,
\qquad
D^2=\frac V{24}c_2(X),
\qquad D^2[h]=V.
\tag{14}
\]
Thus the normalized canonical square is
\[
R_D=\frac{24}{V}P^2.
\tag{15}
\]

## The missing open carrier

For the actual automorphism \(f=g\times\operatorname{id}_E\), the Green currents are positive scalar multiples of
\[
U_\pm=\pi_Y^*T_\pm.
\tag{16}
\]
Indeed normalized forward or backward pullbacks of the product Kähler form split into the corresponding surface Green limit and an elliptic factor tending to zero. These currents have the usual Hölder potentials and satisfy
\[
U_\pm^2=0,
\qquad U_\pm\wedge P^2=0.
\tag{17}
\]
The latter identity is simply a degree identity on the surface factor. The mixed currents and the square are all laminar in the elliptic fibers: a positive measure \(m\) on \(Y\) pulls back to the current \(\int_Y[\{y\}\times E]\,dm(y)\), and here the base measures are \(T_\pm\wedge\kappa\) and \(\kappa^2\).

On the nonempty open set \(O=B\times E\), however,
\[
U_+|_O=U_-|_O=0,
\qquad (U_\pm\wedge P)|_O=0,
\tag{18}
\]
whereas
\[
\int_O P^2\wedge h=\int_B\kappa^2>0.
\tag{19}
\]
No supported plaque of either Green current enters \(O\). Equations (18)–(19) prove
\[
\boxed{
P^2\wedge h\not\ll U_\pm\wedge P\wedge h.
}
\tag{20}
\]
They also rule out canonical-square absolute continuity with respect to the trace of \(U_+\wedge U_-\). Thus actual canonicity, smooth convergence of the Ricci-flat family, the proportionality in (14), and the common null identities still do not supply coverage by one dynamical Green pair.

## Scope in the residual problem

This product is excluded by several accepted residual hypotheses. Its fundamental group contains \(\pi_1(E)\cong\mathbb Z^2\), and \(h^{1,0}(X)=1\). For any curve \(C\subset Y\), the prime surface \(C\times E\), with \(C\) irreducible, satisfies
\[
D^2\cdot(C\times E)=0,
\tag{21}
\]
contrary to the residual strict surface positivity. The argument uses the pair from one automorphism and makes no assertion that its missing open carrier survives the full required non-elementary orbit collection.

Accordingly, this is an obstruction to a proof using only canonical Ricci-flat selection and the current identities, not a counterexample to residual canonical-square coverage. The [mixed-carrier theorem](quotient-null-mixed-carrier.md) and [mixed-lamination theorem](quotient-null-mixed-lamination.md) remain consistent with both examples: their measures are \(U\wedge P\), whose transverse mass need not control \(P^2\). Any successful transfer must use an additional consequence of the residual global geometry or a new transverse-measure comparison.
