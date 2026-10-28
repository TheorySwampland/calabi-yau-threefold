# Metric limit and primitive degree

Date: 2026-10-28. Status: conditional compactness deductions and a normalized Chern-energy estimate, awaiting independent review. No uniform bound for the primitive degree is obtained.

## Result

Let \(X\) be a member of the [problem class](../input/56-calabi-yau-threefold-deformation-finiteness.md) with Picard number one. Let \(H\) be the primitive positive numerical divisor class, put \(d=H^3\), and give \(X\) its Ricci-flat metric with

\[
[\omega]=d^{-1/3}c_1(H),\qquad
\int_X\omega^3=1,\qquad \operatorname{Vol}_g(X)=1/6.
\tag{1}
\]

The exploration gives three precise conclusions.

* If \(d_i\to\infty\), every compact four-cycle in any smooth Kähler limit region has zero limiting \(\omega^2\)-period. Consequently a bounded-diameter sequence of this kind cannot have a projective limit whose metric and algebraic singularities are confined to finitely many points and whose regular part has the stated smooth Kähler convergence.
* For every normalized diameter bound \(D\), there are constants \(0<a(D)\le b(D)<\infty\) such that every nonflat member satisfies

\[
a(D)\le \frac{c_2(X)H}{d^{1/3}}\le b(D).
\tag{2}
\]

  The lower bound has a proof using the topology and projectivity of the flat orbifold limit; it does not use the predecessor's contact-filling obstruction. The upper bound is a consequence of Jiang–Naber's curvature theorem.
* Clearing the normalization in (1) cannot put an unbounded-degree sequence into the bounded-diameter polarized compactness theorem. Every integral Ricci-flat rescaling has diameter at least a dimensional constant times \(d^{1/6}\).

The separate [metric lattice note](metric-lattice-selection.md) gives a complementary sufficient condition: a controlled smooth core carrying a nonzero four-homology class bounds \(d\). It applies to actual local fillings with vanishing \(H^2\), and identifies a canonical non-LCI smoothing where that vanishing fails.

## Relation to the predecessor

The integral-period mechanism is retained from [primitive energy escape](../../calabi-yau-threefold-deformation-finiteness/work/primitive-energy-escape.md) and [primitive collapse support](../../calabi-yau-threefold-deformation-finiteness/work/primitive-collapse-support.md), at the old unit's pinned input version. Those notes develop its consequences for bubbles and rule out several resolution geometries. The [diameter-escape note](../../calabi-yau-threefold-deformation-finiteness/work/primitive-diameter-escape.md) proves bounded degree at bounded normalized diameter and bounded \(c_2H\).

Here the period argument is applied to a macroscopic regular region. The projective isolated-limit consequence and the flat-orbifold projectivity proof supply a different route through the remaining compactness step. The energy estimate keeps the varying Chern pairing and records the only possible asymptotic scale at bounded diameter.

No cofactor estimate, semiampleness assertion for irrational classes, or singular transition is used.

## Four-period quantization

The exponential sequence and strictness identify \(\operatorname{Pic}(X)\) with \(H^2(X,\mathbf Z)\). Integral Poincaré duality therefore gives

\[
H_4(X,\mathbf Z)/\operatorname{torsion}
=\mathbf Z\operatorname{PD}(H).
\]

For every integral four-cycle \(Z\),

\[
[Z]=m\operatorname{PD}(H)+\operatorname{torsion},
\qquad
\int_Z\omega^2=m d^{1/3},\quad m\in\mathbf Z.
\tag{3}
\]

Thus a nonzero free four-homology class has a Kähler square period of absolute value at least \(d^{1/3}\). The cycle need not be holomorphic. Equivalently, the calibration \(\omega^2/2\) gives mass at least \(d^{1/3}/2\) to such a class.

**Lemma 1.** Suppose \(d_i\to\infty\). Let \((U,g_\infty,J_\infty)\) be a smooth Kähler manifold such that every compact subset has embeddings into \(X_i\) on which the metrics and complex structures converge smoothly. Then

\[
[\omega_\infty^2]=0\in H^4(U,\mathbf R),
\qquad c_2(U)=0\in H^4(U,\mathbf R).
\tag{4}
\]

**Proof.** Take any fixed integral four-cycle \(Z\) with compact support in \(U\). Its transported period is bounded and converges to \(\int_Z\omega_\infty^2\). By (3), it belongs to \(d_i^{1/3}\mathbf Z\). Hence it is zero for all sufficiently large \(i\). Its transported homology class is torsion, so its second-Chern pairing also vanishes. Smooth convergence of the complex structures identifies the complex tangent bundles over this compact set up to homotopy, and therefore identifies their Chern classes. Both limiting periods vanish. Integral homology spans real homology, proving (4). ∎

In particular \(U\) contains no compact positive-dimensional complex surface: its Kähler square period would be positive. No curvature-energy bound or bound on \(c_2H\) is required.

