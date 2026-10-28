# The residual line with mixed and nilpotent support

Date: 2026-10-28. Status: new downstream deduction in the actual ideal-kernel sector, awaiting independent review. The residual intersection estimate is supplied by [source-mixed-residual-duality.md](source-mixed-residual-duality.md); its algebra is not reproved here. The combined completion is recorded in [source-mixed-residual-structure.md](source-mixed-residual-structure.md). Earlier notes are unchanged.

## Result

Let \(S\subset Y\) be the full integral divisorial transposed fiber, allowing nonnormality, and let \(C\) be its whole residual lci curve. Components of \(C\) may lie outside \(S\), inside it, or have transverse nilpotent structure. Assume that the actual tangent system is nonzero, and let \(A\subset S\) be a regular actual Cartier tangent divisor. The retained data are

\[
HA+HC=d\le K,\qquad
\lambda_S=\mathcal O_S(S+A),\qquad
\lambda_C=\omega_C\otimes\mathcal O_C(2S),
\tag{L1}
\]

with \(\lambda_S,\lambda_C\) nef on reduced curves. Write \(b_C=SC-\chi(\mathcal O_C)\), so \(0\le b_C\le b\le49\).

Let \(q\ge1\) be the uniform integer from global generation of the bounded ideal \(I_A(qH)\), and let \(B_0\) be the retained bound for \(h^0(A,\mathcal O_A(qH))\). The companion residual-duality calculation gives

\[
SC\le B,\qquad B=qK+3B_0+8.
\tag{L2}
\]

Then the whole embedded residual curves \(C\), including their nilpotent structures, are bounded. There is a uniform integer \(w\ge0\) such that every reduced integral component \(R\subset C\cap S\) satisfies

\[
\boxed{\qquad AR\ge-(q+w)HR.\qquad}
\tag{L3}
\]

The proof of (L3) requires only boundedness of \(C\), the nef shift \(S+qH\), and the actual equality of the two dualizing restrictions. It does not require \(C\subset S\), Cartierness of \(C\) on \(S\), reducedness of \(C\), normality of \(S\), or a node at the source point over \(R\).

The stronger statement that \(\mathcal O_C(S)\) forms a bounded family is also valid, including its nilpotent gluing data. It is proved below but is not needed for the lower bound (L3).

## The nef shift controls every residual component

Since \(A\) is Cartier on the full \(S\), the inclusion of ambient ideals gives the quotient

\[
I_A/I_S\simeq\mathcal O_S(-A).
\tag{L4}
\]

Global generation of \(I_A(qH)\) therefore makes \(\mathcal O_S(qH-A)\) globally generated. Tensoring with the nef line \(\lambda_S\) gives

\[
\mathcal O_Y(S+qH)|_S
=\lambda_S\otimes\mathcal O_S(qH-A)
\quad\text{nef.}
\tag{L5}
\]

On curves not contained in \(S\), effectivity of \(S\) and ampleness of \(H\) give nonnegative degree as well. Thus

\[
\boxed{S+qH\text{ is nef on }Y.}
\tag{L6}
\]

