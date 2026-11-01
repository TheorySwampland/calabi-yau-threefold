# Removal of a canonical metric potential

Date: 2026-11-01. Status: new local regularity theorem with proof and primary inputs; awaiting independent review. The theorem assumes an actual canonical analytic realization and an actual single-valued potential. It does not construct either from an arbitrary unpolarized limit.

## Result

On an actual normal canonical analytic realization of a compact noncollapsed Ricci-flat six-dimensional limit, every single-valued smooth Kähler potential extends locally Lipschitz across the singular set, provided that set has metric Hausdorff dimension at most two. The singular set may contain curves, and its tangent links need not be smooth.

The additional analytic ingredient compared with the earlier [isolated-end theorem](../../calabi-yau-threefold-deformation-finiteness-2/work/metric-isolated-end-exactness.md) is canonical volume control. Plurisubharmonic extension and Skoda integrability put the potential in every finite metric-volume \(L^p\) space. A positive harmonic remainder can then have no Riesz mass supported on a set of dimension at most two: a bounded-Laplacian cutoff and its \(L^4\) norm force that mass to satisfy a ball bound with exponent \(5/2\).

In particular, boundedness is not an additional premise once a single potential on the whole regular part of the neighborhood has been obtained. Existence of such a potential remains a separate cohomological issue.

## Setting

Let \((Z,d,\mu)\) be a compact noncollapsed GH limit of compact Ricci-flat Kähler threefolds with a uniform diameter bound and a fixed positive total volume. Let \(U\) be its smooth Kähler regular part, with metric \(g\) and Kähler form \(\omega\). Up to a fixed dimensional factor, \(\mu|_U=\omega^3\). Let \(S=Z\setminus U\), and assume

\[
\dim_{\mathrm H,d}S\le2.
\tag{1}
\]

An **actual canonical realization** in this note consists of a homeomorphism from \(Z\) to a normal Gorenstein canonical complex threefold \(Y\), identifying \(U\) biholomorphically with \(Y_{\mathrm{reg}}\) and identifying the actual metric volume on a neighborhood \(V_{\mathrm{reg}}\) with

\[
\omega^3=C_V i^9\Omega\wedge\overline\Omega,
\tag{2}
\]

where \(C_V>0\) and \(\Omega\) is a local nowhere-zero generator of the canonical line bundle. The condition concerns the actual limiting metric and volume, not just a tangent cone or an abstract analytic germ. A local version with the same hypotheses on an open neighborhood is enough for every argument below.

The metric space is \(\operatorname{RCD}(0,6)\). Noncollapse and volume comparison give, on this fixed compact limit,

\[
c r^6\le\mu(B_d(x,r))\le C r^6
\qquad(0<r<r_0),
\tag{3}
\]

uniformly in \(x\). It is doubling and supports a \(2\)-Poincaré inequality. We use \(dd^c=i\partial\bar\partial\) and \(\Delta=\operatorname{div}\nabla\).

## Integrability from canonicality

