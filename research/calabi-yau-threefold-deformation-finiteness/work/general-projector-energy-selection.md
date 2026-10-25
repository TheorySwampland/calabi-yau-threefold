# Relative connection energy and the smallest metric eigenspace

Date: 2026-10-25. Status: derived an unconditional weighted estimate for the one-sided derivative of the smallest metric eigenspace, and a conditional curvature-to-connection estimate which makes its full one-sided derivative tend to zero. Independent mathematical review remains pending. Neither a uniform metric trace bound nor a holomorphic subsheaf has been constructed.

## Setting and result

Let \(X\) be a compact Calabi–Yau threefold, let \(\alpha\) be nef with \(\nu(\alpha)=2\), and let \(g_t\) be the Ricci-flat Kähler metric in \(k_t=\alpha+tH\), where \(H\) is Kähler and \(t\downarrow0\). Fix a Ricci-flat Kähler metric \(g_0\), independently of this parameter. Write

\[
\mu=\frac{dV_0}{V_0},\qquad
h_t=g_0^{-1}g_t,\qquad
0<\lambda_1\le\lambda_2\le\lambda_3,\qquad
d_t=\det h_t=\frac{V_t}{V_0}\asymp t.
\tag{1}
\]

The determinant is spatially constant because both metrics have the same normalized holomorphic volume form. The eigenvalues and all norms below are relative to \(g_0\), unless indicated otherwise.

For fixed \(0<\delta<1\), put

\[
\Omega_{t,\delta}=\{\lambda_1<\delta\lambda_2\}.
\]

On this open set, let \(P_t\) be the orthogonal projection onto the simple smallest eigenspace, and set

\[
Q_t=I-P_t,\qquad
\mathcal B_t=Q_t\bar\partial P_t
=Q_t\bar\partial P_tP_t.
\tag{2}
\]

This is the one-sided derivative appearing in the weakly holomorphic subbundle equation. If \(v_1\) is any local \(g_0\)-unit section of the eigenline, then

\[
\boxed{
\int_{\Omega_{t,\delta}}\lambda_2^2|\mathcal B_t|_{g_0}^2\,d\mu\le C_\delta,
\qquad
\int_{\Omega_{t,\delta}}\lambda_2^5
|\mathcal B_t(\bar v_1)|_{g_0}^2\,d\mu\le C_\delta t.
}
\tag{3}
\]

The second expression is independent of the phase chosen for \(v_1\). No smooth limit chart, curvature bound, or bound on the metric trace is assumed. In particular, on the part of this set where \(\lambda_2\ge a>0\), the full one-sided derivative is bounded in \(L^2\), and its component in the eigenline direction tends to zero in \(L^2\).

There is a stronger conditional statement in the actual residual setting

\[
\alpha^2=\kappa c_2(X),\qquad \kappa>0,
\qquad \operatorname{Hol}^0(g_0)=\mathrm{SU}_3.
\tag{4}
\]

Put \(T_t=\operatorname{tr}_{g_0}g_t\) and

\[
J_t=\int_X T_t^5\,|\operatorname{Rm}(g_t)|_{g_t}^2\,d\mu.
\tag{5}
\]

If \(tJ_t\to0\), then, for every fixed \(a>0\),

\[
\boxed{
\|\mathcal B_t\|_{L^2(\Omega_{t,\delta}\cap\{\lambda_2\ge a\},g_0,\mu)}
\longrightarrow0.
}
\tag{6}
\]

A uniform upper bound for \(T_t\) implies the hypothesis in (6), and gives the rate \(O(\sqrt t)\). A separate elliptic estimate below shows that a uniform \(L^{15}(\mu)\) bound for \(T_t\) already gives the same \(L^2\) conclusion and rate. Neither trace bound is proved here. The unconditional estimate (3) does not use (4), while the bridge (6) uses both the Chern-null curvature energy and full holonomy.

## Integrated Chern–Lu identity

Consider the holomorphic identity section

\[
u=\operatorname{id}\in
\operatorname{Hom}((T_X,g_t),(T_X,g_0)),
\qquad e_t=|u|^2=\operatorname{tr}_{g_t}g_0.
\]

The Bochner formula for this section, contracted with \(g_t\), gives

\[
\Delta_t e_t=|D'u|^2-\mathscr R_t.
\tag{7}
\]

The source-bundle mean-curvature term vanishes because \(g_t\) is Ricci-flat. The remaining term contracts the curvature of the fixed target metric with two copies of the identity map. Consequently

