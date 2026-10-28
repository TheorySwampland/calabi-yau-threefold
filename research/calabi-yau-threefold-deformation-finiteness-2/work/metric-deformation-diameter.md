# Deformation class and normalized diameter

Date: 2026-10-28. Status: new classwise obstruction and compact optimization reduction, with exact quantifiers; awaiting independent review. No universal diameter selector or algebraic consequence of arbitrary collapse is proved. Frozen metric notes are unchanged.

## Result

Varying complex structure within one exact deformation class cannot change the normalized second-Chern ratio

\[
R(\mathcal C)=\frac{c_2(X)H}{(H^3)^{1/3}}.
\tag{1}
\]

The retained fixed-diameter curvature theorem therefore gives a genuine obstruction to selecting a bounded-diameter representative: **if an actual sequence of nonflat classes has \(R\to0\) or \(R\to\infty\), every choice of normalized Ricci-flat representative has diameter tending to infinity.** No such unbounded sequence of Calabi–Yau classes is constructed here. In particular this implication does not assert that a universal diameter selector is false.

For each one class, diameter minimization is compact after passage to its polarized GH closure, and the infimum is achieved by a normal projective metric limit. The minimizer need not be a smooth member of the class. The compactness constants depend on the primitive degree and do not give uniform optimization across classes.

There is also a precise obstruction to the proposed algebraic fallback. Picard rank one forbids a nonzero nef class of cube zero, hence forbids a nontrivial holomorphic fibration on every smooth member of the exact class. Known large-complex-structure diameter escape and special Lagrangian fibrations occur despite this obstruction. They cannot be reinterpreted as a nonbig rational nef selector on the same threefold.

The two source investigations are [diameter selection](metric-diameter-selection.md) and [collapse and fibration](metric-collapse-fibration.md). Their hypotheses keep a given degeneration separate from an arbitrary sequence of different deformation classes.

## The classwise quantity

