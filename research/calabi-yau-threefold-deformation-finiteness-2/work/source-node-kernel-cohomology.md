# The canonical-section obstruction in the mixed branch

Date: 2026-10-28. Status: exact global cohomological deductions in the retained actual ideal-kernel sector, awaiting independent review. The full Cartier support and every residual scheme structure are retained. A regular actual tangent section on the whole support is assumed. No vanishing of the local-to-global self-Ext obstruction differential is assumed.

## Result

Use the actual sequence

\[
0\longrightarrow T\longrightarrow M\longrightarrow Q\longrightarrow0,
\qquad T=i_*\mathcal O_S(-A),\qquad Q=I_C(-S).
\tag{C1}
\]

The bounded parameter frame, tangent-curve family, full function algebra, and mixed residual estimates are those of [the extension-algebra note](source-nilpotent-extension-algebra.md). Put

\[
n=h^0(\mathcal O_S),\quad
m=\dim\operatorname{Ext}^1(Q,T)\le n+1,\quad
u=h^0(\mathcal O_S(A)),\quad
v=h^1(\mathcal O_S(A)),
\]
\[
p=h^0(\omega_S),\qquad b_A=-\chi(\mathcal O_A)\in[0,b].
\tag{C2}
\]

The actual cross-Hom vanishing gives

\[
\boxed{H^2(S,\mathcal O_S(A))=0,\qquad
H^0(S,\omega_S(-A))=0,\qquad
h^0(Y,I_A(S))=1.}
\tag{C3}
\]

Both \(u,v\) are uniformly bounded, including mixed and nonreduced residual intersection. Consequently

\[
\boxed{\dim H^i(Y,I_A(S))=(1,v,u-1,0)
\quad\text{for }i=0,1,2,3.}
\tag{C4}
\]

Thus the graded Hom space from the spherical line \(\mathcal O_Y(-S)\) to the bounded ideal \(I_A\) is bounded. This is a statement about one test object, not a relative-generator estimate.

The exact conversion to the desired tangent intersection is

\[
\boxed{p=b_A-A^2+w-c,\qquad
0\le w=h^0(\mathcal O_A(A))\le B_0,\qquad 0\le c\le v.}
\tag{C5}
\]

Hence a lower bound for \(A^2\) is equivalent, up to uniform constants, to an upper bound for \(p=h^0(\omega_S)\). The endpoint self-Ext bound alone does not provide it: the local-to-global differential \(d_2:H^0(\omega_S)\to H^2(\mathcal O_S)\) has two \(p\)-dimensional spaces, and the endpoint estimate bounds its kernel, not its rank.

## The mixed residual input

Let

\[
D=C\cap S,\quad
\mathcal J=I_C\otimes\mathcal O_S,\quad
\mathcal K=\operatorname{Tor}_1^Y(\mathcal O_C,\mathcal O_S).
\tag{C6}
\]

Retain the twist in \(\mathcal K=\ker(\mathcal O_C(-S)\to\mathcal O_C)\), and let \(D_1\) be the pure one-dimensional quotient of \(D\). Frozen mixed duality and the actual tangent lift give

\[
0\longrightarrow\mathcal K(A)\longrightarrow\mathcal J(A)
\longrightarrow I_{D/S}(A)\longrightarrow0,\qquad
\mathcal K(A)\simeq\omega_{D_1},
\tag{C7}
\]
\[
\operatorname{Ext}^j_Y(T,Q)\simeq H^{j-1}(S,\mathcal J(A)),
\qquad h^1(\mathcal J(A))=m,
\tag{C8}
\]
\[
\begin{gathered}
h^0(\mathcal O_D(A))\le B_0+m,\qquad
h^0(\mathcal O_{D_1})\le B_0+m,\\
h^1(\mathcal O_{D_1})\le h^1(\mathcal O_A),\qquad
SC=\chi(\mathcal O_{D_1})+\chi(\mathcal O_D(A)).
\end{gathered}
\tag{C9}
\]

The cohomology inequality uses the actual quotient \(D_1\subset D\subset A\); finite torsion has no \(H^1\). No boundedness of an arbitrary subcurve of a bounded nonreduced curve is used. Fix the retained constants so that

