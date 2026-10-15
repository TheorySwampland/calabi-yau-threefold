# Integral period transport through local covers

Date: 2026-10-16. Batch 34 exploration. This is a new nonembedded extension of the retained [primitive support argument](primitive-collapse-support.md), together with a sharper exclusion of shrinking quartic TALE limits. It does not assume that local covering maps embed their domains in the compact threefolds. The new arguments await independent review.

## Statement

Let \((X_i,H_i,\omega_i,J_i)\) be compact Ricci-flat Kähler threefolds with

\[
b_2(X_i)=1,\qquad H_i\in H^2(X_i;\mathbb Z)/\mathrm{torsion}
\text{ primitive},\qquad [\omega_i]=H_i,
\]

\[
d_i=H_i^3\longrightarrow\infty,
\qquad c_2(X_i)H_i=12.
\tag{1}
\]

Suppose an exhaustion of a smooth six-manifold \(Z\) carries orientation-preserving local diffeomorphisms

\[
f_i:U_i\longrightarrow X_i
\]

and positive length scales \(s_i\), such that on every compact subset of \(Z\),

\[
g_i'=s_i^{-2}f_i^*g_i\longrightarrow g_Z,
\qquad J_i'=f_i^*J_i\longrightarrow J_Z,
\qquad \omega_i'=s_i^{-2}f_i^*\omega_i\longrightarrow\omega_Z
\tag{2}
\]

smoothly. Neither injectivity of \(f_i\) nor a uniform bound on its overlap multiplicity is assumed. The source domains must exhaust the actual limit manifold; a collection of unrelated local charts is not enough.

Then the following conclusions hold.

* If \(s_i^4/d_i\to0\), then \([\omega_Z^2]=0\) and \(c_2(Z)=0\) in ordinary real cohomology. In particular, \(Z\) contains no compact complex divisor.
* If \(s_i\to0\), then \([\omega_Z]=0\) in ordinary real cohomology. In particular, \(Z\) contains no compact complex curve and no compact symplectic surface.
* Under \(s_i^4/d_i\to0\), pushing any fixed integral compact-support degree-two class forward to \(X_i\) gives zero ordinary real class for all sufficiently large \(i\). This does not imply \(H_c^2(Z)\to H^2(Z)\) is zero.
* If \(s_i\to0\), the limit is complete and has a global parallel holomorphic volume form, then it cannot be a nonflat full-TALE manifold with four-dimensional tangent cone. This exclusion uses no compact-support vanishing assumption on \(Z\).

