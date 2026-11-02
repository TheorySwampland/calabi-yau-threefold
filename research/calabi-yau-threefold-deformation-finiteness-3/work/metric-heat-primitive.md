# A weak heat homotopy for the local Kähler form

Date: 2026-11-01. Status: an actual finite-time weak homotopy on the smooth regular locus, an exact spectral criterion for its infinite-time limit, and a scalar stochastic gain. The required local primitive has not been produced in general. New deductions await independent review.

## Result

The local primitive hypothesis of [the Čech-class criterion](metric-cech-class.md) asks only for an \(L^2\) one-form \(A\) with \(d_UA=\omega\) on an actual regular neighborhood. It does not require holomorphic coordinates or a deterministic contracting flow.

Hodge heat provides a rigorous weak homotopy for the radial residual. Its finite-time derivative identity needs no regular Lagrangian flow or weak Cartan formula. Passing to infinite time nevertheless requires removal of the harmonic projection and sufficient control of spectral mass near zero. Small \(L^q\) residual, even for \(q>3\), does not establish either condition.

The exponent \(q>3\) does give a positive stochastic result: scalar diffusion averages have controlled exponential occupation moments. The remaining stochastic difficulty is transporting two-forms compatibly with \(d\), which involves the full Weitzenböck curvature operator.

## The specified exterior complex

Let \(B\) be a relatively compact metric neighborhood in the actual limit, and write

\[
U=B\cap Z^{\rm reg}.
\]

This is a smooth, generally incomplete Riemannian manifold. Define

\[
\mathcal H_k=L^2(U,\Lambda^kT^*U),
\qquad
d_k=d_{k,\max},
\tag{1}
\]

where \(d_{k,\max}\) consists of the \(L^2\) forms whose ordinary distributional exterior derivative on \(U\) is also \(L^2\). These are closed densely defined operators, and \(d_{k+1}d_k=0\). Put \(\delta_k=d_{k-1}^*\). The nonnegative closed quadratic form

\[
Q_k(v)=\|d_kv\|_2^2+\|\delta_kv\|_2^2,
\quad
\operatorname{Dom}Q_k=\operatorname{Dom}d_k\cap\operatorname{Dom}\delta_k
\tag{2}
\]

defines a self-adjoint Laplacian \(\Delta_k\). Its heat semigroup is \(H_t^{(k)}=e^{-t\Delta_k}\).

