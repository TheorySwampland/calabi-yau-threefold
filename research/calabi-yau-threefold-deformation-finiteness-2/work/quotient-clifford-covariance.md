# Covariance in the exceptional core dimension

Date: 2026-10-28. Status: a necessary representation structure for the two exceptional dimensions in the new cubic-core theorem. The deductions below await independent review. Neither structure is constructed on a Calabi–Yau threefold, and neither is excluded here. No frozen note is modified.

## Actual geometric setting

Let \(Y\) be a smooth projective strict Calabi–Yau threefold with infinite automorphism group and full Chern-null face

\[
 C_0=\operatorname{Nef}(Y)\cap c_2(Y)^\perp,
 \qquad C_0\ne\{0\},\qquad
 C_0\cap N^1(Y)_{\mathbb Q}=\{0\}.
 \tag{1}
\]

Suppose the actual hyperbolic action is non-elementary. Let \(L\) be its absolutely irreducible real Lorentz core, \(d=\dim L\), and let \(E\) be the rational envelope of \(L\). Write \(F(D)=D^3\). The [new cubic-core argument](quotient-core-cubic.md) shows that \(F|_E\ne0\) forces \(d\in\{4,8\}\). It produces a nonreal Galois-conjugate constituent \(M\subset E_{\mathbb C}\), of complex dimension \(d\), and a Hermitian pencil

\[
 B_D(v,w)=-F(D,v,\overline w),
 \qquad D\in L,\quad v,w\in M.
 \tag{2}
\]

After choosing a future unit vector \(h\) and changing basis on \(M\), its normalization is

\[
 B_{th+x}=tI+\sum_{i=1}^{d-1}x_iA_i,
 \qquad A_i^*=A_i,\qquad
 A_iA_j+A_jA_i=2\delta_{ij}I.
 \tag{3}
\]

The pencil is positive definite on the entire future timelike cone. That extension follows from its invariant determinant, not from an assertion that this full cone is nef.

Use the actual subgroup killing the common-product character, and then a finite-index subgroup lying in the identity component of the relevant Zariski closure. Its Lorentz core is still \(L\): powers preserve every loxodromic endpoint ray. Both \(L_{\mathbb C}\) and each of its Galois conjugates remain irreducible. Moreover, \(M\) carries a nondegenerate invariant complex **symmetric** bilinear form \(b_M\), obtained by conjugating the invariant Lorentz form on \(L\). These are inputs from the actual rational representation; irreducibility is not inferred merely from the Clifford matrices.

## Necessary compact factor or triality

**Theorem.** In the setting above, consider the connected algebraic image visible on \(L\oplus M\), with \(M\) regarded as a real representation when taking the real algebraic closure.

* If \(d=4\), its Lie algebra is
    \[
     \mathfrak{so}(1,3)\oplus\mathfrak{su}(2).
     \tag{4}
    \]
    On \(M\), the first summand acts through two copies of one Weyl module and the second acts on their two-dimensional multiplicity space. Thus \(M\simeq S^\pm\otimes\mathbb C^2\). A positive-dimensional compact multiplicity factor is necessary.
* If \(d=8\), this visible Lie algebra is \(\mathfrak{so}(1,7)\), with no positive-dimensional compact kernel on \(M\). The module \(M\) is one complex eight-dimensional half-spin module, and \(\overline M\) is the other. In the rational Zariski closure on \(E\), Galois conjugacy of \(L_{\mathbb C}\) and \(M\) requires triality on their common complex \(D_4\) factor. The Galois stabilizer of that factor acts as the full \(S_3\) on its vector and two half-spin vertices.

The theorem gives necessary structures for an actual hypothetical source satisfying (1). It does not assert arithmeticity of the actual automorphism group, finite index in an arithmetic group, or existence of such a source.

## The covariance normalizer

The matrices in (3) give canonical lifts of boosts and rotations. For example,

\[
 a_i(s)=\exp(sA_i/2)
 \tag{5}
\]

