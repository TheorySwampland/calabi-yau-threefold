# Analytic realization and the selector in the smooth-link sector

Date: 2026-11-01. Status: a source-led local realization result and new global application, awaiting independent review. No polarization is required for the local realization. The smooth-link hypothesis and the diameter bound remain substantive restrictions.

## Result

Let \((X_i,g_i,J_i)\) be a sequence of the project's smooth projective strict CY threefolds, with Ricci-flat Kähler metrics of volume one and diameter at most \(D\). Suppose a compact GH limit \(Z\) has the following property:

\[
\text{At every }p\in Z^{\rm sing},\text{ one tangent cone has a smooth compact link.}
\tag{1}
\]

Then \(Z\) has a compact normal Kähler analytic realization compatible with the limiting complex structure on \(Z^{\rm reg}\). In particular, the [holomorphic-selector theorem](metric-holomorphic-selector.md) supplies globally generated nef-and-big line bundles on the original \(X_i\), along the convergent subsequence, with

\[
0<L_i^3\le C.
\tag{2}
\]

The Picard numbers are unrestricted. The constant may depend on this one limit and subsequence. Analytic realization is supplied by an existing theorem of Junsheng Zhang; local metric potential existence follows from the new [smooth-link period theorem](metric-smooth-link-period.md) and the retained potential machinery. These attributions are kept separate below.

## The local realization is already in the literature

