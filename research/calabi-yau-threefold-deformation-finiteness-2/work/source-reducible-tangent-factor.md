# A tangent factor across a reduced support decomposition

Date: 2026-10-28. Status: new actual-sector factorization and intersection bounds, awaiting independent review. The full support is reduced but may be reducible. A regular actual tangent section is assumed, and the residual curve meets the full support properly. This note does not replace a bounded curve cycle by a bounded Hilbert family.

## Setup and result

Retain the actual ideal-kernel sector. Let the full divisorial fiber at the source point \(x\) be the reduced effective Cartier divisor \(S\subset Y\), and let \(C\) be its residual curve. A general regular tangent section cuts the Cartier curve \(A\subset S\), with

\[
\mathcal A=\mathcal O_S(A)=\lambda\otimes\omega_S^{-1},
\qquad HA\le K,
\qquad \lambda\text{ nef}.
\tag{R1}
\]

Take an immersed source arc in \(\Sigma\) through \(x\), with tangent \(v\). Close its generic full divisorial fiber horizontally in \(Y\) over the arc DVR. Its special divisor is a nonempty reduced union \(B\) of components of \(S\). Put

\[
S=B+D.
\tag{R2}
\]

The component divisors \(B,D\) have no common prime. Either may contain several components. The actual arc tangent section vanishes on \(B\) and has the canonical factorization

\[
\ell_v\in H^0\bigl(D,\mathcal A|_D(-B)\bigr),
\qquad k_v|_D=s_B|_D\,\ell_v.
\tag{R3}
\]

Enlarge \(K\) to a positive integer if necessary. If the section is nonzero on every component of \(D\), then

\[
\boxed{H(BD)\le Hc_1(\mathcal A|_D)\le HA\le K.}
\tag{R4}
\]

More generally, let \(B_v\) be the full reduced union of components on which \(k_v\) vanishes identically, and \(D_v=S-B_v\). For every \(k_v\ne0\), the same bound holds for \(B_vD_v\). This bounds the cut between zero and nonzero components. It need not bound the original \(B(S-B)\), since \(B_v\) can strictly contain \(B\).

A bounded cut cycle is enough for one useful proper-intersection estimate. If \(J=B\cap D\) has \(HJ\le K\), and an integral curve \(R\subset B\) is not contained in \(D\), then

\[
\boxed{0\le DR=\operatorname{length}(R\cap J)
\le K^2\,HR.}
\tag{R5}
\]

No Hilbert-polynomial bound for \(J\) is needed. If \(R\subset J\), (R5) does not apply; the intrinsic conormal kernel of the bounded actual \(A\) can instead control the total normal line \(\mathcal O_R(-S)\) under the precise rank condition below.

There is also a stronger bound for every component \(R\subset A\) that is contained in \(B\) but not in \(D\), without the nonvanishing hypothesis in (R4). The subcurve obtained by retaining the **full primary components** of \(A\) outside \(D\) is uniformly bounded. Its conormal comparison with \(A\) gives

\[
0\le DR\le c_{\mathrm{prim}},
\tag{R5a}
\]

where the constant depends only on the bounded ambient family of actual tangent curves. This assertion does not apply to arbitrary subcurves or to arbitrary reductions of their primary structure.

## The actual horizontal divisor and first derivative

Let \(u\) be the arc parameter. The generic divisorial fiber has a horizontal Cartier closure \(\mathcal B\) because \(Y\times\operatorname{Spec}A\) is regular. It has no vertical component and is flat over the DVR. Properness of \(Y\) makes its special divisor nonempty. The actual restricted incidence contains \(\mathcal B\), so its special divisor is supported on \(S\). At every generic point of a component of reduced \(S\), the actual fiber ideal has order one. Thus every special coefficient is at most one, proving that \(\mathcal B_0=B\) has the stated form.

Work locally with equations \(b\) for \(B\), \(d\) for \(D\), and residual pair \((a,c)\), so the special incidence equations are

\[
f_0=bd\,a,\qquad g_0=bd\,c.
\tag{R6}
\]

