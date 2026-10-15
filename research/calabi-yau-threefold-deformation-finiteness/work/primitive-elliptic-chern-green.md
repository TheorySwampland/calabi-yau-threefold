# A nonflat elliptic limit forces divergence of a Chern Green potential

Date: 2026-10-16. Status: necessary spectral and quantitative Green-potential degeneration for an actual closed ALE elliptic limit of the strict primitive branch. This uses \(b_2=1\), irreducible holonomy, and the positive limiting Chern cost. No degree bound or curve-persistence theorem is proved.

## Conclusion

Suppose the actual integral-polarization Ricci-flat metrics of a sequence in the strict primitive branch converge smoothly on pointed compact subsets to one of the classified nonflat spaces

\[
U_m=(Y_{A_{m-1}}\times E)/\mu_m,
\qquad m\in\{2,3,4,6\}.
\tag{1}
\]

Then the first, second, and every other fixed positive eigenvalue of the Hodge Laplacian on primitive real \((1,1)\)-forms tend to zero. The same holds for the connection Laplacian on traceless complex tangent endomorphisms. On each compact threefold the respective kernels are zero, by \(b_2=1\) and irreducible holonomy.

There is a stronger statement involving the actual positive Chern cost. Let \(c_2(g_j)\) be the Chern–Weil form of the Ricci-flat tangent connection, let \(P_j\) be pointwise projection onto primitive real \((1,1)\)-forms, and put

\[
S_j=P_j\bigl(*_j c_2(g_j)\bigr),
\qquad
B_j=(\Delta_j^{1,1,0})^{-1}S_j.
\tag{2}
\]

The inverse exists because its kernel is zero. Then

\[
\boxed{\|B_j\|_{L^2(X_j,g_j)}\longrightarrow\infty.}
\tag{3}
\]

For a fixed large truncation radius \(R\) in the limit, the proof gives a lower bound proportional to \(\sqrt{\log R}\) after taking \(j\) sufficiently large. An identical conclusion holds for the inverse connection Laplacian on traceless complex tangent endomorphisms, applied to the corresponding Chern source. That operator is \(2\bar\partial^*\bar\partial\) on bundle-valued zero-forms.

Thus the global topological and holonomy conditions remove exact kernels but do not supply the uniform inverse estimates that would repair the limiting parallel splitting. The source in (2) nevertheless has uniformly bounded \(L^1\) norm, because \(c_2(X_j)H_j=12\). The positive mass in the nonflat limit makes the divergence unavoidable under the assumed convergence.

## Setting and normalization

Let

\[
K_{X_j}\cong\mathcal O_{X_j},
\qquad h^1(\mathcal O_{X_j})=h^2(\mathcal O_{X_j})=0,
\qquad \operatorname{Pic}(X_j)/\mathrm{tors}=\mathbf Z[H_j],
\]

\[
H_j\text{ very ample},
\qquad H_j^3=d_j\longrightarrow\infty,
\qquad c_2(X_j)H_j=12.
\tag{4}
\]

Use the Ricci-flat metrics with \([\omega_j]=c_1(H_j)\). The retained two-period and Chern-cost argument permits this integral-polarization scale after a subsequence when the closed elliptic limit has a nonzero fiber period; see [the closed quotient note](primitive-tale-closed-quotient.md). Here smooth convergence of the full Kähler structures \((g_j,J_j,\omega_j)\) in this scale is assumed explicitly. In particular, the type and primitive projections used below converge.

The compact manifolds have \(b_2(X_j)=1\), and their restricted holonomy is \(SU(3)\), as in [the primitive tangent-stability argument](rank-one-extension.md). Assume that their smooth pointed limit is (1). On its finite product cover write

\[
\omega_\infty=\omega_Y+\omega_E,
\qquad h=\int_E\omega_E.
\]

Both factor forms descend to the quotient. The classified model and its verified cost give

\[
\mu:=\int_{U_m}c_2(g_\infty)\wedge\omega_\infty
=h\left(1-\frac1{m^2}\right)>0,
\qquad 1\le h\le16.
\tag{5}
\]

