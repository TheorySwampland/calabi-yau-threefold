# Amplitude escape and compact-hole uniqueness

Date: 2026-10-16. Status: two new consequences of the full-cone null Lagrangian. A bounded-amplitude small-excess sequence has zero energy defect, with no lower rank-conditioning bound. A rough actual pencil agreeing with a smooth comparison pencil on a collar agrees throughout the enclosed hole. Neither bounded amplitude on an actual ball nor an initial smooth collar has been established.

## Notation

Retain the coefficient cone \(\mathcal M\cup\{0\}\), the quadratic \((2,2)\)-form \(\Theta=\Theta_K\), \(K>3/2\), and its scalar trace \(q\) from [the defect note](quotient-null-pencil-defect.md):
\[
\Theta(U,V,C)=-K(U^2+V^2)-C^2-U\wedge V,
\qquad
\Theta(Z)\wedge h_0=q(Z)\,dV_0.
\tag{1}
\]
The full-cone secant inequality says
\[
\Theta(P_A-P_B)\ge0.
\tag{2}
\]
If one endpoint has complex rank two and \(q(P_A-P_B)=0\), the two pencils agree.

For an actual continuous-potential pencil \(P\), all its internal Bedford–Taylor products equal their classical coefficient products. If \(Q\) is smooth, this also identifies every cross-product \(P_i\wedge Q_j\). Consequently \(\Theta(P-Q)\) is a positive closed \((2,2)\)-current whenever \(Q\) is a smooth conic pencil.

## A bounded amplitude forces zero defect

**Theorem.** Let \(P_j,Q_j,e_j,v_j\) satisfy the small-excess hypotheses of the defect note, with \(Q_j\to Q\in\mathcal M\). Suppose in addition
\[
\|P_j\|_{L^\infty(B_1)}\le M
\tag{3}
\]
for one finite \(M\). Then the defect current in
\[
\Theta(v_j)\rightharpoonup\Theta(v)+\mathcal D
\]
vanishes locally: \(\mathcal D=0\).

The condition numbers of \(P_j\) may approach infinity; the values may approach rank-one degeneration or zero.

**Proof.** On the bounded portion of the full cone, the mixed-growth lower bound relative to a nondegenerate target becomes a quadratic bound:
\[
q(P-Q_j)\ge c_{M,Q}|P-Q_j|^2
\quad\text{for }|P|\le M.
\tag{4}
\]
The constant is uniform for \(j\) large. It follows either directly from the mixed-growth bound, since \(|P-Q_j|\) is bounded, or from strict positivity away from \(Q_j\) and tangent positivity near it. In particular, (4) remains valid at bounded rank-degenerate values.

The normalization
\[
e_j^2=\fint_{B_1}q(P_j-Q_j),\qquad
v_j=(P_j-Q_j)/e_j
\]
therefore gives
\[
\sup_j\|v_j\|_{L^2(B_1)}<\infty.
\tag{5}
\]
The strong \(L^1\) limit from the defect theorem identifies the weak \(L^2\) limit as the smooth tangent field \(v\).

Quadratic exterior products of closed \(L^2\) forms are distributionally weakly continuous. Here is the local argument relevant to this statement. On a smaller ball, choose one-form primitives \(\beta_j\) of each component of \(v_j\), in a fixed Coulomb gauge. The local Poincaré and elliptic estimates give a uniform \(W^{1,2}\) bound for these primitives. After passing to a subsequence, \(\beta_j\) converges strongly in \(L^2\), while \(d\beta_j=v_j\) converges weakly in \(L^2\).

For two components and a smooth compactly supported test form \(\eta\), integration by parts rewrites
\[
\int v_{j,a}\wedge v_{j,b}\wedge\eta
\]
as, up to the fixed degree sign,
\[
\int \beta_{j,a}\wedge v_{j,b}\wedge d\eta.
\]
The latter converges by strong-times-weak \(L^2\) convergence. Applying this to the finitely many terms of (1) proves
\[
\Theta(v_j)\longrightarrow\Theta(v)
\quad\text{in distributions}.
\tag{6}
\]
Thus the positive-current weak limit has no additional term. \(\square\)

The primitive estimate used here is the ordinary local \(L^2\) Hodge estimate on a ball. Equivalently, one may use an order-\(-1\) parametrix for \(d\), whose derivative is an \(L^2\)-bounded order-zero multiplier; the local gauge fixes its closed-form ambiguity.