The actual equations over the arc factor through the relative Cartier divisor:

\[
f(u,y)=b(u,y)\alpha(u,y),\qquad
g(u,y)=b(u,y)\beta(u,y),
\tag{R7}
\]

with \(b(0,y)=b\), \(\alpha(0,y)=da\), and \(\beta(0,y)=dc\). Differentiate and take the determinant with the special residual pair. The terms involving \(\partial_ub\) cancel:

\[
k_v=a\,\partial_ug-c\,\partial_uf
=b\bigl(a\,\partial_u\beta-c\,\partial_u\alpha\bigr)
\pmod{bd}.
\tag{R8}
\]

This proves \(k_v|_B=0\). It does not assert that the tangent section vanishes on the other components.

Globally the relevant exact sequence is

\[
0\longrightarrow\mathcal O_D(-B)
\xrightarrow{\cdot s_B}\mathcal O_S
\longrightarrow\mathcal O_B\longrightarrow0.
\tag{R9}
\]

Tensor by the actual invertible \(\mathcal A\). The kernel description in (R9) gives the unique section (R3); it removes any dependence on the local choices in (R7). On \(D\), multiplication by \(s_B\) is a nonzerodivisor, because \(B\) and \(D\) have no common prime and the Cartier scheme \(D\) is Cohen–Macaulay.

If \(\ell_v\) is nonzero on every component of \(D\), it is regular. Let its Cartier zero curve be \(E_v\). Then

\[
\operatorname{div}_D(k_v|_D)=B|_D+E_v,
\qquad
\mathcal A|_D\simeq\mathcal O_D(B)\otimes\mathcal O_D(E_v).
\tag{R10}
\]

Choose any general regular section defining the bounded full tangent curve \(A\). Its restriction to \(D\) is regular, so \(Hc_1(\mathcal A|_D)\) is a nonnegative part of \(HA\), by additivity of Cartier intersection over the reduced components of \(S\). Taking degrees in (R10) proves (R4), with every multiplicity of \(B\cap D\) retained.

## Extra zero components change the cut

For a nonzero \(k_v\), define \(B_v\) as in the result. Because \(S\) is reduced, a section vanishing generically on each chosen component is zero on their entire reduced union. Thus (R9) applies with \(B_v,D_v\). By definition the induced section is regular on every component of \(D_v\), and

\[
\boxed{H(B_vD_v)\le K.}
\tag{R11}
\]

For the actual arc, \(B\le B_v\). Write \(B_v=B+E\). Then \(D=E+D_v\), and the original cross cycle has

\[
BD=BE+BD_v.
\tag{R12}
\]

The cut bound controls \(BD_v\) as a part of \(B_vD_v\). It says nothing about \(BE\), which lies inside the zero block. No equality \(B_v=B\) is inferred from the existence of the source arc.

If \(k_v=0\) on all of \(S\), there is no nonzero-side cut. The existence of other regular tangent directions does not change that fact about this particular arc tangent.

Higher arc coefficients also require care. With the special residual pair held fixed, put

\[
a g-c f=b(u,y)Q(u,y),
\qquad Q=a\beta-c\alpha,
\qquad Q(0,y)=0.
\tag{R13}
\]

Write \(b(u)=b+u b_1+\cdots\) and \(Q(u)=u q_1+u^2q_2+\cdots\). The first two coefficients are

\[
bq_1,
\qquad bq_2+b_1q_1.
\tag{R14}
\]

If the first coefficient is zero modulo \(bd\), then \(q_1=dq'_1\). The second coefficient is therefore \(bq_2+b_1dq'_1\), which need not remain divisible by \(b\). These are local coefficient identities; a higher coefficient is not automatically the same globally marked section of \(\mathcal A\) as the first tangent determinant. A higher-order replacement for (R11) would need to retain these derivative and transition terms.

## Separating a proper curve intersection using only cycle degree

The needed estimate is elementary and applies beyond the kernel setting.

