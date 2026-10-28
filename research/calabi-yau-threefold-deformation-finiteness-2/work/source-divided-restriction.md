# The divided endpoint restriction is uniformly bounded

Date: 2026-10-28. Status: an actual Fourier–Mukai vanishing and bounded passive-cohomology deduction, awaiting independent review. Frozen support packets remain unchanged.

## Result

The endpoint restriction term left by passive separation has a uniform bound in the actual ideal-kernel sector. The argument uses the original equivalence and the total nodal incidence; it does not regard the divided surface as a new point-object support.

At a noncommon nonflat source point, retain

\[
0\longrightarrow T\longrightarrow M_x\longrightarrow I_C(-S)\longrightarrow0,
\qquad
T=\omega_S\otimes\lambda^{-1},
\tag{1}
\]

and write the frozen passive separation as

\[
S=D+R,
\qquad
\lambda|_R=\omega_R(A_R+2D),
\qquad
w=h^0\bigl(R,\mathcal O_R(-D-A_R)\bigr).
\tag{2}
\]

The actual transformed sheaf satisfies

\[
\boxed{H^0(Y,M_x)=H^1(Y,M_x)=0.}
\tag{3}
\]

Consequently \(H^0(T)=H^1(T)=0\), and the restriction sequence gives

\[
\boxed{
H^0(R,T|_R)
\simeq H^1(D,\omega_D\otimes\lambda_D^{-1})
\simeq H^1(D,\lambda_D)^\vee,
\qquad
w=h^1(D,\lambda_D),
}
\tag{4}
\]

where \(\lambda_D=\lambda|_D\). The right side is uniformly bounded because \(D\) is bounded and its reduced primes are passive. Every shared nilpotent layer is retained.

The full original function algebra is therefore uniformly bounded as well:

\[
\boxed{h^0(S,\mathcal O_S)\le N}
\tag{5}
\]

for one constant in the retained bounded parameter frame. The remaining active–passive completion condition no longer needs an independent bound for \(w\). The mixed-branch projective tangent variation, and the corresponding first-cohomology error on an omitted passive pencil, remain separate.

The same sequences also bound \(h^1(S,\mathcal O_S)\). No bound for \(h^2(S,\mathcal O_S)\) is inferred.

## The actual inverse-image triangle

Let

\[
\Theta=\Phi^{X\to Y}_{I_{\mathcal Z}},
\qquad
p:\mathcal Z\to X,
\qquad
e:\mathcal Z\to Y,
\qquad
G=\Theta^{-1}(\mathcal O_Y).
\]

Both \(X,Y\) are smooth strict projective CY threefolds. The original map \(e\) is a flat family of connected reduced nodal curves, smooth in general, and \(p\) has a smooth integral generic curve. In particular \(p_*\mathcal O_{\mathcal Z}=\mathcal O_X\).

The [Fourier–Mukai companion](source-divided-hom.md) establishes the triangle

\[
\boxed{
\mathcal O_X[3]\longrightarrow G\longrightarrow V[2]
\longrightarrow\mathcal O_X[4],
\qquad V=p_*\omega_{\mathcal Z}.
}
\tag{6}
\]

The relevant geometric and derived inputs are as follows.

