# Curvature-orbit energy and saturation

Date: 2026-10-27. Status: an actual weighted estimate for the full covariant derivative of curvature, and a resulting compactness and saturation statement for its unitary orbit. The estimate uses only the normalized curvature bound and the first root-trace moment. It does not yet give a gauge, cofactor uniform integrability, or weak holomorphicity. Independent mathematical review remains pending.

The [scalar compactness theorem](general-cofactor-curvature-saturation.md) applies to the curvature norm. The tensor Bochner identity supplies more: it controls the derivative of the normalized algebraic curvature tensor. Frame-invariant functions of that tensor therefore have the same fixed-background BV compactness and closed-current weighting property as the scalar norm.

## Weighted tensor estimate

Retain the compact Ricci-flat path and fixed volume measure \(\mu\), and put

\[
\mathscr R_t=\operatorname{Rm}(g_t),\qquad
K_t=|\mathscr R_t|_{g_t},\qquad
h_t=g_0^{-1}g_t,\qquad
S_t=\operatorname{adj}h_t,\qquad
d_t=\det h_t\asymp t.
\tag{CO1}
\]

The actual Chern-null estimates give

\[
\int_XK_t^2\,d\mu\le C,
\qquad
\int_X\operatorname{tr}h_t\,d\mu\le C,
\qquad
\int_X\operatorname{tr}S_t\,d\mu\le C.
\tag{CO2}
\]

The Ricci-flat curvature equation and its norm identity are

\[
\nabla^*\nabla\mathscr R_t=\mathscr R_t*\mathscr R_t,
\qquad
\Delta_{g_t}K_t^2
=2|\nabla\mathscr R_t|_{g_t}^2+\mathcal Q_t,
\qquad
|\mathcal Q_t|\le C K_t^3,
\tag{CO3}
\]

with the sign of the first equation depending on the convention for the rough Laplacian. The second equation fixes the convention used in the calculation.

Multiply the second equation by \((1+K_t)^{-1}\) and integrate. Spatial constancy of \(d_t\) permits integration by parts against \(\mu\). It gives

\[
\begin{aligned}
2\int_X\frac{|\nabla\mathscr R_t|_{g_t}^2}{1+K_t}\,d\mu
&\le
2\int_X\frac{K_t|dK_t|_{g_t}^2}{(1+K_t)^2}\,d\mu
+C\int_X\frac{K_t^3}{1+K_t}\,d\mu.
\end{aligned}
\tag{CO4}
\]

Kato's inequality \(|dK_t|\le|\nabla\mathscr R_t|\) and

\[
\frac1{1+K_t}-\frac{K_t}{(1+K_t)^2}
=\frac1{(1+K_t)^2}
\]

then prove

\[
\boxed{
\int_X\frac{|\nabla\mathscr R_t|_{g_t}^2}{(1+K_t)^2}\,d\mu
\le C\int_XK_t^2\,d\mu
\le C.
}
\tag{CO5}
\]

One can perform the calculation with \((K_t^2+\epsilon^2)^{1/2}\) before letting \(\epsilon\downarrow0\); thus no differentiability of the norm at zero is assumed. A further Cauchy–Schwarz estimate gives the unweighted intrinsic consequence

\[
\boxed{\int_X|\nabla\mathscr R_t|_{g_t}\,d\mu\le C.}
\tag{CO6}
\]

These are estimates in the actual varying metric. Equation (CO6) is not a fixed-coordinate bound for curvature components or a connection matrix.

## A scalar observable of the tensor

Let \(\mathcal A\) be the finite-dimensional real space of Ricci-flat Kähler algebraic curvature tensors on a Hermitian three-dimensional vector space. Unitary changes of frame act isometrically on \(\mathcal A\). Define the normalized tensor

\[
N_t=\frac{\mathscr R_t}{1+K_t}.
\tag{CO7}
\]

Its intrinsic norm is less than one. Covariant differentiation gives

\[
|\nabla N_t|_{g_t}
\le \frac{2|\nabla\mathscr R_t|_{g_t}}{1+K_t},
\qquad
\int_X|\nabla N_t|_{g_t}^2\,d\mu\le C.
\tag{CO8}
\]

The tensor \(N_t\) is written in a \(g_t\)-unitary frame when identified with \(\mathcal A\). Let \(b\) be a bounded Lipschitz function on its closed unit ball which is invariant under the unitary action. Then

\[
b_t(x)=b(N_t(x))
\tag{CO9}
\]

is a well-defined scalar function, independent of that frame. Metric compatibility of the connection and invariance of \(b\) imply

\[
\int_X|db_t|_{g_t}^2\,d\mu
\le C\operatorname{Lip}(b)^2.
\tag{CO10}
\]

For a nonsmooth Lipschitz invariant, approximate it by smooth invariant functions with uniformly bounded Lipschitz constants: extend to the representation space, mollify, and average over the compact unitary group. The weak chain rule then gives (CO10).

