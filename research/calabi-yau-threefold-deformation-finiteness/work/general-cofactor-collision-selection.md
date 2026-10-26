# Cofactor mass and spectral collision

Date: 2026-10-25. Status: derived an unconditional cofactor-mass bound for spectral collisions, global weighted estimates for a smooth cofactor density, and precise weighted compactness under a trace moment. An exact local flat Ricci-flat model shows that spectral Chern charge has no intrinsic curvature cost. Independent mathematical review remains pending. No global holomorphic projector, rational selector, or trace bound has been obtained.

## Result

Let \(X\) be a compact Calabi–Yau threefold, let \(\alpha\) be nef of numerical dimension two, and let \(g_t\) be the Ricci-flat Kähler metric in \(\alpha+tH\), for a fixed Kähler class \(H\). Fix a Ricci-flat background \(g_0\), and set
\[
\mu=dV_0/V_0,\qquad
h_t=g_0^{-1}g_t,\qquad
0<\lambda_1\le\lambda_2\le\lambda_3,\qquad
d_t=\det h_t=V_t/V_0\asymp t.
\tag{1}
\]
Write
\[
T_t=\operatorname{tr}h_t,\qquad
S_t=\operatorname{adj}(h_t),\qquad
s_t=\operatorname{tr}S_t,\qquad
Q_t=S_t/s_t.
\tag{2}
\]
The tensor \(Q_t\) is globally smooth, positive definite, and trace one, including at eigenvalue collisions. It is not a projection.

For every fixed \(0<\delta\le1\), define the relative collision region
\[
\mathcal C_{t,\delta}=\{\lambda_1\ge\delta\lambda_2\}.
\]
Then
\[
\boxed{
\int_{\mathcal C_{t,\delta}}s_t\,d\mu=O_\delta(\sqrt t).
}
\tag{3}
\]
This is an estimate for the actual compact Ricci-flat path, with no trace-integrability hypothesis, no curvature bound, and no global lower bound for \(\lambda_2\). The measure \(s_t\,d\mu\) is the fixed-background trace measure of \(\omega_t^2/2\), up to the normalization \(V_0\).

Its total mass has a positive limit:
\[
\int_Xs_t\,d\mu
=\frac{(\alpha+tH)^2[\omega_0]}{2V_0}
\longrightarrow
M_0:=\frac{\alpha^2[\omega_0]}{2V_0}>0.
\tag{4}
\]
Thus a fixed relative collision region carries a vanishing fraction of the degree-two cohomological mass. In the proportional-square residual, the limiting class of \(\omega_t^2/2\) is \(\kappa c_2(X)/2\).

The estimate does not bound the ordinary volume of the collision region or the derivative energy of a line projection there.

## Compact cohomological mass

The trace also has a uniform integral bound:
\[
\int_XT_t\,d\mu
=\frac{(\alpha+tH)[\omega_0]^2}{2V_0}\le C_1.
\tag{5}
\]
The eigenvalues of \(S_t\) are
\[
\lambda_2\lambda_3,\quad
\lambda_1\lambda_3,\quad
\lambda_1\lambda_2.
\]
In particular,
\[
\operatorname{tr}(Q_t-Q_t^2)
=\frac{2d_tT_t}{s_t^2},
\qquad
0\le\operatorname{tr}(Q_t-Q_t^2)\le\frac23.
\tag{6}
\]
Cauchy–Schwarz, with the fixed probability measure, gives
\[
\begin{aligned}
\int_Xs_t\operatorname{tr}(Q_t-Q_t^2)\,d\mu
&=\sqrt{2d_t}\int_X
\sqrt{T_t}\sqrt{\operatorname{tr}(Q_t-Q_t^2)}\,d\mu\\
&\le
\left(2d_t\int_XT_t\,d\mu\right)^{1/2}
\left(\int_X\operatorname{tr}(Q_t-Q_t^2)\,d\mu\right)^{1/2}\\
&=O(\sqrt t).
\end{aligned}
\tag{7}
\]
On \(\mathcal C_{t,\delta}\), the largest eigenvalue \(q_{\max}\) of \(Q_t\) satisfies
\[
q_{\max}
=\frac{\lambda_2\lambda_3}{s_t}
\le\frac1{1+\delta}.
\]
Since \(\operatorname{tr}Q_t^2\le q_{\max}\operatorname{tr}Q_t=q_{\max}\),
\[
\operatorname{tr}(Q_t-Q_t^2)\ge\frac{\delta}{1+\delta}.
\]
Equation (3) follows from (7).

