# A finite reflection cannot act in the mixed cubic branch

Date: 2026-10-28. Status: an actual finite-subgroup restriction and a stronger selector sector in the mixed-cubic case, proved below and awaiting independent review. The cubic-zero reflection border is not resolved. All earlier packets remain frozen.

## Result

Let \(Y\) be a smooth projective strict Calabi–Yau threefold in the residual non-elementary situation

\[
 C_0=\operatorname{Nef}(Y)\cap c_2(Y)^\perp\ne\{0\},
 \qquad C_0\cap N^1(Y)_{\mathbb Q}=\{0\}.
 \tag{1}
\]

Let \(L\) be its actual Lorentz core, \(E\) the rational envelope of \(L\), and \(F(D)=D^3\). Write

\[
 d=\dim_{\mathbb R}L,
 \qquad m=[\mathbb F:\mathbb Q],
 \qquad \dim_{\mathbb Q}E=md,
 \tag{2}
\]

for the retained field structure. Assume the mixed-cubic alternative

\[
 F|_E\ne0.
 \tag{3}
\]

**Theorem 1.** Every finite-order actual automorphism of \(Y\) preserves the orientation of \(L\):

\[
 \det(g|_L)=1.
 \tag{4}
\]

No freeness assumption is needed. In particular, a finite actual group cannot act nontrivially on the core while fixing a hyperplane there.

**Corollary 2.** For any finite \(G\le\operatorname{Aut}(Y)\), put

\[
 \delta_G=\dim N^1(Y)_{\mathbb Q}
          -\dim N^1(Y)_{\mathbb Q}^G.
 \tag{5}
\]

Under (1) and (3),

\[
 \boxed{\delta_G<2m\quad\Longrightarrow\quad G\subset N_L,}
 \qquad
 N_L=\ker\bigl(\operatorname{Aut}(Y)\to\operatorname{PGL}(L)\bigr).
 \tag{6}
\]

The group \(N_L\) is the retained finite actual normal subgroup. Hence the groups in (6) have a common ample selector on this fixed source, with genuine linearizations. For free actions, \(\delta_G=\rho(Y)-\rho(Y/G)\), so (6) excludes the nontrivial-core reflection border \(\delta_G=m\). It also supplies the stronger mixed-branch range without an assumption that \(G\) has no quotient of order two.

## The retained Clifford data

The [cubic-core theorem](quotient-core-cubic.md) gives \(d\in\{4,8\}\) in (3). It supplies a nonreal Galois-conjugate constituent

\[
 M=\sigma(L_{\mathbb C})\subset E_{\mathbb C},
 \qquad \dim_{\mathbb C}M=d,
 \tag{7}
\]

and a Hermitian pencil

\[
 B_D(v,w)=-F(D,v,\overline w)
 \qquad(D\in L, v,w\in M).
 \tag{8}
\]

Here the polarization of the cubic is denoted by the same letter \(F\). The pencil is positive definite throughout the future timelike cone. This algebraic conclusion does not assert that the whole future cone is nef.

Choose a future unit vector \(h\), normalize \(B_h=I\) by Hermitian congruence, and choose an oriented orthonormal basis \(e_1,\ldots,e_{d-1}\) of the negative space \(h^\perp\). Then

\[
 B_{th+\sum x_ie_i}=tI+\sum x_iA_i,
 \qquad A_i^*=A_i,
 \qquad A_iA_j+A_jA_i=2\delta_{ij}I.
 \tag{9}
\]

The [covariance theorem](quotient-clifford-covariance.md) gives the relevant multiplicity information. When \(d=4\), the module consists of two copies of the same Weyl chirality, with its compact multiplicity factor. When \(d=8\), it is one irreducible chiral module. In either case the odd Clifford volume element is a nonzero scalar:

\[
 \Omega=A_1\cdots A_{d-1}=\pm iI.
 \tag{10}
\]

These are retained representation inputs. The new step is to impose covariance under the full actual finite-order automorphism, including one that could have reversed the spatial orientation.

## A conjugate constituent is preserved, not interchanged

Let \(g\) be a finite-order actual automorphism. The canonical core \(L\) is preserved by every actual automorphism. Its matrix on \(N^1(Y)_{\mathbb Q}\) is rational, so

