# Duality for the full mixed residual intersection

Date: 2026-10-28. Status: new scheme-theoretic deduction in the actual ideal-kernel sector, awaiting independent review. This note retains both one-dimensional and zero-dimensional parts of an arbitrary residual intersection. It changes no frozen note.

## Setting and result

Let \(S\subset Y\) be the full integral Cartier support at an actual noncommon source point, with \(Y\) smooth projective Calabi–Yau. Let \(C\subset Y\) be the actual residual lci curve, allowing arbitrary contained components, mixed components, and transverse nilpotent structure. Let \(A\) be a nonzero actual Cartier tangent divisor on \(S\). The divisor may have empty zero scheme; that harmless case is included below.

Put

\[
D=C\cap S,\qquad
\mathcal K=\ker\bigl(\mathcal O_C(-S)\xrightarrow{h}\mathcal O_C\bigr),
\qquad \mathcal R=I_C\otimes\mathcal O_S,
\tag{D1}
\]

where \(h\) is the defining section of \(S\). Let \(\mathcal T_0\subset\mathcal O_D\) be its largest subsheaf of finite support. This is an ideal, so

\[
\mathcal O_{D_1}=\mathcal O_D/\mathcal T_0
\tag{D2}
\]

defines the pure one-dimensional part as a scheme, retaining all its generic multiplicities. The empty scheme is allowed. Write \(t=\operatorname{length}\mathcal T_0\).

The actual canonical-line identities are

\[
\lambda_C\simeq\omega_C(2S),\qquad
\lambda_S\simeq\mathcal O_S(S+A),\qquad
\lambda_C|_D\simeq\lambda_S|_D.
\tag{D3}
\]

They give the exact identity

\[
\boxed{\qquad
\mathcal K(A)\simeq
\mathcal H om_C(\mathcal O_D,\omega_C)
\simeq\omega_{D_1}.
\qquad}
\tag{D4}
\]

In particular, the one-dimensional kernel sees the dualizing module of the pure scheme \(D_1\), while the finite-support part of \(D\) must be retained separately. The resulting Euler identity is

\[
\boxed{\qquad
SC=A[D_1]+2\chi(\mathcal O_{D_1})+t.
\qquad}
\tag{D5}
\]

Here \(A[D_1]\) is the degree of the Cartier line \(\mathcal O_S(A)\) on the full one-cycle of \(D_1\), not the degree on its reduction.

The actual extension-space bound and the bounded tangent-curve family give uniform integers \(q,B_0,B_1\) for which

\[
\begin{gathered}
t\le B_0+2,\qquad
h^0(\mathcal O_{D_1})\le B_0+3,\qquad
h^1(\mathcal O_D)=h^1(\mathcal O_{D_1})\le B_1,\\
\boxed{SC\le qK+3B_0+8.}
\end{gathered}
\tag{D6}
\]

Thus \(D\) and \(D_1\) form bounded embedded families, including their zero-dimensional torsion and nilpotent structures. Normality of \(S\) is not needed for this duality and residual-correction result.

## The actual overlap line

The two sections into the original incidence, one over \(S\) and the other over \(C\), agree on the entire scheme \(D\). Restricting their relative dualizing line and using (D3) gives

\[
\omega_C|_D\simeq\mathcal O_D(A-S).
\tag{D7}
\]

No proper-intersection or scheme-containment assumption is used. The residual identity \(\lambda_C=\omega_C(2S)\) is the full transition-function identity retained in [source-excess-fiber.md](source-excess-fiber.md), including the case where multiplication by \(h\) has a kernel.

Locally on \(C\), put \(J=\operatorname{Ann}_{\mathcal O_C}(h)\). Then

\[
\mathcal K=J\otimes\mathcal O_C(-S),\qquad
\mathcal H om_C(\mathcal O_D,\mathcal O_C)=J.
\tag{D8}
\]

The sheaf \(J\) is annihilated by \(h\), so it is a sheaf on \(D\). Tensoring (D8) with the line in (D7) proves

