# The concentration defect in an unconditioned pencil blowup

Date: 2026-10-16. Status: a new compactness theorem without whole-ball rank conditioning. Small-excess blowups converge in measure and in \(L^1\) to a smooth tangent-space solution. Their energy can lose compactness only through a positive closed \((2,2)\)-current. Vanishing of this current is the precise remaining step for the full-cone excess-decay argument; it is not proved here.

## Setting

Use the cone \(\mathcal M\cup\{0\}\), the closed-pencil operator \(\mathscr D\), and the quadratic form \(q=q_K\), \(K>3/2\), from [the null-Lagrangian note](quotient-null-pencil-null-lagrangian.md). For a coefficient triple \(Z=(U,V,C)\), define the quadratic \((2,2)\)-form
\[
\Theta(Z)=-K(U\wedge U+V\wedge V)-C\wedge C-U\wedge V,
\qquad q(Z)\,dV_0=\Theta(Z)\wedge h_0.
\tag{1}
\]
Denote its symmetric polarization by \(B_\Theta\).

Let \(P_j\) be closed full-cone pencils on a fixed coordinate ball \(B_1\subset\mathbf C^3\), with continuous local potentials and the Bedford–Taylor identities of the actual pencil. Let \(Q_j\in\mathcal M\) be constant pencils tending to a nondegenerate \(Q\). Assume
\[
e_j^2=\fint_{B_1}q(P_j-Q_j)\,dV_0>0,
\qquad e_j\longrightarrow0,
\qquad
v_j=\frac{P_j-Q_j}{e_j}.
\tag{2}
\]
No uniform rank conditioning or \(L^2\) bound on \(P_j\) is assumed.

The mixed-growth estimate in the cited note is locally uniform in the nondegenerate target. Hence, after discarding finitely many indices,
\[
q(P-Q_j)\ge c\min\{|P-Q_j|^2,|P-Q_j|\}
\tag{3}
\]
for every full-cone value \(P\), with one \(c>0\).

## The normal part is small in \(L^1\)

Let \(T_j=T_{Q_j}\mathcal M\), and let \(\Pi_j,N_j\) be the orthogonal projections onto \(T_j\) and its normal complement.

**Lemma.** There are constants \(C,\delta>0\), independent of \(j\), such that
\[
\begin{gathered}
\|v_j\|_{L^1(B_1)}\le C,\\
\|N_jv_j\|_{L^1(B_1)}\le Ce_j,\\
g_j={\bf1}_{\{|P_j-Q_j|\le\delta\}}v_j
\quad\text{satisfies}\quad
\|g_j\|_{L^2(B_1)}\le C,\qquad
\|v_j-g_j\|_{L^1(B_1)}\le Ce_j.
\end{gathered}
\tag{4}
\]

**Proof.** Choose \(\delta<1\) so that the \(\delta\)-neighborhoods of the \(Q_j\) lie in one smooth nondegenerate chart of \(\mathcal M\) and stay away from zero. Taylor's theorem for that chart gives
\[
|N_j(P-Q_j)|\le C|P-Q_j|^2
\quad\text{when }|P-Q_j|\le\delta.
\tag{5}
\]
On the complementary set, (3) implies
\[
q(P-Q_j)\ge c_\delta|P-Q_j|.
\tag{6}
\]
Integrating (3) on the near set gives \(\int|P_j-Q_j|^2\le Ce_j^2\). Integrating (6) on the far set gives \(\int|P_j-Q_j|\le Ce_j^2\). These yield the first and third lines of (4). Use (5) on the near set and \(|N_jZ|\le|Z|\) on the far set to obtain the second line. \(\square\)

Thus the far tail disappears at the first-order blowup scale in \(L^1\), even though it is allowed at every point and every scale.

## Strong compactness below the energy exponent

