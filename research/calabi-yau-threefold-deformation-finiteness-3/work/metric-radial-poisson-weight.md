# A radial Poisson weight with small Levi error

Date: 2026-11-01. Status: an actual scalar construction from ordinary primary estimates, with a quantitative interpolation argument. Positivity of the produced weight and pseudoconvexity of any domain are not conclusions.

## Result

On noncollapsed Ricci-flat Kähler threefold balls converging to a metric cone, a scalar Dirichlet problem produces smooth approximations to \(r^2/2\) with constant Laplacian. Their real Hessians converge to the metric in \(L^2\) and are bounded in every \(L^q\), \(q<4\). The resulting Levi error is small at the critical exponent \(L^3\).

**Theorem 1.** Let \((X_i,g_i,J_i,p_i)\) be complete smooth Ricci-flat Kähler threefolds, with

\[
\operatorname{Vol}_{g_i}B(p_i,1)\ge v>0.
\tag{1}
\]

Suppose their radius-four balls converge in pointed GH sense to a radius-four ball centered at the vertex \(o\) of a six-dimensional metric cone \(C(Y)\). Use the limiting Kähler structure on its metric regular set. After passing to a subsequence, there are real smooth functions

\[
\varphi_i\in C^\infty(B(p_i,3))
\]

such that

\[
\Delta_{g_i}\varphi_i=6,
\qquad
\sup_{B(p_i,2)}\bigl(|\varphi_i|+|d\varphi_i|\bigr)\le C(v),
\tag{2}
\]

and \(\varphi_i\to r^2/2\) uniformly on radius-two balls and smoothly on every compact regular subset. With

\[
E_i=\nabla^2\varphi_i-g_i,
\]

one has, on \(B(p_i,1)\),

\[
\|\nabla^2\varphi_i\|_{L^q}\le C(v,q)
\quad(1\le q<4),
\qquad
\|E_i\|_{L^p}\longrightarrow0
\quad(1\le p<4).
\tag{3}
\]

In particular, setting \(\tau_i=\|E_i\|_{L^2}\),

\[
\|E_i\|_{L^3}
\le C(v)\tau_i^{1/4}\longrightarrow0.
\tag{4}
\]

For the actual smooth \((1,1)\)-forms

\[
A_i=\sqrt{-1}\partial\bar\partial\varphi_i,
\qquad e_i=A_i-\omega_i,
\]

the normalization \(\Delta=\operatorname{tr}_g\nabla^2=2\Lambda_\omega\sqrt{-1}\partial\bar\partial\) gives

\[
\Lambda_{\omega_i}A_i=3,
\qquad \Lambda_{\omega_i}e_i=0,
\qquad
\|e_i\|_{L^3}\longrightarrow0.
\tag{5}
\]

Thus the construction supplies bounded smooth weights, bounded gradients, exact trace, and small integrated Levi error. It allows singular links and does not use a holomorphic realization of the limit.

## The scalar Dirichlet problem

Let \(R=3\), and define \(\varphi_i\) weakly by

\[
\Delta\varphi_i=6\quad\text{on }B(p_i,R),
\qquad
\varphi_i-\frac{R^2}{2}\in H_0^{1,2}(B(p_i,R)).
\tag{6}
\]

The trace condition is Sobolev-theoretic. No smoothness of the metric sphere is assumed. On a smooth manifold the weak solution is smooth in the open ball by interior elliptic regularity.

