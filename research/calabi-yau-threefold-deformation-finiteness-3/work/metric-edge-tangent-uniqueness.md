# Uniqueness of a flat quotient edge tangent

Date: 2026-11-01. Status: a new deduction from ordinary literature, not independently reviewed. It proves uniqueness of a metric tangent cone; it does not construct an orbifold or analytic neighborhood.

## Result

Let \((M_i,g_i,J_i,p_i)\) be complete Kähler manifolds of complex dimension three with

\[
|\operatorname{Ric}_{g_i}|\le 1,
\qquad
\operatorname{Vol}_{g_i}B(p_i,1)\ge v>0,
\]

and suppose they converge in the pointed Gromov–Hausdorff sense to \((Z,d,p)\). A fixed change of scale accommodates any uniform two-sided Ricci bound. In particular, this includes the noncollapsed Ricci-flat sequences in the current research unit. No compatible integral polarization is assumed.

**Theorem 1.** Suppose that, at a point \(q\in Z\), one tangent cone, with its limiting complex structure, is

\[
C_0=\mathbf C\times(\mathbf C^2/\Gamma)
\tag{1}
\]

with its flat product metric, where \(\Gamma\subset U(2)\) is finite and acts freely on \(S^3\). Then the metric tangent cone at \(q\) is unique and isometric to \(C_0\).

