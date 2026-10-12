# A canonical numerical foliation of the null face

Date: 2026-10-12. Status: new derived consequence using published numerical-foliation theory. It constructs an invariant coherent object, but does not prove that its rank is positive. Independent review remains pending.

The relative interior of the residual nef face determines one maximal numerical foliation, independent of the class chosen in that interior. It is preserved by every automorphism. The bounded positive metric already constructed in the residual case forces its rank to be at most one, without assuming isolated foliation singularities or using a general abundance theorem.

## Setting

Let \(X\) be the residual smooth projective strict Calabi–Yau threefold with finite fundamental group, and put
\[
W=\ker(c_2(X)\cdot-),\qquad
K=\operatorname{Nef}(X)\cap W
 =\overline{\operatorname{Eff}}(X)\cap W.
\tag{1}
\]
The equality is proved in [quotient-null-lefschetz.md](quotient-null-lefschetz.md). The cone \(K\) spans the three-dimensional space \(W\), and its relative interior is nonempty. Every class in its relative interior has numerical dimension two. At least one integral class
\[
D\in\operatorname{relint}K
\]
has a positive closed representative \(T_D\) with Hölder, hence locally bounded, potentials. Also \(n(D)=3\), and every irreducible curve annihilated by \(D\) is a smooth rational common-null curve; see [quotient-null-foliation.md](quotient-null-foliation.md) and [quotient-null-curve.md](quotient-null-curve.md).

