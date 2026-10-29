# The full theta twist of an ideal kernel

Author: Lacia. Date: 2026-10-28. Status: exact ordinary and special-point transform calculations, with a conditional obstruction to global coherence; independent mathematical review pending. No frozen note is modified.

## Result

In the actual genus-two quotient sector, put \(L=\mathcal O_Y(-F)\), where \(F\) is a full fiber of the established morphism \(f:Y\to\mathbf P^1\). The spherical twist at \(L\) sends every ordinary ideal of a principal theta curve to its negative theta line bundle on the fiber:

\[
T_L(I_D)\simeq i_*\mathcal O_F(-D).
\tag{T1}
\]

For every point of the original source, including every special point, the twist is described by one actual convolution kernel. There is a sharp dichotomy: its point transform is either a coherent sheaf scheme-theoretically supported on one full fiber, or a genuine complex with positive-rank cohomology sheaves and support equal to all of \(Y\). An actual horizontal divisorial support forces the second alternative.

Full orthogonality also gives the useful effectivity exclusion

\[
\boxed{H^3(Y,M_x(F))=0,\qquad
H^0(Y,\mathcal O_Y(S_x-F))=0}
\tag{T2}
\]

for every original point sheaf and its full divisorial support. No regular tangent section, verticality, or removal of passive components is used.

The calculation does not prove that the second alternative occurs in an actual example, or exclude it for all eligible kernels. In particular it does not turn the whole point family into coherent fiber sheaves merely from its ordinary behavior.

## Actual setting and the twist

Retain [the original-model genus-two quotient](ideal-kernel-genus-two-quotient.md), including the actual equivalence

\[
\Theta=\Phi_{I_{\mathcal Z}}^{X\to Y}:D^b(X)\xrightarrow{\sim}D^b(Y),
\qquad
p:\mathcal Z\to X,\quad e:\mathcal Z\to Y,
\qquad
f:Y\to\mathbf P^1.
\tag{T3}
\]

The original \(e\)-fibers are connected reduced nodal curves, there is no common source point, and the generic transposed fiber is smooth and geometrically integral. The general \(f\)-fiber is an abelian surface and its ordinary transposed curves are smooth principal theta translates. The morphism \(f\) has connected fibers, so

\[
\mathcal O_Y(F)=f^*\mathcal O_{\mathbf P^1}(1),
\qquad H^0(Y,\mathcal O_Y(F))=\mathbf C^2.
\tag{T4}
\]

