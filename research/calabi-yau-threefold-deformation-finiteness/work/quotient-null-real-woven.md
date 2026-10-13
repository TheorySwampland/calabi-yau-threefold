# A woven product for real null classes

Date: 2026-10-14. Status: proved under the accepted rationality of the null space and existence of three independent bounded Green currents. A single sequence of complete intersections with uniformly controlled tangent lifts proves the real-class extension. No closure assertion about the cone of woven currents is used.

## Result

Retain the residual projective Calabi–Yau threefold setting. In particular,
\[
W=\ker(c_2(X)\cdot-)
\]
is a rational three-dimensional subspace of \(\operatorname{NS}(X)_{\mathbb R}\), and the cubic intersection form vanishes identically on \(W\). Fix three linearly independent Green classes \(\gamma_1,\gamma_2,\gamma_3\in W\), with bounded-potential positive currents \(T_1,T_2,T_3\). Their classes are nef, and their positive span is open in \(W\). These are the accepted actual orbit Green currents, rather than hypothesized regular representatives of arbitrary classes.

**Theorem.** Let \(D,E\in W\) be real nef classes, and let \(P\in D\) and \(Q\in E\) be positive closed \((1,1)\)-currents with bounded local potentials. Then
\[
\boxed{P\wedge Q\text{ is woven}.}
\tag{1}
\]
If \(D\cdot E\cdot H>0\) for a Kähler class \(H\), there are smooth complete-intersection curves \(C_j\), positive integers \(k_j\to\infty\), and one fixed ample divisor \(A\) such that
\[
\begin{gathered}
k_j^{-2}[C_j]\longrightarrow P\wedge Q,\\
\operatorname{vol}(C_j)\asymp k_j^2,
\qquad \operatorname{vol}(\widetilde C_j)=O(k_j^2).
\end{gathered}
\tag{2}
\]
Here \(\widetilde C_j\subset\mathbb P(T_X)\) is the tangent lift, and all volumes use fixed metrics. If \(D E H=0\), positivity already gives \(P\wedge Q=0\), so (1) is immediate.

Taking \(P=Q\) proves that every bounded positive representative of every real nef null class has a woven square. In particular the canonical normalized squares
\[
\mathsf R_D=\kappa_D^{-1}\mathsf P_D^2
\]
are woven for every \(D\in\mathscr K_b\), without any rationality requirement on \(D\). Likewise every mixed product \(\mathsf P_D\wedge\mathsf P_E\) and every \(\mathsf P_D\wedge U\), with \(U\) an orbit Green current, is woven.

## Positive rational approximation

Choose a linear smooth representative \(\theta_F\) for each class \(F\in W\), and write
\[
P=\theta_D+dd^c u,
\qquad Q=\theta_E+dd^c v,
\qquad T_i=\theta_{\gamma_i}+dd^c h_i,
\tag{3}
\]
where \(u,v,h_i\) are bounded. The \(h_i\) may be taken Hölder, but only their boundedness is used in this step.

For any \(\varepsilon_j\downarrow0\), the sets
\[
D+\left\{\sum_{i=1}^3a_i\gamma_i:
\varepsilon_j<a_i<2\varepsilon_j\right\}
\]
are open subsets of the rational vector space \(W\). Density of \(W\cap\operatorname{NS}(X)_{\mathbb Q}\) therefore gives rational classes
\[
D_j=D+\sum_i a_{ji}\gamma_i,
\qquad \varepsilon_j<a_{ji}<2\varepsilon_j.
\tag{4}
\]
Independently choose
\[
E_j=E+\sum_i b_{ji}\gamma_i
\]
with the same properties. Both classes are nef, because all displayed summands are nef. Define the actual currents
\[
P_j=P+\sum_i a_{ji}T_i,
\qquad Q_j=Q+\sum_i b_{ji}T_i.
\tag{5}
\]
They are bounded-potential positive currents in \(D_j,E_j\). Their potentials
\[
u_j=u+\sum_i a_{ji}h_i,
\qquad v_j=v+\sum_i b_{ji}h_i
\]
converge uniformly and strongly in ordinary \(W^{1,2}\) to \(u,v\). Strong Sobolev convergence follows directly from the fixed finite family \(h_i\in W^{1,2}\) and the coefficients tending to zero.