Only positivity and finiteness of \(\mu\) are needed for the Green-potential argument; no new calculation of the quotient cost is used.

All Laplacians below are nonnegative. The real primitive subbundle is

\[
\Lambda^{1,1}_0
=\{\eta\in\Lambda^{1,1}_{\mathbf R}:\Lambda_\omega\eta=0\}.
\]

The Kähler identities show that the Hodge Laplacian preserves this subbundle. Its kernel consists of primitive harmonic two-forms. Since \(b_2(X_j)=1\) and \(\omega_j\) spans the real harmonic two-forms, the restricted kernel is zero. This is the exact use of the global Betti number in (2).

## The limiting primitive parallel form

Set

\[
\alpha=\omega_Y-2\omega_E.
\tag{6}
\]

It is globally defined on \(U_m\), parallel, and primitive:

\[
\Lambda_{\omega_\infty}\alpha=2-2=0,
\qquad |\alpha|^2=6.
\tag{7}
\]

The tangent connection splits on the product cover, and the elliptic factor is flat. Thus \(c_2(g_\infty)\) comes from the ALE factor. Its wedge product with \(\omega_Y\) vanishes for dimensional reasons. Consequently,

\[
c_2(g_\infty)\wedge\alpha
=-2c_2(g_\infty)\wedge\omega_\infty,
\qquad
\boxed{\int_{U_m}c_2(g_\infty)\wedge\alpha=-2\mu\ne0.}
\tag{8}
\]

This identifies a nonzero source in a primitive parallel direction. It uses nonflatness through \(\mu>0\), and is absent from the flat abelian comparison.

It also rules out one proposed pointwise coercivity argument. In the Weitzenböck formula

\[
\Delta\alpha=\nabla^*\nabla\alpha+\mathcal R(\alpha),
\]

parallelism gives \(\mathcal R(\alpha)=0\), although the limiting curvature is nonzero and its total Chern cost is positive. The scalar \(|\mathrm{Rm}|^2\) does not give a positive lower bound for the curvature operator on every primitive \((1,1)\) direction.

## Fixed positive eigenvalues tend to zero

Let \(\lambda_{j,k}>0\) be the \(k\)-th eigenvalue of \(\Delta_j^{1,1,0}\), counted with multiplicity. Then, for every fixed \(k\),

\[
\boxed{\lambda_{j,k}\longrightarrow0.}
\tag{9}
\]

Take a smooth nonzero radial cutoff \(\eta(r/R)\) supported on an annulus \(R<r<2R\) of the ALE end, pulled back over the elliptic factor and descended to \(U_m\). Quartic volume growth and the ALE derivative estimates imply

\[
\|\eta(r/R)\alpha\|_2^2\ge cR^4,
\qquad
\|d(\eta(r/R)\alpha)\|_2^2+
\|d^*(\eta(r/R)\alpha)\|_2^2\le CR^2.
\tag{10}
\]

Here \(\alpha\) is parallel, so only derivatives of the cutoff occur. Choose \(k\) such cutoffs on pairwise disjoint annuli of radii \(R,4R,\ldots,4^{k-1}R\). Their span has Rayleigh quotient at most \(C/R^2\).

Transport these forms to \(X_j\), project to the actual primitive \((1,1)\) subbundle, and extend by zero. For fixed \(R\) and \(k\), smooth convergence preserves their independent disjoint supports and makes their norm and energy matrices converge. They are automatically orthogonal to the harmonic two-forms because they are pointwise primitive. The min–max principle gives

\[
\limsup_{j\to\infty}\lambda_{j,k}\le C/R^2.
\]

Let \(R\to\infty\). This proves (9), with the order of limits stated explicitly. No rate relating an exhaustion radius to \(d_j\) is asserted.

## A logarithmic cutoff with small Laplacian

Fix a smooth radius \(r\) on the ALE end and a sufficiently large inner radius \(r_0\). There are smooth functions \(\chi_R\), supported in the truncation \(K_R=\{r\le R\}\) together with its compact core, such that

