# A finite TC3 attachment needs no middle-energy hypothesis

Date: 2026-10-16. Batch 35. The [batch-34 TC3 attachment exclusion](period-six-carrier-attachment-exclusion.md) extends to a subdivided H6 side whenever its component adjacent to the finite edge is absolutely irreducible. In particular, a positive outer root with nonzero middle arrow is excluded independently of the number of original conifolds retained on that root. No value of its middle Hodge degree is assumed.

The only new step is a classification of the residual four-point TC2 branch without its former middle-degree hypothesis. The exact finite-root calculation, lattice retention, original-MUM disappearance, and mixed-node obstruction are accepted inputs from batch 34.

## Statement

Consider an unbounded-parameter stable sequence of the actual ten-puncture family. Suppose a component \(Y\) is joined through the exact finite edge

\[
F=(WD)^{-1},\qquad
\chi_F(X)=(X-1)^2\Phi_6(X)
\tag{1}
\]

to a branch containing the original MUM \(T_n\) and exactly three original positive conifolds. Suppose:

* The limiting representation on \(Y\) is absolutely irreducible.
* Every component of the complementary \(TC^3\) branch has zero outer arrow.
* Its boundary top character, and therefore the matched top character on \(Y\), is one.

Then this configuration is impossible as \(n\to\infty\).

All three hypotheses are local to this finite attachment. The conclusion is unaffected by further subdivisions on the other side of \(Y\), including zero-outer two- and three-conifold children. The statement does not address a zero-outer H6 root with a positive carrier beyond an infinite-order edge.

## Hodge data needed on a positive H6 root

If the H6 boundary root is positive outer and all its proper children have zero outer arrow, it carries total top degree

\[
a=1.
\tag{2}
\]

Its top character is one at \(F\) and at each retained original conifold. A zero-outer child has external flat top Chern holonomy one; no identification of that holonomy with the opposite carrier's weight at an arbitrary mixed node is required here. The finite edge in (1) has middle weight \(1/6\), with its inverse \(K=WD\) having middle weight \(5/6\).

This signed assertion is independent of the unsplit degree calculation. On the finite plane in the ordered basis \((w,d)\),

\[
J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\quad S_2=-J_2,\quad
K=\begin{pmatrix}0&1\\-1&1\end{pmatrix}.
\]

The vector \(z=(1,e^{-\pi i/3})^t\) satisfies

\[
iS_2(z,\bar z)>0,\qquad
Kz=e^{-\pi i/3}z,\qquad
Fz=e^{\pi i/3}z.
\tag{3}
\]

The top character one places the entire real outer pair in \(\ker(F-I)\), leaving this nontrivial plane for the middle Hodge pair. Thus (3) fixes the indicated weights.

Writing \(\eta_e\) for the middle weight at each small child node, the root middle degree is only

\[
b_Y=\deg M_Y+\frac16+\sum_e\eta_e.
\tag{4}
\]

The former value \(13/6\) is not imposed. Neither (4) nor an enumeration of the \(\eta_e\) is used below.

For completeness, if both Higgs arrows \(\alpha,\beta\) are nonzero, \(Y\) is absolutely irreducible without needing a retained original conifold. Polarization makes the third arrow nonzero. At a generic point the Higgs field evaluated on a tangent vector is a single regular nilpotent Jordan block \(N\). A nontrivial decomposition of the semisimple complex local system would, under the accepted tame polystable correspondence, give a nontrivial Higgs idempotent commuting with \(N\). Its centralizer is \(\mathbf C[N]\), whose only idempotents are zero and one. This is a contradiction.

