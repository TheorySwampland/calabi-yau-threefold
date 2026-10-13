# Primitive additive suspension: automatic curvature decay

Date: 2026-10-14. Batch 29 exploration. The arguments below are new and await independent review. The preceding no-line argument is retained without re-audit. This note combines the orbit analysis in [the noncollapse note](primitive-additive-suspension-noncollapse.md) with noncollapsed Einstein regularity.

## Result

Let \((M^6,g)\) be a connected complete Ricci-flat manifold with \(\pi_1(M)=\mathbb Z^2\) and \(\operatorname{Vol}B(p,R)\geq cR^4\) for \(R\geq1\). Suppose its universal cover is nonflat. Then every tangent cone at infinity of the universal cover has the form

\[
\mathbb R^2\times(\mathbb R^4/G),
\]

where \(G\subset O(4)\) is a nontrivial finite group acting freely on \(S^3\). In every equivariant blowdown, the limiting deck orbit is exactly the Euclidean vertex plane \(\mathbb R^2\times\{0\}\). Consequently

\[
\lim_{R\to\infty}\sup_{d(p,q)\geq R}d(p,q)^2|\mathrm{Rm}|(q)=0.
\]

These conclusions require neither Kählerness nor a curvature-energy assumption. If, in addition,

\[
\int_M|\mathrm{Rm}|^2\,dV<\infty,
\]

then Minerbe's weighted curvature theorem improves the decay to

\[
|\mathrm{Rm}|=O(r^{-10/3}),\qquad r=d(p,\cdot).
\]

For the additive suspension \(Z_t\), nonflatness of the universal cover follows from its underlying topology \(Y_m\times\mathbb C\), with \(b_2=m-1>0\). Thus every metric under discussion satisfies these conclusions. The subsequent [holonomy](primitive-additive-suspension-holonomy.md) and [parallel-form](primitive-additive-suspension-parallel-form.md) arguments turn this decay into a parallel form and a line, contradicting the retained no-line theorem. The assembled new proof excludes the proposed quartic-growth, finite-energy complete Ricci-flat Kähler metric and awaits independent review.

## Retained orbit input

Write \(\Gamma=\mathbb Z^2\), choose a lift \(\widetilde p\), and set

\[
\ell(v)=d(\widetilde p,v\widetilde p),\qquad
N(R)=\#\{v:\ell(v)\leq R\}.
\]

Dirichlet-domain packing, fixed generators, and Bishop comparison give

\[
N(R)\asymp R^2,
\qquad
\operatorname{Vol}B_{\widetilde M}(\widetilde p,R)\asymp R^6,
\qquad
\operatorname{Vol}B_M(p,R)\asymp R^4.
\]

The orbit lemma in [the noncollapse note](primitive-additive-suspension-noncollapse.md) further gives \(c_0\|v\|\leq\ell(v)\leq C_0\|v\|\). The rescaled orbit converges to a complete normed real plane with its stable norm. This is an intrinsic statement about the full orbit metric, not just about its counting function.

Therefore, if

\[
(\widetilde M,R_i^{-2}g,\widetilde p,\Gamma)
\longrightarrow(C,o,H)
\]

equivariantly, then \(Ho\), with the distance induced from \(C\), is that normed plane. In particular its Hausdorff dimension is exactly two.

## Cone classification

