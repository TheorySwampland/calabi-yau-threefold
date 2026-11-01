# Canonical structure of an actual analytic metric limit

Date: 2026-11-01. Status: new conditional structure theorem, awaiting independent review. The analytic realization assumed below is not constructed here.

## Result

Let \(X_i\) be smooth projective members of the [specified class](../input/56-calabi-yau-threefold-deformation-finiteness.md), of arbitrary Picard number. Give them Ricci-flat Kähler metrics with \(\int_{X_i}\omega_i^3=1\) and a common diameter bound. Suppose a compact GH limit \(Z\) has an actual realization as a normal compact complex space \(Y\), by a homeomorphism identifying the smooth Kähler convergence region \(U=Z\setminus S\) with an open subset of \(Y^{\rm reg}\), compatibly with its complex structure.

**Theorem 1.** Under these assumptions, \(Y\) has canonical singularities, its canonical divisor is Cartier and linearly trivial, and \(b_1(Y)=0\). If \(Y\) is additionally a Kähler complex space, then

\[
H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0,
\qquad Y\text{ is projective}.
\tag{1}
\]

Every Kähler resolution \(\widetilde Y\to Y\) then has \(q(\widetilde Y)=0\). Every holomorphic one-form on \(U\) with bounded norm in the limiting metric is zero.

No integral metric class, bound on Picard number, or algebraic smoothing family is assumed. In particular, this theorem does not obtain an actual analytic realization from algebraic tangent cones. The Kähler assumption in the second part means the existence of global compatible local smooth Kähler potentials, not merely a Kähler metric on \(U\).

## Coordinate control and extension across the metric singular set

The metric package from [the first limit note](metric-projective-limit.md) gives \(\dim_{\rm H}S\le2\), zero \(2\)-capacity, and smooth Kähler convergence on compact subsets of \(U\). Its bounded-harmonic-function argument makes every bounded holomorphic coordinate of an actual local embedding of \(Y\) Lipschitz in the limiting metric.

On a relatively compact embedded chart, let \(\eta\) be the restriction of the ambient Euclidean Kähler form. Coordinate Lipschitz bounds give, on the regular convergence region in that chart,

\[
0<\eta\le C\omega_\infty.
\tag{2}
\]

The same coordinate map sends the metric singular set to a set of Euclidean Hausdorff dimension at most two. In a chart contained in \(Y^{\rm reg}\), that set therefore has zero ordinary Euclidean \(W^{1,2}\)-capacity in real dimension six.

**Lemma 2.** Every holomorphic \(p\)-form \(\sigma\) on \(U\), \(1\le p\le3\), with bounded limiting metric norm extends holomorphically across \(S\cap Y^{\rm reg}\).

**Proof.** Work on a relatively compact smooth coordinate chart of \(Y^{\rm reg}\). With the conventional positive constant for a \((p,0)\)-form, (2) gives

\[
\int i^{p^2}\sigma\wedge\overline\sigma\wedge\eta^{3-p}
\le C\int i^{p^2}\sigma\wedge\overline\sigma\wedge\omega_\infty^{3-p}
\le C'\int\omega_\infty^3<\infty.
\tag{3}
\]

Thus every coefficient of \(\sigma\) in ordinary holomorphic coordinates is locally \(L^2\) for Euclidean measure. If \(f\) is one coefficient, take Euclidean cutoffs \(\chi_j\) vanishing near the omitted set, tending to one off it, with \(\|d\chi_j\|_2\to0\). In the distributional \(\bar\partial\) equation, the only error is bounded by

\[
C\|f\|_{L^2(\operatorname{supp}d\chi_j)}\|d\chi_j\|_2\longrightarrow0.
\]

Hence the \(L^2\) extension satisfies \(\bar\partial f=0\) on the whole chart and is holomorphic by elliptic regularity. Uniqueness makes these extensions agree. ∎

This argument concerns the additional metric singular set inside the smooth analytic locus. Extension across the analytic singularities is addressed separately below; an arbitrary reflexive differential is not assumed to be the restriction of a smooth ambient differential.

## The parallel volume form and canonical singularities

Choose nowhere-zero holomorphic three-forms \(\Theta_i\) on \(X_i\), with their magnitudes normalized so that

\[
i^9\Theta_i\wedge\overline\Theta_i=c\,\omega_i^3
\tag{4}
\]

for one fixed positive dimensional constant. Ricci-flatness makes these forms parallel. Smooth convergence on regular compact subsets, a subsequence of phases, and a diagonal argument produce a global parallel holomorphic three-form \(\Theta\) on \(U\), with constant nonzero norm and the limiting identity (4).

Lemma 2 extends \(\Theta\) to \(Y^{\rm reg}\). Its zero set there would be a divisor if nonempty. Such a divisor cannot be supported on \(S\cap Y^{\rm reg}\), whose Euclidean Hausdorff dimension is at most two, whereas a divisor has real dimension four. Thus \(\Theta\) is nowhere zero on \(Y^{\rm reg}\).

Normality extends this trivialization reflexively across the analytic singular locus. Consequently the canonical Weil divisor determined by \(\Theta\) is zero; it is Cartier and linearly trivial. On any resolution \(\pi:\widetilde Y\to Y\), its pullback is a meromorphic top form whose divisor records the discrepancies of this Cartier canonical divisor.

The top-form mass is finite:

\[
\int_{Y^{\rm reg}}i^9\Theta\wedge\overline\Theta
=c\int_U\omega_\infty^3<\infty.
\tag{5}
\]

