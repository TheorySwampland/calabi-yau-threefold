# Scheme duality controls a mixed residual curve

Date: 2026-10-28. Status: new deduction in the retained actual nodal ideal-kernel sector, awaiting independent review. This note keeps the full residual scheme and all zero-dimensional intersection torsion. Earlier notes remain unchanged.

## Result

Retain the actual ideal-kernel equivalence and bounded parameter frame \((Y,H)\). Let \(S\subset Y\) be the full integral divisorial transposed fiber at a noncommon source point, with arbitrary residual locally complete-intersection curve \(C\). Normality of \(S\) is not assumed. The residual curve may have components inside and outside \(S\), may be nonreduced, and need not be Cartier on \(S\) or scheme-theoretically contained in it.

**Theorem.** All such integral full supports and their actual transformed point objects are bounded in the original parameter frame, for every \(1\le b\le49\).

For a nonzero actual tangent section, let \(A\subset S\) be its Cartier zero curve. Put

\[
\lambda=\mathcal O_S(S+A),\qquad
D=C\cap S,\qquad
\mathcal K=\ker\bigl(\mathcal O_C(-S)\xrightarrow{h}\mathcal O_C\bigr).
\tag{M1}
\]

Let \(\mathcal T_0\subset\mathcal O_D\) be its maximal zero-dimensional subsheaf, and let

\[
D_1=\operatorname{Spec}(\mathcal O_D/\mathcal T_0),
\qquad \ell_0=\operatorname{length}\mathcal T_0.
\tag{M2}
\]

The empty \(D_1\) is allowed. The new exact identities are

\[
\boxed{\mathcal K\otimes\mathcal O_S(A)\simeq\omega_{D_1},}
\tag{M3}
\]

and

\[
\boxed{SC=A[D_1]+2\chi(\mathcal O_{D_1})+\ell_0.}
\tag{M4}
\]

Here \(D_1\) is the full pure one-dimensional scheme, not its reduction; its dualizing sheaf need not be invertible. The finite term \(\ell_0\) includes isolated and embedded intersection pieces.

The actual extension budget bounds both positive terms on the right of (M4), while the generated tangent-ideal line bounds \(A[D_1]\) above. This yields a uniform bound for \(SC\), and therefore for the full lci curve \(C\). Its dualizing line then controls every fixed tangent component lying inside \(C\), precisely where the source-transport conormal map could vanish.

## Retained actual data and the uniform line

For arbitrary residual scheme, the [excess-fiber calculation](source-excess-fiber.md) gives

\[
\begin{gathered}
\gamma=[A]+[C],\qquad HA+HC=d\le K,\\
0\le b_A=-\chi(\mathcal O_A)\le b,\qquad
b_C=SC-\chi(\mathcal O_C)=b-b_A\in[0,b],\\
\omega_A\simeq\lambda|_A,\qquad
S\gamma=2b_A-A^2+SC.
\end{gathered}
\tag{M5}
\]

Thus \(A\) belongs to a bounded embedded family before the support is bounded. The [uniform tangent-ideal shift](source-active-normalization.md) supplies one \(q\ge1\) with

\[
I_{A/Y}(qH)\text{ generated},\qquad
\mathcal O_S(qH-A)\text{ generated},\qquad
S+qH\text{ nef on }Y.
\tag{M6}
\]

Choose constants \(B_0,B_1\) for the bounded tangent curves such that

\[
h^0(A,\mathcal O_A(qH))\le B_0,
\qquad h^1(A,\mathcal O_A)\le B_1.
\tag{M7}
\]

A general generating section of \(\mathcal O_A(qH-A)\) avoids all associated primes of the Cohen–Macaulay curve \(A\). It gives an injection \(\mathcal O_A(A)\hookrightarrow\mathcal O_A(qH)\). Hence, with \(n=h^0(S,\mathcal O_S)\),

\[
h^0(S,\mathcal O_S(A))\le n+B_0.
\tag{M8}
\]

For integral \(S\), \(n=1\). We retain \(n\) temporarily because the residual calculation also applies to more general full Cartier supports with a regular tangent section.

## The dualizing identification retains the full intersection

The actual section over \(C\) has relative dualizing line

\[
\lambda_C\simeq\omega_C\otimes\mathcal O_C(2S).
\tag{M9}
\]

This retained residual conormal identity is valid even when multiplication by \(h\) is a zero divisor on \(\mathcal O_C\). The sections over \(S\) and \(C\) agree on their full scheme intersection \(D\). Comparing their dualizing lines on that scheme gives

\[
\omega_C|_D\simeq\mathcal O_D(A-S).
\tag{M10}
\]

Locally, \(\mathcal K=\operatorname{Ann}_{\mathcal O_C}(h)\otimes\mathcal O_C(-S)\). The annihilator is an \(\mathcal O_D\)-module. Since \(C\) is Gorenstein and \(\omega_C\) is invertible, (M10) gives