\[
\mathcal K(A)
\simeq J\otimes\omega_C|_D
\simeq\mathcal H om_C(\mathcal O_D,\omega_C).
\tag{D9}
\]

Only the restriction of \(\mathcal O_S(A)\) to \(D\) is used. No extension of that line to all of \(C\) or \(Y\) is assumed.

## Purification and the dualizing module

Because \(C\) is lci, it is a pure Cohen–Macaulay Gorenstein curve. Its dualizing sheaf \(\omega_C\) has no nonzero finite-support subsheaf. Every map from \(\mathcal O_D\) to \(\omega_C\) therefore kills \(\mathcal T_0\), giving

\[
\mathcal H om_C(\mathcal O_D,\omega_C)
\simeq\mathcal H om_C(\mathcal O_{D_1},\omega_C).
\tag{D10}
\]

The quotient \(D_1\) has no zero-dimensional associated point or zero-dimensional component. Hence it is Cohen–Macaulay of pure dimension one. Finite duality for the closed immersion \(D_1\hookrightarrow C\) identifies its dualizing complex with

\[
R\mathcal H om_C(\mathcal O_{D_1},\omega_C[1]).
\tag{D11}
\]

Since both schemes are Cohen–Macaulay of the same dimension, the complex has its sole cohomology in degree \(-1\), namely

\[
\omega_{D_1}\simeq
\mathcal H om_C(\mathcal O_{D_1},\omega_C).
\tag{D12}
\]

