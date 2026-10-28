# Rank-three divisorial selection and small adjacency

Date: 2026-10-28. Status: an actual divisorial-support finiteness theorem under nonzero ternary discriminant, with a local nef-selector criterion; awaiting independent review. An arbitrary rank-three member with some divisorial contraction is not proved bounded here.

## Result

For finitely many integral ternary cubics whose projective cubic curves are smooth, every actual divisorial supporting plane belongs to a finite list in a fixed lattice marking. For type III, this follows by combining the actual ruling index \(\delta\le2\) with the primary reduced-cubic theorem of Cascini–Tasin. It permits a nonnormal exceptional divisor and a singular image curve; no universal lower bound for its second-Chern degree is used.

The finite list yields a bounded integral nef-big selector in either of the following geometric situations:

* A big nef ray lies on two distinct divisorial facets.
* One divisorial facet has both boundary rays of cube zero.

Consequently the collection with no projective small contraction is bounded. More generally, arbitrary small walls elsewhere cause no problem if one of the two listed configurations occurs.

With fixed Chern data, there is one further selector: a divisorial face containing a nonzero Chern-null nef class is bounded whenever the Chern functional is nonzero on its supporting plane. The fixed plane then turns that null direction into one of finitely many rational lines.

The general case with some divisorial contraction retains a precise mixed-wall obstruction. A remaining divisorial face has a big boundary ray where every additional elementary facet is small, and the finite support-plane theorem does not bound that ray's primitive cube. The missing step is selection inside the actual two-dimensional face, not an additional Cartier descent index.

The arithmetic and geometric proofs are developed in [the ternary lattice note](ternary-divisorial-lattice.md) and [the divisorial-face note](ternary-divisorial-geometry.md). This note states their combined scope and the remaining target.

## Finite actual support data

Fix \(\Lambda\simeq\mathbf Z^3\) and its integral symmetric cubic \(F(D)=D^3\). Assume

\[
\Delta_F\ne0,
\tag{1}
\]

where \(\Delta_F\) is the ternary discriminant. This means that \(\{F=0\}\subset\mathbf P^2_{\mathbf C}\) is smooth, not merely that the Hessian is nondegenerate at an ample class.

Let \(f:X\to Z\) be an actual primitive type-III contraction, with exceptional prime \(E\), and set

\[
W=f^*N^1(Z)_{\mathbf R},\qquad \Lambda_W=\Lambda\cap W.
\]