The retained no-common-point [local Koszul calculation](source-point-object.md#the-torsion-line-and-its-nef-companion) makes

\[
M_x=L\iota_x^*I_{\mathcal Z}=\Theta(\mathcal O_x)
\tag{T5}
\]

a sheaf for every \(x\). Equivalently, the ideal kernel is flat over \(X\). At a nonordinary point its full torsion sequence is

\[
0\longrightarrow i_*T_x\longrightarrow M_x
\xrightarrow{q_x}I_{C_x}(-S_x)\longrightarrow0,
\qquad
T_x=\omega_{S_x}\otimes\lambda_x^{-1}.
\tag{T6}
\]

Here \(S_x\) is the entire effective Cartier support and \(C_x\) the entire residual curve. The line \(\lambda_x\) and every passive or multiple component are retained. The natural augmentation

\[
j_x:M_x\longrightarrow\mathcal O_Y
\tag{T7}
\]

has image \(I_{C_x}(-S_x)\) and kernel \(i_*T_x\). The same notation permits \(S_x=0\) at a flat transposed fiber.

Because \(Y\) is strict Calabi–Yau, \(L\) is spherical. We use the actual autoequivalence and its evaluation triangle

\[
\operatorname{RHom}(L,M)\otimes L\longrightarrow M
\longrightarrow T_L(M).
\tag{T8}
\]

The primary interface is [Seidel–Thomas, *Braid group actions on derived categories of coherent sheaves*, equation (1.1) and Theorem 1.2](https://arxiv.org/pdf/math/0001043v2#page=3): its Fourier–Mukai kernel is the cone of \(L^\vee\boxtimes L\to\mathcal O_\Delta\).

## The ordinary theta calculation

Let \(D\subset F_b\) be an ordinary smooth theta curve in a smooth abelian fiber. There is an actual exact sequence

\[
0\longrightarrow L\longrightarrow I_D
\longrightarrow i_*\mathcal O_{F_b}(-D)\longrightarrow0.
\tag{T9}
\]

The right-hand term is a sheaf, not only its numerical class. Principal polarization and abelian-surface duality give

\[
H^j(F_b,\mathcal O_{F_b}(-D))=
\begin{cases}\mathbf C,&j=2,\\0,&j\ne2.\end{cases}
\tag{T10}
\]

The extension in (T9) is nonzero: a split extension would put the nonzero torsion sheaf on the right inside the torsion-free ideal \(I_D\). Its extension space is one-dimensional, since Cartier adjunction gives

\[
\operatorname{Ext}^1_Y(i_*\mathcal O_{F_b}(-D),L)
\simeq H^0(F_b,\mathcal O_{F_b}(D))\simeq\mathbf C.
\tag{T11}
\]

The boundary from \(\operatorname{Ext}^2(L,i_*\mathcal O_{F_b}(-D))\) to \(\operatorname{Ext}^3(L,L)\) is therefore an isomorphism: composition with the nonzero extension is the perfect Calabi–Yau Serre pairing between two one-dimensional spaces. Applying \(\operatorname{RHom}(L,-)\) to (T9) now gives

\[
\boxed{\operatorname{RHom}(L,I_D)=\mathbf C[0].}
\tag{T12}
\]

Its generator is the inclusion in (T9), proving (T1).

For comparison, the fibration has the precise cohomological splitting

\[
R^0f_*\mathcal O_Y=\mathcal O_{\mathbf P^1},\quad
R^1f_*\mathcal O_Y=\mathcal O_{\mathbf P^1}(-1)^{\oplus2},\quad
R^2f_*\mathcal O_Y=\mathcal O_{\mathbf P^1}(-2).
\tag{T13}
\]

One can prove this directly here. The general abelian fiber gives ranks \(1,2,1\). Leray over \(\mathbf P^1\), together with \(H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0\), gives

\[
H^0(R^1f_*\mathcal O_Y)=H^1(R^1f_*\mathcal O_Y)
=H^0(R^2f_*\mathcal O_Y)=0.
\]

In particular neither positive direct image has torsion, since a nonzero torsion sheaf on \(\mathbf P^1\) has a global section. Birkhoff–Grothendieck then makes both rank-two summands \(\mathcal O(-1)\). Finally \(H^3(Y,\mathcal O_Y)=\mathbf C\) makes the rank-one second direct image \(\mathcal O(-2)\). Thus

\[
H^0(Y,\mathcal O_Y(F))=\mathbf C^2,
\quad H^1(Y,\mathcal O_Y(F))=\mathbf C^2,
\quad H^2=H^3=0.
\tag{T14}
\]

Restriction identifies the second space with \(H^1(F_b,\mathcal O_{F_b})\), and the theta divisor sequence identifies this with \(H^1(D,\mathcal O_D)\). The latter isomorphism follows from the vanishing in (T10) and the nonzero dual map \(H^2(\mathcal O_{F_b}(-D))\to H^2(\mathcal O_{F_b})\). These facts give a second verification of (T12).

## The convolution retains every special point

Write \(\pi_X,\pi_Y\) for the projections of \(X\times Y\), and define

\[
\mathcal A=R\pi_{X*}
\bigl(I_{\mathcal Z}\otimes\pi_Y^*L^\vee\bigr),
\qquad
\mathcal Q=\operatorname{Cone}
\bigl(\pi_X^*\mathcal A\otimes\pi_Y^*L
\xrightarrow{\mathrm{ev}}I_{\mathcal Z}\bigr).
\tag{T15}
\]

All products and pullbacks in (T15) are derived. Convolution with the twist kernel gives the equivalence

\[
\Phi_{\mathcal Q}=T_L\circ\Theta.
\tag{T16}
\]

Perfect base change identifies, for every \(x\),

\[
L\iota_x^*\mathcal A=R\Gamma(Y,M_x(F)),
\qquad
L\iota_x^*\mathcal Q=T_L(M_x)=:Q_x.
\tag{T17}
\]

In the first expression \(\iota_x\) denotes the inclusion of \(x\) in \(X\), and in the second it denotes the corresponding fiber inclusion in the product. Thus (T15) supplies the full extending kernel, not merely the generic point transform or its Chern character. The inverse-image relation is

\[
\mathcal A^\vee\simeq\Theta^{-1}(L),
\tag{T18}
\]

by the adjoint formula and relative duality. It is a spherical rank-one perfect complex; no assertion that it is a line bundle or a torsion-free sheaf is made.

## Orthogonality excludes an effective whole-fiber part

Fix any source point \(x\), and choose an ordinary \(x'\ne x\). The actual monomorphism \(L\hookrightarrow M_{x'}=I_{D_{x'}}\) from (T9) gives

\[
\operatorname{Hom}(M_x,L)
\hookrightarrow\operatorname{Hom}(M_x,M_{x'})=0.
\tag{T19}
\]

The last vanishing is full faithfulness applied to distinct point sheaves. Serre duality gives the first assertion in (T2).

Applying \(\operatorname{Hom}(-,L)\) to the full torsion sequence (T6) gives

\[
\operatorname{Hom}(M_x,L)
\simeq\operatorname{Hom}(I_{C_x}(-S_x),L)
\simeq H^0(Y,\mathcal O_Y(S_x-F)).
\tag{T20}
\]

The first isomorphism uses the absence of maps from a torsion sheaf to a line bundle. The second uses normality of the smooth \(Y\): a morphism from a codimension-two ideal to a line bundle extends across that codimension-two subset, so \(\mathcal Hom(I_{C_x},\mathcal O_Y)=\mathcal O_Y\). A nonzero section in (T20) remains nonzero after precomposition with the surjection \(q_x\), and after composition with the injection into \(M_{x'}\). Thus there is no cancellation on the torsion part.

This proves (T2) on the entire original support. In particular

\[
S_x\not\ge F_b
\quad\text{for every full fiber }F_b,
\tag{T21}
\]

and the stronger exclusion is that \(S_x-F\) is not linearly equivalent to any effective divisor.

## Exact pointwise cohomology and the support dichotomy

Put

\[
V_i(x)=H^i(Y,M_x(F)),\qquad v_i=\dim V_i(x),
\qquad
\epsilon_x:V_0(x)\otimes L\to M_x.
\tag{T22}
\]

Equation (T2) gives \(V_3=0\). The Euler characteristic is constant in the original flat point family, and (T12) computes its ordinary value. Therefore

\[
v_0-v_1+v_2=1.
\tag{T23}
\]

The cohomology sequence of the actual cone gives

\[
\begin{gathered}
\mathcal H^{-1}(Q_x)=\ker\epsilon_x,\\
0\longrightarrow\operatorname{coker}\epsilon_x
\longrightarrow\mathcal H^0(Q_x)
\longrightarrow V_1(x)\otimes L\longrightarrow0,\\
\mathcal H^1(Q_x)=V_2(x)\otimes L,
\qquad \mathcal H^j(Q_x)=0\quad(j\notin\{-1,0,1\}).
\end{gathered}
\tag{T24}
\]

Let \(r\in\{0,1\}\) be the generic rank of \(\epsilon_x\). Then

\[
\begin{aligned}
\operatorname{rk}\mathcal H^{-1}(Q_x)&=v_0-r,\\
\operatorname{rk}\mathcal H^1(Q_x)&=v_2,\\
\operatorname{rk}\mathcal H^0(Q_x)&=1-r+v_1
=(v_0-r)+v_2.
\end{aligned}
\tag{T25}
\]

The kernel in (T24) is torsion-free, since it is a subsheaf of a sum of copies of \(L\). It vanishes exactly when its rank vanishes. Hence the following conditions are equivalent:

* \(Q_x\) is a coherent sheaf in degree zero.
* \(V_0(x)=\mathbf C\), \(V_1(x)=V_2(x)=0\), and its evaluation \(L\to M_x\) has rank one.
* The support of the entire complex \(Q_x\), meaning the union of its cohomology supports, is a proper subset of \(Y\).

Indeed, coherence and (T23) force \(v_0=r=1\), \(v_1=v_2=0\). Conversely these conditions make the evaluation injective and the cone a sheaf. If they fail, (T25) makes \(\mathcal H^0(Q_x)\) and at least one neighboring cohomology sheaf have positive rank. The output is therefore a genuine complex, not a shift of a coherent sheaf, and its support is all of \(Y\).

In the coherent case the support is scheme-theoretically a single full fiber. To see this without discarding torsion, let \(u:L\to M_x\) be its generating section. The composite \(j_xu\) is a nonzero section \(s_b\) of \(\mathcal O_Y(F)\), whose divisor is one full fiber by (T4).

The augmentation (T7) retains the identity

\[
j_x(a)b=j_x(b)a
\tag{T26}
\]

for local sections \(a,b\) of \(M_x\). This identity holds in the ideal \(I_{\mathcal Z}\subset\mathcal O_{X\times Y}\) and survives ordinary base change to the flat ideal sheaf fiber (T5). Applying it to \(u\) shows that multiplication by \(s_b\) on \(M_x\) factors through \(u:L\to M_x\). Consequently \(s_b\) annihilates

\[
Q_x=\operatorname{coker}(L\xrightarrow{u}M_x).
\tag{T27}
\]

This proves the asserted full-fiber support, including its scheme structure and every original torsion contribution.

## Horizontal support forces a genuine complex

The quotient in (T6) gives

\[
\operatorname{Hom}(L,M_x)\longrightarrow
H^0(Y,I_{C_x}(F-S_x)).
\tag{T28}
\]

If the space on the right is zero, every degree-zero evaluation lands in the torsion \(i_*T_x\). Then \(r=0\), so (T23)–(T25) force the full-support complex alternative.

In particular, this happens whenever \(S_x\) is not an effective subdivisor of a single full fiber. A nonzero section of \(\mathcal O_Y(F-S_x)\), multiplied by the canonical section of \(S_x\), would otherwise give a nonzero section of \(\mathcal O_Y(F)\) whose full-fiber divisor contains \(S_x\). Thus

\[
\boxed{
S_x\text{ horizontal, or }S_x\not\le F_b\text{ for every }b
\quad\Longrightarrow\quad
Q_x\text{ is a genuine complex of full support}.
}
\tag{T29}
\]

The same sufficient criterion in (T28) includes residual schemes not contained in any appropriate full fiber. It does not require the tangent system to have a regular section. A wholly passive or nonreduced support is tested with its original multiplicities.

Even if \(S_x\le F_b\), coherence is not automatic. The section of \(I_{C_x}(F-S_x)\) must lift through the actual extension (T6), its degree-zero evaluation must be the unique section, and both higher spaces in (T22) must vanish. These are exactly the missing pointwise conditions in (T24).

## The vertical defect over a singular fiber remains

The ordinary theta calculation takes place on smooth abelian fibers. It does not justify the claim that the higher cohomology of \(\mathcal A\) is supported only in codimension at least two on \(X\): entire source leaves over singular \(f\)-fibers may contribute.

One can isolate the issue even at a flat transposed point. Suppose \(M_x=I_D\), the actual curve \(D\) is scheme-theoretically contained in \(F_b\), and \(h^0(D,\mathcal O_D)=1\). The ordinary transposed polynomial gives \(h^1(D,\mathcal O_D)=2\). Using (T14), its ideal sequence identifies

\[
\begin{gathered}
V_0(x)=\mathbf C,\\
V_1(x)=\ker\left[H^1(Y,\mathcal O_Y(F))
\xrightarrow{\rho_D}H^1(D,\mathcal O_D)\right],\\
V_2(x)=\operatorname{coker}\rho_D.
\end{gathered}
\tag{T30}
\]

Both spaces in the displayed map have dimension two. On an ordinary smooth theta fiber \(\rho_D\) is an isomorphism, as proved above. For an arbitrary singular fiber, neither flatness nor constancy of Euler characteristic proves that it remains an isomorphism. If \(\rho_D\) drops rank, (T24) gives a genuine complex with positive-rank middle and first cohomology sheaves. If \(h^0(\mathcal O_D)>1\), the additional degree-zero curve cohomology must also be retained; formula (T30) is not asserted in that case.

Thus the whole twist is always an actual derived equivalence with the full kernel (T15). Global coherent fiber support would require the criterion following (T25) at every point. The present calculation proves that criterion on the ordinary locus and supplies exact obstructions elsewhere. It does not infer the criterion from generic coherence, replace \(\mathcal A^\vee\) by a line bundle, or erase horizontal or singular-fiber contributions.
