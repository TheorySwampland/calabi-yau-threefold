# A decaying harmonic residue vanishes on the closed elliptic model

Date: 2026-10-16. Status: uniqueness of the decay-normalized Chern potential on the classified model. This identifies the boundary information required by a tail-subtraction argument; it does not prove convergence of the compact potentials.

## Conclusion

Let

\[
M=(Y_{A_{m-1}}\times E)/\mu_m,
\qquad m\in\{2,3,4,6\},
\tag{1}
\]

be one of the nonflat closed ALE elliptic models in the [classification note](primitive-tale-closed-quotient.md). Use its product metric on the finite cover and an ALE radius \(r\). Then:

* A smooth real primitive \((1,1)\)-form \(\eta\) satisfying \(\Delta\eta=0\) and \(|\eta|=O(r^{-2})\) is zero.
* A smooth complex tangent endomorphism \(a\) satisfying \(\nabla^*\nabla a=0\) and \(|a|=O(r^{-2})\) is zero.

In particular, the decaying Chern potentials computed in the [Newton-potential note](primitive-elliptic-chern-potential.md) are unique among solutions with this decay. Subtracting the full decay-normalized solution leaves no nonzero decaying homogeneous field. A nonzero limiting residue must violate this decay condition, and requires information about the distant compact complement that the local Chern charge does not determine.

## The topological input specific to the model

The finite action on \(Y=Y_{A_{m-1}}\) cyclically permutes the \(m\) monopoles of its regular-polygon Gibbons–Hawking presentation. The induced real representation is

\[
H^2(Y;\mathbf R)
\cong
\left\{(t_1,\ldots,t_m)\in\mathbf R^m:
\sum_i t_i=0\right\},
\qquad
H^2(Y;\mathbf R)^{\mu_m}=0.
\tag{2}
\]

Thus an invariant closed two-form on \(Y\) is exact. This is stronger than a statement about a general ALE surface crossed with an elliptic curve; the cyclic quotient removes the compact root classes. The ordinary ALE link is \(L=S^3/\mu_m\), with

\[
H^1(L;\mathbf R)=H^2(L;\mathbf R)=0.
\tag{3}
\]

Both facts are part of the geometry used in the retained classification.

## The connection Laplacian

Lift \(a\) to \(Y\times E\), and take a cutoff \(\chi_R\) equal to one for \(r\le R\), zero for \(r\ge2R\), and satisfying \(|d\chi_R|\le C/R\). Integration of the equation against \(\chi_R^2a\) gives

\[
\int\chi_R^2|\nabla a|^2
\le C\int_{R<r<2R}|d\chi_R|^2|a|^2
\le CR^{-2}.
\tag{4}
\]

The last bound uses quartic volume growth and \(|a|=O(r^{-2})\). Sending \(R\to\infty\) shows that \(a\) is parallel. Its decay then gives \(a=0\). No curvature sign for the endomorphism bundle is needed, because this is the connection Laplacian itself.

## The Hodge Laplacian

Lift \(\eta\) to the product cover. The Hodge Laplacian splits as

\[
\Delta_{Y\times E}=\Delta_Y+\Delta_E.
\tag{5}
\]

Apply the same cutoff argument separately to the exterior derivative and its adjoint in each factor. Their energy sum satisfies

\[
\begin{aligned}
\int\chi_R^2\bigl(
|d_Y\eta|^2+|d_Y^*\eta|^2
+|d_E\eta|^2+|d_E^*\eta|^2
\bigr)
&\le C\int|d\chi_R|^2|\eta|^2\\
&\le CR^{-2}.
\end{aligned}
\tag{6}
\]

Consequently all four derivatives vanish. The coefficients along \(E\) are harmonic, so the product decomposition has the form

\[
\eta=\beta+\sum_{\ell=1}^2\gamma_\ell\wedge\vartheta_\ell
+f\,\omega_E,
\tag{7}
\]

where \(\vartheta_1,\vartheta_2\) are parallel real one-forms on \(E\), and the forms on \(Y\) are closed and coclosed. The scalar \(f\) is constant and hence zero by decay. Each \(\gamma_\ell\) is a harmonic one-form on the Ricci-flat ALE surface. Its Weitzenböck formula is \(\Delta_Y\gamma_\ell=\nabla^*\nabla\gamma_\ell\); (4) therefore shows \(\gamma_\ell=0\).

It remains to treat \(\eta=\beta\). Primitiveness and type now say that \(\beta\) is a primitive real \((1,1)\)-form on the Kähler surface \(Y\), so

\[
d\beta=0,
\qquad *_Y\beta=-\beta,
\qquad |\beta|=O(r^{-2}).
\tag{8}
\]

Invariance of \(\eta\) makes \(\beta\) invariant under the finite action on \(Y\). Equation (2) therefore gives \([\beta]=0\).

### A controlled primitive at infinity

There is a global one-form \(\theta\) with

\[
\beta=d\theta,
\qquad |\theta|=O(r^{-1})\text{ on the ALE end}.
\tag{9}
\]

