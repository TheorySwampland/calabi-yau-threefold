# A woven square from a fixed ample twist

Date: 2026-10-14. Status: proved for every bounded-potential positive current in a rational nef class of numerical dimension two on the projective threefold. In particular, it applies to the canonical Ricci-flat boundary current in the accepted integral null class. The conclusion is woven structure, not laminarity or a coherent foliation.

## Result

Let \(X\) be a smooth projective threefold with \(K_X\simeq\mathcal O_X\), let \(D\) be an integral nef divisor class satisfying
\[
D^3=0,\qquad D^2\cdot H>0
\tag{1}
\]
for an ample class \(H\), and let \(P\ge0\) be a closed \((1,1)\)-current of class \(D\) with bounded local potentials.

**Theorem.** There is one fixed ample divisor \(A\), an increasing integer sequence \(m_j\), and smooth complete-intersection curves
\[
C_j\in |m_jD+A|\cap |m_jD+A|
\]
such that
\[
\boxed{m_j^{-2}[C_j]\longrightarrow P^2,}
\tag{2}
\]
and the tangent lifts satisfy
\[
\operatorname{vol}(\widetilde C_j)=O(m_j^2),
\qquad
\operatorname{vol}(C_j)\asymp m_j^2.
\tag{3}
\]
Consequently \(P^2\) is a woven current. Positive scaling gives the same conclusion for a rational nef class \(D\).

This theorem uses the actual bounded potential, a fixed ample twist, and the cubic numerical vanishing. No dynamical approximation or Ricci-flat equation is required. Applying it to the bounded canonical current \(\mathsf P_D\) of [quotient-null-canonical.md](quotient-null-canonical.md) proves that its normalized square \(\mathsf R_D\) is woven whenever \(D\) is rational.

## A fixed-twist Bergman approximation

Choose a smooth metric on the line bundle \(L=\mathcal O_X(D)\), with curvature \(\theta\), and write
\[
P=\theta+dd^c u,\qquad u\in L^\infty(X).
\tag{4}
\]
Choose one sufficiently positive line bundle \(A\) with smooth positive curvature \(\omega_A\). It will remain fixed as \(m\to\infty\). Use the Hilbert norm on \(H^0(X,mL+A)\) given by the metric
\[
h_L^m e^{-2mu}\otimes h_A
\]
and a fixed smooth volume form. All sections have finite norm, since \(u\) is bounded. Let \(s_{m,1},\ldots,s_{m,N_m}\) be an orthonormal basis and put
\[
u_m=\frac1{2m}\log\sum_{k=1}^{N_m}
|s_{m,k}|_{h_L^m h_A}^2,
\qquad
P_m=\theta+\frac1m\omega_A+dd^c u_m.
\tag{5}
\]
The notation \(u_m\), rather than a mean-zero normalization, is kept throughout the estimates below. The form \(P_m\) is the Fubini–Study form divided by \(m\).

**Lemma.** The bundle \(A\) can be fixed so that every \(mL+A\) is very ample and the smooth functions \(u_m\) satisfy
\[
u-\frac Cm\le u_m,
\qquad
\sup_m\|u_m\|_\infty<\infty,
\qquad
u_m(x)\longrightarrow u(x)\quad\text{for every }x\in X.
\tag{6}
\]
Here and below the bounded quasi-plurisubharmonic function uses its upper semicontinuous representative.