This is the finite-map dualizing-complex construction of [Stacks, Lemma 47.15.8](https://stacks.math.columbia.edu/tag/0AX0), together with the Cohen–Macaulay concentration statement in [Stacks, Lemma 47.20.2](https://stacks.math.columbia.edu/tag/0DW4). Equations (D9)–(D12) prove (D4).

For a mixed-dimensional \(D\), one must not identify its whole dualizing complex with \(\omega_{D_1}[1]\). Its degree-zero cohomology is the finite-support dual of \(\mathcal T_0\); equivalently,

\[
\mathcal E xt_C^1(\mathcal O_D,\omega_C)
\simeq\mathcal E xt_C^1(\mathcal T_0,\omega_C),
\qquad
\operatorname{length}\mathcal E xt_C^1(\mathcal T_0,\omega_C)=t.
\tag{D13}
\]

The length follows from local Gorenstein duality. This is exactly the finite term retained in (D5). The two-degree dualizing-complex convention for arbitrary proper schemes of dimension at most one is also stated in [Stacks, Section 53.4](https://stacks.math.columbia.edu/tag/0E31).

## The Euler identity with the finite term

The multiplication sequence is exact on the full residual curve:

\[
0\longrightarrow\mathcal K
\longrightarrow\mathcal O_C(-S)
\xrightarrow{h}\mathcal O_C
\longrightarrow\mathcal O_D\longrightarrow0.
\tag{D14}
\]

Curve Riemann–Roch gives

\[
\chi(\mathcal K)=-SC+\chi(\mathcal O_D).
\tag{D15}
\]

The one-cycles of \(\mathcal K\) and \(D_1\) agree. To check this, localize at any generic point of a one-dimensional component of \(C\). The local ring is Artinian, and for multiplication by \(h\) its kernel and cokernel have equal length. The twist by \(-S\) does not change this generic length, nor does removing finite-support torsion from \(D\). Thus

\[
[\mathcal K]_1=[D_1],\qquad
\chi(\mathcal K(A))=\chi(\mathcal K)+A[D_1].
\tag{D16}
\]

Serre duality on the proper Cohen–Macaulay curve \(D_1\) gives

\[
\chi(\mathcal K(A))=\chi(\omega_{D_1})
=-\chi(\mathcal O_{D_1}).
\tag{D17}
\]

Finally \(\chi(\mathcal O_D)=\chi(\mathcal O_{D_1})+t\). Substitution in (D15)–(D17) proves (D5).

If \(D\) is zero-dimensional, then \(D_1=\varnothing\) and \(\mathcal K=0\), so (D5) reduces to the usual \(SC=\operatorname{length}D\). If the whole \(C\) is scheme-theoretically contained in \(S\), then \(D_1=C\), \(t=0\), and (D5) gives \(SC=AC+2\chi(\mathcal O_C)\). The mixed case interpolates without replacing the residual scheme by a reduction.

## The two cohomology bounds from the point object

Tensoring \(0\to I_C\to\mathcal O_Y\to\mathcal O_C\to0\) with \(\mathcal O_S\) gives the exact sequence

\[
0\longrightarrow\mathcal K
\longrightarrow\mathcal R
\longrightarrow I_{D/S}\longrightarrow0.
\tag{D18}
\]

The actual point object's extension and simplicity give

\[
h^1(S,\mathcal R(A))=r\le2,
\qquad h^2(S,\mathcal R(A))=0.
\tag{D19}
\]

For the identification, the torsion subsheaf is \(T=\mathcal O_S(-A)\) and the torsion-free quotient is \(Q=I_C(-S)\). Since multiplication by \(h\) is injective on the torsion-free sheaf \(I_C\), its derived restriction to \(S\) is the ordinary \(\mathcal R\). Divisor duality gives

\[
\operatorname{Ext}_Y^i(T,Q)
\simeq H^{i-1}(S,\mathcal R(A)).
\tag{D20}
\]

Calabi–Yau Serre duality identifies the \(i=2\) group with the dual of \(\operatorname{Ext}_Y^1(Q,T)\). The latter has dimension at most two by the actual extension-family argument. The \(i=3\) group is dual to \(\operatorname{Hom}_Y(Q,T)=0\), the retained simplicity condition. This proves (D19) without a proper-residual restriction.

Because \(\mathcal K(A)\) is supported in dimension at most one, (D18) implies

\[
h^1(I_{D/S}(A))\le r\le2.
\tag{D21}
\]

The other part of the same sequence and (D4) give

\[
h^0(\mathcal O_{D_1})
=h^1(\omega_{D_1})
=h^1(\mathcal K(A))
\le h^0(I_{D/S}(A))+r.
\tag{D22}
\]

All sheaves here retain the finite residual contact. In particular (D18) has not been replaced by \(\mathcal R=I_{D/S}\).

## Uniform generation and the finite-support bound

The actual tangent curves \(A\) form a bounded embedded lci family, with \(HA\le K\) and finitely many Euler characteristics. Choose a uniform integer \(q\ge1\) for which every \(I_A(qH)\) is globally generated. Its quotient on \(S\) is

\[
\mathcal O_S(qH-A),
\tag{D23}
\]

so this line is globally generated. A general section restricts to a nonzerodivisor on the Cohen–Macaulay curve \(A\). Multiplication consequently injects

\[
\mathcal O_A(A)\hookrightarrow\mathcal O_A(qH).
\tag{D24}
\]

Choose uniform bounds

\[
B_0\ge h^0(\mathcal O_A(qH)),\qquad
B_1\ge h^1(\mathcal O_A)
\tag{D25}
\]

on that bounded curve family. Since \(S\) is integral and projective, \(h^0(\mathcal O_S)=1\). The Cartier divisor sequence for \(A\), together with (D24), gives

\[
h^0(\mathcal O_S(A))\le1+B_0.
\tag{D26}
\]

Every actual tangent determinant lies in \(I_C\), so \(D\subset A\) as schemes. The chosen nonzero tangent section itself belongs to \(H^0(I_{D/S}(A))\), and hence that space has dimension at least one. Therefore

\[
\begin{aligned}
h^0(\mathcal O_D(A))
&\le h^0(\mathcal O_S(A))-h^0(I_{D/S}(A))
+h^1(I_{D/S}(A))\\
&\le B_0+2.
\end{aligned}
\tag{D27}
\]

The subtraction of that one actual section is needed for the stated constant. Since \(\mathcal T_0(A)\) injects into \(\mathcal O_D(A)\) and has \(h^0=t\),

\[
t\le B_0+2.
\tag{D28}
\]

Also (D22) and (D26) give

\[
h^0(\mathcal O_{D_1})\le B_0+3.
\tag{D29}
\]

The quotient \(\mathcal O_A\twoheadrightarrow\mathcal O_D\) gives a surjection on \(H^1\), because its kernel has dimension at most one. Removing \(\mathcal T_0\) does not change \(H^1\). Thus

\[
h^1(\mathcal O_D)=h^1(\mathcal O_{D_1})
\le h^1(\mathcal O_A)\le B_1.
\tag{D30}
\]

This proves all cohomological claims in (D6).

## Bounded intersection scheme and residual correction

The degree of \(D_1\) is at most \(HA\le K\), because \(D\subset A\). Equations (D28)–(D30) give

\[
-B_1\le\chi(\mathcal O_{D_1})\le B_0+3,
\qquad
-B_1\le\chi(\mathcal O_D)\le2B_0+5.
\tag{D31}
\]

Thus only finitely many Hilbert polynomials occur for \(D\) and \(D_1\), including the zero-dimensional case. Their Hilbert schemes in the bounded projective parameter family are of finite type, proving boundedness with all scheme structure retained.

Global generation in (D23) implies that \(qH-A\) has nonnegative degree on every reduced component of \(D_1\). Therefore

\[
A[D_1]\le qH[D_1]\le qK.
\tag{D32}
\]

Use the upper bound \(\chi(\mathcal O_{D_1})\le h^0(\mathcal O_{D_1})\le B_0+3\) and (D28) in the exact Euler identity (D5). This gives

\[
\boxed{\qquad SC\le qK+3B_0+8.\qquad}
\tag{D33}
\]

The estimate is independent of a lower bound for \(A^2\), of Cartierness of the contained residual part on \(S\), and of the length of a transverse nilpotent structure before the argument. It supplies an upper residual correction for the actual pairing \(S\gamma=2b_A-A^2+SC\).

## Downstream completion

The additional nef shift is already available before \(S\) is bounded. Namely, the generated line in (D23) and the nef actual line \(\lambda_S\) give

\[
\mathcal O_Y(S+qH)|_S
=\lambda_S\otimes\mathcal O_S(qH-A)
\quad\text{nef}.
\tag{D34}
\]

Outside \(S\), effectivity gives the remaining curve inequalities. Thus \(S+qH\) is nef on \(Y\), including when the full integral \(S\) is nonnormal. This is the frozen tangent-ideal shift from [source-active-normalization.md](source-active-normalization.md#a-quotient-of-the-ambient-ideal-controls-every-conductor-curve). Consequently

\[
-qK\le-qHC\le SC\le qK+3B_0+8.
\tag{D35}
\]

Together with the actual identity \(\chi(\mathcal O_C)=SC-b_C\), \(0\le b_C\le b\), this bounds the whole lci residual scheme \(C\), not just \(D\), before any support-degree estimate. Its dualizing line is bounded, so a uniform \(w\) makes \(\omega_C(wH)\) globally generated. For every reduced curve \(R\subset C\cap S\), restriction of (D7) then gives

\[
AR=\deg(\omega_C|_R)+SR\ge-(w+q)HR.
\tag{D36}
\]

The [residual-line companion](source-mixed-residual-line.md) supplies this downstream argument, including boundedness of \(\mathcal O_C(S)\) if desired. Combining it with the source-transport and ordinary-branch bounds outside the residual curve yields the all-integral support completion in [source-mixed-residual-structure.md](source-mixed-residual-structure.md). Thus arbitrary mixed or transverse nilpotent residual structure is no longer a remaining gap for a full integral support in this packet.

The main note also records the broader residual bound \(qK+3B_0+5n+3\), retaining \(n=h^0(\mathcal O_S)\) for other full supports. Reducible and nonreduced full support still require their separate source-transport and tangent-section conclusions. Universal ideal-kernel existence and unrestricted exact smooth-projective Calabi–Yau deformation finiteness remain unresolved.