\[
\begin{aligned}
\mathcal K\otimes\mathcal O_S(A)
&\simeq\operatorname{Ann}_{\mathcal O_C}(h)\otimes\omega_C|_D\\
&\simeq\mathcal Hom_C(\mathcal O_D,\omega_C).
\end{aligned}
\tag{M11}
\]

The canonical line \(\omega_C\) has no zero-dimensional subsheaf, so every map from \(\mathcal T_0\) to it is zero. Therefore the last Hom equals \(\mathcal Hom_C(\mathcal O_{D_1},\omega_C)\). The pure curve \(D_1\) is Cohen–Macaulay; finite duality for its closed immersion into the Gorenstein curve \(C\) identifies this Hom with \(\omega_{D_1}\). This proves (M3), including \(D_1=\varnothing\).

The [duality companion](source-mixed-residual-duality.md) records this scheme-level argument and the canonical-module convention. No reduction of \(C\) or \(D_1\) is made.

## The extension budget bounds intersection torsion and cohomology

Write

\[
\mathcal R=I_C\otimes\mathcal O_S,
\qquad B=\mathcal O_S(A).
\]

The full restricted-ideal sequence is

\[
0\longrightarrow\mathcal K\otimes B
\longrightarrow\mathcal R\otimes B
\longrightarrow I_{D/S}\otimes B\longrightarrow0.
\tag{M12}
\]

For integral \(S\), the retained actual extension calculation gives

\[
r=h^1(S,\mathcal R\otimes B)\le2.
\tag{M13}
\]

More generally the full-support extension-algebra bound is \(r\le n+1\). Since \(\mathcal K\) has dimension at most one, \(H^2(\mathcal K\otimes B)=0\), so (M12) gives

\[
h^1(S,I_{D/S}\otimes B)\le r\le n+1.
\tag{M14}
\]

The chosen regular actual tangent section belongs to \(I_{D/S}\otimes B\), because its local determinant lies in \(I_C\). Multiplication by it injects \(\mathcal O_S\) into that sheaf. Therefore \(h^0(I_{D/S}\otimes B)\ge n\). The restriction sequence for \(D\), (M8), and (M14) imply

\[
h^0(D,\mathcal O_D(A))
\le(n+B_0)-n+(n+1)=B_0+n+1.
\tag{M15}
\]

Since \(\mathcal T_0(A)\) injects into \(\mathcal O_D(A)\) and has the same length as \(\mathcal T_0\),

\[
\ell_0\le B_0+n+1.
\tag{M16}
\]

On the other hand, (M3), curve duality, and (M12) give

\[
\begin{aligned}
h^0(D_1,\mathcal O_{D_1})
&=h^1(D_1,\omega_{D_1})\\
&=h^1(S,\mathcal K\otimes B)\\
&\le h^0(S,I_{D/S}\otimes B)+r\\
&\le B_0+2n+1.
\end{aligned}
\tag{M17}
\]

Finally \(D\subset A\) scheme-theoretically. A quotient \(\mathcal O_A\twoheadrightarrow\mathcal O_D\), whose kernel has dimension at most one, gives a surjection on \(H^1\). Removing \(\mathcal T_0\) leaves that group unchanged. Thus

\[
h^1(D_1,\mathcal O_{D_1})
=h^1(D,\mathcal O_D)\le B_1.
\tag{M18}
\]

Consequently the Hilbert polynomial of the full intersection \(D\) is bounded when \(n\) is bounded. In particular, for integral support,

\[
\ell_0\le B_0+2,
\qquad h^0(\mathcal O_{D_1})\le B_0+3,
\qquad -B_1\le\chi(\mathcal O_{D_1})\le B_0+3.
\tag{M19}
\]

## The Euler formula bounds the residual degree correction

The multiplication sequence on the full residual curve is

\[
0\longrightarrow\mathcal K\longrightarrow\mathcal O_C(-S)
\longrightarrow\mathcal O_C\longrightarrow\mathcal O_D\longrightarrow0.
\tag{M20}
\]

It gives \(\chi(\mathcal K)-\chi(\mathcal O_D)=-SC\). At each generic point of the one-dimensional intersection, multiplication by \(h\) on the finite-length local ring of \(C\) has kernel and cokernel of equal length. Hence

\[
[\mathcal K]_1=[D_1].
\tag{M21}
\]

Twisting both sheaves on \(S\) by \(B\) changes their Euler characteristics by the same number \(A[D_1]\). Thus

\[
-SC=\chi(\mathcal K\otimes B)-\chi(\mathcal O_D(A)).
\tag{M22}
\]

By (M3), the first term is \(-\chi(\mathcal O_{D_1})\); the second is \(\chi(\mathcal O_{D_1})+\ell_0+A[D_1]\). This proves (M4).

