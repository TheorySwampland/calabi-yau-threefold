# Vanishing concentration defect at actual blowup scales

Date: 2026-10-16. Status: proved vanishing of the normalized quadratic-current defect for the actual fractional-rate blowups. Positive-current mass monotonicity makes the residual potential pairing small; an exact Bedford–Taylor identity then gives the conclusion directly. No smooth ball or essential amplitude bound is assumed. The endpoint truncation and its calibration-boundary estimate are separate results. The later excess-decay iteration and the existence of an open regularity patch remain separate steps.

## Actual sequence and conclusion

Use the fixed full cone \(\overline{\mathcal M}\) and \(K>3/2\) from [the null-Lagrangian construction](quotient-null-pencil-null-lagrangian.md). For a coefficient triple \(Z=(U,V,C)\), put
\[
\Theta(Z)=-K(U\wedge U+V\wedge V)-C\wedge C-U\wedge V,
\qquad q(Z)\,dV_0=\Theta(Z)\wedge h_0,
\tag{1}
\]
and denote its symmetric polarization by \(B_\Theta\). All coefficient norms and traces use fixed Euclidean coordinates on \(\mathbf C^3\). Work on fixed nested balls; the outer one is denoted by \(B_1\), and all conclusions concern compact subsets of its interior.

Let
\[
P_j=(U_j,V_j,C_j),\qquad dP_j=0,\qquad
P_j(x)\in\mathcal M\cup\{0\}\quad\text{a.e.},
\tag{2}
\]
be rescalings of the actual pencil, with its established classical Bedford–Taylor product identities. Let \(Q_j\to Q\in\mathcal M\) be constant nondegenerate conic values, and put
\[
m_j=\int_{B_1}q(P_j-Q_j)\,dV_0=e_j^2\longrightarrow0.
\tag{3}
\]
Changing the normalization in (3) from an integral to a ball average only changes fixed constants. Omit indices with \(m_j=0\), since strict secant positivity makes \(P_j=Q_j\) almost everywhere there.

Assume the positive current \(S_j=U_j+V_j\) has a local \(C^\alpha\) potential, with rescaled seminorm bounded by \(H_j\ge1\), and
\[
0<\alpha\le1,\qquad
\log H_j\le C\bigl(1+\log(1/m_j)\bigr).
\tag{4}
\]
The actual blowup sequences at almost every nonzero carrier point satisfy (4). Indeed, at a fixed such point \(x_0\), take \(Q_j=P(x_0)\), spatial radii \(\rho_j\downarrow0\), and coefficient fields \(P_j(x)=P(x_0+\rho_jx)\). For any fixed \(0<s<\alpha/2\), the accepted fractional estimate gives
\[
m_j\le C_{x_0,s}\rho_j^{2s},\qquad
H_j\le C(1+\rho_j^{\alpha-2}).
\tag{5}
\]
The first inequality implies
\[
\boxed{\displaystyle
\log(1/\rho_j)
\le\frac{\log C_{x_0,s}+\log(1/m_j)}{2s},}
\tag{6}
\]
which gives (4) in precisely the required direction.

**Theorem.** After passage to a subsequence, the normalized fields
\[
v_j=\frac{P_j-Q_j}{e_j}
\]
converge in measure and in \(L^1_{\mathrm{loc}}\) to a smooth closed field
\[
v(x)\in T_Q\mathcal M.
\tag{7}
\]
The full quadratic currents satisfy
\[
\boxed{\displaystyle
\frac{\Theta(P_j-Q_j)}{m_j}\longrightarrow\Theta(v)
\quad\text{in distributions and in }L^1_{\mathrm{loc}}.}
\tag{8}
\]
In particular,
\[
q(v_j)\longrightarrow q(v)
\quad\text{in }L^1_{\mathrm{loc}},
\tag{9}
\]
and the positive closed concentration defect in [the defect decomposition](quotient-null-pencil-defect.md) vanishes.

