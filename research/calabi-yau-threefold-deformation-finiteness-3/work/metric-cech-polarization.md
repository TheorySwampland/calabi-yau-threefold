# Approximate polarization from the metric Čech class

Date: 2026-11-01. Status: new polarization construction and bundle gap, awaiting independent review. Local primitive production and the subsequent peak-section construction are separate steps.

## Result

Local square-integrable primitives of the limiting Kähler form supply more than a surviving topological line bundle. They produce integral holomorphic line bundles on a subsequence of the smooth approximants whose curvatures, after rescaling the metrics, approach the rescaled Kähler forms above the critical exponent. No analytic realization of the limit is used.

Let \(X_i\) be smooth projective strict CY threefolds, with

\[
\int_{X_i}\omega_i^3=1,\qquad \operatorname{diam}(X_i,g_i)\le D,
\]

converging to a compact noncollapsed metric limit \(Z\). Write \(U=Z^{\rm reg}\), and let \(\omega\) be its parallel limiting Kähler form. Assume the local \(L^2\)-primitive hypothesis of [the Čech-class theorem](metric-cech-class.md). Retain the realization-free one-form gap and its ordinary Sun–Wang–Zhang source dependency from [the regular-period theorem](metric-regular-period-gap.md).

**Theorem 1.** There are a subsequence \(i_\nu\), integers \(q_\nu\to\infty\), and Hermitian holomorphic line bundles \(L_\nu\to X_{i_\nu}\), with normalized Chern forms \(\Theta_\nu\), such that for every fixed \(1\le p<4\),

\[
\Theta_\nu=q_\nu\omega_{i_\nu}+E_\nu,\qquad
\|E_\nu\|_{L^p(g_{i_\nu})}\longrightarrow0,\qquad
\|\Lambda_{i_\nu}E_\nu\|_\infty\longrightarrow0.
\tag{1}
\]

For the rescaled metrics \(g'_\nu=q_\nu g_{i_\nu}\), with Kähler forms \(\omega'_\nu=q_\nu\omega_{i_\nu}\), this gives

\[
\|\Theta_\nu-\omega'_\nu\|_{L^3(g'_\nu)}\to0,\qquad
\|\Theta_\nu-\omega'_\nu\|_{L^p(g'_\nu)}\to0
\quad(3<p<4),\qquad
\Lambda_{g'_\nu}\Theta_\nu\to3\ \text{uniformly}.
\tag{2}
\]

There is also a uniform positive Dolbeault gap on \(L_\nu\)-valued \((0,1)\)-forms for the rescaled metrics. The integers satisfy

\[
\frac{L_\nu^3}{q_\nu^3}\longrightarrow1.
\tag{3}
\]

The subsequence can be chosen beyond any prescribed index thresholds, and the errors can be made to decay at any prescribed rate on a finite list of exponents increasing with \(\nu\). In particular, if \(\eta(X_i)\to\infty\), one can arrange simultaneously \(\eta(X_{i_\nu})/(M_\nu q_\nu)^3\to\infty\), where \(M_\nu=\operatorname{lcm}(1,\ldots,\nu)\).

This theorem does not infer nefness or basepoint freeness from (1). It supplies a genuine integral holomorphic curvature package for the separate peak-section argument.

## Finite integral data and bounded transgression

