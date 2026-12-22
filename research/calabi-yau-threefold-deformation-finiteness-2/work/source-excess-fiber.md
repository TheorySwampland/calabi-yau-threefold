# The excess term in a transposed divisorial fiber

Date: 2026-10-28. Status: exploratory deduction, awaiting independent review. This note continues [source-point-object.md](source-point-object.md) without changing its frozen second-batch statement. It removes that note's integrality and proper-residual-intersection assumptions from the nonpencil degree argument, provided the tangent map has two-dimensional image on every reduced divisorial component.

## Statement

Retain the actual bounded-parameter ideal-kernel setting of the [pinned source theorem][source]. At a noncommon nonflat source point \(x\), write

\[
0\longrightarrow T\longrightarrow A_x
\longrightarrow I_C(-S)\longrightarrow0,
\qquad
T=\omega_S\otimes\lambda_S^{-1}.
\tag{E1}
\]

Here \(S\) is the full effective Cartier divisorial fiber, allowing reducibility and multiplicity, \(C\) is the residual locally complete-intersection curve, and \(\lambda_S=s_S^*\omega_{\mathcal Z/Y}\) is nef on \(S\). Ordinary transposed curves have polynomial \(dn-b\), with \(d\le K\) and \(1\le b\le49\), in the fixed parameter polarization \(H\).

Set \(\mathcal A=T^{-1}=\lambda_S\otimes\omega_S^{-1}\). The source gradients and the conormal map to \(S\) define a linear map

\[
k:T_xX\longrightarrow H^0(S,\mathcal A),
\qquad V=\operatorname{im}k.
\tag{E2}
\]

Unlike an exact conormal sequence on \(S\), this map is defined even when residual components lie in \(S\): locally it is the determinant of the residual equations and their source derivatives. Its dimension is at most three.

**Theorem.** Suppose the rational map induced by \(V\) has two-dimensional image on every irreducible component of \(S_{\mathrm{red}}\). Then

\[
\boxed{\qquad H^2S\le K^2.\qquad}
\tag{E3}
\]

All such transformed point objects \(A_x\) form a bounded family relative to the original bounded parameter family \((Y,H)\). There is no proper-intersection assumption on \(C\), and no reduction, normality, or irreducibility assumption on \(S\).

Thus an unbounded sequence of noncommon point objects must contain a reduced divisorial component on which the actual first-order tangent system has image of dimension at most one. This is an obstruction in the actual kernel geometry. It does not assert that every such component is unbounded or that any such sequence exists.

## The flat limit retains a colon term

Locally on \(Y\), write the two incidence equations restricted at \(x\) as

\[
ha,\quad hb,
\qquad S=(h),\qquad I_C=(a,b).
\tag{E4}
\]

The residual pair has height two where it is nontrivial. Move the source point along an arc with parameter \(t\) and tangent vector \(v\). The equations become

\[
f_t=ha+t\alpha_t,\qquad
g_t=hb+t\beta_t.
\tag{E5}
\]

The local representative of \(k_v\) is \(k=a\beta_0-b\alpha_0\), restricted to \(S\). Choose \(v\) so that this section is a nonzerodivisor on \(S\). Such a vector exists under the theorem's hypotheses: each reduced component has a nonzero restricted system, and avoiding finitely many linear subspaces avoids identically zero restrictions on all components. Since \(S\) is Cartier in a smooth variety, it has no embedded associated primes.

The section cuts out an effective Cartier curve \(A\subset S\). The actual flat limit of ordinary transposed curves has local ideal

\[
I_\Gamma=(ha,hb,k).
\tag{E6}
\]

Indeed, (E6) is the specialization of the maximal-minor ideal of

\[
\begin{pmatrix}a&-\alpha_t\\b&-\beta_t\\t&h\end{pmatrix}.
\tag{E7}
\]

For \(t\ne0\) this ideal equals \((f_t,g_t)\). At \(t=0\) its support is the union of the curve \(C\) and the Cartier curve \(A\) on \(S\). The ideal has grade two, so Hilbert–Burch gives a Cohen–Macaulay quotient; the total quotient has \(t\) a nonzerodivisor. It is therefore the flat closure. In particular

\[
P_\Gamma(n)=dn-b.
\tag{E8}
\]

When a component of \(C\) lies in \(S\), one must not replace (E6) by the scheme union. Put

\[
J=(I_C:h).
\]

Since \(k\in I_C\),

\[
I_{C\cup A}=I_C\cap(h,k)=hJ+(k).
\tag{E9}
\]

Regularity of \(k\) modulo \(h\) implies \((h)\cap(k)=(hk)\), even when \(h\) has several prime factors or repeated factors. Hence

\[
\frac{I_{C\cup A}}{I_\Gamma}
\simeq\frac{hJ}{hI_C}
\simeq (J/I_C)(-S).
\tag{E10}
\]

The last twist is essential globally. Define

\[
\mathcal K=\ker\bigl(\mathcal O_C(-S)
\xrightarrow{h}\mathcal O_C\bigr).
\tag{E11}
\]

The local calculation glues canonically and gives

\[
0\longrightarrow\mathcal K\longrightarrow\mathcal O_\Gamma
\longrightarrow\mathcal O_{C\cup A}\longrightarrow0.
\tag{E12}
\]

This is the excess term supported on the contained residual part. It is part of the actual flat limit, not an error that can be discarded by taking a reduced support.

## The Euler identity survives

Let \(D=C\cap S\), which is allowed to be one-dimensional. The multiplication sequence is

