# The specified six-conifold cut is excluded by its regular attachment

Date: 2026-10-16. Batch 37. Under the hypotheses of the [six-root reduction](period-six-root-reduction.md), the actual constant six-conifold cut cannot occur in an escaping polarized period degeneration. The retained regular collar estimate removes the last case of that reduction, including permitted zero-outer subdivisions of its positive five-conifold branch.

This conclusion concerns that specified actual cut. It does not assert that every escaping sequence contains the cut, classify other six-conifold selections, or identify the surviving general five-conifold Hurwitz orbit.

## The accepted reduction and its remaining edge

The [actual cut](period-six-constant-carrier.md#an-actual-constant-six-conifold-cut) has the six-side tuple

\[
(W,D,R,S,U,V,F),\qquad F=(WD)^{-1},
\qquad F^6=I,
\qquad \chi_F(X)=(X-1)^2\Phi_6(X).
\tag{1}
\]

Its complementary branch contains the original MUM and three original conifolds. The batch-35 reduction already excludes a positive root adjacent to \(F\). Every remaining case has the zero-outer three-point root

\[
Y=(F,\tau_a,Q^{-1}),\qquad Q=F\tau_a,
\tag{2}
\]

and a five-conifold branch on the other side of \(Q\).

The component \(Z\) of that branch adjacent to \(Q\) carries all outer energy one and is absolutely irreducible. Its proper children have zero outer energy, so their possible presence does not move the positive carrier away from this edge. The exact boundary satisfies

\[
(Q-I)^4=0,\qquad (Q-I)^3=a_Ea_E^tJ\ne0.
\tag{3}
\]

Thus \(Q\) is positive regular MUM. The carrier lattice theorem retains its regular type in the pure normalization at \(Z\). In particular, after passing to the convergent subsequence supplied by the component construction, the endpoint logarithms converge to a nonzero positive regular nilpotent. This is exactly the retained-end hypothesis of the [regular collar theorem](period-anchored-regular-collar.md#statement-and-orientation).

## The root cannot lose the opposite cusp

The [remaining-boundary calculation](period-six-zero-root-mixed-exclusion.md#remaining-boundary) makes the opposite cusp explicit. On the irreducible middle quotient of \(Y\), the three peripheral matrices in the order (2) are

\[
\left(
\begin{pmatrix}1&-1\\1&0\end{pmatrix},
\begin{pmatrix}1&1\\0&1\end{pmatrix},
\begin{pmatrix}1&0\\-1&1\end{pmatrix}
\right).
\tag{4}
\]

The last matrix is a nonidentity positive rank-one transvection. Its logarithm is

\[
\begin{pmatrix}0&0\\-1&0\end{pmatrix}\ne0.
\tag{5}
\]

There is also a direct argument that does not require transporting this quotient or its basis into the limiting normalization. Normalize the actual three-point root at a fixed interior flag. The peripheral matrices are bounded, since they are represented by fixed-length loops on this component, and have convergent subsequences

\[
F_j\longrightarrow F_\infty,\qquad
\tau_{a,j}\longrightarrow C_\infty,\qquad
Q_j^{-1}\longrightarrow R_\infty.
\]

Their relation and characteristic polynomials give

\[
F_\infty C_\infty R_\infty=I,
\qquad
\chi_{F_\infty}(X)=(X-1)^2\Phi_6(X),
\qquad
\chi_{C_\infty}(X)=(X-1)^4.
\tag{6}
\]

If \(R_\infty=I\), then \(C_\infty=F_\infty^{-1}\). This contradicts (6), since inversion preserves the finite order-six eigenvalue pair of \(F_\infty\), whereas \(C_\infty\) is unipotent. Therefore

\[
\boxed{R_\infty\ne I.}
\tag{7}
\]

In particular this boundary cannot disappear even if the original conifold itself loses rank. The three-point relation and the retained finite spectrum already prevent that possibility.

## The collar gives the contradiction

Let \(L_j\to\infty\) be the conformal lengths of the degenerating annuli at the edge between \(Z\) and \(Y\), and set \(N_j=\log Q_j\), oriented from \(Z\). The retained regular end at \(Z\) gives

\[
\|N_j\|_{h_{Y,j}}
\le \frac{C(\log L_j)^K}{L_j}\longrightarrow0
\tag{8}
\]

at a fixed cutoff on \(Y\). A fixed additional path into its component core changes only the comparison constant. Its oriented peripheral operator is \(Q_j^{-1}=\exp(-N_j)\), so (8) implies

\[
R_\infty=I,
\tag{9}
\]

contradicting (7), or equivalently the nonzero middle cusp (5).

The six-root reduction excludes all other cases: a positive boundary root is excluded by its finite attachment, and the mixed order-six boundary of a zero-outer root is excluded by the earlier mixed collar theorem. The remaining regular attachment is now excluded by (8). Consequently the entire specified actual six-conifold cut is impossible in the escaping degeneration covered by that reduction. Further zero-outer subdivisions on the five-conifold side do not affect its retained regular endpoint at \(Z\).

No information about the infinite-order path farther into the complementary three-conifold–MUM branch is needed for this final contradiction. No certificate is rerun: the exact root matrices and the subdivision reduction are accepted inputs, and (6)–(9) are the new application of the actual collar estimate.