**Theorem.** After passing to a subsequence, there is a smooth field \(v:B_1\to T_Q\mathcal M\) with \(\mathscr Dv=0\) such that, locally in \(B_1\),
\[
v_j\longrightarrow v\text{ in measure and strongly in }L^1,
\qquad
g_j\longrightarrow v\text{ strongly in }L^p
\quad(1\le p<2).
\tag{7}
\]
In particular, there is no residual oscillation of the near-target truncation. This statement does not assert convergence at exponent two.

**Proof.** Write \(t_j=\Pi_jv_j\), \(n_j=N_jv_j\). The operators
\[
A_j=\mathscr D|_{T_j}
\]
have injective symbols, uniformly for \(j\) large, by the tangent ellipticity of the congruence manifold. Their left-inverse Fourier symbols are
\[
\ell_j(\xi)=
\bigl(A_j(\xi)^*A_j(\xi)\bigr)^{-1}A_j(\xi)^*,
\qquad \xi\ne0.
\tag{8}
\]
They are smooth and homogeneous of degree \(-1\), with uniform bounds on the unit sphere.

Fix a smooth cutoff \(\chi\) supported in \(B_1\) and equal to one on a smaller ball. Since \(\mathscr D(t_j+n_j)=0\),
\[
A_j(\chi t_j)
=-\mathscr D(\chi n_j)+\sigma_{\mathscr D}(d\chi)v_j.
\tag{9}
\]
Apply the Fourier multiplier with symbol \(\ell_j\). On the smaller ball,
\[
t_j=-\ell_j(D)\mathscr D(\chi n_j)+h_j,
\qquad
h_j=\ell_j(D)\bigl(\sigma_{\mathscr D}(d\chi)v_j\bigr).
\tag{10}
\]

The first term is an order-zero Calderón–Zygmund operator applied to \(\chi n_j\), including a possible constant matrix multiplier. Its weak-\(L^1\) estimate and (4) give
\[
\left|\left\{x:
|\ell_j(D)\mathscr D(\chi n_j)(x)|>\lambda
\right\}\right|
\le\frac{Ce_j}{\lambda}
\quad(\lambda>0).
\tag{11}
\]
The constants are uniform because the symbols range over a compact smooth family.

The source of \(h_j\) lies where \(d\chi\ne0\), a positive distance from each still smaller ball. The order-\(-1\) kernel is smooth away from its origin. The \(L^1\) bound on \(v_j\) in (4) therefore yields uniform \(C^m\) bounds on \(h_j\) on such a ball, for every \(m\). Select a subsequence on which \(h_j\) converges smoothly. Equations (10)–(11) and \(\|n_j\|_1\to0\) show that \(v_j\) converges in measure.

The near parts \(g_j\) have uniformly bounded \(L^2\) norm, and their far-set complements have measure \(O(e_j^2)\). Hence convergence in measure and the \(L^2\) bound imply strong \(L^p\) convergence of \(g_j\) for every \(p<2\). Since \(\|v_j-g_j\|_1\to0\), the full \(v_j\) converge strongly in \(L^1\).

Passing to distributions in \(\mathscr Dv_j=0\) and using \(N_jv_j\to0\) in \(L^1\) gives
\[
v\in T_Q\mathcal M,\qquad \mathscr Dv=0.
\]
The injective symbol makes the normal operator \(A_Q^*A_Q\) strongly elliptic. The limit is therefore smooth. A diagonal choice of subsequence proves (7) on all relatively compact subballs. \(\square\)

This argument uses the endpoint weak-\(L^1\) estimate only to obtain convergence in measure. It does not convert that estimate into an \(L^2\) estimate.

## The remaining energy is a positive closed current

The scalar secant inequality has a current-valued version:
\[
\boxed{\Theta(P_A-P_B)\ge0.}
\tag{12}
\]
Indeed, the algebraic proof restricts the four covectors to an arbitrary complex two-plane. Unitary covariance allows any such plane, and the resulting nonnegative restrictions are exactly positivity of the \((2,2)\)-form in complex dimension three.