acts on the pencil by a Lorentz boost in the \((t,x_i)\)-plane under Hermitian congruence. The matrices \(\exp(sA_iA_j/2)\) give rotations in the \((x_i,x_j)\)-plane. The Clifford relations verify these assertions directly: \(A_i\) commutes with itself and anticommutes with every other generator. Their infinitesimal action is the usual spin lift of \(\mathfrak{so}(1,d-1)\).

If a matrix \(u\) acts trivially on \(L\) while preserving the pencil, then evaluation at \(h\) gives \(u^*u=I\). The remaining covariance equations then say that \(u\) commutes with every \(A_i\). Hence the kernel is the unitary group of the Clifford commutant, and is compact. It commutes with the canonical spin lift. The full connected covariance normalizer therefore has Lie algebra

\[
 \mathfrak{so}(1,d-1)\oplus\mathfrak k,
 \qquad \mathfrak k\text{ compact}.
 \tag{6}
\]

Let \(\mathfrak g\) be the actual connected algebraic image inside (6). Its projection to the Lorentz summand is surjective by the full connected Lorentz-closure result used in the cubic-core note. Put \(\mathfrak i=\mathfrak g\cap\mathfrak k\) and let \(\mathfrak k'\) be its projection to \(\mathfrak k\). Then \(\mathfrak i\) is an ideal in \(\mathfrak k'\), and the possible graph term defines a homomorphism

\[
 \mathfrak{so}(1,d-1)\longrightarrow\mathfrak k'/\mathfrak i.
 \tag{7}
\]

The source is a noncompact simple real Lie algebra and the target is compact. Such a homomorphism is zero: a nonzero map would be injective and would pull back a positive-definite invariant inner product, which a noncompact simple algebra does not admit. Thus

\[
 \mathfrak g=\mathfrak{so}(1,d-1)\oplus\mathfrak i.
 \tag{8}
\]

In particular, the canonical spin lift itself preserves \(b_M\). This point prevents an arbitrary choice of an invariant bilinear form from being silently imposed on a Clifford module.

## Four-dimensional core

For \(d=4\), the complex Clifford algebra generated by the three \(A_i\) has two simple two-dimensional modules. Write

\[
 M=(S^+\otimes\mathbb C^p)\oplus
   (S^-\otimes\mathbb C^q),
 \qquad p+q=2.
 \tag{9}
\]

The two Weyl modules of \(\operatorname{Spin}(1,3)\simeq\operatorname{SL}_2(\mathbb C)\), as a real Lie group, are inequivalent complex representations. Each has an invariant alternating form, and there is no invariant pairing between the two. Consequently an invariant symmetric form on (9) has the form

\[
 b_M=(\varepsilon_+\otimes\omega_+)
      \oplus(\varepsilon_-\otimes\omega_-),
 \tag{10}
\]

where each \(\omega_\pm\) is alternating on its multiplicity space. Nondegeneracy makes each nonzero multiplicity even. Therefore \((p,q)\) is \((2,0)\) or \((0,2)\), rather than \((1,1)\).

On the remaining two-dimensional multiplicity space, the compact kernel preserves a positive Hermitian form and a nondegenerate alternating form. It is contained in \(\operatorname{SU}(2)\). The actual connected image is irreducible on \(M\), so its multiplicity action is irreducible on \(\mathbb C^2\). A proper Lie subalgebra of \(\mathfrak{su}(2)\) has dimension zero or one and is reducible on this space. Thus the compact kernel is all of \(\mathfrak{su}(2)\), proving (4).

This explains exactly why splitting the Clifford module does not eliminate \(d=4\). In coordinates one may take

\[
 L=\operatorname{Herm}_2(\mathbb C),\qquad
 M=\mathbb C^2\otimes\mathbb C^2,\qquad
 B_D=D\otimes I_2.
 \tag{11}
\]