By [the sheaf construction](metric-cech-class.md#the-sheaf-construction), \(\omega\) determines a class \(\kappa_\omega\in\check H^2(Z,\mathbf R)\). Change of coefficients for compact metric spaces gives a finite expression

\[
\kappa_\omega=\sum_{j=1}^r a_j\,c_1(E_j)_{\mathbf R},
\qquad a_j\in\mathbf R,
\tag{4}
\]

with actual topological line bundles \(E_j\to Z\). The finite list and its coefficients are fixed from now on.

Choose classifying maps \(F_j:Z\to\mathbf P^{N_j}\) in the correct homotopy classes, Lipschitz on \(Z\) and smooth on \(U\). The topological map construction is in [metric-topological-line-selector.md](metric-topological-line-selector.md#transfer-of-an-actual-line-bundle). Smoothness on \(U\) can be added by smoothing the Euclidean coordinate functions there, with a uniform derivative bound and pointwise errors tending to zero at \(S\), and projecting from a tubular neighborhood of the target. Regular endpoints are joined by the retained regular minimizing-geodesic theorem, so the derivative bound on \(U\) gives the global Lipschitz bound. Uniformly small approximation preserves the homotopy class.

Put \(\alpha_j=F_j^*\Omega_j\), normalized by \([\Omega_j]=c_1(\mathcal O(1))\). These are smooth bounded closed real forms on \(U\). Local projective connection forms are bounded primitives; the Čech class assigned to their curvature by the fine sheaf construction is exactly \(c_1(E_j)_{\mathbf R}\). This is the usual exponential-transition calculation, not a singular de Rham comparison.

Equation (4) and that sheaf construction therefore give a global \(A_0\in L^2(U)\) with

\[
d_UA_0=\omega-\sum_j a_j\alpha_j.
\tag{5}
\]

The right side is bounded. The [bounded Coulomb-transgression theorem](metric-bounded-transgression.md) replaces \(A_0\) by a smooth bounded one-form \(A\) with the same exterior derivative. That theorem uses Jiang–Naber's finite \(\mathcal H^2(S)\), critical four-capacity, and truncated refined-Kato testing; no singular Hodge-domain equality is silently used here.

## Correct each integral class separately

Transfer the finitely many maps \(F_j\) to smooth maps \(F_{j,i}:X_i\to\mathbf P^{N_j}\), with uniformly bounded derivative and smooth convergence on every fixed regular core. Set

\[
E_{j,i}=F_{j,i}^*\mathcal O(1),\qquad
\alpha_{j,i}=F_{j,i}^*\Omega_j.
\]

The forms \(\alpha_{j,i}\) are uniformly bounded, closed and integral. Their type errors need not tend to zero. Nevertheless, the same minimal correction as in [metric-form-correction.md](metric-form-correction.md) gives

\[
\bar\partial\beta_{j,i}=\alpha_{j,i}^{0,2},\qquad
\bar\partial^*\beta_{j,i}=0,\qquad
\theta_{j,i}=\alpha_{j,i}-d(\beta_{j,i}+\overline{\beta_{j,i}}),
\tag{6}
\]

with

\[
\|\beta_{j,i}\|_\infty\le C,\qquad
\|\theta_{j,i}\|_{L^p}\le C_p\quad(p<4),\qquad
\Lambda_i\theta_{j,i}=\Lambda_i\alpha_{j,i}.
\tag{7}
\]

Here the one-form gap bounds the minimal solution in \(L^2\), the weighted Dirac estimate bounds it in \(L^\infty\), and regularity-scale summation gives the derivative bound. Smallness was only needed in the earlier application to make these bounds tend to zero; bounded data suffice for (7).

Modify the pulled-back unitary connection as in [the holomorphic-selector construction](metric-holomorphic-selector.md#input-from-the-limit-and-the-form-correction). The curvature \(\theta_{j,i}\) defines a holomorphic line bundle \(\mathcal L_{j,i}\) on the same topological bundle \(E_{j,i}\), with its supplied Hermitian metric.

After one diagonal subsequence, local elliptic regularity gives smooth regular-core limits \(\beta_j\) and \(\theta_j\). The former are bounded; the latter are real closed \((1,1)\)-forms, and their traces are bounded. Define

\[
A'=A+\sum_j a_j(\beta_j+\overline{\beta_j}).
\]

It is bounded and smooth on \(U\), and

\[
G:=d_UA'=\omega-\sum_j a_j\theta_j
\tag{8}
\]

has type \((1,1)\) and bounded trace. Its full norm is in every \(L^p\), \(p<4\), but need not be bounded.

## A scalar potential for the type correction

**Lemma 2.** The real form \(G\) in (8) has a global potential

\[
G=dd^c\varphi\quad\text{on }U,\qquad
\varphi\in W^{1,2}(Z)\cap\operatorname{Lip}(Z),
\tag{9}
\]

where \(d^c=\tfrac i2(\bar\partial-\partial)\).

**Proof.** Put \(a=(A')^{0,1}\). It is bounded, and \(\bar\partial a=0\) on \(U\). On scalar \(W^{1,2}(Z)\), the identity

\[
\|\bar\partial f\|_2^2=\tfrac12\|df\|_2^2
\tag{10}
\]

follows first for smooth compactly supported regular functions by the Kähler identity, and then by density. The density uses scalar Lipschitz approximation and ordinary two-capacity cutoffs; it does not assert form-domain density. Together with the scalar Poincaré inequality, (10) gives a mean-zero variational solution \(f\in W^{1,2}(Z;\mathbf C)\) of

\[
\int\langle\bar\partial f,\bar\partial h\rangle
=\int\langle a,\bar\partial h\rangle.
\tag{11}
\]

The residual \(b=a-\bar\partial f\) is \(L^2\), smooth on \(U\) by interior ellipticity, and satisfies

\[
\bar\partial b=0,\qquad \bar\partial^*b=0.
\]

Thus \(\mathscr Db=0\) for \(\mathscr D=\sqrt2(\bar\partial+\bar\partial^*)\), and Ricci-flatness gives \(\nabla^*\nabla b=0\) on \(U\).

For this harmonic spinor, the refined Kato inequality is

\[
|d|b||^2\le\tfrac56|\nabla b|^2.
\tag{12}
\]

One direct algebraic proof uses Clifford contraction \(c:T^*\otimes\mathscr S\to\mathscr S\), for which \(cc^*=6I\). Since \(\nabla b\in\ker c\), the projection of \(v\otimes b/|b|\), \(|v|=1\), to this kernel has squared norm \(1-1/6\). Pairing with \(\nabla b\) yields (12). This is the standard refined Kato argument; compare [Calderbank–Gauduchon–Herzlich, *Refined Kato inequalities and conformal weights in Riemannian geometry*](https://people.bath.ac.uk/dmjc20/Papers/kato.pdf).

Use the critical four-capacity cutoffs \(\chi_\ell\) supplied in [metric-bounded-transgression.md](metric-bounded-transgression.md#critical-capacity-of-the-singular-set). For \(B=(|b|^2+\delta^2)^{1/2}\), \(\delta>0\), and fixed \(N>0\), test the regular rough-harmonic equation with

\[
\chi_\ell^2h_N(B)b,\qquad h_N(t)=\min\{1,N/t\}.
\]

The bound \(t h_N'(t)\ge-h_N(t)\) and (12) retain positive gradient coercivity. The cutoff cross term gives

\[
\int_U\chi_\ell^2h_N(B)|\nabla b|^2
\le C N\|B\|_2\|d\chi_\ell\|_4^2\longrightarrow0.
\tag{13}
\]

For fixed \(N,\delta\), the weight is everywhere positive, so \(\nabla b=0\). Its norm is constant on the connected regular locus; hence it is bounded. The inherited vanishing of bounded parallel regular one-forms then gives \(b=0\). This argument proves the needed removability instead of assuming that the residual belongs to a preferred singular Hodge domain.

Consequently \(\bar\partial f=a\). Writing \(f=u+iv\) and using reality of \(A'\), one has

\[
A'=du+2d^cv,\qquad G=dd^c(2v).
\]

Set \(\varphi=2v\). It belongs to \(W^{1,2}(Z)\). Taking the Kähler trace in (8) gives a bounded scalar Poisson right-hand side on \(U\). Ordinary two-capacity cutoffs extend this equation weakly across \(S\): the boundary error is bounded by \(\|d\varphi\|_2\|d\chi_\ell\|_2\). The compact Ricci-limit Poisson regularity theorem of [Honda, arXiv:1410.3296v5, Theorem 1.1](https://arxiv.org/pdf/1410.3296v5) makes the mean-zero representative of \(\varphi\) Lipschitz. This proves (9). ∎

## A harmonic real approximation of the Kähler classes

Let \(\mathscr P_i f=\Lambda_i dd^cf\), a fixed normalization of the scalar Laplacian. Put

\[
t_{j,i}=\Lambda_i\theta_{j,i},\qquad
\tau_i=\frac{1}{\operatorname{Vol}(X_i)}
\int_{X_i}\sum_j a_jt_{j,i}\,dV_{g_i}.
\]

These functions are uniformly bounded and converge smoothly on regular cores. By Lemma 2 and the weak global Poisson equation, their limiting average is \(3\), so \(\tau_i\to3\).

Solve the mean-zero scalar equations

\[
\mathscr P_i\varphi_i=\tau_i-\sum_j a_jt_{j,i}.
\tag{14}
\]

Uniform scalar Poisson bounds give bounded \(\varphi_i\) and bounded gradients. [Cheeger–Naber, Theorem 7.20](https://annals.math.princeton.edu/wp-content/uploads/annals-v182-n3-p05-p.pdf#page=53) gives uniform Hessian \(L^p\) bounds for \(p<4\). The solutions converge smoothly on every regular core to the mean-zero potential \(\varphi\) in Lemma 2: compact weak Poisson convergence identifies the limit, and uniqueness fixes the additive constant. Equivalently, one can use the uniform Lipschitz bounds, the weak equation, and interior elliptic convergence.

Define

\[
\xi_i=\sum_j a_j\theta_{j,i}+dd^c\varphi_i.
\tag{15}
\]

It is real, closed and of type \((1,1)\), with constant trace \(\Lambda_i\xi_i=\tau_i\); hence it is Hodge-harmonic by the Kähler identities. It converges smoothly to \(\omega\) on regular cores and has uniform \(L^p\) bounds for \(p<4\). Exhausting by regular cores and using Hölder on the small-volume complements gives

\[
\|\xi_i-\omega_i\|_{L^p}\longrightarrow0
\qquad(p<4).
\tag{16}
\]

For each claimed exponent, use a slightly larger exponent below four to bound the complement. This is the strong approximation that would not follow from the direct cutoff transfer of \(A\) alone.

## Integral approximation and rescaling

Simultaneous rational approximation supplies integers \(q_\nu\to\infty\) and \(m_{j,\nu}\) with

\[
\delta_{j,\nu}:=m_{j,\nu}-q_\nu a_j\longrightarrow0.
\tag{17}
\]

If all coefficients are rational, take growing multiples of a common denominator. Negative integers in (17) correspond to dual tensor powers.

For each \(\nu\) and \(i\), take the holomorphic bundle

\[
L_{\nu,i}=\bigotimes_j\mathcal L_{j,i}^{\,m_{j,\nu}}
\]

and change its Hermitian metric by the scalar potential \(q_\nu\varphi_i\), with the standard curvature normalization. Its normalized Chern form is

\[
\Theta_{\nu,i}
=\sum_jm_{j,\nu}\theta_{j,i}+q_\nu dd^c\varphi_i
=q_\nu\xi_i+\sum_j\delta_{j,\nu}\theta_{j,i}.
\tag{18}
\]

First require the errors in (17) to be smaller than prescribed numbers tending to zero as fast as needed, allowing for the finitely many constants in (7) used at step \(\nu\). Simultaneous approximation still allows \(q_\nu\to\infty\). Next choose \(i=i_\nu\) sufficiently large that (16), multiplied by \(q_\nu\), has the same prescribed smallness for a sequence of exponents increasing to four, and that \(q_\nu|\tau_i-3|\) does also. Equations (7), (17), and (18) prove (1), with these optional faster rates. This diagonal selection leaves \(i_\nu\) free to satisfy any additional prescribed lower bound; in an \(\eta\)-divergent sequence, one may impose \(\eta(X_{i_\nu})>\nu(M_\nu q_\nu)^3\).

For a two-form \(E\), scaling \(g\) to \(qg\) gives

\[
\|E\|_{L^p(qg)}=q^{3/p-1}\|E\|_{L^p(g)},
\qquad
\Lambda_{qg}E=q^{-1}\Lambda_gE.
\tag{19}
\]

Thus (1) gives (2), since \(3/p-1\le0\) for \(p\ge3\). Expanding the cubic in (1) and applying Hölder gives (3). The integer cubic is positive for all sufficiently large \(\nu\).

For fixed \(\nu\), the unitary connections in the finite topological trivializations have bounds independent of late \(i\): their coefficients consist of the bounded pulled-back connections, the bounded corrections \(\beta_{j,i}\), and \(q_\nu d^c\varphi_i\). These bounds may grow with \(q_\nu\); no uniform connection gauge at the rescaled singular centres is asserted.

## The bundle gap is uniform after rescaling

Write \(q=q_\nu\), \(\Theta=q\omega+E\), and let \(Q(u)\) be the Dolbeault energy of an \(L_\nu\)-valued \((0,1)\)-form in the original metric. The same twisted Dirac, Kato, and Sobolev argument as in [metric-holomorphic-selector.md](metric-holomorphic-selector.md#a-bundle-gap-from-positivity-on-a-large-core) gives, after absorbing \(\|E\|_3\),

\[
\|u\|_3^2\le C\bigl(Q(u)+(q+1)\|u\|_2^2\bigr).
\tag{20}
\]

Here \(C\) is independent of \(q\ge1\): the bounded positive background curvature contributes the displayed linear factor \(q\). Nakano's inequality gives

\[
Q(u)\ge2\pi q\|u\|_2^2-C\|E\|_3\|u\|_3^2.
\tag{21}
\]

Combining (20)–(21), a sufficiently small absolute bound for \(\|E\|_3\), independent of \(q\), yields

\[
Q(u)\ge c q\|u\|_2^2.
\tag{22}
\]

The original scalar Sobolev inequality rescales to

\[
\|u\|_{3,qg}^2
\le C\bigl(\|\nabla u\|_{2,qg}^2+q^{-1}\|u\|_{2,qg}^2\bigr).
\]

Likewise, the one-form Dolbeault Rayleigh quotient is multiplied by \(q^{-1}\). Therefore (22) becomes a fixed positive gap for \(g'_\nu=q_\nu g_{i_\nu}\). This proves the gap assertion of Theorem 1.

The construction has produced actual holomorphic bundles and actual connections; their curvatures are not asserted positive pointwise. Nefness, basepoint freeness, and holomorphic peak sections at singular limit centres require the separate section-production argument. The local primitive assumption itself is also not proved for arbitrary metric limits. The inherited topology-source boundary remains unchanged.