The generated line \(qH-A\) has nonnegative degree on every component of \(D_1\). Because \(D_1\subset A\),

\[
A[D_1]\le qH[D_1]\le qK.
\tag{M23}
\]

Combining (M4), (M16), and (M17) gives the general bound

\[
\boxed{SC\le qK+3B_0+5n+3.}
\tag{M24}
\]

For integral support put

\[
U=qK+3B_0+8.
\]

Nefness of \(S+qH\) also gives \(SC\ge-qHC\ge-qK\). Therefore

\[
\boxed{-qK\le SC\le U.}
\tag{M25}
\]

This includes a proper intersection, a wholly contained non-Cartier curve, mixed components, and transverse nilpotents. In the proper case \(D_1=\varnothing\), (M4) reduces to \(SC=\ell_0\), as expected.

For a reduced full support with a regular tangent section, the retained connected-block bound is \(n\le K\). Equation (M24) then gives a uniform residual correction there as well. It does not settle the separately owned reducible-source transport issue. For a nonreduced support, (M24) still retains \(n=h^0(\mathcal O_S)\).

## The full residual curve and its line on a fixed prime

The degree \(HC\) is bounded by \(K\), and (M5), (M25) give

\[
-qK-b\le\chi(\mathcal O_C)\le U.
\tag{M26}
\]

Thus the full locally complete-intersection residual schemes belong to finitely many Hilbert families. Their invertible dualizing sheaves \(\omega_C\) are bounded as well. Choose one \(w\ge0\) such that \(\omega_C(wH)\) is globally generated for all these residual curves.

Let \(R\) be any reduced prime contained in both \(C\) and \(S\). Restrict the actual identity (M10) to its reduced scheme. It gives

\[
\boxed{\mathcal O_R(A)
\simeq\omega_C|_R\otimes\mathcal O_R(S).}
\tag{M27}
\]

This is not adjunction for \(R\), nor an assertion that \(C\) is Cartier on \(S\). The global generation of \(\omega_C(wH)\) and nefness of \(S+qH\) yield

\[
\boxed{AR\ge-(w+q)HR\qquad(R\subset C\cap S).}
\tag{M28}
\]

This is the required replacement for the nonzero transported conormal map: no such map is assumed on a residual component. The [residual-line companion](source-mixed-residual-line.md) also records boundedness of the complete line \(\mathcal O_C(S)\), using its bounded component degrees, but the numerical bound (M28) needs only the shorter argument above.

## Completion for integral full support

For a fixed prime \(R\not\subset C\), the frozen source-transport and node-retention dichotomy applies unchanged even when other components of \(C\) lie in \(S\). A branch in \(\Sigma\) gives \(AR\ge0\); otherwise both branches are ordinary generically, and the bounded symbolic-jet theorem gives \(AR\ge-a_0HR\). Its finite residual correction has the favorable sign, so no proper-intersection hypothesis on the rest of \(C\) is needed.

Take \(a=\max\{a_0,w+q\}\). Equations (M28) and the outside-residual dichotomy bound every fixed prime, with every multiplicity retained:

\[
AR\ge-aHR.
\tag{M29}
\]

For each prime in the moving cycle, another actual Cartier tangent divisor avoids that prime, and its nonzero restricted section gives nonnegative degree. Consequently

\[
A^2\ge\sum_{R\text{ fixed}}n_RAR\ge-aHA\ge-aK.
\tag{M30}
\]

This is the retained direct Cartier-degree argument; it needs no Weil intersection product on a nonnormal surface. Combining (M5), (M25), and (M30),

\[
S\gamma\le2b+aK+U.
\]

The all-genus nef-functional estimate applied to \(S+qH\) therefore gives

\[
\boxed{H^2S\le18K^2\bigl(qK+2b+aK+U\bigr).}
\tag{M31}
\]

The whole-support completion criterion bounds the actual torsion lines, residual schemes, and extension point objects. If the full integral tangent system is zero, the frozen passive-support theorem already supplies its bound without a regular section. This proves the stated theorem for every full integral support and arbitrary residual lci scheme.

## Remaining boundary

The new residual-duality estimate itself is broader than integrality: (M24) holds for any full Cartier support with a regular tangent section and the retained extension-algebra budget. Its constant is uniform when the global function dimension \(n\) is uniformly bounded, in particular for reduced full support.

The complete source-transport theorem used for fixed primes outside \(C\) still requires a full integral multiplicity-one special support. A reducible or nonreduced support may have only a proper subcycle as the specialization of a generic divisorial fiber. Those support cases, and the existence of a regular tangent section on every active component, remain separate tasks. Universal existence of the retained ideal-kernel presentation and the unrestricted exact smooth-projective Calabi–Yau threefold deformation-finiteness proposition remain unresolved.
