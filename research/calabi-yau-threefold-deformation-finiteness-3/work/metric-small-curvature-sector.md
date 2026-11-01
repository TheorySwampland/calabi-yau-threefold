# Small curvature sector and a nonflat limit obstruction

Date: 2026-11-01. Status: a new arbitrary-rank consequence of inherited flat-limit structure and the current integral selector; awaiting independent review. No general analytic-realization or diameter-selection theorem is obtained.

## Result

For each \(D<\infty\), there are constants \(\varepsilon(D)>0\) and \(V(D)<\infty\) such that a smooth projective member \(X\) of the [problem class](../input/56-calabi-yau-threefold-deformation-finiteness.md), equipped with a Ricci-flat Kähler form satisfying

\[
\int_X\omega^3=1,\qquad \operatorname{diam}(X,g)\le D,
\qquad \int_X|\operatorname{Rm}_g|\,dV_g<\varepsilon(D),
\tag{1}
\]

has

\[
\eta(X)\le V(D).
\tag{2}
\]

The Picard number is unrestricted. No analytic realization is imposed in (1); the small-curvature contradiction produces one. The constants are non-effective, and the assertion does not say that an individual metric satisfying (1) is flat or has small pointwise curvature.

By the inherited \(\eta\)-to-deformation-finiteness bridge, the varieties admitting such metrics meet finitely many exact smooth projective deformation classes.

## Flat limit and integral selection

**Proof.** If no pair \((\varepsilon(D),V(D))\) worked, choose \(X_i\) with \(\eta(X_i)>i\), satisfying the volume and diameter conditions, and

\[
\int_{X_i}|\operatorname{Rm}_{g_i}|<1/i.
\]

The fixed volume \(1/6\), Ricci nonnegativity and diameter bound give uniform noncollapse and a compact GH subsequential limit \(Z\). The inherited use of [Chen–Donaldson, *Integral bounds on curvature and Gromov–Hausdorff limits*, arXiv:1112.1594v1, Proposition 7](https://arxiv.org/pdf/1112.1594v1#page=13) says that this \(L^1\)-flat limit is a Euclidean orbifold. This is the same source input used in the predecessor's [normalized Chern-energy gap](../../calabi-yau-threefold-deformation-finiteness-2/work/metric-selector.md#normalized-chern-energy-gap), including the source's sketched final codimension induction; it is not re-audited here.

Smooth Einstein convergence holds on compact regular subsets. The parallel complex structures converge there. Lift the limiting structure to the regular part of each Euclidean orbifold chart. It is a constant orthogonal complex structure, and the chart group preserves it. The chart is consequently a finite complex linear quotient; overlaps are holomorphic because their Euclidean derivatives preserve the limiting complex structure. These charts give an actual compact normal complex analytic realization of \(Z\), with its metric topology and the specified regular complex structure.

The [automatic Kähler theorem](metric-small-model-descent.md) and [holomorphic integral selector](metric-holomorphic-selector.md) therefore supply, on this subsequence, globally generated nef-big line bundles \(L_i\) with

\[
0<\eta(X_i)\le L_i^3\le C_Z<\infty.
\]

This contradicts \(\eta(X_i)>i\). The constant may depend on this one limit; no uniform orbifold embedding, group order, or singular-stratum bound is needed for the contradiction. ∎

The argument does not need to exclude quotient singular curves from the flat limit. That exclusion was useful for the older Picard-one proof; the current selector already permits such strata and arbitrary Picard number.

## Chern energy consequence

Put \(E_2(g)=\int_X|\operatorname{Rm}_g|^2\,dV_g\). Cauchy–Schwarz and the fixed Riemannian volume give

\[
\int_X|\operatorname{Rm}_g|\le\sqrt{E_2(g)/6}.
\tag{3}
\]

The Ricci-flat Kähler Chern–Weil identity is \(E_2(g)=a_{\rm CW}\,c_2(X)\cdot[\omega]\), for a fixed positive dimensional normalization constant. Hence there is \(\tau(D)>0\) such that

\[
c_2(X)\cdot[\omega]<\tau(D),\quad
\int_X\omega^3=1,\quad\operatorname{diam}g\le D
\quad\Longrightarrow\quad\eta(X)\le V(D).
\tag{4}
\]

For Picard number one, the stronger positive lower bound for nonflat \(c_2H/(H^3)^{1/3}\) is already in the predecessor's [metric selector](../../calabi-yau-threefold-deformation-finiteness-2/work/metric-selector.md). Equation (4) is not a new proof of that inherited result, and it is not a positive-energy gap in arbitrary Picard rank.

## Curvature on a limit that could escape

[Jiang–Naber, *L² curvature bounds on manifolds with bounded Ricci curvature*](https://annals.math.princeton.edu/2021/193-1/p02), gives, after the fixed diameter rescaling, the inherited bound

\[
E_2(g_i)\le C(D)
\tag{5}
\]

for every sequence satisfying the volume and diameter hypotheses. This provides useful extra information about any hypothetical \(\eta(X_i)\to\infty\) sequence.

For a compact smooth regular core \(K\Subset Z^{\mathrm{reg}}\), smooth convergence transports it to \(K_i\subset X_i\). On the complement, (5) gives

\[
\int_{X_i\setminus K_i}|\operatorname{Rm}_{g_i}|
\le C(D)^{1/2}\operatorname{Vol}(X_i\setminus K_i)^{1/2}.
\tag{6}
\]

Core volume converges, the limiting singular set has zero volume, and such cores exhaust the regular part. Smooth convergence on each core and (6) show that

\[
\lim_i\int_{X_i}|\operatorname{Rm}_{g_i}|
=\int_{Z^{\mathrm{reg}}}|\operatorname{Rm}_{g_\infty}|.
\tag{7}
\]

The integral on the right is finite; its own small-tail estimate follows by Fatou from (5). Thus a flat regular locus already forces \(L^1\)-flat convergence, even if some \(L^2\) curvature remains concentrated on smaller scales.

By (1)–(2), an \(\eta\)-divergent sequence has \(\int|\operatorname{Rm}|\ge\varepsilon(D)\) eventually. Equation (7) then gives

\[
\int_{Z^{\mathrm{reg}}}|\operatorname{Rm}_{g_\infty}|
\ge\varepsilon(D)>0.
\tag{8}
\]

Every such subsequential limit must therefore have a nonflat regular locus. This is the new residual restriction: bounded-diameter escape cannot be supported solely by singular curvature concentration over a flat regular metric. The general nonflat realization problem and the possibility of unavoidable diameter escape remain open.