Let \(\mathcal C\) be one exact deformation class in the [problem's sense](../input/56-calabi-yau-threefold-deformation-finiteness.md), with \(b_2=1\). On each member let \(H\) be the primitive positive numerical divisor class and set

\[
d(\mathcal C)=H^3,
\qquad c(\mathcal C)=c_2(X)H.
\]

Both integers are constant in \(\mathcal C\). Indeed, a smooth projective family transports the integral cohomology ring and tangent-bundle Chern classes. Its relative ample class selects the positive primitive generator of the rank-one free second-cohomology lattice. The assertion persists through the finite chains allowed in the exact equivalence relation. Torsion does not affect these pairings.

Give each member its unique Ricci-flat metric with

\[
[\omega_X]=d(\mathcal C)^{-1/3}H,
\qquad \int_X\omega_X^3=1.
\tag{2}
\]

There is no further Kähler-ray choice in rank one. Define

\[
\Delta(\mathcal C)
=\inf_{X\in\mathcal C}\operatorname{diam}(X,\omega_X).
\tag{3}
\]

Every \(\Delta(\mathcal C)\) is finite, by choosing any member, and is bounded below by a positive dimensional constant, by volume comparison. These individual facts supply no bound for \(\sup_{\mathcal C}\Delta(\mathcal C)\).

An actual bounded-diameter choice for every class exists exactly when

\[
\sup_{\mathcal C}\Delta(\mathcal C)<\infty.
\tag{4}
\]

For the forward implication take the infimum. Conversely, if the supremum is at most \(D_0\), choose in each class any member of diameter less than \(\Delta(\mathcal C)+1\). The selected metrics have diameter at most \(D_0+1\), and their fixed volume and Ricci-flatness give uniform noncollapse. Thus an attained smooth minimum is unnecessary for the intended compactness route.

## An invariant obstruction to selection

The frozen [normalized Chern-energy result](metric-selector.md#normalized-chern-energy-gap) states that for every \(D<\infty\), there are constants

\[
0<a(D)\le b(D)<\infty
\]

such that every nonflat normalized rank-one member with diameter at most \(D\) satisfies

\[
a(D)\le R(\mathcal C)\le b(D).
\tag{5}
\]

Its upper bound uses Jiang–Naber's curvature estimate and its lower bound uses the retained flat-limit argument. Those proofs are not repeated or altered here.

**Proposition 1.** For a nonflat exact class, (5) holds for every \(D>\Delta(\mathcal C)\). If an actual sequence of such classes satisfies \(R(\mathcal C_i)\to0\) or \(R(\mathcal C_i)\to\infty\), then

\[
\Delta(\mathcal C_i)\longrightarrow\infty.
\tag{6}
\]

Consequently every sequence of representatives \(X_i\in\mathcal C_i\) has normalized diameter tending to infinity.

**Proof.** For \(D>\Delta(\mathcal C)\), definition of the infimum supplies a smooth representative of diameter less than \(D\), so (5) applies to the class invariant. Now fix \(D\). If \(R_i\to0\), eventually \(R_i<a(D+1)\); if \(R_i\to\infty\), eventually \(R_i>b(D+1)\). Either inequality excludes every representative of diameter at most \(D+1\), and hence \(\Delta(\mathcal C_i)\ge D+1\). This proves (6). ∎

In particular (4), restricted to nonflat classes, would imply a universal pair of positive finite bounds for (1). This is a necessary condition, not a converse. No universal two-sided bound for (1), and no actual sequence violating one, is established here.

If \(d_i\to\infty\), a bounded-diameter selection can therefore occur only in the regime

\[
c_i\asymp d_i^{1/3}.
\tag{7}
\]

A hypothetical sequence with \(c_i=o(d_i^{1/3})\), including bounded positive \(c_i\), escapes in diameter for every complex representative. The same is true if \(c_i/d_i^{1/3}\to\infty\). These are conditional restrictions on possible sequences, not constructions of them. Flat classes have \(R=0\) and lie outside the nonflat lower bound used in Proposition 1.

## A projective boundary minimizer for one class

**Proposition 2.** For a fixed rank-one class \(\mathcal C\), the number \(\Delta(\mathcal C)\) is attained by a compact GH limit whose underlying space is a normal projective variety and whose metric is Ricci-flat on its metric regular part.

**Proof.** Choose \(X_j\in\mathcal C\) with normalized diameters tending to \(\Delta(\mathcal C)\). Discard finitely many terms so that all diameters are at most \(\Delta(\mathcal C)+1\). The primitive degree \(d=d(\mathcal C)\) is fixed. Rescale the metrics by the single factor \(d^{1/3}\), so their Kähler classes are the integral primitive classes \(H_j\). Their volumes equal \(d/6\) and their diameters are uniformly at most

\[
d^{1/6}\bigl(\Delta(\mathcal C)+1\bigr).
\tag{8}
\]

The polarized compactness theorem of [Liu–Székelyhidi, arXiv:1804.08567v2, Theorem 1.1](https://arxiv.org/pdf/1804.08567v2) therefore applies. After a subsequence it produces a compact normal projective limit, with Ricci-flatness on the metric regular part supplied by Einstein convergence. Rescale back by \(d^{-1/3}\). Diameter is continuous under compact GH convergence, so the resulting diameter is \(\Delta(\mathcal C)\). ∎

This is an attained infimum in the GH closure. It does not assert smooth attainment, nor that the singular limit is another object in the exact equivalence class. For every \(\varepsilon>0\), smooth representatives with diameter less than \(\Delta+\varepsilon\) exist by definition; this is sufficient if (4) can be proved.

The rescaling in (8) is harmless for one fixed class. Across \(d_i\to\infty\), it destroys a uniform integral diameter bound. Thus this proposition does not bypass the polarization-scale issue recorded in the earlier metric work.

## The quantifier in a subsequence proposal

The retained bounded-degree boundedness result gives finitely many exact rank-one classes with \(d\le d_0\). Choosing one metric from each gives some finite bound \(D(d_0)\) for their classwise infima. It is not a bound independent of \(d_0\).

Using this retained fact, the following apparently weaker proposal is equivalent to (4): for every sequence of classes with \(d_i\to\infty\), there is a subsequence and representatives from it with bounded normalized diameter. Indeed, if (4) fails, choose classes successively with \(\Delta\) larger than both the integer \(i\) and the finite maximum of \(\Delta\) among classes of degree at most \(i\). The chosen degrees and infima both tend to infinity, contradicting the proposal. The reverse implication of (4) is immediate.

Thus the phrase “pass to a suitable complex deformation and then a bounded-diameter subsequence” contains a genuinely uniform selection assertion. Individual properness or compactness statements for each polarized moduli space do not establish it.

## Why collapse does not give a nef boundary on the same fiber

**Lemma 3.** A smooth projective rank-one Calabi–Yau threefold has no nonzero nef real class of cube zero and no surjective holomorphic map onto a projective variety of dimension one or two.

**Proof.** Every nef real class is \(tH\), \(t\ge0\). If it is nonzero, then \(t>0\), it is ample, and its cube is \(t^3d>0\). For a proposed fibration, pullback of an ample divisor on the positive-dimensional base would be a nonzero nef class with cube zero, a contradiction. ∎

Picard rank and the primitive cubic are constant under the allowed smooth deformation chains. The lemma therefore applies to every candidate representative used in (3). A nonzero integral nef-big selector is also a positive multiple of \(H\), so its cube is at least \(d\). Constructing one of uniformly bounded cube would already prove the required primitive-degree bound; collapse has not supplied it here.

In particular a complex-structure degeneration in rank one does not move the normalized Kähler class toward a nonbig ray in the fixed real second-cohomology line. The class in (2) stays constant under Gauss–Manin transport. This is different from a collapsing family obtained by varying Kähler classes toward an already given semiample fibration class.

## A given degeneration has different quantifiers

Let \(\mathcal X\to\Delta^*\) be a fixed polarized smooth family with relative ample line bundle \(L\). Its integral volume \(v=L_t^3\) is constant. On a rank-one fiber, write \(L_t=m_tH_t\) modulo torsion. Then

\[
v=m_t^3d_t,\qquad d_t\le v.
\tag{9}
\]

Therefore a single fixed relatively polarized family cannot contain the hypothetical sequence \(d_i\to\infty\). Applying an essential-skeleton or SYZ theorem to a separate degeneration for every class leaves its constants dependent on that family. Extracting one common polarized family from the varying-degree sequence would already bound the degrees by (9).

The actual degeneration theorems produce genuine diameter escape within a fixed class. [Li–Tosatti, arXiv:2006.13068v2, Theorem 1.1](https://arxiv.org/pdf/2006.13068v2), for a given polarized meromorphic degeneration with positive-dimensional essential skeleton, gives normalized diameters of order

\[
v^{-1/6}\sqrt{|\log|t||}.
\tag{10}
\]

The constants depend on the degeneration. Smooth quintic examples have \(d=5\), \(c_2H=50\), and rank one throughout. Thus no bound for the diameter of **every** representative can follow from primitive degree or the ratio \(R\) alone. This does not refute a bound for the infimum (3): the same exact class also contains ordinary interior members with finite diameter.

The [collapse companion](metric-collapse-fibration.md) records the current metric SYZ conclusions and their precise scope. The fibrations obtained there are real special Lagrangian torus fibrations on large-measure open subsets. They are not holomorphic fibrations, and Lemma 3 prohibits converting them into a nonbig nef class on the same rank-one fiber. Diameter normalization also makes the total volume tend to zero, so this compactness regime is collapsed and does not activate the earlier noncollapsed six-dimensional limit arguments.

## Remaining global input

The available arguments leave two genuinely global tasks. First, a universal diameter selector must overcome the deformation-invariant obstruction (5); no control of complex moduli can change \(R\). Second, in any range where \(R\) stays between positive finite constants, one still needs a uniform choice of representatives or an algebraic consequence of unavoidable classwise diameter escape.

Known results for one prescribed degeneration, one fixed Hilbert polynomial, or one fixed fibration do not supply either task across arbitrary exact deformation classes. A real SYZ limit or a singular transition does not itself transport a bounded nef-big integral class back to the original smooth rank-one class. No such transport or universal compactness statement is proved here.

Even a proof of the uniform selector (4) would leave the separate task of controlling its noncollapsed limits. The retained isolated-end and integral-cap theorems handle their stated sectors; they do not cover every possible singular curve or nested degeneration. Unrestricted exact deformation finiteness remains unresolved.