This is the maximal de Rham Hilbert complex, not an assertion that minimal and maximal extensions coincide. The abstract framework is [Brüning–Lesch, *Hilbert complexes*, JFA 108 (1992), §§2–3](https://doi.org/10.1016/0022-1236(92)90147-B). Its application to maximal de Rham extensions on incomplete manifolds is recalled explicitly in [Brüning–Lesch, *Kähler–Hodge Theory for Conformal Complex Cones*, p. 439](https://www.mathematik.hu-berlin.de/~geomanal/bruening_publications/br1993_lesch.pdf#page=1). No cone theorem from that second paper is assumed here.

In particular, the adjoint in (2) retains the boundary realization determined by (1), both at the outer boundary and at incomplete ends. Compact-test calculations alone do not identify that domain.

## The radial residual

Suppose a real function \(\varphi\), smooth on \(U\), satisfies

\[
A_0=d^c\varphi\in\mathcal H_1,
\qquad
e=\omega-dd^c\varphi\in\mathcal H_2.
\tag{3}
\]

The bounded gradient and Hessian estimates in [the radial Poisson construction](metric-radial-poisson-weight.md) are the relevant source of these integrability properties whenever the corresponding potential has been supplied on the actual neighborhood. On finite-volume neighborhoods, \(L^q\) control for \(q>3\) implies the stated \(L^2\) control. No convergence of form heat operators from the approximants is being presumed.

One has \(d_2e=0\) and \(A_0\in\operatorname{Dom}d_1\). With the normalization of that construction, constant \(\Delta\varphi=6\) also gives

\[
\Lambda_\omega e=0,
\qquad \delta_{\rm formal}e=0
\quad\text{on }U.
\tag{4}
\]

Indeed \(\omega\) is parallel, while the Kähler identity expresses \(\delta dd^c\varphi\) as a fixed multiple of \(d^c\Delta\varphi\). Thus \(e\) is a primitive, formally harmonic two-form in the interior.

Equation (4) does **not** imply that \(e\) belongs to \(\ker\Delta_2\) for the domain (2). Interior harmonicity is distinct from satisfying the adjoint boundary condition. Heat stationarity below refers only to the latter kernel.

## The finite-time weak identity

**Theorem 1.** Let \(e\in\mathcal H_2\cap\ker d_2\). For \(T>0\), define

\[
F_T(\lambda)=
\begin{cases}
(1-e^{-T\lambda})/\lambda,&\lambda>0,\\
T,&\lambda=0,
\end{cases}
\qquad
A_T=\delta_2F_T(\Delta_2)e.
\tag{5}
\]

Then \(A_T\in\operatorname{Dom}d_1\), and

\[
d_1A_T=e-H_T^{(2)}e.
\tag{6}
\]

If \(\mu_e\) is the spectral measure of \(\Delta_2\) associated with \(e\), then

\[
\|A_T\|_2^2
=\int_{(0,\infty)}
\frac{(1-e^{-T\lambda})^2}{\lambda}\,d\mu_e(\lambda)
\le T\|e\|_2^2.
\tag{7}
\]

Consequently the data (3) give the actual distributional identity

\[
d_U(A_0+A_T)=\omega-H_T^{(2)}e
\quad\text{on }U.
\tag{8}
\]

**Proof.** The closed sector \(\ker d_2\) reduces the Hilbert-complex Laplacian. On that sector the Laplacian is \(d_1d_1^*\). This can also be used directly as the construction: for the closed operator \(T_1=d_1\), apply spectral calculus to the self-adjoint operator \(T_1T_1^*\). The orthogonal complement of \(\ker d_2\) is contained in \(\ker T_1^*\), so this construction agrees with \(\Delta_2\) on closed data.

The functions \(F_T\) and \(\lambda F_T\) are bounded. Hence \(F_T(\Delta_2)e\) lies in the Laplacian domain, remains closed, and

\[
d_1\delta_2F_T(\Delta_2)e
=\Delta_2F_T(\Delta_2)e
=(I-H_T^{(2)})e.
\]

This proves (6) as an identity of \(L^2\) forms, hence also in ordinary distributions on \(U\). Since the input is closed, its quadratic-form energy has only the \(\delta_2\) term. Therefore

\[
\|\delta_2F_T(\Delta_2)e\|_2^2
=\int_{(0,\infty)}\lambda F_T(\lambda)^2\,d\mu_e(\lambda).
\]

The elementary inequality \((1-e^{-s})^2\le s\), \(s\ge0\), proves (7). Finally \(d_UA_0=\omega-e\) gives (8). ∎

One may read \(F_T(\Delta_2)e\) as \(\int_0^T H_t^{(2)}e\,dt\). Formula (5) specifies the domain of its subsequent codifferential. Thus (8) is not a formal interchange of an unbounded operator and an integral, and it does not use differentiable pullbacks of a measurable flow.

## The exact infinite-time condition

Let \(P_2\) be the orthogonal projection onto

\[
\mathcal K_2=\ker d_2\cap\ker\delta_2=\ker\Delta_2.
\]

The spectral theorem gives \(H_T^{(2)}e\to P_2e\) strongly in \(L^2\). Moreover, (7) gives the following exact criterion.

**Corollary 2.** For closed \(e\), an \(L^2\) primitive \(A\in\operatorname{Dom}d_1\) with \(d_1A=e\) exists if and only if

\[
P_2e=0,
\qquad
\int_{(0,\infty)}\frac1\lambda\,d\mu_e(\lambda)<\infty.
\tag{9}
\]

Under (9), \(A_T\) converges in \(L^2\) to the least-norm primitive of \(e\). Its squared norm equals the second integral in (9).

**Proof.** If (9) holds, dominated spectral convergence makes \(A_T\) Cauchy in \(L^2\), and (6) makes \(d_1A_T\to e\). Closedness of \(d_1\) gives the primitive. It lies in \((\ker d_1)^\perp\), since every \(A_T\) is in the range of \(d_1^*\), so it has least norm. Conversely the polar decomposition of \(d_1\) identifies a least-norm primitive with \((d_1d_1^*)^{-1/2}e\). Its existence implies both conditions in (9) and the norm formula. ∎

For (3), these are also necessary and sufficient for \(\omega\) to have an \(L^2\) primitive on this fixed \(U\), because \(e=\omega-d_1A_0\). In particular,

\[
P_2e=P_2\omega.
\tag{10}
\]

Changing the approximate potential cannot change this projection. A spectral gap on the nonzero spectrum would imply the integral condition in (9), but neither such a gap nor closed range is assumed. Vanishing projection alone is insufficient when positive spectrum accumulates at zero with excessive mass for this datum.

The [Eguchi–Hanson bolt calculation](metric-radial-bolt-residue.md) gives an actual Ricci-flat warning: residuals with exact constant trace and small norms in every finite \(L^q\) can still carry a nonzero real period on an approximating neighborhood. Thus norm smallness at one conical scale does not kill the projection in (9). The limiting cone in that example does have an exact Kähler form; it is not a counterexample to the target on the actual limiting regular locus.

## A scalar stochastic gain when \(q>3\)

The finite-exponent Hessian control has a consequence stronger than the corresponding deterministic occupation estimate. Let \(X_t\) be a scalar Markov diffusion, possibly killed on leaving a domain, whose transition kernel satisfies

\[
\sup_x\|p_t(x,\cdot)\|_{L^{q'}}
\le C\bigl(1+t^{-3/q}\bigr),
\qquad 0<t\le1,
\qquad q>3.
\tag{11}
\]

A six-dimensional local Gaussian bound supplies this estimate. For a nonnegative function \(b\in L^q\), Hölder and integration in time give

\[
\sup_x\mathbb E_x\int_0^t b(X_s)\,ds
\le C_q\|b\|_q\bigl(t+t^{1-3/q}\bigr),
\qquad 0<t\le1.
\tag{12}
\]

The exponent \(1-3/q>0\) is the gain at issue. If \(\theta=C_q\lambda\|b\|_q<1\), Khasminskii's lemma and the Markov property imply

\[
\sup_x\mathbb E_x
\exp\left(\lambda\int_0^T b(X_s)\,ds\right)
\le(1-\theta)^{-\lceil T\rceil}.
\tag{13}
\]

For \(\theta\le1/2\), this is at most \(2\exp(2\theta T)\). The exponential growth rate therefore tends to zero with \(\|b\|_q\). The precise ordinary probabilistic input is [Erbar–Rigoni–Sturm–Tamanini, *Tamed Spaces*, Lemma 2.24(i), p. 17](https://cvgmt.sns.it/media/doc/paper/4946/Tamed_Spaces.pdf#page=17). Equivalently, one can expand the exponential into time-ordered integrals; (12) bounds their successive factors, and iteration over unit intervals yields (13).

This establishes the scalar averaging gain under the stated heat-kernel hypothesis. It does not assert that every proposed drift or stochastic coupling has uniform constants in (11). In particular no all-time Euclidean heat decay is imposed on a confined or stationary diffusion.

## Why two-form transport remains different

On smooth regular regions, the de Rham-compatible form heat operator obeys

\[
\Delta_k=\nabla^*\nabla+\mathcal R_k.
\tag{14}
\]

For one-forms, \(\mathcal R_1\) is the Ricci endomorphism. For two-forms, \(\mathcal R_2\) also contains the full Riemann curvature operator, which need not vanish in the Ricci-flat setting.

This distinction persists in stochastic transport. [Elworthy–Le Jan–Li, *On the geometry of diffusion operators and stochastic flows*, Proposition 2.3.1, (2.3.3), printed p. 36](https://www.xuemei.org/On_the_geometry_of_diffusion_operators_and_stochastic_flows-book-1%20copy.pdf#page=37) gives the exterior-calculus-compatible generator. Their Theorem 2.4.2, (2.4.5), p. 42, separates the Ricci and full-curvature terms in \(\mathcal R_k\), and Theorem 3.3.7, (3.3.11), p. 66, exhibits that curvature damping in the filtered form transport.

Consequently, applying (13) only to the Hessian defect does not control the two-form transport required for a stochastic replacement of (8). Taking the exterior square of Ricci-damped parallel transport omits the additional \(\mathcal R_2\) term; in general it no longer represents an operator commuting with \(d\), so it supplies no exterior-derivative homotopy identity.

Although \(\mathcal R_2\omega=0\) for the initial parallel Kähler form, a drift with imperfect radial Hessian produces other two-form components. In particular the primitive residual need not lie in that curvature kernel. Thus the initial parallelism does not remove the subsequent curvature contribution. Domain boundary conditions are a further issue; the actual weak identity proved here uses the specified maximal complex throughout.

## Remaining target

The finite-time formula (8) closes the weak-identity step for one concrete heat construction. To obtain the local primitive required by [the approximate-polarization selector](metric-approximate-polarization-selector.md), this construction still needs the two datum-specific conditions (9) on some actual neighborhood of each point.

The scalar Khasminskii estimate supplies a potential ingredient for a different averaged homotopy, but not its de Rham-compatible two-form bound. Neither the existence of a bounded residual nor its small \(L^q\) norm currently proves the needed spectral cancellation, negative spectral moment, or stochastic transport estimate. The local primitive and the resulting general selector remain unresolved.