Fix a Kähler form \(\omega\). For a nef real class \(\alpha\), let \(\mathcal F_\alpha\) denote its maximal numerical foliation in [Eckl, *Numerically trivial foliations*, Definitions 3.6–3.7 and Lemma 3.8, pp.908–909](https://www.numdam.org/article/AIF_2004__54_4_887_0.pdf#page=23). This is a saturated involutive coherent subsheaf of \(T_X\). Numerical triviality tests every immersed disk in a regular leaf against all currents with analytic singularities in \(\alpha\) whose negative lower bound tends to zero; the definition also imposes a uniform bound for transverse families of disks. The zero sheaf is allowed.

## Monotonicity in the nef cone

**Lemma.** If \(\alpha,\beta,\gamma\) are nef real classes and
\[
\alpha=\beta+\gamma,
\]
then
\[
\mathcal F_\alpha\subseteq\mathcal F_\beta.
\tag{2}
\]

**Proof.** Let \(\mathcal F\) be any foliation numerically trivial with respect to \(\alpha\). For every \(\varepsilon>0\), nefness gives a smooth representative \(S_\varepsilon\) of \(\gamma\) satisfying
\[
S_\varepsilon\ge-\varepsilon\omega.
\]
Given any representative \(T\in\beta\) with analytic singularities and \(T\ge-\varepsilon\omega\), form
\[
U=T+S_\varepsilon\in\alpha,\qquad U\ge-2\varepsilon\omega.
\]
The singular sets of \(U\) and \(T\) coincide, because their difference is smooth. On every immersed disk \(\Delta\) on which restriction is defined,
\[
0\le (T+\varepsilon\omega)|_\Delta
 \le (U+2\varepsilon\omega)|_\Delta
\tag{3}
\]
away from that common singular set. The same inequality applies to the integrals over every smaller disk \(\Delta'\Subset\Delta\). Disks entirely contained in the singular set have integral zero by the convention in Eckl's definition.

Take the supremum over all admissible \(T\). The resulting supremum for \(\beta\) is bounded by the supremum for \(\alpha\) at \(2\varepsilon\), which tends to zero on every leaf disk of \(\mathcal F\). For a sequence \(\varepsilon_j\to0\), inequality (3) also transfers the required uniform bound over a transverse family from \(U_j\) to \(T_j\). Thus both parts of numerical triviality hold for \(\beta\). Maximality gives \(\mathcal F\subseteq\mathcal F_\beta\); take \(\mathcal F=\mathcal F_\alpha\). \(\square\)

Positive scaling does not change the foliation:
\[
\mathcal F_{t\alpha}=\mathcal F_\alpha\qquad(t>0),
\tag{4}
\]
as follows by scaling the test currents and their lower bounds.

**Theorem.** There is a single foliation \(\mathcal F_K\) such that
\[
\mathcal F_\alpha=\mathcal F_K
\qquad\text{for every }\alpha\in\operatorname{relint}K.
\tag{5}
\]
It is preserved by \(\operatorname{Aut}(X)\).

**Proof.** For \(\alpha,\beta\in\operatorname{relint}K\), relative interior means that \(\alpha-t\beta\in K\) for all sufficiently small \(t>0\). Apply (2) to
\[
\alpha=t\beta+(\alpha-t\beta)
\]
and then (4), obtaining \(\mathcal F_\alpha\subseteq\mathcal F_\beta\). Exchange the two classes to obtain equality.

An automorphism preserves \(c_2(X)\), the nef cone, and hence \(\operatorname{relint}K\). Numerical triviality is unchanged by a biholomorphic coordinate change; replacing \(\omega\) by its pullback does not affect a condition in which the lower bound tends to zero, since two fixed Kähler forms on a compact manifold are uniformly comparable. Therefore maximality gives
\[
f^*\mathcal F_\alpha=\mathcal F_{f^*\alpha}.
\]
Equation (5) proves invariance. \(\square\)

The argument is a statement about the whole nef face. It does not require choosing an invariant current, averaging over the noncompact automorphism group, or selecting one of the dynamical plaque decompositions.

## Rank bound from the bounded metric

**Proposition.**
\[
\operatorname{rank}\mathcal F_K\in\{0,1\}.
\tag{6}
\]

**Proof.** Choose the class \(D\) and current \(T_D\) from the setting. The numerical foliation of a class is contained in that of each positive representative, as explained in [Eckl, §3.3, p.913](https://www.numdam.org/article/AIF_2004__54_4_887_0.pdf#page=28). The pullback description in his Lemma 2.5 and §2.2 therefore applies on any regular flowbox for \(\mathcal F_K\). Since \(T_D\) has bounded potentials, its divisorial Siu part is zero. Consequently, in such a flowbox with leaf projection \(p\),
\[
T_D=p^*S
\tag{7}
\]
for a positive closed current \(S\) on the transverse base. The transverse current has locally bounded potentials, by restricting a bounded potential of \(T_D\) to a transverse section.

If \(\operatorname{rank}\mathcal F_K\ge2\), this base has complex dimension at most one. The Bedford–Taylor square of (7) is then zero on every regular flowbox. Hence \(T_D^2\) is supported on \(\operatorname{Sing}\mathcal F_K\), a proper analytic subset. Bedford–Taylor products of locally bounded potentials do not charge pluripolar sets, so \(T_D^2=0\) globally. Its class is \(D^2\), contradicting \(\nu(D)=2\). \(\square\)

This proof does not use the isolated-singularity hypothesis attached to the general numerical-dimension bound in the 2004 paper.

## Direction of every null-face current

The same cone-order argument also gives
\[
\mathcal F_K\subseteq\mathcal F_\beta
\qquad(\beta\in K).
\tag{8}
\]
Indeed, \(D-t\beta\) is nef for sufficiently small \(t>0\). Every positive representative of \(\beta\) has zero divisorial Siu part by the vanishing-Lelong theorem. Thus each such current is locally pulled back from the transverse base of \(\mathcal F_K\).

In particular, if \(\mathcal F_K\) has rank one, the two Green currents \(T_+,T_-\) of [quotient-null-lamination.md](quotient-null-lamination.md) are basic on its regular flowboxes. Their bounded-potential product is
\[
R=T_+\wedge T_-=p^*(S_+\wedge S_-).
\tag{9}
\]
Here \(S_+\wedge S_-\) is a positive measure on the two-dimensional transverse base. Consequently \(R\) is directed by \(\mathcal F_K\); on each flowbox it is the integral of the leaf plaques against that transverse measure. This establishes the directedness required for residue arguments without a separate choice of a tangent field for the woven decomposition.

## Compact-leaf obstruction

**Proposition.** If \(\mathcal F_K\) has rank one, it has no compact leaf contained in its regular locus.

**Proof.** Such a leaf \(C\) is a smooth compact embedded curve. By (7), the bounded current \(T_D\) restricts to zero on \(C\), so
\[
D\cdot C=0.
\]
The residual curve theorem makes \(C\simeq\mathbb P^1\).

The regular foliation gives the normal bundle of its leaf a flat holomorphic Bott connection. Explicitly, for \(v\in T_C\) and a local normal section represented by a vector field \(w\), the connection is \(\nabla_v(\bar w)=\overline{[v,w]}\). It is well defined and flat by involutivity and the Jacobi identity. A flat bundle on \(\mathbb P^1\) is trivial, so
\[
\deg N_{C/X}=0.
\]
Adjunction and \(K_X\simeq\mathcal O_X\), however, give
\[
\det N_{C/X}\simeq K_C,\qquad
\deg N_{C/X}=-2,
\]
a contradiction. \(\square\)

Thus a compact algebraic leaf closure, if present, must meet the singular locus. A positive-rank \(\mathcal F_K\) also cannot be induced by an algebraic fibration, because its bounded curvature pullback description would make the general fiber a \(D\)-null curve and contradict \(n(D)=3\).

## Exact remaining issue

The local disks supplied by [quotient-null-lamination.md](quotient-null-lamination.md) have zero restrictions for every member of a prescribed countable family of bounded positive currents. Their existence does not establish a foliation of positive rank in Eckl's definition. They are measured plaques, whereas the numerical foliation is a coherent holomorphic object with regular flowboxes and a condition on all almost-positive analytic-singularity currents, including the transverse uniform bound.

The later [Eckl preprint, *Numerically trivial foliations, Iitaka fibrations and the numerical dimension*, Theorem 3.1](https://arxiv.org/pdf/math/0508340#page=18), supplies a useful sufficient test after a coherent foliation is known: almost-positive representatives must dominate one fixed positive transverse form on each flowbox. Its hypothesis does not follow merely from the woven current and common harmonic disks. No result above depends on that preprint.

The new reduction is therefore concrete: an invariant coherent candidate \(\mathcal F_K\) exists canonically and has rank zero or one. The exact tangent-lift calculation in [quotient-null-tangent.md](quotient-null-tangent.md) identifies excess that prevents a direct graph comparison. The published residue argument in [quotient-null-foliation-obstruction.md](quotient-null-foliation-obstruction.md) excludes rank one when all singularities are isolated and nondegenerate, including the regular case. That companion note separately derives rank zero for arbitrary singularities using McQuillan’s stronger 2012 preprint theorem. The remaining global issue is to contradict rank zero from the actual group and current structure; the measured plaques alone do not do so.