**Lemma.** Let \(J\subset Y\) be a projective Cohen–Macaulay curve of degree \(j\), allowing nonreduced structure. If an integral curve \(R\) of degree \(e\) has no component in common with \(J\), then

\[
\operatorname{length}(R\cap J)\le j^2e.
\tag{R15}
\]

**Proof.** For each reduced prime component of \(J\), choose an ambient hypersurface of degree at most that component's degree, containing it but avoiding one chosen point of \(R\setminus J\). Such a hypersurface is obtained by projecting the curve to a plane. Multiplying these equations gives a hypersurface \(F\), of degree at most \(\deg J_{\mathrm{red}}\le j\), containing \(J_{\mathrm{red}}\) but not \(R\).

Let \(m\) be the largest generic length of \(\mathcal O_J\) on its reduced components. Then \(m\le j\). The section \(F^m\) is zero at every generic point of \(J\): a nilpotent element in an Artin local algebra of length at most \(m\) has zero \(m\)-th power. Its image in \(\mathcal O_J\) is therefore supported in dimension zero, and must be zero because \(\mathcal O_J\) is Cohen–Macaulay of pure dimension one. Thus \(J\subset V(F^m)\) scheme-theoretically.

On integral \(R\), the nonzero section \(F^m\) cuts a zero-dimensional Cartier divisor of length \(m\deg(F)e\le j^2e\). The scheme \(R\cap J\) is contained in that divisor. \(\square\)

For \(J=B\cap D\), the two Cartier divisors have no common prime, so \(J\) is a locally complete-intersection Cohen–Macaulay curve. If \(R\subset B\) and \(R\not\subset D\), its scheme intersection with \(J\) is exactly its intersection with \(D\). Hence \(DR=\operatorname{length}(R\cap J)\), proving (R5). The symmetric statement bounds \(BR\) for \(R\subset D\), \(R\not\subset B\).

This use of the Cohen–Macaulay condition is essential: it upgrades generic nilpotent vanishing of \(F^m\) to scheme-theoretic vanishing. It requires neither a genus bound nor a Hilbert-polynomial bound for \(J\).

## A full primary subcurve is bounded

The preceding cut estimate did not use boundedness of a subcurve. A specific stronger construction does admit such boundedness.

**Lemma.** Let \(A\) vary in the bounded family of actual locally complete-intersection curves, with \(HA\le K\). Choose any subset of the reduced prime components of \(A\), and retain their full primary components, removing the other primary components. The resulting curve \(A_B\) belongs to a bounded family.

**Proof.** Because \(A\) is Cohen–Macaulay of pure dimension one, its ideal has no embedded associated prime. Locally write its minimal primary decomposition as

\[
I_A=\bigcap_i Q_i,
\qquad \sqrt{Q_i}=P_i.
\tag{R15a}
\]

Each generic length \(m_i=\operatorname{length}(\mathcal O_{A,\eta_i})\) is at most \(K\). Choose an ambient hypersurface \(G\), of degree at most \(K\), containing every discarded reduced prime and containing no retained prime. To construct it, separate the discarded reduced curve from one selected point on each retained prime. The plane-projection argument used above supplies a separating equation of degree at most the discarded curve's degree for each selected point. Raise these equations to a common degree at most \(K\), using an auxiliary hyperplane that avoids the selected points. A general linear combination avoids all of them. If no component is discarded, simply take \(A_B=A\).

At a discarded generic point, \(G\) is nilpotent of index at most \(m_i\le K\), so \(G^K\in Q_i\) after localization. A primary ideal is the contraction of its localization at its associated prime; hence \(G^K\in Q_i\) globally on every local chart. At a retained prime, \(G\notin P_i\), so \(Q_i:G^K=Q_i\). Therefore

\[
\boxed{I_{A_B}=I_A:G^K
=\bigcap_{i\,\mathrm{retained}}Q_i.}
\tag{R15b}
\]

This identifies the construction intrinsically and retains the entire primary structure. It also proves the asserted uniform boundedness. For each integer \(1\le q\le K\), let \(G\) range through the finite-dimensional space of degree-\(q\) ambient equations. On the bounded universal family of \(A\), the multiplication map