\[
n\le B_1,\qquad
w=h^0(\mathcal O_A(A))\le B_0,\qquad
u\le n+B_0,
\tag{C10}
\]
\[
HC\le K,\qquad S+qH\ \text{nef},\qquad
-qK\le SC\le2(B_0+B_1+1).
\tag{C11}
\]

All these statements precede a bound on \(S\).

## The cross-Hom vanishing kills the second cohomology

The actual endpoint identity \(\operatorname{Hom}(Q,T)=0\), Calabi–Yau Serre duality, and (C8) give

\[
H^2(\mathcal J(A))
\simeq\operatorname{Ext}^3(T,Q)
\simeq\operatorname{Hom}(Q,T)^*=0.
\tag{C12}
\]

The kernel in (C7) has dimension at most one, so \(H^2(I_{D/S}(A))=0\). The quotient in

\[
0\longrightarrow I_{D/S}(A)\longrightarrow\mathcal O_S(A)
\longrightarrow\mathcal O_D(A)\longrightarrow0
\tag{C13}
\]

also has dimension at most one. Therefore \(H^2(\mathcal O_S(A))=0\), and Serre duality on the full Gorenstein surface gives \(H^0(\omega_S(-A))=0\).

This works for arbitrary contained or mixed residual structure. The restricted ideal \(\mathcal J\) is not replaced by \(I_{D/S}\) before using the Ext identification.

## A uniform first-cohomology bound

Since \(\chi(\mathcal O_{D_1})\le B_0+m\), equations (C9) and (C11) imply

\[
\chi(\mathcal O_D(A))
=SC-\chi(\mathcal O_{D_1})\ge-qK-(B_0+m).
\]

Together with \(h^0(\mathcal O_D(A))\le B_0+m\), this yields

\[
h^1(\mathcal O_D(A))
\le qK+2(B_0+m).
\tag{C14}
\]

Equation (C7) gives \(h^1(I_{D/S}(A))\le m\). Applying (C13),

\[
\boxed{v\le qK+2B_0+3m
\le qK+2B_0+3(B_1+1)=:B_v.}
\tag{C15}
\]

For proper residual intersection, \(D\) is zero-dimensional and the smaller bound \(v\le m\) applies. The general estimate uses only the retained Euler and actual-lift identities, without first bounding a relative Picard space for \(D\).

## The unique ambient divisor through the tangent curve

Because \(A\) is Cartier on the full \(S\), there is a global presentation

\[
0\longrightarrow\mathcal O_Y(-S)
\longrightarrow I_A\longrightarrow T\longrightarrow0.
\tag{C16}
\]

Twisting by \(S\) gives

\[
0\longrightarrow\mathcal O_Y
\longrightarrow I_A(S)
\longrightarrow i_*\omega_S(-A)\longrightarrow0.
\tag{C17}
\]

The vanishing already proved and \(H^1(\mathcal O_Y)=0\) show \(h^0(I_A(S))=1\). Thus \(S\) is the unique divisor in its complete linear system containing the actual \(A\).

Serre duality on \(S\) gives \(h^1(\omega_S(-A))=v\) and \(h^2(\omega_S(-A))=u\). Since \(H^1(\mathcal O_Y)=H^2(\mathcal O_Y)=0\), (C17) gives \(h^1(I_A(S))=v\). Moreover

\[
H^3(I_A(S))\simeq H^3(\mathcal O_Y(S))
\simeq H^0(\mathcal O_Y(-S))^*=0
\]

because \(S\) is nonzero and effective. The last part of (C17) has a surjection \(\mathbf C^u\to H^3(\mathcal O_Y)=\mathbf C\), so \(h^2(I_A(S))=u-1\). This proves (C4).

There is a further uniform effectivity restriction. Choose the bounded generation twist \(q_A\) with \(I_A(q_AH)\) globally generated. Since the nonempty \(A\) is lci of codimension two, this ideal has at least two independent generating sections. Multiplication by a nonzero section of \(\mathcal O_Y(S-q_AH)\) would inject their span into the one-dimensional \(H^0(I_A(S))\). Hence

\[
\boxed{H^0(Y,\mathcal O_Y(S-q_AH))=0.}
\tag{C18}
\]

This vanishing and nefness of \(S+qH\) do not assert that \(S\) lies in a bounded numerical region. They give no lower volume bound in every nef boundary direction.

