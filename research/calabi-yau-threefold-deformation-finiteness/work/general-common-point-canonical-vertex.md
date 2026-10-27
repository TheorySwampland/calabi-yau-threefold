# The canonical vertex of the common-point obstruction

Continuation: [the minimal-degree branch analysis](general-common-point-minimal-image-branch.md) gives either a fibration or b≤49 and L³≤98 when the actual full codimension-two base scheme is reduced. [Nonreduced trace](general-common-point-nonreduced-trace.md) identifies the remaining length problem.

Date: 2026-10-26. Status: a further necessary-condition theorem for the actual expected-codimension nodal common-point sector. The line-bundle descent is a standard consequence of the basepoint-free theorem; the local complete-intersection and dual-extension deductions below connect the categorical trace algebra to the canonical ample model. The deductions await independent mathematical review. They do not prove the required upper volume bound.

## The input

Use the setting and notation of the [source constraint](general-common-point-source-constraint.md) and the [polarization bound](general-common-point-polarization-bound.md). In particular, an actual ideal-kernel equivalence

\[
\Phi_{I_{\mathcal Z}}:D^b(Y)\xrightarrow{\sim}D^b(X)
\tag{1}
\]

has a flat family of connected reduced nodal curves, smooth in general, and every curve contains a fixed \(x\in X\). The full maximal-minor scheme \(B\subset Y\) of the gradient map has codimension two. The established consequences include

\[
\begin{gathered}
0\longrightarrow N^\vee\longrightarrow\mathcal O_Y^{\oplus3}
\xrightarrow{(s_1,s_2,s_3)} I_B\otimes L\longrightarrow0,\\
\det N=L,\qquad
H^1(B,\mathcal O_B)=0,\qquad L|_B\simeq\mathcal O_B,\\
b=h^0(B,\mathcal O_B),\qquad
L^3=2b,\qquad h^0(Y,L)=b+2.
\end{gathered}
\tag{2}
\]

Here \(L\) is nef and big, \(2L\) is globally generated, and \(B\) is a local complete intersection curve. The semiample contraction

\[
\varphi:Y\longrightarrow W
\tag{3}
\]

is birational, and the support of \(B\) is a union of whole one-dimensional fibers over a finite set. The normal ample model \(W\) is a Gorenstein canonical Calabi–Yau threefold, with

\[
K_W\simeq\mathcal O_W,\qquad
K_Y=\varphi^*K_W,\qquad
R\varphi_*\mathcal O_Y=\mathcal O_W.
\tag{4}
\]

The trace algebra and functional are

\[
A_B=H^0(B,\mathcal O_B),\qquad
\operatorname{im}\bigl(H^0(Y,L)\to A_B\bigr)=\ker\ell,
\qquad 0\ne\ell\in A_B^*.
\tag{5}
\]

The earlier argument proves that \(L\) is generated unless \(\ell\) is proportional to residue evaluation at one connected component \(B_i\). In that case the set-theoretic base locus is the whole \(B_i\), and no other component. A bound \(b\le9\) is already known when \(L\) is generated. The purpose here is to describe more precisely the remaining case.

## Cartier descent and the isolated base point

There is an ample Cartier line bundle \(A\) on \(W\) such that

\[
L=\varphi^*A.
\tag{6}
\]

This statement does not require a new descent theorem or the special geometry of \(B\). Since \(Y\) is smooth, \(K_Y=0\), and \(L\) is nef and big, the basepoint-free theorem makes \(|mL|\) free for every sufficiently large integer \(m\). Choose two consecutive such integers. Their contractions have the same Stein factor \(W\), so

\[
mL=\varphi^*A_m,\qquad
(m+1)L=\varphi^*A_{m+1}.
\tag{7}
\]