## Projective isolated limit

**Proposition 2.** A sequence as in Lemma 1 cannot converge to a compact normal projective threefold \(Y\) for which there is a finite subset \(\Sigma\) containing the algebraic singular locus, and smooth Kähler convergence holds on compact subsets of \(Y\setminus\Sigma\), with its given complex structure.

**Proof.** Choose a very ample line bundle on \(Y\). A general hyperplane section avoids every point of \(\Sigma\), and is smooth by Bertini on \(Y\setminus\Sigma\). It is a nonempty compact complex surface there. Its limiting Kähler square period is positive, contradicting Lemma 1. ∎

For a bounded-diameter collection, Ricci-flatness and the fixed total volume give noncollapsed Gromov–Hausdorff precompactness. Therefore, if every subsequential limit in such a collection has the properties of Proposition 2, the primitive degrees are bounded. This is a genuine sufficient compactness statement, not an assertion that arbitrary normalized limits possess those properties.

The finite singular set is essential to this proof: an ample divisor cannot avoid a positive-dimensional projective singular curve. Also, merely identifying algebraic singularities as isolated is insufficient if there are additional metric singularities on the smooth algebraic locus. The smooth Kähler convergence region is explicitly part of the hypothesis.

## Flat orbifold projectivity

The following observation makes the zero-energy limit more rigid than an arbitrary noncollapsed limit.

**Lemma 3.** Let a sequence of compact Kähler six-manifolds with \(b_2=1\) converge smoothly on the regular part of a compact flat Kähler orbifold \(Y\), and suppose the singular set of \(Y\) is finite. Then \(b_2(Y)=1\), and \(Y\) is projective.

**Proof.** Remove disjoint small open orbifold balls around the singular points and denote the compact smooth core by \(K\). Its boundary is a disjoint union of quotients \(S^5/G\) by finite groups acting freely on the sphere, hence has vanishing real \(H^1\) and \(H^2\). Smooth convergence embeds \(K\) into each sufficiently late manifold \(X_i\). If \(W_i\) is the closure of the complement, Mayer–Vietoris gives

\[
H^2(X_i,\mathbf R)\simeq H^2(K,\mathbf R)\oplus H^2(W_i,\mathbf R).
\tag{5}
\]

This argument allows \(W_i\) to have several components. Filling the same boundary by the contractible quotient balls of \(Y\) gives \(H^2(Y,\mathbf R)\simeq H^2(K,\mathbf R)\). Thus \(b_2(Y)\le1\). The flat orbifold Kähler class is nonzero, since its top self-intersection is positive, so \(b_2(Y)=1\).