**Proof.** The needed analytic input is the proof of [Demailly, *Analytic methods in algebraic geometry*, Theorem 13.21(i), pp.108–109](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/analmeth.pdf#page=108). Its two estimates come from the holomorphic mean-value inequality and local Ohsawa–Takegoshi extension followed by a global weighted \(\bar\partial\) solution. We spell out why the latter uses a fixed twist here.

Fix finitely many coordinate balls and smaller compact sub-balls covering \(X\). At a point \(x\) in a smaller ball, the local extension theorem supplies a local section with prescribed value at \(x\) and weighted square norm at most a uniform constant times its weighted squared value. To extend it globally, multiply by a cutoff and solve the resulting \(\bar\partial\) equation with an additional logarithmic pole at \(x\) forcing the solution to vanish there. The negative curvature of the cutoff pole, and the fixed background Ricci term in the estimate, have a uniform smooth bound independent of \(m,x\). A single sufficiently positive \(\omega_A\) dominates that bound. The remaining curvature is \(mP\ge0\).

Thus the same proof gives a global section \(s\) satisfying
\[
\|s\|_{L^2}^2\le C\,|s(x)|_{h_L^m h_A}^2e^{-2mu(x)},
\tag{7}
\]
with \(C\) independent of \(m,x\). The extremal characterization of the Bergman kernel gives the lower bound in (6).

For completeness, in local frames let \(\rho\) and \(a\) be the smooth weights of \(h_L\) and \(h_A\), and let
\[
q_m=u_m+\rho+a/m,
\qquad q=u+\rho.
\]
The holomorphic mean-value estimate gives, on the smaller ball and for every sufficiently small fixed \(r>0\),
\[
q_m(x)\le\sup_{B(x,r)}(q+a/m)
+\frac1m\log(Cr^{-3}).
\tag{8}
\]
The lower estimate is \(q_m\ge q+a/m-C/m\). Boundedness of \(q\) and the finite cover make \(u_m\) uniformly bounded. First let \(m\to\infty\) in (8), and then let \(r\downarrow0\); upper semicontinuity gives \(\limsup u_m(x)\le u(x)\). The lower estimate gives the opposite inequality. This proves pointwise convergence without any monotonicity assertion about the Bergman sequence.

The same \(A\) can be enlarged to ensure very ampleness. Explicitly choose a very ample divisor \(B\) and take \(A=kB\) for a sufficiently large fixed \(k\ge5\). For every \(m\), nefness and Kodaira vanishing give
\[
H^i\bigl(X,mL+(k-1-i)B\bigr)=0,
\qquad i=1,2,3.
\]
Castelnuovo–Mumford regularity makes \(mL+(k-1)B\) globally generated, so its tensor product with the very ample \(B\) is very ample. This also shows directly that (5) has no base point and is smooth. Enlarging \(k\) preserves the analytic curvature requirement. \(\square\)

The fixed-twist variant in this lemma is obtained from the cited proof; it is not an application of that theorem's big-line-bundle statement with a positivity constant tending to zero. The curvature used in the global extension has a fixed positive lower bound supplied by \(A\).

## Strong Sobolev convergence

The one-sided approximation in (6) is sufficient for the square product. Put
\[
v_m=u_m-u,
\qquad
\delta_m=v_m+C/m\ge0.
\]
The functions \(\delta_m\) are uniformly bounded and converge pointwise to zero. Since
\[
dd^c v_m=P_m-P-\omega_A/m,
\]
bounded-potential integration by parts against a fixed Kähler square gives
\[
\begin{aligned}
0\le \int_Xdv_m\wedge d^cv_m\wedge\omega^2
&=\int_X\delta_m(P-P_m+\omega_A/m)\wedge\omega^2\\
&\le\int_X\delta_mP\wedge\omega^2
+\frac1m\int_X\delta_m\omega_A\wedge\omega^2.
\end{aligned}
\tag{9}
\]
The first term tends to zero by dominated convergence against the fixed finite measure \(P\wedge\omega^2\). The second is \(O(m^{-1})\). Pointwise convergence and uniform boundedness also give \(v_m\to0\) in \(L^2\) of smooth volume. Hence
\[
u_m\longrightarrow u\quad\text{strongly in }W^{1,2}(X).
\tag{10}
\]
The quadratic identity proved in [quotient-null-canonical-square.md](quotient-null-canonical-square.md#a-quadratic-sobolev-identity) now gives
\[
P_m^2\longrightarrow P^2.
\tag{11}
\]
This step does not assume that \(u\) is continuous or that the Bergman approximants decrease.

## Random complete intersection

For each \(m\), use independent standard complex Gaussian coefficients to select two sections \(s_a,s_b\) in the orthonormal basis of (5). Gaussian coefficients avoid constants depending on the varying projective dimension \(N_m\). Define the global scalar function
\[
w_{m,a}(x)=\frac1m\log
\frac{|s_a(x)|}{(\sum_k|s_{m,k}(x)|^2)^{1/2}}.
\tag{12}
\]
At every fixed \(x\), the quotient inside the logarithm is the absolute value of a standard complex Gaussian random variable. Thus
\[
\mathbb E|w_{m,a}(x)|=c_0/m,
\tag{13}
\]
where \(c_0<\infty\) is independent of \(x,m,N_m\). The Poincaré–Lelong formula gives
\[
U_{m,a}:=m^{-1}[\operatorname{div}s_a]
=P_m+dd^cw_{m,a}.
\tag{14}
\]
By very ampleness and Bertini, the two divisors and their intersection \(C_m\) are smooth almost surely. Independence and positivity imply
\[
\mathbb E\left[
\int_X|w_{m,a}|\,U_{m,b}\wedge\omega^2
+\int_X|w_{m,b}|\,P_m\wedge\omega^2
\right]\le C/m,
\tag{15}
\]
because all the divisor and form masses are \((D+A/m)\cdot[\omega]^2=O(1)\). No estimate for the dimension of the section space is needed.

For proper intersections, the divisor Poincaré–Lelong identity is
\[
m^{-2}[C_m]-P_m^2
=dd^c(w_{m,a}U_{m,b})+dd^c(w_{m,b}P_m).
\tag{16}
\]
The integrability needed here holds almost surely by (15). Choose \(m_j=2^j\) and the product probability space of all section pairs. The sum of the expectations in (15) is finite. Tonelli therefore gives one full-measure set of sequences on which those two integrals tend to zero, and on which all intersections are smooth. Testing (16) against any smooth \((1,1)\)-form bounds its absolute value by a constant times these integrals. Equations (11) and (16) prove (2).

## Tangent-lift volume

Fix a Kähler form on \(\mathbb P(T_X)\) in a class
\[
\zeta+b\pi^*[\omega],
\qquad
\zeta=c_1(\mathcal O_{\mathbb P(T_X)}(1)),
\]
with \(b>0\) sufficiently large, using the projectivization of tangent lines. The tautological line on the tangent lift of a smooth curve is its tangent bundle. Consequently
\[
\int_{\widetilde C_m}\zeta=\deg K_{C_m}.
\tag{17}
\]
Writing \(L_m=mD+A\), adjunction and \(K_X\simeq\mathcal O_X\) give
\[
\deg K_{C_m}=2L_m^3
=6m^2D^2A+6mDA^2+2A^3=O(m^2).
\tag{18}
\]
Also,
\[
\int_{C_m}\omega=L_m^2\cdot[\omega]
=m^2D^2\cdot[\omega]+O(m)\asymp m^2.
\tag{19}
\]
Equations (17)–(19) prove (3). The [de Thélin–Dinh tangent-lift criterion, Theorem 2.2](https://arxiv.org/html/1009.5796#S2), already used in [quotient-null-lamination.md](quotient-null-lamination.md#the-tangent-lift-bound), now makes the limit (2) woven. \(\square\)

## Consequence in the residual geometry

For the accepted rational relative-interior null class \(D\), every bounded positive representative has a woven square, including the canonical \(\mathsf P_D\). Its square is nonzero, represents \(\kappa_Dc_2(X)\), and gives no trace mass to pluripolar sets.

If \(Q_1,Q_2,\ldots\) are any prescribed countable collection of bounded-potential positive null currents, then
\[
Q_i\wedge\mathsf P_D^2=0.
\]
The local graphical subcurrents of the woven square and positivity therefore make the restrictions of their local potentials harmonic on almost every plaque, simultaneously for the chosen collection. In particular, choose all orbit Green currents. This supplies common null curve plaques for the canonical square itself.

The construction does not compare its trace measure to that of the orbit square. It gives neither full support nor positive lower bounds for plaque radii, and does not turn woven structure into laminarity. Those remain separate issues.

There is also a supported-plaque statement. Choose a local closed graphical subcurrent of \(\mathsf P_D^2\) whose graphs extend across a smaller box and vary continuously, and a uniformly laminar subcurrent of an orbit Green current \(U\). If a supported curve plaque \(\Gamma\) from the first family meets a supported hypersurface plaque \(Y\) from the second at an interior point, then
\[
\Gamma\subset Y\quad\text{as germs at that point}.
\tag{20}
\]
Indeed \(U\wedge\mathsf P_D^2=0\) by positivity and the null triple intersection. If the meeting were proper, its positive intersection multiplicity would persist for nearby curve and hypersurface graphs. Supported parameters give positive measure to both neighborhoods; Fubini and Poincaré–Lelong would then produce positive mass in \(U\wedge\mathsf P_D^2\), a contradiction. This is exactly the persistence argument of [quotient-null-orbit-support.md](quotient-null-orbit-support.md#compatibility-with-the-actual-woven-plaque), which uses only the stated zero product and local graph structure.

Consequently, at any point of such a supported canonical-square plaque through which two supported Green hypersurfaces pass transversely, the curve germ equals their intersection. Its tangent there is the accepted common-null line. This comparison is restricted to the transverse-pair carrier; no conclusion here says that the canonical square gives full mass to that carrier.

## Twenty-sixth continuation

The [real mixed-product extension](quotient-null-real-woven.md) now covers every bounded mixed product in real nef null classes in the residual setting. It constructs one complete-intersection sequence with a uniform tangent-lift estimate, without assuming closure of arbitrary woven currents under weak limits.