Here is a direct construction of the end estimate. In \(t=\log r\) coordinates write

\[
\beta=dt\wedge a(t)+b(t)
\tag{10}
\]

on the fixed link \(L\). The bound in (8), and the scaled interior elliptic estimates for the harmonic form \(\beta\), give bounded coefficients and derivatives in the cylinder metric. Closedness gives \(d_Lb=0\) and \(\partial_tb=d_La\).

Let \(\theta_L=d_L^*G_Lb\), using the Hodge Green operator of a fixed link metric. Since \(H^2(L;\mathbf R)=0\), one has \(d_L\theta_L=b\). The one-form \(\partial_t\theta_L-a\) is closed; since \(H^1(L;\mathbf R)=0\), it equals \(d_Lv\), with a bounded mean-zero function \(v\). Thus

\[
\theta_{\mathrm{end}}=\theta_L+v\,dt,
\qquad d\theta_{\mathrm{end}}=\beta.
\tag{11}
\]

This primitive is bounded in the cylinder metric, hence has norm \(O(r^{-1})\) in the ALE metric. A global primitive exists because \([\beta]=0\). Its difference from \(\theta_{\mathrm{end}}\) is closed on the end and is exact by (3), so a cutoff modification makes the global primitive equal to (11) outside a compact set. This proves (9).

### Finite norm and vanishing

Anti-self-duality and Stokes give

\[
\int_{Y_R}|\beta|^2dV_Y
=-\int_{\partial Y_R}\theta\wedge\beta.
\tag{12}
\]

The boundary has volume \(O(R^3)\), while \(|\theta|=O(R^{-1})\) and \(|\beta|=O(R^{-2})\). The right side is uniformly bounded, so \(\beta\in L^2(Y)\).

Apply Stokes again with \(\chi_R\). The estimate (9) now gives

\[
\begin{aligned}
\int_Y\chi_R|\beta|^2dV_Y
&=\int_Yd\chi_R\wedge\theta\wedge\beta,\\
\left|\int_Yd\chi_R\wedge\theta\wedge\beta\right|
&\le C\|\beta\|_{L^2(R<r<2R)}
\longrightarrow0.
\end{aligned}
\tag{13}
\]

The factor \(R^{-1}\) from \(d\chi_R\) cancels the \(O(R)\) bound for the annular \(L^2\) norm of \(\theta\). Therefore \(\beta=0\), completing the Hodge statement.

## What subtraction actually removes

Use the notation of the Newton-potential note:

\[
\alpha=\omega_Y-2\omega_E,
\quad c_2(g_Y)=q\,dV_Y,
\quad Q=\int_Yq=m-\frac1m,
\quad \mu=\frac hmQ.
\tag{14}
\]

The unique decaying scalar solution \(\Delta_YU=q\) satisfies

\[
U=\frac{mQ}{4\pi^2}r^{-2}+O(r^{-2-\varepsilon}),
\qquad
B_\infty=-\frac U3\alpha,
\qquad
A_\infty=-\frac U3\operatorname{diag}(1,1,-2).
\tag{15}
\]

The nonzero primitive Chern charge is exactly the flux of this solution. With the nonnegative Laplacian convention,

\[
\begin{aligned}
\int_M\langle S_\infty,\alpha\rangle\,dV
&=-2\mu,\\
-\lim_{R\to\infty}
\int_{\partial K_R}
\partial_\nu\langle B_\infty,\alpha\rangle
&=2\lim_{R\to\infty}
\int_{\partial K_R}\partial_\nu U
=-2\mu.
\end{aligned}
\tag{16}
\]

Thus the charge used in the logarithmic Green lower bound is already completely accounted for by the Newton solution. It supplies no remaining nonzero charge for a homogeneous residue.

If a subsequential local limit \(B\) of the compact potentials exists and satisfies

\[
\Delta B=S_\infty,
\qquad B-B_\infty=O(r^{-2}),
\tag{17}
\]

the theorem gives \(B=B_\infty\). The same conclusion holds for the connection potential. More generally, any locally convergent rescaling of a subtracted potential that solves the homogeneous limiting equation and obeys this decay is zero.

Subtracting only the leading \(r^{-2}\) term, with a cutoff near the core, is different: its difference from the full solution (15) still has a nonzero prescribed source. That remainder is a smooth curvature potential, not a homogeneous or holomorphic field. The uniqueness statement concerns subtraction of the full solution of the limiting source equation.

There are nondecaying homogeneous fields: \(\alpha\) and its parallel endomorphism are explicit examples. Their coefficients are invisible to the flux (16). The compact condition \(b_2=1\) removes exact compact primitive harmonic forms, but it has not given a boundary value for such a mode on an expanding pointed exhaustion. Nor does the scalar mean-zero normalization impose a value on this traceless field. Establishing a nonzero residue from the distant compact geometry therefore requires an additional matching argument; it does not follow from the known charge or from subtraction itself.