**Lemma 1.** Suppose \(\varphi\in C^\infty(V_{\mathrm{reg}};\mathbf R)\) and \(dd^c\varphi=\omega\). For every \(V'\Subset V\), after shrinking if necessary, there is \(a>0\) such that

\[
\sup_{V'_{\mathrm{reg}}}\varphi<\infty,
\qquad
\int_{V'_{\mathrm{reg}}}e^{-a\varphi}\,\omega^3<\infty.
\tag{4}
\]

Consequently \(\varphi\in L^p(V',\mu)\) for every finite \(p\).

**Proof.** The function is plurisubharmonic on \(V_{\mathrm{reg}}\). On a normal complex space, a psh function on the complement of an analytic subset of codimension at least two extends psh across that subset without a separately assumed upper bound. The normal-space extension statement is recorded in [Berman–Guenancia, arXiv:1304.2087v2, §1, printed p. 9](https://arxiv.org/pdf/1304.2087v2#page=9). Apply it to the singular locus. Its extension, still denoted \(\varphi\), is locally bounded above.

Choose a proper resolution \(\pi:\widetilde V\to V\), an isomorphism above \(V_{\mathrm{reg}}\). The pullback \(\psi=\varphi\circ\pi\) is psh and not identically \(-\infty\). Skoda integrability, in the form [Demailly–Kollár, Property 1.4(8), printed p. 529](https://www.numdam.org/item/ASENS_2001_4_34_4_525_0.pdf#page=5), gives an exponent \(a>0\) with \(e^{-a\psi}\) integrable relative to a smooth volume form on a neighborhood of the compact set \(\pi^{-1}(\overline{V'})\). A finite cover allows one common exponent there.

Canonicality makes \(\pi^*\Omega\) holomorphic, so (2) gives

\[
\pi^*(\omega^3)
=C_V i^9\pi^*\Omega\wedge\overline{\pi^*\Omega}
\le C_{V'}\,dV_h
\tag{5}
\]

on that compact set, for any fixed smooth Hermitian volume form \(dV_h\). Integrating off the exceptional set proves (4). The upper bound and exponential integrability imply every finite power of \(|\varphi|\) is integrable. ∎

The pullback potential may equal \(-\infty\) on an exceptional divisor at this stage. No bounded-potential Monge–Ampère identity or zero residual mass assertion is used in Lemma 1.

## A scalar removal lemma

**Lemma 2.** Let \(\mathcal O\subset Z\) be open. Suppose \(h>0\) is smooth and harmonic on \(\mathcal O\setminus S\), and \(h\in L^4_{\mathrm{loc}}(\mathcal O,\mu)\). Then \(h\) has a locally Lipschitz harmonic representative on \(\mathcal O\).

**Proof.** The argument has four steps.

First, \(S\) has zero local \(2\)-capacity. Indeed, a cutoff supported on \(B(x,2r)\), equal to one on \(B(x,r)\), has squared Sobolev norm at most \(C(r^4+r^6)\), by (3). A compact subset of \(S\) can be covered with arbitrarily small sum of \(r_j^4\), by (1). Taking maxima of finitely many cutoffs gives a cutoff of arbitrarily small squared Sobolev norm. Exhaustion gives the local capacity assertion.

Put \(h_k=\min\{h,k\}\). It is nonnegative, bounded, and superharmonic on \(\mathcal O\setminus S\). The zero-capacity extension theorem [Björn, 2006, Theorem 6.3](https://www.acadsci.fi/mathematica/Vol31/bjorn.pdf#page=11), with \(p=2\) and \(Q=1\), extends it superharmonically to \(\mathcal O\). Theorem 3.4 of the same source makes a bounded superharmonic function a local Newtonian Sobolev supersolution; here this is \(W^{1,2}_{\mathrm{loc}}\), by the quadratic RCD energy. Thus

\[
\nu_k=-\Delta h_k
\tag{6}
\]

is a positive Radon measure locally. Positivity means \(\int\langle\nabla h_k,\nabla\eta\rangle\,d\mu\ge0\) for nonnegative compactly supported Sobolev tests. Positivity bounds this functional by the supremum norm on each compact support, using one fixed cutoff; the Riesz representation theorem therefore gives the measure. The equivalence of this weak Laplacian with the test-function distribution \(\int h_k\Delta\eta\,d\mu\) is [Peng–Zhang–Zhu, Lemma 3.4](https://arxiv.org/pdf/2212.09022v1).

Second, these measures have locally bounded mass, uniformly in \(k\). If \(L\Subset\mathcal O\), choose a compactly supported RCD test cutoff \(\eta\), equal to one near \(L\), with \(\eta\ge0\) and bounded Laplacian. Then

\[
\nu_k(L)\le\int\eta\,d\nu_k
=-\int h_k\Delta\eta\,d\mu
\le\|\Delta\eta\|_\infty\int_{\operatorname{supp}\eta}h\,d\mu.
\tag{7}
\]

Take a diagonal local weakly convergent subsequence with limit \(\nu\). Dominated convergence in (7), with an arbitrary compactly supported RCD test function in place of \(\eta\), identifies

\[
\int\eta\,d\nu=-\int h\Delta\eta\,d\mu.
\tag{8}
\]

Every compact subset of \(\mathcal O\setminus S\) has bounded \(h\); for large \(k\), the truncation agrees with the harmonic function there. Hence \(\nu\) is supported on \(S\).

Third, use bounded-Laplacian cutoffs to estimate the dimension of this measure. Fix \(L\Subset D\Subset\mathcal O\). For \(a\in L\) and sufficiently small \(r\), [Peng–Zhang–Zhu, arXiv:2212.09022v1, Lemma 2.2](https://arxiv.org/pdf/2212.09022v1#page=7), applied after metric rescaling, supplies an RCD test function \(\eta_{a,r}\) with

\[
0\le\eta_{a,r}\le1,
\qquad \eta_{a,r}=1\text{ on }B(a,r),
\qquad \operatorname{supp}\eta_{a,r}\subset B(a,2r)\subset D,
\qquad \|\Delta\eta_{a,r}\|_\infty\le Cr^{-2}.
\tag{9}
\]

The constants are uniform in \(a,r\), since rescaling preserves \(\operatorname{RCD}(0,6)\). The Laplacian is zero almost everywhere outside the support, by locality; this is also Lemma 2.5 of the same source. The energy identity, Hölder's inequality, and the volume upper bound in (3) now give directly

\[
\begin{aligned}
\nu_k(B(a,r))
&\le\int\eta_{a,r}\,d\nu_k
=-\int h_k\Delta\eta_{a,r}\,d\mu\\
&\le Cr^{-2}\int_{B(a,2r)}h\,d\mu\\
&\le Cr^{-2}\mu(B(a,2r))^{3/4}\|h\|_{L^4(D)}\\
&\le C r^{5/2}\|h\|_{L^4(D)}.
\end{aligned}
\tag{10}
\]

The constants are independent of \(k\) and \(a\in L\). Weak convergence and the open-set inequality pass (10) to \(\nu\). Since \(\mathcal H_d^{5/2}(S)=0\), a covering by arbitrarily small balls with arbitrarily small sum of their \(5/2\)-powers gives \(\nu(L\cap S)=0\). Its support is contained in \(S\); exhaustion proves \(\nu=0\). This step uses no Green representation and no volume lower bound.

Finally, (8) now says that \(h\in L^1_{\mathrm{loc}}\) is very weakly harmonic against the compactly supported RCD test class. [Peng–Zhang–Zhu, arXiv:2212.09022v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2212.09022v1#page=3), upgrades this exact formulation to a locally Lipschitz harmonic representative. ∎

The choice \(p=4\) is convenient rather than optimal: the same proof uses any \(p>3\), since \(4-6/p>2\). Ordinary local \(L^1\) integrability would not eliminate a Green pole on a two-dimensional singular stratum.

## Regularity theorem

**Theorem 3.** In the setting (1)–(2), let \(V\subset Y\) be a neighborhood and suppose there is one function

\[
\varphi\in C^\infty(V_{\mathrm{reg}};\mathbf R),
\qquad dd^c\varphi=\omega.
\tag{11}
\]

Then \(\varphi\) extends locally Lipschitz on \(V\) for the actual completed metric. Its psh extension is this finite continuous representative. In particular, on every smaller relatively compact neighborhood,

\[
\theta=d^c\varphi,
\qquad d\theta=\omega,
\qquad |\theta|_g\le C
\tag{12}
\]

on the regular part.

**Proof.** Work near an arbitrary point, with two nested neighborhoods compactly contained in \(V\). Lemma 1 gives an upper bound and \(\varphi\in L^4\) there. Tracing (11) gives \(\Delta\varphi=c_3\), where \(c_3\) is a fixed dimensional constant.

Choose a bounded function \(F\) on \(Z\), equal to \(c_3\) on the larger of these neighborhoods and adjusted outside it to have integral zero. [Honda, arXiv:1410.3296v5, Theorem 1.1 and equation (1.3)](https://arxiv.org/pdf/1410.3296v5#page=3) supplies a bounded globally Lipschitz solution \(w\) of \(\Delta w=F\). Honda's Laplacian has the opposite sign; reverse both sides to obtain this convention. On the regular part of the neighborhood, ordinary elliptic regularity makes \(w\) smooth. For sufficiently large \(A\),

\[
h=A-\varphi+w>0,
\qquad \Delta h=0,
\qquad h\in L^4.
\tag{13}
\]

Lemma 2 extends \(h\) locally Lipschitz through \(S\). Since \(\varphi=A+w-h\), the same holds for \(\varphi\). Its continuous extension agrees with the psh extension by the defining regular-locus upper limit on a normal space. The complex structure is an isometry on the smooth regular locus, so the Lipschitz bound gives (12). ∎

## Consequence and boundary

The theorem applies at a singular curve point whenever one actual potential has been constructed on the entire local regular part. In particular it can be combined with the finite-quotient potential construction in [the local potential-class note](metric-local-potential-class.md). Its conclusion supplies bounded local potentials and bounded metric primitives there; no lower bound on an initially chosen potential needs to be supplied separately.

For finitely many isolated ends, (12) gives the cutoff estimate

\[
\frac1r\int_{\{r<d(p,x)<2r\}}|\theta|\,d\mu
\le Cr^5\longrightarrow0.
\]

Thus the retained [compact-support extraction](../../calabi-yau-threefold-deformation-finiteness-2/work/metric-isolated-potential.md#a-cutoff-criterion-for-a-local-primitive) and rank-one four-period quantization apply whenever each end has a single potential. For nonisolated singular sets, Theorem 3 is a local regularity statement. If every point has such a potential, the already proved [normal PH gluing and smoothing criterion](metric-analytic-regularity.md#bounded-local-potentials-supply-the-global-kähler-structure) supplies a global Kähler structure. The existence of those neighborhood potentials is still required.

Neither \([\omega^2]=0\), canonicality, nor scalar Poisson solvability is used here to infer (11). A potential on a tangent cone, separate potentials on annuli, or a solution only of \(\Delta\varphi=c_3\) does not fulfill (11). The two remaining geometric tasks are to obtain the actual analytic realization with (2), and to eliminate any obstruction to a single neighborhood potential. This note removes the subsequent growth obstruction under those stated premises.
