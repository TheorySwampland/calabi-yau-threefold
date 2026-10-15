# Finiteness for a nonpositive many-plus-one center sum

Date: 2026-10-16. Status: a proof assembled from the bounded-volume gluing theorem, the anticanonical section filtration, and the root coefficient estimates. It covers the actual many-plus-one format specified below, including rational and irrational limiting nef rays. It does not prove finiteness for arbitrary Calabi–Yau threefolds or arbitrary multi-center gluing on both sides.

## Statement

Work with actual projective simple-normal-crossing central fibers

\[
Z=X_1\cup_S X_2
\tag{1}
\]

in which \(S\) is a smooth anticanonical K3 on each block. The first block is an ordered sequence of smooth-curve blowups of a smooth Picard-one Fano threefold \(V_1\), with every center lying on the successive strict K3 transform. The second block is the blowup of one smooth connected curve in a smooth Picard-one Fano threefold \(V_2\). Assume normal matching, and write on the identified K3

\[
J=-K_{V_1}|_S,
\qquad H=-K_{V_2}|_S,
\qquad A=\sum_{j=1}^{m}C_j,
\qquad n=J-A=C-H.
\tag{2}
\]

Suppose that

\[
A\text{ is reduced},
\qquad A^2\le0,
\qquad n^2<0,
\tag{3}
\]

that the first restriction classes \(J,C_1,\ldots,C_m\) are independent, and that both marked local blocks range over fixed bounded local families, with only finitely many local Gram matrices and ordered blowup formats.

**Theorem.** The smooth projective Calabi–Yau smoothings of these central fibers have only finitely many deformation classes.

In particular, this applies to the strict Picard-one smoothing format of [the sequential-center note](k3-sequential-center.md) with any number of first centers and one opposite center when

\[
\left(\sum_{j=1}^{m}C_j\right)^2\le0,
\qquad C^2\le0.
\tag{4}
\]

The [nonpositive center-sum theorem](k3-nonpositive-center-sum.md) supplies the bounded local data, negative normal square, and center independence in this subcase. The first centers may intersect; the proof uses their reduced sum and does not require pairwise disjointness. In the more general statement, the single opposite center may have any genus once its local family is bounded.

## K3 boundary obstruction

We first isolate the numerical obstruction used in the proof. Let \(J,H\) be ample integral classes on a K3 surface with the index divisibilities and anticanonical volume bounds of smooth Picard-one Fano threefolds. Let \(A\) be reduced effective with \(A^2\le0\), and suppose

\[
N=A-J\text{ is pseudoeffective},
\qquad (H-N)^2\ge-2.
\tag{5}
\]

There cannot exist a nonzero nef class \(f\) satisfying

\[
f^2=0,
\qquad fN=0.
\tag{6}
\]

To prove this, write the rational Zariski decomposition as

\[
N=P+R,
\qquad R=\sum_\gamma a_\gamma\Gamma_\gamma,
\qquad t=\sum_\gamma a_\gamma.
\tag{7}
\]

Here \(P\) is nef, \(R\) is an effective rational divisor on a negative-definite configuration of smooth rational curves, and \(PR=0\). The numerical proof in [the pseudoeffective normal degree lemma](k3-pseudoeffective-normal-degree.md) uses the opposite center only through the inequality in (5). It consequently applies to the present numerical data and gives

\[
0<t\le\frac{27}{4}<7.
\tag{8}
\]

Since \(f\) is nef, the summands \(fP\) and \(fR\) are nonnegative. Equation (6) makes both vanish. The Hodge index theorem then gives

\[
P=0\quad\text{or}\quad P\in\mathbf R_{>0}f,
\qquad P^2=0.
\tag{9}
\]

The [root coefficient estimate with nef part](k3-nef-part-root-mass.md) now applies to the integral class \(N=P+R\). Its three cases are useful to retain explicitly. If every root coefficient is integral, then \(t\le6\), and the weighted-root-graph argument gives \(-R^2-2JR\le0\); the additional term \(2JP\) only increases \(A^2\).

Otherwise write \(a=u+v\), with \(v\) integral nonnegative and \(0\le u_i<1\), and set \(U=P+\sum u_i\Gamma_i\). The class \(U\) is integral, even when its two displayed summands are not. The number \(k_0=-U^2\) is positive and even, while integrality of \(-U\Gamma_i\) gives \(k_0\le\sum u_i\). If \(k_0\ge4\), then \(\sum v_i\le2\). Reducedness bounds the remaining quadratic contribution by \(2\sum v_i\), and \(JU\ge\sum u_i\) gives \(-N^2-2JN\le0\).

The only remaining possibility is \(U^2=-2\). When \(P=0\), Riemann–Roch and uniqueness of effectivity in the negative root span exclude this fractional class. When \(P\ne0\), it is a positive multiple of a primitive elliptic fiber class. Riemann–Roch makes \(U\) effective and vertical. Its fractional negative part forces its support to contain every component of a fiber with a multiplicity greater than one, hence at least five components. Therefore \(JU\ge5\), while \(\sum v_i\le4\); the same quadratic bound gives \(-N^2-2JN\le2-2\cdot5+2\cdot4=0\). This step includes genus-one fibrations without a section.

All cases consequently give

\[
A^2\ge J^2>0.
\tag{10}
\]

This contradicts the hypothesis on \(A\), proving the obstruction. Its zero-nef-part cases are supplied by the [fractional root coefficient lemma](k3-fractional-root-mass.md) and the [integral coefficient lemma](k3-integral-root-mass.md). The nonzero-nef-part argument treats the rational elliptic boundary as well; no irrationality assumption enters (5)–(10).

