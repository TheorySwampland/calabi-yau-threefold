# Zero charge and affine compatibility

The subsequent [projective smoothing obstruction](smoothing-obstruction.md) proves \(r\le8\) without the global toric-degeneration hypothesis, using the marked node-parameter and effective-cycle arguments. The original restricted proof below is retained as an input and comparison.

## Status

The [local classification](smoothing-zero-local.md) identifies zero-charge algebraic \(E_n\) smoothings analytically as full-boundary toric monomial germs. This note isolates the further compatibility needed to recover the unit-tetrahedron affine argument from those transverse germs. It proves a conditional shear-cancellation statement. It does not establish that arbitrary projective smoothings satisfy its identification hypothesis, and it gives no unconditional bound on \(r\).

Two-dimensional quotient fans alone do not determine the complete three-dimensional monodromy. There is an additional shear with values in the tangent line of an edge. A multiplicative compatibility identity for the node coefficients removes precisely that shear.

## Edge calculation

Fix an edge \(e=\{p,q\}\) with cyclically ordered quotient-fan rays

\[
v_1,\ldots,v_m\in N\simeq\mathbf Z^2,
\qquad
v_{i-1}+v_{i+1}=a_i v_i.
\tag{1}
\]

The fan is smooth and complete; indices are cyclic. Let \(A\) be the symmetric cyclic matrix

\[
(Ah)_i=h_{i-1}+h_{i+1}-a_i h_i.
\tag{2}
\]

Its kernel has dimension two and is

\[
\ker A
=\{(\langle\ell,v_i\rangle)_i:\ell\in N^*_{\mathbf Q}\}.
\tag{3}
\]

Indeed, (1) supplies these two independent solutions, while the recurrence determines any solution from two consecutive entries.

Suppose the proposed three-dimensional wall relations have the form

\[
u_{i-1}+u_{i+1}=a_i u_i+b_i E,
\tag{4}
\]

where \(E\) is the primitive tangent vector along \(e\), and \(u_i\) projects to \(v_i\). Writing \(u_i=(v_i,h_i)\), these relations are equivalent to

\[
Ah=b.
\]

By symmetry of \(A\), such heights exist exactly when

\[
\boxed{\sum_i b_i v_i=0.}
\tag{5}
\]

Integral \(b_i\) admit integral heights whenever (5) holds: start with a rational solution, subtract a solution in (3) to make two consecutive heights zero, and use the integral recurrence. These heights provide a single consistent three-dimensional fan chart along the interior of \(e\). Thus (5) eliminates the full shear, not merely its two-dimensional quotient.

The condition is additional. For the three-ray fan of \(\mathbf P^2\), every \(a_i=-1\), so \(A\) is the all-ones matrix and \(b\) must be constant. The choice \(b=(1,0,0)\) has the same quotient fan but fails (5). This is a calculation showing insufficiency of quotient-fan data, not a counterexample arising from an actual smoothing.

## Multiplicative condition

Let \(w=X_q/X_p\) be the coordinate on the open coordinate edge. Suppose the leading node coefficients, after extracting their transverse powers, satisfy

\[
q_i(w)=\lambda_{i-1}(w)\lambda_{i+1}(w)\lambda_i(w)^{-a_i}
\tag{6}
\]

over a field extension of \(\mathbf C(w)\). Reversing the convention replaces the right side by its inverse and has no effect on the conclusion. From (3) and (6),

\[
\prod_i q_i(w)^{\langle\ell,v_i\rangle}=1
\qquad(\ell\in N^*).
\tag{7}
\]

If \(q_i(w)=c_iw^{b_i}\), taking the valuation at \(w=0\) in (7) gives (5). In particular, no toric model at that endpoint is used: the identity of rational functions is known on the open edge, and its valuation supplies the required integer relation.

Here is the expected projective interpretation. The double plane indexed by \(\tau_i=\{p,q,r_i\}\) has a rational leading node parameter in \(\mathcal O_{\mathbf P^2}(2)\). If its divisor is supported on the three coordinate lines, write its homogeneous expression as

\[
c_iX_p^{\alpha_{i,p}}X_q^{\alpha_{i,q}}X_{r_i}^{\alpha_{i,r_i}},
\qquad
\alpha_{i,p}+\alpha_{i,q}+\alpha_{i,r_i}=2.
\tag{8}
\]

The identification needed for the edge calculation is

\[
\alpha_{i,r_i}=a_i,\qquad b_i=\alpha_{i,q}.
\tag{9}
\]

On the patch \(X_p=1\), extracting the transverse factor \(z_i^{a_i}\) then leaves precisely \(q_i(w)=c_iw^{b_i}\). Equations (6)–(9) would therefore remove the invisible shear.

## Remaining identification

The unresolved step is to prove that the actual smoothing supplies the coefficients and marked identifications used above, including when the generic node equations have different positive orders in \(t\).

More explicitly, one needs a rational leading node parameter on every double plane, its interpretation in \(\mathcal O(2)\), and a proof that a transverse toric chart changes its lowest transverse coefficient by exactly the monomial rule (6). The central normal first jet of a component-preserving isomorphism is diagonal: preserving the two conductor axes on each normalization plane forces \(x_i\mapsto\lambda_i x_i\) to first order. This supports the proposed rule but does not itself prove that the intrinsic higher-order deformation parameter obeys it. Possible choices in eliminating lower-order deformation terms must also be controlled.

A relevant primary framework is [Corti–Ruddat, *How to Make Log Structures*](https://arxiv.org/pdf/2312.13867). Definition 2.12 requires coherent ghost-monoid data, complete fans and marked generic formal models. Definition 2.16 imposes Cartier conditions on associated divisor extensions. Under those hypotheses, Corollary 3.7 constructs the joint line-bundle identity, and Definition 3.9 and Theorem 4.3 express the multiplicative compatibility of actual log sections at the generic joint. This is the invariant version of (7).

Deleting the coordinate vertices removes explicit three-dimensional vertex-fan requirements, but it does not automatically produce the coherent ghost data or identify the degeneration's node parameters with the relevant log sections. Thus this source identifies the needed theorem and hypotheses; it does not presently complete the bridge from the established transverse slices.

## Role of the vertex

If the preceding coefficient identification and shear cancellation were established throughout a charge-free block, the lack of charts at isolated coordinate vertices would not obstruct the parity developing-map argument.

When the three face coefficients sum to two, they define an integral affine transition across the corresponding unit triangular face. Condition (5) makes these transitions consistent around each interior edge. The quotient fan gives a genuine local chart there. Consequently the block's open three-ball with its finitely many interior vertices removed has an integral affine structure. This punctured open ball is simply connected, so it has a developing map.

That map is affine on every tetrahedron and extends to its vertices. Extensions agree across shared interior faces; connectedness of each face link makes their values agree at all common edges and vertices, including boundary ones. Normalizing one tetrahedron makes all developed vertex positions integral and all edge displacements primitive. The modulo-two complete-graph argument in [smoothing-affine.md](smoothing-affine.md#primitive-edge-parity) would then apply. This only needs a consistent cellwise developing map; an independent affine-removability theorem at each vertex is unnecessary.

The present bottleneck is therefore the marked node-parameter/log-section identification, rather than an additional unexplained shear after (7), or the final treatment of isolated vertices.