\[
|\mathscr R_t|\le C(g_0)e_t^2.
\]

Define its nonnegative angular energy by

\[
\mathscr A_t=
\frac{|D'u|^2}{e_t}
-\frac{|\partial e_t|_{g_t}^2}{e_t^2}\ge0.
\tag{8}
\]

Thus

\[
\Delta_t\log e_t=\mathscr A_t-\frac{\mathscr R_t}{e_t}.
\]

Compactness and the absence of boundary give the actual global estimate

\[
\boxed{
\int_X\mathscr A_t\,dV_t
\le C(g_0)\int_X e_t\,dV_t
=\frac{C(g_0)}2\,k_t^2[\omega_0]\le C.
}
\tag{9}
\]

The identity and its derivation are the standard Chern–Lu computation; see [Yau, *A general Schwarz lemma for Kähler manifolds*, §1](https://archive.ymsc.tsinghua.edu.cn/pacm_download/59/11248-Shing-Tung_Yau_587.pdf). No sign is imposed on the bisectional curvature of \(g_0\); only its bounded absolute value is used. Since \(\alpha^2[\omega_0]>0\), the right side of (9) need not tend to zero.

## Projection coefficient

Write the connection difference as

\[
B_t=D_t'-D_0'=h_t^{-1}D_0'h_t
\in\Gamma(\Omega_X^1\otimes\operatorname{End}T_X).
\tag{10}
\]

At a point choose a \(g_0\)-unitary eigenframe, and abbreviate \(B_i=B_t(v_i)\), \(e=\sum_j\lambda_j^{-1}\). Directly from the induced Hom metric,

\[
\mathscr A_t=
\sum_i\lambda_i^{-1}
\left(
\frac1e\sum_{j,k}\lambda_j^{-1}|(B_i)^k_j|^2
-\frac1{e^2}\left|\sum_j\lambda_j^{-1}(B_i)^j_j\right|^2
\right).
\tag{11}
\]

The diagonal part is a weighted variance. Hence

\[
\mathscr A_t\ge
\sum_{i,j\ne k}\frac{|(B_i)^k_j|^2}{\lambda_i e\lambda_j}.
\tag{12}
\]

Differentiating \(h_tP_t=P_th_t\), and using that \(P_t\) is Hermitian for the fixed metric, yields, for \(k=2,3\),

\[
\left|\bigl(\mathcal B_t(\bar v_i)\bigr)^k_1\right|^2
=
\frac{\lambda_1^2}{(\lambda_k-\lambda_1)^2}
|(B_i)^1_k|^2.
\tag{13}
\]

The relevant connection coefficient has row \(1\) and source \(k\). Using the opposite block would reverse the useful eigenvalue weight.

On \(\Omega_{t,\delta}\),

\[
e\le\frac{1+2\delta}{\lambda_1},\qquad
\lambda_k-\lambda_1\ge(1-\delta)\lambda_k.
\]

The ratio of the coefficient of \(\lambda_2^2|\mathcal B_t|^2\) in (13) to its coefficient in (12) is at most

\[
\frac{\lambda_2^2\lambda_1^2\lambda_i e}
{(1-\delta)^2\lambda_k}
\le
\frac{1+2\delta}{(1-\delta)^2}
\lambda_1\lambda_2\lambda_3
=C_\delta d_t.
\tag{14}
\]

For \(i=1\), the analogous ratio with weight \(\lambda_2^5\) is at most

\[
C_\delta\frac{\lambda_2^5\lambda_1^2}{\lambda_k}
\le C_\delta\lambda_1^2\lambda_2^4
\le C_\delta d_t^2.
\tag{15}
\]

Since \(dV_t=d_tV_0\,d\mu\), integrating (14) and (15) and applying (9) proves (3). No integration by parts on the varying gap region is involved.

## Curvature-to-connection bridge

Assume (4). Since \(\alpha^3=0\), one has \(c_2(X)\alpha=0\). Ricci-flat Chern–Weil theory therefore gives

\[
\int_X|\operatorname{Rm}(g_t)|_{g_t}^2\,dV_t
=C_{\mathrm{CW}}\,c_2(X)k_t
=C_{\mathrm{CW}}\,t\,c_2(X)H.
\]

After division by \(V_t\asymp t\),

\[
\sup_t\int_X|\operatorname{Rm}(g_t)|_{g_t}^2\,d\mu<\infty.
\tag{16}
\]

Let \(F_t\) and \(F_0\) be the Chern curvature of \(T_X\) for these metrics. Because the holomorphic structure is fixed,

\[
\boxed{\bar\partial B_t=F_t-F_0.}
\tag{17}
\]

There is no quadratic \(B_t\wedge B_t\) term in this \((1,1)\) identity. The difference tensor is a section of the fixed holomorphic bundle

\[
\mathcal V=\Omega_X^1\otimes\operatorname{End}T_X.
\]

It has no nonzero holomorphic section. Indeed Bochner parallelism reduces this claim to the \(\mathrm{SU}_3\) representation; its central element \(\zeta I\), \(\zeta^3=1\), acts on \(\mathcal V\) by \(\zeta^{-1}\), so there is no invariant vector. The fixed elliptic estimate consequently has no kernel term:

\[
\|B_t\|_{W^{1,2}(g_0)}
\le C\|F_t-F_0\|_{L^2(g_0)}.
\tag{18}
\]

This application is to the connection difference, not to the matrix logarithm or to a moving spectral projection.

The norm conversion is explicit. Two covariant curvature indices cost at most \(\lambda_3^2\), and the endomorphism metric costs at most \(\lambda_3/\lambda_1\). Thus

\[
|F_t|_{g_0}^2
\le C\frac{\lambda_3^3}{\lambda_1}
|\operatorname{Rm}(g_t)|_{g_t}^2
=C\frac{\lambda_2\lambda_3^4}{d_t}
|\operatorname{Rm}(g_t)|_{g_t}^2
\le C\frac{T_t^5}{d_t}|\operatorname{Rm}(g_t)|_{g_t}^2.
\tag{19}
\]

Equations (17)–(19) imply

\[
\boxed{
\|tB_t\|_{W^{1,2}(g_0)}^2
\le C\bigl(tJ_t+t^2\bigr).
}
\tag{20}
\]

The sharper weight \(\lambda_2\lambda_3^4\) can replace \(T_t^5\) throughout. On the gap region with \(\lambda_2\ge a\),

\[
\frac{\lambda_1}{\lambda_k-\lambda_1}
\le\frac{d_t}{(1-\delta)\lambda_2^2\lambda_3}
\le\frac{d_t}{(1-\delta)a^3}\le C_{a,\delta}t.
\tag{21}
\]

Substituting (21) in (13) and then using (20) proves (6). The same argument and \(W^{1,2}\hookrightarrow L^3\) in real dimension six give vanishing in \(L^3\) on that region. If \(T_t\le C\) globally, (16) makes \(J_t\) bounded and the estimates have rate \(O(\sqrt t)\).

There is also a weaker trace-moment sufficient condition which does not require \(J_t\) to be bounded. Suppose

\[
\sup_t\|T_t\|_{L^q(\mu)}<\infty,\qquad q>5,
\qquad p=\frac{2q}{q+5}>1.
\]

Taking the square root of (19), multiplying by \(t\), and using Hölder together with (16) gives

\[
\|t(F_t-F_0)\|_{L^p(g_0)}=O(\sqrt t).
\]

The fixed elliptic estimate in \(W^{1,p}\), followed by the real six-dimensional Sobolev embedding, yields

\[
\boxed{
\|tB_t\|_{W^{1,p}(g_0)}=O(\sqrt t),\qquad
\|tB_t\|_{L^{6q/(2q+15)}(g_0)}=O(\sqrt t).
}
\]

Equation (21) transfers the latter estimate to \(\mathcal B_t\) on the gap region with \(\lambda_2\ge a\). In particular, \(q=15\) gives exponent \(2\), so a uniform \(L^{15}\) trace bound suffices for the entire one-sided defect to vanish in \(L^2\) at rate \(O(\sqrt t)\). This conclusion uses the normalized curvature bound (16), not a curvature supremum bound.

Uniform integrability of \(T_t\) alone supplies neither this trace moment nor the fifth-power weighted curvature estimate in (5). No such replacement is asserted.

## Remaining projection issue

The unconditional conclusion (3) gives only linewise vanishing. Torsion-freeness says

\[
(B_i)^a_b=(B_b)^a_i,
\qquad
\operatorname{tr}B_i=0,
\tag{22}
\]

where the second equality uses the spatially constant determinant. The transverse coefficients relevant to (13), namely \((B_i)^1_k\) with \(i,k\in\{2,3\}\), remain within their own symmetric block. Equation (22) does not turn the linewise estimate into decay of that block.

Even the conditional conclusion (6) is not by itself a coherent-subsheaf theorem. The gap region may vary with \(t\); \(\lambda_2\) may become small; the opposite derivative block is not bounded by (3); and a strong limit of the projections has not been obtained. One must still justify a projection limit with the regularity and equation required by the weakly holomorphic subbundle theorem. A weak limit of positive trace-one endomorphisms need not be a projection.

## Exact local Ricci-flat trace obstruction

The genuinely global input in (20) matters. A local constant-determinant equation does not supply trace uniform integrability, even with uniformly bounded potentials and nonconcentration near every fixed analytic set.

[Wang–Wang, *Singular solutions to the complex Monge–Ampère equation II*, Theorem 1.5 and §6](https://arxiv.org/html/2610.28606v1#S6), submitted October 20, 2026, construct a continuous plurisubharmonic function \(u\) on a bidisk with \(\det(u_{i\bar j})=1\) in the Bedford–Taylor sense, whose Laplacian has a nonzero singular part carried by an atomless Cantor set in one coordinate. Their displayed smooth regularizations have determinants converging to \(1\); they are not exact constant-determinant approximations.

Exact smooth approximations follow separately. Choose a Euclidean ball \(B\) compactly contained in the bidisk and a smaller ball carrying positive singular trace mass. Approximate \(u|_{\partial B}\) uniformly by smooth data \(f_j\). The [Caffarelli–Kohn–Nirenberg–Spruck Dirichlet theorem](https://doi.org/10.1002/cpa.3160380206) gives smooth strictly plurisubharmonic solutions

\[
\det((U_j)_{i\bar k})=1\quad\text{on }B,
\qquad U_j|_{\partial B}=f_j.
\]

Bedford–Taylor comparison with \(u\pm\|f_j-u\|_{C^0(\partial B)}\) gives

\[
\|U_j-u\|_{C^0(\overline B)}
\le\|f_j-u\|_{C^0(\partial B)}\longrightarrow0.
\tag{23}
\]

The smooth Ricci-flat metrics \(i\partial\bar\partial U_j\) therefore converge as currents to \(i\partial\bar\partial u\). Their traces cannot be uniformly integrable on the smaller ball: uniform integrability would make the weak trace limit absolutely continuous. The same argument shows that their \(L\log L\) trace integrals tend to infinity. Their potentials are uniformly bounded. The limiting current has continuous potentials and charges no proper analytic set, so weak convergence also gives uniform trace nonconcentration in shrinking neighborhoods of any one fixed proper analytic set, on a relatively compact subdomain.

In complex dimension three, the potentials

\[
\widetilde U_j(z_1,z_2,z_3)=U_j(z_1,z_2)+t_j|z_3|^2,
\qquad t_j\downarrow0,
\tag{24}
\]

give exact local Ricci-flat metrics with determinant \(t_j\) and the same trace obstruction. This is a local sequence, not a compact linear cohomology path. It does not establish the normalized curvature bound (16), the weighted bound (5), or the full-holonomy condition. It therefore does not refute a global trace theorem in the residual setting.

## Consequence for the residual problem

The new unconditional estimate controls the one-sided derivative of an actual spectral line of the collapsing metric, rather than only a scalar potential. The Chern-null condition then enters through the separate fixed-bundle identity (17): a suitable trace-weighted curvature estimate, or a uniform \(L^{15}\) trace bound, forces its full one-sided defect to vanish wherever two metric eigenvalues remain nondegenerate.

What remains is to establish the required eigenvalue or weighted-curvature control from the compact path, and to obtain a projection limit with enough regularity to apply the holomorphic-subsheaf theorem. The prime-free proportional-square residual, and the original deformation-finiteness question, remain unresolved.

The continuation [Trace moment and removable foliation defect](general-trace-moment-foliation.md#conditional-exclusion) excludes the simultaneous bounds \(\lambda_2\ge a>0\) globally in space on one connected small-\(t\) interval and \(\sup_t\|T_t\|_{L^5}<\infty\) in the full-\(\mathrm{SU}_3\), prime-free proportional-square residual with no nonzero rational nef Chern-zero class. Under those bounds it extracts a saturated holomorphic line, identifies it with the kernel of an \(L^5\) current representing \(\alpha\), and removes the determinant defect across its singular set to obtain \(c_1(\mathcal F^*)\alpha^2=0\), contradicting the determinant Chern gap. Neither metric bound has been established from the compact path, so this conditional exclusion supplies no unconditional rational selector or deformation-finiteness conclusion.
