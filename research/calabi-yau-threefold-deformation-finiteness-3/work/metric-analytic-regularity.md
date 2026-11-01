# Analytic regularity and a local potential criterion

Date: 2026-11-01. Status: new conditional regularity theorem and a sufficient Kähler criterion, awaiting independent review. Actual analytic realization and general local potential existence remain unproved.

## Result

Suppose a normalized noncollapsed Ricci-flat sequence in the [specified class](../input/56-calabi-yau-threefold-deformation-finiteness.md) has the actual normal compact complex analytic realization considered in [metric-canonical-realization.md](metric-canonical-realization.md). A Kähler structure on that analytic realization is not assumed in this note.

Two further conclusions are available.

* The metric regular locus equals the analytic regular locus. The limiting Ricci-flat metric extends smoothly across every omitted metric-singular point that is analytically smooth. In particular, an actual **smooth** compact analytic realization is automatically Kähler.
* For a possibly singular realization, it suffices to produce a two-sided bounded local potential for the limiting Kähler form near each analytic singular point. Such potentials automatically become metric-Lipschitz, form a continuous strictly plurisubharmonic Kähler cocycle, and can be smoothed. No separate global compatibility condition is needed.

The second assertion is sufficient, not a characterization of every possible auxiliary Kähler structure. It does not derive potentials merely from finite mass of a positive current or from canonical singularities.

## Setting and retained input

Let \((X_i,g_i,J_i,\omega_i)\) be smooth projective strict CY threefolds, of arbitrary Picard number, with

\[
\int_{X_i}\omega_i^3=1,
\qquad \operatorname{diam}(X_i,g_i)\le D.
\]

Let \(Z\) be a compact noncollapsed GH limit, \(S\) its metric singular set, and \(U=Z\setminus S\) the smooth Kähler convergence region. Assume a homeomorphism \(Z\simeq Y\), where \(Y\) is a normal compact complex space and \(U\) identifies biholomorphically with an open subset of \(Y^{\rm reg}\).

The retained metric arguments give \(\dim_{\rm H}S\le2\), zero \(2\)-capacity, and local Lipschitz regularity of actual holomorphic embedding coordinates. If \(\eta\) is the Euclidean Kähler form of a local embedding, then

\[
\eta\le C\omega_\infty
\tag{1}
\]

on relatively compact regular portions of that chart. The image of \(S\) in such coordinates has Euclidean Hausdorff dimension at most two.

The [canonical-realization theorem](metric-canonical-realization.md) also supplies a nowhere-zero holomorphic volume form \(\Theta\) on \(Y^{\rm reg}\), with

\[
\omega_\infty^3=c\,i^9\Theta\wedge\overline\Theta
\tag{2}
\]

on \(U\), for a fixed positive constant. It proves that \(Y\) is canonical and \(K_Y\simeq\mathcal O_Y\) without using a global Kähler assumption. Those results are used here at their recorded evidence status.

## A closed positive integration current

First there is a limited extension available everywhere, including at the analytic singularities. In an embedded chart, define

\[
T(\psi)=\int_U\omega_\infty\wedge\psi
\tag{3}
\]

for compactly supported ambient smooth four-forms \(\psi\), pulled back to the regular part. Its mass is locally finite, since

\[
\int\omega_\infty\wedge\eta^2
\le C\int\omega_\infty^3<\infty.
\tag{4}
\]

The current is positive and closed. To check closedness, use metric capacity cutoffs \(\chi_j\) vanishing near \(S\), with \(\|d\chi_j\|_2\to0\), and integrate by parts on \(U\). The error against a smooth ambient three-form \(\tau\) is

\[
\int_Ud\chi_j\wedge\omega_\infty\wedge\tau.
\]

Actual coordinate Lipschitz bounds make \(|\tau|_{g_\infty}\) bounded on its compact support. The absolute error is therefore at most \(C\|d\chi_j\|_1\to0\). This proves \(dT=0\), without requiring the metric singular set to have been known analytic in advance. The local constructions agree as integration currents on \(Y\).

Equation (1) also gives \(T\ge c\eta\wedge[Y]\) locally, in this ambient current notation. Nevertheless, in an embedding of positive codimension, (3) is an ambient current of bidimension \((2,2)\), carried by \(Y\). It is not an ambient \((1,1)\)-current on a smooth ball to which the ordinary scalar \(\partial\bar\partial\)-lemma can simply be applied. This step supplies neither local scalar potentials on a singular germ nor their boundedness.

## The smooth analytic locus is metrically smooth

**Theorem 1.** Under the stated actual analytic realization, \(U=Y^{\rm reg}\). The limiting form extends as a smooth Ricci-flat Kähler form across \(S\cap Y^{\rm reg}\), and the extended metric has the original local distance.

**Proof.** Take an ordinary holomorphic coordinate ball \(V\Subset Y^{\rm reg}\), and let \(\eta\) now denote its smooth Euclidean form. The extended volume form is