The obstruction requires a nef null class as in (6). It does not assert that every pseudoeffective \(N=A-J\) is impossible in arbitrary local K3 data.

## Ample lift and volume alternative

Fix one of the finitely many local tuples. Actual projectivity and \(n^2<0\) give the unique ample rational lift

\[
T|_S=H
\tag{11}
\]

on the first block, with a common Cartier denominator depending only on the first Gram matrix. This is proved in [the bounded-volume many-plus-one theorem](k3-many-plus-one-bounded-volume.md).

That theorem shows that every subcollection with a fixed upper bound on \(T^3\) has only finitely many smoothing deformation classes. It therefore remains to rule out an unbounded sequence of lifted volumes. Suppose, for contradiction, that there is a sequence with

\[
T_i^3\longrightarrow+\infty.
\tag{12}
\]

The marked first blocks belong to a finite collection of finite-type families, so pass to one irreducible smooth stratum containing infinitely many of these numerical classes. The global Fano polarization, exceptional divisors, and strict K3 supply their common marking. Each fixed Cartier multiple of \(T_i\) is ample on at least one fiber, hence on a nonempty Zariski-open subset of that stratum. Over \(\mathbf C\), the countable intersection of these dense open subsets is nonempty. Choose a fiber there.

Thus all \(T_i\) are ample on one fixed smooth threefold \(X\), with one fixed smooth anticanonical K3 \(S\). Their cubic volumes and the restriction intersection numbers are unchanged. This is the same fixed-family passage used in [the fixed-fiber nef-limit argument](k3-fixed-fiber-nef-limit.md); it uses no rank-three property of the cubic form.

Write \(H_i=T_i|_S\) on this fixed fiber. The first center sum \(A\), the class \(J\), and the normal \(n=J-A\) are fixed, whereas

\[
H_i^2=g>0,
\qquad H_in=B,
\qquad (H_i+n)^2=c\ge-2
\tag{13}
\]

are fixed by the opposite local data. Each \(H_i\) is ample. The opposite Fano index divisibility is also preserved: \(H_i/i_2\) is integral on the fiber where it originally occurred, and it is a fixed rational linear combination of the globally marked first classes. Integrality in the K3 cohomology local system is constant on the connected stratum. Hence \(H_i/i_2\) remains an ample integral class on the chosen fiber.

The argument does not require a new opposite Fano embedding or a smooth representative of \(H_i+n\) on this common fiber. The numerical data (13), including \(c\ge-2\), and the preserved index divisibility are precisely the opposite-side inputs of the boundary obstruction.

## Section filtration and nef limit

Take a common positive integer \(q\) such that every

\[
L_i=qT_i
\tag{14}
\]

is an ample Cartier divisor on \(X\). Its restriction square and its intersection with \(n\) are fixed. The [anticanonical section-volume theorem](k3-anticanonical-section-volume.md) states that such ample Cartier divisors have bounded cubic volume if \(-n\) is not pseudoeffective. In view of (12), it follows that

\[
N=-n=A-J\quad\text{is pseudoeffective on }S.
\tag{15}
\]

The restriction map from the first block is injective. Consequently, unbounded \(T_i^3\) forces the coordinates of \(H_i\) to be unbounded in the fixed restriction space. Because \(H_i\) is ample and \(H_i^2=g\), the Hodge index theorem implies

\[
d_i=JH_i\longrightarrow+\infty
\tag{16}
\]

after taking a subsequence. The slice of the positive cone defined by \(Jx=1\) has compact closure. After a further subsequence,

\[
\frac{H_i}{d_i}\longrightarrow f,
\qquad Jf=1,
\qquad f^2=0,
\qquad fn=0.
\tag{17}
\]

The class \(f\) is nef as a limit of positive multiples of ample classes. It is nonzero because \(Jf=1\), and \(fN=0\) by (15)–(17).

Now apply the K3 boundary obstruction with any one of the ample classes \(H_i\). The fixed reduced divisor \(A\), the pseudoeffective \(N\), the numerical opposite data (13), and the nef null class \(f\) satisfy all its assumptions. This contradiction rules out (12).

The lifted cubic volumes are therefore uniformly bounded on every fixed local tuple. The bounded-volume many-plus-one theorem gives finite smoothing deformation classes, and taking the finite union over the local tuples proves the theorem.

## Scope of the advance

This closes the many-plus-one format under (3) and bounded local data, and hence the automatically bounded nonpositive-total-center subcase (4). The proof permits all ranks allowed by the center count. It uses neither an irrational cubic factorization nor a completed threefold minimal-model program.

The argument does not supply local bounds when the first total center square is positive, and it does not give the same root coefficient budget when the opposite side has several centers. Those broader gluing formats, as well as arbitrary projective Calabi–Yau threefolds, remain outside this result.

## Thirty-sixth-batch continuation

The [isolated-center theorem](k3-isolated-center-volume-bound.md) supplies a shorter volume argument and extends the conclusion to any bounded number of opposite disjoint centers with equal exceptional coefficients in a common ample class. Its volume statement only requires reduced \(A\), \(A^2<J^2\), bounded marked local families, injective restriction and fixed restriction data and Cartier denominator; it does not require a sign for the normal square. The gluing application still uses negative normal square to produce the ample lift. The [two-center theorem](k3-two-center-compatible-lift-finiteness.md) and [mass-seven exclusions](k3-mass-seven-integral-exclusion.md) remain useful special arguments. The [fractional equality](k3-fractional-root-equality.md), [root classification below eight](k3-root-mass-below-eight.md) and [nonzero nef-part exclusion](k3-elliptic-root-mass-below-eight.md) are independent refinements; the new volume proof does not depend on their thresholds.