The theorem concerns actual sequences satisfying (4), rather than all abstract \(L^1\) closed-cone sequences. The logarithmic bound permits the Hölder seminorms to diverge under spatial rescaling.

## A small normal source and an exact potential decomposition

Let \(N_j\) be Euclidean orthogonal projection onto the normal space of \(\mathcal M\) at \(Q_j\). The all-cone relative coercivity and the local quadratic graph of the cone give
\[
\begin{gathered}
\|P_j-Q_j\|_{L^1(B_1)}\le Ce_j,\\
\|N_j(P_j-Q_j)\|_{L^1(B_1)}\le Cm_j,\\
\int_{\{|P_j-Q_j|>1\}}|P_j-Q_j|\,dV_0\le Cm_j.
\end{gathered}
\tag{10}
\]
All constants are uniform because the \(Q_j\) range in a compact nondegenerate set. For the normal estimate, near \(Q_j\) use
\[
|N_j(P-Q_j)|\le C|P-Q_j|^2;
\]
away from that neighborhood use the linear part of the mixed coercivity. This includes the zero value of the actual pencil.

The [second-order potential parametrix](quotient-null-endpoint-truncation.md#the-second-order-normal-parametrix) supplies, on smaller fixed balls,
\[
\boxed{\displaystyle
P_j-Q_j=h_j+r_j,
\qquad r_j=dd^c\psi_j,
\qquad \psi_j=\mathcal K_j*n_j,}
\tag{11}
\]
where
\[
\|n_j\|_{L^1}\le Cm_j,\qquad
\|h_j\|_{C^k}\le C_ke_j.
\tag{12}
\]
The sources have support in a fixed larger compact region. The kernels \(\mathcal K_j\) are uniformly smooth homogeneous kernels of order \(-2\). Both \(h_j\) and \(r_j\) are exactly closed coefficient triples. In particular, (11) is obtained at the scalar-potential level; closedness is not inferred merely by projecting a first-order field parametrix.

The construction uses the elliptic second-order operator
\[
\mathcal A_j=N_j\circ dd^c
\]
on triples of scalar potentials. Its real symbol is injective: a nonzero \(dd^c\) symbol value is a closed-form wave-cone value, while tangent positivity of \(q\) excludes such a nonzero value in \(T_{Q_j}\mathcal M\). A left inverse of order \(-2\), applied after a fixed cutoff, gives (11). The cutoff commutator contributes the smooth potential whose \(dd^c\) is \(h_j\).

Calderón–Zygmund weak type gives
\[
|\{|r_j|>t\}|\le Cm_j/t.
\tag{13}
\]
The actual far tail in (10) improves this to
\[
\|r_j\|_{L^1_{\mathrm{loc}}}
\le Cm_jL_j=o(e_j),
\qquad L_j=1+\log(1/m_j).
\tag{14}
\]
Indeed, for large \(j\), \(|r_j|>2\) implies \(|P_j-Q_j|>1\) and \(|r_j|\le2|P_j-Q_j|\); (10) bounds that tail by \(Cm_j\). Integrating (13) between levels \(m_j\) and \(2\), and using the volume bound below \(m_j\), proves (14).

By (12), a subsequence of \(h_j/e_j\) converges smoothly on compact subsets to a smooth closed field \(v\). Equations (11) and (14) give \(v_j\to v\) in local \(L^1\) and in measure. Finally, \(N_jv_j\to0\) in \(L^1\) by (10), so \(v\in T_Q\mathcal M\). This proves (7) without a preexisting regularity patch.

## Positive-current interpolation and the small potential pairing

Here are the scales in the [complete concentration-potential argument](quotient-null-concentration-potential.md). On every fixed interior region set
\[
M_j=Cm_jL_j,\qquad R_j=M_j^{1/6},\qquad A_j=M_j^{1/3},
\tag{15}
\]
with the fixed constant large enough to dominate (14) on a slightly larger region. The actual positive closed current used in the estimate is
\[
S_j=U_j+V_j,\qquad \mu_j=S_j\wedge h_0^2.
\]
The residual \(r_j\) is not positive. The boundedness of \(Q_j+h_j\) and coefficient domination by \(S_j\) give
\[
|r_j|\,dV_0\le C\mu_j+C\,dV_0,
\qquad \mu_j\le C(|r_j|+1)\,dV_0.
\tag{16}
\]
For all centers in a fixed inner region, (14) gives
\[
\mu_j(B_R(x))\le C(R^6+M_j).
\]
Positive-current trace-mass monotonicity, applied to \(S_j\), yields
\[
\int_{B_t(x)}|r_j|
\le Ct^4(R^2+M_j/R^4)+Ct^6
\quad(0<t\le R).
\tag{17}
\]
For large \(j\), \(R=R_j\) is smaller than every fixed margin. Thus
\[
\int_{B_t(x)}|r_j|\le CA_jt^4
\quad(0<t\le R_j).
\tag{18}
\]
This is the source of the small coefficient \(M_j^{1/3}\).

The actual Hölder potential also gives
\[
\int_{B_t(x)}|r_j|\le CH_jt^{4+\alpha}.
\tag{19}
\]
For a fixed compact interior set \(E\), put \(\nu_j=\mathbf1_E|r_j|\,dV_0\). Split the Newton potential integral at
\[
\delta_j=(A_j/H_j)^{1/\alpha}\le R_j
\]
and at \(R_j\). Use (19) below \(\delta_j\), (18) between \(\delta_j\) and \(R_j\), and the mass bound \(M_j\) above \(R_j\). For centers outside a fixed neighborhood of \(E\), use their positive distance from \(E\). This proves the global bound
\[
\begin{aligned}
\beta_j:=\sup_{x\in\mathbf R^6}
\int\frac{d\nu_j(y)}{|x-y|^4}
&\le CM_j^{1/3}
\bigl(1+\log H_j+|\log M_j|\bigr)\\
&\le Cm_j^{1/3}L_j^{4/3}\longrightarrow0.
\end{aligned}
\tag{20}
\]
The last inequality uses (4). Constants depend on \(\alpha\), fixed margins, and a compact nondegenerate range for the \(Q_j\), but not on \(j\).

Since \(|\psi_j|\le CI_2|n_j|\), Fubini and (12) now give
\[
\boxed{\displaystyle
\int_E|\psi_j||r_j|
\le C\int I_2\nu_j\,|n_j|
\le Cm_j\beta_j=o(m_j).}
\tag{21}
\]
A smooth order-minus-two kernel correction would add only \(Cm_jM_j\). Neither (20) nor (21) uses the endpoint truncation.

## The exact quadratic-current identity

The potential \(\psi_j\) has a local continuous representative. Indeed, its \(dd^c\) is the actual Hölder-potential pencil minus smooth closed forms, so its difference from corresponding local continuous potentials is pluriharmonic.

Every wedge product of two components of \(r_j\) is both a locally integrable classical form and its Bedford–Taylor product. To see this, expand
\[
r_j=P_j-(Q_j+h_j).
\]
Products of actual pencil components have the established classical Bedford–Taylor identification, products with a smooth form are classical, and products of two smooth forms are smooth. Bilinearity proves the claim. It does not assert that arbitrary absolutely continuous currents have classical wedge products, or that \(|r_j|^2\) is integrable.

Write \(r_j=(r_{j,U},r_{j,V},r_{j,C})\) and likewise for \(\psi_j\). Define the \((1,1)\)-current
\[
\Xi_j
=-K(\psi_{j,U}r_{j,U}+\psi_{j,V}r_{j,V})
-\psi_{j,C}r_{j,C}-\psi_{j,U}r_{j,V}.
\tag{22}
\]
The local Bedford–Taylor definition, extended bilinearly to differences of continuous plurisubharmonic potentials and smooth potentials, gives
\[
\boxed{\Theta(r_j)=dd^c\Xi_j.}
\tag{23}
\]
For example, \(dd^c(\psi_{j,U}r_{j,V})=r_{j,U}\wedge r_{j,V}\), since \(r_{j,V}\) is closed. The preceding product identification shows that (23) has the precise classical coefficient density needed here.

On any fixed compact interior set, (21) gives
\[
\|\Xi_j\|_{L^1}=o(m_j).
\tag{24}
\]
Consequently, for every compactly supported smooth test \((1,1)\)-form \(\eta\),
\[
\left|\left\langle m_j^{-1}\Theta(r_j),\eta\right\rangle\right|
=\left|m_j^{-1}\langle\Xi_j,dd^c\eta\rangle\right|
\le C_\eta m_j^{-1}\int_{\operatorname{supp}\eta}|\psi_j||r_j|
\longrightarrow0.
\tag{25}
\]
There is no positivity requirement on \(\Theta(r_j)\) in this step.

## Vanishing defect and strong energy convergence

Exact polarization of (11) gives
\[
\frac{\Theta(P_j-Q_j)}{m_j}
=\Theta(h_j/e_j)
+\frac{2B_\Theta(h_j,r_j)}{m_j}
+\frac{\Theta(r_j)}{m_j}.
\tag{26}
\]
The first term converges smoothly to \(\Theta(v)\). On every fixed compact subset, (12) and (14) give
\[
\frac{\|B_\Theta(h_j,r_j)\|_{L^1}}{m_j}
\le C\frac{e_jm_jL_j}{m_j}
=Ce_jL_j\longrightarrow0.
\tag{27}
\]
The last term tends to zero in distributions by (25). This proves the distributional assertion in (8), including testing against arbitrary smooth compactly supported \((1,1)\)-forms.

The conic secant inequality gives \(\Theta(v_j)\ge0\), hence \(q(v_j)\ge0\). By (7), \(q(v_j)\to q(v)\) in measure. Testing the distributional convergence with \(\chi h_0\), for a nonnegative compactly supported smooth \(\chi\), gives
\[
\int\chi q(v_j)\,dV_0\longrightarrow
\int\chi q(v)\,dV_0.
\tag{28}
\]
Nonnegativity, convergence in measure, and equality of the limiting integrals imply \(\chi q(v_j)\to\chi q(v)\) in \(L^1\): apply the elementary Scheffé argument along any almost-everywhere convergent subsequence. Choosing \(\chi=1\) on a given compact subset proves (9).

For a positive \((2,2)\)-form in fixed coordinates, its coefficient norm is bounded by a constant times its trace. Thus (9) makes the coefficients of \(\Theta(v_j)\) uniformly integrable on compact subsets. They converge in measure to the coefficients of \(\Theta(v)\) by (7). Vitali's criterion proves the \(L^1_{\mathrm{loc}}\) assertion in (8).

In the earlier decomposition
\[
\frac{\Theta(P_j-Q_j)}{m_j}
\rightharpoonup\Theta(v)+D,\qquad D\ge0,\quad dD=0,
\]
equation (8) therefore gives
\[
\boxed{D=0.}
\tag{29}
\]
The proof eliminates the normalized concentration mechanism at the actual scales (5), without an amplitude bound, a conditioning bound, or a flat development.

## Separate comparison result and remaining step

The [endpoint truncation theorem](quotient-null-endpoint-truncation.md) and the [localized calibration estimate](quotient-null-concentration-potential.md#the-full-localized-calibration-boundary) also construct a bounded closed comparison near \(Q\) whose complete calibration boundary term is \(o(m_j)\). They remain independent useful conclusions; the direct argument (21)-(27) does not need them.

The smooth tangent limit now has the strong energy convergence needed for recentering and excess decay. Turning this sequential statement into a uniform one-step decay theorem, tracking the rescaled Hölder constant through iteration, and proving that the resulting regularity holds on an open ball remain separate steps. None is identified here with the already proved vanishing-defect theorem.