**Corollary.** Fix \(M<\infty\) and a nondegenerate target \(Q\). There is a mean-excess threshold, depending on \(M\) and a compact nondegenerate neighborhood of \(Q\), such that
\[
|P|\le M,\qquad \mathscr DP=0,\qquad
P\in\mathcal M\cup\{0\}\text{ a.e.},\qquad
\fint_{B_1}q(P-Q)<\varepsilon^2
\tag{7}
\]
imply that \(P\) is smooth and nonzero on \(B_{1/2}\).

Indeed, the zero-defect theorem supplies the recentered excess decay proved in the defect note. Iterate it; on the bounded coefficient range, (4) turns the decaying \(q\)-excess into decaying ordinary \(L^2\) excess. Campanato continuity and the smooth nondegenerate pencil equation finish the argument.

In particular, local essential boundedness of the actual coefficient pencil on one ball would give a smooth neighborhood at almost every nonzero point in that ball. This removes a rank-conditioning hypothesis from the regularity criterion. It does not establish that the actual pencil is locally essentially bounded anywhere.

## The density estimate does not control amplitude pointwise

The new [square-integrability theorem](quotient-null-square-integrability.md) gives
\[
\rho=\lambda_1\lambda_2\in L^p,\qquad
1<p<\frac6{6-\alpha},
\tag{8}
\]
where \(\lambda_1,\lambda_2\) are the nonzero eigenvalues of \(S=U+V\). The amplitude is comparable to \(\tau=\lambda_1+\lambda_2\).

The distinction is already exact inside the coefficient cone. In a fixed two-plane, let
\[
A_t=(\sqrt t\,dz_1,\ t^{-1/2}dz_2),\qquad Q=P_{A_1}.
\]
Then
\[
\rho(P_{A_t})=1,\qquad
\tau(P_{A_t})=t+t^{-1},
\qquad
q(P_{A_t}-Q)=t+t^{-1}-2.
\tag{9}
\]
The cross member \(C\) is independent of \(t\), and the last identity follows from \(-\Delta U\wedge\Delta V\). Hence even a fixed determinant density does not dominate the secant energy pointwise when amplitude escapes.

Equation (9) is only an algebraic observation about the actual cone. It is not a construction of a spatially varying closed pencil or a counterexample to regularity. Closedness may still exclude the concentration under investigation.

## What survives at concentration scale