There is also a direct rank-one approximation. Choose a measurable projection \(P_t\) onto a smallest eigendirection, including an arbitrary measurable choice at multiplicity points, and put
\[
\rho_t=\lambda_2\lambda_3.
\]
Then \(S_t-\rho_tP_t\) is positive semidefinite and
\[
\begin{aligned}
\|S_t-\rho_tP_t\|_{\mathrm{tr}}
&=\lambda_1\lambda_3+\lambda_1\lambda_2\\
&\le2\sqrt{d_t\lambda_3}\le2\sqrt{d_tT_t}.
\end{aligned}
\]
The middle inequality uses \(\lambda_1^2\lambda_3\le d_t\). Consequently,
\[
\boxed{\|S_t-\rho_tP_t\|_{L^1(\mu)}=O(\sqrt t).}
\tag{8}
\]
This does not, without additional compactness, make a weak limit of \(S_t\) rank one: rapidly varying rank-one directions can have a higher-rank average.

## Noncollapse in cofactor mass

The low-second-eigenvalue region satisfies a different unconditional estimate. Since
\[
s_t=\lambda_1\lambda_2+\lambda_1\lambda_3+\lambda_2\lambda_3
\le3\lambda_2T_t,
\]
equation (5) implies
\[
\boxed{\int_{\{\lambda_2<a\}}s_t\,d\mu\le3C_1a.}
\tag{9}
\]
Thus the positive mass in (4) cannot be carried entirely by regions where the second eigenvalue tends uniformly to zero.

If, in addition, \(T_t\) is uniformly bounded in \(L^p(\mu)\) for some \(p>2\), then \(s_t\le T_t^2/3\) gives
\[
\int_{\{T_t>M\}}s_t\,d\mu\le C M^{2-p}.
\tag{10}
\]
Choose fixed \(a>0\) small and \(M\) large. Equations (4), (9), and (10) show that, for all sufficiently small \(t\),
\[
G_t(a,M)=\{\lambda_2\ge a,\ T_t\le M\}
\]
carries at least \(M_0/2\) cofactor mass. Its ordinary \(\mu\)-volume is at least \(3M_0/(2M^2)\). On it,
\[
\frac{d_t}{M^2}\le\lambda_1\le\frac{d_t}{a^2},
\qquad
a\le\lambda_2\le\lambda_3\le M.
\tag{11}
\]
Hence a fixed positive amount of background volume has exactly one eigenvalue of order \(t\) and two uniformly nondegenerate eigenvalues.

The sets \(G_t(a,M)\) may move, and (11) supplies no derivative bound on them. It is a quantitative measure statement, not a common regular coordinate chart.

## Smooth cofactor density energy

The cofactor density permits a global version of the one-sided estimates without choosing an eigenline. Let
\[
B_t=D_t'-D_0'=h_t^{-1}D_0'h_t,\qquad
e_t=\operatorname{tr}(h_t^{-1})=s_t/d_t.
\]
The [integrated identity-map estimate](general-projector-energy-selection.md) gives a nonnegative angular energy \(\mathscr A_t\) with
\[
\int_X\mathscr A_t\,dV_t\le C.
\tag{12}
\]
At a point choose a \(g_0\)-unitary eigenframe, write \(q_a=(e_t\lambda_a)^{-1}\), and set
\[
m_i=\sum_aq_a(B_i)^a_a.
\]
Its variance expression is
\[
\mathscr A_t=\sum_i\lambda_i^{-1}
\left[
\sum_aq_a\sum_b|(B_i)^b_a|^2-|m_i|^2
\right].
\tag{13}
\]
The bracket equals
\[
\sum_aq_a\sum_b|(B_i)^b_a-\delta_{ab}m_i|^2.
\]