The action \((a,u)\mapsto a\otimes u\) of \(\operatorname{SL}_2(\mathbb C)\times\operatorname{SU}(2)\) is complex irreducible, preserves the symmetric form \(\varepsilon\otimes\varepsilon\), and has the required covariance. This is a direct description of the missing compact factor, not an asserted Calabi–Yau realization.

After complexification of the visible Lie algebra, the three modules have the forms

\[
 L_{\mathbb C}=(2,2,1),\qquad
 M=(2,1,2),\qquad
 \overline M=(1,2,2)
 \tag{12}
\]

for three \(A_1\) factors. Galois conjugacy must identify these supports within the full rational representation. No contradiction follows merely from their dimensions or from absolute irreducibility. Further geometric control of the compact multiplicity factor would be required.

The finite kernel of the **actual discrete** action on \(L\) does not rule out (4). The kernel in (4) belongs to the connected algebraic closure; the projection of a discrete subgroup can be faithful while its algebraic closure has a positive-dimensional compact kernel. Replacing one kernel by the other would lose the actual-action distinction.

## Eight-dimensional core

For \(d=8\), the complex Clifford algebra in (3) has simple modules of dimension eight, so \(M\) is one simple module with multiplicity one. Its unitary Clifford commutant consists of scalar phases. Preservation of the symmetric form \(b_M\) restricts those phases to \(\{\pm1\}\), so the compact kernel has zero Lie algebra. Equation (8) gives the stated visible \(\mathfrak{so}(1,7)\) action.

The representation is one of the two half-spin modules. For signature \((1,7)\), these modules are complex conjugates, and in complex dimension eight each is orthogonal. Thus the nonreal pair required by the cubic-core theorem is compatible with this real form. These precise spinor types, and the low-dimensional forms used above, are recorded in [Deligne, *Notes on Spinors*, 1999, Tables 1.4.1 and 1.5.1, printed p. 103; the Lorentzian positivity statement is Theorem 6.1](https://publications.ias.edu/sites/default/files/79_NotesOnSpinors.pdf).

There is an additional rational-representation constraint. The representation on \(E_{\mathbb C}\) is a sum of its conjugate simple modules; hence its faithful connected algebraic image is reductive. Its connected center is trivial, because it acts by scalars on each orthogonal simple module and such scalars have square one. Thus the image is semisimple. Let \(\mathfrak s\) be the complex simple factor acting nontrivially on \(L_{\mathbb C}\). It has type \(D_4\). The visible action just proved shows that \(M\) is supported on this same factor, with vector and half-spin highest weights respectively. A field automorphism sending \(L_{\mathbb C}\) to \(M\) therefore stabilizes \(\mathfrak s\) and moves the vector vertex to a half-spin vertex. Complex conjugation stabilizes \(\mathfrak s\), fixes the vector vertex, and exchanges the two half-spin vertices. Together these permutations generate \(S_3\).

Accordingly, the Galois stabilizer of the relevant complex factor must realize full triality. It is not enough to have an ordinary rational quadratic-form group with its vector vertex fixed under Galois. The factor need not itself be defined over \(\mathbb Q\); the statement concerns its stabilizer in the Galois action on the complex factors. The equivalence of the three eight-dimensional vertices is the triality described in [Deligne, §1.1, printed p. 102, and §6.5](https://publications.ias.edu/sites/default/files/79_NotesOnSpinors.pdf).

## Remaining geometric question

The nonzero-cubic obstruction has therefore narrowed to two specific structures in the actual rational cohomological action: compact \(\operatorname{SU}(2)\) multiplicity in core dimension four, or a trialitarian \(D_4\) factor in core dimension eight. This note supplies no geometric prohibition of either structure and no actual source exhibiting one under (1).

The argument uses the new cubic-core theorem and elementary covariance calculations, with the cited primary spinor identification. It does not use the predecessor's rational-square selector or its pending-review lemmas. If either representation structure can be excluded by a further actual Calabi–Yau input, the corresponding nonzero-cubic case disappears; otherwise the nef and pseudoeffective geometry must still address it.
