# Selecting a metric within one deformation class

Date: 2026-10-28. Status: new classwise minimization deduction and primary-source boundary; awaiting independent review. No diameter bound uniform across all deformation classes is proved. Earlier metric notes remain frozen.

## Result

For each exact rank-one deformation class, the infimum of the normalized Ricci-flat diameter is attained in its Gromov–Hausdorff closure by a normal projective Calabi–Yau variety with canonical singularities. A single polarized algebraic degeneration, with smooth fibers in that exact class, approaches this minimizer. Thus the classwise optimization can be performed in a finite-distance algebraic completion. Smooth attainment is not asserted.

A bound on the primitive degree gives finitely many exact classes and hence a bound on one selected representative from each. The missing uniformity is the passage across unbounded primitive degrees. Neither finite Weil–Petersson volume, finite-distance degeneration, nor the entropy diameter theorem supplies that passage in the sources checked here.

There is a genuine same-class diameter escape already among smooth quintics. It does not obstruct selecting another member of that class. By contrast, escape of the normalized Chern pairing is invariant throughout a class and would obstruct every possible selection.

## Exact class and normalization

Use the [problem's exact smooth-projective deformation relation](../input/56-calabi-yau-threefold-deformation-finiteness.md). Let \(\mathfrak c\) be one equivalence class whose members have \(b_2=1\). For \(X\in\mathfrak c\), let \(H_X\) denote the primitive positive generator of \(H^2(X,\mathbf Z)/\mathrm{torsion}\), represented by an ample line bundle. Set

\[
d(\mathfrak c)=H_X^3,\qquad c(\mathfrak c)=c_2(X)H_X,
\qquad [\omega_X]=d(\mathfrak c)^{-1/3}H_X,
\qquad \int_X\omega_X^3=1.
\tag{1}
\]

The Riemannian volume is \(1/6\). Define

\[
\Delta(\mathfrak c)
=\inf_{X\in\mathfrak c}\operatorname{diam}(X,\omega_X).
\tag{2}
\]

Both integers in (1) are invariant under the stated relation. In a smooth projective family, parallel transport preserves the integral cohomology ring and the Chern classes of the relative tangent bundle. A relative ample class fixes the positive sign of the free rank-one generator. This remains true along a chain whose relative ample bundles differ. Tensoring a primitive line bundle by torsion does not change its real class or its Ricci-flat metric.

The target is

\[
\sup_{\mathfrak c}\Delta(\mathfrak c)<\infty.
\tag{3}
\]

It is equivalent to the existence of a finite uniform diameter bound on actual smooth representatives: an additive error, say \(1\), accommodates an infimum which is not smoothly attained. It is much weaker than a bound on every metric in every class. Bishop comparison gives a positive dimensional lower bound for (2), and any one smooth representative gives a finite upper bound depending on \(\mathfrak c\).

## A minimizing canonical limit

**Proposition 1.** For every \(\mathfrak c\), there exist a normal projective threefold \(Y\) with canonical singularities and \(K_Y\simeq\mathcal O_Y\), an ample line bundle \(A\) on \(Y\), and an integer \(m>0\), such that the singular Ricci-flat metric in

\[
\alpha_Y=\frac{c_1(A)}{m\,d(\mathfrak c)^{1/3}},
\qquad A^3=m^3d(\mathfrak c),
\tag{4}
\]

has compact metric completion \(Y\) of diameter exactly \(\Delta(\mathfrak c)\). Moreover, \((Y,A)\) is the central fiber of a polarized algebraic degeneration whose smooth nearby fibers lie in \(\mathfrak c\), and their normalized Ricci-flat diameters tend to \(\Delta(\mathfrak c)\). The central point is at finite Weil–Petersson distance along this degeneration.

**Proof.** Choose \(X_j\in\mathfrak c\) with

\[
\operatorname{diam}(X_j,\omega_j)\longrightarrow\Delta(\mathfrak c).
\tag{5}
\]

These diameters are bounded. Ricci-flatness, fixed volume, and Bishop–Gromov give uniform noncollapse, so a subsequence converges to a compact metric space \(Y\). Diameter is continuous for compact GH convergence:

\[
|\operatorname{diam}M-\operatorname{diam}N|
\le2d_{\mathrm{GH}}(M,N).
\tag{6}
\]

Write \(d=d(\mathfrak c)\). Unlike a sequence crossing classes with unbounded \(d\), this sequence permits the **one fixed rescaling**

\[
\widehat\omega_j=d^{1/3}\omega_j\in c_1(H_j).
\tag{7}
\]

Its volume is \(d/6\), and its diameter is at most a fixed constant times \(d^{1/6}\). The polarized compactness theorem therefore applies. [Donaldson–Sun, Theorem 1.2 and §4.4](https://arxiv.org/pdf/1206.2609) provide a fixed projective embedding by \(H_j^m\), an algebraic limit homeomorphic to the metric limit, and log-terminal singularities. The parallel holomorphic volume forms converge to a nowhere-zero form on the regular locus. Its reflexive extension trivializes the dualizing sheaf; hence the limit is Gorenstein and canonical. The limiting metric is the singular Ricci-flat metric in the rational class induced by \(\mathcal O(1)/m\). Rescaling back gives (4) and (6) gives the diameter assertion.

For precision, the fixed Hilbert polynomial is

\[
P_{\mathfrak c}(k)=\frac d6k^3+\frac{c(\mathfrak c)}{12}k.
\tag{8}
\]

The embeddings converge in the Hilbert scheme with polynomial \(P_{\mathfrak c}(mk)\). This Hilbert-scheme formulation and the canonical-bundle argument are recorded explicitly in [Zhang, Theorem 2.1, pp. 9–10](https://arxiv.org/pdf/1410.2979v3). Zhang defines his moduli objects to be simply connected; here the compactness input is Donaldson–Sun's theorem, which has no such assumption, and the displayed volume-form argument only uses \(K_{X_j}\simeq\mathcal O_{X_j}\).

Stratify the relevant smooth-fiber locus of that finite-type Hilbert scheme into finitely many connected smooth algebraic strata. Pass to a subsequence lying in one stratum \(S\). Its fibers are in \(\mathfrak c\), because the universal family restricted to \(S\) is a smooth projective family. The limit point lies in \(\overline S\). Algebraic curve selection gives a curve through it with general point in \(S\); normalize the curve and delete its other bad points. This produces the required algebraic degeneration. If the minimum already occurs at a smooth point, the constant degeneration suffices.

All fibers near the selected central point are Gorenstein with trivial canonical bundle, so the relative dualizing line bundle is trivial after restricting to a disk: its fiberwise one-dimensional section space and evaluation map give this by cohomology and base change. Convergence to the singular Ricci-flat central metric follows from the canonical-degeneration theorem, as formulated in [Rong–Zhang, Theorem 1.1](https://arxiv.org/pdf/1206.3636v2). Finally, [Wang, Proposition 2.3](https://archive.intlpress.com/site/pub/files/_fulltext/journals/mrl/1997/0004/0001/MRL-1997-0004-0001-a014.pdf), places such a canonical smoothing at finite Weil–Petersson distance. ∎

This proves attainment in the closure of **one chosen exact class**. It does not identify distinct smoothing components through \(Y\), and does not declare the singular central fiber deformation equivalent to its smooth fibers under the problem's relation.

The proof also displays its lack of global uniformity: the polarization volume in (7), the projective embedding, and its Hilbert polynomial all depend on \(\mathfrak c\). Normalizing the volume does not make the primitive metric class integral when \(d\) varies.

## Selection below a degree bound

**Proposition 2.** For every \(d_0<\infty\), there are only finitely many exact rank-one classes with \(d(\mathfrak c)\le d_0\). Consequently there is a number \(D(d_0)<\infty\) and an actual smooth representative of diameter at most \(D(d_0)\) in every such class.

**Proof.** Apply [Birkar, *Geometry of polarised varieties*, Corollary 1.6](https://www.numdam.org/item/10.1007/s10240-022-00136-w.pdf) with dimension three, boundary zero, and \(N=H_X\). It bounds the underlying varieties whenever \(N\) is nef and big integral with \(N^3\le d_0\); our ample Cartier situation is a special case.

A finite-type projective parameter family can be stratified into finitely many connected smooth bases on which the relevant fibers form smooth projective families of strict Calabi–Yau threefolds. This gives finitely many exact classes. Choose one smooth member from each class and take the maximum of their finitely many normalized diameters. ∎

Thus a failure of (3) would give a sequence of different classes with

\[
\Delta(\mathfrak c_j)\to\infty,
\qquad d(\mathfrak c_j)\to\infty
\tag{9}
\]

after passing to a subsequence. The second assertion follows from finiteness below each degree threshold, not from a pointwise diameter estimate. The proposition supplies no upper bound on \(D(d_0)\) independent of \(d_0\).

## A fixed class can still escape

Consider the Dwork quintics

\[
X_\lambda=
\left\{\lambda\sum_{j=0}^{4}x_j^5-5x_0x_1x_2x_3x_4=0\right\}
\subset\mathbf P^4,
\qquad 0<|\lambda|\ll1.
\tag{10}
\]

Their smooth members and the Fermat fiber at \(\lambda=\infty\) belong to one smooth projective family over \(\mathbf P^1\setminus(\{0\}\cup\mu_5)\). Integral Lefschetz and the hypersurface Chern formula give

\[
b_2=1,\qquad H^3=5,\qquad c_2(X)=10H^2,
\qquad c_2H=50.
\tag{11}
\]

[Katz, *Another look at the Dwork family*, Lemma 8.8 and Remark 8.9](https://web.math.princeton.edu/~nmk/dworkfam63.pdf), gives a single size-four unipotent block on the invariant middle-cohomology subsystem at this boundary. Here Katz's parameter is \(\lambda^{-1}\). Hence the degeneration has maximal essential-skeleton dimension three.

[Li–Tosatti, Theorem 1.1](https://arxiv.org/pdf/2006.13068v2), bounds above and below the diameter in class \(H/|\log|\lambda||\). Homothety therefore gives constants depending on this one family such that

\[
\operatorname{diam}\bigl(X_\lambda,\operatorname{RF}(5^{-1/3}H)\bigr)
\asymp 5^{-1/6}\sqrt{|\log|\lambda||}
\longrightarrow\infty.
\tag{12}
\]

In particular, fixed degree, fixed Chern pairing, and one exact deformation class do not bound all normalized diameters. Nevertheless,

\[
\Delta(\mathfrak c_{\mathrm{quintic}})
\le\operatorname{diam}\bigl(X_{\mathrm{Fermat}},\omega_{\mathrm{Fermat}}\bigr)
<\infty.
\tag{13}
\]

This is a counterexample to a bound on every representative. It is not a counterexample to classwise selection.

## The Chern obstruction survives selection

Let

\[
R(\mathfrak c)=\frac{c(\mathfrak c)}{d(\mathfrak c)^{1/3}}.
\tag{14}
\]

For nonflat classes, the frozen [normalized Chern-energy estimate](metric-selector.md#normalized-chern-energy-gap) gives positive finite \(a(D),b(D)\) whenever a representative has diameter at most \(D\). If \(\Delta(\mathfrak c)\le D\), choose a smooth representative of diameter less than \(D+1\), obtaining

\[
a(D+1)\le R(\mathfrak c)\le b(D+1).
\tag{15}
\]

Therefore an actual sequence of nonflat exact classes with \(R(\mathfrak c_j)\to0\) or \(R(\mathfrak c_j)\to\infty\) would force \(\Delta(\mathfrak c_j)\to\infty\). The proof is a contradiction with (15) on any bounded subsequence of \(\Delta\). This obstruction is stronger than (12), because changing complex structure within the class cannot change (14).

No such unbounded-class sequence is constructed here. Nor is the converse of (15) proved: keeping \(R\) in a compact positive interval does not yet produce a bounded-diameter member.

## Primary theorem boundary

| Input | What it controls | Missing selection input |
| --- | --- | --- |
| [Tosatti, Theorems 1.1–1.2](https://arxiv.org/pdf/1311.4845v3), with the diameter converse supplied by Takayama as noted after Theorem 1.2 | Finite Weil–Petersson distance, canonical central models, and bounded diameter along a supplied polarized one-parameter degeneration. | The bound is attached to that family. It does not select families or give one bound across varying classes and degrees. |
| [Zhang, Theorem 1.1](https://arxiv.org/pdf/1410.2979v3) | A GH completion for a fixed polarized Hilbert polynomial, exhausted by quasi-projective pieces. | This is a partial completion with diameter bounds indexing its construction, not compactness of the entire unit-volume moduli across all Hilbert polynomials. |
| [Lu–Sun, Theorems 1.3 and 5.2](https://arxiv.org/pdf/math/0510020) | Finite Weil–Petersson and Hodge volume on a fixed connected polarized moduli space and its subvarieties. | A finite total volume of the parameter space is not an estimate for the Ricci-flat diameter of a fiber, and no uniform selector over all components is asserted. |
| [Monnee, Theorem 3.1, submitted 2026-09-30](https://arxiv.org/pdf/2610.00470v1) | For a fixed polarized variation of Hodge structure, nonzero \(Na_0\) forces infinite Weil–Petersson length for every trajectory approaching the boundary point, including higher-codimension approaches. | This classifies boundary path length. It supplies no bound for the minimum fiber diameter as the variation and its numerical data change. |
| [Guo–Phong–Song–Sturm, Theorem 1.1](https://arxiv.org/pdf/2405.18280v1) | Diameter bounds from class/intersection and entropy bounds on a compact normal Kähler space with a chosen background resolution metric. | The theorem explicitly has \(C=C(X,\theta_Y,n,p,A,K)\). Uniform normalized volume or an entropy number does not remove the dependence on the underlying space and background geometry. |

In the last row, choosing the unknown Ricci-flat metric itself as the background would make the normalized volume ratio constant, but would also put that unknown geometry into the constant \(C\). It is not a selector proof.

## Remaining selection problem

The minimization proposition reduces each individual class to a canonical polarized center at finite Weil–Petersson distance. A useful next theorem would control the normalized diameter of at least one such center uniformly as its polarization degree varies, or construct controlled background geometry and entropy for one smooth representative in every class. The checked compactness and moduli results do not supply either statement.

The currently rigorous alternatives are therefore classwise, bounded-degree, or conditional on the invariant obstruction (14). They do not settle (3) or unrestricted deformation finiteness.
