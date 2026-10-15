# The original MUM finite cluster is constant

Date: 2026-10-16. Batch 35. The finite cluster containing the original positive MUM has both Higgs arrows zero on every component. This strengthens the accepted zero-outer result and the [vanishing of the original MUM operator](period-mum-canonical-quotient.md). The new ingredient is an integral lattice in the two-dimensional symplectic quotient by the canonical MUM line. No bound on the size of the whole stable tree is asserted.

## Statement

Consider an actual polarized sequence of the prescribed ten-puncture representations with unbounded original parameter. Let \(\mathcal C_T\) be the maximal connected cluster of components containing the original MUM marking and joined through exact finite-order nodes. Assume the accepted [canonical finite-cluster theorem](period-finite-cluster-escape.md) and [bounded comparison of frames across finite nodes](period-finite-neck-image.md).

Then every pure limiting component on \(\mathcal C_T\) has

\[
\boxed{\alpha=\beta=0.}
\tag{1}
\]

In particular, every unipotent peripheral operator on these pure component limits is the identity. The statement concerns the limits; exact prelimit node operators can have infinite order on the boundary of the cluster.

## Canonical alternative

Write \(T_j\) for the transported original MUM and

\[
\ell_j=\operatorname{im}(T_j-I)^3.
\]

After a subsequence, the canonical finite-cluster theorem gives an exact invariant canonical Lagrangian plane or an exact invariant canonical line for the entire prelimit cluster group. The plane alternative already makes every limiting component constant by the [real-Lagrangian theorem](period-real-lagrangian-constant.md).

Consider the line alternative. The accepted fixed-vector argument gives \(\alpha=0\) on every component. The [canonical quotient sign theorem](period-mum-canonical-quotient.md#limit-theorem) gives

\[
T_j\longrightarrow I
\tag{2}
\]

in the core normalization of the component carrying \(T\), and therefore in every boundedly related core normalization on \(\mathcal C_T\).

Suppose that some component \(Z\subset\mathcal C_T\) has \(\beta\ne0\). Normalize at a core point of \(Z\). Its pure real local system splits into a unitary outer plane \(U\) and an irreducible nonconstant middle symplectic plane \(M\). Pass to a subsequence with \(\ell_j\to\ell_0\). The invariant limiting line cannot project nontrivially to \(M\), so

\[
\ell_0\subset U,
\qquad
\ell_0^\perp/\ell_0\simeq M.
\tag{3}
\]

Choose real symplectic maps tending to the identity which send \(\ell_j\) to \(\ell_0\). After these bounded changes, all quotient operators act on the fixed symplectic plane

\[
E_0=\ell_0^\perp/\ell_0,
\]

and converge to the middle representation of \(Z\). Equation (2) still holds after this adjustment.

## The quotient lattice

Let \(\Lambda_j\) be the transported integral unimodular symplectic lattice. Its primitive rank-one sublattice on \(\ell_j\) is

\[
L_j=\Lambda_j\cap\ell_j.
\]

The induced lattice

\[
\overline\Lambda_j
=\bigl(\Lambda_j\cap\ell_j^\perp\bigr)/L_j
\subset \ell_j^\perp/\ell_j
\tag{4}
\]

is integral and unimodular for the quotient alternating form. Indeed, extend a primitive generator of \(L_j\) to an integral symplectic basis of \(\Lambda_j\); deleting its hyperbolic pair gives a symplectic basis for (4). Thus, after the bounded alignment above, (4) is a covolume-one symplectic lattice in \(E_0\).

Every exact cluster generator preserves \(L_j\) by a sign and preserves \(\ell_j^\perp\). It consequently induces an integral automorphism of \(\overline\Lambda_j\). This applies to the words from \(Z\) and to the transported original operator \(T_j\).

Because the limiting middle representation of \(Z\) is absolutely irreducible, choose four words whose quotient matrices span \(\operatorname{End}_{\mathbf R}(E_0)\) in the limit. Their actual quotient matrices are bounded and continue to span for sufficiently large \(j\). The [bounded integral-basis lemma](period-carrier-lattice-compactness.md#bounded-integral-basis), now in dimension two, gives uniformly bounded bases for \(\overline\Lambda_j\), with uniformly bounded inverses.

Consequently every convergent bounded integral quotient operator retains its ranks and Jordan blocks. Apply this to \(\overline T_j\). A regular four-dimensional unipotent induces a nonidentity unipotent on its canonical symplectic quotient; in the original coordinates of this family it is exactly

\[
\overline T_n=
\begin{pmatrix}1&0\\1&1\end{pmatrix}.
\tag{5}
\]

Hence \(\operatorname{rank}(\overline T_j-I)=1\) before taking the limit. Equation (2) makes its limiting rank zero. This contradicts rank retention and proves (1).

This argument needs only the quotient lattice to be controlled. It does not assert compactness of the original rank-four lattice in the component frame.

## Consequence for a finite-boundary root

Any finite-boundary root carrying a nonconstant middle variation lies outside \(\mathcal C_T\). Therefore the path from that root to the original MUM must contain an exact infinite-order edge. This applies in particular to the norm-one root obtained from the six-conifold constant side: its semisimplification contains the usual nonconstant two-conifold middle representation.

The conclusion leaves open how an infinite-order collar can connect such a root to \(\mathcal C_T\). It does not compare lattices or flags across that collar.

## Verification scope

The proof uses the already established exact quotient (5), the accepted canonical alternative, and the dimension-independent bounded integral-basis lemma. No previous certificate is rerun, and no numerical sampling is used.