This is the frozen bounded-tangent-curve shift of [source-active-normalization.md](source-active-normalization.md#a-quotient-of-the-ambient-ideal-controls-every-conductor-curve). It is valid along the singular curve of a nonnormal \(S\), because it uses the quotient (L4), not a Jacobian subsystem.

Write the cycle of the full residual scheme as

\[
[C]=\sum_i m_i[R_i],\qquad m_i\ge1,
\qquad L=\mathcal O_C(S+qH).
\tag{L7}
\]

Every component degree \(\deg L|_{R_i}\) is nonnegative. Riemann–Roch for a line bundle on a proper Cohen–Macaulay curve, retaining its generic multiplicities, gives

\[
\deg L=\sum_i m_i\deg L|_{R_i}=SC+qHC.
\tag{L8}
\]

Consequently

\[
-qK\le SC\le B,
\qquad
0\le\deg L\le B+qK.
\tag{L9}
\]

No positivity of \(SC\) itself is asserted. Each reduced component occurs with a positive weight in (L8), so

\[
0\le\deg L|_{R_i}\le B+qK.
\tag{L10}
\]

This controls the complete component multidegree, not merely the total degree of a possibly nonreduced curve.

## The whole residual scheme is bounded

The retained Euler identity and (L9) give

\[
-qK-b\le\chi(\mathcal O_C)=SC-b_C\le B.
\tag{L11}
\]

Together with \(0\le HC\le K\), this leaves finitely many Hilbert polynomials

\[
P_C(n)=(HC)n+\chi(\mathcal O_C).
\tag{L12}
\]

Their relative Hilbert schemes in the fixed bounded parameter embeddings are of finite type. This bounds the full closed subschemes \(C\), not just their reduced cycles. A transverse nilpotent layer is part of the Hilbert point and is not removed.

Because every \(C\) is lci in the smooth \(Y\), it is Gorenstein. After the usual finite stratification of the universal embedded families, their relative dualizing sheaves are invertible and commute with base change. Thus the sheaves \(\omega_C\) form a bounded family. Uniform Serre generation supplies an integer \(w\ge0\) with

\[
\omega_C(wH)\text{ globally generated for every such }C.
\tag{L13}
\]

For each reduced integral component \(R_i\subset C\), restricting this generated line gives the uniform lower bound

\[
\deg(\omega_C|_{R_i})\ge-wHR_i.
\tag{L14}
\]

The restriction is the dualizing line of the full residual scheme restricted to the reduced component. It is not replaced by \(\omega_{R_i}\); the nonreduced and intersection contributions remain in \(\omega_C|_{R_i}\).

## Comparing the actual lines on the scheme intersection

Put \(D=C\cap S\), with its actual scheme structure. The constant-source maps from \(S\) and \(C\) into \(\mathcal Z\) agree on \(D\). Pulling back the same invertible relative dualizing sheaf consequently gives

\[
\lambda_S|_D\simeq\lambda_C|_D.
\tag{L15}
\]

Using (L1),

\[
\mathcal O_D(S+A)
\simeq\omega_C|_D\otimes\mathcal O_D(2S),
\qquad
\boxed{\mathcal O_D(A)\simeq
\omega_C|_D\otimes\mathcal O_D(S).}
\tag{L16}
\]

This identity is obtained before taking a reduction or removing zero-dimensional torsion from \(D\). In particular it remains valid when the residual scheme is only set-theoretically contained in \(S\), or when \(D\) has both one-dimensional and zero-dimensional parts.

Every reduced integral curve \(R\subset C\cap S\) factors through \(D\). Restricting (L16), then applying (L6) and (L14), gives

\[
\begin{aligned}
AR
&=\deg(\omega_C|_R)+SR\\
&\ge-wHR-qHR.
\end{aligned}
\tag{L17}
\]

This proves (L3). In particular, fixed tangent primes lying in the residual curve have a uniform lower \(A\)-degree without any assertion that they parametrize original nodes.

## The stronger residual-line boundedness

Here is the precise boundedness fact needed if the full line \(\mathcal O_C(S)\), rather than only its lower component degrees, is desired.

**Lemma.** On a bounded family of projective Cohen–Macaulay curves over \(\mathbf C\), invertible sheaves whose degrees on every reduced integral component lie in fixed finite intervals form a bounded family of coherent sheaves.

**Proof.** After finite stratification, the reduced curves, their normalizations, and their nilpotent filtration layers occur in finite-type families. These objects can be formed over the generic point of each stratum, spread out, and then treated on the proper closed complement. The number of components and the filtration lengths are bounded. For the latter assertion one can also use purity: if the maximum generic length of the curve is at most \(K\), the \(K\)-th power of its nilradical vanishes generically; being a zero-dimensional subsheaf of the Cohen–Macaulay structure sheaf, it is zero.

For a reduced curve, pull the line bundle to the normalization. Its degrees on the smooth components are bounded, so these line bundles form bounded families. This follows either from the finite-type Picard varieties of fixed degree or from uniform generation after twisting on smooth curves of bounded genus. The normalization conductor has bounded length. Tensoring the normalization sequence by the line bundle realizes that line bundle as the kernel of a quotient of bounded length of its bounded normalized pushforward. A finite union of relative Quot schemes therefore bounds the original line bundle, including its gluing at every singular point.

For a nonreduced curve, let \(\mathcal N\) be its nilradical. For an invertible \(L\), the filtration by \(\mathcal N^jL\) has graded factors

\[
(\mathcal N^j/\mathcal N^{j+1})\otimes L|_{C_{\mathrm{red}}}.
\tag{L18}
\]

The coherent nilpotent layers are bounded, and the preceding paragraph bounds \(L|_{C_{\mathrm{red}}}\). Therefore all graded factors in (L18) are bounded. Finite-type relative extension spaces, with finite stratification where necessary, bound their finitely iterated extensions. This proves boundedness of \(L\) on the whole nonreduced scheme. \(\square\)

Apply the lemma to \(L=\mathcal O_C(S+qH)\) and (L10). Twisting by the fixed \(-qH\) shows that \(\mathcal O_C(S)\) and its dual are bounded. The proof retains arbitrary nilpotent gluing and places no Cartier-containment condition on \(C\subset S\).

For mixed residual schemes there need not be a conormal line subbundle \(\mathcal O_C(-S)\hookrightarrow N_{C/Y}^{\vee}\). Such a subbundle was available in the earlier whole-contained-Cartier setting, but is not asserted or required here. The actual identity (L16) is enough for all fixed-prime degree estimates.

## Combining the residual and exterior fixed prime

The source-branch transport theorem in [source-noncartier-multiple-hessian.md](source-noncartier-multiple-hessian.md) gives \(AR\ge0\) for an exterior fixed prime \(R\not\subset C\) when one original node branch lies in \(\Sigma\). If both branches meet the ordinary source open, the frozen stable-map retention and bounded symbolic-jet theorem give

\[
AR\ge-a_{\mathrm{out}}HR
\tag{L19}
\]

for one uniform \(a_{\mathrm{out}}\). The extension to an integral nonnormal support is recorded in [source-active-normalization.md](source-active-normalization.md#completion-for-every-integral-proper-residual-support): the source implicit-function calculation does not require the support equation to have a nonzero parameter derivative.

Set

\[
a=\max\{a_{\mathrm{out}},q+w\}.
\tag{L20}
\]

Equations (L3) and (L19) bound every fixed tangent prime, without a restriction on its multiplicity, Cartier index, or membership in the singular locus of \(S\).

Use the frozen direct second-section pairing, rather than intersecting two arbitrary Weil divisors on a nonnormal surface. For a general actual tangent divisor write \([A]=F+M\). A second general tangent section avoids every prime of the moving cycle \(M\), so \(A\cdot M\ge0\). Thus

\[
A^2=A\cdot M+\sum_R n_RAR
\ge-a\sum_Rn_RHR\ge-aK.
\tag{L21}
\]

This is [source-active-normalization.md, equations (N22)–(N24)](source-active-normalization.md#fixed-curve-positivity-without-a-normal-surface-pairing), and remains valid for nonnormal integral \(S\).

The actual ordinary-curve pairing, (L2), and (L21) give

\[
S\gamma=2b_A-A^2+SC
\le2b+aK+qK+3B_0+8.
\tag{L22}
\]

Applying the all-genus nef-functional estimate to \(S+qH\) now gives, for example,

\[
\boxed{H^2S\le
18K^2\bigl(2b+(a+2q)K+3B_0+8\bigr).}
\tag{L23}
\]

The whole-support completion criterion then bounds the actual transformed point objects. The zero tangent system is handled separately by the frozen passive-support theorem.

## Scope

The downstream argument covers arbitrary lci residual schemes for a full integral support, including nonnormal surfaces, mixed residual components, and transverse nilpotent structure. Its numerical input is the companion's uniform upper bound (L2); no assertion that a bounded degree alone bounds an arbitrary nonreduced residual curve is substituted for that input.

The source transport used for exterior fixed primes still requires the **full** support to be integral with multiplicity one. Reducible and nonreduced full supports are not covered by declaring one of their components to be the full support. The result remains conditional on the actual ideal-kernel presentation and does not establish the unrestricted Calabi–Yau deformation-finiteness proposition.
