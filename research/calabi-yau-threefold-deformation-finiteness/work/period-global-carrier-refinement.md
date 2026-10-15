# The remaining four-plus-five carrier must use the MUM row

Date: 2026-10-16. Batch 34. The new disappearance theorem for the original MUM makes the central component of every four-plus-five configuration constant. Its exact canonical flag then excludes the two non-MUM four-conifold rows. Together with the double-four exclusion, the global remaining list is a single positive conifold branch of size five through eight, or a four-plus-five configuration whose four-conifold carrier has the regular MUM boundary after a double cover. This is a necessary reduction, not a construction or a bound on the original parameter.

## The central component is constant

Use the [global carrier budget](period-global-carrier-budget.md#the-four-plus-five-branch-case). In a \((C^4,C^5)\) configuration the maximal finite-edge cluster containing the original MUM consists of one three-point component. Its exact peripheral tuple can be written

\[
(T_n,B_4,B_5),\qquad T_nB_4B_5=I.
\tag{1}
\]

Here \(B_i\) is the monodromy seen from this central component; the conifold branch sees \(B_i^{-1}\). All matrices are expressed in one integral symplectic marking. An integral conjugation puts \(T_n\) in its original form.

The [canonical quotient theorem](period-mum-canonical-quotient.md#limit-theorem) gives \(T_\infty=I\) in the central pure component limit. Its other two monodromies are therefore inverse. This representation is cyclic and semisimple. Its generator is consequently semisimple, and its quasi-unipotent eigenvalues make it finite order. The fixed-part theorem after a finite cover makes the component constant. In the notation of the earlier budget,

\[
\boxed{b_0=0.}
\tag{2}
\]

In particular, the three initially possible C4 rows would give the exact branch budgets

| C4 boundary polynomial | \(A_5\) | \(b_5\) |
| --- | ---: | ---: |
| \(\Phi_4^2\) | \(3/4\) | \(7/4\) |
| \(\Phi_2^2\Phi_6\) | \(5/6\) | \(3/2\) |
| \(\Phi_2^4\) | \(1/2\) | \(3/2\) |

The first two rows are excluded below. Also, the [global defect of two](period-global-carrier-budget.md#a-global-defect-of-two) prohibits a constant component from coexisting with a positive-outer component whose middle arrow vanishes. Thus every positive-outer component of the C5 branch in this configuration is absolutely irreducible.

## Exact characteristic polynomials at the central component

The C4 branch is its unsplit irreducible carrier, so the [lattice retention lemma](period-carrier-lattice-compactness.md#rank-and-jordan-retention) retains the actual node's Jordan type and primitive sign there. The central normalization may lose its nilpotent part across the intervening infinite-order collar. We do not transfer its Jordan blocks across that collar.

Nevertheless, characteristic polynomials are conjugacy invariant. Their integral coefficients converge in the central normalization and are therefore eventually constant. Since the central limits satisfy \(B_{5,\infty}=B_{4,\infty}^{-1}\), it follows that

\[
\boxed{\chi_{B_5}=\chi_{B_4^{-1}}=\chi_{B_4}}
\tag{3}
\]

for all sufficiently large indices in the sequence. The last equality uses the reciprocal symplectic characteristic polynomial. Equation (3) concerns the exact matrices, even if their nilpotent blocks disappear on the constant component.

The [isotropic-orbit theorem](period-finite-cluster-escape.md#isotropic-orbit-theorem) also supplies an exact common invariant subspace for the central group. Since it contains the original regular MUM, that subspace is either

\[
\ell=\ker(T_n-I)=\mathbf R e_1
\quad\text{or}\quad
P=\ker(T_n-I)^2.
\tag{4}
\]

The first is its canonical line; the second is its canonical real Lagrangian plane. On \(\ell^\perp/\ell\), the exact original MUM induces the nonidentity negative unit transvection. Its restriction to \(P\) is also a nonidentity unipotent.

## An elliptic trace obstruction

Let \(A\in\operatorname{SL}_2(\mathbf R)\) have no real eigenline, and let \(U=I+N\ne I\) be unipotent. Then

\[
\operatorname{tr}(A^{-1}U)\ne\operatorname{tr}(A^{-1}).
\tag{5}
\]

Choose a nondegenerate area form \(\eta\) on the real plane. Write the rank-one nilpotent as \(N=c\,v\eta(v,{\cdot})\), where \(c\ne0\) and \(v\ne0\). The difference in (5) is

\[
\operatorname{tr}(A^{-1}N)=c\,\eta(v,A^{-1}v).
\tag{6}
\]

If this vanished, \(A^{-1}v\) would be a real multiple of \(v\), contradicting the absence of a real eigenline. In particular, two real elliptic matrices of equal trace cannot have a nonidentity unipotent product of trace two: writing \(AC=U\) would give \(C=A^{-1}U\), whereas \(\operatorname{tr}C=\operatorname{tr}A=\operatorname{tr}A^{-1}\).

When the plane is the Lagrangian \(P\), the area form here is an auxiliary form on \(P\); it is not the ambient symplectic form, whose restriction to \(P\) is zero.

## Exclude the fourth-root row

Suppose \(\chi_{B_4}=\Phi_4^2\). There is no real eigenvalue, so the line alternative in (4) is impossible. Both nodes preserve the real plane \(P\). Their restrictions are real two-dimensional matrices with eigenvalues \(i,-i\), hence determinant one and trace zero. The eigenvalues are distinct on this plane, even though each full four-dimensional operator may have nontrivial Jordan blocks.

Restricting (1) to \(P\) gives

\[
B_4|_P\,B_5|_P=(T_n|_P)^{-1}.
\tag{7}
\]

The right side is a nonidentity unipotent; the two factors on the left are real elliptic matrices of equal trace zero. This contradicts (5). Thus the \(\Phi_4^2\) row cannot occur.

## Exclude the mixed sixth-root row

Suppose \(\chi_{B_4}=\Phi_2^2\Phi_6\). Its real primary decomposition is

\[
V=E_-\mathbin{\perp}E_6,
\tag{8}
\]

where both summands are nondegenerate symplectic planes, the first has eigenvalue \(-1\), and the second has a conjugate primitive sixth-root pair. Every invariant real subspace splits according to (8), because the primary projectors are real polynomials in the matrix.

There is no invariant real Lagrangian plane: its intersection with either symplectic primary plane would have dimension at most one, while \(E_6\) has no invariant real line. Consequently (4) must supply the line \(\ell\). It lies in \(E_-\), and \(B_4\) acts on it by \(-1\). Equation (1), together with \(T_n|_\ell=1\), gives \(B_5|_\ell=-1\) as well.

For either matrix the symplectic quotient \(\ell^\perp/\ell\) removes the \(-1\) primary plane and has the two sixth-root eigenvalues. The induced matrices are therefore real elliptic matrices of determinant one and trace one. On this quotient, (1) again expresses the nonidentity unipotent \(\overline T_n^{-1}\) as their product. This contradicts (5), and excludes the mixed sixth-root row.

## Remaining scope

The only surviving four-plus-five row is therefore

\[
\boxed{
\chi_{B_4}=\Phi_2^4,\qquad
(a_4,b_4)=(1/2,3/2),\qquad
(A_5,b_5)=(1/2,3/2).
}
\tag{9}
\]

The central component is constant, \(\chi_{B_5}=\Phi_2^4\), and every positive-outer component in the C5 branch is absolutely irreducible. The C5 branch may have further components; neither its boundary Jordan type nor its internal tree is classified here.

Combining this with the [double-four exclusion](period-double-four-bridge-exclusion.md) leaves

\[
\boxed{
\begin{array}{ll}
\text{one positive branch:}&C^k,\quad5\le k\le8,\\
\text{two positive branches:}&(C^4,C^5)\text{ with the data in (9).}
\end{array}}
\tag{10}
\]

These are branches outside the original MUM's maximal cluster of exact finite-order edges. The new [TC3 exclusion](period-tc2-positive-mum.md#consequence-for-the-remaining-branch) and [unsplit H6 attachment exclusion](period-six-carrier-attachment-exclusion.md) give additional local restrictions on marked cuts, but do not identify those cuts with the branches in (10). In particular, the unsplit H6 theorem does not classify the H6 side's own further subdivision. No global parameter bound or geometric CY realization follows from this remaining list.

## Thirty-fifth-batch continuation

The [finite MUM cluster](period-mum-finite-cluster-constant.md) is now entirely constant. The [four-plus-five theorem](period-c4-c5-chain-exclusion.md) excludes every subdivision of the remaining C4+C5 configuration using actual central signed Jordan types and the complete small-child table. Thus the [global reduction](period-single-carrier-global-reduction.md) leaves one positive C5–C8 branch in exactly eight positions relative to the constant MUM cluster; a positive branch may still contain several positive components. A separate [six-carrier reduction](period-six-root-reduction.md) treats subdivisions of the specified actual C6 cut and leaves a zero-root-to-C5 attachment. No global parameter bound or common limiting collar frame is inferred.
