# The outer cutoff has a positive capacity cost

Date: 2026-11-01. Status: an explicit calculation testing the proposed multiscale scalar correction. It obstructs an unweighted cutoff strategy and a uniform global weighted scalar inverse on compact manifolds; it does not obstruct a genuinely local solver.

## The cone calculation

Let \(C(Y)\) be a six-dimensional Kähler metric cone, with volume measure \(r^5\,dr\,d\mu_Y\). Let \(F\) be a nonzero homogeneous holomorphic function of degree \(\lambda>0\), so

\[
F(r,y)=r^\lambda f(y),
\qquad A_F=\int_Y|f|^2\,d\mu_Y>0.
\tag{1}
\]

Assume \(A_F<\infty\), as holds for the cone functions used in the current realization problem. For a real cutoff \(\chi\), equal to one on \(B_1\) and zero outside \(B_R\), the outer correction error is

\[
\alpha=F\bar\partial\chi.
\]

Use the convention \(|\bar\partial\chi|^2=|d\chi|^2/2\). Since the radial derivative is one component of the full gradient,

\[
\|\alpha\|_2^2
\ge\frac12\int_Y|f(y)|^2
\int_1^R |\partial_r\chi(r,y)|^2r^{2\lambda+5}\,dr\,d\mu_Y.
\tag{2}
\]

Along almost every ray, \(\int_1^R\partial_r\chi\,dr=-1\). Cauchy–Schwarz therefore gives

\[
\int_1^R|\partial_r\chi|^2r^{2\lambda+5}\,dr
\ge\left(\int_1^Rr^{-2\lambda-5}\,dr\right)^{-1}.
\]

Consequently

\[
\boxed{\quad
\|F\bar\partial\chi\|_2^2
\ge\frac{A_F}{2}\,
\frac{2\lambda+4}{1-R^{-2\lambda-4}}.
\quad}
\tag{3}
\]

This holds for nonradial cutoffs as well. No monotonicity assumption on \(\chi\) is needed. The infimum is sharp: the radial Sobolev cutoff on \(1<r<R\) is

\[
\chi_R(r)=
\frac{r^{-2\lambda-4}-R^{-2\lambda-4}}
{1-R^{-2\lambda-4}},
\tag{4}
\]

with constant extensions on the two complementary regions. Smooth cutoffs approximate its energy. Thus even the best cutoff across arbitrarily many radial scales has a positive limiting error cost. A logarithmic cutoff cannot make this unweighted error tend to zero.

Equation (3) concerns the outer term in

\[
\bar\partial(\chi F)=F\bar\partial\chi.
\]