\[
\mathcal O_A\xrightarrow{\,G^K\,}
\mathcal O_A(KqH)
\tag{R15c}
\]

is a map between fixed finite-type coherent families. Stratify the parameter space so that its kernel and quotient commute with fibers and are flat. Its kernel is \((I_A:G^K)/I_A\), and its quotient is \(\mathcal O_{A_B}\). Consequently these quotient schemes occur in finitely many flat families. The empty retained subset can be omitted. The same primary description shows that every nonempty \(A_B\) is again pure Cohen–Macaulay of dimension one. \(\square\)

The exponent bound is essential: saturation by an unbounded power is not being treated as a bounded-family operation. Formula (R15b) supplies one uniform exponent before any family argument.

## The primary subcurve controls cross contact

Apply the lemma by retaining exactly those prime components of \(A\) that are not contained in \(D\). They lie in \(B\), because \(A\subset S=B\cup D\). The equation \(h_D\) is a nonzerodivisor on this pure curve \(A_B\). Since \(h_Bh_D=0\) on \(A_B\), cancellation proves

\[
A_B\subset B\quad\text{scheme-theoretically}.
\tag{R15d}
\]

Fix a reduced prime \(R\subset A_B\). Its full primary structure agrees in \(A_B\) and \(A\) near its generic point. The conormal comparison

\[
\alpha_B:(I_A/I_A^2)|_R
\longrightarrow (I_{A_B}/I_{A_B}^2)|_R
\tag{R15e}
\]

is thus generically an isomorphism of rank two. Pull it to the normalization \(\nu:\overline R\to R\) and quotient the target by torsion. The source and target are vector bundles of rank two on \(\overline R\), and the map has a nonzero determinant. Both bundles and the map belong to bounded families: \((A,A_B,R)\) is a bounded flag. To handle normalization, normalize the universal integral curve over each irreducible parameter stratum; after shrinking the stratum, its finite birational map has geometrically normal fibers and gives the fiber normalizations. Repeat on the proper closed complement. This gives finitely many families. Pullback is then finite-presentation data, and the zero-dimensional torsion quotient is bounded by the same flat-stratification and relative-Quot argument used for the intrinsic conormal. In particular, the degree of the determinant zero divisor is uniformly bounded by a constant \(c_{\mathrm{prim}}\).

Locally write \(I_A=(h_S,k)\), with \(h_S=h_Bh_D\). The first generator spans the primitive subline \(\mathcal O_R(-S)\) of the source of (R15e), since \(A\) is Cartier on \(S\). By (R15d), \(h_B\in I_{A_B}\). Its image under (R15e) is therefore

\[
[h_S]=h_D[h_B].
\tag{R15f}
\]

After normalization this remains the first column of the matrix of \(\alpha_B\) in a local basis. Its determinant is divisible by \(\nu^*(h_D|_R)\). The divisor \(D\) meets \(R\) properly, so

\[
\boxed{0\le DR
=\deg\operatorname{div}\bigl(\nu^*(h_D|_R)\bigr)
\le\deg\operatorname{div}(\det\alpha_B)
\le c_{\mathrm{prim}}.}
\tag{R15g}
\]

This proves (R5a) for every multiplicity of \(R\) in \(A\). No regularity or nonvanishing of the particular arc tangent on \(D\) was used. Interchanging \(B,D\) gives the symmetric bound for \(BR\) when \(R\subset D\), \(R\not\subset B\).

The uniform bound concerns proper cross contact. If \(R\subset B\cap D\), it is discarded by either such selection, and neither normal factor is a nonzero section on \(R\). The following intrinsic total-normal-line argument remains the applicable sufficient criterion there.

## A curve contained in the crossing needs a different normal line

If \(R\subset B\cap D\), then neither canonical equation is a nonzero section on \(R\). The number \(DR\) is the degree of a normal line, not the length of a proper intersection. Bound (R15) consequently gives no estimate for it. A bounded degree of \(B\cap D\), or an inclusion of it in a nonreduced tangent-limit curve, is not a boundedness theorem for that line or for its Hilbert polynomial.

