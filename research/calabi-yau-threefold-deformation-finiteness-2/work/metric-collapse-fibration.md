# Collapse and the rank-one fibration obstruction

Date: 2026-10-28. Status: primary-theorem extraction and new quantifier and fibration deductions; awaiting independent review. No diameter selector across deformation classes or bound for primitive degree is obtained.

## Result

Actual collapse does not force a nonbig nef divisor or a holomorphic fibration on a smooth Picard-rank-one Calabi–Yau threefold. Smooth quintics near a large complex structure limit provide a concrete obstruction to that inference: their primitive degree stays equal to five, their volume-normalized Ricci-flat diameters tend to infinity, and special Lagrangian three-torus fibrations exist on regions whose volume fraction tends to one. Every nonzero nef numerical divisor class on each of these fibers is nevertheless ample.

The distinction is between a real special Lagrangian fibration produced by complex-structure degeneration and a holomorphic fibration used as input in Kähler-class collapse. The latter requires a nonzero nef class of zero cube and cannot occur on the rank-one smooth threefold. Changing to another smooth projective Calabi–Yau minimal model does not supply such a fibration either: a rank-one smooth model has no flop.

The recent generic-region SYZ results inspected here apply to a given relatively polarized meromorphic degeneration. They do not associate an essential skeleton or a uniformly controlled degeneration family to an arbitrary sequence of threefolds with unbounded primitive degree. Indeed, one fixed relatively polarized flat family would already bound those degrees.

## Rank-one geometry

Let \(X\) be a smooth strict projective Calabi–Yau threefold with \(\rho(X)=1\), let \(H\) be its primitive ample numerical class, and write \(d=H^3\). Strictness gives \(H^2(X;\mathbf R)=\mathbf R H\). Its nef cone is

\[
\operatorname{Nef}(X)=\mathbf R_{\ge0}H.
\tag{1}
\]

Every nonzero nef real class is \(aH\), \(a>0\), and has cube \(a^3d>0\). Every positive integral numerical class is \(kH\), \(k\ge1\). Consequently a new positive integral selector on the same rank-one variety cannot have degree smaller than \(d\).

**Proposition 1.** Such an \(X\) has no surjective holomorphic map with connected positive-dimensional fibers onto a positive-dimensional compact Kähler base. In particular it has no nontrivial projective algebraic fibration.

**Proof.** If \(f:X\to B\) is such a map, pull back a Kähler class \(\beta\) from \(B\). The class \(f^*\beta\) is nonzero: its intersection with \(H^2\) is positive, as is seen on a curve in \(X\) whose image is a curve. But \((f^*\beta)^3=0\), since \(\dim B<3\). This contradicts (1). For a projective base one may take \(\beta=c_1(A)\) with \(A\) ample. ∎

There is also no variation of the normalized Ricci-flat metric obtained by moving only its Kähler class on this fixed complex manifold. If \(\omega_H\) denotes the Ricci-flat form in \(H\), uniqueness gives \(\omega_{aH}=a\omega_H\). Hence

\[
\frac{\omega_{aH}}{((aH)^3)^{1/3}}
=\frac{\omega_H}{d^{1/3}}
\quad\text{for every }a>0.
\tag{2}
\]

Thus a rank-one volume-normalized diameter escape must involve changing complex structure or changing the underlying deformation class. Approaching the origin of the one-dimensional Kähler cone adds no freedom after volume normalization.

