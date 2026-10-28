# Closed ADE tubes and normalized root periods

Date: 2026-10-28. Status: synthesis of the metric team's completed topological, period, and normalization arguments, awaiting independent review. The statements retain an actual closed ADE filling bundle; no arbitrary metric limit is identified with such a bundle.

## Result

The [closed-tube argument](metric-curve-locus.md) has a useful strengthening. Under its Picard-number-one and nonzero boundary Kähler-period hypotheses, a tube over a rational base curve is already impossible for topological reasons. In every genus, the tube is impossible if its inherited holomorphic root periods satisfy the regularity condition defined below.

The latter condition is substantive. The [explicit local example](ade-period-regularity.md) shows that a smooth ADE fiber inside a compact Ricci-flat CY3 can have zero inherited holomorphic root period even though its Kähler root periods vanish. Compatibility with a normalized ALE hyperkähler period triple would supply regularity; ambient parallelness of the three-form alone does not.

## Topological input

Let \(X\) be a smooth strict projective CY3 with \(b_2(X)=1\), equipped with a Kähler form \(\omega\). Suppose a compact domain \(W\subset X\), with boundary \(M\), has an actual smooth bundle

\[
\pi:W\longrightarrow C
\]

of nontrivial ADE Milnor or resolution fillings over a closed connected oriented surface. Let \(\mathcal R\) be the real transverse root local system. Its monodromy preserves a negative-definite integral pairing and hence is finite. Retain the assumption

\[
[\omega|_M]\ne0\quad\text{in }H^2(M,\mathbf R).
\tag{1}
\]

The exact sequences and extension-by-zero argument in [metric curve topology](metric-curve-topology.md) and [metric curve locus](metric-curve-locus.md) give

\[
H^0(C,\mathcal R)=0,
\qquad H^2(W,\mathbf R)=\pi^*H^2(C,\mathbf R).
\tag{2}
\]

In particular, the restriction of the actual ambient Kähler class to every transverse root cycle is zero. This conclusion retains the entire root system and its monodromy, rather than choosing one invariant exceptional curve.

**Corollary.** A tube satisfying these hypotheses cannot have \(C\simeq\mathbf P^1\).

Indeed, every local system on the simply connected sphere is constant, so its nonzero root space would survive in \(H^0(C,\mathcal R)\), contradicting (2). No holomorphic period assumption is used for this corollary. Rational bases remain relevant only after leaving this closed constant-type bundle setting, for example by introducing enhancement points or deleting strata.

## The inherited period section

Now assume that \(C\) is a compact Riemann surface, the projection is holomorphic on the interior, and \(W\) lies in a neighborhood carrying the actual nowhere-zero holomorphic three-form \(\Omega\) of \(X\). Locally choose a base coordinate \(z\). The restriction to a fiber of a relative two-form \(\sigma_z\) satisfying

\[
\Omega=dz\wedge\sigma_z
\]

is independent of the chosen horizontal lift used to define it. Integrating over flatly transported root cycles gives a holomorphic section

\[
\Theta\in H^0\bigl(C,K_C\otimes\mathcal R_{\mathbf C}^{\vee}\bigr).
\tag{3}
\]

The factor \(K_C\) records changes of the coordinate \(z\). Holomorphicity follows locally by differentiating the fiber periods of the closed holomorphic form; the root cycles are compact and remain inside the smooth family. This use of (3) presupposes the actual holomorphic bundle and the inherited form, not just a topological identification of its fibers.

Call (3) **root-regular** if its evaluation on every locally flat root is nonzero at every point where that root is defined. On a finite étale cover trivializing the root local system, this says that every root evaluation is a nowhere-zero holomorphic one-form.

## The compact-base theorem

**Theorem.** Let \(\mathcal R\) be a nonzero finite ADE root local system on a compact connected Riemann surface \(C\). If (3) is root-regular, then \(C\) has genus one and \(H^0(C,\mathcal R)\ne0\).