More generally, the same proof applies if one tangent cone has a holomorphic isometric \(\mathbf C\)-factor: the conclusion is uniqueness of a cone of the form \(\mathbf R^2\times(\mathbf R^4/\Gamma')\). The conclusion concerns pointed metric isometry, rather than a choice of holomorphic coordinates or a marking of the cone.

The proof combines holomorphic-spectrum rigidity with a six-dimensional specialization of a recent Einstein-limit theorem. It does not require transporting the axial holomorphic function from a cone to the smooth approximants.

## Source input

[Liu–Székelyhidi, *Gromov–Hausdorff limits of Kähler manifolds with Ricci curvature bounded below, II*, arXiv:1903.04390v2, Theorem 1 and Corollary 2](https://arxiv.org/pdf/1903.04390v2#page=1), give an affine analytic structure on each tangent cone and show that, under two-sided Ricci bounds, the holomorphic spectrum is the same for every tangent cone at one point. Their [Proposition 10](https://arxiv.org/pdf/1903.04390v2#page=13) makes polynomial-growth holomorphic functions harmonic across the cone singularity and supplies local Lipschitz bounds.

Two results of Ketterer apply to the metric-measure cone and its link. [*Cones over metric measure spaces and the maximal diameter theorem*, Theorem 1.2](https://arxiv.org/pdf/1311.1307v3#page=2), passes the curvature-dimension condition from the cone to the link. [*Obata's rigidity theorem for metric measure spaces*, Theorem 1.2](https://arxiv.org/pdf/1410.5210v3#page=2), identifies the link as a spherical suspension when its sharp first positive eigenvalue is attained.

Finally, [Huang–Ozuch, *Regularity of Einstein 5-manifolds via 4-dimensional gap theorems*, arXiv:2512.21317v2, Theorem 1.23](https://arxiv.org/html/2512.21317v2), states the following higher-dimensional result. For a noncollapsed limit of real \(n\)-manifolds with \(|\operatorname{Ric}|\le n-1\), if every tangent cone at a point splits off \(\mathbf R^{n-5}\) and at least one splits off \(\mathbf R^{n-4}\), then its tangent cone is unique, of the form \(\mathbf R^{n-4}\times\mathbf R^4/\Gamma'\). The version used here is the ordinary preprint dated 2026-02-16.

## A degree-one function supplies a metric line

Take any tangent cone \(C(L)\) at \(q\). The coordinate on the \(\mathbf C\)-factor of (1) is a nonzero holomorphic function homogeneous of degree one. Holomorphic-spectrum rigidity therefore gives a nonzero degree-one holomorphic function \(f\) on \(C(L)\), even though this tangent cone has not yet been identified with \(C_0\).

The function has polynomial growth. By Liu–Székelyhidi's Proposition 10 it is weakly harmonic on the whole cone and locally Lipschitz. At least one of its real and imaginary parts is nonzero; denote that part by \(u\). It is real harmonic and satisfies

\[
u(r,y)=r\,\varphi(y).
\tag{2}
\]

The noncollapsed six-dimensional tangent cone, with its limit volume measure, is an \(\operatorname{RCD}^{*}(0,6)\) metric-measure cone. Its measure has polar form \(r^5\,dr\,d\mu_L\), up to a positive normalization constant. Ketterer's cone theorem therefore gives

\[
(L,d_L,\mu_L)\text{ is }\operatorname{RCD}^{*}(4,5),
\qquad \operatorname{diam}L\le\pi.
\tag{3}
\]

The function \(\varphi\) is Lipschitz on the compact link. The weak harmonic equation for (2) implies

\[
-\Delta_L\varphi=5\varphi.
\tag{4}
\]

For completeness, test the equation on the cone with \(\eta(r)\psi(y)\), where \(\eta\) has compact support in \((0,\infty)\). Polar integration gives

\[
0=
\left(\int_0^\infty\eta'(r)r^5\,dr\right)
\left(\int_L\varphi\psi\,d\mu_L\right)
+
\left(\int_0^\infty\eta(r)r^4\,dr\right)
\left(\int_L\langle d\varphi,d\psi\rangle\,d\mu_L\right).
\]

Since the first radial integral is minus five times the second, this is (4) in the weak sense. In particular \(\varphi\) lies in the Laplacian domain, and it is a nonzero eigenfunction. A nonzero constant could not satisfy (4).

Apply Ketterer's Obata theorem with \(N=5\). Equations (3)–(4) give a metric spherical suspension

\[
L\simeq[0,\pi]\times_{\sin}W.
\]

Its metric cone splits a real line:

\[
C(L)\simeq\mathbf R\times C(W).
\tag{5}
\]

This is the usual change of radial variables \(s=r\cos\theta\), \(\rho=r\sin\theta\); equivalently, it follows from the metric cone distance formula. Thus **every** tangent cone at \(q\) splits off \(\mathbf R\).

## Uniqueness in real dimension six

Use Huang–Ozuch's Theorem 1.23 with \(n=6\). Its two splitting hypotheses become

\[
\text{every tangent splits }\mathbf R,
\qquad
\text{one tangent splits }\mathbf R^2.
\]

The first is (5), and the second is supplied by (1). The theorem proves uniqueness. Since \(C_0\) was already one of the tangent cones, the unique cone is isometric to \(C_0\). This proves Theorem 1. \(\square\)

The same argument proves the more general formulation: a holomorphic \(\mathbf C\)-factor supplies both the initial degree-one function and the required \(\mathbf R^2\)-splitting.

## What remains at the edge

Theorem 1 does not produce a finite cover of a neighborhood of \(q\), bounded curvature there, holomorphic functions on that neighborhood, or an analytic singular stratum. It also does not show that the nonorbifold points are isolated. Uniqueness of blow-up limits supplies none of those conclusions by itself.

The distinction is present in the current regularity literature. Huang–Ozuch's actual neighborhood-removability results are in real dimension five and concern interiors of singular geodesics. Their Question 1.34 formulates higher-dimensional orbifold regularity outside a set of real codimension at least five as a conjecture. Even that conjectural real-dimensional bound would not by itself make the exceptional set discrete in real dimension six.

The orbifold-regularity result of [Li–Tian, *Orbifold regularity of weak Kähler–Einstein metrics*, Theorem 1](https://arxiv.org/pdf/1505.01925v1#page=1), starts with an actual weak Kähler–Einstein metric on the supplied algebraic space; its setup is a klt \(\mathbf Q\)-Fano variety. It is not an unpolarized metric-to-analytic-neighborhood theorem.

Consequently the generic-edge route has gained a definite tangent-uniqueness statement, but actual neighborhood production remains open in this research. A subsequent isolated-point filling strategy would also need to produce a suitable complex end and its convexity; neither follows from the tangent uniqueness proved here.
