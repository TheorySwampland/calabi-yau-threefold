# The square of the canonical Ricci-flat boundary current

Date: 2026-10-14. Status: actual convergence of the whole family of square currents and mixed products. This identifies the source in the boundary multiplier equation. It does not identify all canonical squares with one current or supply a coherent null foliation.

## Result

Use the class domain \(\mathscr K_b\), canonical current \(\mathsf P_D\), and notation of [quotient-null-canonical.md](quotient-null-canonical.md). Fix \(D\in\mathscr K_b\) and a Kähler form \(\omega\), with class \(H\). Write
\[
\omega_t=\theta_D+t\omega+dd^c\phi_t,
\qquad
\mathsf P_D=\theta_D+dd^c\phi_D.
\tag{1}
\]
The normalized potentials are uniformly bounded and converge strongly in ordinary \(W^{1,2}\), by [quotient-null-hessian-coercivity.md](quotient-null-hessian-coercivity.md#the-actual-ricci-flat-boundary-limit).

**Theorem.** The entire Ricci-flat family satisfies
\[
\boxed{\omega_t^2\longrightarrow\mathsf P_D^2}
\tag{2}
\]
weakly as currents. More quantitatively, for a fixed smooth background metric and every smooth test \((1,1)\)-form \(\zeta\),
\[
\left|\langle\omega_t^2-\mathsf P_D^2,\zeta\rangle\right|
\le C\|\zeta\|_{C^2}
\bigl(t+\|\phi_t-\phi_D\|_{W^{1,2}}\bigr).
\tag{3}
\]
The constant is uniform for small \(t\). In particular this is convergence in the norm dual to \(C^2\) test forms, rather than only subsequential convergence of positive currents.

For two such families, with classes \(D,E\), possibly different Kähler approaches, and independent parameters \(s,t\downarrow0\),
\[
\boxed{\omega_{D,t,H}\wedge\omega_{E,s,K}
\longrightarrow\mathsf P_D\wedge\mathsf P_E.}
\tag{4}
\]
If \(T\) is any fixed positive closed \((1,1)\)-current with bounded local potentials, then also
\[
\boxed{\omega_t\wedge T\longrightarrow\mathsf P_D\wedge T.}
\tag{5}
\]
All limiting products here are the bounded-potential Bedford–Taylor products.

## A quadratic Sobolev identity

For a locally bounded plurisubharmonic function \(u\), the local current identity is
\[
(dd^cu)^2=-dd^c(du\wedge d^cu).
\tag{6}
\]
For a smooth function it follows directly from \(d^cd=-dd^c\). For bounded plurisubharmonic \(u\), its gradient is locally in \(L^2\). Smooth radial convolutions converge strongly in local \(W^{1,2}\), so their quadratic gradient forms converge in \(L^1\). Their decreasing bounded plurisubharmonic approximation also gives Bedford–Taylor convergence of the squares. Passing to the limit proves (6) with its stated product meaning. The same argument applies to a bounded quasi-plurisubharmonic potential after adding a smooth local potential.

If \(u_j\to u\) strongly in local \(W^{1,2}\), then
\[
\begin{aligned}
\|du_j\wedge d^cu_j-du\wedge d^cu\|_{L^1}
&\le C\bigl(\|du_j\|_{L^2}+\|du\|_{L^2}\bigr)
\|du_j-du\|_{L^2}\\
&\longrightarrow0.
\end{aligned}
\tag{7}
\]
Thus second derivatives of these quadratic tensors converge distributionally. This argument requires only first derivatives of the potentials; it never multiplies their distributional Hessians directly.

For a smooth closed real \((1,1)\)-form \(\theta\) and bounded admissible global potential \(\phi\), the corresponding global identity is
\[
(\theta+dd^c\phi)^2
=\theta^2+2dd^c(\phi\theta)-dd^c(d\phi\wedge d^c\phi).
\tag{8}
\]
Apply (8) with \(\theta=\theta_D+t\omega\) and \(\phi=\phi_t\), and then with \(t=0\), \(\phi=\phi_D\). The smooth terms differ by \(O(t)\), the linear potential terms by \(O(t+\|\phi_t-\phi_D\|_{L^1})\), and (7) bounds the quadratic terms. The gradient norms are uniformly bounded by the accepted strong convergence. Testing against \(\zeta\) gives (3), and hence (2).

Apply (2)'s argument to the sum of the two local potentials and polarize:
\[
2A\wedge B=(A+B)^2-A^2-B^2.
\tag{9}
\]
This proves (4). The sum with a fixed bounded-potential current has the same strong local \(W^{1,2}\) convergence, so the same argument proves (5). No uniformity of the two small parameters relative to one another is needed.

## A canonical second-Chern current

Write \(D^2=\kappa_Dc_2(X)\), with \(\kappa_D>0\). Define
\[
\mathsf R_D=\kappa_D^{-1}\mathsf P_D^2.
\tag{10}
\]
It is a nonzero positive closed current of class \(c_2(X)\). Bounded potentials imply that its trace gives no mass to pluripolar sets. The naturality already proved for \(\mathsf P_D\) gives
\[
\boxed{\mathsf R_{\lambda D}=\mathsf R_D,
\qquad g^*\mathsf R_D=\mathsf R_{g^*D}.}
\tag{11}
\]
Indeed \(\kappa_{\lambda D}=\lambda^2\kappa_D\), while \(\kappa_{g^*D}=\kappa_D\), since automorphisms preserve \(c_2(X)\). Thus the canonical square depends only on the positive ray of \(D\), and the projectivized family is equivariant.

For every bounded-potential positive null current \(Q\), cohomology and positivity give
\[
Q\wedge\mathsf R_D=0.
\tag{12}
\]
In particular this holds simultaneously, as equalities of currents, for all orbit Green currents. It does not identify \(\mathsf R_D\) with the previously constructed laminar orbit square: equal cohomology and common null products do not give equality or mutual absolute continuity of trace measures.

## The multiplier source

Let
\[
Q(t)=(D+tH)^3,
\qquad a_t=Q'(t)/3,
\qquad a=D^2H.
\]
Suppose the nonnegative approximate multiplier from the Ricci-flat variation is
\[
\Sigma_t=(\dot\phi_t-\inf_X\dot\phi_t)\omega_t^2.
\tag{13}
\]
This is equivalently \(((v_t-\inf_Xv_t)/t)\omega_t^2\), where \(v_t=t\dot\phi_t\). Differentiating the Ricci-flat volume equation gives the exact identity
\[
dd^c\Sigma_t=a_t\mu-\omega\wedge\omega_t^2.
\tag{14}
\]
Equation (2) therefore identifies the source along the whole family:
\[
\boxed{dd^c\Sigma_t\longrightarrow
a\mu-\omega\wedge\mathsf P_D^2.}
\tag{15}
\]
Consequently every bounded-mass subsequential limit \(\Sigma\ge0\), if such a subsequence is established, satisfies
\[
dd^c\Sigma=a\mu-\omega\wedge\mathsf P_D^2.
\tag{16}
\]
Equation (15) makes no bounded-mass assertion about \(\Sigma_t\). It identifies a source which was previously available only with an unspecified square-current cluster. The [boundary regularity argument](quotient-null-boundary-regularity.md) proves that this source is necessarily nonzero in the residual setting: \(\omega\wedge\mathsf P_D^2\ne a\mu\) for every Kähler approach form \(\omega\). Thus any finite multiplier satisfying (16) must also be nonzero. The remaining issue is its existence with bounded mass, rather than source vanishing.

## Twenty-sixth continuation

The [real woven extension](quotient-null-real-woven.md) removes the rational-class restriction, and [mixed-carrier exhaustion](quotient-null-mixed-carrier.md) gives a Green hypersurface carrier for each canonical–Green product. [Order rigidity](quotient-null-canonical-order.md) shows that order preservation would force equality of normalized canonical squares, but the order property and full canonical-square carrier coverage remain open.