\[
0\to\mathcal K\to\mathcal O_C(-S)
\to\mathcal O_C\to\mathcal O_D\to0.
\tag{E13}
\]

For every integer \(n\), curve Riemann–Roch yields

\[
\chi(\mathcal K(nH))
=\chi(\mathcal O_D(nH))-S\cdot C.
\tag{E14}
\]

Also \(C\cap A=D\), because the local lift \(k\) belongs to \(I_C\). Combining (E12), (E14), and the union sequence gives the polynomial identity

\[
\boxed{\quad
P_\Gamma(n)=P_C(n)+P_A(n)-S\cdot C.
\quad}
\tag{E15}
\]

Therefore

\[
H\cdot C+H\cdot A=d\le K,
\qquad
-b=\chi(\mathcal O_C)+\chi(\mathcal O_A)-S\cdot C.
\tag{E16}
\]

These are the same numerical identities obtained from a proper union, but their validity here requires the excess sheaf \(\mathcal K\).

The actual nodal geometry controls the signs. Adjunction gives

\[
\omega_A\simeq\lambda_S|_A.
\tag{E17}
\]

For the section \(s_C:C\to\mathcal Z\), put \(\lambda_C=s_C^*\omega_{\mathcal Z/Y}\). Dividing the restricted equation pair by the local equation of \(S\) identifies its conormal bundle on \(C\) with \(N_{C/Y}^\vee\otimes\mathcal O_C(-S)\). This is an identity of transition functions and remains valid when multiplication by \(h\) on \(\mathcal O_C\) is not injective. Thus

\[
\lambda_C\simeq\omega_C\otimes\mathcal O_C(2S).
\tag{E18}
\]

Both \(\lambda_S\) and \(\lambda_C\) are nef on their reduced curves: the gradient minors generate away from the node-at-\(x\) locus, and the nondegenerate node Hessian makes their squares trivial on that locus. Multiplicities merely weight the nonnegative degrees. Curve duality and Riemann–Roch therefore imply

\[
\chi(\mathcal O_A)\le0,
\qquad\chi(\mathcal O_C)\le S\cdot C.
\tag{E19}
\]

Using (E16),

\[
\boxed{\quad
-b\le\chi(\mathcal O_A)\le0,
\qquad S\cdot C-b\le\chi(\mathcal O_C)\le S\cdot C.
\quad}
\tag{E20}
\]

No positivity of \(S\cdot C\) has been assumed. In particular the \(A\)'s have bounded Hilbert polynomials before any bound on \(S\).

## Componentwise Hodge index

Write the full divisor as \(S=\sum_i m_i S_i\), with \(S_i\) reduced and integral. Set

\[
d_i=H|_{S_i}\cdot c_1(\mathcal A|_{S_i}).
\tag{E21}
\]

Since \(k_v\) is regular on every component, \(\mathcal A|_{S_i}\) has an effective representative. Resolve \(S_i\) and its tangent base ideal. If \(M_i\) is the free moving divisor and \(H_i\) the pullback of \(H|_{S_i}\), the two-dimensional tangent-image hypothesis gives

\[
M_i^2\ge1,\qquad H_iM_i\le d_i,
\qquad H_i^2=H^2S_i.
\tag{E22}
\]

The Hodge-index inequality yields \(H^2S_i\le d_i^2\). Moreover

\[
\sum_i m_i d_i=H\cdot A\le K.
\tag{E23}
\]

Consequently

\[
H^2S=\sum_i m_iH^2S_i
\le\sum_i m_i d_i^2
\le\left(\sum_i m_i d_i\right)^2
\le K^2.
\tag{E24}
\]

This proves (E3). In particular every \(d_i\ge1\), so the total number of components counted with multiplicity is at most \(K\).

The proof fails in a precisely specified place if one component has a pencil or zero-dimensional tangent image: its moving square is zero, and its degree is not controlled by (E22). Singularities, multiplicities, and contained residual curves do not themselves defeat the corrected argument.

## Boundedness of the full point object

Integral divisors of bounded degree in the fixed projective ambient family are bounded by the Chow/Hilbert boundedness theorem. Their finite sums with bounded multiplicity therefore bound the effective Cartier divisors \(S\) in (E24). The scheme structure of an effective Cartier divisor in smooth \(Y\) is determined by its prime components and multiplicities.

The finitely many Hilbert polynomials in (E16), (E20) bound \(A\). Thus \((Y,S,A)\), and hence \(T=\mathcal O_S(-A)\), form bounded relative families. For a bounded divisor family there is a uniform \(q\) such that both \(qH+S\) and \(qH-S\) are ample. Therefore

\[
|S\cdot C|\le qH\cdot C\le qK.
\tag{E25}
\]

Equation (E20) now bounds the Hilbert polynomial of the residual curve \(C\), including every nilpotent structure already present in its locally complete-intersection scheme. This bounds \(I_C(-S)\). Finite-type relative Ext spaces then bound all extensions (E1), proving the point-object assertion.

The common-point obstruction is separate. The simultaneous-polarization requirement recorded in [source-point-object.md](source-point-object.md) is unchanged. Under that requirement, the whole-source completion criterion there can replace its condition on noncommon fibers by the componentwise two-dimensional tangent-image condition of this theorem.

The complementary pencil mechanism has additional extension-space restrictions in [source-pencil-completion.md](source-pencil-completion.md). Neither note proves that every actual component has a two-dimensional tangent image, or supplies a uniform ample degree in the remaining pencil case.

[source]: https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/tangent-source-birational.md
