# Artinian linkage and nonplane truncation

Batch-forty advance: [every reduced CI partition](linked-curve-order-bound.md#arbitrary-complete-intersection-partition) now satisfies m≥2h−2, with no tangent-cone condition, so ordinary vertex order is at most twelve. The [three-generator theorem](three-generator-spinor-valuation-bound.md) separately controls deep nonplane valuations when either hull has at most three generators. The general unequal-order inequality and the both-hulls-at-least-four case remain open.

Batch-thirty-nine advance: the [linked curve order theorem](linked-curve-order-bound.md) proves ord(I_C∩I_D)≤λ+1 and ordinary vertex order at most twenty-one in the global budget. If one linked subcurve is a strict complete intersection, including every planar subcurve, it proves m≥ord(a)+ord(b)−2. These are ordinary-order statements and do not complete the arbitrary deep nonplane valuation estimate.

## Status

This note extracts three further consequences of the [finite-vertex spinor linkage identity](arbitrary-finite-vertex-spinor-linkage-bound.md): the local intersection algebra is Artin Gorenstein; intersection length one forces a nonzero Jacobian; and a strict bound on the normalized orders of the nonplane Rees valuations gives an explicit finite-jet bound for their Samuel charge.

The second consequence limits the number of non-complete-intersection vertices with zero Jacobian to eleven in the primitive Picard-one Chern range below. The third consequence identifies a sufficient local estimate for the remaining degree-boundedness problem. That estimate is not proved here. These are new research deductions pending independent mathematical review; established linkage and projection results are used as inputs.

## Setting

Let \(X\) be a smooth strict Calabi–Yau threefold over \(\mathbb C\), with

\[
\operatorname{Pic}(X)=\mathbb Z[H],\qquad
H\text{ primitive and very ample},\qquad
d=H^3,\qquad c=c_2(X)H.
\tag{1}
\]

Suppose its embedding lies on a rank-six quadric and the six nonvertex coordinates have a finite base scheme \(Z\). At \(p\in Z\), let \(R=\mathcal O_{X,p}\), with maximal ideal \(\mathfrak m\), and let \(I\subset R\) be their primary ideal. Completion is optional throughout the local arguments.

Use the accepted general compatible spinor sections to obtain the two Cohen–Macaulay Serre curves \(C,D\). In suitable Plücker coordinates their union is the reduced complete-intersection curve

\[
W=C\cup D=V(a,b),\qquad
J=(a,b)=I_C\cap I_D,\qquad J\subset I.
\tag{2}
\]

At a point where both curves occur, put

\[
K=I_C+I_D,\qquad B=R/K,\qquad m=\ell_R(B).
\tag{3}
\]

The linkage theorem gives

\[
\mu_p=N_p+2m_p,\qquad
\mu_p=e(I_p,R),\qquad
N_p=\alpha_p+\beta_p,
\tag{4}
\]

where \(\alpha_p,\beta_p\) are the two spinor extension-defect lengths. It also gives

\[
m_p=0\iff I_p\text{ is a complete intersection}.
\tag{5}
\]

Let \(L\) be the moving hyperplane class on a resolution of the projection. When \(c\ge2d\), the global input is

\[
M=\sum_{p\in Z}m_p\le22,\qquad
4\le L^3\le48.
\tag{6}
\]

The [primitive finite-base projection theorem](finite-base-primitive-projection-dimension.md) makes the projection image three-dimensional without an additional image-dimension assumption, including when every vertex ideal needs six generators. Thus (6) applies to every finite vertex scheme in the stated global setting.

## Gorenstein intersection algebra

**Proposition.** If \(m>0\), the local intersection algebra \(B\) in (3) is Artin Gorenstein.

**Proof.** Write

\[
A=R/J,\qquad A_C=R/I_C,\qquad A_D=R/I_D.
\]

The reduced-union sequence is

\[
0\longrightarrow A\longrightarrow A_C\oplus A_D
\longrightarrow B\longrightarrow0.
\tag{7}
\]

The ring \(A\) is a one-dimensional complete intersection, hence Gorenstein. Both curve rings are one-dimensional Cohen–Macaulay rings. Over the regular local ring \(R\) of dimension three, their projective dimensions are two, whereas \(B\) has grade three. Applying \(\operatorname{Ext}_R^\bullet(-,R)\) to (7) therefore gives

\[
0\longrightarrow \omega_{A_C}\oplus\omega_{A_D}
\longrightarrow \omega_A
\longrightarrow \omega_B\longrightarrow0.
\tag{8}
\]

Choose the complete-intersection identification \(\omega_A\simeq A\). The image of \(\omega_{A_C}\) is

\[
\operatorname{Hom}_A(A_C,A)
=\operatorname{ann}_A(I_C/J)=I_D/J,
\tag{9}
\]

and the other image is \(I_C/J\). The annihilator equality follows from the geometric linkage in (2); equivalently, on the reduced union the functions annihilating the ideal of one union of components are exactly those vanishing on the complementary union. Hence

\[
\omega_B\simeq A/\bigl((I_C+I_D)/J\bigr)=B.
\tag{10}
\]

This is the Artin Gorenstein condition. No smoothness, Gorenstein property, or analytic irreducibility of either individual curve has been assumed. \(\square\)

There is an immediate finite-jet consequence:

\[
\mathfrak m^m\subset K.
\tag{11}
\]

Indeed, the maximal ideal of a local algebra of length \(m\) has nilpotence index at most \(m\). In formal coordinates, every such \(K\) is therefore determined by an ideal of

\[
\mathbb C[[x,y,z]]/(x,y,z)^m,
\qquad
\dim_{\mathbb C}\mathbb C[[x,y,z]]/(x,y,z)^m
=\binom{m+2}{3}.
\tag{12}
\]

For fixed \(m\), the possible quotients of length \(m\) form a finite-type parameter space: take codimension-\(m\) subspaces stable under multiplication by the three coordinates. These stability conditions are closed conditions in a Grassmannian. The Gorenstein condition is the open condition that the socle have dimension one. This bounds the Artinian intersection data; it does not yet bound the vertex ideal \(I\) or its Rees valuations.

## Length-one intersection

**Proposition.** If \(m_p=1\), then \(I_p\not\subset\mathfrak m_p^2\). Equivalently, the six vertex coordinates have a nonzero Jacobian at \(p\).

**Proof.** In this case \(B=\mathbb C\), and (7) identifies the complete-intersection ring with a fiber product over the residue field:

\[
A\simeq A_C\times_{\mathbb C}A_D.
\tag{13}
\]

For one-dimensional Cohen–Macaulay local rings with common residue field, their fiber product over that field is Gorenstein exactly when both rings are discrete valuation rings. This is [Endo–Goto–Isobe, Proposition 2.2(iii)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/9FD56A6CB3B224EE8A97630C6D3A8C26/S000843952000051Xa.pdf/almost_gorenstein_rings_arising_from_fiber_products.pdf#page=3). The proposition assumes neither domain nor analytic irreducibility beforehand.

Applying it to (13), both \(A_C\) and \(A_D\) are regular of dimension one. The embedding dimensions of a fiber product over its residue field add: its maximal ideal modulo its square is the direct sum of the corresponding two vector spaces. Consequently

\[
\operatorname{edim}(A)=1+1=2.
\tag{14}
\]

Since \(\operatorname{edim}(R)=3\), the kernel \(J=(a,b)\) of \(R\to A\) has a nonzero image in \(\mathfrak m/\mathfrak m^2\). As \(J\subset I\), the same is true of \(I\). \(\square\)

In completed coordinates the ring in (13) is the ordinary node \(\mathbb C[[u,v]]/(uv)\). This description is a consequence of the argument, not an assumption about the branches of the original curves.

**Corollary.** In the global setting (1) with \(c\ge2d\), there are at most eleven non-complete-intersection vertices at which the Jacobian is zero.

Indeed, a non-complete-intersection vertex has \(m_p\ge1\) by (5). The proposition excludes \(m_p=1\) when \(I_p\subset\mathfrak m_p^2\), so each point being counted has \(m_p\ge2\). Formula (6) gives

\[
\#\{p\in Z:I_p\text{ is not a complete intersection and }
I_p\subset\mathfrak m_p^2\}\le11.
\tag{15}
\]

This statement does not bound the number of complete-intersection vertices with zero Jacobian. Their exceptional images are planes by the accepted complete-intersection normal form.

## Strict truncation theorem

The following statement is independent of spinor linkage. Let \(I\) be an \(\mathfrak m\)-primary ideal in an excellent regular local ring of dimension three over \(\mathbb C\), with a fixed list of generators. This includes the geometric local rings and their completions above. Let \(F\) be a prime exceptional divisor of the normalized blow-up of \(I\), and write

\[
v=v_F,\qquad q=v(I),\qquad b=v(\mathfrak m)>0.
\tag{16}
\]

Use primitive integer normalization for \(v\). Let \(S\) be the image of \(F\) in the projective space of the chosen generators and let \(\gamma=[\mathbb C(F):\mathbb C(S)]\). Its Samuel charge is

\[
\operatorname{ch}_I(F)=q\gamma\deg S.
\tag{17}
\]

**Theorem.** Let \(s\) be a positive integer satisfying

\[
q<sb.
\tag{18}
\]

Set \(I^{[s]}=I+\mathfrak m^s\), and choose its generators by adjoining generators of \(\mathfrak m^s\) to the fixed generators of \(I\). Then \(v\) is also a Rees valuation of \(I^{[s]}\). Its exceptional image is the same \(S\), embedded in the coordinate subspace where all new coordinates vanish. Its charge is unchanged:

\[
\operatorname{ch}_{I^{[s]}}(v)=\operatorname{ch}_I(v).
\tag{19}
\]

**Proof.** On a common normal model, near the generic point of \(F\), divide all generators by a local generator of the ideal of order \(q\). Every added generator then has strictly positive order along \(F\), by (18). The original generators give their original projective map on a dense open subset of \(F\), and all added coordinates restrict to zero. Thus the rational map to the blow-up of \(I^{[s]}\) has the same two-dimensional image \(S\) on \(F\).

An exceptional divisor of the normalized blow-up of a primary ideal has two-dimensional image in the projective generator space: normalization is finite over the ordinary blow-up, whose exceptional fiber embeds in that space. Since the image of \(F\) remains two-dimensional, \(F\) is not contracted on the normalized blow-up of \(I^{[s]}\). It gives the same divisorial valuation there. Both the order \(q\) and the extension of function fields over \(S\) are unchanged, proving (19). Distinct preserved Rees valuations remain distinct divisors. \(\square\)

The inequality in (18) must be strict. Generators of equal valuation can have nonzero initial forms on \(F\), so they need not preserve its old image or degree.

For example, take \(I=(x^2,y^2,z^2)\) and the ordinary exceptional valuation. Here \(q=2\) and \(b=1\). At the equality threshold \(s=2\), the enlarged ideal is \(\mathfrak m^2\). The old image is a plane, reached with degree four by \([x:y:z]\mapsto[x^2:y^2:z^2]\); the enlarged image is the Veronese surface, reached birationally. The charge remains eight in this example, but the image and its plane status change.

**Corollary.** Let \(\mathcal F\) be any collection of exceptional prime divisors satisfying (18). Then

\[
\sum_{F\in\mathcal F}\operatorname{ch}_I(F)
\le e(I+\mathfrak m^s,R)
\le s^3.
\tag{20}
\]

The first inequality follows from preservation and the positive exceptional-divisor decomposition of Samuel multiplicity. The second is monotonicity under \(I+\mathfrak m^s\supset\mathfrak m^s\), together with \(e(\mathfrak m^s,R)=s^3\).

## Remaining valuation estimate

Return to the six Plücker generators. Let \(\mu_{\mathrm{np}}(I)\) denote the sum (17) over exceptional divisors whose image in \(Q^4\subset\mathbb P^5\) is not a plane. A sufficient remaining local statement is the following:

> For each positive integer \(m\), there is a finite constant \(B(m)\) such that every local spinor-linkage ideal with intersection length \(m\) satisfies \(v(I)/v(\mathfrak m)\le B(m)\) for every nonplane Rees valuation \(v\).

If this statement holds, choose

\[
s(m)=\lfloor B(m)\rfloor+1.
\tag{21}
\]

The strict truncation theorem gives

\[
\mu_{\mathrm{np}}(I)\le s(m)^3.
\tag{22}
\]

Complete-intersection vertices have no nonplane charge. Consequently, in the global setting it would be enough to know the finitely many bounds \(B(1),\ldots,B(22)\). For example, with

\[
s_* = 1+\left\lfloor\max_{1\le m\le22}B(m)\right\rfloor,
\]

one would have the uniform estimate

\[
\sum_{p\in Z}\mu_{\mathrm{np}}(I_p)\le22s_*^3.
\tag{23}
\]

Combining (23), \(L^3\le48\), and the [finite-center numerical envelope](finite-center-numerical-envelope-bound.md) would give the remaining qualitative degree bound for every finite rank-six vertex scheme in this Chern range.

The Artin Gorenstein property and (11) control \(K=I_C+I_D\). They do not establish the proposed valuation bound, because \(K\) is not the vertex ideal \(I\). In particular, bounded intersection length cannot bound the total Samuel multiplicity: the known determinantal family has fixed intersection length and unbounded planar charge. A proof of the displayed valuation statement must specifically force sufficiently deep Rees divisors to have planar image. No such implication is asserted in this note.
