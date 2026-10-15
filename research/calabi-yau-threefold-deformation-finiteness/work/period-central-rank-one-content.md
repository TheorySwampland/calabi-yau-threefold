# A rank-one second bridge forces growing carrier content

Date: 2026-10-16. Batch 35. Status: an exact arithmetic exclusion for the remaining central relation \(T_nB_4B_5=I\). If the first bridge is opposite a positive regular MUM carrier and the second bridge has rank at most one after removing its scalar semisimple part \(-I\), then the first carrier's cubic content is at least \(4n^2\). An absolutely irreducible limiting carrier cannot retain that growing content.

The calculation permits either sign on the rank-one bridge and also the exact finite matrix \(-I\). It does not assume a common invariant flag or compare frames across an infinite-order collar.

## Signed rank-one insertion

Use \(\omega(v,w)=v^tJw\), polarization \(S=-J\), and the original matrix

\[
T=T_n=
\begin{pmatrix}
1&0&0&-2n\\
0&1&-2n&0\\
0&0&1&0\\
0&1&-2n&1
\end{pmatrix},
\qquad n\ge1.
\tag{1}
\]

Let \(v=(x,y,z,t)^t\in\mathbf Z^4\) be primitive, let \(c\in\mathbf Z\setminus\{0\}\), and put

\[
C=I+cvv^tJ=\tau_v^c,
\qquad P=TC.
\tag{2}
\]

There is no sign restriction on \(c\). Direct calculation gives

\[
\det(P-I)=4cn^2z^2.
\tag{3}
\]

If \(P\) is unipotent, (3) forces \(z=0\). Under that condition,

\[
\operatorname{tr}P=4+cy^2.
\tag{4}
\]

Unipotence then forces \(y=0\). Thus every such unipotent insertion has

\[
v=xe_1+tf_2.
\tag{5}
\]

For these vectors the characteristic polynomial is \((X-1)^4\), and the exact cubic is

\[
\boxed{(P-I)^3=4n^2(1-ct^2)e_1e_1^tJ.}
\tag{6}
\]

Suppose in addition that \(P\) is regular MUM with positive cubic primitive sign. With the convention \(S=-J\), the sign in (6) is the sign of \(1-ct^2\). Hence

\[
1-ct^2\in\mathbf Z_{>0},
\qquad
\mu(P)=4n^2(1-ct^2)\ge4n^2.
\tag{7}
\]

Here \(\mu(P)\) is the gcd of the entries of \((P-I)^3\). Formula (6) has only one nonzero entry, giving the stated exact gcd. For a regular unipotent, \((\log P)^3=(P-I)^3\), so the cubic sign is the same in either convention.

The reversed product \(CT\) is integrally symplectically conjugate to \(TC\), since

\[
C(TC)C^{-1}=CT.
\tag{8}
\]

It has the same cubic content and sign. The omitted case \(c=0\) gives \(P=T\) and \(\mu(P)=4n^2\) directly.

## Every integral rank-one unipotent has this form

Let \(M\in\operatorname{Sp}_4(\mathbf Z)\) be unipotent with \(\operatorname{rank}(M-I)=1\). Choose a primitive integral vector \(v\) on its image line. Because the columns of \(M-I\) are integral multiples of \(v\), write

\[
M-I=vr^t,
\qquad r\in\mathbf Z^4.
\]

Its rank-one image is isotropic, so \((M-I)^tJ(M-I)=0\). The symplectic identity therefore makes \(M-I\) an infinitesimal symplectic operator. This forces \(r^t\) to be a scalar multiple of \(v^tJ\). Since both integral rows are integral and \(v^tJ\) is primitive,

\[
M=I+cvv^tJ
\quad\text{for an integer }c\ne0.
\tag{9}
\]

Thus the insertion calculation covers every nonidentity integral rank-one unipotent, including nonprimitive shear coefficients. The identity is the case \(c=0\).

## Application to the central relation

Suppose an actual sequence has