\[
\Theta=f(z)\,dz_1\wedge dz_2\wedge dz_3,
\]

where \(f\) is holomorphic and nowhere zero. On a smaller coordinate ball, (2) gives

\[
\omega_\infty^3=F\eta^3,
\qquad 0<c_0\le F\le C_0,
\qquad F\in C^\infty.
\tag{5}
\]

All eigenvalues of \(\omega_\infty\) relative to \(\eta\) are bounded below by (1), and their product is bounded above by (5). Thus every eigenvalue is also bounded above, giving

\[
c_1\eta\le\omega_\infty\le C_1\eta
\tag{6}
\]

on \(V\cap U\). In particular its coefficients are bounded in the ordinary smooth coordinates.

Let \(A=V\cap S\). The coordinate image of \(A\) has Hausdorff dimension at most two and hence zero Euclidean \(W^{1,2}\)-capacity in real dimension six. Extend the bounded coefficients of \(\omega_\infty\) across this measure-zero set. Euclidean capacity cutoffs and the bound (6) show that the extension is a closed real \((1,1)\)-current on the ordinary ball, still satisfying (6) almost everywhere.

Here a scalar potential can be obtained on a smooth ball without any singular-space Poincaré lemma. One can use the ordinary current \(\partial\bar\partial\)-lemma. Equivalently, solve the Euclidean Poisson equation for the bounded trace of the current, with its constant chosen so that \(dd^c v\) has the same trace. Then \(v\in W^{2,p}_{\rm loc}\) for every finite \(p\). The difference

\[
h=\omega_\infty-dd^c v
\]

is closed, of type \((1,1)\), and primitive. The flat Kähler identities make it co-closed distributionally, so it is a harmonic current and therefore smooth. The smooth local \(\partial\bar\partial\)-lemma produces a smooth potential for \(h\). Adding it to \(v\) gives a continuous strictly plurisubharmonic function \(\varphi\) with

\[
dd^c\varphi=\omega_\infty,
\qquad \varphi\in W^{2,p}_{\rm loc}\quad(p<\infty).
\tag{7}
\]

