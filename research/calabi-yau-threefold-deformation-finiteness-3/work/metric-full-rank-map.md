# A full rank projective map on the metric limit

Date: 2026-11-01. Status: new extension of the holomorphic-selector criterion, awaiting independent review. This extension uses the ordinary Sun–Wang–Zhang topology input through the alternative one-form gap; the earlier theorem under actual Kähler analytic realization retains its separate proof.

## Result

The arbitrary-rank selector needs less than an analytic realization or an embedding of the limit. A single continuous projective-valued map, holomorphic on the connected regular locus and of complex rank three somewhere, supplies all the positivity used in the section-correction proof.

**Theorem.** Let \(X_i\) be smooth projective members of the [specified class](../input/56-calabi-yau-threefold-deformation-finiteness.md), of arbitrary Picard number, with Ricci-flat Kähler metrics satisfying

\[
\int_{X_i}\omega_i^3=1,
\qquad \operatorname{diam}(X_i,g_i)\le D.
\]

Suppose a compact noncollapsed GH limit \(Z\) has connected smooth regular locus \(U\), with smooth Kähler convergence there, and admits a continuous map

\[
F:Z\longrightarrow\mathbf P^N
\]

whose restriction to \(U\) is holomorphic and has complex differential rank three at one point. Use the source-dependent one-form gap of [metric-regular-period-gap.md](metric-regular-period-gap.md). Then, for all sufficiently large \(i\), the original \(X_i\) admit globally generated holomorphic line bundles \(L_i\) with

\[
0<L_i^3\le C,
\qquad \eta(X_i)\le C.
\tag{1}
\]

No injectivity of \(F\), local separation of points at the singular set, or prior complex-space structure on all of \(Z\) is required. The constant may depend on this one map and limiting subsequence.

## Hypothesis interface

Write \(S=Z\setminus U\). The Einstein-limit package gives zero \(2\)-capacity and zero volume for \(S\). Around any point of \(Z\), continuity of \(F\) places a sufficiently small neighborhood inside one affine projective chart with bounded coordinate functions. Those coordinates are harmonic on \(U\). The retained [capacity-removal and harmonic-gradient argument](metric-projective-limit.md#bounded-holomorphic-functions-become-lipschitz) makes them Lipschitz across \(S\). Compactness makes \(F\) globally Lipschitz.

Let

\[
R=\{x\in U:\operatorname{rank}_{\mathbf C}dF_x<3\}.
\]

Since \(U\) is connected and the rank is three somewhere, the holomorphic minors defining \(R\) do not all vanish identically. Thus \(R\) is a proper analytic subset of \(U\), and has zero smooth metric volume. On \(U\setminus R\), the pullback \(F^*\Omega\) of the Fubini–Study form is positive definite. Consequently there are compact smooth regular cores

\[
K\Subset U\setminus R
\]

whose complements in \(Z\) have arbitrarily small volume, and for each fixed such core there is \(c_K>0\) with

\[
F^*\Omega\ge c_K\omega_\infty\quad\text{on }K.
\tag{2}
\]

Only zero volume of \(R\) is used here. No capacity-zero claim is made for the critical set, which can have complex codimension one. The map is holomorphic across that set inside \(U\), so the earlier harmonic-removal argument concerns \(S\) alone.

## Transfer and section correction

The smooth map-transfer construction applies to this Lipschitz \(F\), producing \(F_i:X_i\to\mathbf P^N\) with uniformly bounded derivative and smooth convergence on every fixed regular core. Set

\[
\alpha_i=F_i^*\Omega,
\qquad E_i=F_i^*\mathcal O(1).
\]

Exactly as before, \(\alpha_i^{0,2}\) and the negative part of \(\alpha_i^{1,1}\) tend to zero in every finite \(L^p\). Holomorphicity of the limiting map gives semipositivity everywhere on \(U\), including \(R\). Equation (2) supplies the stronger positivity on arbitrarily large cores needed by the bundle-gap argument.

The alternative one-form gap supplies the only input in [metric-form-correction.md](metric-form-correction.md) that formerly required actual analytic realization. Its Dirac iteration and regularity-scale argument therefore give

\[
\|\beta_i\|_\infty\longrightarrow0,
\qquad
\theta_i=\alpha_i-d(\beta_i+\overline{\beta_i}),
\qquad
\|\theta_i-\alpha_i\|_3\longrightarrow0,
\qquad
\Lambda\theta_i=\Lambda\alpha_i.
\tag{3}
\]

The proof of [the holomorphic selector](metric-holomorphic-selector.md) now applies without change: positivity on the large core and the \(L^3\)-small negative curvature error give the \(E_i\)-valued \((0,1)\) gap; the bounded-trace scalar-section estimate makes the corrections of the pulled-back projective coordinate sections uniformly small. They therefore generate the resulting holomorphic \(L_i\) everywhere on \(X_i\).

Finally,

\[
L_i^3=\int_{X_i}\alpha_i^3
\longrightarrow\int_UF^*\Omega^3>0.
\tag{4}
\]

The limiting integral is finite by the Lipschitz bound and positive on the open rank-three locus. Uniform boundedness of \(\alpha_i\) and fixed total volume bound the left side. Global generation and positive cube make \(L_i\) nef and big, proving (1). Ramification and multiple points in a fiber of \(F\) do not alter any of these steps. ∎

## Dependency and remaining target

The one-form estimate used here depends on [Sun–Wang–Zhang, arXiv:2505.02630v1](https://arxiv.org/html/2505.02630v1), through the exact three source statements and regular-period argument recorded in [metric-regular-period-gap.md](metric-regular-period-gap.md). Its explicit caveat about an erroneous unused remark remains in force. This generalization does not reprove those topology statements or assign that ordinary preprint the special authority of the three supplied manuscripts.

For an arbitrary collection of deformation classes, it is sufficient to choose unit-volume Ricci-flat representatives with one common diameter bound such that every sequence has a subsequence admitting a map \(F\) as above. A hypothetical sequence with \(\eta\to\infty\) would then contradict (1), and the inherited \(\eta\) bridge would give deformation finiteness. Constants need not be uniform over all limiting maps, because one limiting subsequence already yields the contradiction.

A map of rank only one or two does not give this conclusion: its pulled-back third power vanishes on the regular locus, so (4) supplies no positive cube. Likewise, local cone functions or local projective maps do not automatically glue to the required continuous map on the compact limit. The unresolved geometric production target is now one global map of generic rank three, together with classwise diameter selection; the theorem does not supply either.