For the actual pencils, the accepted equality of Bedford–Taylor and classical products also applies after subtracting a constant smooth pencil. Consequently
\[
T_j=\Theta(v_j)
=e_j^{-2}\Theta(P_j-Q_j)
\tag{13}
\]
is a positive closed \((2,2)\)-current, with locally \(L^1\) coefficients. Its trace mass on \(B_1\) is fixed by (2). Positive-current compactness gives, after another subsequence,
\[
T_j\rightharpoonup T
\]
on compact subballs.

**Proposition.** There is a positive closed \((2,2)\)-current \(\mathcal D\) such that
\[
\boxed{T=\Theta(v)+\mathcal D.}
\tag{14}
\]

**Proof.** The convergence in measure in (7) gives, after a further subsequence, almost-everywhere convergence \(v_j\to v\). Therefore \(\Theta(v_j)\to\Theta(v)\) almost everywhere. For each nonnegative test \((1,1)\)-form, positivity (12) and Fatou's lemma show
\[
T\ge\Theta(v).
\]
The smooth field \(v\) is closed, so \(\Theta(v)\) is closed. The same is true of \(T\). Their difference is the asserted positive closed current. \(\square\)

The current \(\mathcal D\) need not be singular with respect to ambient volume merely because it is a concentration defect. A sequence of increasingly tall, increasingly numerous spikes can produce an absolutely continuous weak limit while converging to zero in measure. No assertion about the measure class of \(\mathcal D\) is needed or proved.

There is also no assertion here that \(\mathcal D\) is the blowup of a global current in the \(c_2\)-ray. The comparison pencils \(Q_j\) are local constant forms, and the normalization in (2) is local.

## The exact zero-defect implication

