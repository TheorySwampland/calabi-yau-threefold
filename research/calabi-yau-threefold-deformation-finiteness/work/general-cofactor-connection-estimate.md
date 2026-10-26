# Connection estimate and curvature cutoff

Date: 2026-10-27. Status: a cofactor-weighted connection estimate, a quantitative curvature cutoff with asymptotically vanishing boundary, and an explicit account of the remaining weak holomorphicity gap. No cofactor regularity theorem or global holomorphic direction is proved.

Let \(g_t\) be the compact Ricci-flat Kähler path in \(\alpha+tH\), where \(\nu(\alpha)=2\) and \(c_2(X)\cdot\alpha=0\). Fix a Ricci-flat background \(g_0\) and its normalized volume \(\mu\). Write

\[
d_t=\det(g_0^{-1}g_t)\asymp t,
\qquad S_t=d_tg_t^{-1},
\qquad \rho_t=\operatorname{tr}_{g_0}S_t,
\qquad K_t=|\operatorname{Rm}(g_t)|_{g_t}.
\tag{CE1}
\]

The inverse in this notation is the contravariant tensor, with the fixed background identification understood. Assume the direct cofactor bound

\[
\sup_t\|S_t\|_{L^r(\mu)}<\infty,
\qquad r>2.
\tag{CE2}
\]