Indeed, the added set in \(Y^{\rm reg}\) has ordinary measure zero. Pulling back through the resolution preserves this integral away from its exceptional divisor. At the generic point of an exceptional prime \(E\), write

\[
\pi^*\Theta=z^{a_E}u\,dz_1\wedge dz_2\wedge dz_3,
\qquad u\text{ a nonvanishing holomorphic unit}.
\]

The exponent is an integer because \(K_Y\) is Cartier. Finite mass requires \(a_E>-1\), so \(a_E\ge0\). This holds on every resolution and proves that \(Y\) is canonical. Equivalently, one can use the standard top-form integrability extension criterion recalled at the start of [Kebekus–Schnell, §1.2](https://www.math.stonybrook.edu/~cschnell/pdf/papers/ratlExt.pdf#page=2).

Canonical singularities are rational and Cohen–Macaulay. Together with Cartier \(K_Y\), this also makes the dualizing sheaf invertible and trivial. The proof has not presumed that property before establishing canonical singularities.

## First cohomology and projectivity

Complex analytic spaces are locally contractible by triangulability. Thus the revised fundamental group of \(Y\) equals its ordinary fundamental group. [Sormani–Wei, *Hausdorff convergence and universal covers*, Theorem 1.1](https://web.math.ucsb.edu/~wei/paper/Sormani-Wei2001.pdf#page=2) gives, for all sufficiently large \(i\), a surjection

\[
\pi_1(X_i)\twoheadrightarrow\pi_1(Y).
\tag{6}
\]

Since \(b_1(X_i)=2h^1(X_i,\mathcal O_{X_i})=0\), abelianization and tensoring with \(\mathbf R\) give \(H^1(Y,\mathbf R)=0\). No simple-connectedness assumption on \(X_i\) is needed.

Now assume that \(Y\) is Kähler. A projective resolution \(\widetilde Y\to Y\) can be taken Kähler, by the modification property recalled in [Höring–Peternell, *Minimal models for Kähler threefolds*, Remark 2.3](https://math.univ-cotedazur.fr/u/hoering/articles/a21-kaehler-mmp.pdf#page=6). Rational singularities give

\[
H^1(Y,\mathbf R)\simeq H^1(\widetilde Y,\mathbf R),
\qquad H^j(Y,\mathcal O_Y)\simeq H^j(\widetilde Y,\mathcal O_{\widetilde Y}).
\tag{7}
\]

The degree-one real statement follows by pushing forward the exponential sequence and using \(R^1\pi_*\mathcal O_{\widetilde Y}=0\); it is also recorded in §3, footnote 4 of the same source. Hence Kähler Hodge theory gives \(q(\widetilde Y)=h^1(Y,\mathcal O_Y)=0\). Serre duality on the compact Gorenstein threefold, with trivial dualizing sheaf, then yields \(H^2(Y,\mathcal O_Y)=0\).

For completeness, projectivity follows from the singular version of the usual rational-Kähler-class argument. On a compact Kähler space with rational singularities,

\[
H^1(Y,\mathcal{PH}_{Y,\mathbf R})
\hookrightarrow H^2(Y,\mathbf R)
\]

has image \(\ker[H^2(Y,\mathbf R)\to H^2(Y,\mathcal O_Y)]\), and its Kähler cone is open. These facts are recalled in the [proof of Claudon–Graf–Guenancia, Corollary 3.12, printed p. 788](https://ems.press/content/serial-article-files/43584#page=20). The kernel here is all of \(H^2(Y,\mathbf R)\). Therefore the open Kähler cone contains a rational class. After multiplying, it is integral and is the Chern class of a holomorphic line bundle by the exponential sequence. Its Kähler Bott–Chern class gives a positive metric on that bundle; the Kodaira–Grauert embedding criterion makes \(Y\) projective. This proves (1).

No upper bound for the degree of this projective embedding has been obtained. For a fixed limiting subsequence, only the existence of one such embedding is needed for the metric transfer argument.

## Bounded one-forms cannot survive

Let \(\sigma\) be a bounded holomorphic one-form on \(U\). Lemma 2 first extends it to \(Y^{\rm reg}\). Since \(Y\) has rational singularities, [Kebekus–Schnell, Corollary 1.8](https://www.math.stonybrook.edu/~cschnell/pdf/papers/ratlExt.pdf#page=4) extends it to a holomorphic one-form on \(\widetilde Y\). This theorem applies to complex spaces and does not require prior algebraicity. Equation (7) gives \(q(\widetilde Y)=0\), so that extension, and hence \(\sigma\), is zero.

In particular, the regular limit carries no nonzero bounded parallel real one-form: its \((1,0)\)-part would be a bounded holomorphic one-form. This is the geometric input used in [the form-correction argument](metric-form-correction.md) to exclude small one-form eigenvalues and to improve the curvature correction. It does not assert one-form spectral stability for arbitrary six-dimensional Ricci limits.

## Scope

The theorem shows that an actual compact Kähler analytic realization of the stipulated strict-CY sequence is already a projective canonical strict-CY singular space, of arbitrary Picard rank. The [earlier Čech proof](metric-kahler-limit.md) remains valid and obtains its integral-period conclusion without needing this additional structure theorem.

The main unresolved existence issue is unchanged: a normal analytic realization, compatible with the smooth limit complex structure, has not been constructed for every normalized sequence; the auxiliary global Kähler property also remains an input. The complete-bubble algebraization theorem concerns a different space and does not supply either assertion for the compact limit. Uniform diameter selection across deformation classes is still separate. None of these singular limits is identified with an original smooth deformation class merely by being a GH limit.