The almost-everywhere determinant equation from (5) is also its pluripotential Monge–Ampère equation. This follows from [Błocki, *On the regularity of the complex Monge–Ampère operator*, Proposition 1.1](https://gamma.im.uj.edu.pl/~blocki/publ/rc.pdf): for continuous psh functions in \(W^{2,n}\), the Bedford–Taylor measure equals the determinant of the complex Hessian. His Theorem 2.6 then gives smoothness for a smooth positive right side and \(W^{2,p}\), \(p>2n(n-1)\). With \(n=3\), any \(p>12\) in (7) suffices. Hence \(\varphi\), and therefore the extended metric, is smooth. Equation (5) makes the extension Ricci-flat.

It remains to identify its local length metric \(d_g\) with the original \(d\). Paths in a small smooth coordinate ball can be approximated, with arbitrarily small change in length, by paths avoiding \(A\): its real codimension is at least four. This gives \(d\le d_g\) locally on the dense set \(U\), and then by continuity.

For the reverse inequality, a smooth local function with \(|df|_g\le1\) is locally \(d\)-Lipschitz, because the actual coordinates are \(d\)-Lipschitz. Its weak gradient on the full metric space is at most one almost everywhere: this is true on \(U\), and \(S\) has zero measure. The local RCD Sobolev-to-Lipschitz property therefore makes it locally one-Lipschitz for \(d\). The precise local statement is [Gigli–Violo, *Monotonicity formulas for harmonic functions in RCD(0,N) spaces*, Proposition 2.10](https://link.springer.com/article/10.1007/s12220-022-01131-7). Applying it to local distance functions for the smooth metric, or smooth approximations to them, gives \(d_g\le d\) after shrinking the neighborhood. Thus the metrics agree locally.

Every point of \(V\) is consequently a metric regular point, and \(A\) is empty. Since \(U\subset Y^{\rm reg}\) was part of the realization, equality follows. ∎

**Corollary 2.** If the supplied analytic realization \(Y\) is smooth, the limiting form is a global smooth Kähler form on \(Y\). Thus the Kähler condition needed by [the holomorphic-selector theorem](metric-holomorphic-selector.md) is automatic in this case.

For singular \(Y\), Theorem 1 confines the remaining local potential problem to its genuine analytic singular locus. It does not apply the smooth-ball potential argument across those singularities.

## Bounded local potentials supply the global Kähler structure

**Theorem 3.** Retain the actual analytic realization above. Suppose that every point of \(Y^{\rm sing}\) has a neighborhood \(V\) for which there is a smooth real function \(\varphi\) on \(V\cap Y^{\rm reg}\) satisfying

\[
dd^c\varphi=\omega_\infty,
\qquad |\varphi|\le C_V<\infty.
\tag{8}
\]

Then \(Y\) is a Kähler complex space. The local potentials in (8) extend as metric-Lipschitz functions after shrinking their neighborhoods. No prior global cohomology class or compatibility data for those local choices is required.

**Proof.** Trace (8) in the limiting metric. It gives \(\Delta\varphi=c_3\), for a fixed constant determined by the \(dd^c\) convention. On a smaller neighborhood, choose a globally defined bounded mean-zero right side equal to \(c_3\). [Honda's Poisson theorem](https://arxiv.org/pdf/1410.3296v5), Theorem 1.1, supplies a Lipschitz solution \(w\) on the compact Ricci limit. Then \(\varphi-w\) is bounded and harmonic off \(S\). The capacity-removability argument already proved in [metric-projective-limit.md](metric-projective-limit.md#bounded-holomorphic-functions-become-lipschitz) extends it weakly harmonically across \(S\), and the local harmonic gradient estimate makes the extension Lipschitz. This argument allows the whole singular set, not only an isolated point.

By Theorem 1, the punctured domain in (8) is exactly its analytic regular locus. The continuous extension of \(\varphi\) is plurisubharmonic on the normal space. Moreover, in a local embedding with coordinates \(z\), (1) implies

\[
dd^c\bigl(\varphi-\varepsilon|z|^2\bigr)\ge0
\]

on the regular part for some \(\varepsilon>0\). Normal-space psh extension preserves this inequality in the local-potential sense. Thus \(\varphi\) is continuous and strongly plurisubharmonic on the whole smaller chart.

Add ordinary smooth potential charts covering \(Y^{\rm reg}\), and choose a finite subcover of the compact space. Differences of any two extended local potentials are continuous and pluriharmonic on the regular part of their overlap. They are therefore pluriharmonic on the normal overlap. This is [Vâjâitu, *On embeddable 1-convex spaces*, Proposition 4 and Corollaries 1–2, printed p. 289](https://ir.library.osaka-u.ac.jp/repo/ouka/all/4263/1412ojm.pdf#page=4).

We have obtained a continuous strongly plurisubharmonic Kähler cocycle. The Richberg–Varouchas smoothing theorem replaces it with a smooth such cocycle, preserving the pluriharmonic overlap differences. The equivalence of these continuous and smooth definitions for complex spaces is stated in [Barlet, *How to use the cycle space in complex geometry*, §4, printed p. 30](https://library.slmath.org/books/Book37/files/barlet.pdf#page=6); relative smoothing on arbitrary complex spaces is [Smith, *Smoothing plurisubharmonic functions on complex spaces*, Theorem 3.1](https://doi.org/10.1007/BF01450730). One can implement it over the finite cover by smoothing one local potential at a time, extending each supported change by zero and adding it to every potential. The overlap differences are unchanged, and relative smoothing preserves the already smoothed region. The resulting smooth cocycle defines a Kähler metric on \(Y\). ∎

The hypothesis in (8) is explicitly **two-sided boundedness**. An upper bound alone, vanishing of a square-class, or small nonzero periods is not promoted to (8). The isolated-point one-sided result in the predecessor retains its original scope.

Combining Theorem 3 with [the holomorphic-selector theorem](metric-holomorphic-selector.md) gives an alternative sufficient package: actual normal compact analytic realization, bounded local metric potentials at its analytic singularities, and the original diameter bound. General existence of those local potentials is still an open step in this exploration.

## Why the global class C shortcut is insufficient

Canonical singularities, trivial canonical bundle and \(b_1=0\) do not alone force Kählerness, even after adding a Moishezon hypothesis. [Furushima–Oguiso, Theorem 1](https://archive.mpim-bonn.mpg.de/1963/1/preprint_1993_15.pdf) constructs a smooth simply connected Moishezon Calabi–Yau threefold with \(\operatorname{Pic}Y=\mathbf ZL\), \(L^3=0\), and an effective homologically trivial curve cycle. Such a cycle cannot occur in a compact Kähler manifold, by positivity and Stokes' theorem.

This is not a metric-limit counterexample. Theorem 1 would make any smooth actual realization in the present setting Kähler, so that example cannot satisfy the whole realization package. It only prevents replacing the remaining metric potential information by the listed birational and canonical labels.

The ordinary recent source [Guo–Song–Sturm, *Ricci entropy, RCD structures and Kähler spaces*, arXiv:2609.28986v1, Definition 1.1 and Theorem 1.1](https://arxiv.org/html/2609.28986v1) likewise starts from a compact Kähler space and currents with bounded local potentials. Its RCD conclusions do not reverse those hypotheses to produce (8) for our arbitrary analytic realization.

The proved advances are smooth-locus removal and the bounded-local-potential criterion. Neither the positive-current extension (3), the normal canonical structure, nor complete-bubble algebraization presently supplies bounded local potentials at all analytic singularities.
