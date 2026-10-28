# The actual tangent lift and the full extension algebra

Date: 2026-10-28. Status: a tangent-lift refinement and an endpoint self-extension bound, with complete arguments at the stated scope; awaiting independent review. The frozen mixed-residual duality is used without rederivation.

## Result

Retain the actual ideal-kernel equivalence at a noncommon nonflat source point, with intrinsic sequence

\[
0\longrightarrow T\xrightarrow{\iota}M\xrightarrow{\pi}Q\longrightarrow0,
\qquad
T=i_*\mathcal O_S(-A),\qquad Q=I_C(-S).
\tag{1}
\]

Here \(S\) is the full effective Cartier support, and \(A\) is the zero curve of an actual tangent section regular on all of \(S\). The residual lci curve \(C\) may have contained components, mixed components, and transverse nilpotent structure. Neither \(S\) nor \(C\) is replaced by its reduction.

Put

\[
R=H^0(S,\mathcal O_S),\quad n=\dim R,\quad
E=\operatorname{Ext}^1_Y(Q,T),\quad m=\dim E.
\]

The retained [extension-algebra theorem](source-multiple-tangent.md#the-function-algebra-acts-faithfully-on-the-extension) gives

\[
R\hookrightarrow E,\qquad \epsilon:=m-n\in\{0,1\}.
\tag{2}
\]

Let \(B_0\) be the uniform bound for \(h^0(A,\mathcal O_A(A))\) obtained from the generated line \(\mathcal O_A(qH-A)\). The new refinement is

\[
\boxed{SC\le2(B_0+m)\le2(B_0+n+1).}
\tag{3}
\]

It follows from the actual Kodaira–Spencer lift of the tangent section and a direct Euler-characteristic estimate. The [faithful restriction theorem](source-nonreduced-budget.md#faithful-restriction-lemma) supplies \(n\le B_1\), so (3) is uniform for every full Cartier support with a regular actual tangent section:

\[
\boxed{SC\le2(B_0+B_1+1).}
\tag{4}
\]

There is also a complementary bound for the deformation spaces of the two endpoints. Writing \(f=\dim\operatorname{Ext}^1_Y(T,Q)\), one has

\[
\boxed{
\dim\operatorname{Ext}^1_Y(T,T),\
\dim\operatorname{Ext}^1_Y(Q,Q)
\le3-\epsilon+f,
\qquad
f\le n+B_0+h^1(A,\mathcal O_A).
}
\tag{5}
\]

In particular \(h^1(S,\mathcal O_S)\) is uniformly bounded throughout this regular-section sector. These are bounds for actual global algebras and extension spaces, not a replacement for a bound on the degree of \(S\).

## Retained mixed-residual input

Use the actual scheme intersection and restricted ideal

\[
D=C\cap S,\qquad
\mathcal J=I_C\otimes\mathcal O_S,\qquad
\mathcal K=\operatorname{Tor}^Y_1(\mathcal O_C,\mathcal O_S).
\tag{6}
\]

The last sheaf is globally the kernel of \(\mathcal O_C(-S)\to\mathcal O_C\). The twist by \(-S\) is included in this definition. Let \(D_1\) be the pure one-dimensional quotient of \(D\), obtained by removing its largest zero-dimensional torsion subsheaf. Empty \(D_1\) is allowed.

The frozen [mixed duality theorem](source-mixed-residual-duality.md#the-actual-overlap-line), equations (D4) and (D18), gives

\[
\mathcal K(A)\simeq\omega_{D_1},
\qquad
0\longrightarrow\mathcal K(A)
\longrightarrow\mathcal J(A)
\longrightarrow I_{D/S}(A)\longrightarrow0.
\tag{7}
\]

This uses the equality of the actual relative dualizing restrictions on the whole intersection scheme. It retains all finite torsion of \(D\); only the one-dimensional dualizing module belongs to \(D_1\).

The same packet gives, by Cartier adjunction and Calabi–Yau Serre duality,

\[
\operatorname{Ext}^j_Y(T,Q)
\simeq H^{j-1}(S,\mathcal J(A)),
\qquad
h^1(\mathcal J(A))=m\le n+1.
\tag{8}
\]

The use of \(\mathcal J\), instead of replacing it by \(I_{D/S}\), is essential when the residual curve has a contained part. Finally the frozen [Euler calculation](source-mixed-residual-structure.md#the-euler-formula-bounds-the-residual-degree-correction), equation (M22), says exactly

\[
\boxed{SC=\chi(\mathcal O_{D_1})+\chi(\mathcal O_D(A)).}
\tag{9}
\]

Thus the finite torsion term is already included in the second summand of (9). The present note refines the estimates applied to this identity, not the duality statement itself.

## The actual tangent section lifts globally

**Lemma.** Every actual tangent section \(s_v\in H^0(S,\mathcal O_S(A))\), associated to a source vector \(v\in T_xX\), is the image of a global section

\[
\widetilde s_v\in H^0(S,\mathcal J(A)).
\tag{10}
\]

If \(s_v\) is regular, the image of

\[
H^0(\mathcal J(A))\longrightarrow H^0(I_{D/S}(A))
\tag{11}
\]

contains the full \(n\)-dimensional subspace \(R s_v\).

**Proof.** Let \(\xi_v\in\operatorname{Ext}^1_Y(M,M)\) be the Kodaira–Spencer class of the actual point-object family in direction \(v\). The composite

\[
T\xrightarrow{\iota}M
\xrightarrow{\xi_v}M[1]
\xrightarrow{\pi[1]}Q[1]
\tag{12}
\]

is a global element of \(\operatorname{Ext}^1_Y(T,Q)\). By (8), it is a global section of \(\mathcal J(A)\). It remains to identify its image under \(\mathcal J(A)\to\mathcal O_S(A)\).

Use the retained local incidence presentation

\[
f_t=ha+t\alpha+O(t^2),\qquad
g_t=hb+t\beta+O(t^2),
\qquad I_C=(a,b),\quad S=(h).
\tag{13}
\]

The point sheaf has local resolution

\[
M=\operatorname{coker}
\left[\mathcal O_Y
\xrightarrow{\ h(-b,a)\ }
\mathcal O_Y^{\oplus2}\right].
\tag{14}
\]

The local resolution \([\mathcal O_Y\xrightarrow h\mathcal O_Y]\) of \(T\) maps to (14) by the identity in degree \(-1\) and the column \((-b,a)\) in degree zero. The quotient to \(Q\) is the row \((a,b)\). Differentiating the relation in (14) gives the local representative \((-\beta,\alpha)\) of \(\xi_v\). Therefore (12) is represented by

\[
-a\beta+b\alpha
\quad\text{in}\quad I_C/hI_C.
\tag{15}
\]

Its image modulo \(h\) is, up to the harmless common sign, the actual determinant section \(a\beta-b\alpha\). This is precisely \(s_v\). The composite (12) is global, so no choice of local lifts of that determinant has to be glued separately.

For regular \(s_v\), multiplication injects \(\mathcal O_S\) into \(I_{D/S}(A)\). Since (10) is a global lift, multiplication of it by every element of \(R\) lifts the corresponding element of \(R s_v\). Thus (11) has an image of dimension at least \(n\), including all nilpotent functions. ∎

The lift uses the actual family. A section of \(I_{D/S}(A)\) chosen without that origin need not lift through (7).

## The sharp residual estimate

The Cartier sequence for \(A\) gives

\[
h^0(\mathcal O_S(A))\le n+B_0.
\tag{16}
\]

Write \(u=h^0(I_{D/S}(A))\). A regular tangent section gives \(u\ge n\). Since \(\mathcal K(A)\) has dimension at most one, (7) also gives

\[
h^1(I_{D/S}(A))\le m.
\tag{17}
\]

The evaluation sequence on the full \(D\) consequently yields

\[
\begin{aligned}
h^0(\mathcal O_D(A))
&\le h^0(\mathcal O_S(A))-u+h^1(I_{D/S}(A))\\
&\le B_0+m.
\end{aligned}
\tag{18}
\]

For the other term, let \(r\) be the rank of the map in (11). The new lift proves \(r\ge n\). The long exact sequence of (7), followed by curve duality, therefore gives

\[
\begin{aligned}
h^0(\mathcal O_{D_1})
&=h^1(\mathcal K(A))\\
&\le (u-r)+h^1(\mathcal J(A))\\
&\le B_0+m.
\end{aligned}
\tag{19}
\]

Apply \(\chi\le h^0\) to each term of (9). Equations (18)–(19) prove

\[
SC\le2(B_0+m)\le2(B_0+n+1).
\tag{20}
\]

There is no separate \(qK\) term: the degree of the overlap line and the finite torsion have already been combined in the exact Euler formula (9). For proper residual intersection, \(D_1\) is empty, and the sharper one-term estimate is

\[
SC=\operatorname{length}D\le B_0+m\le B_0+n+1.
\tag{21}
\]

Even without the new lift, the retained cohomology bounds and (9) give \(SC\le2B_0+3n+2\). The actual lift removes one further copy of \(n\).

With \(n\le B_1\), (20) combines with the existing nef shift \(S+qH\) to give

\[
-qK\le SC\le2(B_0+B_1+1).
\tag{22}
\]

The frozen residual-line argument then bounds the whole residual schemes and their dualizing lines before the support degree is bounded. If in addition \(A^2\ge-L\), the all-genus nef-functional estimate gives

\[
\boxed{H^2S\le
18K^2\bigl(qK+2b+L+2(B_0+B_1+1)\bigr).}
\tag{23}
\]

Thus the remaining support-degree input is the full tangent self-intersection estimate, not a nilpotent global-function or mixed-residual term.

## Endpoint self-extension bound

Here is a separate consequence of the actual simplicity and point-object tangent dimension. It does not assume that \(C\) meets \(S\) properly.

The retained endpoint identities are

\[
\operatorname{End}(T)=R,\quad
\operatorname{End}(Q)=\mathbf C,\quad
\operatorname{Hom}(T,Q)=\operatorname{Hom}(Q,T)=0,
\]

\[
\operatorname{End}(M)=\mathbf C,
\qquad \dim\operatorname{Ext}^1(M,M)=3.
\tag{24}
\]

Let \(e\in E\) be the actual extension class. Its annihilator in \(R\) is zero by (2). Applying \(\operatorname{Hom}(-,T)\) to (1) gives \(\operatorname{Hom}(M,T)=0\), and the exact segment

\[
0\longrightarrow E/Re
\longrightarrow\operatorname{Ext}^1(M,T)
\longrightarrow\operatorname{Ext}^1(T,T)
\longrightarrow\operatorname{Ext}^2(Q,T).
\tag{25}
\]

Also \(\operatorname{Hom}(M,Q)=\mathbf C\), because \(\operatorname{Hom}(T,Q)=0\). In the sequence obtained from \(\operatorname{Hom}(M,-)\), the map \(\operatorname{End}(M)\to\operatorname{Hom}(M,Q)\) is an isomorphism, sending the identity to \(\pi\). Hence

\[
\operatorname{Ext}^1(M,T)\hookrightarrow\operatorname{Ext}^1(M,M).
\tag{26}
\]

Calabi–Yau Serre duality gives \(\dim\operatorname{Ext}^2(Q,T)=f\). Since \(\dim(E/Re)=\epsilon\), equations (25)–(26) prove

\[
\dim\operatorname{Ext}^1(T,T)\le3-\epsilon+f.
\tag{27}
\]

For the quotient endpoint, \(\operatorname{Hom}(Q,M)=0\), since the connecting map \(\operatorname{End}(Q)\to E\) sends \(1\) to the nonzero \(e\). Moreover \(\operatorname{Hom}(T,M)=R\). The \(\operatorname{Hom}(-,M)\) sequence therefore gives

\[
\dim\operatorname{Ext}^1(Q,M)\le(n-1)+3=n+2.
\tag{28}
\]

In the \(\operatorname{Hom}(Q,-)\) sequence, the kernel of \(E\to\operatorname{Ext}^1(Q,M)\) is exactly \(\mathbf Ce\), so the kernel of \(\operatorname{Ext}^1(Q,M)\to\operatorname{Ext}^1(Q,Q)\) has dimension \(m-1\). The next term is \(\operatorname{Ext}^2(Q,T)\). Consequently

\[
\dim\operatorname{Ext}^1(Q,Q)
\le(n+2)-(m-1)+f
=3-\epsilon+f.
\tag{29}
\]

It remains to bound \(f\) from the curve data. Equations (7)–(8) give

\[
\begin{aligned}
f=h^0(\mathcal J(A))
&\le h^0(\mathcal K(A))+h^0(I_{D/S}(A))\\
&\le h^1(\mathcal O_{D_1})+n+B_0\\
&\le h^1(\mathcal O_A)+n+B_0.
\end{aligned}
\tag{30}
\]

For the last inequality, \(D_1\subset D\subset A\) gives a quotient of \(\mathcal O_A\), hence a surjection on \(H^1\); finite torsion has no \(H^1\). This proves (5). In the proper-intersection case \(\mathcal K=0\), so the \(h^1(\mathcal O_A)\) term can be omitted.

The local-to-global Ext sequence injects

\[
H^1(S,\mathcal O_S)\hookrightarrow\operatorname{Ext}^1_Y(T,T),
\tag{31}
\]

because \(\mathcal H om_Y(T,T)=i_*\mathcal O_S\). Thus the irregularity of the full, possibly nonreduced support is bounded by (27) and (30).

There is also an injection from the Hilbert tangent space of the residual lci curve into \(\operatorname{Ext}^1(Q,Q)\). Indeed \(\operatorname{Hom}(I_C,\mathcal O_Y)=\mathbf C\), and its map to \(\operatorname{Hom}(I_C,\mathcal O_C)\) is zero. Applying \(\operatorname{Hom}(I_C,-)\) to the ideal sequence therefore gives

\[
H^0(C,N_{C/Y})
=\operatorname{Hom}(I_C,\mathcal O_C)
\hookrightarrow\operatorname{Ext}^1(I_C,I_C)
\simeq\operatorname{Ext}^1(Q,Q).
\tag{32}
\]

All these dimensions are uniform because \(n\le B_1\) and \(h^1(\mathcal O_A)\le B_1+b\) on the bounded tangent-curve family. Serre duality also bounds the degree-two endpoint groups. Together with (2), (24), and (30), this bounds the dimension of the entire graded algebra \(\operatorname{Ext}^*(T\oplus Q,T\oplus Q)\).

## Scope

The full algebra \(R\), including its nilpotents, acts in the lift argument. Replacing it by the number of connected components would lose the subtraction used in (19). Its uniform bound comes from the nef adjoint and faithful restriction theorem, not from simplicity alone.

Neither a bounded endpoint Ext algebra nor bounded irregularity by itself bounds the degree or every local multiplicity of \(S\). The point sheaves \(M\) already have the fixed self-Ext pattern before any support bound. The new geometric consequence here is the sharper residual estimate (20), while the actual lower bound for \(A^2\) remains separate.

Every statement involving \(A\) assumes a regular actual tangent section on the whole support. If a fixed divisorial part is first removed from the tangent system, its corrected dualizing line must be retained; the present argument does not replace that corrected setting by (1).