Set \(A=A_{m+1}\otimes A_m^{-1}\). Then (6) holds. The identity \(\varphi_*\mathcal O_Y=\mathcal O_W\) makes pullback on line bundles injective, so \(A^m=A_m\). Thus \(A\) is ample. This exact argument is written in [Liu, *Note on quasi-polarized canonical Calabi–Yau threefolds*, Lemma 2.1(2)](https://arxiv.org/pdf/1809.00481#page=2).

Projection formula gives

\[
H^0(W,mA)=H^0(Y,mL)\quad(m\in\mathbf Z),\qquad
\operatorname{Bs}|L|=\varphi^{-1}\operatorname{Bs}|A|
\tag{8}
\]

as sets, and indeed the base ideal upstairs is the pullback of the base ideal downstairs. Therefore, in the residual case of (5), \(|A|\) has exactly one base point \(p_i=\varphi(B_i)\). No index-two Cartier obstruction remains on \(W\) itself. An index issue can still appear on a subsequent involution quotient of \(W\), so this observation does not justify Cartier descent to such a quotient.

The complete numerical polarization data on \(W\) are

\[
A^3=2b,\qquad h^0(W,A)=b+2,\qquad
h^0(W,mA)=\frac b3m^3+\left(\frac{2b}3+2\right)m
\quad(m\ge1).
\tag{9}
\]

Thus the unresolved geometric problem concerns an ample Cartier polarization on a canonical threefold with a single isolated base point, together with the additional local structure below.

## The zero-dimensional complete intersection

Let \(t_j\in H^0(W,A)\) be the section descending from \(s_j\), and define

\[
T=V(t_1,t_2,t_3)\subset W.
\tag{10}
\]

The equality of the three generated ideals gives

\[
B=Y\times_W T
\tag{11}
\]

scheme-theoretically. Since \(V(s_1,s_2,s_3)=B\), the support of \(T\) is the finite set \(\varphi(B)\). The three sections therefore form a system of parameters in each local ring of \(W\) at a point of \(T\). The canonical threefold \(W\) is Cohen–Macaulay and Gorenstein. Consequently they form a regular sequence, and \(T\) is a zero-dimensional Gorenstein complete intersection. Its length is

\[
\operatorname{length}T=A^3=2b.
\tag{12}
\]

This uses the full three-minor ideal, rather than its radical. Replacing \(B\) or \(T\) by its reduced support would discard the information needed in the next calculation.

## The square-zero dual extension

Let \(K_Y(s_1,s_2,s_3)\) denote the Koszul complex in degrees \(-3,\ldots,0\). Since the ideal of \(B\) is locally generated by a regular sequence of length two, the only nonzero Koszul homology sheaves are

\[
\mathcal H^0(K_Y)=\mathcal O_B,\qquad
\mathcal H^{-1}(K_Y)=\omega_B\otimes L^{-3}|_B.
\tag{13}
\]

For clarity, the second formula follows from the excess kernel

\[
F=\ker\bigl((L^{-1}|_B)^{\oplus3}\to I_B/I_B^2\bigr).
\tag{14}
\]

It has rank one, and

\[
F=\det\bigl((L^{-1}|_B)^{\oplus3}\bigr)
\otimes\det(I_B/I_B^2)^{-1}
=L^{-3}|_B\otimes\omega_B,
\tag{15}
\]

using \(K_Y=0\). Locally the three generators can be changed to \((a,b,0)\), with \(a,b\) a regular sequence; the Koszul complex then verifies (13) directly.

Write

\[
\mathcal A=\varphi_*\mathcal O_B,\qquad
\mathcal A^\dagger=R^1\varphi_*(\omega_B\otimes L^{-3}|_B).
\tag{16}
\]

Both are supported on the finite set \(\varphi(B)\). The vanishing \(H^1(B,\mathcal O_B)=0\) implies \(R^1\varphi_*\mathcal O_B=0\). Curve duality and \(L|_B\simeq\mathcal O_B\) give \(\varphi_*\omega_B=0\). Thus, after choosing the same trivialization as in (5), each local summand of \(\mathcal A^\dagger\) is the vector-space dual of the corresponding summand of \(\mathcal A\).

The Koszul complex downstairs resolves \(\mathcal O_T\). Equation (6) and derived projection formula give

\[
R\varphi_*K_Y
=R\varphi_*L\varphi^*\mathcal O_T
=\mathcal O_T.
\tag{17}
\]

Push forward the truncation triangle from (13). The preceding vanishings place all three resulting terms in degree zero, and yield the exact sequence

\[
\boxed{
0\longrightarrow\mathcal A^\dagger
\longrightarrow\mathcal O_T
\longrightarrow\mathcal A
\longrightarrow0.
}
\tag{18}
\]

The last arrow is the natural algebra homomorphism induced by (11). In particular \(\mathcal A\) is an algebra quotient of \(\mathcal O_T\), not merely a vector space of the same dimension.

Let \(\mathcal J\) be its kernel. Its identification with \(\mathcal A^\dagger\) is \(\mathcal O_T\)-linear, and the action on the latter factors through \(\mathcal A\). It follows that

\[
\mathcal J^2=0,\qquad
\operatorname{Ann}_{\mathcal O_T}(\mathcal J)=\mathcal J.
\tag{19}
\]

For the second equality, the dual module of a finite-dimensional algebra is faithful: if \(a\ne0\), choose a functional \(f\) with \(f(a)\ne0\), and then \((af)(1)\ne0\).

Equivalently, write \(B=\coprod B_i\), set

\[
A_i=H^0(B_i,\mathcal O_{B_i}),\qquad b_i=\dim_{\mathbf C}A_i,
\tag{20}
\]

and let \(R_i=\mathcal O_{T,p_i}\). Then

\[
\boxed{
0\longrightarrow A_i^*
\longrightarrow R_i
\longrightarrow A_i
\longrightarrow0,\qquad
\operatorname{length}R_i=2b_i.
}
\tag{21}
\]

The square-zero kernel is a self-annihilating ideal in the Gorenstein algebra \(R_i\). No splitting of (21) as algebras is asserted. In particular it is not legitimate to replace \(R_i\) by the trivial extension \(A_i\oplus A_i^*\) without further information.

## The local hypersurface constraint

Every point \(p_i\in\varphi(B)\) is a compound Du Val point of \(W\).

Indeed, a crepant exceptional prime divisor over the canonical \(W\) must appear on the smooth crepant model \(Y\). Any prime divisor exceptional over the smooth \(Y\) has positive discrepancy, so cannot be crepant over \(W\). If a crepant divisor had center exactly \(p_i\), its appearance on \(Y\) would force \(\varphi^{-1}(p_i)\) to have dimension at least two. This contradicts the one-dimensional fiber property in the input.

The Gorenstein canonical threefold criterion says that the absence of a crepant exceptional divisor centered at a point is equivalent to the compound Du Val condition. See [Prokhorov, *On birational involutions of \(\mathbf P^3\)*, the criterion in the proof of Lemma 8.2](https://arxiv.org/pdf/1206.4985#page=17); this is the usual canonical-threefold criterion, independent of the Fano hypotheses of the surrounding lemma.

A compound Du Val local ring is a hypersurface of embedding dimension at most four. Combining this with (10) and (21), each \(R_i\) is an Artinian complete intersection of embedding dimension at most four, and hence

\[
\boxed{\qquad
\dim_{\mathbf C}\mathfrak m_{A_i}/\mathfrak m_{A_i}^2\le4.
\qquad}
\tag{22}
\]

This is a uniform bound on the number of local algebra generators. It is not a bound on \(b_i\): Artinian complete intersections of bounded embedding dimension can have arbitrarily large length. The actual trace functional \(\ell\), the square-zero ideal in (21), and the categorical deformation conditions must still be used to obtain a length estimate.

## A stable surface through the base point

A general \(H\in|A|\) is a Gorenstein stable surface, and the pair \((W,H)\) is log canonical, by [Kawamata, *On effective non-vanishing and base-point-freeness*, Proposition 4.2](https://arxiv.org/pdf/math/0003169#page=9). Adjunction and the all-integer intermediate cohomology vanishing give

\[
K_H=A|_H,\qquad K_H^2=2b,\qquad
h^1(H,\mathcal O_H)=0,\qquad
h^0(H,K_H)=b+1.
\tag{23}
\]

For example, \(h^0(H,K_H)=h^0(W,A)-1\) follows from

\[
0\longrightarrow\mathcal O_W
\longrightarrow\mathcal O_W(A)
\longrightarrow\omega_H
\longrightarrow0.
\tag{24}
\]

Thus this section lies two units above the classical Noether line:

\[
K_H^2=2p_g(H)-2.
\tag{25}
\]

Equation (25) does not itself give an upper bound for \(p_g\), and the cited theorem supplies log canonicity rather than a smooth or canonical surface section at the base point. One cannot apply smooth-surface classification there without checking this distinction.

## The minimal-degree image in the reduced case

There is a further consequence when \(B\) is reduced. Suppose that \(L\) is not generated and \(b\ge2\). The [trace-selection companion](general-common-point-trace-selection.md#the-reduced-exceptional-case) proves that the rational map \(|L|\), equivalently \(|A|\), has generic degree two. Let

\[
Z=\overline{\varphi_{|A|}(W)}\subset\mathbf P^{b+1}.
\tag{26}
\]

Then

\[
\boxed{\qquad \deg Z=b-1=\operatorname{codim}Z+1.\qquad}
\tag{27}
\]

Thus \(Z\) is a threefold of minimal degree.

To prove this, let \(p_i\) be the unique base point and let \(J\subset\mathcal O_{W,p_i}\) be the ideal generated by all sections of \(A\), after a local trivialization. Reducedness and connectedness give \(A_i=\mathbf C\), so (21) gives \(\operatorname{length}\mathcal O_{T,p_i}=2\). The parameter ideal \(I=(t_1,t_2,t_3)\) is contained in \(J\), and \(W\) is Cohen–Macaulay. Its Hilbert–Samuel multiplicity therefore satisfies

\[
1\le e(J)\le e(I)
=\operatorname{length}(\mathcal O_{W,p_i}/I)=2.
\tag{28}
\]

Three general global sections compute \(e(J)\) at the base point; away from it, their intersection consists of the inverse images of a general complementary linear section of \(Z\). Consequently

\[
2b=A^3=2\deg Z+e(J).
\tag{29}
\]

The multiplicity in (28) must therefore be even, hence equals two. This proves (27). The use of general generators to compute Hilbert–Samuel multiplicity is the standard minimal-reduction fact over an infinite residue field; a primary statement is recalled in [Bivià-Ausina–Huarcaya, *Global multiplicity, special closure and non-degeneracy of gradient maps*, §2](https://d-nb.info/1304421864/34).

The classical minimal-degree classification now confines this rational image to projective space, a quadric, a rational normal scroll or a cone of the corresponding type, including the cone over the Veronese surface; see [Prokhorov, Theorem 2.5.1](https://arxiv.org/pdf/1206.4985#page=5). It does not by itself bound the degree of a scroll, resolve the isolated base point, or control the finite involution quotient of the ample model.

## What the new condition does and does not settle

The residual obstruction is now attached to a concrete canonical hypersurface point. It is accompanied by an Artinian complete intersection \(R_i\), the quotient \(A_i\), its square-zero dual ideal, and the actual residue-valued functional in (5). This is stronger than specifying an arbitrary finite algebra and a hyperplane in its dual.

The [even-polarization companion](general-common-point-even-polarization.md) constructs unbounded formal threefold section rings with exactly (9), trivial Gorenstein canonical module, and generated even polarization. Those examples have vertex discrepancy \(-2\), so fail the canonical condition. The cDV conclusion above explains why they cannot model the actual remaining vertex.

The [trace-selection companion](general-common-point-trace-selection.md) adds a tangent fibration over \(\mathbf P^2\), a prescribed split direct image, and a deformation from its canonical tangent curve to nonspecial incidence curves on the fixed source. When \(B\) is reduced, the concentrated trace forces a hyperelliptic tangent fiber, generic degree two for the rational map \(|L|\), and a regular involution on \(W\). Equation (27) further identifies its rational image as a minimal-degree threefold. Controlling the finite involution quotient remains additional work; Cartier descent in (6) does not by itself settle the stabilizer action on the polarization at a quotient point.

No argument here proves that \(\ell\) is a Frobenius functional, excludes residue concentration, bounds \(b\), handles a divisorial rank-drop locus, or covers arbitrary Fourier–Mukai kernels. The fixed-source valuative problem is not reopened.
