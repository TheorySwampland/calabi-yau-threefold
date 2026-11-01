# Free quotient and the actual lift obstruction

Date: 2026-11-01. Status: exact reformulation and conditional reduction; independent mathematical review remains pending. No unrestricted quotient-boundedness theorem or infinite family of Calabi–Yau quotients is obtained.

## Scope

Let \(\mathcal B\) be an algebraically bounded collection of smooth projective strict Calabi–Yau threefolds. The question here is whether all finite free quotients of its members meet finitely many of the exact smooth-projective deformation classes in the [problem](../input/56-calabi-yau-threefold-deformation-finiteness.md). This is a descent question after bounded sources have been supplied; boundedness of all simply connected sources remains a separate problem.

The predecessor already supplies two essential reductions, used at their recorded evidence status:

* [Finite-cover descent](../../calabi-yau-threefold-deformation-finiteness-2/work/finite-cover-descent.md#uniform-finite-group-bound) uniformly bounds the order of every finite automorphism subgroup on \(\mathcal B\), including the numerical kernel. Thus only finitely many abstract deck groups occur.
* [Actual finite conjugacy](../../calabi-yau-threefold-deformation-finiteness-2/work/quotient-irrational-action.md#a-generic-actual-conjugacy-bridge) constructs the finite middle-cohomology action strata and shows that finitely many actual free-action conjugacy classes on their common geometric generic sources imply exact deformation finiteness of their quotients.

The [finite-period note](../../calabi-yau-threefold-deformation-finiteness-2/work/finite-action-period-kernel.md#what-the-finite-period-reduction-does-not-settle) already identifies a nonabelian cocycle obstruction when the middle-cohomology action is faithful. The formulation below retains arbitrary, possibly nonfaithful, middle-cohomology representations and isolates the subset of cocycles giving actual free actions. It also records a weaker sufficient hypothesis than controlling the whole ample cone.

## Exact lift classification

Fix a complex source \(Y\), and write

\[
A=\operatorname{Aut}(Y),\qquad
\rho_3:A\longrightarrow\operatorname{GL}\bigl(H^3(Y,\mathbb Z)/\mathrm{tors}\bigr),\qquad
K=\ker\rho_3,\qquad F=\rho_3(A).
\tag{1}
\]

The group \(F\) is finite. Indeed, \(H^3(Y)\) is entirely primitive because \(H^5(Y)=0\). Its cup product and Hodge decomposition therefore give an automorphism-invariant positive Hodge metric. An integral subgroup preserving this metric is finite. This is also [Cantat–Paris-Romaskevich–Xie, *Free actions of large groups on complex threefolds*, Lemma 3.7](https://arxiv.org/abs/2002.00494), published in *Bull. London Math. Soc.* 54 (2022), 1791–1803. The kernel \(K\) need not be finite.

Fix a finite abstract group \(G\), a homomorphism \(\phi:G\to F\), and one actual lift \(\sigma:G\to A\) with \(\rho_3\sigma=\phi\). For the application, choose \(\sigma\) free if such a lift exists. Give \(K\) the action

\[
g\cdot k=\sigma(g)k\sigma(g)^{-1}.
\tag{2}
\]

Every other homomorphism \(\tau:G\to A\) lifting the same \(\phi\) is uniquely

\[
\tau_z(g)=z(g)\sigma(g),\qquad
z(gh)=z(g)\,(g\cdot z(h)),\qquad z(g)\in K.
\tag{3}
\]

This follows by substituting \(z(g)=\tau(g)\sigma(g)^{-1}\) into the group law. Conjugation of \(\tau_z\) by \(k\in K\) changes its cocycle to

\[
z'(g)=kz(g)(g\cdot k^{-1}).
\tag{4}
\]

Thus \(K\)-conjugacy classes of lifts are the nonabelian cohomology set \(H^1(G,K)\) for (2). Define its geometrically relevant subset by

\[
H^1_{\mathrm{free}}(G,K;\sigma)
=\{[z]\in H^1(G,K):\operatorname{Fix}_Y(z(g)\sigma(g))=\varnothing
\text{ for every }g\ne1\}.
\tag{5}
\]

Freeness is invariant under (4) and implies faithfulness. No faithfulness of \(\phi\) is required. The cocycles here take values in actual biregular automorphisms; cocycles in an ambient lattice group do not qualify. Even actual cocycles outside (5) need not define a free action.

**Proposition.** For fixed \(Y,G,\phi\) admitting a lift, the set (5) is finite if and only if there are finitely many \(A\)-conjugacy classes of free labeled lifts of \(\phi\).

**Proof.** Put \(A_\phi=\rho_3^{-1}(C_F(\phi(G)))\). An element of \(A\) conjugating two labeled lifts of the same \(\phi\) necessarily lies in \(A_\phi\). Conversely, this subgroup acts on their lift set. Its quotient by \(K\) is finite, so each \(A_\phi\)-orbit contains at most \(|F|\) \(K\)-orbits. Consequently taking this further quotient cannot turn an infinite set (5) into a finite one. Equations (3)–(4) give the asserted equivalence. ∎

There are only finitely many maps \(G\to F\). Passing from labeled actions to image subgroups adds only finitely many labelings. Hence the free subsets (5), for the representations that actually occur, express the entire fixed-source free-conjugacy problem. This is a reformulation of the remaining geometric obstruction, not a proof that the subsets are finite.

## A sufficient condition on invariant ample classes

Let \(V=N^1(Y)_{\mathbb R}\), \(C=\operatorname{Amp}(Y)\), and let \(\Gamma\) be the actual image of \(A\) on the numerical divisor lattice. Write \(C_+\) for the convex hull of the rational points in \(\overline C\).

Suppose there are finitely many rational polyhedral cones \(\Pi_1,\ldots,\Pi_s\subset C_+\) such that every finite free subgroup \(G\subset A\) has an invariant ample class \(x\in C^G\) and an actual \(a\in A\) satisfying

\[
a^*x\in\bigcup_{i=1}^s\Pi_i.
\tag{6}
\]

This condition concerns only invariant ample classes of free finite actions. The cones need not cover every ample class up to automorphisms, and their generators need not satisfy a uniform volume bound across different sources.

**Proposition.** Condition (6) implies finitely many actual conjugacy classes of finite free subgroups of \(A\).

**Proof.** Looijenga's Siegel property gives finite sets

\[
S_i=\{\gamma\in\Gamma:\gamma\Pi_i\cap\Pi_i\cap C\ne\varnothing\}.
\tag{7}
\]

See [*Discrete automorphism groups of convex cones of finite type*, Theorem 3.8 and its application in the proof of Proposition 4.6](https://webspace.science.uu.nl/~looij101/conepaper.pdf), *Compositio Math.* 150 (2014), 1939–1962. After the actual conjugation in (6), every element of the numerical image of \(G\) fixes \(a^*x\), hence belongs to some \(S_i\). Only finitely many image subgroups can occur. The kernel of \(A\to\Gamma\) is finite: it preserves a fixed ample line bundle after killing Picard torsion, and the polarized automorphism group is finite because \(H^0(Y,T_Y)=0\). The preimage of each finite image subgroup is therefore finite, so it contains only finitely many subgroups. ∎

A rational polyhedral cone whose \(\Gamma\)-orbit covers \(C\) supplies (6): average any ample class over \(G\), then move the average into the cone. Thus the relevant nef-cone conjecture is a sufficient hypothesis, but (6) asks for less. This conclusion does not assume that \(\Gamma\) is the full integral stabilizer of a cubic form or of the nef cone.

## Family consequence and boundary

For an algebraically bounded source collection, apply the inherited finite-stratum construction separately to the finitely many abstract groups. If every relevant common geometric generic source has finite sets (5), the inherited generic conjugacy bridge gives finitely many exact quotient deformation classes. Condition (6) on each of those generic sources is sufficient. Neither the number of generic conjugacy representatives nor the cones in (6) need a uniform bound across arbitrary varieties: only finitely many genuine action strata are involved.

The hypothesis must hold on the common geometric generic source of each actual middle-cohomology action stratum. A property of the generic point of a larger bounding family does not cover actions confined to special loci. An invariant ample average exists for each action; placing such averages in finitely many rational polyhedral regions by actual automorphisms is the missing additional assertion.

Bounded group order, finite middle-cohomology data, and finite generation do not supply it by general group theory. [Leary–Nucinkis, *Some groups of type VF*, §9, Example 2, printed p. 157](https://people.math.osu.edu/davis.12/courses/8800-20/LearyNucinkis.pdf), *Invent. Math.* 151 (2003), 135–165, construct a finitely presented subgroup of \(\operatorname{GL}_6(\mathbb Z)\) with infinitely many conjugacy classes of involutions. The construction is an index-two extension of a torsion-free group, so all finite subgroup orders are at most two. This is a group-theoretic obstruction to those proposed implications; it is not a Calabi–Yau automorphism-group realization or a family of free geometric quotients.

The current result therefore identifies a concrete continuation: establish finite actual free lift classes, or the invariant-ample condition (6), on the unresolved generic sources. The accepted rational semiampleness and generalized MMP inputs do not presently establish either condition. The predecessor's solved rank and representation sectors remain intact, and the unrestricted quotient descent remains unresolved.