First, \(\mathcal Z\) has rational Gorenstein singularities. At a node it is locally \(uv=f(y_1,y_2,y_3)\), with \(f\ne0\) because the general original curve is smooth. A suitable transverse base line gives the Du Val surface \(uv=t^m\). Flat deformation of that rational surface singularity gives rationality of the total space by [Elkik, §IV, Théorème 2, printed p. 145](https://gdz.sub.uni-goettingen.de/fulltext/PPN356556735_0047/00000151?_format=xml). Smooth points require no argument.

Second, apply Kollár's canonical-direct-image theorem to a projective resolution of \(\mathcal Z\). Rationality identifies its derived canonical pushforward with \(\omega_{\mathcal Z}\). Torsion-freeness and decomposition give \(Rp_*\omega_{\mathcal Z}\simeq V\oplus L[-1]\), where \(L\) is rank-one torsion-free. Higher direct images vanish because they vanish on the generic curve fiber. Duality and \(p_*\mathcal O_{\mathcal Z}=\mathcal O_X\) identify \(L^\vee\simeq\mathcal O_X\), and the dual unit embeds \(L=I_W\) into \(\mathcal O_X\).

The actual equivalence forces \(W\) to be empty. Otherwise \(H^0(L)=0\), so CY Serre duality gives \(\operatorname{Ext}^3(L,\mathcal O_X)=0\). In the dual ideal triangle below, the two off-diagonal maps \(V[1]\to\mathcal O_X\) and \(L\to\mathcal O_X[3]\) then vanish. Its cone splits as \(\mathcal O_W\) plus a complex with nonzero cohomology \(\mathcal O_X\) in degree \(-3\). This contradicts simplicity of \(G=\Theta^{-1}(\mathcal O_Y)\). Therefore \(L=\mathcal O_X\), and

\[
Rp_*\omega_{\mathcal Z}\simeq V\oplus\mathcal O_X[-1].
\tag{7}
\]

This derivation does not assume that \(p\) is flat or equidimensional. It also proves the needed trace identification directly from the actual equivalence rather than using a statement about top direct images beyond the checked torsion-freeness and decomposition theorem.

Finally, set \(E=R\pi_{X*}I_{\mathcal Z}\), with \(\pi_X:X\times Y\to X\). Strictness of \(Y\) and the ideal sequence give

\[
E\longrightarrow\mathcal O_X\oplus\mathcal O_X[-3]
\longrightarrow Rp_*\mathcal O_{\mathcal Z}.
\tag{8}
\]

Relative duality and the adjoint Fourier–Mukai formula identify \(E^\vee=G\) and

\[
(Rp_*\mathcal O_{\mathcal Z})^\vee
\simeq Rp_*\omega_{\mathcal Z}[1]
\simeq V[1]\oplus\mathcal O_X.
\tag{9}
\]

In the dual of (8), the \(\mathcal O_X\)-component of the trace is an isomorphism. The map from \(V[1]\) to \(\mathcal O_X\) is zero by negative Ext. Cancelling the isomorphic summands, including the harmless off-diagonal component, gives (6). The companion records the primary source interfaces and this cancellation in detail.

There is no local-freeness or projective-dimension assumption on \(V\) in the next step. For \(i=0,1\), both

\[
\operatorname{Hom}(\mathcal O_X[3],\mathcal O_x[i])=0,
\qquad
\operatorname{Hom}(V[2],\mathcal O_x[i])=0
\]

by negative Ext. Triangle (6) gives \(\operatorname{Hom}(G,\mathcal O_x[i])=0\). The actual equivalence identifies this with \(\operatorname{Hom}(\mathcal O_Y,M_x[i])\), proving (3). This is hypercohomological vanishing for the actual transformed point object; at the noncommon point in (1) that object is the displayed sheaf.

## Vanishing for the original torsion line

The quotient in (1) has no global sections. Indeed

\[
I_C(-S)\subset\mathcal O_Y(-S),
\qquad H^0(Y,\mathcal O_Y(-S))=0
\]

for nonempty effective \(S\) on connected projective \(Y\). The long exact sequence of (1), together with (3), therefore gives

\[
\boxed{H^0(S,T)=H^1(S,T)=0.}
\tag{10}
\]

This is stronger than the previously retained simplicity vanishing \(H^0(\omega_S\otimes T)=0\). The latter did not imply (10); the new input is the global inverse-image triangle (6).

Surface duality also gives \(H^1(S,\lambda)=H^2(S,\lambda)=0\). Neither statement asserts that the full support is reduced, normal, or has bounded degree already.

## Restriction through the bounded common divisor

Tensor the Cartier residual sequence

\[
0\longrightarrow\mathcal O_D(-R)
\longrightarrow\mathcal O_S
\longrightarrow\mathcal O_R\longrightarrow0
\]

by the invertible line \(T\). Since \(K_Y\simeq\mathcal O_Y\), adjunction gives

\[
T|_D(-R)
=\mathcal O_D(S-R)\otimes\lambda_D^{-1}
=\omega_D\otimes\lambda_D^{-1}.
\]

Thus the exact sequence is

\[
0\longrightarrow\omega_D\otimes\lambda_D^{-1}
\longrightarrow T
\longrightarrow T|_R\longrightarrow0.
\tag{11}
\]

It remains exact when \(D\) and \(R\) share prime components and nilpotent layers. The restriction is the ordinary restriction of the original invertible torsion line, and

\[
T|_R\simeq\mathcal O_R(-D-A_R)
\tag{12}
\]

by (2). Equation (10), the cohomology sequence of (11), and Serre duality on the full Gorenstein Cartier surface \(D\) prove (4).

For the bound, it would already suffice to know \(H^0(T)=0\): the same sequence injects \(H^0(T|_R)\) into \(H^1(\omega_D\lambda_D^{-1})\). The first-cohomology vanishing in (10) supplies the equality in (4).

## Uniform cohomology on all passive layers

Every reduced prime \(P\) of \(D\) is passive, so

\[
(\lambda|_P)^{\otimes2}\simeq\mathcal O_P.
\tag{13}
\]

The bounded divisor \(D\) has a uniformly bounded number of prime layers, with repeated occurrences of a multiple prime retained. Filter \(\lambda_D\) by removing those layers successively. Each quotient has the form

\[
\lambda|_P\otimes\mathcal O_P(-D'),
\tag{14}
\]

where \(P\) and the preceding partial divisor \(D'\) range over bounded families. The degree-zero nef-line theorem on bounded Cartier surfaces bounds the two-torsion lines in (13). Hence every layer in (14) has uniformly bounded cohomology. The long exact sequences and the bounded number of layers give constants \(B_i\) such that

\[
\boxed{h^i(D,\lambda_D)\le B_i\qquad(i=0,1,2).}
\tag{15}
\]

The [cohomology companion](source-divided-cohomology.md#every-passive-nilpotent-layer-is-retained) gives the complete filtration and an equivalent direct use of the retained nef-line theorem. This argument does not claim that \(\lambda_D\) itself is torsion. Arbitrary nilpotent gluing is bounded through its actual layers.

Equations (4) and (15) prove the desired uniform estimate \(w\le B_1\).

## The original function algebra and the remaining interface

The two actual Cartier sequences from [the active–passive algebra note](source-active-passive-algebra.md#the-remaining-function-term) give

\[
h^0(\mathcal O_S)
\le h^0(\mathcal O_D)
+h^0(\mathcal O_{A_R}(-D))
+w.
\tag{16}
\]

Both \(D\) and \(A_R\) are bounded, and \(w\) is now bounded by (15). This proves (5) for the complete nonreduced algebra, with no substitution by its reduced components or by \(H^0(\mathcal O_R)\). In particular the actual extension budget \(n\le\dim\operatorname{Ext}^1(Q,T)\le n+1\) is uniformly bounded too.

There is a direct first-cohomology consequence. Equation (11) and \(H^1(T)=0\) give

\[
H^1(R,T|_R)\hookrightarrow
H^2(D,\omega_D\lambda_D^{-1}),
\]

whose dimension is bounded by (15) and surface duality. The same two Cartier sequences used for (16) therefore give

\[
\begin{aligned}
h^1(\mathcal O_S)
&\le h^1(\mathcal O_R(-D))+h^1(\mathcal O_D)\\
&\le h^1(T|_R)+h^1(\mathcal O_{A_R}(-D))
+h^1(\mathcal O_D).
\end{aligned}
\tag{17}
\]

Every term on the right is bounded. This retains all nilpotent layers but supplies no corresponding control of \(h^2(\mathcal O_S)\).

The full residual estimate from that note still includes

\[
\delta=h^1\bigl(D,\mathcal O_D(-R)\bigr).
\tag{18}
\]

This differs from \(h^1(D,\lambda_D)\) in (4). No identification or automatic bound for (18) is made here. Its shared-component layers are controlled; its remaining omitted-pencil factor belongs to the separately studied mixed-branch variation.

Accordingly, the [unified completion criterion](source-active-passive-completion.md) now needs only that remaining mixed-branch degree input: its earlier independent endpoint-restriction hypothesis has been established by (4)–(15). This does not assert that the mixed degree is bounded, that all support degrees are bounded, or that the ideal-kernel presentation exists on every CY threefold.

No source or support is replaced by an abstract sheaf model. The new vanishing uses the actual equivalence, proper connected transposed fibers, the globally nodal original incidence, and the canonical-direct-image theorem. All new deductions remain subject to independent review.