\[
 g\bigl(\sigma L_{\mathbb C}\bigr)
 =\sigma\bigl(gL_{\mathbb C}\bigr)
 =\sigma L_{\mathbb C}.
 \tag{11}
\]

Thus \(g\) preserves \(M\) and \(\overline M\) separately. An interchange of the two nonreal constituents is not allowed by this actual rational action. No preservation of chirality has been assumed in (11); it is the invariance of the canonical real core and the rationality of the actual matrix that give the assertion.

The common-product character has positive real values and therefore equals one on \(g\). Consequently \(g|_L\) is a Lorentz isometry preserving the future cone. Averaging a future timelike vector over \(\langle g\rangle\) and rescaling gives a future unit vector \(h\) fixed by \(g\). We now use (9) for this \(h\).

Let \(U=g|_M\), and represent the Hermitian form by \(B_D(v,w)=w^*B_Dv\). Cup-product invariance and (11) give the exact covariance equation

\[
 U^*B_{gD}U=B_D.
 \tag{12}
\]

At \(D=h\), equation (12) says \(U^*U=I\). Hence

\[
 B_{gD}=UB_DU^*.
 \tag{13}
\]

Write \(r=g|_{h^\perp}\in\operatorname O(d-1)\). Equation (13) sends the ordered Clifford generators to the orthonormal linear combinations prescribed by \(r\). Their product transforms by the determinant:

\[
 U\Omega U^*=\det(r)\Omega.
 \tag{14}
\]

For completeness, this is the top exterior-degree identity inside the Clifford algebra. Products of an orthonormal ordered set have no contraction terms; replacing the set by \(r\) multiplies its top product by \(\det(r)\).

The left side of (14) equals \(\Omega\), because (10) is scalar. Since \(\Omega\ne0\), one has \(\det(r)=1\). The fixed timelike line contributes determinant one, so \(\det(g|_L)=1\). This proves Theorem 1.

The compact multiplicity factor in dimension four cannot absorb the sign: it acts on the multiplicity space, while the Clifford volume remains the same scalar on both copies. In dimension eight there is no multiplicity. The argument therefore handles both exceptional cases and does not assume that a proposed reflection preserves chirality in advance.

## The stronger finite-kernel selector range

The retained field-multiplicity formula is

\[
 \operatorname{codim}_E E^G
 =m\operatorname{codim}_L L^G.
 \tag{15}
\]

If \(G\) acts nontrivially on \(L\), Theorem 1 forces

\[
 \operatorname{codim}_L L^G\ge2.
 \tag{16}
\]

Indeed a codimension-one fixed space has a one-dimensional invariant orthogonal complement. Every group element acts on that line by a sign, which is also its determinant on \(L\). Equation (4) makes every sign positive, contradicting nontriviality. Equations (15)–(16) give \(\delta_G\ge2m\), proving (6).

The selector conclusion is exactly the retained [finite-core-kernel construction](quotient-free-core-character.md#a-moved-dimension-criterion): average one ample line bundle over the finite actual group \(N_L\). Its permutation linearization restricts to every subgroup in (6), and descends for a free action. No new group-order bound or cohomological-conjugacy substitution is used.

A bounded-family application must impose the mixed-cubic hypothesis on the common geometric generic source of each relevant actual-action stratum, as in the retained generic conjugacy bridge. Knowing (3) only on a selected special fiber does not establish that family hypothesis. Since \(m\ge2\), the fixed-source mixed-branch criterion covers every finite group with \(\delta_G\le3\).

## The cubic-zero border remains

When \(F|_E=0\), the nonzero Hermitian pencil (8) is absent. There is no scalar Clifford volume to which (14) can be applied. A reflection fixing a Lorentz hyperplane therefore remains compatible with the retained trace description at this stage.

The freeness, invariant-divisor and periodic-locus inputs do not currently turn that compatibility into a selector. In particular, no effectivity of an invariant negative class is inferred, and no actual compact source realizing the full rational-point-free reflection border is constructed here. The new positive conclusion is confined to the mixed-cubic branch, where the reflection is excluded by the actual rational action on its conjugate Clifford constituents, independently of freeness or the rational-square selector.