There is nevertheless an intrinsic alternative when \(R\) is a fixed component of a bounded regular actual \(A\). At its generic point, \(h_S=h_Bh_D\) has zero first conormal class. Form the canonical map of the bounded flag \((A,R)\),

\[
\alpha_{\mathrm{tf}}:(I_A/I_A^2)|_R
\longrightarrow (I_R/I_R^2)/\text{zero-dimensional torsion}.
\tag{R16}
\]

If it has generic rank one, [the intrinsic-kernel lemma](source-active-conductor-local.md#the-intrinsic-conormal-kernel-at-a-multiple-conductor-prime) identifies

\[
\ker\alpha_{\mathrm{tf}}\simeq\mathcal O_R(-S).
\tag{R17}
\]

This kernel belongs to a bounded family, so \(SR\) is bounded. Since \(\lambda=\mathcal O_S(S+A)\) is nef, this gives a uniform lower bound for \(AR\); for a fixed \(R\not\subset C\), the node identity gives \(AR=-SR\). The rank-one condition is automatic when the generic tangent multiplicity of \(R\) in \(A\) is two or three. The higher symbolic-order criterion in the same note gives a further sufficient subcase.

The line selected in (R17) is the **total** normal line \(\mathcal O_R(-B-D)\). It need not separate the two factors \(\mathcal O_R(-B)\) and \(\mathcal O_R(-D)\). For controlling \(AR\), the total line is sufficient. When the intrinsic map has rank zero and no higher-order criterion selects the actual support line, the bounded cut cycle alone does not resolve that case.

## Relation to the coefficient-one transport estimate

A coefficient-one fixed \(R\subset A\) is generically in the regular locus of the full \(S\), so it cannot be contained in \(B\cap D\). In the case \(R\subset B\), \(R\not\subset D\), the companion [reducible conormal argument](source-reducible-conormal.md) gives the stronger bound \(DR\le2\), independent of regularity of the arc tangent on \(D\). For a non-isolated component this follows from

\[
dh_S|_R=h_D|_R\,dh_B|_R
\tag{R18}
\]

and the degree-two conormal-defect bound coming from the conductor of \(A\). If \(R\) is isolated in \(A\), it is disjoint from \(D\): otherwise the regular restriction \(A|_D\) has a curve through a point of \(R\cap D\), furnishing a different component of \(A\) meeting \(R\). Thus \(DR=0\) in that case.

When the partial transport argument also gives \(BR\le0\), these bounds imply \(AR=-SR\ge-2\), or \(AR\ge0\) for the isolated component. This is a component-compatible conclusion. If \(R\subset D\), the generic source-arc fiber can carry \(R\) in its residual curve instead of its divisorial part, so the same transport inequality for \(DR\) has not been established.

## The remaining boundary

The first-order arc supplies a canonical line-valued factor and a bounded intersection cut whenever its tangent section is nonzero. Enlarging the zero block retains that conclusion but changes the cut. A proper crossing with a reduced integral curve has bounded intersection length by (R15), even when the crossing scheme's Hilbert polynomial is unknown. For a component of the actual tangent curve on only one side, the bounded full-primary-component construction gives the stronger unconditional cross-contact bound (R15g). A fixed curve contained in the crossing can instead be controlled by the intrinsic total-normal-line kernel under (R16)–(R17).

The uncovered cases are not replaced by claims about arbitrary bounded subcurves of a nonreduced tangent curve. The cut-cycle argument does not control intersections inside the full zero block or a tangent vector with \(k_v=0\) on all of \(S\); higher coefficients have the mixed terms in (R14). The primary-subcurve argument controls every proper cross contact but does not select the total normal line of crossing-contained fixed curves whose intrinsic jets fail the stated criterion. The generic residual-transport alternative for components outside the specialized divisor is separate: a bound for the complementary cross degree supplies no sign for the divisor carrying that curve only residually. No all-reducible support theorem is asserted here.