Suppose that \(\mathcal D=0\) for the sequence under consideration. Choose constant pencils \(Q'_j\in\mathcal M\) by recentering in a smooth chart:
\[
Q'_j=Q_j+e_jv(0)+o(e_j).
\tag{15}
\]
The tangent vector \(v(0)\) is transferred to \(T_{Q_j}\mathcal M\) through a smooth tangent identification; its error is included in \(o(e_j)\). Put \(a_j=(Q'_j-Q_j)/e_j\to v(0)\). The quadratic identity
\[
\Theta(v_j-a_j)
=\Theta(v_j)-2B_\Theta(v_j,a_j)+\Theta(a_j)
\tag{16}
\]
and strong \(L^1\) convergence of \(v_j\) show that
\[
\Theta(v_j-a_j)\rightharpoonup\Theta(v-v(0)).
\tag{17}
\]
Both sides in (17) are positive currents. Since the limit is smooth, their trace masses converge on each smaller ball. Interior estimates for the smooth tangent solution now give
\[
\lim_{j\to\infty}
\frac{\fint_{B_\theta}q(P_j-Q'_j)}{e_j^2}
=\fint_{B_\theta}q(v-v(0))
\le C\theta^2
\quad(0<\theta<1/4).
\tag{18}
\]

Thus the following is sufficient to complete the all-cone epsilon theorem:

> Every admissible small-excess sequence (2) with nondegenerate limiting target has zero current \(\mathcal D\) in (14).

With that assertion, (18) gives uniform small-excess decay by contradiction, exactly as in [the conditioned calibration note](quotient-null-pencil-calibration.md), but without any whole-ball conditioning assumption. Iteration would yield smoothness near almost every nonzero carrier point of the actual pencil, because the actual mixed-growth estimate already makes the initial excess small there.

Equivalently, it is enough to prove local uniform integrability of the nonnegative normalized densities
\[
\frac{q(P_j-Q_j)}{e_j^2}.
\tag{19}
\]
Convergence in measure from (7) would then give \(L^1\) convergence by Vitali's theorem. The issue is a uniform estimate for these normalized densities, not merely the fact that each density is integrable.

## Why the current estimates do not yet prove zero defect

The Bedford–Taylor/classical equality identifies the energy current of each individual pencil. It does not itself give second-order continuity after division by \(e_j^2\). In particular, (6) only says
\[
\int_{\{|P_j-Q_j|>\delta\}}|P_j-Q_j|
\le Ce_j^2.
\tag{20}
\]
After division by \(e_j\), this tail disappears from the linearized field. After division by \(e_j^2\), its energy can still be of order one. The closedness of the resulting defect, established above, supplies extra structure but does not alone force it to vanish.

The full-pencil fractional estimate also has a normalization issue. For an actual fixed pencil \(P\), center \(x_0\), radius \(r\), and
\[
v_r(x)=\frac{P(x_0+rx)-Q}{e_r},
\]
the exact scaling is
\[
\iint_{B_1^2}\frac{q(v_r(x)-v_r(y))}{|x-y|^{6+2s}}\,dx\,dy
=\frac{r^{2s-6}}{e_r^2}
\iint_{B_r(x_0)^2}
\frac{q(P(x)-P(y))}{|x-y|^{6+2s}}\,dx\,dy.
\tag{21}
\]
Finiteness of the integral on the right, and its absolute continuity as \(r\to0\), do not bound the normalized expression. The proved estimate gives no relation that compensates for the factor \(r^{2s-6}/e_r^2\).

There is a relevant endpoint compensation theorem, but its hypothesis is stronger than the available one. [Guerra–Raiţă–Schrecker, Appendix B, Theorem B.1 and Corollary B.3](https://arxiv.org/pdf/2112.10657#page=52), obtain uniform integrability for a nonnegative quadratic null Lagrangian under a full \(L^2\) bound on its argument and a suitable negative-Sobolev bound on its differential constraint. Here \(g_j\) has the \(L^2\) bound but is not closed; \(v_j\) is closed but need not be \(L^2\). From (4), the error in the equation for \(g_j\) is only the derivative of an \(L^1\)-small tail, which does not supply the required negative-Sobolev control above exponent two. Thus that theorem cannot presently be applied to remove \(\mathcal D\).

The proven bridge is consequently the smooth tangent limit and the positive closed defect decomposition (14). The missing bridge is the vanishing of that defect for the actual cone and current family. No smooth open patch for the residual pencil is asserted by this note.

## Thirty-fourth-batch continuation

The [amplitude-escape theorem](quotient-null-pencil-amplitude-escape.md) removes this defect on a whole ball whenever the actual full pencil amplitude is bounded there. No lower conditioning bound is needed: closed-form primitives give compensated compactness of the normalized quadratic products. Thus a nonzero defect requires amplitude escape, rather than angular degeneracy alone. This is conditional regularity; an actual bounded-amplitude ball has not been proved to exist. The uniform \(Cr^2\) mass bound for the positive closed defect does not give a uniform Hölder constant after excess normalization.

## Thirty-sixth-batch continuation

The [actual zero-defect theorem](quotient-null-actual-zero-defect.md) removes the positive closed concentration defect at the actual fractional-rate blowup scales, without an amplitude bound or a preexisting regular ball. A scalar-potential parametrix gives \(P_j-Q_j=h_j+dd^c\psi_j\) with source mass \(O(m_j)\), where \(m_j=e_j^2\). Positive-current monotonicity and the rescaled Hölder estimate give \(\sup I_2|dd^c\psi_j|\le C m_j^{1/3}\log^{4/3}(1/m_j)\to0\). Dual pairing then makes \(\int|\psi_j||dd^c\psi_j|=o(m_j)\); the exact Bedford–Taylor quadratic identity gives \(D=0\). Positivity yields local L1 convergence of the entire normalized quadratic current and its energy. Uniform excess decay and an initial open regularity patch remain unproved. [Endpoint truncation](quotient-null-endpoint-truncation.md) and the [full calibration-boundary estimate](quotient-null-concentration-potential.md) are separate retained results; the [closed buffer](quotient-null-pencil-closed-buffer.md) by itself has insufficient normalized error control.
