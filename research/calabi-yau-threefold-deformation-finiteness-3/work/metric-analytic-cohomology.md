# Coherent cohomology of an actual analytic metric limit

Date: 2026-11-01. Status: new conditional vanishing theorem with a finite Čech transport construction; independent review remains pending. A Kähler structure on the analytic limit is not assumed or produced.

## Result

Let \(X_i\) be smooth projective members of the [specified class](../input/56-calabi-yau-threefold-deformation-finiteness.md), of arbitrary Picard number, equipped with Ricci-flat Kähler metrics satisfying

\[
\int_{X_i}\omega_i^3=1,
\qquad \operatorname{diam}(X_i,g_i)\le D.
\tag{1}
\]

Suppose a compact GH limit has an actual realization as a normal compact complex space \(Y\), by a homeomorphism compatible with the complex structure on the smooth Kähler convergence region \(U\).

**Theorem 1.** Under these assumptions,

\[
H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0.
\tag{2}
\]

The limit need not be assumed Kähler, projective, or part of an algebraic degeneration. The proof uses the realization-free one-form gap in [metric-regular-period-gap.md](metric-regular-period-gap.md), including its stated ordinary-preprint dependency, and the previously established Dirac estimates. It does not infer (2) from \(b_1(Y)=0\) by non-Kähler Hodge theory.

The [canonical-realization theorem](metric-canonical-realization.md) already gives canonical singularities and trivial Cartier canonical divisor without a Kähler assumption. Thus (2) strengthens the cohomological part of that result. It does not by itself make \(Y\) Kähler or projective.

## Retained geometric and analytic input

Write \(S=Y\setminus U\), using the actual homeomorphism. The [analytic-regularity theorem](metric-analytic-regularity.md) identifies \(U=Y^{\rm reg}\). The metric singular set has zero limiting volume, and there is smooth Kähler convergence on each compact subset of \(U\).