A compact flat orbifold is the quotient of Euclidean space by a crystallographic group; its translation lattice has finite index. The Bieberbach statement in [Bettiol–Derdzinski–Piccione, §2.2](https://arxiv.org/pdf/1705.08431v1) applies to crystallographic groups with torsion as well. The parallel complex structure descends to the translation cover, so

\[
Y=T/G
\]

for a complex torus \(T\) and a finite group of holomorphic affine transformations. Rational cohomology of the finite quotient is the invariant part. Hence \(H^2(T,\mathbf Q)^G\) has dimension one, and the positive invariant Kähler class on \(T\) is a positive real multiple of a rational class. A positive integral multiple of that rational class is a polarization. Thus \(T\) is an abelian variety, and its finite quotient \(Y\) is projective. ∎

The lemma does not require an integral limiting metric class. Its rational ray is obtained from rank-one topology only after the flat orbifold and isolated-singularity hypotheses have been established.

## Normalized Chern-energy gap

Write

\[
E(X,g)=\int_X|\operatorname{Rm}_g|^2\,dV_g.
\]

For the convention in (1), the Ricci-flat Kähler Chern–Weil identity has a dimensional constant \(a_{\rm CW}>0\) with

\[
E(X,g)=a_{\rm CW}\frac{c_2(X)H}{d^{1/3}}.
\tag{6}
\]

**Proposition 4.** For every \(D<\infty\), there is \(\varepsilon(D)>0\) such that every nonflat member of (1) with \(\operatorname{diam}g\le D\) satisfies \(E(X,g)\ge\varepsilon(D)\).

**Proof.** Suppose a contrary sequence has \(E_i\to0\). Nonflatness and (6) imply \(c_2(X_i)H_i>0\), a positive integer. Hence \(d_i\to\infty\). The fixed volume and diameter bound give uniform noncollapse by Bishop–Gromov, and a compact noncollapsed Gromov–Hausdorff limit after a subsequence. Hölder gives \(\int|\operatorname{Rm}_{g_i}|\to0\).

By [Chen–Donaldson, Proposition 7](https://arxiv.org/pdf/1112.1594), an \(L^1\)-flat noncollapsed Einstein limit is a Euclidean orbifold. On its regular compact subsets the Einstein convergence is smooth. The parallel complex structures and normalized parallel holomorphic three-forms converge; their pullbacks to Euclidean charts are constant and invariant under the chart group. Thus the local groups lie in \(SU(3)\).

If a nontrivial chart element fixes a nonzero vector, its fixed space is a complex line. At a generic point of that line, the local model is \(\mathbf R^2\times(\mathbf R^4/G)\), where \(G\subset SU(2)\) is nontrivial and acts freely on \(S^3\). [Chen–Donaldson, Theorem 1](https://arxiv.org/pdf/1112.1594), with \(k=4\), gives a positive lower bound for \(L^2\) curvature on an approximating ball at any sufficiently small radius fixed before taking the sequence limit. This contradicts \(E_i\to0\).

All remaining singular points are isolated quotient points; compactness makes their number finite. Lemma 3 makes the flat limit projective. Proposition 2 then contradicts \(d_i\to\infty\). ∎

This proof uses the stated orbifold structure theorem, whose proof in Chen–Donaldson sketches its final codimension induction. It does not require a global smoothing of the limit, a crepant resolution, a contact filling, or a critical \(L^3\) curvature bound. Its new ingredient relative to the predecessor's diameter argument is the rank-one cohomology and projectivity of the flat limit.

## The opposite curvature bound

[Jiang–Naber, Theorem 1.6](https://arxiv.org/pdf/1605.05583v2), gives a local \(L^2\) curvature bound from a two-sided Ricci bound and a lower unit-ball volume bound. In the present normalization, it gives

\[
E(X,g)\le C(D)
\tag{7}
\]

for every diameter bound \(D\). One direct reduction is to rescale by \((D+1)^{-2}\): a unit ball then contains the entire manifold, and its volume is \(1/[6(D+1)^6]\). Ricci curvature is still zero. Apply the theorem and undo the rescaling; the \(L^2\) curvature integral scales by length squared in real dimension six.

Together, (6), Proposition 4 and (7) prove (2). Consequently any unbounded-degree sequence with bounded normalized diameter must satisfy

\[
c_2(X_i)H_i\longrightarrow\infty,
\qquad
d_i\asymp_D\bigl(c_2(X_i)H_i\bigr)^3.
\tag{8}
\]

This rules out growth with bounded Chern pairing and also growth with \(c_2H/d^{1/3}\to\infty\) at bounded diameter. It leaves the critical growth regime in (8). Since in rank one \(c_2(X)=(c_2H)\eta_4\) for the primitive free degree-four class \(\eta_4\), that regime entails increasing divisibility of \(c_2\) in the integral degree-four lattice. No bound for that divisibility is supplied here.

## Polarization scale

The global projective compactness theorem of [Liu–Székelyhidi, Theorem 1.1](https://arxiv.org/pdf/1804.08567v2) assumes that the metric Kähler form is the curvature form of an integral line bundle. Normalization (1) does not generally satisfy that hypothesis.

In rank one, every positive integral class is numerically \(kH\), \(k\ge1\). Its Ricci-flat metric is the homothety

\[
g_{kH}=k d^{1/3}g,
\qquad
\operatorname{diam}(g_{kH})
=\sqrt{k}\,d^{1/6}\operatorname{diam}(g).
\tag{9}
\]

Bishop volume comparison and \(\operatorname{Vol}_gX=1/6\) give a positive dimensional lower bound for \(\operatorname{diam}g\). Therefore every metric in (9) has diameter at least a dimensional constant times \(d^{1/6}\). Clearing the integral scale thus destroys the uniform diameter hypothesis as soon as \(d\to\infty\). A different tensor power cannot repair this.

The unpolarized [Liu–Székelyhidi tangent-cone theorem](https://arxiv.org/pdf/1903.04390v2), Theorem 1, gives normal affine algebraic tangent cones. That statement does not furnish the global projective compactification and finite singular set required in Proposition 2. No claim of an exhaustive current literature obstruction is intended: the specific cited theorem has these local quantifiers.

## Remaining geometric input

The useful next metric statement is a controlled macroscopic homology or algebraization theorem for the normalized, possibly nonintegral metric limit. Either of the following would exclude a bounded-diameter large-degree sequence:

* A compact complex surface contained in the smooth limit region, in particular the projective isolated-limit package of Proposition 2.
* A controlled smooth core carrying a nonzero four-homology class, as quantified in [metric lattice selection](metric-lattice-selection.md).

The latter follows for actual isolated ICIS Milnor fillings, but not for arbitrary isolated canonical smoothings: the companion note constructs a degree-six del Pezzo cone smoothing whose Milnor fiber has nonzero \(H^2\). Thus topology in a shrinking region can contain precisely the cohomology that prevents moving a four-cycle into the controlled core.

Even a bounded normalized diameter on one representative of every deformation class is not established. The results therefore restrict possible metric escape mechanisms and identify a concrete missing global property; they do not prove unrestricted deformation finiteness.