The exact derivative formula is
\[
D_0'Q_t=-B_tQ_t+mQ_t,\qquad
\bar\partial Q_t=(D_0'Q_t)^*.
\tag{14}
\]
Therefore the one-sided tensor
\[
\mathcal R_t=(I-Q_t)\bar\partial Q_t
\]
has coefficients
\[
|(\mathcal R_i)^a_b|
=q_a(1-q_a)\,
|(B_i)^b_a-\delta_{ab}m_i|.
\tag{15}
\]
The identity
\[
q_a(1-q_a)=\frac{d_t(T_t-\lambda_a)}{s_t^2}
\tag{16}
\]
and (13) imply, pointwise,
\[
\left(\frac{s_t}{T_t}\right)^2|\mathcal R_t|_{g_0}^2
\le d_t\mathscr A_t.
\]
Integrating against \(\mu\) proves the global estimate
\[
\boxed{
\int_X\left(\frac{s_t}{T_t}\right)^2
|(I-Q_t)\bar\partial Q_t|_{g_0}^2\,d\mu\le C.
}
\tag{17}
\]
No spectral gap set occurs in this formula. The same coefficient calculation gives
\[
|\mathcal R_t|_{g_0}
\le C\frac{T_t}{s_t^2}|d_tB_t|_{g_0}.
\tag{18}
\]

Now impose the full-\(\mathrm{SU}_3\), proportional-square hypotheses used in the [fifth-moment estimate](general-trace-moment-foliation.md). Under a uniform \(L^5\) trace bound, that estimate gives \(\|d_tB_t\|_{L^1}=O(\sqrt t)\), and hence
\[
\boxed{
\int_X\frac{s_t^2}{T_t}
|(I-Q_t)\bar\partial Q_t|_{g_0}\,d\mu=O(\sqrt t).
}
\tag{19}
\]
More generally its scalar little-o moment condition gives convergence to zero here.

Both weights in (17)–(19) degenerate when the cofactor density or the second eigenvalue becomes small. These estimates do not supply the unweighted Sobolev bound or the degree identity required by the earlier holomorphic-projection extraction theorem.

## Conditional current and direction compactness

Suppose \(T_t\) is uniformly bounded in \(L^p(\mu)\) for some \(p>3\). This assumption is still not proved in the residual.

Write
\[
\omega_t=\theta_\alpha+t\omega_H+dd^c\phi_t
\]
with normalized global potentials. The fixed-background trace equation and elliptic regularity bound \(\phi_t\) in \(W^{2,p}\). Since \(p>3\) in real dimension six, a subsequence converges uniformly. Let \(\beta\) be the limiting closed positive form, with \(L^p\) coefficients and class \(\alpha\).

Local uniform convergence of the plurisubharmonic potentials gives convergence of their Bedford–Taylor products. In particular,
\[
\omega_t^2\longrightarrow\beta^2,\qquad
\omega_t^3\longrightarrow\beta^3=0.
\tag{20}
\]
See [Bedford–Taylor, *A new capacity for plurisubharmonic functions*](https://www.math.stonybrook.edu/~ebedford/PapersForM655/BTNewCapacity.pdf) for the local product continuity used here. Because the limit potential is \(W^{2,p}\) and \(p>3\), smooth approximation also identifies these products with the ordinary coefficient wedges. Thus \(\beta\) has rank at most two almost everywhere.

The cofactor tensors are bounded in \(L^{p/2}\). Equation (20) identifies their weak limit as
\[
S_t\rightharpoonup S=\operatorname{adj}_{g_0}(\beta)
\quad\text{in }L^{p/2}.
\tag{21}
\]
It has rank at most one almost everywhere. Write \(S=\rho P\), where \(P\) is its rank-one orthogonal direction on \(\{\rho>0\}\), and choose an arbitrary measurable rank-one projection where \(\rho=0\).

Since \(I-P\) is bounded, weak \(L^{p/2}\) convergence gives
\[
\int_X\operatorname{tr}((I-P)S_t)\,d\mu
\longrightarrow
\int_X\operatorname{tr}((I-P)S)\,d\mu=0.
\]
The positivity \(S_t\ge\rho_tP_t\) from (8), and the identity
\[
|P_t-P|_{\mathrm{HS}}^2=2(1-\operatorname{tr}(P_tP)),
\]
therefore imply
\[
\boxed{
\int_X\rho_t|P_t-P|_{\mathrm{HS}}^2\,d\mu\longrightarrow0.
}
\tag{22}
\]
Also \(\rho_t\rightharpoonup\rho\), since \(s_t-\rho_t\to0\) in \(L^1\). Thus the direction of the actual smallest eigenspace converges strongly in its cofactor weight. The total limiting weight is positive by (4), so \(\beta\) has rank two on a set of positive measure.

No unweighted convergence is asserted on the zero-density set. The tensor \(P\) has not been shown to lie in \(W^{1,2}\) or to define a coherent subsheaf. The divergent-degree example in the preceding note already shows why strong directional convergence and a vanishing one-sided defect cannot replace the missing derivative control.

There is an exact polynomial identity which displays this issue. As endomorphism-valued tensors,
\[
\bar\partial S_t=-S_tB_t^*,\qquad
(s_tI-S_t)\bar\partial S_t=-d_t(T_tI-h_t)B_t^*.
\tag{23}
\]
After writing \(S_t=s_tQ_t\), the left side contains both
\[
s_t^2(I-Q_t)\bar\partial Q_t
\quad\text{and}\quad
s_t(\bar\partial s_t)(I-Q_t)Q_t.
\]
The second term is present for every \(t>0\). Small idempotency defect in (7) does not control its product with the density derivative. A nonlinear distributional limit of (23) is therefore not claimed.

## Flat spectral charge

Intrinsic curvature cannot by itself pay for a comparison-metric eigenline collision. The following is an exact local Ricci-flat example, distinct from a compact linear cohomology path.

On a small ball in \(\mathbf C^3\), with Euclidean reference metric, put
\[
a=1-\varepsilon z_1/2,\qquad
F_\varepsilon(z_1,z_2)=
\left(\frac{z_1}{a},\,z_2a^2\right).
\]
Choose the ball and a nonzero real \(\varepsilon\) so \(a\ne0\). Then
\[
JF_\varepsilon=
\begin{pmatrix}
a^{-2}&0\\
-\varepsilon z_2a&a^2
\end{pmatrix},
\qquad
\det JF_\varepsilon=1.
\tag{24}
\]
Define
\[
g_t=\sqrt t\,F_\varepsilon^*g_{\mathbf C^2}+|dz_3|^2.
\tag{25}
\]
It is the pullback of a constant flat metric, so
\[
\operatorname{Rm}(g_t)=0,\qquad
\det g_t=t,\qquad
\operatorname{tr}_{g_{\rm Eucl}}g_t\le C
\]
on a fixed smaller ball.

For small \(t\), the two eigenvalues of the first block are the smallest ones. Equal singular values of \(JF_\varepsilon\), whose determinant is one, mean \(JF_\varepsilon\) is unitary. By (24), this is equivalent to
\[
z_2=0,\qquad |1-\varepsilon z_1/2|=1.
\tag{26}
\]
The crossing set, after taking the product with the \(z_3\) coordinate, has real codimension three and is not complex analytic.

Near the origin,
\[
JF_\varepsilon^*JF_\varepsilon
=
I+\varepsilon
\begin{pmatrix}
2\operatorname{Re}z_1&-\bar z_2\\
-z_2&-2\operatorname{Re}z_1
\end{pmatrix}
+O(\varepsilon^2|z|^2).
\tag{27}
\]
On a small normal linking sphere in the three real coordinates
\((\operatorname{Re}z_1,\operatorname{Re}z_2,\operatorname{Im}z_2)\), the traceless linear term is an invertible real linear parametrization of the Pauli matrices. Its smaller-eigenvalue line is the Hopf line over \(S^2\), with first Chern number \(\pm1\). The higher-order term preserves the gap on a sufficiently small sphere, so the same charge holds for (27). The line cannot extend continuously through the enclosed crossing.

The limit of (25) is \(\beta=|dz_3|^2\), with \(\operatorname{adj}\beta=0\). Thus nontrivial spectral topology can occur at zero ambient curvature cost precisely in a zero-cofactor limit region. Fixed analytic-set nonconcentration also does not address the real-codimension-three set (26).

This example is local and has a \(\sqrt t\) dependence in two directions. It is not asserted to occur on the compact numerical-dimension-two ray above. It rules out a local curvature-energy quantization argument for these spectral charges.

## Remaining geometric requirement

The compact path now gives unconditional control of how much degree-two mass can lie near relative collisions, and a trace moment identifies the limiting direction in that mass. The obstruction is not that all of the nonzero \(\alpha^2\) class could disappear into collisions: (3), (4), and (9) exclude that.

What is still missing is control of the degree and the unweighted derivative when this direction is extended through its zero-density or collision region. The flat model shows that such control cannot follow from ambient curvature energy alone. It must use an additional global interaction between the cofactor current, the fixed holomorphic tangent bundle, and the compact cohomology path. No such extension bound or rational selector is proved here.

Continuation (2026-10-27): the [cofactor extension theorem](general-cofactor-global-extension.md) removes the transverse lower bound from the determinant step. A closed positive directed current in Lʳ, r>2, has zero line-determinant degree even on an arbitrary zero-density set. It also supplies a compact Kummer product with divergent trace moments and a smooth cofactor limit. Global holomorphic continuation and cofactor integrability remain substantive requirements; weighted direction convergence alone does not give them.