Actual holomorphic coordinates on relatively compact embedded charts of \(Y\) are Lipschitz for the limiting metric. Hence a function smooth in the sense of complex spaces, with support in such a chart, is Lipschitz and is smooth on \(U\). Finite sums of these functions have the same properties. Smooth partitions of unity and cutoff functions on complex spaces are the standard ones used in [the finite local-data construction](metric-kahler-limit.md#finite-local-data-on-the-kähler-space).

The scalar version of [the map-transfer lemma](metric-projective-limit.md#transfer-to-a-smooth-approximant) has the following consequence. Any finite collection of globally Lipschitz functions on \(Y\), smooth on \(U\), has smooth transfers to \(X_i\) with uniformly bounded values and first derivatives, converging smoothly on every fixed regular core. One obtains this by McShane extension of real and imaginary parts in a common GH ambient space, smoothing, and patching to the transported functions on an exhaustion of regular cores. The derivative bound is independent of the core; the starting index may depend on it, allowing a diagonal choice.

This transfer assertion does not preserve algebraic identities between the functions. The construction below is arranged so that exact preservation is unnecessary.

## A finite cocycle gives a bounded closed form

Take any class \(\xi\in H^1(Y,\mathcal O_Y)\). In degree one it can be represented by an additive holomorphic cocycle on a finite open cover \((V_a)\): one may take local trivializations of the associated additive \(\mathcal O_Y\)-torsor and use compactness. After the usual refinement and shrinking, write this cocycle as

\[
h_{ab}=-h_{ba},
\qquad h_{ab}+h_{bc}+h_{ca}=0
\tag{3}
\]

on overlaps. Choose a smooth partition of unity \(\rho_a\) with \(\operatorname{supp}\rho_a\Subset V_a\). On \(V_a\), put

\[
v_a=\sum_b\rho_b h_{ab}.
\tag{4}
\]

Products are extended by zero where the partition function vanishes. The cocycle identity gives

\[
v_a-v_b=h_{ab}.
\tag{5}
\]

Therefore the local forms \(\bar\partial v_a\) agree on \(U\) and define a global smooth closed \((0,1)\)-form \(\zeta\) there.

For a globally defined formula, choose for every pair a smooth cutoff \(\chi_{ab}\) compactly supported in \(V_a\cap V_b\), equal to one on a neighborhood of

\[
\operatorname{supp}\rho_a\cap\operatorname{supp}\rho_b.
\]

If this intersection is empty, the corresponding term is omitted. Extend

\[
H_{ab}=\chi_{ab}h_{ab}
\]

by zero to all of \(Y\). These are globally Lipschitz functions, smooth on \(U\): only relatively compact portions of actual holomorphic charts and smooth cutoffs occur. Averaging the identical local forms gives

\[
\zeta=\sum_{a,b}\rho_a H_{ab}\,\bar\partial\rho_b.
\tag{6}
\]

Indeed, wherever a summand is nonzero, its two partition factors are supported inside the region where \(H_{ab}=h_{ab}\). Formula (6) shows that \(\zeta\) is uniformly bounded in the limiting metric. This is an explicit degree-one Čech construction; it does not assert that the ordinary smooth Dolbeault complex resolves \(\mathcal O_Y\) on a singular space. The standard general Čech-to-Dolbeault representative is also described in [Ruppenthal–Samuelsson Kalm–Wulcan, *Explicit Serre duality on complex spaces*, §7, equation (7.2)](https://arxiv.org/pdf/1401.8093v2#page=27).

## Transfer and the small closedness error

Transfer the finite global scalar collection \((\rho_a,H_{ab})\) as above, obtaining \(\rho_{a,i},H_{ab,i}\). The transferred \(\rho_{a,i}\) need not form an exact partition of unity, and the \(H_{ab,i}\) need not satisfy a cocycle identity. Define an actual global smooth \((0,1)\)-form on \(X_i\) by

\[
\zeta_i=\sum_{a,b}\rho_{a,i}H_{ab,i}\,\bar\partial_i\rho_{b,i}.
\tag{7}
\]

Its norm is uniformly bounded, and it converges smoothly to \(\zeta\) on regular cores. More importantly,

\[
\begin{aligned}
\varepsilon_i:=\bar\partial_i\zeta_i
={}&\sum_{a,b}H_{ab,i}\,\bar\partial_i\rho_{a,i}\wedge\bar\partial_i\rho_{b,i}\\
&+\sum_{a,b}\rho_{a,i}\,\bar\partial_iH_{ab,i}\wedge\bar\partial_i\rho_{b,i}.
\end{aligned}
\tag{8}
\]

There is no Hessian term, because \(\bar\partial_i^2\rho_{b,i}=0\). Every factor in (8) is uniformly bounded. On each regular core the expression tends smoothly to \(\bar\partial\zeta=0\). Since the complement of a sufficiently large regular core has arbitrarily small volume, it follows that

\[
\|\varepsilon_i\|_{L^p}\longrightarrow0
\qquad(1\le p<\infty).
\tag{9}
\]

The residual is exactly closed, \(\bar\partial_i\varepsilon_i=0\). Thus the only approximate identity needed is the smallness in (9); there is no unproved exact gluing assertion on the approximants.

## Correction and a bounded scalar primitive

Since \(H^{0,2}(X_i)=0\), choose the minimal solution

\[
\gamma_i=\bar\partial_i^*G_i\varepsilon_i,
\qquad
\bar\partial_i\gamma_i=\varepsilon_i,
\qquad \bar\partial_i^*\gamma_i=0.
\tag{10}
\]

The uniform one-form gap from [metric-regular-period-gap.md](metric-regular-period-gap.md) and the Kähler identities give \(\|\gamma_i\|_2\le C\|\varepsilon_i\|_2\to0\). The [Dirac supremum estimate](metric-form-correction.md#a-dirac-estimate-for-the-solution-itself) applies to (10): its proof only needs a closed \((0,2)\)-form as right side, not a representation as the type error of a real closed two-form. For any fixed \(s>6\),

\[
\|\gamma_i\|_\infty
\le C(D,s)\bigl(\|\gamma_i\|_2+\|\varepsilon_i\|_s\bigr)
\longrightarrow0.
\tag{11}
\]

On each regular core, \(\varepsilon_i\to0\) smoothly. The equation \(\Delta_{\bar\partial}\gamma_i=\bar\partial_i^*\varepsilon_i\), local elliptic regularity, and \(\|\gamma_i\|_2\to0\) therefore give smooth convergence to zero there as well.

The forms

\[
\widehat\zeta_i=\zeta_i-\gamma_i
\]

are exactly \(\bar\partial_i\)-closed, uniformly bounded, and converge smoothly to \(\zeta\) on regular cores. Because \(H^{0,1}(X_i)=0\), there are smooth functions \(f_i\) satisfying

\[
\bar\partial_i f_i=\widehat\zeta_i.
\tag{12}
\]

Choose their constants so that they have mean zero. Uniform scalar Poincaré, or the Hodge solution with the one-form gap, gives

\[
\|f_i\|_2\le C(D)\|\widehat\zeta_i\|_2\le C.
\]

Apply [the scalar-section Dirac estimate](metric-holomorphic-selector.md#a-supremum-estimate-for-scalar-bundle-sections) to the trivial line bundle, whose curvature trace is zero. Equation (12) and the uniform bound for \(\widehat\zeta_i\) imply

\[
\|f_i\|_\infty\le C.
\tag{13}
\]

On every regular core, (12) and local elliptic estimates give smooth subsequential convergence. A diagonal subsequence yields a globally bounded smooth function \(f\) on \(U\) satisfying

\[
\bar\partial f=\zeta.
\tag{14}
\]

No continuous extension of \(f\) across the singular set has been assumed in taking this limit.

## Splitting the holomorphic cocycle

For each \(a\), the function

\[
g_a=v_a-f
\]

is holomorphic on \(V_a\cap U=V_a\cap Y^{\rm reg}\), by (14). It is locally bounded near the singular locus: \(f\) is globally bounded, while the finitely many terms in (4) are bounded on every relatively compact subset of \(V_a\). Normality and the Riemann extension property therefore extend \(g_a\) uniquely to a holomorphic function on \(V_a\).

One can see the extension directly on a resolution: the locally bounded holomorphic pullback extends across its exceptional divisor by the ordinary removable-singularity theorem; it descends because a proper modification of a normal space has direct image \(\mathcal O_Y\). This uses normality, not a Kähler structure.

Equation (5), initially on the dense regular locus, now gives

\[
g_a-g_b=h_{ab}
\]

on the whole overlap. Thus \(\xi\) is a coboundary. Since the initial class was arbitrary, \(H^1(Y,\mathcal O_Y)=0\).

The canonical-realization result makes \(Y\) a compact Gorenstein Cohen–Macaulay threefold with \(\omega_Y\simeq\mathcal O_Y\). Serre duality on compact complex spaces therefore yields

\[
H^2(Y,\mathcal O_Y)^*
\simeq H^1(Y,\omega_Y)
\simeq H^1(Y,\mathcal O_Y)=0.
\]

This version of duality requires no Kähler hypothesis; see [Ruppenthal–Samuelsson Kalm–Wulcan, §1, equation (1.2) and its Cohen–Macaulay formulation](https://arxiv.org/pdf/1401.8093v2#page=1). This proves Theorem 1. ∎

**Corollary 2.** The first Chern class induces an isomorphism

\[
c_1:\operatorname{Pic}(Y)\xrightarrow{\sim}H^2(Y,\mathbf Z).
\]

Indeed, the exponential sequence has \(H^1(Y,\mathcal O_Y)\) and \(H^2(Y,\mathcal O_Y)\) on either side of this map, and both vanish. The assertion includes torsion classes. It is a statement about existence and uniqueness of holomorphic line bundles with a given integral topological class, not about positivity of any such class.

## Scope and consequence

The vanishing in (2) is obtained from smooth strict-CY approximants through a bounded analytic solution and normal extension. It is not ordinary coherent-cohomology semicontinuity: no analytic family with central fiber \(Y\) was given. Nor does the argument use a singular smooth Dolbeault resolution, an integral polarization of the limit, or a uniform bound for all Čech cocycles. Its constants may depend on the one class being split.

Together with the canonical and metric-regularity theorems, an actual normal compact complex analytic realization is now known, within the recorded source dependencies, to be canonical with trivial dualizing sheaf, to satisfy \(H^1(\mathcal O)=H^2(\mathcal O)=0\), and to have metric regular locus equal to its analytic regular locus. The remaining Kähler step is still substantive. In particular, (2) does not manufacture bounded local potentials for \(\omega_\infty\) at a singular point or an auxiliary Kähler class on \(Y\).

The [bounded-local-potential criterion](metric-analytic-regularity.md#bounded-local-potentials-supply-the-global-kähler-structure) is one sufficient way to provide that missing structure. If it is supplied, projectivity and the arbitrary-rank [holomorphic nef selector](metric-holomorphic-selector.md) follow by the retained arguments. General analytic realization, local potential existence, and the global diameter selector remain unproved.

The new steps here are the finite scalar transport of a Čech representative and the bounded primitive used to split the cocycle. The realization-free gap retains the ordinary 2025 topology source and its recorded scope; the Dirac estimates and canonical-structure argument are inherited without a new independent audit.
