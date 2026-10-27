# Curvature compactness and current saturation

Date: 2026-10-27. Status: fixed-background compactness of the intrinsic scalar curvature norm under the actual Chern-null estimates, without a cofactor moment hypothesis. Curvature weights of the ordinary finite cofactor part are positive closed currents; under cofactor uniform integrability the same statement holds for the full limit. This does not yet prove weak holomorphicity or a cofactor moment bound. Independent mathematical review remains pending.

The [connection estimate](general-cofactor-connection-estimate.md#curvature-cutoff-with-vanishing-boundary) controls the intrinsic energy of a bounded function of curvature. Combining that estimate with the available first metric-trace moment gives a fixed-background BV estimate. The resulting strong convergence identifies the curvature cutoffs in [the global concentration decomposition](general-cofactor-global-integrability.md).

## Result

Let \(g_t\) be the Ricci-flat metrics in \(\alpha+tH\) on the compact Calabi–Yau threefold, where \(\alpha\) is nef, \(\nu(\alpha)=2\), and \(c_2(X)\cdot\alpha=0\). Fix a Ricci-flat metric \(g_0\), with volume measure \(\mu\), and set

\[
h_t=g_0^{-1}g_t,\qquad
d_t=\det h_t\asymp t,\qquad
S_t=\operatorname{adj}h_t,\qquad
T_t=\frac{\omega_t^2}{2},\qquad
K_t=|\operatorname{Rm}(g_t)|_{g_t}.
\tag{CS1}
\]

The determinant is constant on the manifold. The actual cohomological and Chern–Weil bounds are

\[
\sup_t\int_X\operatorname{tr}h_t\,d\mu\le C,
\qquad
\sup_t\int_X\operatorname{tr}S_t\,d\mu\le C,
\qquad
\sup_t\int_XK_t^2\,d\mu\le C.
\tag{CS2}
\]

After a subsequence there is a nonnegative \(K_\infty\in L^2(\mu)\), finite almost everywhere, such that

\[
\boxed{
K_t\longrightarrow K_\infty
\quad\text{almost everywhere, in measure, and strongly in }L^q(\mu)
\quad(1\le q<2).
}
\tag{CS3}
\]

Strong \(L^2\) convergence is not asserted. The measure limits of \(K_t^2\mu\) may still contain an energy defect.

Let \(F\) denote the ordinary finite cofactor current constructed in the [global concentration note](general-cofactor-global-integrability.md#closed-finite-part). It is positive, closed, absolutely continuous, and has rank at most one almost everywhere; it may vanish. For every bounded Borel function \(b:[0,\infty)\to\mathbb R\),

\[
\boxed{d\bigl(b(K_\infty)F\bigr)=0.}
\tag{CS4}
\]

For nonnegative \(b\), this is a positive closed current. If the cofactors are uniformly integrable, in particular if they are uniformly bounded in \(L^r\) for any \(r>1\), then \(F=T=\lim T_t\), and

\[
\boxed{d\bigl(b(K_\infty)T\bigr)=0.}
\tag{CS5}
\]

These equations give a precise meaning to saturation by curvature levels: every Borel curvature-level portion of the finite current is closed. They do not assert that those level sets are open, analytic, or leaves of an already constructed foliation.

## Fixed-background variation

For a smooth function \(f:[0,\infty)\to\mathbb R\) with \(f'\in L^2([0,\infty))\), the curvature Kato inequality is

\[
\Delta_{g_t}K_t\ge-C K_t^2
\tag{CS6}
\]

in the weak sense. Choose a convex function \(\Phi\) with

\[
\Phi''=|f'|^2,
\qquad
\Phi'(s)=\int_0^s|f'(a)|^2\,da,
\qquad
0\le\Phi'\le\|f'\|_{L^2([0,\infty))}^2.
\]

The determinant being spatially constant, integration against \(\mu\) differs from integration against \(dV_{g_t}\) by one constant factor. Integrating the chain rule and (CS6) therefore gives

\[
\begin{aligned}
0=\int_X\Delta_{g_t}\Phi(K_t)\,d\mu
&\ge\int_X|d(f(K_t))|_{g_t}^2\,d\mu
-C\int_X\Phi'(K_t)K_t^2\,d\mu.
\end{aligned}
\]

Regularization of \(K_t\) at its zero set justifies the formula. Thus

\[
\boxed{
\int_X|d(f(K_t))|_{g_t}^2\,d\mu
\le C\|f'\|_{L^2([0,\infty))}^2.
}
\tag{CS7}
\]

The constants in this note absorb the harmless choice of real or complex gradient normalization. Pointwise, for every real cotangent vector \(\xi\),

\[
|\xi|_{g_0}^2
\le(\operatorname{tr}h_t)|\xi|_{g_t}^2.
\tag{CS8}
\]

Indeed, in a \(g_0\)-unitary diagonal frame, the largest eigenvalue of \(h_t\) bounds every eigenvalue. Applying Cauchy–Schwarz to (CS8), and then (CS2) and (CS7), proves

\[
\boxed{
\|d(f(K_t))\|_{L^1(g_0,\mu)}
\le
\left(\int_X\operatorname{tr}h_t\,d\mu\right)^{1/2}
\left(\int_X|d(f(K_t))|_{g_t}^2\,d\mu\right)^{1/2}
\le C\|f'\|_{L^2([0,\infty))}.
}
\tag{CS9}
\]

Only the first trace moment is used. There is no inverse cofactor density and no \(L^2\) metric-trace estimate.

If \(f\) is bounded, (CS9) is a uniform BV bound on the fixed compact manifold. In particular, take

\[
f_*(s)=\frac{s}{1+s}.
\tag{CS10}
\]

Then \(f_*'=(1+s)^{-2}\in L^2([0,\infty))\). BV compactness gives a subsequence with \(f_*(K_t)\to u\) in \(L^1\) and almost everywhere. For \(M>0\), (CS2) gives \(\mu\{K_t>M\}\le C/M^2\); hence \(u<1\) almost everywhere. Set \(K_\infty=u/(1-u)\). It follows that \(K_t\to K_\infty\) almost everywhere. Fatou gives \(K_\infty\in L^2\), and the uniform \(L^2\) bound implies strong \(L^q\) convergence for \(q<2\). This proves (CS3).

In particular, for every bounded continuous \(f\),

\[
f(K_t)\longrightarrow f(K_\infty)
\quad\text{strongly in every finite }L^p(\mu).
\tag{CS11}
\]

For bounded smooth \(f\) with \(f'\in L^2\), lower semicontinuity also gives \(f(K_\infty)\in BV\) with the variation bound in (CS9).

## Quantitative high-curvature cutoff

Let \(\chi:[0,\infty)\to[0,1]\) be smooth, equal to one on \([0,1]\), zero on \([2,\infty)\), and nonincreasing. Put \(f_M(s)=\chi(s/M)\). Since \(\|f_M'\|_2^2=M^{-1}\|\chi'\|_2^2\),

\[
\begin{aligned}
\|d(f_M(K_t))\|_{L^1(g_0,\mu)}&\le C M^{-1/2},\\
\|1-f_M(K_t)\|_{L^1(\mu)}&\le C M^{-2}.
\end{aligned}
\tag{CS12}
\]

The same inequalities hold for \(K_\infty\), with the derivative interpreted as BV variation. These are fixed-background estimates, stronger than merely bounding the volume of the high-curvature set. They still do not give an open neighborhood of a point on which the sequence has uniformly bounded curvature.

## Identification of a weighted current

Write \(\Gamma_t(a)=S_t(\partial a,\overline\partial a)\). Equation (CS7) gives

\[
\int_X\Gamma_t(f(K_t))\,d\mu
\le C d_t\|f'\|_2^2.
\tag{CS13}
\]

Closedness of \(T_t\), the pointwise cofactor estimate

\[
|da\wedge T_t|_{g_0}^2
\le C(\operatorname{tr}S_t)\Gamma_t(a),
\]

and the cofactor mass in (CS2) imply

\[
\boxed{
\|d(f(K_t)T_t)\|_{L^1(g_0,\mu)}
\le C\sqrt{d_t}\,\|f'\|_2
\longrightarrow0.
}
\tag{CS14}
\]

Suppose first that \(S_t\) is bounded in \(L^r\), \(r>1\), and converges weakly to \(S\). Equations (CS11) and Hölder identify the product limit:

\[
f(K_t)T_t\longrightarrow f(K_\infty)T
\quad\text{as currents}.
\tag{CS15}
\]

Consequently \(d(f(K_\infty)T)=0\). The same product convergence holds under uniform integrability alone: approximate \(S_t\) by a bounded coefficient truncation and use boundedness and convergence in measure of \(f(K_t)\); the tail error is uniformly small. Thus this argument proves the smooth-weight form of (CS5) under either hypothesis.

Without uniform integrability, use the finite cofactor cutoff from [the global note](general-cofactor-global-integrability.md#curvature-weight-of-the-finite-part):

\[
T_{t,R}=\theta_R(\log\operatorname{tr}S_t)T_t
\longrightarrow T_R,
\qquad T_R\longrightarrow F\text{ in coefficient }L^1.
\tag{CS16}
\]

For fixed \(R\), the coefficients of \(T_{t,R}\) are uniformly bounded, so (CS11) identifies the joint limit as \(f(K_\infty)T_R\). The product rule, (CS14), and the logarithmic cutoff bound give

\[
\|d(f(K_t)T_{t,R})\|_{L^1}
\le C\|f\|_\infty R^{-1/2}
+C\sqrt{d_t}\,\|f'\|_2.
\tag{CS17}
\]

First let \(t\to0\), then \(R\to\infty\). This proves \(d(f(K_\infty)F)=0\) for every bounded smooth \(f\) with \(f'\in L^2\).

Let \(\lambda\) be the finite pushforward measure

\[
\lambda=(K_\infty)_*\bigl((\operatorname{tr}S_F)\mu\bigr).
\tag{CS18}
\]

Bounded smooth functions with compact support are dense in \(L^1(\lambda)\); constants can also be used. Approximate any bounded Borel \(b\) in this norm, keeping a common uniform bound. Since

\[
\|(f(K_\infty)-b(K_\infty))F\|_{L^1}
\le C\int|f-b|\,d\lambda,
\]

closedness passes to the limit. This proves (CS4), and the same argument proves (CS5).

## Disintegration and numerical pairing

In particular, for every Borel set \(A\subset[0,\infty)\),

\[
F_A=\mathbf1_{\{K_\infty\in A\}}F
\quad\text{is positive and closed},
\qquad F=F_A+F_{A^c}.
\tag{CS19}
\]

The nef class \(\alpha\) has nonnegative pairing with each positive closed current. Since \(\alpha\cdot[F]=0\), both summands in (CS19) pair trivially with \(\alpha\). This applies simultaneously to every Chern-zero nef face direction \(\gamma\) for which \(\gamma\cdot[T]=0\): positivity gives \(\gamma\cdot[F_A]=0\).

One can also disintegrate the matrix measure \(F\) by the scalar map \(K_\infty\). Equation (CS4), applied to a countable dense collection of differential-form tests, implies that the conditional positive currents are closed for \(\lambda\)-almost every curvature value. These conditional currents need not be absolutely continuous with respect to \(\mu\), even though \(F\) is. No regularity of their support is inferred.

If a smooth rank-one foliation and a smooth positive directed density are already available on an open set, (CS19) has the usual local interpretation that \(K_\infty\) is constant along almost every leaf. That interpretation is conditional on an existing foliation; it is not used to construct one here.

## Remaining boundary

The estimate (CS9) controls bounded scalar functions of intrinsic curvature in the fixed background. It controls neither the metric condition number nor a fixed-background derivative of the cofactor direction. Curvature convergence in measure permits exceptional sets that move with \(t\), and does not supply a fixed open set with bounded curvature. Consequently no bounded-curvature collapse theorem or gauge theorem is applied directly to those sets.

The [differential-inclusion note](general-cofactor-differential-inclusion.md) isolates the separate nilpotent degeneration of the transverse antiholomorphic derivative and the role of finite root mass. The [weighted twist estimate](general-cofactor-energy-defect.md) controls the intrinsic twist and the transverse Fisher term. The new compactness here makes their curvature localization exact, but passing the direction equation through the high-condition-number region remains open.

There is also an important distinction between these cutoffs and a determinant cutoff. The Fisher term controls the transverse remainder \(\mathcal R_t(\partial\log\sigma_t,\overline\partial\log\sigma_t)\); it does not control the leaf component in \(S_t\,d\sigma_t\). Thus it does not by itself imply a bound for \(d(\chi(\sigma_t)T_t)\). The differential-inclusion note gives an exact flat example with zero Fisher term and nonzero determinant-cutoff boundary. Equations (CS14) and (CS17) instead use the full curvature-gradient energy (CS13).