It does not concern small errors already supported in the interior, which are covered by [the supported-error theorem](metric-radial-local-coercivity.md#a-supported-error-theorem-on-the-compact-strict-cy-sequence).

## What a decaying weight changes

For the density \(w_a(r)=(1+r^2)^{-a}\), the same calculation gives the sharp infimum

\[
\inf_\chi\|F\bar\partial\chi\|_{L^2(w_a)}^2
=\frac{A_F}{2J_a(R)},
\qquad
J_a(R)=\int_1^R r^{-2\lambda-5}(1+r^2)^a\,dr.
\tag{5}
\]

There are three regimes:

* If \(a<\lambda+2\), then \(J_a(\infty)<\infty\), and a positive error floor remains.
* If \(a=\lambda+2\), then \(J_a(R)\sim\log R\), and the squared error is asymptotic to \(A_F/(2\log R)\).
* If \(a>\lambda+2\), then the squared error is asymptotic to
    \[
    A_F(a-\lambda-2)R^{-2(a-\lambda-2)}.
    \]

For the source norm with the additional factor \((1+r^2)\), as in the complete weighted estimate of [Sun–Zhang, Theorem 2.4](https://arxiv.org/html/2610.29891v1#S2.SS2), replace \(a\) by \(a-1\) in (5). Its cutoff threshold is therefore \(a=\lambda+3\). This is a direct calculation, not an assertion that a corresponding local or compact-manifold inverse exists.

Thus a sufficiently decaying weight can make the outer error small. The remaining question is whether the relevant scalar inverse has a uniform estimate with that weight. The global inverse on a compact CY cannot have the required uniform bound, as the next calculation shows.

## A global weighted inverse must deteriorate under rescaling

Fix any connected compact Kähler manifold \(X\) of complex dimension three. Choose a holomorphic coordinate \(z\) near \(p\), with \(z(p)=0\) and \(dz(p)\ne0\), and a smooth real cutoff \(\chi\) supported in that coordinate neighborhood and equal to one near \(p\). Its transition region is a fixed positive distance from \(p\). For \(r\downarrow0\), set

\[
g_r=r^{-2}g,
\qquad f_r=\frac{\chi z}{r},
\qquad \alpha_r=\bar\partial f_r
=\frac{z}{r}\bar\partial\chi,
\qquad
w_{r,a}=\bigl(1+d_g(p,\cdot)^2/r^2\bigr)^{-a}.
\tag{6}
\]

The data \(\alpha_r\) are smooth, closed, and supported in the fixed transition annulus. On that annulus, \(|\alpha_r|_{g_r}\) is uniformly bounded, \(dV_{g_r}=r^{-6}dV_g\), and \(w_{r,a}\asymp r^{2a}\). Hence

\[
\|\alpha_r\|_{L^2(X,g_r,w_{r,a})}
\le C r^{a-3}.
\tag{7}
\]

Every global scalar solution of \(\bar\partial u_r=\alpha_r\) has the form

\[
u_r=f_r-c_r,
\tag{8}
\]

because global holomorphic functions on a connected compact complex manifold are constant. On the rescaled unit ball, \(f_r=z/r\) converges to a nonzero complex linear function on the Euclidean tangent ball. Its weighted variance modulo constants is positive. Consequently there is \(c_0>0\), independent of small \(r\) and of \(c_r\), such that

\[
\|u_r\|_{L^2(B_{g_r}(p,1),g_r,w_{r,a})}\ge c_0.
\tag{9}
\]

For \(a>3\), (7)–(9) imply that any global solution estimate using the data norm in (7), even if its solution norm is measured only on the rescaled unit ball, needs an operator constant at least

\[
c\,r^{-(a-3)}.
\tag{10}
\]

If the data norm contains the additional factor \((1+d_g(p,\cdot)^2/r^2)\), its upper bound is \(Cr^{a-4}\), and the corresponding inverse constant diverges at least as \(cr^{-(a-4)}\) for \(a>4\). These are the degree-one cases of the weighted cutoff thresholds above.

This example already occurs on one fixed smooth compact manifold. It does not use singular convergence, changing topology, or failure of \(H^{0,1}\)-vanishing. In particular it applies to a fixed compact strict CY, where the unweighted mean-zero scalar solver exists. The deterioration concerns the desired rescaled weighted estimate, not existence of the global primitive.

## A closed extension needs an interior buffer

There is a separate exact calculation for the suggested closed-extension procedure. It already uses harmonic error forms. Work on \(\mathbf C^n\), \(n\ge2\), with its Euclidean metric, and let \(P\) be the \(L^2\) orthogonal projection onto distributionally \(\bar\partial\)-closed \((0,1)\)-forms. Put

\[
f_p=z_1^p\overline z_2,
\qquad \alpha_p=\bar\partial f_p=z_1^p\,d\overline z_2,
\qquad p=0,1,2,\ldots.
\tag{11}
\]

These forms are both closed and coclosed, and hence Hodge-harmonic. If \(\chi=\chi(|z|^2)\) is any smooth compactly supported radial cutoff equal to one on a neighborhood of the unit ball, then

\[
P(\chi\alpha_p)=\frac1{n+p}\alpha_p
\quad\text{on the unit ball}.
\tag{12}
\]

Here is a direct derivation. Write \(s=|z|^2\), and seek the scalar Euclidean Poisson solution in the form \(u=A(s)f_p\), with \(A(\infty)=0\). Since \(f_p\) is harmonic and bihomogeneous of degrees \((p,1)\), the equation \(\Delta_{\bar\partial}u=\bar\partial^*(\chi\alpha_p)\) becomes

\[
s A''+(n+p+1)A'=\chi'(s).
\]

The solution regular at the origin satisfies

\[
A'(s)=s^{-n-p-1}\int_0^s t^{n+p}\chi'(t)\,dt.
\]

It is constant where \(\chi=1\), and integration in \(s\) gives

\[
A(0)=-\int_0^\infty A'(s)\,ds
=-\frac1{n+p}\int_0^\infty\chi'(t)\,dt
=\frac1{n+p}.
\]

The Euclidean Fourier/Hodge decomposition identifies \(P(\chi\alpha_p)=\bar\partial u\), proving (12). Thus neither a longer transition region nor a logarithmic radial profile improves this particular projection step: its matching residual has factor \(1-1/(n+p)\), which approaches one at high degree.

The failure without an interior buffer is stronger than a limitation of this projection choice. Let \(E\) be extension by zero from the unit ball and \(R\) restriction to it. Approximating its characteristic function by radial cutoffs in \(L^2\), (12) gives

\[
RPE\alpha_p=\frac1{n+p}\alpha_p.
\tag{13}
\]

For every global \(L^2\) closed form \(\beta\) with \(R\beta=\alpha_p\), orthogonality of \(P\) gives

\[
\langle\beta,PE\alpha_p\rangle=\|\alpha_p\|_{L^2(B_1)}^2,
\qquad
\|PE\alpha_p\|_2^2=
\frac1{n+p}\|\alpha_p\|_{L^2(B_1)}^2.
\]

Cauchy–Schwarz proves a lower bound attained by \(\beta=(n+p)PE\alpha_p\). Therefore

\[
\boxed{\quad
\inf_{\bar\partial\beta=0,\ \beta|_{B_1}=\alpha_p}
\|\beta\|_{L^2(\mathbf C^n)}
=\sqrt{n+p}\,\|\alpha_p\|_{L^2(B_1)}.
\quad}
\tag{14}
\]

This rules out a uniform closed-extension bound when the matching region and the region measuring the data are the same ball, even for smooth harmonic forms. It does **not** rule out the buffered problem. If matching is required only on \(B_\rho\), \(0<\rho<1\), scaling (14) gives

\[
\inf_{\bar\partial\beta=0,\ \beta|_{B_\rho}=\alpha_p}
\|\beta\|_2
=\sqrt{n+p}\,\rho^{p+n}\|\alpha_p\|_{L^2(B_1)}.
\tag{15}
\]

For fixed \(\rho<1\) the coefficient is bounded over \(p\). Thus high-degree harmonic errors defeat a uniform same-ball contraction, while an actual inner buffer suppresses precisely these model modes. Producing such buffered control uniformly on the varying Ricci-flat neighborhoods remains a separate question.

## Consequence for the local construction

There are two distinct obstacles to the proposed cutoff iteration. Without a decaying weight, (3) prevents the outer cutoff error from becoming small even on an exact cone. With a sufficiently decaying weight, the error can be small, but (10) prevents replacing the local inverse by a uniformly controlled global scalar inverse on the compact approximants.

A genuinely local solution can retain a nonconstant holomorphic remainder and is not subject to (8). Likewise (14) does not exclude an extension that agrees only on a strictly smaller ball. These calculations leave the buffered local Neumann, Runge, and closed-extension problems open. They show why logarithmic cutoffs, the existing global scalar correction, and an unbuffered projection contraction do not close them. Meromorphic functions and sections of nontrivial line bundles are outside this scalar argument.
