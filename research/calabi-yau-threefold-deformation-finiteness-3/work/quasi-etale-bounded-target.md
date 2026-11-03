# Smooth quasi-étale covers of bounded targets

Date: 2026-11-01. Status: a new cover-boundedness deduction and an extension of the noncanonical-target sector, awaiting independent review. General production of such targets is not asserted.

## Result

**Theorem 1.** Let \(\mathcal B\) be an algebraically bounded collection of normal projective threefolds. Consider all smooth connected projective strict CY threefolds \(X\) admitting a finite surjective map

\[
f:X\longrightarrow Y,\qquad Y\in\mathcal B,
\]

which is étale in codimension one. Then \(\eta(X)\) is uniformly bounded on this collection.

No Galois hypothesis, faithful canonical character, or prescribed covering degree is required. For the members with finite \(\pi_1(X)\), the proof bounds the degree itself and produces a bounded ample Cartier pullback. Members with infinite fundamental group are treated by the retained classification of that entire strict-CY sector; no covering-degree bound is asserted for them.

**Corollary 2.** The conclusion applies whenever \(X\) admits a finite quasi-étale surjective map onto a noncanonical normal projective threefold \(Y\) of Picard number one. In particular, the faithful-character assumption in [the earlier noncanonical quotient selector](quotient-noncanonical-selector.md) is unnecessary for \(\eta\)-boundedness, and the map need not be a quotient by a group acting on \(X\).

The target in Corollary 2 is automatically \(\mathbf Q\)-factorial, klt, and \(\mathbf Q\)-Calabi–Yau. Jiang's retained theorem and the rank-one section-ring argument therefore make these targets algebraically bounded.

## Finitely many smooth-locus fundamental groups

**Lemma 3.** For an algebraically bounded collection of normal projective varieties, the groups \(\pi_1(Y_{\rm reg})\) have only finitely many isomorphism types.

**Proof.** Represent the collection by finitely many projective families of finite type. Take a finite flattening stratification of each base, and use finitely many projective embeddings over base charts. Write one resulting family as

\[
\mathcal Y\subset T\times\mathbf P^N.
\]

Let \(\mathcal S\subset\mathcal Y\) be the relative nonsmooth locus. It is closed. Flatness and the characteristic-zero smoothness criterion give

\[
\mathcal S_t=\operatorname{Sing}(Y_t)
\tag{1}
\]

for every relevant fibre. There is no need to assume that the total space \(\mathcal Y\) is smooth.