## Canonical sections measure the tangent self-intersection

The restriction sequence is

\[
0\longrightarrow\omega_S(-A)\longrightarrow\omega_S
\longrightarrow\mathcal O_A(S)\longrightarrow0.
\tag{C19}
\]

Its first term has no global section. The cokernel of the injection \(H^0(\omega_S)\to H^0(\mathcal O_A(S))\) has a dimension \(c\) with \(0\le c\le v\). Curve duality and actual adjunction give

\[
h^1(\mathcal O_A(S))
=h^0(\mathcal O_A(A))=w.
\tag{C20}
\]

Since \(SA=2b_A-A^2\),

\[
\chi(\mathcal O_A(S))=SA+\chi(\mathcal O_A)=b_A-A^2.
\]

Thus \(h^0(\mathcal O_A(S))=b_A-A^2+w\), proving (C5). In particular

\[
\boxed{p-b-B_0\le-A^2\le p+B_v.}
\tag{C21}
\]

The ordinary-curve identity becomes

\[
\boxed{S\gamma
=2b_A-A^2+SC
=p+b_A-w+c+SC.}
\tag{C22}
\]

Hence \(S\gamma\) differs from \(p\) by a uniform additive error. A bound \(p\le P\) would yield the explicit full-support bound

\[
\boxed{
H^2S\le18K^2
\left(P+b+B_v+2(B_0+B_1+1)+qK\right).
}
\tag{C23}
\]

This uses the retained interior-curve functional estimate for the nef divisor \(S+qH\), and includes the full reducible and nonreduced support. It is a conversion theorem, not an independent bound for \(P\).

## The endpoint bound leaves a large obstruction differential

For \(T=i_*\mathcal O_S(-A)\), the local Ext sheaves are

\[
\mathcal H om_Y(T,T)=i_*\mathcal O_S,\qquad
\mathcal E xt^1_Y(T,T)=i_*\mathcal O_S(S),
\tag{C24}
\]

with no higher local Ext. The local-to-global spectral sequence therefore gives

\[
0\longrightarrow H^1(\mathcal O_S)
\longrightarrow\operatorname{Ext}^1_Y(T,T)
\longrightarrow H^0(\omega_S)
\xrightarrow{d_2}H^2(\mathcal O_S).
\tag{C25}
\]

Both spaces joined by \(d_2\) have dimension \(p\). Put \(e_T=\dim\operatorname{Ext}^1(T,T)\) and \(q_S=h^1(\mathcal O_S)\). Then

\[
\boxed{\dim\ker d_2=e_T-q_S,\qquad
\operatorname{rank}d_2=p-e_T+q_S.}
\tag{C26}
\]

The endpoint theorem bounds \(e_T\) and \(q_S\). It bounds the kernel and cokernel of \(d_2\), but not its rank or \(p\). The differential is the obstruction to deforming the line \(\mathcal O_S(-A)\) with a first-order support deformation. A local projective-dimension-one presentation does not make this global differential zero.

Presentation (C16) does not remove this issue: it shows that deformations of the support fixing the embedded \(A\) have no nontrivial first-order parameter, since \(h^0(I_A(S))=1\). It does not identify all support deformations with that subspace.

Consequently any hypothetical escape in \(A^2\) or \(S\gamma\) within this actual sector must have \(p\to\infty\) and unbounded rank in (C26), while the endpoint Ext dimensions and the graded pair in (C4) remain bounded. This is a necessary interface, not a construction of such an escape. A uniform rank bound for this actual differential, or a separate bound for \(p\), would complete the regular-section estimate through (C21)–(C23).

## Boundary

The new deductions are the mixed vanishing (C3), the uniform \(v\)-bound (C15), the bounded graded pair (C4), uniqueness and the negative-twist vanishing (C18), and the canonical-section conversion (C21)–(C23).

They do not prove that \(d_2\) vanishes or bound its rank from the exterior point-object algebra. They do not turn a bound against the single bounded ideal \(I_A\) into a bound against a generator. The nef shift and interior ordinary-curve functional convert a canonical-section bound into a support bound; they do not supply that missing bound. No control example outside the actual sector, new marking calculation, or graph audit was used.