The same obstruction survives a change of smooth projective minimal model. [Kawamata, *Flops connect minimal models*, Theorem 1](https://arxiv.org/pdf/0704.1013) connects birational projective \(\mathbf Q\)-factorial terminal minimal models by flops. A first flop from \(X\) would require a projective small contraction and a nonzero nef supporting class that is not ample. Equation (1) excludes it. Therefore every smooth projective Calabi–Yau minimal model birational to \(X\) is isomorphic to \(X\).

A pencil on \(X\) still gives a rational map, and blowing up its base locus gives a morphism. Such a construction does not contradict Proposition 1: the extracted model has extra divisor classes, and the pencil's class on \(X\) can remain big. To obtain a degree bound from that model would require an additional quantitative descent statement. A rational map by itself supplies no nonbig nef class on \(X\).

## What the collapse theorem assumes

The setup of [Hein–Tosatti, *Smooth asymptotics for collapsing Calabi–Yau metrics*, arXiv:2102.03978v4, §1.1](https://arxiv.org/pdf/2102.03978v4) starts with a compact Calabi–Yau manifold and a surjective holomorphic map \(f:X\to B\) with connected fibers to a lower-dimensional compact Kähler analytic space. Its Ricci-flat classes are

\[
f^*[\omega_B]+e^{-s}[\omega_X].
\tag{3}
\]

The paper proves smooth collapsing asymptotics away from singular fibers. The fibration and its nonzero limiting nef class are hypotheses. This is not a theorem extracting either one from arbitrary Ricci-flat diameter escape. Proposition 1 shows that this setup is unavailable on the rank-one threefold under study.

The opposite direction, from a real collapsed metric limit to a rational nef divisor, needs information absent from ordinary GH convergence. A real special Lagrangian three-torus is three-dimensional and is not a complex submanifold. Its homology class lies in degree three. The integral affine lattice associated with such a fibration records the torus's first homology local system; it does not itself produce a global divisor class in \(H^2(X;\mathbf Z)\).

## Diameter in a given meromorphic degeneration

[Li–Tosatti, *Diameter bounds for degenerating Calabi–Yau metrics*, arXiv:2006.13068v2, Theorem 1.1](https://arxiv.org/pdf/2006.13068v2), assumes a projective holomorphic submersion \(\mathcal X\to\Delta^*\), trivial relative canonical bundle, a relative ample line bundle \(L\), and a meromorphic extension across zero by a proper flat normal model. If the essential skeleton has positive dimension, the Ricci-flat metric in \(c_1(L)/s\), where \(s=|\log|t||\), has diameter bounded above and below by positive constants depending on the given family. Maximal degeneration is not required. When the skeleton has dimension zero, their introduction records the different bounded-diameter behavior in the unscaled polarization class.

The normalization in that theorem matters. Let \(\omega_{L,t}\) be the Ricci-flat form in \(c_1(L_t)\), and put

\[
v=L_t^3,
\qquad \omega_t^{\mathrm{col}}=s^{-1}\omega_{L,t},
\qquad \bar\omega_t=v^{-1/3}\omega_{L,t}.
\tag{4}
\]

Here \(v\) is independent of \(t\), and \(\int_{X_t}\bar\omega_t^3=1\). If the fibers have Picard rank one, write \(L_t=kH_t\). Both \(k\) and \(d=H_t^3\) are constant along the smooth family, and \(v=k^3d\). Therefore \(\bar\omega_t=d^{-1/3}\omega_{H,t}\), exactly the primitive normalization used in this unit, independent of the chosen positive multiple \(L\).

Scaling lengths in (4) gives

\[
\operatorname{diam}(X_t,\bar\omega_t)
=v^{-1/6}s^{1/2}\operatorname{diam}(X_t,\omega_t^{\mathrm{col}}).
\tag{5}
\]

Thus, for every given family with positive-dimensional essential skeleton,

\[
c\,v^{-1/6}\sqrt{s}
\le\operatorname{diam}(X_t,\bar\omega_t)
\le C\,v^{-1/6}\sqrt{s}.
\tag{6}
\]

These are family-dependent constants, not constants uniform over all rank-one Calabi–Yau threefolds. If \(D_t\) denotes this diameter and the metric is rescaled to diameter one, its Riemannian volume is

\[
\operatorname{Vol}(X_t,D_t^{-2}\bar g_t)
=\frac{1}{6D_t^6}\asymp s^{-3}
\tag{7}
\]

for this fixed family. This is genuine volume collapse in the diameter-one normalization, although the original \(\bar g_t\) has fixed positive volume.

The essential skeleton used by the source is built from a relatively minimal dlt model of the given degeneration after finite base change; its dimension is between zero and three. The theorem controls diameter, rather than identifying every collapsed GH limit with that skeleton.

## An actual rank-one obstruction

Consider the smooth quintics, for large real \(s\),

\[
X_s=\left\{Z_0Z_1Z_2Z_3Z_4
+e^{-s}\sum_{j=0}^4Z_j^5=0\right\}\subset\mathbf P^4.
\tag{8}
\]

This is the three-dimensional Fermat family approaching its large complex structure limit. Lefschetz gives \(H^2(X_s;\mathbf Z)=\mathbf ZH_s\), with \(H_s=\mathcal O_{X_s}(1)\), and \(H_s^3=5\). All smooth quintics lie in one deformation class. Equation (6), applied to this fixed family, gives

\[
\operatorname{diam}(X_s,5^{-1/3}\omega_{H,s})\asymp\sqrt{s}
\longrightarrow\infty.
\tag{9}
\]

[Li, *Strominger–Yau–Zaslow conjecture for Calabi–Yau hypersurfaces in the Fermat family*, Acta Math. 229 (2022), Theorem 1.1](https://archive.intlpress.com/site/pub/files/_fulltext/journals/acta/2022/0229/0001/ACTA-2022-0229-0001-a001.pdf) constructs, along a subsequence, special Lagrangian \(T^3\)-fibrations on open subsets of these fibers whose volume fractions tend to one. Constant homothety from its metric normalization to (9) preserves the Lagrangian and special conditions. Proposition 1 still excludes every nontrivial projective holomorphic fibration on these fibers.

Consequently the following implications are false, with actual smooth compact Ricci-flat counterexamples:

* Normalized diameter escape implies primitive-degree escape.
* Primitive degree \(d\) bounds the normalized diameter of every complex structure by a function of \(d\).
* Ricci-flat collapse, even accompanied by generic-region metric SYZ, produces a nonzero rational nef class of zero cube on the same smooth threefold.
* Replacing that threefold by a birational smooth projective Calabi–Yau minimal model supplies such a class.

This does **not** disprove a bound on the least normalized diameter attainable within each deformation class. The entire sequence (8) lies in one class, and one fixed smooth quintic in that class has finite diameter. It also does not rule out a degree bound from a chosen bounded-diameter representative. It only prevents using arbitrary degenerating representatives as evidence against, or as a proof of, a per-class selection statement.

In the rank-one family, the monodromy on the free \(H^2\) lattice fixes its positive ample generator. The large-complex-structure monodromy is instead detected on \(H^3\). After identifying \(H^2\) along the family, the classes in (4) used for collapse simply tend to zero. No nonzero isotropic nef boundary ray appears in that lattice.

## The 2026 generic-region SYZ theorem

The recent result is stronger than the older Fermat example, but its quantifiers remain familywise. [Li, *Valuative independence and metric SYZ conjecture*, arXiv:2605.00516v1, Theorems 1.4 and 1.8](https://arxiv.org/pdf/2605.00516v1), treats a polarized meromorphic **maximal** degeneration. Valuatively independent section bases imply the required weak comparison property. The resulting conclusion, stated as Conjecture 1.1 and obtained through these theorems, is: for every \(\delta>0\), sufficiently small fibers admit a special Lagrangian torus fibration on an open subset with normalized measure at least \(1-\delta\). This does not assert a holomorphic fibration, a global extension over the bad region, or a global GH identification with the essential skeleton.

[Blum–Liu, *Valuative independence for Calabi–Yau varieties*, arXiv:2604.27890v1, Theorem 1.1](https://arxiv.org/pdf/2604.27890v1), provides the section bases for projective log canonical Calabi–Yau pairs over the fraction field of a suitable DVR. For \(\mathbf C[[t]]\), the statement applies to sufficiently divisible powers of the given ample line bundle. Combining the two preprint theorems, after replacing \(L\) by a suitable positive multiple, provides the generic-region conclusion for a given polarized maximal meromorphic degeneration. No bound uniform over all such pairs for the divisibility or the dimensions of these section spaces is asserted.

Replacing \(L\) by a multiple causes no issue for special Lagrangian existence, since it only homothetically rescales the Ricci-flat metric. It also produces no smaller integral class. In rank one, all sections used belong to powers of a positive multiple of \(H\). Their divisors remain on that same ample ray; ratios of sections may define rational maps with base locus, as discussed above.

The size of this algebraic input retains the unknown degree. For a strict Calabi–Yau threefold and \(q>0\), Kodaira vanishing and Riemann–Roch give

\[
h^0(X,qH)=\frac{q^3d}{6}+\frac{q\,c_2(X)H}{12}.
\tag{10}
\]

Existence of a well-adapted basis of that whole vector space is compatible with its dimension growing with \(d\). To convert the basis theorem into a degree estimate would require additional uniform size or polarization data. Such a bound is not part of the stated valuative-independence result.

## Why one family cannot be extracted for free

**Proposition 2.** A sequence of rank-one smooth projective threefolds with \(d_i\to\infty\) cannot occur as fibers of one connected proper flat relatively polarized family with a fixed relative ample line bundle.

**Proof.** Flatness fixes the Hilbert polynomial and hence the top intersection number \(v=L_i^3\). On every rank-one fiber, \(L_i=k_iH_i\) modulo torsion for a positive integer \(k_i\). Therefore

\[
v=k_i^3d_i\ge d_i,
\]

a contradiction. The argument does not need constancy of \(k_i\). ∎

Thus a common polarized family or one bounded Hilbert-scheme realization would already provide the missing degree bound. The meromorphic-family hypothesis in the diameter and SYZ theorems cannot be obtained from an arbitrary hypothetical large-degree sequence merely by taking a GH subsequence.

One may instead associate a different degeneration family to each threefold. Even existence of such families with maximal degeneration is an additional requirement. Supplying them would still leave the family-dependent diameter constants, the depth at which the generic-region estimates hold, the geometry of the exceptional region, and the integral polarization data uncontrolled. The essential skeleton is associated with the supplied variety over a valued field and its degeneration; it is not furnished by the abstract compact length space obtained from general diameter-normalized Ricci-flat compactness.

## Remaining route

For arbitrary normalized diameter escape, the inspected results do not give a nonzero rational nef class on the original rank-one fiber; the actual quintic example shows that such an implication is false. The useful surviving role of collapse theory is to describe chosen representatives near a specified boundary degeneration. Turning that description into a bound across deformation classes would need a uniform selection or transport mechanism that is absent from the current theorems.

The [bounded-diameter extraction route](metric-global-extraction.md) remains a separate conditional route. This note neither supplies a universal diameter selector nor contradicts one. It isolates why a real SYZ fibration, an essential skeleton of a given family, and a holomorphic fibration from a nef divisor cannot be interchanged in that route.