\[
0\le\chi_R\le1,
\qquad
\chi_R\longrightarrow1\text{ on every fixed compact subset},
\qquad
\|\Delta_\infty\chi_R\|_2^2
\le\frac{C}{\log(R/r_0)}.
\tag{11}
\]

Take a fixed smooth \(F:\mathbf R\to[0,1]\) that equals one near \((-\infty,0]\) and zero near \([1,\infty)\), and use

\[
\chi_R(r)=
F\left(\frac{\log(r/r_0)}{\log(R/r_0)}\right)
\tag{12}
\]

on the end, with value one on the core. The endpoint constancy makes the joins smooth. On the ALE end,

\[
|d\log r|\le C/r,
\qquad |\Delta_\infty\log r|\le C/r^2,
\qquad dV_\infty\le C r^3\,dr\,d\nu,
\]

where \(d\nu\) incorporates the fixed compact angular and elliptic factors. Writing \(\ell=\log(R/r_0)\), the chain rule gives \(|\Delta_\infty\chi_R|\le C/(\ell r^2)\) for large \(R\). Therefore

\[
\|\Delta_\infty\chi_R\|_2^2
\le\int_{r_0}^R\frac{C}{\ell^2r^4}r^3\,dr
=\frac C\ell.
\]

Since \(\alpha\) is parallel,

\[
\Delta_\infty(\chi_R\alpha)
=(\Delta_\infty\chi_R)\alpha,
\qquad
\boxed{
\|\Delta_\infty(\chi_R\alpha)\|_2
\le\frac{C}{\sqrt{\log(R/r_0)}}.
}
\tag{13}
\]

This logarithm is the critical feature of four-dimensional volume growth for an \(L^2\) estimate on a second-order operator.

## Divergence for the actual Chern source

For the source \(S_j\) in (2), the pointwise Chern–Weil formula and Ricci-flat curvature identity give

\[
\|S_j\|_{L^1}
\le C\int_{X_j}|\mathrm{Rm}_{g_j}|^2\,dV_{g_j}
=C'\,c_2(X_j)H_j
=12C'.
\tag{14}
\]

No global pointwise curvature bound is needed. Equation (14) is an \(L^1\) estimate, not an \(L^2\) estimate on the source or its Green potential.

For fixed \(R\), transport \(\chi_R\alpha\) through the pointed convergence and project it to the actual primitive \((1,1)\) subbundle, obtaining a compactly supported form \(\psi_{j,R}\) on \(X_j\). Smooth convergence gives

\[
\begin{aligned}
\langle S_j,\psi_{j,R}\rangle_{L^2}
&\longrightarrow
\int_{U_m}\chi_R\,c_2(g_\infty)\wedge\alpha,\\
\|\Delta_j\psi_{j,R}\|_2
&\longrightarrow
\|\Delta_\infty(\chi_R\alpha)\|_2.
\end{aligned}
\tag{15}
\]

The first equality uses pointwise primitiveness of the test form, which removes \(P_j\), and the defining property of the Hodge star. By (8), dominated convergence, and finite Chern mass,

\[
\int_{U_m}\chi_R\,c_2(g_\infty)\wedge\alpha
\longrightarrow-2\mu.
\tag{16}
\]

Since \(\Delta_jB_j=S_j\), self-adjointness on the compact \(X_j\) gives

\[
\left|\langle S_j,\psi_{j,R}\rangle\right|
=\left|\langle B_j,\Delta_j\psi_{j,R}\rangle\right|
\le
\|B_j\|_{L^2(\operatorname{supp}\psi_{j,R})}
\|\Delta_j\psi_{j,R}\|_2.
\tag{17}
\]

Take \(j\to\infty\) for fixed \(R\), and then use (13) and (16). For all sufficiently large \(R\),

\[
\boxed{
\liminf_{j\to\infty}
\|B_j\|_{L^2(\Phi_j(K_R))}
\ge c\mu\sqrt{\log(R/r_0)}.
}
\tag{18}
\]

The constant depends on the fixed limit and cutoff choices. Replacing \(K_R\) by a slightly larger smooth truncation avoids any issue with the support boundary. The global norms consequently diverge, proving (3).