As in the scalar compactness proof, the pointwise comparison
\(|\xi|_{g_0}^2\le(\operatorname{tr}h_t)|\xi|_{g_t}^2\)
and (CO2) give

\[
\boxed{\|db_t\|_{L^1(g_0,\mu)}\le C\operatorname{Lip}(b).}
\tag{CO11}
\]

Thus these observables are uniformly BV in the fixed background, without a higher trace moment.

## Compactness of the orbit

The compact metric space

\[
\mathcal O=\{A\in\mathcal A:|A|\le1\}/U(3)
\tag{CO12}
\]

records unitary orbits. There is a subsequence and a measurable orbit map \(q_\infty:X\to\mathcal O\) such that the orbit \(q_t=[N_t]\) converges to \(q_\infty\) almost everywhere and in measure.

For completeness, choose a countable dense set of reference orbits and their quotient-distance functions. Each distance is a bounded invariant Lipschitz function on the unit ball, so (CO11) and BV compactness give almost-everywhere convergence of all of them along a common subsequence. Compactness of \(\mathcal O\) supplies pointwise cluster points, and the distance functions separate those points. Therefore the cluster point is unique almost everywhere, proving the assertion.

In particular, for every continuous \(b\) on \(\mathcal O\),

\[
b(q_t)\longrightarrow b(q_\infty)
\quad\text{strongly in every finite }L^p(\mu).
\tag{CO13}
\]

The norm is itself an invariant. On the subsequence of the scalar compactness theorem,

\[
|q_\infty|=\frac{K_\infty}{1+K_\infty}<1
\quad\text{almost everywhere}.
\tag{CO14}
\]

Thus the limiting orbit can also be viewed as the orbit of a finite, unnormalized algebraic curvature tensor almost everywhere. No choice of a convergent unitary frame is made.

## Closed curvature-orbit weight

Let \(T_t=\omega_t^2/2\), and let \(F\) be the ordinary finite cofactor current from [the global concentration theorem](general-cofactor-global-integrability.md). For an invariant Lipschitz observable, (CO10) gives

\[
\int_X S_t(\partial b_t,\overline\partial b_t)\,d\mu
\le C d_t\operatorname{Lip}(b)^2.
\]

The cofactor mass estimate and the same current-flux inequality used for scalar curvature yield

\[
\boxed{
\|d(b_tT_t)\|_{L^1(g_0,\mu)}
\le C\sqrt{d_t}\operatorname{Lip}(b)
\longrightarrow0.
}
\tag{CO15}
\]

At every fixed finite cofactor cutoff the coefficient tensors are bounded. Consequently (CO13) identifies the joint product limit. Removing that cutoff in the order proved in [the scalar saturation theorem](general-cofactor-curvature-saturation.md#identification-of-a-weighted-current) gives

\[
\boxed{d\bigl(b(q_\infty)F\bigr)=0.}
\tag{CO16}
\]

First this holds for Lipschitz \(b\). Continuous approximation extends it to continuous weights. Finally, approximate a bounded Borel function in \(L^1\) of the finite pushforward measure \((q_\infty)_*(F\wedge\omega_H)\). This proves (CO16) for every bounded Borel weight on \(\mathcal O\). Nonnegative weights give positive closed currents.

If the cofactors are uniformly integrable, then \(F=T\) and the statement holds for the full limit. Without uniform integrability, multiplication of the concentration defect by \(q_\infty\) is not identified by this argument.

In the prime-free proportional-square branch, [the null-current theorem](general-null-current-numerical-ray.md) therefore gives

\[
[b(q_\infty)F]_{\mathrm{num}}
=\frac{\displaystyle\int_Xb(q_\infty)F\wedge\omega_H}
{\alpha^2H}\,\alpha^2.
\tag{CO17}
\]

This extends numerical disintegration from the scalar curvature norm to the entire curvature orbit. It gives no numerical separation between different orbit levels.

## The remaining analytic step

The normalized tensor estimate retains curvature information that the scalar norm discards, but only after taking the unitary quotient. It gives neither a fixed-background frame nor a uniform bound on a fixed open set. A flat or locally homogeneous curvature orbit can be constant even while metric eigenvalues become arbitrarily anisotropic. In particular, orbit saturation alone does not exclude the nilpotent model from [the differential-inclusion note](general-cofactor-differential-inclusion.md).

Finite root mass has a separate concrete use in [the shear compensation theorem](general-cofactor-root-compensation.md): it turns mixed root coefficients into \(L^2\) quantities after a convolution that preserves the shear direction. The resulting weak cancellation excludes that exact nilpotent shear on the active open set. For a general rough direction the corresponding convolution has an uncontrolled commutator, and no orbit observable in (CO16) currently removes it.

The fixed-open bounded-curvature criterion in [the finite-mass note](general-cofactor-finite-mass.md) supplies a different local route to cofactor integrability. Equations (CO11)–(CO14) do not establish that criterion's open-set hypothesis. Neither nonvanishing of \(F\) nor a general cofactor moment bound is claimed here.