The trace measures of the normalized positive closed currents
\[
T_j=e_j^{-2}\Theta(P_j-Q_j)
\]
have uniformly bounded mass on \(B_1\). Lelong monotonicity for a positive closed current of bidimension \((1,1)\) therefore gives, on \(B_{1/2}\),
\[
(T_j\wedge h_0)(B_s(y))\le Cs^2.
\tag{10}
\]
The same bound holds for the weak limit and for its positive defect \(\mathcal D\). Thus the defect has no atoms and gives no mass to a set of zero two-dimensional Hausdorff measure. This is the uniform dimension bound supplied by closedness. The monotonicity statement is [Demailly, Chapter III, §5, consequence (5.8)](https://www-fourier.ujf-grenoble.fr/~demailly/source_files/analgeom/agbook.pdf#page=159).

The stronger Hölder-potential mass bounds for the original pencil do not retain uniform constants after small-excess normalization. To spell out the scale, let
\[
P_j(x)=P(x_j+r_jx),\qquad r_j\downarrow0,
\]
in coefficient notation, and let \(Q_j\) remain in a fixed compact set of nondegenerate constant pencils. Local cutoff estimates for the actual \(C^\alpha\) potentials give
\[
\int_{B_\delta}R\wedge h_0\le C\delta^{2+2\alpha},
\qquad
\int_{B_\delta}S\wedge h_0^2\le C\delta^{4+\alpha}.
\tag{11}
\]
Since the components of \(P\) are dominated in norm by \(S\), expansion of \(\Theta(P-Q_j)\) bounds its positive trace by a constant times the trace of \(R\), the trace of \(S\), and smooth volume. Therefore
\[
(T_j\wedge h_0)(B_s)
\le\frac C{e_j^2}
\left[
r_j^{2\alpha-4}s^{2+2\alpha}
+r_j^{\alpha-2}s^{4+\alpha}
+s^6
\right].
\tag{12}
\]
Here \(r_j^{-6}\) comes from changing the trace-volume variable; the coefficient pencil itself is rescaled without the pullback factor \(r_j^2\). Since \(\alpha\le1\), the constants in (12) need not stay bounded. In particular, (12) does not upgrade the uniform estimate (10) to a dimension bound strictly larger than two for \(\mathcal D\).

The \(L^p\) estimate (8) has a related denominator issue. At a Lebesgue point of \(\rho^p\), the rescaled densities \(\rho_j(x)=\rho(x_0+r_jx)\) have uniformly bounded \(L^p(B_1)\) norm. For a measurable set \(A_j\subset B_1\),
\[
\frac1{e_j^2}\int_{A_j}\rho_j
\le C e_j^{-2}|A_j|^{1-1/p}.
\tag{13}
\]
The mixed-growth estimate only bounds the measure of a fixed far-value set by \(C e_j^2\). Substituting that bound in (13) gives \(C e_j^{-2/p}\), which does not tend to zero. Strong \(L^p\) convergence of \(\rho_j\) to its Lebesgue value gives no rate relative to \(e_j\). Moreover, the expansion of \(q(P_j-Q_j)\) includes the linear coefficient term \(B_q(P_j,Q_j)\), whose large-amplitude part is not bounded by \(\rho_j\), as (9) shows.

These calculations do not show that a defect occurs. They identify precisely why the available Hölder and \(L^p\) bounds cannot presently be substituted for uniform integrability of the normalized energy.

## Uniqueness across a compact hole

**Theorem.** Let \(B\) be a coordinate ball. Let \(P\) be an actual closed continuous-potential pencil on \(B\), and let \(Q\) be a smooth closed conic pencil on \(B\). Assume \(P=Q\) outside a compact subset of \(B\). If at almost every point either one endpoint has rank two or both endpoints are zero, then
\[
P=Q\quad\text{on }B.
\tag{14}
\]
In particular, the conclusion holds if \(Q\) has rank two almost everywhere and \(P\) has the accepted full-cone type almost everywhere.

**Proof.** Put \(Z=P-Q\). Choose continuous local potential differences \(w_U,w_V,w_C\) on the ball, so
\[
Z_U=dd^cw_U,\qquad Z_V=dd^cw_V,\qquad Z_C=dd^cw_C.
\]
The signed bounded-potential Bedford–Taylor calculus gives
\[
\Theta(Z)=dd^c H,
\]
\[
H=-K(w_UZ_U+w_VZ_V)-w_CZ_C-w_UZ_V.
\tag{15}
\]
Every component \(Z_i\) is supported in the fixed compact subset where the pencils may differ. Consequently the current \(H\) is compactly supported there, even though its potential factors need not vanish on the collar.

Since \(Q\) is smooth, the internal product equality for \(P\) and the classical cross-products identify (15) with the pointwise expression. Equation (2) makes it a positive closed current. Integrating against the constant Kähler form \(h_0\) and using compact support gives
\[
\int_B\Theta(Z)\wedge h_0
=\int_Bdd^cH\wedge h_0=0.
\tag{16}
\]
Thus the positive current \(\Theta(Z)\) vanishes. At almost every point with a rank-two endpoint, strictness of the full-cone secant inequality forces \(P=Q\). At a point where both endpoints are zero, equality already holds. The asserted almost-everywhere equality is equality of the currents. \(\square\)

The smoothness of \(Q\) is relevant to the proof. Separate product identities for two rough pencils do not, without an additional argument, identify their cross-products. Also, if both endpoints were allowed to be nonzero rank-one degenerate pencils on a set of positive measure, zero secant energy would not imply equality there.

For a smooth or holomorphic comparison whose rank-drop set is a proper analytic subset, rank two almost everywhere is sufficient. The theorem does not require an analytic boundary of the hole. It requires a comparison already defined across the hole and equality on a collar; constructing an initial smooth region remains separate.

## Resulting boundary

Bounded-amplitude sequences cannot carry the normalized defect. A possible defect in the actual unconditioned argument must therefore evade every uniform amplitude bound, and positivity and closedness give the uniform growth estimate (10). The original determinant density and Hölder-potential estimates do not yet control that escape after division by the small excess.

The compact-hole uniqueness theorem supplies a propagation mechanism once a smooth comparison is available. It does not create the first smooth patch. The actual vanishing of the defect and the initial open-patch problem remain unresolved.

## Thirty-sixth-batch continuation

The bounded-amplitude hypothesis is no longer needed to remove concentration along the actual fractional-rate blowups: [the zero-defect theorem](quotient-null-actual-zero-defect.md) proves strong local L1 convergence of their normalized quadratic currents. The actual rescaled Hölder seminorm may diverge; only its logarithm relative to the small excess is controlled. This supersedes amplitude escape as the remaining defect mechanism in that actual sequence class. It does not yet turn the sequential convergence into uniform excess decay or produce an open smooth patch.