The retained [generic ruling calculation](contraction-wall-transport.md#the-actual-type-iii-index) gives

\[
B(E,W,W)=0,
\qquad
\Lambda_0=\mathbf ZE\oplus\Lambda_W\subset\Lambda,
\qquad [\Lambda:\Lambda_0]=\delta\in\{1,2\}.
\tag{2}
\]

There are only finitely many sublattices \(\Lambda_0\) of those indices. In a basis consisting of \(E\) followed by a basis of \(\Lambda_W\), the restricted cubic is

\[
F(zE+u)=E^3z^3+3z^2B(E,E,u)+F|_W(u).
\tag{3}
\]

This is exactly a reduced cubic triple. [Cascini–Tasin, *On the Chern numbers of a smooth threefold*, Proposition 3.16 and Theorem 3.1](https://arxiv.org/pdf/1412.1686v2#page=27) give finitely many such triples up to an integral basis change in \(\Lambda_W\). The linear stabilizer of a smooth plane cubic is finite. Consequently, for each fixed \(\Lambda_0\), there are only finitely many literal pairs \((E,\Lambda_W)\) in the original marking. Taking the finite union proves type-III support finiteness.

The same source's Lemma 2.6 gives

\[
\boxed{\Delta_{F|_W}\mid\delta^{12}\Delta_F.}
\tag{4}
\]

In particular the restricted binary discriminant is nonzero. Formula (4) concerns the actual integral Cartier pullback lattice, using the retained exact descent theorem; it is not an assertion that an arbitrary hyperplane section of a smooth cubic has nonzero discriminant.

Type-II supporting planes are already finite for a fixed cubic: their exceptional directions have rank-one polar forms, and the supporting plane is the radical of that polar form. The [retained rank-one polar argument](contraction-divisorial-lattice.md#type-ii-identity) supplies this without a normality or discriminant assumption.

Thus under (1) there is a finite set

\[
\mathscr H_F=\{W_1,\ldots,W_N\}
\tag{5}
\]

containing every actual divisorial supporting plane on every smooth member with the marked cubic \(F\). If a Chern functional \(c\) is also fixed, the restricted pairs \((F|_{\Lambda_W},c|_{\Lambda_W})\), exceptional cubes, and exceptional Chern degrees form finite lists. The corrected identity

\[
2E^3+c(E)=12\bigl(1-p_a(f(E)_{\mathrm{red}})\bigr)
\tag{6}
\]

then bounds the image curves' arithmetic genera. This is a consequence of fixed tensor data and (1), not a universal Chern bound.

Cascini–Tasin's arithmetic theorem is the primary input here. Their separate geometric theorem assumes contraction onto a smooth curve in a smooth locus; that geometric hypothesis is not being transferred to the present setting. Equation (2), proved for actual smooth-source crepant contractions, is what permits applying the arithmetic theorem to the possibly singular-image case.

## A local selector on a divisorial face

For a fixed actual contraction, let

\[
C_f=f^*\operatorname{Amp}(Z)\subset W,
\qquad
K_f=\overline{C_f}=f^*\operatorname{Nef}(Z).
\tag{7}
\]

This is the relative interior and closure of a two-dimensional nef facet on the source. The cone \(K_f\) is pointed, with two boundary rays. Every class of \(C_f\) is nef and big on \(X\).

**Two-divisor criterion.** If a nonzero ray of \(K_f\) has positive cube and also lies on a second divisorial supporting plane \(W'\ne W\), its primitive positive integral class has cube bounded solely by the finite marked cubic list.

Indeed, the ray lies on the rational line \(W\cap W'\). There are only finitely many such lines from (5), each with two primitive signs. Its nef orientation and positive cube give an actual source selector. Additional small facets through the same ray do not affect this conclusion.

**Two-zero-ray criterion.** If both boundary rays of \(K_f\) have cube zero, there is a bounded integral class in \(C_f\).

To see this, restrict \(F\) to \(W\). This is a fixed nonzero binary cubic. Its real zero rays form a finite set. The two boundary rays therefore determine one of finitely many possible sectors, and the relatively open face is that whole sector. Choose one rational point in each occurring sector and clear denominators. Its integral class is nef and big on the actual source; its cube belongs to a finite list. No rationality of the boundary rays is required.

**Theorem.** Let \(\mathcal A\) be a collection of strict smooth projective CY threefolds of Picard rank three with finitely many integral cubic types satisfying (1). The members satisfying either of the preceding criteria are algebraically bounded and have finitely many of the problem's smooth projective deformation classes.

The proof is the uniform nef-big selector just constructed, followed by the retained bounded-volume theorem. A Chern bound and a bound on the number of all small walls are unnecessary for this implication.

## A Chern-null line in the face

Now fix finitely many cubic/Chern pairs \((F,c)\), and retain the finite actual support-plane conclusion. Suppose one actual divisorial face contains a nonzero nef class \(\alpha\) with

\[
c(\alpha)=0,\qquad c|_W\ne0.
\tag{8}
\]

The line \(W\cap\ker c\) is rational and belongs to a fixed finite list. Its primitive integral generator \(P\), oriented along \(\alpha\), is nef. If \(P^3>0\), those finitely many lines give a uniform nef-big cube exactly as in the two-divisor criterion. If \(P^3=0\), the accepted numerical-semiampleness theorem produces an actual nontrivial fibration on the source, and the retained fibered-CY boundedness result applies.

Thus the members satisfying (8) form a bounded collection. This is the familiar rational Chern-null selector, used in [the rank-two source-null argument](quotient-exceptional-degree.md#the-source-null-alternative), now applied inside one of finitely many actual divisorial planes. The condition \(c|_W\ne0\) is essential: if the functional vanishes on all of \(W\), (8) no longer identifies a rational line inside the actual nef sector.

## The no-small sector

**Corollary.** Under the same finite-cubic and nonzero-discriminant hypotheses, the members with no projective small contraction are bounded.

If a member has a divisorial face, consider its two boundary rays. If both have cube zero, use the second criterion. Otherwise a boundary ray is nef and big. Local rational polyhedrality of the big nef cone gives an additional elementary facet through that ray. In the absence of small contractions it is divisorial, so the first criterion applies.

If there is no divisorial contraction either, the retained [contraction-free cubic selector](finite-action-position.md#cubic-only-selector-without-birational-contraction) applies. These cases exhaust the corollary.

This extends the earlier [zero-cube reflection sector](contraction-cubic-induction.md): nonzero-cube type-III walls are now allowed when the ternary discriminant is nonzero. The proof uses finite actual support planes from arithmetic, rather than asserting that their reflections preserve the source cubic.

The companion's face-sampling formulation is slightly more general than the two explicit criteria: if the positive-cube relative boundary of a chosen divisorial face is covered by finitely controlled additional divisorial hyperplanes, sample the finite semialgebraic sectors in that plane. It permits small contractions elsewhere on the same threefold.

## The surviving mixed edge

Suppose an attempted unbounded sequence under (1) contains actual divisorial contractions. After discarding the bounded sectors above, every available divisorial face has at least one positive-cube boundary ray, and no positive-cube nef ray is supported on two distinct divisorial planes. At each such boundary ray, local rational polyhedrality forces an additional elementary facet. Every additional facet there must therefore be small.

The ray is rational and its primitive class \(P\) is nef and big. What is not bounded is

\[
\min\{P^3:P\text{ primitive on one of these actual mixed boundary rays}\}.
\tag{9}
\]

Although \(P\) lies in one of finitely many planes \(W\), it need not lie on a second controlled plane. In rank two the exceptional divisor and the primitive support spanned a sublattice of index at most two. Here \(E\) is transverse to the entire rank-two lattice \(\Lambda_W\), so the same index statement does not bound the position of the individual ray \(\mathbf RP\) inside \(W\).

Equivalently, contracting \(E\) leaves a canonical rank-two target with controlled integral cubic and Chern data, but its actual ample cone remains to be selected. The smooth rank-two theorem from [contraction-wall transport](contraction-wall-transport.md) does not apply directly to that singular target. Nor is a bounded list of target tensors a bounded family of targets.

The natural adjacent flop can change the marked cubic by \(T\ell^3\). No uniform finite list of these neighboring tensors, or bound on the polar index of their mixed supporting ray, has been obtained. The [small-flop criterion](small-flop-chart.md) expressly prevents replacing that missing geometry with an assumed integral wall fold.

## Zero discriminant and source boundary

Condition (1) is substantive. The [ternary lattice note](ternary-divisorial-lattice.md) records a fixed cuspidal cubic and fixed Chern functional with infinitely many ruling-compatible formal pairs \((E,W)\), even with \(E^3\) and \(c(E)\) fixed. The restricted Chern contents can be unbounded. Those tensors satisfy specified numerical constraints but have not been realized by a collection of compact CY threefolds. They are neither counterexamples to boundedness nor evidence of an infinite deformation family; the same example has small positive-cube lattice vectors whose actual nefness is unspecified.

Some zero-discriminant forms retain finite support candidates, or fall under the earlier integral-reflection theorem. The finite-face argument applies whenever such support finiteness has independently been established, but this note does not extend it to every singular ternary cubic.

The primary rank-three results of Wilson impose extra smooth-cubic, Hessian, rigid-surface or birational-fibration hypotheses, as recorded precisely in [the geometry companion](ternary-divisorial-geometry.md). They do not presently supply the unrestricted mixed-edge step used in (9), and no withdrawn universal type-III Chern estimate has been reintroduced here.

The new conclusion is therefore a finite actual support theorem and a local geometric selector, with the remaining problem concentrated at big divisorial–small adjacency and at uncontrolled zero-discriminant arithmetic. Finitely many ternary cubic/Chern types together with merely the existence of one divisorial contraction have not been shown sufficient in the full requested scope.