Equivalently, one can choose exhaustion radii \(R_j\to\infty\) sufficiently slowly that the convergence errors in (15) are negligible. Then the lower bound is \(c\mu\sqrt{\log(R_j/r_0)}\). This is not a lower bound in terms of \(d_j\), because no rate relating \(R_j\) and \(d_j\) has been proved.

## The corresponding Dolbeault obstruction

Let \(\mathcal E_j=\operatorname{End}_0(T^{1,0}X_j)\) with the induced metric connection. Irreducible \(SU(3)\) holonomy implies that it has no nonzero parallel section, so its connection Laplacian \(\mathcal L_j=\nabla_j^*\nabla_j\) has zero kernel. Its mean curvature vanishes. On bundle-valued zero-forms the Kähler identities consequently give

\[
\mathcal L_j=2\bar\partial_j^*\bar\partial_j.
\tag{19}
\]

This is the zero-mean-curvature specialization of the bundle Kähler identities; see [Kobayashi, *Differential Geometry of Complex Vector Bundles*, §3.2, equations (3.2.38)–(3.2.43)](https://www.mathsoc.jp/assets/pdf/publications/pubmsj/Vol15.pdf#page=71). Removing the holomorphic kernel is a qualitative fact and does not give a uniform positive spectral gap.

Use the parallel metric identification \(\mathfrak a_j\) of real primitive \((1,1)\)-forms with Hermitian traceless tangent endomorphisms, with compatible pointwise norms, and define

\[
\mathcal S_j=\mathfrak a_j(S_j),
\qquad
A_j=\mathcal L_j^{-1}\mathcal S_j.
\tag{20}
\]

In the limit, \(\alpha\) corresponds to the globally parallel endomorphism

\[
a_\infty=\operatorname{diag}(1,1,-2)
\tag{21}
\]

relative to the ALE and elliptic tangent factors. Its pairing with the Chern source is the pairing in (8), up to the fixed harmless normalization of the metric identification. Moreover,

\[
\mathcal L_\infty(\chi_Ra_\infty)
=(\Delta_\infty\chi_R)a_\infty.
\]

Transport the endomorphism tests and repeat (15)–(18). It follows that

\[
\boxed{\|A_j\|_{L^2(X_j)}\longrightarrow\infty,}
\tag{22}
\]

with the same logarithmic lower bound on growing truncations. Repeating the annular min–max argument also shows that every fixed positive eigenvalue of \(\mathcal L_j\), and hence of \(\bar\partial_j^*\bar\partial_j\), tends to zero.

The Hodge Laplacian on \((1,1)\)-forms and the connection Laplacian on endomorphisms are different operators. No intertwining of these operators is claimed. The two arguments work separately because their limiting test sections are parallel and their compact kernels vanish for the stated different reasons.

## What this leaves for jet globalization

The [jet-transfer note](primitive-elliptic-jet-transfer.md) isolates a sufficient missing estimate: bounded right inverses for the actual order-sixteen jet maps on the limiting fiber neighborhood. The present theorem shows why one cannot obtain it merely by cutting off the local splitting tensor and invoking a uniform untwisted Hodge or Dolbeault inverse. Under the actual nonflat-limit hypothesis, those inverse estimates necessarily degenerate, and the true Chern source detects the degeneration.

This remains compatible with the established negative-twist cohomology vanishings. For example, [the primitive positive-module argument](rank-one-positive-module.md) gives \(H^1(T_X(-kH))=0\) for all \(k\ge1\) at sufficiently large degree, while [the tensor-vanishing note](primitive-second-jet-vanishing.md) gives analogous vanishings for \(\operatorname{End}_0T_X(-kH)\). Those statements concern different operators and exact cohomology groups. They neither bound (2) or (20), nor turn the nearly annihilated jet covector into a nonzero exact algebraic relation.

A uniform upper bound for either canonical potential in (2) or (20), proved from some further global feature of the strict cost-twelve branch, would contradict (18) or (22) and exclude this limit. No such bound has been obtained. The fixed Chern degree supplies (14), and \(b_2=1\) or irreducible holonomy supplies invertibility, but their combination alone has not supplied the additional quantitative estimate.