The new [constant original-MUM finite-cluster theorem](period-mum-finite-cluster-constant.md) supplies the needed exclusion of a positive \(\beta=0\) root. The constant original-MUM component contributes at least one to the [global defect of two](period-global-carrier-budget.md#a-global-defect-of-two), while a positive \(\beta=0\) component contributes \(\kappa+2a>1\). These two contributions cannot coexist. This new argument applies to the present H6 configuration without borrowing a result restricted to another global branch partition.

## The finite-root reduction is unchanged

Let \(Z\) be the component on the \(TC^3\) side adjacent to \(K\). The [carrier lattice lemma](period-carrier-lattice-compactness.md#application-to-a-carrier-and-a-finite-cluster) applies in the common finite-cluster frame containing \(Y\) and \(Z\). It retains the exact ranks, Jordan types and primitive signs of their peripheral matrices.

If \(Z\) carries \(T_n\), the carrier belongs to the original MUM finite cluster, contradicting its accepted zero-outer theorem. Otherwise the child containing \(T_n\) contains one or two conifolds. It cannot contain none or all three, by stability. A one-conifold MUM child is excluded by the [retained-rank argument](period-carrier-lattice-compactness.md#exclusion-of-a-one-conifold-mum-child-at-a-finite-root). Consequently

\[
Z=(K,C,L),\qquad L=(KC)^{-1},
\tag{5}
\]

and the detached branch is \(TC^2\).

The exact finite-root calculation places the original conifold vector in the unimodular finite plane. Its integral coordinates satisfy

\[
Q(x,y)=x^2-xy+y^2\in\{1,3\}.
\]

For \(Q=1\), \(L\) is identity on the outer plane and has exact finite order four on the middle plane. The finite cluster therefore reaches the boundary component of the remaining \(TC^2\) branch. That component either carries \(T_n\), or detaches a one-conifold MUM child. The same two obstructions exclude both alternatives.

For \(Q=3\), a constant symplectic normalization gives

\[
L=I_E\oplus(-\tau_d^3),\qquad
B=L^{-1}=I_E\oplus(-\tau_d^{-3}).
\tag{6}
\]

Thus \(B^2\) has a nonzero negative rank-one logarithm. Its top character is one. On the adjacent zero-outer component of the \(TC^2\) branch, the negative-eigenvalue primary plane is therefore the middle plane. Its logarithm must vanish in the pure polarized limit, by the conifold-sign argument. Hence

\[
B_\infty=I_U\oplus(-I_M).
\tag{7}
\]

This uses neither the middle degree of \(Y\) nor the total middle degree of the \(TC^2\) branch.

## A residual TC2 lemma without an energy hypothesis

Assume a zero-outer \(TC^2\) branch has the exact external boundary (6), the boundary limit (7), and the original-MUM limit theorem \(T_n\to I\) on its own component. There is no hypothesis on its middle degree.

A stable genus-zero branch with four external markings has either one component, or two components separated into two pairs of markings. These are all possibilities.

### One component

On this component \(T_\infty=I\). The outer characters at the original conifolds are one. On the middle plane, each original conifold limit is a unipotent \(U_i\), possibly the identity, so \(\operatorname{tr}U_i=2\). The peripheral relation and (7) give

\[
U_1U_2=-I.
\tag{8}
\]

But (8) implies \(U_2=-U_1^{-1}\), whose trace is \(-2\). This is a contradiction. The argument includes disappearing original conifolds and does not require a positive middle degree.

### A component carrying T and one conifold

Suppose the internal edge separates \((T,C_1)\) from \((B,C_2)\). On the first component \(T_\infty=I\), so the two other limits are inverse. If the conifold limit were nonidentity, it would be positive rank-one unipotent and the node would have its forbidden negative inverse. Hence both limits are identity.

The exact characteristic polynomial at that internal edge is consequently eventually \((X-1)^4\): its integral coefficients converge to those of the identity, and hence stabilize. On the second component, however, the middle relation has a scalar \(-I\) boundary and a unipotent conifold. Its internal node has middle characteristic polynomial \((X+1)^2\), and its outer pair is identity. The full limiting polynomial there is

\[
(X-1)^2(X+1)^2,
\]

contradicting the common exact characteristic polynomial. This eliminates both choices of the conifold accompanying \(T\).

### A component carrying T and the external boundary

The only remaining topology separates \((T,B)\) from \((C_1,C_2)\). On the first component \(T_\infty=I\), so the two node limits are inverse and both equal the involution (7). Its image is finite cyclic; the pure variation is constant.

Write the exact tuple on that component as

\[
T_nBX=I.
\tag{9}
\]

The second boundary \(X\) is the actual product of the two positive conifolds. Its characteristic polynomial is \((z-1)^2(z+1)^2\). The positive-pair trace formula forces the absolute vanishing pairing to be two. The pair spans a symplectic plane, \(X\) is identity on its complement, and \(X^2\) has nonzero negative rank-one logarithm. Thus both \(B\) and \(X\) have exactly the mixed negative type in the [two mixed-node ghost obstruction](period-two-mixed-ghost-exclusion.md#statement-and-orientation).

The original-MUM finite-cluster theorem supplies the exact invariant canonical line or Lagrangian plane for the group of (9). That obstruction therefore excludes (9). This last step is a relation among exact matrices; it does not transfer either limiting logarithm across an infinite collar.

All possible four-point branch topologies have now been excluded.

## Consequence and scope

The residual \(TC^2\) argument removes the only middle-energy dependence from the batch-34 finite attachment theorem. The positive H6 root may have fewer retained original conifolds and an unspecified middle degree. Once its middle arrow is nonzero, its absolute irreducibility provides the same finite-cluster lattice anchor, and the complementary \(TC^3\) tree remains impossible.

This does not exclude zero-outer H6 roots carrying a positive branch elsewhere, and does not establish a global marked-cut reduction. It supplies the positive-root case needed for the H6-side subdivision analysis.

The new [small algebra certificate](period-tc3-attachment-without-energy.py) checks the signed finite eigenline, the scalar-negative unipotent obstruction, and the regular-nilpotent idempotent equations used here. It does not rerun a previous certificate.