The relevant primary source is Junsheng Zhang, *On polynomial convergence to tangent cones for singular Kähler–Einstein metrics*, J. reine angew. Math. **826** (2025), 271–302, [DOI](https://doi.org/10.1515/crelle-2025-0044). The fixed accessible text used here is [arXiv:2407.07382v1](https://arxiv.org/html/2407.07382v1), Theorem 1.1 and §3; the published bibliographic record and theorem statement agree with these inputs.

The setup is an unpolarized, noncollapsed pointed GH limit of complete Kähler–Einstein manifolds with uniformly bounded Einstein constants. At an isolated singular point \(p\), Zhang assumes

\[
|\operatorname{Rm}_g(x)|\le C_p d(p,x)^{-2}
\tag{3}
\]

near \(p\). Theorem 1.1 states that Donaldson–Sun's two-step degeneration theory applies under this condition. For the exact part used here, [§3, immediately after Proposition 3.1](https://arxiv.org/html/2407.07382v1#S3), explicitly obtains the normal complex analytic structure on the actual metric neighborhood, using holomorphic functions on the approximating domains. Section 3 then works with embeddings of those neighborhoods, not merely with an abstract analytic tangent cone.

Two scope points matter.

* The introduction and §3 explicitly remove the polarization hypothesis. The source's assumptions on the local metric limit are met by the present strict CY sequence; in particular the original canonical bundles are holomorphically trivial.
* The paragraph after Theorem 1.1 identifies (3) with the existence of a smooth tangent link, using the Einstein regularity and uniqueness results. The quantitative polynomial convergence conclusion in the other part of that theorem requires an additional algebraic condition \(\mathcal C=W\). We do not use that condition or that conclusion.

Indeed, Zhang's Corollary 1.3 gives examples with a unique smooth-link tangent cone but no polynomial convergence to it. The present application allows those logarithmic regimes. It only needs smooth annular convergence and the contracting flow proved in [metric-smooth-link-period.md](metric-smooth-link-period.md).

## From the local theorem to a compact analytic space

**Proposition 1.** Under (1), the metric singular set is finite, and \(Z\) admits an actual compact normal analytic realization.

**Proof.** By Colding–Minicozzi's local uniqueness theorem and Einstein epsilon regularity, a point with a smooth tangent link has a punctured neighborhood entirely contained in \(Z^{\rm reg}\); this is Lemma 1 of the smooth-link period note. The same annular estimates give (3). Thus every singular point is isolated.

The singular set is closed because the regular locus is open. A closed discrete subset of a compact space is finite: an infinite subset would have an accumulation point in the closed singular set, contradicting its isolation. This establishes finiteness rather than assuming it at the start.

Choose pairwise disjoint small metric neighborhoods of these finitely many points. Zhang's theorem gives an actual normal analytic structure on each, compatible with the regular complex structure. Glue them to the pre-existing complex manifold \(Z^{\rm reg}\). All overlaps involving distinct singular charts are empty; the other overlaps lie in the regular locus and have the same complex structure. Therefore they define a normal complex-space structure on the original compact Hausdorff space \(Z\). It has the required actual topology and compatibility. ∎

Normality also makes the local extension canonical: locally bounded holomorphic functions on the regular locus extend across the isolated point. Thus refining or overlapping two such charts does not introduce a choice of incompatible holomorphic sheaf.

## Automatic Kählerness and integral selection

**Theorem 2.** Under (1), the analytic realization in Proposition 1 is Kähler. For the given strict CY sequence it is also Gorenstein canonical with trivial canonical sheaf, and the selector conclusion (2) holds.

**Proof.** Apply the retained [canonical-realization argument](metric-canonical-realization.md) to the actual normal analytic space. The limiting parallel volume form gives the Gorenstein canonical structure and trivial canonical sheaf without assuming Kählerness first. The regular analytic and metric loci coincide by [metric-analytic-regularity.md](metric-analytic-regularity.md).

At each singular point, Theorem 3 of [metric-smooth-link-period.md](metric-smooth-link-period.md) applies to the bounded closed Kähler form and gives

\[
[\omega_\infty]=0
\quad\text{on a sufficiently small punctured neighborhood.}
\tag{4}
\]

The [local potential-class theorem](metric-local-potential-class.md) converts (4) into a single local metric potential. The [potential-removal theorem](metric-potential-removal.md) makes that potential locally Lipschitz. Its strict plurisubharmonicity follows from the retained comparison with local embedding forms. The regular part has its usual smooth local potentials. Normal pluriharmonic extension and the retained Richberg smoothing argument glue these local data into a global Kähler structure.

This proves precisely the actual compact normal Kähler realization required by [metric-holomorphic-selector.md](metric-holomorphic-selector.md). That theorem then constructs the original-model line bundles in (2). It does not replace \(X_i\) by another birational model or impose a Picard-rank condition. ∎

The passage from local charts to a global Kähler structure is part of the application above; it is not inferred just from the phrase “normal analytic space” in Zhang's theorem. The period and potential steps supply the missing positivity data explicitly.

**Corollary 3.** Let \(\mathcal A\) be a collection of volume-one Ricci-flat representatives of strict projective CY threefolds, with diameter at most \(D\). Suppose every sequence in \(\mathcal A\) has a GH-convergent subsequence whose limit satisfies (1). Then \(\eta\) is uniformly bounded on \(\mathcal A\).

**Proof.** Otherwise choose \(X_i\in\mathcal A\) with \(\eta(X_i)\to\infty\). The assumed subsequence has a limit satisfying (1), so Theorem 2 gives \(\eta(X_i)\le L_i^3\le C\), a contradiction. No constants need to be uniform across different possible limits. ∎

Through the inherited \(\eta\)-to-deformation-finiteness bridge, only finitely many exact smooth deformation classes are represented by such a collection. To apply this to every strict CY threefold would still require a uniformly bounded-diameter choice and the stated limit condition. Neither is proved here.

## An independent completion mechanism

There is also a direct explanation of local realization in this sector. It is useful because it identifies a weaker sufficient analytic mechanism than reproducing the complete Donaldson–Sun construction. The application above uses Zhang's theorem and does not depend on this alternative argument.

**Completion criterion.** Let \(M\) be a connected smooth complex threefold which is the whole punctured neighborhood of a single point in a metric completion. Suppose it has a proper smooth strictly plurisubharmonic function

\[
\varphi:M\longrightarrow(0,B),
\tag{5}
\]

such that \(\varphi\to0\) is equivalent to approaching the omitted metric point. Assume every bounded holomorphic function on a smaller punctured metric neighborhood has a unique continuous extension to that point. Then adjoining that point gives a normal analytic germ, with the actual completed topology.

For the source input, [Andreotti–Siu, *Projective embedding of pseudoconcave spaces*, §3, Proposition 3.2, printed p. 243](https://www.numdam.org/article/ASNSP_1970_3_24_2_231_0.pdf#page=14), supplies a Stein completion of a \((0,0)\)-convex-concave space with a proper interval-valued strictly psh exhaustion and depth at least three. A smooth threefold satisfies this depth condition. Normalize the completion, which preserves Steinness and the open copy of \(M\), and retain its connected component containing \(M\). Denote it by \(Y\) and put \(K=Y\setminus M\). Their definition, printed p. 241, gives compactness of

\[
K\cup\{\varphi\le d\}\qquad(0<d<B).
\tag{6}
\]

The following identification of \(K\) uses the actual metric completion, and is the additional deduction.

First, a sequence from \(M\) accumulating at \(\partial K\) must satisfy \(\varphi\to0\). Properness of (5) excludes accumulation with \(\varphi\) in a compact subinterval. Escape through \(\varphi\to B\) is also excluded: Proposition 1.3 of Andreotti–Siu allows holomorphic interpolation with values \(j\) on a discrete subsequence approaching that outer end, and Proposition 3.1 extends this holomorphic function to the normal Stein completion. Its values could not diverge on a sequence converging in \(Y\).

Now any \(f\in\mathcal O(Y)\) is bounded on the smaller compact completion core (6). Its restriction near the metric point has a single limiting value \(\ell_f\), so \(f=\ell_f\) on \(\partial K\). The maximum principle gives the same equality on all of \(K\): if \(|f-\ell_f|\) had a positive maximum on compact \(K\), it would occur in its interior and force \(f\) to be constant on connected normal \(Y\), a contradiction. Stein holomorphic separation then gives \(|K|\le1\). The inner end is noncompact, so compactness in (6) forces \(K\ne\varnothing\). Therefore \(K\) is a singleton.

Finally, any sequence with \(\varphi\to0\) lies in a compact completion core and can accumulate only in \(K\). Conversely, a sequence from \(M\) approaching \(K\) must have \(\varphi\to0\) by the preceding argument. These statements identify the analytic and metric one-point completions homeomorphically. This proves the criterion.

In the smooth-link setting, the heat-radius function in [metric-smooth-link-period.md](metric-smooth-link-period.md) supplies \(\varphi=b^2\). Its Hessian estimate gives

\[
\operatorname{Hess}(b^2)=2|\nabla b|^2g+o(1)g,
\qquad |\nabla b|\ge c>0.
\tag{7}
\]

On a Kähler manifold the Levi form is the complex-invariant part of the real Hessian, so \(b^2\) is strictly psh on the entire sufficiently small punctured end. The flow gives properness to the interval, and \(b\asymp d(p,\cdot)\) gives the required cofinality. Bounded holomorphic functions are harmonic; the retained capacity-removal and Honda regularity argument gives their unique Lipschitz extension across the metric point. Thus the criterion applies directly.

This mechanism requires a cofinal strictly psh function on the whole actual end. One strict outer collar alone is insufficient. In a singular-link sector, the present heat-radius proof does not provide (7) across the singular directions, so the criterion does not remove that remaining obstacle.