\[
T_nB_4B_5=I,
\tag{10}
\]

where the first branch sees the inverse node

\[
A_4=B_4^{-1}.
\]

Assume \(A_4\) has characteristic polynomial \((X+1)^4\), and \(-A_4\) is positive regular MUM. This is the actual first-bridge type in the remaining \((C^4,C^5)\) configuration.

Suppose \(B_5\) has characteristic polynomial \((X+1)^4\) and

\[
\operatorname{rank}(-B_5-I)\le1.
\tag{11}
\]

By (9), write \(B_5=-C\) with \(C=\tau_v^c\), allowing \(C=I\). Relation (10) gives

\[
A_4=B_5T_n=-CT_n,
\qquad -A_4=CT_n.
\tag{12}
\]

The unipotent matrix on the right is conjugate to \(T_nC\). Equations (6)–(8) consequently imply

\[
\boxed{
\mu(-A_4)=4n^2(1-ct^2)\ge4n^2,
\qquad 4n^2\text{ divides every entry of }(-A_4-I)^3.
}
\tag{13}
\]

The inequality uses the actual positive cubic sign of the carrier node. The divisor assertion is invariant under all integral transport and marking changes.

## Contradiction on an irreducible carrier

Suppose the first node lies on a component whose normalized limiting representation is absolutely irreducible. Normalize that component in a fixed real symplectic frame. Its peripheral matrix \(A_{4,j}\) is bounded, as are sixteen fixed words \(W_{i,j}\) in its component generators whose limiting matrices span \(\operatorname{End}(\mathbf R^4)\).

Put

\[
K_j=(-A_{4,j}-I)^3.
\]

It is nonzero because the node is actually regular. By (13), each integer

\[
\operatorname{tr}(K_jW_{i,j})
\]

is divisible by \(4n_j^2\). These traces are bounded in the carrier normalization. If \(n_j\to\infty\), they are therefore eventually all zero. The actual sixteen word matrices remain a basis, and the trace pairing is nondegenerate, so \(K_j=0\), a contradiction.

Thus no unbounded-parameter sequence can satisfy (10)–(11) with the stated first carrier. This excludes both the finite second bridge \(B_5=-I\) and a second bridge of rank one, of either sign, without relying on a Hodge divisor count on the second branch.

## Consequence for a retained pure second boundary

Suppose additionally that the second bridge's inverse \(A_5=B_5^{-1}\) lies on an absolutely irreducible pure CY component. The [carrier lattice lemma](period-carrier-lattice-compactness.md#rank-and-jordan-retention) retains the actual Jordan type and primitive sign of this bounded peripheral matrix. Its scalar semisimple part is \(-I\).

The pure CY nilpotent possibilities then give four central-side alternatives:

* \(B_5=-I\).
* A negative rank-one logarithm after removing \(-I\).
* A positive square-zero rank-two logarithm.
* A negative regular MUM logarithm.

The first two are excluded by (13) and the carrier trace argument. The third is excluded by the [positive square-zero bridge theorem](period-positive-squarezero-bridge-exclusion.md). The fourth is excluded by the two-positive-width argument in the [double-bridge theorem](period-double-four-bridge-exclusion.md#consequence-and-verification), applied to the three-ended central cluster with the same scalar semisimple part on both bridges.

Consequently, in the remaining \((C^4,C^5)\) analysis, the C5 boundary component cannot itself be a positive-outer absolutely irreducible carrier. This statement allows further small branches attached to that component. If all positive energy occurs deeper in the C5 branch, its boundary component need not be irreducible; actual Jordan retention there is not supplied by this argument. That residual configuration requires its separate tree and insertion analysis.

## New calculation

The new [certificate](period-central-rank-one-content.py) verifies the signed determinant (3), trace (4), full cubic (6), unipotent characteristic polynomial, reversed-product conjugation, and exact finite case. Only this new certificate is needed:

```sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-central-rank-one-content.py
```