For curvature rescaling \(g_i'=Q_i f_i^*g_i\), one has \(s_i=Q_i^{-1/2}\). Thus \(Q_i\to\infty\) implies both period hypotheses automatically. The statements are conditional on obtaining (2); they do not construct compatible covering maps or prove completeness of an unwrapped limit.

If the compact threefolds have global parallel volume forms, as in the strict Calabi–Yau target, that structure also passes through (2). Normalize each form to the Kähler volume and fix its phase at the basepoint; the pulled-back forms \(s_i^{-3}f_i^*\Omega_i\) then have a subsequence converging to a global parallel nonvanishing \(\Omega_Z\). No finite-cover extension across the compact threefold is needed.

## Four-cycles survive overlap by ordinary pushforward

Let \(\Sigma\) be any fixed compact integral four-cycle in \(Z\), represented by a finite smooth singular cycle. For large \(i\), its support lies in \(U_i\), and the ordinary pushforward

\[
(f_i)_*[\Sigma]\in H_4(X_i;\mathbb Z)
\]

is defined even when sheets overlap. Poincaré duality and primitive generation of the free part of \(H^2(X_i;\mathbb Z)\) give an integer \(k_i\) such that

\[
\operatorname{PD}_{X_i}(f_i)_*[\Sigma]
=k_iH_i\pmod{\mathrm{torsion}}.
\]

Consequently

\[
s_i^4\int_\Sigma(\omega_i')^2
=\int_\Sigma f_i^*\omega_i^2
=k_i d_i.
\tag{3}
\]

The integrals on the left after removing \(s_i^4\) converge to a finite real number by (2). Hence

\[
k_i=\frac{s_i^4}{d_i}\int_\Sigma(\omega_i')^2\longrightarrow0.
\]

Integrality forces \(k_i=0\) eventually. Passing to the limit in (3), now with each integral itself zero, yields

\[
\int_\Sigma\omega_Z^2=0.
\tag{4}
\]

This holds for every compact integral four-cycle, so de Rham theory gives \([\omega_Z^2]=0\). No control of the number of sheets entered the argument.

Naturality of the tangent bundle under a local diffeomorphism also gives

\[
\int_\Sigma c_2(TU_i,J_i')
=\int_{(f_i)_*\Sigma}c_2(X_i)
=12k_i=0
\tag{5}
\]

for large \(i\). Smooth convergence of the Kähler structures identifies the limit Chern–Weil form on each compact set, proving \(c_2(Z)=0\) in real cohomology. Equivalently, the nearby complex bundle structures are homotopic on a neighborhood of the fixed cycle.

If \(D\subset Z\) were a compact complex divisor, its fundamental analytic cycle would satisfy

\[
\int_D\omega_Z^2>0,
\]

contradicting (4). This does not require a nearby holomorphic divisor in \(X_i\): one transports only the fixed topological cycle and its period. Singular divisors are included by integration over their fundamental cycle.

The same conclusion applies to any compact four-cycle whose limiting \(\omega_Z^2\)-period is nonzero, whether or not it is complex.

## Two-cycles at a shrinking scale

For a fixed compact integral two-cycle \(C\subset Z\), integrality of \(H_i\) gives

\[
n_i:=\int_C f_i^*\omega_i
=s_i^2\int_C\omega_i'\in\mathbb Z.
\tag{6}
\]

If \(s_i\to0\), smooth convergence makes the last expression tend to zero. Thus \(n_i=0\) eventually and

\[
\int_C\omega_Z=0.
\tag{7}
\]

All real periods vanish, so \(\omega_Z=d\theta\) for a global smooth one-form \(\theta\). This argument supplies no growth bound for \(\theta\).

A compact complex curve, or any compact symplectic surface with its symplectic orientation, has a strictly positive \(\omega_Z\)-period. Such a surface is therefore impossible. This remains valid if its image under \(f_i\) has self-intersections or is null-homologous in \(X_i\).

## What compact-support pushforward actually proves

Fix a relatively compact open set \(U\Subset Z\) containing the support of a smooth closed two-form \(\alpha\), with \([\alpha]\) integral in compact-support cohomology. For large \(i\), define \((f_i)_!\alpha\) on \(X_i\) by summing the inverse-branch pushforwards of \(\alpha\).

This is well-defined and smooth. A compact support is covered by finitely many neighborhoods on which \(f_i\) is injective, so only finitely many branches can contribute at any target point. Vanishing outside the support makes the resulting form extend smoothly by zero. This finite bound can depend on \(i\). Branchwise differentiation gives

\[
d(f_i)_!\alpha=(f_i)_!(d\alpha)=0.
\]

The construction agrees with the integral Gysin map, or with ordinary pushforward of the compact four-cycle Poincaré dual to \([\alpha]\). Therefore

\[
[(f_i)_!\alpha]=a_iH_i\pmod{\mathrm{torsion}},
\qquad a_i\in\mathbb Z.
\]

The projection formula yields

\[
a_i d_i
=\int_{X_i}(f_i)_!\alpha\wedge\omega_i^2
=s_i^4\int_U\alpha\wedge(\omega_i')^2.
\tag{8}
\]

Thus \(s_i^4/d_i\to0\) forces \(a_i=0\) eventually. In particular, \((f_i)_!\alpha\) is exact as a real form on \(X_i\).

Pulling this exact form back does not recover \(\alpha\). On a region where the branches are written explicitly,

\[
f_i^*(f_i)_!\alpha
=\alpha+\sum_{\text{other overlapping branches}}\gamma^*\alpha.
\tag{9}
\]

More intrinsically, (9) is the correspondence associated with the two projections of \(U_i\times_{X_i}U_i\). Its diagonal term is \(\alpha\), and its off-diagonal terms need not vanish in cohomology. Exactness of the sum supplies a transfer relation, not exactness of an individual summand.

Even a fixed finite covering can have this issue: an anti-invariant cohomology class has zero transfer. In the retained free elliptic quotient models, the transverse ALE class upstairs can be anti-invariant while the descended compact-support map vanishes downstairs. Thus neither bounded overlap multiplicity nor positivity of the covering degree justifies replacing (9) by an identity on all of \(H_c^2\).

A sufficient extra condition is that every relevant overlap acts trivially on the ordinary class of \(\alpha\), with a fixed positive total multiplicity. Then (9) makes a positive integer multiple of that class exact. This condition has not been established for the actual local covers of a collapsing primitive sequence.

## Shrinking quartic TALE limits are excluded without a support-map hypothesis

Assume now that the shrinking limit in (2) is complete, Ricci-flat Kähler, and has a global parallel holomorphic volume form. Suppose it has a full TALE end with four-dimensional tangent cone. Let \(G\subset O(4)\) be its finite ALE base group.

If \(G\neq1\), the retained [complex-end argument](primitive-tale-complex-end.md) uses only the parallel volume form and the full TALE estimates to show that the limiting vertical real two-plane is complex. The actual smooth torus fibers far enough out are consequently symplectic. Their areas are positive, contradicting (7).

Thus the nonlinear holomorphic-fiber construction of batch 33 is stronger than necessary for this particular contradiction. It also provides actual elliptic curves, but the smooth symplectic fibers already obstruct exactness. Neither argument assumes that the compact-support map \(j:H_c^2(Z)\to H^2(Z)\) is zero.

For clarity, the case \(G=1\) requires a separate argument: a flat complex structure can mix the vertical and horizontal real planes. Suppose \(Z\) were nonflat. The retained [TALE fundamental-group theorem](primitive-tale-fundamental-group.md), which does not assume \(j=0\) or a volume form, gives

\[
\pi_1(\mathcal E)\twoheadrightarrow\pi_1(Z),
\qquad H^1(Z;\mathbb R)\simeq H^1(\mathcal E;\mathbb R).
\tag{10}
\]

Here \(\mathcal E\cong(\mathbb R^4\setminus B)\times T^2\), so \(\pi_1(\mathcal E)=\mathbb Z^2\) and \(b_1(\mathcal E)=2\). A quotient of \(\mathbb Z^2\) having rank two has zero kernel. Hence (10) identifies \(\pi_1(Z)=\mathbb Z^2\), and a component of the lifted end in the universal cover is fully unwrapped:

\[
(\mathbb R^4\setminus B)\times\mathbb R^2.
\tag{11}
\]

Its metric tends uniformly to a flat product. The fixed-center volume argument in [the period-rigidity note](primitive-tale-period-rigidity.md) then gives asymptotic volume ratio one: outside a fixed base ball, the product metric is arbitrarily close to Euclidean; a bounded base detour changes distances by a fixed additive constant; and the omitted fixed-radius base tube has volume \(O(R^2)\) inside a six-dimensional ball of radius \(R\). Bishop–Gromov rigidity forces the universal cover, and hence \(Z\), to be flat. This contradicts the assumed nonflatness.

Therefore every complete nonflat shrinking local-cover limit satisfying the stated global-volume-form hypothesis lies outside the full quartic TALE class. The conclusion does not require transporting a support-map vanishing statement through overlaps.

## The remaining extraction and energy gaps

Local diffeomorphisms are enough for all preceding period restrictions. They are not enough to inherit a uniform total curvature-energy bound. On a compact source region \(K\), the change-of-variables formula is

\[
\int_K|\mathrm{Rm}_{g_i'}|^2\,dV_{g_i'}
=s_i^{-2}\int_{X_i}N_{i,K}(x)|\mathrm{Rm}_{g_i}|^2\,dV_{g_i},
\tag{12}
\]

where \(N_{i,K}\) counts sheets in \(K\) almost everywhere. Both the factor \(s_i^{-2}\) and the multiplicity can grow. Even bounded original total energy does not control the right side.

For the saturated complement in [the cap note](primitive-elliptic-saturation-cap.md), an embedded curvature-scale region has the available upper bound \(Q_i\varepsilon_i\). A uniform upper bound on this product would suffice to pass a finite-energy bound to a smooth limit. The Euler estimate gives a lower bound on the product instead. Its divergence does not itself prove that every pointed limit has infinite energy, since energy can escape again, but it removes this available compactness bound. Unwrapping adds the multiplicity issue in (12).

Also unresolved is compatibility of the local covers on domains whose radii tend to infinity. Bounded-curvature local unwrapping alone gives local charts or a pseudogroup description; completeness of a single smooth covering limit requires additional control. Finally, exactness of \(\omega_Z\) from (7) supplies no linearly growing primitive. The retained finite-energy rigidity theorem with that extra primitive bound cannot be invoked from zero periods alone.

The new advance is therefore a transport theorem that applies to genuine nonembedded covering limits, and an exclusion of their nonflat shrinking quartic TALE branch. It does not assert that the actual primitive sequence has a noncollapsed covering limit, finite covering-limit energy, or TALE asymptotics.

## Thirty-fifth-batch continuation

The new [extraction criterion](primitive-unwrapping-rank-persistence.md) produces compatible complete nonflat limits if growing-radius universal covers retain fixed-radius noncollapse under global curvature normalization. The required short-deck rank persistence is still unproved. A complete free proper maximal Lagrangian symmetry action is [flat](primitive-unwrapped-maximal-torus.md), but lower-rank and compact-group limits remain. [Stenzel cyclic quotients](primitive-unwrapped-stenzel-countermodel.md) have vanishing downstairs energy on growing domains and infinite energy on the complete unwrapped limit. [Circle topology](primitive-unwrapping-circle-obstruction.md) obstructs complete unwrapping in a Ricci-flat G2 comparison, and an actual [Tian–Yau Calabi–Yau threefold end](primitive-unwrapping-tian-yau-obstruction.md) obstructs it under pointed curvature bounds. Neither example satisfies all global-max compact-target hypotheses.

## Thirty-sixth-batch continuation

Transported vanishing of \([\omega^2]\) now excludes a complete free Hamiltonian circle model with compact reduction and a uniform positive orbit-length lower bound: [the reduction theorem](primitive-unwrapping-kahler-circle.md) makes the Euler class real-zero, after which a closed connection detects the nonzero reduced Kähler-square period. For noncompact reductions, [uniform ALE decay](primitive-circle-noncompact-reduction.md) with exponent greater than two forces the real Euler class to vanish; if every actual reduction is Ricci-flat, the connection is flat and the universal cover splits. These added decay or reduction-curvature hypotheses are not yet extracted from the compact sequence. A separate [compact symmetry gap](primitive-compact-kahler-symmetry-gap.md) bounds the metric and connection error of any global circle-invariant approximation in terms of diameter, without supplying such an approximation at the required rate.