The source for convergence is [Ambrosio–Honda, *Local spectral convergence in* \(RCD^*(K,N)\) *spaces*, Theorem 4.8, p. 18](https://arxiv.org/pdf/1703.04939v1#page=18). It gives continuity of the local Poisson Dirichlet problem when the two natural zero-boundary Sobolev spaces of the limit ball agree and its first Dirichlet eigenvalue is positive. In (6), both the constant boundary data and the forcing converge strongly; the gradient of the boundary data is identically zero. The conclusion is strong \(H^{1,2}\) convergence of the solutions.

Here the limiting solution is exactly

\[
\varphi_\infty=r^2/2,
\qquad \Delta\varphi_\infty=6.
\tag{7}
\]

The cone measure is the six-dimensional measure \(r^5\,dr\,d\mu_Y\), and (7) follows directly from the radial divergence formula. A cone-pole ball has positive first Dirichlet eigenvalue. For example, integration by parts against the radial vector field \(r\partial_r\), followed by Cauchy–Schwarz, gives a Poincaré inequality on compactly supported test functions in the ball.

The zero-boundary Sobolev spaces agree at every cone-pole radius. A convenient proof uses Ambrosio–Honda's Lemma 2.12: at a fixed center there are at most countably many exceptional radii. Cone dilations identify the equality at any radius with the equality at every other radius, so there are no exceptions. This is the all-radius fact used in their Proposition 4.15 and Theorem 4.16. It depends only on a neighborhood of the ball, so it applies when only the radius-four neighborhood of the pointed limit is conical.

Theorem 4.16 of the same source, p. 22, states the radial Poisson approximation directly for a whole cone limit, with \(\Delta\widehat f_i=2N\) and boundary data \(d_i(p_i,\cdot)^2\). Taking \(N=6\) and dividing by two yields the same construction. The constant-boundary formulation (6) is convenient for the local cone hypothesis used here.

Consequently, the functions in (6) satisfy

\[
\sup_i\|\varphi_i\|_{H^{1,2}(B(p_i,3))}<\infty,
\qquad
\varphi_i\longrightarrow r^2/2
\quad\text{strongly in }H^{1,2}.
\tag{8}
\]

These are measured-GH Sobolev statements. Noncollapse and volume convergence identify the limit measure with the Riemannian cone measure. The normalization of that measure by a fixed positive factor would not change the scalar equation.

## Value and gradient control

Ricci flatness and the exact constant right-hand side in (6) give the scalar Bochner identity

\[
\Delta|d\varphi_i|^2
=2|\nabla^2\varphi_i|^2\ge0.
\tag{9}
\]

Apply the local mean-value estimate for nonnegative subharmonic functions to \(|d\varphi_i|^2\), using the \(L^2\) gradient bound in (8). Bishop–Gromov comparison and (1) give a uniform lower volume bound for fixed-radius balls contained in \(B(p_i,3)\). Therefore

\[
\sup_{B(p_i,5/2)}|d\varphi_i|\le C(v).
\tag{10}
\]

The \(L^2\) value bound in (8), the gradient bound, and a fixed-radius interior averaging ball then give a uniform value bound on \(B(p_i,2)\). This proves (2). These are local scalar estimates; they impose no boundary condition on differential forms.

The resulting equicontinuity upgrades the strong \(L^2\) convergence to uniform GH convergence on every smaller closed ball. In particular the conclusion holds on the radius-two ball, with the unused margin to radius \(5/2\). Smooth Kähler convergence on regular compact subsets and interior elliptic estimates for \(\Delta\varphi_i=6\) give smooth convergence there.

## Hessian control and small error

The primary higher-integrability input is [Cheeger–Naber, *Regularity of Einstein manifolds and the codimension 4 conjecture*, Annals of Mathematics 182 (2015), Theorem 7.20, p. 1145](https://annals.math.princeton.edu/wp-content/uploads/annals-v182-n3-p05-p.pdf#page=53). For noncollapsed manifolds with bounded Ricci curvature, it bounds the scalar Hessian in every \(L^q\), \(q<4\), from bounds for \(|u|\) and \(|\Delta u|\) on a larger ball. Its statement applies to Poisson solutions as well as harmonic functions.

Divide \(\varphi_i\) by a fixed constant to meet the theorem's unit bounds, and apply it using (2). This gives the first estimate in (3). Since \(|g_i|_{g_i}=\sqrt6\) and the ball volumes are uniformly bounded above, it also gives

\[
\|E_i\|_{L^q(B(p_i,1))}\le C(v,q)
\quad(q<4).
\tag{11}
\]

On the regular cone,

\[
\nabla^2(r^2/2)=g_\infty.
\tag{12}
\]

Thus \(E_i\to0\) smoothly on each compact regular core. Such cores exhaust the volume of the cone ball. If \(K_i\) is the transported core and \(U_i=B(p_i,1)\setminus K_i\), then for \(p<q<4\),

\[
\|E_i\|_{L^p}
\le \operatorname{Vol}(K_i)^{1/p}
\sup_{K_i}|E_i|
+C(v,q)\operatorname{Vol}(U_i)^{1/p-1/q}.
\tag{13}
\]

First enlarge the regular core so the second term is small, using volume convergence; then take \(i\) large so the first term is small. This proves the second assertion in (3), including \(\tau_i\to0\). In particular, the Hessian error does not retain \(L^2\) mass near the singular set.

For \(3<q<4\), Hölder interpolation gives the explicit estimate

\[
\|E_i\|_{L^3}
\le\|E_i\|_{L^2}^{\theta_q}
\|E_i\|_{L^q}^{1-\theta_q},
\qquad
\theta_q=\frac{2(q-3)}{3(q-2)}.
\tag{14}
\]

Taking \(q=18/5\) yields \(\theta_q=1/4\), proving (4). More generally (14) quantifies the conversion of any available \(L^2\) Hessian error into the critical \(L^3\) error. No endpoint \(L^4\) estimate is used.

## The actual Levi form

Since \(J_i\) is parallel, the real Hessian determines the complex Hessian by a fixed linear projection. In particular,

\[
|\sqrt{-1}\partial\bar\partial\varphi_i-\omega_i|
\le C_6|\nabla^2\varphi_i-g_i|.
\tag{15}
\]

Combining (2), (14), and (15) gives (5). If \(\lambda_{\min}(A_i)\) is measured relative to \(\omega_i\), then pointwise

\[
\lambda_{\min}(A_i)\ge1-|e_i|,
\qquad \bigl\||e_i|\bigr\|_{L^3}\longrightarrow0.
\tag{16}
\]

The negative-eigenvalue part of \(A_i\) is consequently \(L^3\)-small as well. The trace in (5) is exact, not an asymptotic statement. Adding constants to the weights can normalize their value range without changing any of these conclusions. This completes Theorem 1. ∎

For a quantified version, the same compactness argument gives a modulus \(\Psi_v(\delta)\to0\) for the \(L^2\) Hessian error when a radius-four ball is \(\delta\)-GH-close to a cone ball with the stated noncollapse. Equation (14) then gives a critical error bounded by \(C(v)\Psi_v(\delta)^{1/4}\). This is a compactness modulus; no explicit power-law dependence on GH distance is claimed.

## Scope

The functions \(\varphi_i\) are produced by an actual scalar equation on the smooth approximants. Their construction requires neither an integral polarization, a holomorphic contraction, a Kähler potential on the whole ball, nor a smooth tangent link.

However, \(A_i\) need not be pointwise positive. If an approximating neighborhood contains a compact holomorphic curve, a strictly positive exact Levi form on that whole neighborhood would contradict integration over the curve. Concentration of the Levi error on a shrinking region is compatible with its small \(L^3\) norm.

Nor do the estimates prove that a level set of \(\varphi_i\) is regular or pseudoconvex, or that the relevant Neumann graph-domain coercivity holds on a chosen neighborhood. The separate operator problem must justify the use of (16) against its full class of test forms. This note supplies the smooth bounded weight and the precise small-error estimates needed for that problem; it does not assert the general local realization theorem.