The Bedford–Taylor product is multilinear for bounded potentials. Equivalently, the quadratic Sobolev identity in [quotient-null-canonical-square.md](quotient-null-canonical-square.md#a-quadratic-sobolev-identity) applies. Thus
\[
P_j\wedge Q_j\longrightarrow P\wedge Q.
\tag{6}
\]
This step approximates the given currents themselves. It makes no assertion about continuity of \(D\mapsto\mathsf P_D\).

## One ample twist

Choose a very ample divisor \(B\), and then choose \(A=\ell B\) sufficiently positive once and for all. The fixed-twist Bergman lemma of [quotient-null-woven-square.md](quotient-null-woven-square.md#a-fixed-twist-bergman-approximation) works with this same \(A\) for every nef integral line bundle occurring below.

There are two separate reasons for this uniform choice. For very ampleness, \(\ell\ge5\) suffices: for every nef integral line bundle \(L\) and every positive integer \(m\), Kodaira vanishing gives
\[
H^i\bigl(X,mL+(\ell-1-i)B\bigr)=0,
\qquad i=1,2,3.
\]
Castelnuovo–Mumford regularity makes \(mL+(\ell-1)B\) globally generated, and adding \(B\) gives very ampleness. For the Bergman lower bound, the fixed curvature of \(A\) dominates the negative curvature of the coordinate cutoff poles and the fixed Ricci term in the global weighted \(\bar\partial\) estimate. The remaining curvature is a positive multiple of the current being approximated and is nonnegative. Thus this requirement on \(A\) is also independent of \(L\), its denominator, and its tensor power. The relevant local-extension and global-solution argument is [Demailly, *Analytic methods in algebraic geometry*, proof of Theorem 13.21(i), pp.108–109](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/analmeth.pdf#page=108), in the fixed-twist form detailed in the earlier note.

For each fixed \(j\), take an integer \(q_j>0\) such that both \(q_jD_j\) and \(q_jE_j\) are integral. As \(k=mq_j\to\infty\), apply that lemma to \(q_jP_j\) and \(q_jQ_j\), divided back by \(q_j\). It supplies smooth Fubini–Study forms
\[
\begin{aligned}
F_{j,k}&=\theta_{D_j}+\omega_A/k+dd^c u_{j,k},\\
G_{j,k}&=\theta_{E_j}+\omega_A/k+dd^c v_{j,k},
\end{aligned}
\tag{7}
\]
with
\[
u_{j,k}\longrightarrow u_j,
\qquad v_{j,k}\longrightarrow v_j
\quad\text{strongly in }W^{1,2}
\tag{8}
\]
for this fixed \(j\). Their bundles are \(kD_j+A\) and \(kE_j+A\).

No convergence rate uniform in \(j\) is needed. Choose a multiple \(k_j\) of \(q_j\), with \(k_j\ge2^j\), so large that both errors in (8) are at most \(2^{-j}\). Equations (5), (7), and (8), followed by the quadratic Sobolev identity and polarization, give
\[
F_j\wedge G_j\longrightarrow P\wedge Q,
\qquad F_j=F_{j,k_j},\quad G_j=G_{j,k_j}.
\tag{9}
\]
The smooth reference forms converge and their \(\omega_A/k_j\) terms tend to zero.

## A single curve sequence

Choose independent standard complex Gaussian sections in the two weighted orthonormal bases defining \(F_j,G_j\). Denote their divisor currents, divided by \(k_j\), by \(U_j,V_j\), and their logarithmic discrepancies from the corresponding Bergman kernels by \(w_j,z_j\). Then
\[
U_j=F_j+dd^c w_j,
\qquad V_j=G_j+dd^c z_j,
\qquad
\mathbb E|w_j(x)|=\mathbb E|z_j(x)|=c_0/k_j.
\tag{10}
\]
The Gaussian normalization makes \(c_0\) independent of the dimensions of both section spaces. The cohomology classes \(D_j+A/k_j\) and \(E_j+A/k_j\) range in bounded sets. Independence therefore gives
\[
\mathbb E\left[
\int_X|w_j|V_j\wedge\omega^2+
\int_X|z_j|F_j\wedge\omega^2
\right]\le C/k_j
\tag{11}
\]
with \(C\) independent of \(j\).

Since \(\sum_jk_j^{-1}<\infty\), Tonelli supplies a sequence on which the integrals in (11) tend to zero. Bertini supplies smooth transverse divisors and a smooth complete-intersection curve \(C_j\) for every \(j\) on the same full-measure set. Poincaré–Lelong gives
\[
k_j^{-2}[C_j]-F_j\wedge G_j
=dd^c(w_jV_j)+dd^c(z_jF_j).
\tag{12}
\]
Testing against a smooth \((1,1)\)-form bounds the right side by a fixed multiple of (11)'s two integrals. Together with (9), this proves the convergence in (2).

Write
\[
L_j=k_jD_j+A,
\qquad M_j=k_jE_j+A.
\]
The area satisfies
\[
k_j^{-2}\int_{C_j}\omega
=(D_j+A/k_j)(E_j+A/k_j)H
\longrightarrow DEH>0.
\tag{13}
\]
Adjunction, \(K_X\simeq\mathcal O_X\), and the cubic vanishing on \(W\) give
\[
\begin{aligned}
\deg K_{C_j}
&=L_jM_j(L_j+M_j)\\
&=k_j^2 A(D_j^2+4D_jE_j+E_j^2)
+3k_jA^2(D_j+E_j)+2A^3.
\end{aligned}
\tag{14}
\]
The omitted degree-three term is exactly \(k_j^3D_jE_j(D_j+E_j)=0\). Since \(D_j,E_j\) converge, the right side of (14) is \(O(k_j^2)\).

On the tangent lift, \(\mathcal O_{\mathbb P(T_X)}(1)\) restricts to \(K_{C_j}\). For a fixed Kähler class \(\zeta+b\pi^*H\) on \(\mathbb P(T_X)\), its mass is consequently
\[
\operatorname{vol}(\widetilde C_j)
=\deg K_{C_j}+b\int_{C_j}\omega
=O(k_j^2).
\tag{15}
\]
Equations (13)–(15) verify the uniform tangent-lift hypothesis for this one sequence. The [de Thélin–Dinh criterion, Theorem 2.2](https://arxiv.org/html/1009.5796#S2), proves (1). \(\square\)

## Scope of the extension

The theorem strengthens the rational fixed-twist result using actual positive perturbations in a rational null space. It does not infer that weak limits of arbitrary woven currents remain woven. The uniform tangent-lift bound is re-established for a single diagonal sequence of algebraic curves.

The result supplies woven canonical-square plaques for every real \(D\in\mathscr K_b\) and woven plaques for every canonical–Green mixed product. The zero products with bounded positive null currents, and the supported-plaque persistence argument of [quotient-null-woven-square.md](quotient-null-woven-square.md#consequence-in-the-residual-geometry), apply to these products as well. None of these statements identifies the normalized canonical squares for different \(D\), transfers moderation from an orbit square, or proves that a canonical square gives full mass to the orbit transverse-pair carrier.