Apply [Parusiński–Păunescu, *Arc-wise analytic stratification, Whitney fibering conjecture and Zariski equisingularity*, Theorem 9.3, printed p. 36](https://math.univ-cotedazur.fr/~parus/publis/PPs.pdf#page=36), [published DOI](https://doi.org/10.1016/j.aim.2017.01.016), to the finite family of algebraic subsets \(\{\mathcal Y,\mathcal S\}\) of the projective product. It supplies a finite algebraic stratification of the base and local semialgebraic trivializations of the ambient projection preserving both subsets.

Consequently the pair \((Y_t,\operatorname{Sing}Y_t)\), and hence the complement \(Y_{t,\rm reg}\), has locally constant homeomorphism type along each connected stratum. There are only finitely many connected strata: their definition in the cited paper's §7 uses connected components of differences in a finite algebraic filtration, and finite-type algebraic sets have finitely many such components. Thus there are only finitely many pair homeomorphism types and finitely many smooth-locus fundamental groups. ∎

The lemma does not assert that all these groups are finite. Let \(\Gamma_1,\ldots,\Gamma_s\) be the finite list of group types. The finite groups among them have a common finite order bound

\[
C_{\mathcal B}
=\max\bigl(\{1\}\cup\{|\Gamma_j|:\Gamma_j\text{ is finite}\}\bigr).
\tag{2}
\]

This elementary distinction is important in applying the lemma to Calabi–Yau covers with infinite fundamental group.

## Degree bound when the smooth cover has finite fundamental group

Put

\[
U=Y_{\rm reg},\qquad V=f^{-1}(U),\qquad A=X\setminus V.
\]

Normality of \(Y\) gives \(\operatorname{codim}_Y(Y\setminus U)\ge2\), and finiteness of \(f\) gives \(\operatorname{codim}_X A\ge2\).

The restriction \(V\to U\) is finite étale. Indeed, the source is normal, the target is regular, and the quasi-étale hypothesis excludes ramification at codimension-one points. Purity of the branch locus rules out any residual branch locus inside \(U\); an exact reference is [Stacks Project, Lemma 58.21.4, Tag 0BMB](https://stacks.math.columbia.edu/tag/0BMB).

The inclusion \(V\hookrightarrow X\) induces

\[
\pi_1(V)\simeq\pi_1(X).
\tag{3}
\]

Here is the topological argument needed for (3). Give the complex algebraic subset \(A\) a finite Whitney stratification. Every stratum has real codimension at least four in the smooth real manifold \(X\). Relative smooth transversality moves a loop off every stratum while fixing its basepoint; it also moves a null-homotopy of such a loop off every stratum while fixing its boundary. The relevant source dimensions are one and two, both less than four. Thus the inclusion is surjective and injective on \(\pi_1\). The same general-position argument gives connectedness of \(V\). An explicit primary statement and proof for a closed analytic subset are [Berghoff–Panzer, *Hierarchies in relative Picard–Lefschetz theory*, arXiv:2212.06661v1, Proposition D.1(1) and Corollary D.2, printed pp. 82–83](https://arxiv.org/pdf/2212.06661v1#page=82).

The connected finite étale map \(V\to U\) is an ordinary finite covering of complex manifolds, of degree \(d=\deg f\). Hence

\[
\pi_1(X)\simeq\pi_1(V)
\subseteq\pi_1(U),\qquad
[\pi_1(U):\pi_1(V)]=d.
\tag{4}
\]

If \(\pi_1(X)\) is finite, then \(\pi_1(U)\) is finite as well and

\[
d\,|\pi_1(X)|=|\pi_1(U)|\le C_{\mathcal B}.
\tag{5}
\]

Thus \(d\le C_{\mathcal B}\), with no normality assumption on the covering subgroup.

Choose ample Cartier divisors \(H_Y\) on the bounded target family with \(H_Y^3\le V_{\mathcal B}\); a relative very ample divisor and finite flat stratification supply such a bound. Then

\[
L_X=f^*H_Y\text{ is ample Cartier},\qquad
L_X^3=dH_Y^3\le C_{\mathcal B}V_{\mathcal B}.
\tag{6}
\]

This proves the desired selector for the finite-fundamental-group sector.

## The infinite-fundamental-group sector

The [retained covering reduction](../../calabi-yau-threefold-deformation-finiteness-2/work/finite-cover-descent.md#known-covering-reduction), using [Hashimoto–Kanazawa, arXiv:1409.7601v3, Theorem 6.4](https://arxiv.org/pdf/1409.7601v3), puts all strict smooth projective CY threefolds with infinite fundamental group in fourteen deformation types: six of type A and eight of type K. The reduction to the problem's precise smooth projective relation and the \(\eta\)-deformation bridge are inherited there and in the preceding unit.

Therefore this entire sector has one bound \(V_\infty\) for \(\eta\), independently of the target and the degree of any covering map. Combining it with (6) gives

\[
\eta(X)\le
\max\{C_{\mathcal B}V_{\mathcal B},V_\infty\}.
\tag{7}
\]

This proves Theorem 1. It would be incorrect to replace this argument by an assertion that all finite-index subgroups of an infinite \(\pi_1(Y_{\rm reg})\) have bounded index. The classification is used to bound the geometric invariant, not those subgroup indices.

## Non-Galois smooth covers have suitable targets

For completeness, the target properties in Corollary 2 do not require a group action on the given \(X\).

First, a normal variety admitting a finite surjective map from a smooth variety is \(\mathbf Q\)-factorial. Let \(D\) be a Weil divisor near \(y\in Y\). Its finite Weil pullback is Cartier on \(X\). On the semilocal neighbourhood of the finite fibre \(f^{-1}(y)\), that Cartier divisor is principal, because an invertible module over a semilocal ring is free. Choose a rational function \(g\) defining it there. After shrinking the neighbourhood of \(y\), the norm identity gives

\[
\operatorname{div}N_{\mathbf C(X)/\mathbf C(Y)}(g)
=f_*\operatorname{div}(g)
=f_*f^*D=dD.
\tag{8}
\]

Thus a positive multiple of \(D\) is Cartier near \(y\).

For a quasi-étale \(f\), the canonical relation is

\[
K_X=f^*K_Y.
\tag{9}
\]

Norm descent and \(K_X\sim0\) imply \(dK_Y\sim0\). The finite-cover discrepancy formula

\[
A_X(F)=e(F/E)A_Y(E)
\tag{10}
\]

then makes \(Y\) klt, since the left side is positive. This is the standard quasi-étale case of [Kollár–Mori, *Birational Geometry of Algebraic Varieties*, Proposition 5.20](https://doi.org/10.1017/CBO9780511662560).

Alternatively, normalize \(Y\) in the Galois closure of \(\mathbf C(X)/\mathbf C(Y)\). In characteristic zero the closure is still unramified in codimension one. Its map to the smooth \(X\) is therefore étale by the same purity theorem, so the Galois closure is smooth and \(Y\) has quotient singularities. Neither argument adds a faithful canonical character.

Now apply Jiang's noncanonical klt CY boundedness theorem and [the rank-one section-ring lemma](quotient-noncanonical-selector.md#rank-one-removes-the-small-model-ambiguity). They make the targets in Corollary 2 algebraically bounded. Theorem 1 completes the proof of that corollary.

## What survives without target rank one

**Lemma 4.** If normal projective varieties \(Y\) and \(W\) are isomorphic in codimension one, then

\[
\pi_1(Y_{\rm reg})\simeq\pi_1(W_{\rm reg}).
\tag{11}
\]

**Proof.** Choose a common open subset whose complement has complex codimension at least two on each variety, and then take its common regular part. Its complement in either smooth locus still has complex codimension at least two. Apply the relative transversality argument proving (3) on each side. ∎

Thus Lemma 3's finite list of fundamental groups also applies to a collection bounded in codimension one by normal projective models. Jiang's theorem consequently gives a uniform degree bound for every finite quasi-étale map from a smooth strict CY with finite fundamental group to a noncanonical target, without a Picard-rank condition on the target.

This alone does not give a bounded ample pullback: the bounded polarization may be ample only on a different small model. The degree bound is retained separately from that chamber issue.

There is also a useful extension of Corollary 2. Replace \(\rho(Y)=1\) by the condition

\[
\text{every nonzero rational nef class on }Y\text{ is ample}.
\tag{12}
\]

For a projective \(\mathbf Q\)-factorial klt \(\mathbf Q\)-CY target satisfying (12), every nonzero effective \(\mathbf Q\)-Cartier divisor \(D\) is ample. Otherwise take a sufficiently small rational \(\epsilon>0\) so that \((Y,\epsilon D)\) is klt. If \(D\) were not nef, the cone and contraction theorem would give a \(D\)-negative extremal contraction. Its target cannot be a point: in that case \(\rho(Y)=1\) and effectiveness contradicts negative intersection with its sole curve ray. A positive-dimensional contraction target supplies a nonzero rational nef but nonample pullback of an ample divisor, contradicting (12). Hence \(D\) is nef, and (12) makes it ample.

Apply this to the strict transform of a very ample divisor on Jiang's bounded model. The same section-ring argument as in the rank-one lemma identifies \(Y\) with that bounded model. The targets satisfying (12) are therefore bounded, and Theorem 1 applies to their smooth quasi-étale covers.

The \(\mathbf Q\)-factorial condition is automatic for the finite smooth-cover targets above, but is not asserted for every canonical core produced by a contraction. In particular, this extension does not say that every quotient can be contracted to an eligible target while retaining the hypotheses.

## Scope

The faithful-character proof remains an independent index-based selector for its original sector. The present theorem removes that character assumption, the Galois assumption, and the need to count group conjugacy classes once the actual target collection is bounded.

Canonical targets are not placed in a bounded collection by Jiang's noncanonical theorem. Higher-rank noncanonical targets have a uniform covering-degree bound in the finite-\(\pi_1\) sector, but still require the original ample chamber to be controlled, for example by (12). Divisorially ramified covers and nonnormal targets are outside the stated result. No universal quotient or target construction, and no unrestricted deformation-finiteness conclusion, is asserted.