The positive asymptotic volume ratio makes every blowdown a six-dimensional noncollapsed Ricci-limit metric cone. The standard metric-cone theorem is recalled as Theorem 2.5 in [Pan–Ye, *Nonnegative Ricci curvature, splitting at infinity, and first Betti number rigidity*](https://arxiv.org/pdf/2404.10145). Write its maximal Euclidean splitting as

\[
C=\mathbb R^k\times C',\qquad o=(0,v),
\]

where \(C'\) contains no line. Its cone-vertex set is \(\mathbb R^k\times\{v\}\). Every isometry preserves that set; this is the cone-isometry observation used in Proposition 2.7 of the same paper. Hence

\[
Ho\subseteq\mathbb R^k\times\{v\}.
\]

Since \(Ho\) has dimension two, \(k\geq2\).

Cheeger–Naber's [Theorem 1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v182-n3-p05-p.pdf), p. 1095, bounds the Hausdorff and Minkowski dimension of the singular set of a noncollapsed bounded-Ricci limit by \(n-4\). Here this is two. Their Theorem 2.11, p. 1105, gives the Einstein regularity-scale estimate on nearly Euclidean balls; elliptic regularity then gives smooth convergence on the regular locus.

The cone cannot be Euclidean: volume convergence would give asymptotic volume ratio one for \(\widetilde M\), and Bishop–Gromov equality would force \(\widetilde M\) to be Euclidean. Thus the transverse cone tip \(v\) is singular. Indeed, a cone that is regular at its tip is Euclidean. It follows that the full \(k\)-dimensional vertex plane is singular, so \(k\leq2\). Therefore \(k=2\) and \(\dim C'=4\).

There is no singular point of \(C'\) away from \(v\). Otherwise all its positive radial dilates would be singular, and their product with the Euclidean plane would form a three-dimensional singular subset of \(C\), contradicting the preceding dimension bound. Thus \(C'\setminus\{v\}\) is smooth and Ricci-flat. Its compact three-dimensional link is a smooth Einstein manifold with \(\operatorname{Ric}=2g\). In dimension three this means constant sectional curvature one. Its universal cover is \(S^3\), so the link is \(S^3/G\) for a finite group acting freely. This proves the claimed cone classification.

This proof requires no extension theorem for a flat metric across an arbitrary singular set: the codimension bound first removes every transverse singular point except the cone tip.

## Orbit fullness

The limiting orbit is a complete normed plane embedded isometrically in the Euclidean vertex plane. Such an embedding \(f\) is onto. For \(a,b\in\mathbb R^2\), the point \(f((a+b)/2)\) lies at half the endpoint distance from each of \(f(a),f(b)\). Equality in the Euclidean triangle inequality forces

\[
f((a+b)/2)=\tfrac12(f(a)+f(b)).
\]

Continuity makes \(f\) affine. Injectivity gives rank two, and hence surjectivity. Therefore

\[
Ho=\mathbb R^2\times\{0\}.
\]

The assertion identifies the orbit, not the entire limiting group. In particular it does not exclude compact rotational isotropy or a coupling of translations to transverse rotations.

## Downstairs decay

Suppose, toward a contradiction, that there exist \(\varepsilon>0\) and points \(q_i\in M\) with

\[
R_i=d(p,q_i)\longrightarrow\infty,
\qquad
R_i^2|\mathrm{Rm}|(q_i)\geq\varepsilon.
\]

Lift a minimizing segment from \(p\) to \(q_i\), starting at \(\widetilde p\), and call its endpoint \(\widetilde q_i\). The minimizing lift satisfies

\[
d(\widetilde p,\widetilde q_i)
=d(\widetilde q_i,\Gamma\widetilde p)
=R_i.
\]

After a subsequence, the equivariant blowdown and the marked points converge to \((C,o,H,q_\infty)\). Orbit-distance passes to this limit: orbit points relevant to its infimum have uniformly bounded scaled distance from \(o\), so the defining equivariant approximations apply. Thus

\[
d_C(q_\infty,Ho)=d_C(q_\infty,o)=1.
\]

Orbit fullness puts \(q_\infty\) off the entire singular vertex plane. It is consequently a smooth flat point of \(\mathbb R^2\times(\mathbb R^4/G)\). Smooth Einstein convergence on a neighborhood of \(q_\infty\) gives

\[
R_i^2|\mathrm{Rm}|(q_i)
=|\mathrm{Rm}_{R_i^{-2}g}|(\widetilde q_i)
\longrightarrow0,
\]

the required contradiction. Since every violating sequence would lead to this contradiction, the decay is uniform outside large balls.

The minimizing-lift condition is essential here. Curvature on the cover need not decay with distance from \(\widetilde p\): translates of a fixed curved region go to infinity along the deck orbit.

## Weighted improvement

Use [Minerbe, *Weighted Sobolev inequalities and Ricci flat manifolds*, arXiv:math/0602136v2](https://arxiv.org/pdf/math/0602136), Theorem 2.16, Definition 4.3, and Theorem 4.18. The endpoint theorem is numbered 4.17 in the older author-hosted version, so theorem numbers must be paired with their version.

Here are the hypotheses in the present case. Two-sided quartic volume growth, together with the smooth small-ball behavior \(V(p,s)\asymp s^6\), yields a constant \(a>0\) such that

\[
\frac{V(p,R)}{V(p,s)}\geq a(R/s)^4
\quad(0<s\leq R).
\]

For \(s,R\geq1\), use the quartic bounds. For \(s,R\leq1\), use the sixth-power bounds and \((R/s)^6\geq(R/s)^4\). In the remaining case \(s\leq1\leq R\), use \(R^4/s^6\geq(R/s)^4\). Thus the weighted Sobolev inequality applies with \(\nu=4>2\).

Its weight is

\[
\rho(r)=\frac{r^6}{V(p,r)}\asymp r^2
\quad(r\geq1),
\]

and \(\rho\) stays bounded near \(p\). The already proved decay gives \(\sup_{r\geq1}r^2|\mathrm{Rm}|<\infty\). Consequently finite total \(L^2\) energy implies

\[
\int_M\rho(r)|\mathrm{Rm}|^3\,dV<\infty.
\]

In Ricci-flat geometry the Weyl tensor is the full curvature tensor, so this is exactly the weighted curvature integrability needed to make Minerbe's Sobolev-curvature invariant finite. The endpoint threshold is

\[
\nu>\frac{4(n-2)}{n-1}.
\]

With \(n=6\), \(\nu=4\), it is satisfied since \(4>16/5\). The resulting decay exponent is

\[
\frac{(\nu-2)(n-1)}{n-3}=\frac{10}{3}.
\]

No asymptotic fibration, injectivity-radius hypothesis, or Kähler assumption is added in this application.

## Direct energy consequence

For completeness, finite quotient energy has a useful equivariant formulation even before the stronger cone classification. Put \(\mathcal O=\Gamma\widetilde p\) and \(E(U)=\int_U|\mathrm{Rm}|^2\). A Dirichlet cell meeting \(B_R(\widetilde p)\) has center \(\gamma\widetilde p\) within \(2R\). Also \(d(\widetilde x,\mathcal O)=d_M(\pi\widetilde x,p)\). Hence

\[
R^{-2}\!\int_{B_R(\widetilde p)\setminus T_{\varepsilon R}(\mathcal O)}|\mathrm{Rm}|^2
\leq C E(M\setminus B_{\varepsilon R}(p))\longrightarrow0.
\]

Thus normalized lifted curvature energy concentrates along the limiting deck orbit. This estimate alone does not give pointwise regularity in dimension six; the cone classification and the minimizing lift supply the stronger argument above.

## Forward conclusion

The decay \(O(r^{-10/3})\) satisfies the curvature assumption (AF) in [Chen–Li, *On the geometry of asymptotically flat manifolds*, Theorem 1.2](https://arxiv.org/pdf/1908.07248): take \(K(r)=Cr^{-4/3}\) outside a compact set, so \(\int_1^\infty K(s)\,ds/s<\infty\). Their torus-fibration theorem also requires strong holonomy control (SHC). This means that rotational holonomy of every geodesic loop of length less than \(\kappa r\), for one fixed \(\kappa<1/2\), tends uniformly to the identity at infinity. The separate [holonomy note](primitive-additive-suspension-holonomy.md) now establishes this additional condition for the additive suspension, using its escaping fixed-area elliptic family and its global parallel volume form.

With (SHC), that theorem supplies a torus fibration over an ALE end with fibers converging to a fixed flat torus. The [parallel-form note](primitive-additive-suspension-parallel-form.md) supplies the additional global step: a vertical harmonic asymptote and exact calibrated area identity force the period form to be parallel. Its lifted real part yields a line, contradicting the retained no-line theorem. The resulting nonexistence conclusion for the quartic-growth, finite-energy complete Ricci-flat Kähler metric is a new author proof awaiting independent review.