**Proof.** Take a connected finite étale cover \(p:C'\to C\) that trivializes the monodromy. Each root evaluation of \(p^*\Theta\) is a nowhere-zero holomorphic one-form on \(C'\). A nonzero holomorphic one-form has zero divisor of degree \(2g(C')-2\). Its having no zeros therefore forces \(g(C')=1\). The étale Riemann–Hurwitz formula then gives \(g(C)=1\).

After choosing origins, a connected finite étale cover of elliptic curves is an isogeny, and its deck transformations are translations. They act trivially on the one-dimensional space of holomorphic one-forms. Thus, for a nonzero holomorphic one-form \(\eta\) on \(C'\), write

\[
p^*\Theta=\eta\otimes v,
\qquad v\in\mathcal R_{\mathbf C}^{\vee}.
\]

Every coefficient is constant on the compact connected \(C'\). Descent of \(p^*\Theta\) implies that \(v\) is monodromy invariant. Root regularity makes \(v\ne0\). The invariant negative-definite pairing identifies the dual root representation with the root representation, and a nonzero invariant complex vector gives a nonzero invariant real vector. Hence \(H^0(C,\mathcal R)\ne0\). ∎

Combining this theorem with (2) excludes every root-regular closed tube satisfying the topological hypotheses. Without root regularity, the vanishing of some inherited root periods does not imply that the fibers are singular.

## A sufficient ALE compatibility condition

Kronheimer's necessary nondegeneracy condition says that the three Kähler classes of a smooth ALE hyperkähler four-manifold cannot all vanish on a root. The precise statement is recalled in [Yan, arXiv:2310.10979v2, §2.1, Theorem 2.4](https://arxiv.org/html/2310.10979v2), citing Kronheimer's Theorem 1.2; the condition is displayed just before Theorem 2.3.

Consequently a sufficient extra hypothesis is that, on each transverse fiber, the actual ambient Kähler root periods agree up to a nonzero real scale with those of one member \(\omega_I\) of a smooth complete ALE hyperkähler triple, and the inherited relative holomorphic root periods agree up to a nonzero complex scale with those of \(\omega_J+i\omega_K\). By (2), the \(\omega_I\) root periods are all zero. Nondegeneracy then forces the complex period of every root to be nonzero, giving root regularity.

This is a condition on the actual cohomological period data. It is not enough to know that the underlying four-manifold admits some ALE metric. The metric induced on a fiber of a holomorphic submersion from a Ricci-flat threefold need not itself be Ricci-flat, complete ALE, or compatible with the inherited relative form. Neither the needed identification nor uniform control of it has been obtained for general metric degenerations.

## Why the normalization cannot be omitted

The companion [period-regularity note](ade-period-regularity.md) constructs a local holomorphic \(A_1\) fibration in volume coordinates of any compact CY3. With

\[
q(z)=z_1^2+z_2^2+z_3^2,
\qquad \Phi_a(z)=(e^{iaz_3}z_1,z_2,z_3),
\qquad \pi_a=q\circ\Phi_a^{-1},
\]

the period of the actual inherited relative form on the transported root sphere at \(t=r^2\) is

\[
\frac{2\pi}{a}\sin(ar).
\tag{4}
\]

It vanishes at the smooth fiber \(r=\pi/a\). The actual Kähler form is exact on the local domain, so its root period is also zero. The construction uses the actual parallel ambient volume form when the compact metric is Ricci-flat. It invalidates the proposed pointwise implication from smoothness and ambient parallelness to root regularity.

For a single analytic unit extending across the central quadratic singularity, the companion note proves instead \(P(s)=2\pi sA(s^2)\), with \(A(0)\ne0\). Nonvanishing holds after shrinking by an amount depending on that unit. The examples in (4) show that no common shrinking follows from nonvanishing alone.

Thus the global theorem identifies a concrete sufficient normalization for excluding a closed curve stratum. It does not prove that every singular-curve metric limit has enhancement points, and it does not close the degree or deformation-finiteness problem. The remaining geometric step is to obtain the required ALE/residue comparison from the actual limit, or to use the carrier theorem without such period regularity.