The Chern-null Chern–Weil calculation in [the curvature-rigidity note](general-ricci-flat-cofactor-rigidity.md#the-normalized-curvature-bound) gives \(\sup_t\|K_t\|_{L^2(\mu)}<\infty\). The cohomological metric-trace bound is only \(\sup_t\int\operatorname{tr}_{g_0}g_t\,d\mu<\infty\).

## A connection energy that survives

Let \(A_t=\nabla^{g_t}-\nabla^{g_0}\) be the difference of the Chern connections on \(T_X\). Its two holomorphic lower indices are symmetric. Define

\[
E_t=S_t^{i\overline j}S_t^{k\overline\ell}
(g_0)_{a\overline b}(A_t)^a_{ik}
\overline{(A_t)^b_{j\ell}}\ge0.
\tag{CE3}
\]

Use the complex Laplacian, with a harmless common normalization for the gradient. The Chern–Lu formula for the holomorphic identity map \((X,g_t)\to(X,g_0)\), whose domain is Ricci-flat, gives

\[
L_t\rho_t=E_t-\operatorname{Rm}(g_0)(S_t,S_t),
\qquad L_t=d_t\Delta_{g_t}.
\tag{CE4}
\]

To check the scaling, the energy density of the identity map is \(u_t=\operatorname{tr}_{g_t}g_0=\rho_t/d_t\). Its second fundamental form has squared norm \(|A_t|^2_{g_t\otimes g_t,g_0}\). Multiplying its Chern–Lu formula by \(d_t^2\) gives exactly (CE3)–(CE4).

The operator \(L_t\) is symmetric for \(\mu\), so integration gives

\[
\int_XE_t\,d\mu
=\int_X\operatorname{Rm}(g_0)(S_t,S_t)\,d\mu
\le C\int_X\rho_t^2\,d\mu\le C.
\tag{CE5}
\]

This is an actual first-derivative estimate, but both derivative indices are weighted by the cofactor. It is not an ordinary \(W^{1,2}\) bound for the connection in fixed coordinates.

There is also a useful curvature scaling. Regard \(H_t=d_tg_t^{-1}\) as a Hermitian metric on \(T_X^*\), and lower the fiber index of its Chern curvature using \(H_t\):

\[
\mathcal C_t(\xi,\overline\eta;a,\overline b)
=\langle F_{H_t}(\xi,\overline\eta)a,b\rangle_{H_t}.
\]

At a point diagonalize \(g_t\) in a \(g_0\)-unitary frame, with eigenvalues \(\lambda_i\) and cofactor eigenvalues \(s_i=d_t/\lambda_i\). The curvature component has the bound

\[
|\mathcal C_{i\overline j a\overline b}|
\le C d_t\sqrt{\frac{s_as_b}{s_is_j}}\,K_t.
\tag{CE6}
\]

Consequently, measuring both base indices by \(S_t\) and the fiber coefficient matrix by the fixed background gives

\[
|\mathcal C_t|_{S_t,S_t;g_0}
\le C d_t\rho_tK_t,
\qquad
\|\mathcal C_t\|_{L^p(S_t,S_t;g_0)}\le C d_t,
\qquad
p=\frac{2r}{r+2}>1.
\tag{CE7}
\]

This explains a genuine role for the threshold \(r>2\): the doubly cofactor-weighted curvature tends strongly to zero in a reflexive \(L^p\) space. The weights themselves degenerate, so (CE7) does not supply a fixed-coordinate curvature estimate or justify differentiating a limiting frame.

## A renormalized curvature estimate

The Ricci-flat curvature equation and Kato inequality imply

\[
\Delta_{g_t}K_t\ge-C K_t^2
\tag{CE8}
\]

in the distribution sense. One may work throughout with \(K_{t,\delta}=(K_t^2+\delta^2)^{1/2}\) and let \(\delta\downarrow0\). Indeed,

\[
\tfrac12\Delta_{g_t}K_t^2
=|\nabla^{g_t}\operatorname{Rm}(g_t)|_{g_t}^2
+\langle\operatorname{Rm}*\operatorname{Rm},\operatorname{Rm}\rangle,
\]

and the cubic term is bounded below by \(-CK_t^3\); this proves (CE8) after the regularization.

Set

\[
\Phi(s)=\int_0^s(1+u^2)^{-3/4}\,du.
\tag{CE9}
\]

The function \(\Phi\) is increasing and bounded. Apply (CE8) to the convex function \(F(s)=\sqrt{1+s^2}\). Since \(F''(s)=(1+s^2)^{-3/2}\) and \(F'(s)s^2\le s^2\), integration on compact \(X\) gives

\[
\boxed{
\int_X\Gamma_t(\Phi(K_t))\,d\mu
\le C d_t\int_XK_t^2\,d\mu
\le C d_t,
}
\qquad
\Gamma_t(f)=S_t(df,d\overline f).
\tag{CE10}
\]

All constants absorb the fixed real-versus-complex gradient normalization. There is a stronger version convenient for cutoffs. If \(f\) is smooth and \(f'\in L^2([0,\infty))\), choose a convex function \(F_f\) with

\[
F_f''=|f'|^2,
\qquad F_f'(0)=0,
\qquad 0\le F_f'\le\|f'\|_{L^2([0,\infty))}^2.
\]

The same integrated inequality gives

\[
\boxed{
\int_X\Gamma_t(f(K_t))\,d\mu
\le C d_t\|f'\|_{L^2([0,\infty))}^2.
}
\tag{CE11}
\]

Indeed, integrate \(\Delta F_f(K_t)\ge|f'(K_t)|^2|\nabla K_t|^2-CF_f'(K_t)K_t^2\). The function \(F_f\) has at most linear growth, which causes no problem on each compact smooth approximant. No derivative bound for \(K_t\) in the background metric is being asserted.

## Curvature cutoff with vanishing boundary

Let \(T_t=\omega_t^2/2\). Since \(dT_t=0\),

\[
d(f(K_t)T_t)=d(f(K_t))\wedge T_t.
\]

In a background unitary frame the coefficient norm of this five-form is bounded by a constant times \(|S_t\,d(f(K_t))|\). Positivity gives

\[
|S_t\,d(f(K_t))|_{g_0}^2
\le\rho_t\Gamma_t(f(K_t)).
\tag{CE12}
\]

The uniform cofactor mass and Cauchy–Schwarz therefore turn (CE11) into

\[
\boxed{
\|d(f(K_t)T_t)\|_{L^1(g_0,\mu)}
\le C\sqrt{d_t}\,\|f'\|_{L^2([0,\infty))}\longrightarrow0.
}
\tag{CE13}
\]

Thus a bounded smooth curvature cutoff can be inserted into the cofactor current with an explicitly vanishing boundary error. This is stronger than obtaining only a \(dd^c\)-closed limit.

After the rank-one extraction in [direct cofactor compactness](general-cofactor-holomorphic-selection.md), every weak limit of \(f(K_t)T_t\), with \(f\ge0\), is a positive closed \(L^r\) current directed by the same measurable line \(P\). If \(0\le f\le1\), its coefficient tensor has the form \(\rho_fP\) with \(0\le\rho_f\le\rho\). This follows from the weak matrix inequality \(0\le f(K_t)S_t\le S_t\), together with the strong convergence of the cofactor direction.

Take \(f_M(s)=\chi(s/M)\), where \(0\le\chi\le1\) is one on \([0,1]\) and zero on \([2,\infty)\). Since \(\|f_M'\|_{L^2}^2=M^{-1}\|\chi'\|_{L^2}^2\), the boundary bound sharpens to

\[
\|d(f_M(K_t)T_t)\|_{L^1}\le C\sqrt{d_t/M}.
\tag{CE13a}
\]

The lost cofactor mass is uniformly small:

\[
\begin{aligned}
\int_X(1-f_M(K_t))\rho_t\,d\mu
&\le\|\rho_t\|_{L^r}\,\mu\{K_t>M\}^{1-1/r}\\
&\le C M^{-2(1-1/r)}.
\end{aligned}
\tag{CE14}
\]

Taking a diagonal subsequence, the limiting current \(T\) can therefore be approximated in coefficient \(L^1\) by positive closed subcurrents obtained from uniformly bounded curvature levels. Alternatively, (CE13a) and (CE14) remain valid for any choice \(M=M_t\to\infty\), simultaneously giving vanishing boundary and vanishing lost mass. The source of each subcurrent is a cutoff region, not an open set carrying a uniform geometric curvature bound. Turning this construction into local holomorphic frames still requires a regularity or compensated-compactness argument; (CE13) alone does not provide it.

For comparison, the unbounded weight \(K_t\) also has a weaker useful limit. The products \(K_tS_t\) are uniformly bounded in \(L^p\), with \(p\) as in (CE7). Their limits have the form \(\kappa P\). Testing (CE8) against a nonnegative function shows \(dd^c(\kappa P)\ge0\); compactness forces this positive top-degree distribution to be zero. No assertion \(\kappa=\rho\,\lim K_t\) is made, since a scalar covariance can remain.

## Why ordinary gauge compactness does not follow

The curvature norm in (CE1) uses \(g_t\) in its base and fiber indices. In a \(g_t\)-unitary bundle frame, converting the base indices to the fixed metric introduces factors \(\sqrt{\lambda_i\lambda_j}\), and a diagonal base component introduces \(\lambda_i\). A cofactor bound controls products of distinct eigenvalues; it does not bound \(\lambda_{\max}^2\).

For example, the pointwise eigenvalue pattern

\[
(\lambda_1,\lambda_2,\lambda_3)
=(t,t^{-1/2},t^{1/2})
\quad\Longrightarrow\quad
(s_1,s_2,s_3)=(1,t^{3/2},t^{1/2})
\tag{CE15}
\]

has bounded cofactors tending to rank one. Placing this pattern on a set of background measure \(t^{1/2}\) keeps the metric trace mass bounded, but a unit-size curvature component with two base indices in the \(\lambda_2\) direction can have fixed-base squared norm of order \(t^{-1}\). Its fixed-base integral can diverge. This is an algebraic scaling obstruction to a norm-conversion argument, not a constructed Ricci-flat metric counterexample.

The collapse-independent \(L^2\) regularity theorem of [Cheeger–Tian, *Curvature and Injectivity Radius Estimates for Einstein 4-Manifolds*](https://www.math.stonybrook.edu/Courses/MAT683/201001/MAT683S10.pdf) concerns actual real four-dimensional Einstein manifolds. It cannot be applied to a six-dimensional metric solely because a four-dimensional quotient is expected. Similarly, [Jinnouchi's 2026 Yang–Mills compactness theorem for nef and big classes](https://arxiv.org/html/2608.15007v1#S1) uses an adapted metric that is smoothly Kähler on the ample locus. The class here has zero top self-intersection, so that nondegenerate open-locus premise is unavailable.

## The transverse norm obstacle

The weighted twist estimate in the companion energy-defect route concerns

\[
B_t=\overline\partial_Ev_t,
\qquad
e_t=\sigma_t^2|B_t|_{G_t}^2,
\qquad \sigma_t=\det G_t.
\]

On a region where \(\sigma_t\ge\delta>0\), the two-dimensional matrix inequality

\[
\frac{\lambda_{\min}(G_t)}{\lambda_{\max}(G_t)}
\ge\frac{\sigma_t}{(\operatorname{tr}G_t)^2}
\]

gives

\[
|B_t|_{g_0}
\le C_\delta(\operatorname{tr}G_t)\sqrt{e_t}.
\tag{CE16}
\]

Thus vanishing \(\int e_t\) and the available trace \(L^1\) bound imply only vanishing in the quasi-norm \(L^{2/3}\). Such convergence of derivatives does not imply convergence to zero as distributions: transition layers can carry finite distributional derivative while their \(L^{2/3}\) quasi-norm tends to zero. A trace \(L^2\) estimate would immediately turn (CE16) into \(L^1\) convergence, but it has not been obtained here.

The closed root does impose a constraint absent for an arbitrary measurable line field. In a piecewise constant model across a real hypersurface, closedness of a \((1,1)\) form forces its coefficient jump to be a real multiple of the Hermitian rank-one form determined by the normal covector. If both one-sided matrices are positive semidefinite of rank two, their kernels agree: a semidefinite rank-one update preserving rank cannot change the kernel. This rules out a simple jump of the direction for a root with no singular interfacial part. It does not exclude general concentration of the approximating roots and is not a substitute for a weak regularity theorem.

## The weak-geodesic equality route

[Berndtsson, *A Brunn–Minkowski type inequality for Fano manifolds and some uniqueness theorems in Kähler geometry*, Sections 3–4](https://arxiv.org/html/1303.4975#S3), supplies a mechanism that avoids a degenerating fiber metric: solve \(\partial^\phi\gamma=\pi_\perp(\phi_z u)\) with a primitive condition relative to a fixed Kähler background. Bounded potentials give a uniform fixed-background \(L^2\) estimate. Vanishing direct-image curvature then forces \(\overline\partial\gamma\to0\) in that same norm, yielding a holomorphic limit. Its prerequisite is curvature vanishing for the direct-image metric. The cofactor-weighted twist estimate does not presently establish that prerequisite, especially on regions where \(\sigma_t\) is small. Local fibers, nonintegral classes and the absence of the required section data are additional issues for a direct application.

[Long Li, *Approximation of weak geodesics and subharmonicity of Mabuchi energy, II*, Theorems 1.1–1.2](https://arxiv.org/html/2102.05277v2#S1), proves strong volume convergence and nondegeneracy under an epsilon-affineness condition for a \(C^{1,\overline1}\) geodesic with smooth Kähler boundary data. Those hypotheses include coefficient bounds absent here. The introduction also explicitly identifies difficulties in passing the resulting vector-field estimate to a holomorphic limit. Thus this is a relevant method to adapt, not a theorem already covering continuous potentials and cofactor \(L^r\).

Finally, [Darvas–McCleerey, *Lines in the space of Kähler metrics*, 2026](https://arxiv.org/abs/2507.17375), constructs weak geodesic lines that are not generated by holomorphic vector fields, including smooth weak examples with degenerating fiber forms. Consequently, global existence of a weak geodesic by itself does not supply the missing holomorphicity. A successful use of this route must retain the new vanishing defect and the positive absolutely continuous transverse rank.

The quantitative curvature cutoff (CE13) is the additional estimate obtained here. It permits curvature-level localization without losing closedness of the limiting cofactor current. It does not yet remove the transverse condition-number or weak holomorphicity obstruction.
