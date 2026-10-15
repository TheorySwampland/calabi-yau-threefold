# A finite node excludes the remaining TC3 carrier

Date: 2026-10-16. Batch 32. Status: a proved exclusion of the finite complementary form in the [exterior TC3 reduction](period-exterior-away-carrier.md). The argument uses the [finite-monodromy image estimate](period-finite-neck-image.md#bounded-relative-normalization) to compare the normalizations of two adjacent components, and then uses integral traces against a basis supplied by the irreducible carrier. It permits further subdivision on the carrier side and does not require the original MUM marking to remain on the carrier component.

## Statement and orientation

Use

\[
r=f_1,\qquad w=e_2+3f_1,\qquad d=f_2,
\qquad R=\tau_r=I+N_r,\qquad N_r=rr^tJ,
\]

\[
A=\tau_w\tau_d,\qquad K=AR^{-1},
\qquad A^6=I,\qquad [A,R]=I,
\qquad K^6=I-6N_r.
\tag{1}
\]

Suppose an actual stable degeneration of the six-punctured exterior has a positive-outer component at the boundary of a branch containing its original MUM marking and exactly three conifolds. Assume that the complementary transported conifold is the finite normal form \(R\), after simultaneous integral symplectic conjugation. Then this degeneration is impossible whenever the carrier limit is absolutely irreducible. In particular, it is impossible in the unbounded-parameter setting of the TC3 reduction, where that irreducibility has already been proved.

The complementary side contains the original markings \(K,R\) and the cut node. A stable genus-zero tree with three ends has one vertex, so this side is a single component \(Z\). With ordinary positively oriented peripheral loops its exact tuple is

\[
(K,R,A^{-1}),\qquad KRA^{-1}=I.
\tag{2}
\]

The adjacent carrier \(Y\) therefore sees node monodromy \(A\). The product of the original markings inside its TC3 branch is \(A^{-1}\); that cluster product is different from the new peripheral node on \(Y\). This orientation distinction has no effect on the finite-order property used below, but fixes the notation unambiguously.

## The complementary conifold disappears

Use a common integral flat frame, chosen by transport along paths through the collar. Let \(h_{Z,j},h_{Y,j}\in\operatorname{Sp}_4(\mathbf R)\) be the independent normalizations that give convergent pure polarized component variations. Write, for example,

\[
K_{Z,j}=h_{Z,j}K_jh_{Z,j}^{-1},
\qquad R_{Z,j}=h_{Z,j}R_jh_{Z,j}^{-1}.
\]

The notation allows the simultaneous integral conjugation, the transport paths, and the original marking to depend on \(j\). The identities in (1) remain exact in this common frame.

The normalized matrices \(K_{Z,j}\) converge. Their sixth powers have square-zero displacement of rank at most one. If their limiting displacement were nonzero, its primitive symmetric form would have the negative sign of \(-6N_r\). Real symplectic conjugation preserves that sign, and a nonzero limit of these negative semidefinite rank-one forms has the same sign. The [rank-one CY nilpotent criterion](period-node-sign.md#nilpotent-criterion) excludes this local monodromy in a pure polarized component variation. Therefore

\[
K_{Z,\infty}^6=I.
\tag{3}
\]

Equation (1) expresses the complementary conifold directly in terms of this disappearing matrix:

\[
R_{Z,j}-I=-\frac16\bigl(K_{Z,j}^6-I\bigr)
\longrightarrow0.
\tag{4}
\]

This step needs neither a retained Jordan block on the other side nor a common limiting integral lattice. It also does not need the stronger assertion that \(Z\) is constant. Pure component convergence and the local sign criterion suffice.

## A finite collar compares the normalizations

The exact monodromy of the separating collar is \(A_j\), with

\[
A_j^6=I
\tag{5}
\]

before taking any limit. Passing to its sixfold annular cover makes the period map single-valued. The [finite-neck image theorem](period-finite-neck-image.md#bounded-relative-normalization), together with the fixed component-core paths, bounds the distance between the two basepoint flags in one common period domain

\[
\mathbb D=\operatorname{Sp}_4(\mathbf R)/(\mathrm U(1)\times\mathrm U(1)).
\]

Here a fixed small cusp cutoff already suffices; no rate of image collapse is required. The Schwarz bound controls the two core paths, and the finite-cover collar estimate controls the connecting path. Arbitrary collar twists are permitted. Coherent lifts can be chosen from the outset; changing a lift adds one of only six powers of the exact node monodromy, whose matrices are bounded in the component normalizations.

Choose the normalizations to send their basepoint flags to one fixed flag \(F_*\). If the two flags in the common flat frame are \(F_{Z,j},F_{Y,j}\), then for

\[
B_j=h_{Y,j}h_{Z,j}^{-1}
\]

one has

\[
d_{\mathbb D}(F_*,B_jF_*)
=d_{\mathbb D}(F_{Y,j},F_{Z,j})\le C.
\tag{6}
\]

The invariant metric on \(\mathbb D\) is complete and proper, and the stabilizer of \(F_*\) is compact. Consequently the elements \(B_j\), together with their inverses, lie in a compact subset of \(\operatorname{Sp}_4(\mathbf R)\). Thus (4) transfers to the carrier normalization:

\[
R_{Y,j}-I
=B_j(R_{Z,j}-I)B_j^{-1}
\longrightarrow0.
\tag{7}
\]

The exact finite-order hypothesis (5) is essential. A matrix whose nontrivial unipotent part disappears only after independent component normalization does not acquire a single-valued map on any fixed annular cover, so the finite-neck theorem cannot be applied to such a matrix.

## An external integral matrix cannot disappear at an irreducible carrier

The needed extension of the [integral trace lemma](period-exterior-pair-spectrum.md#integral-trace-lemma) is elementary. Suppose conjugated component generators converge to an absolutely irreducible complex rank-four representation, and \(Q_j\) is any integral matrix in their common prelimit integral frame. If its conjugates in the same normalization tend to zero, then \(Q_j=0\) for all sufficiently large \(j\). The matrix \(Q_j\) need not be a word or polynomial in the component subgroup.

Indeed, Burnside's theorem supplies sixteen fixed words in the component generators whose limiting matrices form a basis of \(M_4(\mathbf C)\). Denote their exact common-frame matrices by \(W_{1,j},\ldots,W_{16,j}\). Their carrier-normalized matrices converge and remain a basis for all large \(j\). For each \(i\),

\[
\operatorname{tr}(Q_jW_{i,j})\in\mathbf Z.
\tag{8}
\]

The asserted convergence makes these sixteen integers tend to zero, so they are eventually all zero. Nondegeneracy of the trace pairing against the displayed basis forces \(Q_j=0\).

Apply this with

\[
Q_j=R_j-I.
\]

Equation (7) is the required convergence. Both \(R_j\) and every \(W_{i,j}\) are integral matrices in the same transported flat frame, even though \(R_j\) belongs to the complementary subgroup. Hence (8) holds without any assertion that \(R_j\) is a carrier word. It follows that \(R_j=I\) eventually, contradicting the fact that \(R_j\) is a nontrivial primitive conifold transvection. This proves the exclusion.

## Scope in the exterior reduction

The obstruction removes the finite complementary form \(v=r\). It allows arbitrary internal changes of marking, further stable components within the TC3 branch, and migration of the original MUM marking into such a component. The only property used of the positive-outer boundary component is its established absolute irreducibility.

The [four-conifold exclusion](period-exterior-four-conifold-exclusion.md), the orientation-corrected mixed cases in the [three-point complement analysis](period-exterior-tc3-complement-exclusion.md), and the present finite case exhaust the two possible carrier locations in the [exterior reduction](period-exterior-away-carrier.md). Together they exclude positive outer energy on an actual limiting exterior in an unbounded-parameter sequence. This conclusion concerns the specified crossing decomposition and its further stable subdivisions; it is not a finiteness theorem for arbitrary degenerations of the full ten-puncture family.
