# Canonical tensor defect and shared exceptional cost

Date: 2026-10-25. Status: derived linear defect growth for finite quasi-étale quotients of isolated hypersurface germs, a rigid nonquotient local boundary example, and a uniform shared exceptional Chern bound. The new deductions await independent review. The general local defect-growth statement and total exceptional compensation remain unresolved.

## Result

Two intrinsic mechanisms apply to the canonical target produced by [full-null contraction](general-full-null-contraction.md).

First, let \((Y,p)\) be an isolated Gorenstein threefold singularity, and put
\[
\delta_m(Y,p)
=\operatorname{length}_{\mathcal O_{Y,p}}
\mathcal Ext^1\!\left(\operatorname{Sym}^{[m]}\Omega_Y^1,\mathcal O_Y\right)_p,
\qquad
r_m=\binom{m+2}{2}.
\tag{CD1}
\]
Here the bracket denotes reflexive hull. Suppose that the germ has a finite quasi-étale Galois cover by a **singular** isolated hypersurface germ \((V,0)\). Then there are constants \(c>0,C\) and an arithmetic progression of positive integers with bounded gaps such that
\[
\boxed{\quad \frac{\delta_m(Y,p)}{r_m}\ge cm-C \quad}
\tag{CD2}
\]
for every \(m\) in that progression. The quotient itself need not be a complete intersection, locally smoothable, or infinitesimally deformable. This supplies the linear local growth used by the [reflexive-duality selector](general-reflexive-duality-selection.md).

The first defect has a simpler meaning:
\[
\delta_1(Y,p)=\dim_{\mathbb C}T^1_{(Y,p)}.
\tag{CD3}
\]
However, it cannot detect every nonquotient germ. An explicit isolated Gorenstein canonical germ below has a smooth projective crepant resolution and satisfies
\[
\delta_1=0,\qquad \delta_2=3,
\tag{CD4}
\]
while it is not a quotient of a smooth germ. Higher symmetric powers are necessary even in this crepant setting.

Second, let \(g:Z\to T\) be a smooth projective crepant resolution of a projective canonical threefold with \(K_T\equiv0\). Let \(\beta\) be nef, put \(Q=g^*\beta\), and list **all** exceptional prime divisors as \(E_1,\ldots,E_s\). Write \(E_{\mathrm{red}}=\sum_iE_i\). Then
\[
\boxed{\quad
c_2(Z)Q\ge
-\frac12\sum_i QE_i^2-\frac14QE_{\mathrm{red}}^2.
\quad}
\tag{CD5}
\]
The bound counts each singular curve once through its entire transverse resolution, including monodromy. It imposes no numerical-dimension condition on \(Q\). Applied at the existing simultaneous endpoint for an exact fixed part, it gives a new joint lower bound and an explicit remaining history inequality; it does not by itself prove total compensation.

## The first defect is the deformation dimension

Work at an isolated normal Gorenstein threefold germ with local ring \(A\). The kernel and cokernel of
\[
\Omega_A^1\longrightarrow(\Omega_A^1)^{**}
\]
have finite length. For a finite-length module \(K\) over the three-dimensional Gorenstein ring \(A\),
\[
\operatorname{Ext}^i_A(K,A)=0\qquad(i<3).
\]
Apply this first to the torsion kernel and then to the finite-length cokernel. The resulting long exact sequences give
\[
\operatorname{Ext}^1_A(\Omega_A^{[1]},A)
\simeq\operatorname{Ext}^1_A(\Omega_A^1,A).
\tag{CD6}
\]
The group on the right is the first-order deformation space. Equivalently, in the cotangent-complex description the negative cotangent homology is torsion, so its homomorphisms into the domain \(A\) vanish and do not contribute to degree one.

The corresponding punctured-neighborhood description is \(T^1\simeq H^1(U,T_U)\). In the rational Gorenstein threefold setting it is used explicitly in [Namikawa, *Deformation theory of Calabi–Yau threefolds and certain invariants of singularities*, the proof of Theorem 1 and Proposition 2, printed page 2](https://archive.mpim-bonn.mpg.de/1429/1/preprint_1995_82.pdf), following Schlessinger. Gorenstein duality also shows that \(\Omega_A^{[1]}\) is maximal Cohen–Macaulay if and only if its dual is. Thus vanishing of the first defect is exactly infinitesimal rigidity, not an established quotient-singularity characterization.

When the global rational envelope has identically zero cubic, one nonzero first defect already meets the fixed-defect criterion of the companion selector. For a general tangent envelope, a quantitative growing family such as (CD2) supplies the stronger input.

## A finite hypersurface cover

Let
\[
B=\mathbb C\{x_1,x_2,x_3,x_4\}/(f),
\qquad
A=B^G,
\tag{CD7}
\]
where \(f\in(x_1,x_2,x_3,x_4)^2\), \(B\) is normal with an isolated singularity, and the finite group \(G\) acts freely on the punctured germ. Assume that \(A\) is Gorenstein.

No homogeneous equation is required. One may choose a \(G\)-equivariant minimal analytic presentation: average a section of the tangent-space projection to obtain equivariant coordinate generators, and then project a generator of the principal defining ideal to its one-dimensional character. Write \(F\) for the four-dimensional coordinate representation and \(\chi\) for the equation character. The presentation can therefore be taken with a linear action on \(F\) and semi-invariant equation \(f\).

The residue three-form has character \(\det F/\chi\). Since the quotient is Gorenstein and the cover is étale away from the origin, an invariant generator of the canonical module downstairs pulls back to a generator upstairs. Its value at the origin is nonzero, so
\[
\chi=\det F.
\tag{CD8}
\]
This fixes the character in the later counting argument.

For every \(m\ge1\), multiplication by \(df\) gives an equivariant exact sequence
\[
0\longrightarrow
B\otimes\chi\otimes\operatorname{Sym}^{m-1}F
\overset{df}{\longrightarrow}
B\otimes\operatorname{Sym}^{m}F
\longrightarrow \operatorname{Sym}^{m}\Omega_B^1
\longrightarrow0.
\tag{CD9}
\]
The first map is injective: multiplication by the nonzero linear form \(df\) is injective in the polynomial ring \(\operatorname{Sym}_B(B\otimes F)\), since \(B\) is a domain. The cokernel has depth at least two by the depth lemma and is locally free away from the origin. It has no finite-length torsion, and is therefore already reflexive.

Dualizing (CD9) gives a finite-length module
\[
K_m=\operatorname{Ext}^1_B(\operatorname{Sym}^m\Omega_B^1,B).
\]
All entries in the presentation map belong to the maximal ideal \(\mathfrak n\), because the hypersurface is singular at the origin. Reduction modulo \(\mathfrak n\) therefore gives an equivariant surjection
\[
K_m\twoheadrightarrow
\chi^{-1}\otimes\operatorname{Sym}^{m-1}F^*.
\tag{CD10}
\]
This is a quotient of an actual positive-length module, not a virtual representation difference.

The reflexive sheaf downstairs is the invariant direct image of the reflexive sheaf upstairs. Finite crepant duality gives
\[
\operatorname{Ext}^1_A
 \bigl(\operatorname{Sym}^{[m]}\Omega_A^1,A\bigr)
\simeq K_m^G.
\tag{CD11}
\]
For an algebraic verification, \(B\) is maximal Cohen–Macaulay as a finite \(A\)-module, so its higher Ext groups into \(A\) vanish. Finite duality identifies \(\operatorname{Hom}_A(B,A)\) with the canonical module of \(B\), equivariantly trivialized by the pullback of the downstairs canonical generator. Derived adjunction then identifies the two Ext groups before taking the invariant direct summand. Reflexive descent follows from equality on the punctured germ and depth at least two. Equivariant local duality yields the same identification.

Taking invariants in (CD10) is exact in characteristic zero. Hence
\[
\delta_m(Y,p)\ge
\dim_{\mathbb C}
\left(\chi^{-1}\otimes\operatorname{Sym}^{m-1}F^*\right)^G.
\tag{CD12}
\]

## Character growth without a singularity-format list

Let \(G_{\mathrm{sc}}\subseteq G\) be the scalar subgroup in the faithful representation \(F\), and put
\[
s=|G_{\mathrm{sc}}|,\qquad h=|G|,\qquad
N=\exp(G_{\mathrm{sc}}).
\]
Take \(n=m-1\) and restrict to
\[
m+3=n+4\equiv0\pmod N.
\tag{CD13}
\]
For a scalar element \(\lambda I\), equations (CD8) and (CD13) give
\[
\chi(\lambda I)^{-1}
\operatorname{tr}\!\left(\operatorname{Sym}^{n}F^*(\lambda I)\right)
=\lambda^{-(n+4)}\binom{n+3}{3}
=\binom{n+3}{3}.
\tag{CD14}
\]

For every nonscalar element, no eigenvalue has multiplicity four. The generating function
\[
\sum_{n\ge0}\operatorname{tr}(\operatorname{Sym}^n F^*(g))\,z^n
=\prod_{j=1}^4(1-\lambda_j(g)^{-1}z)^{-1}
\]
therefore has poles of order at most three. Since the eigenvalues are roots of unity, its coefficients are \(O(n^2)\), with a constant depending only on the fixed finite representation. Character averaging now gives
\[
\dim\left(\chi^{-1}\otimes\operatorname{Sym}^{m-1}F^*\right)^G
=\frac{s}{h}\binom{m+2}{3}+O(m^2).
\tag{CD15}
\]
Because
\[
\frac{\binom{m+2}{3}}{\binom{m+2}{2}}=\frac m3,
\]
equations (CD12)–(CD15) prove the explicit form
\[
\boxed{\quad
\frac{\delta_m(Y,p)}{r_m}
\ge \frac{s}{3h}m-C
\quad(m+3\equiv0\!\!\!\pmod N).
\quad}
\tag{CD16}
\]

The progression has fixed bounded gaps, and the constant is positive. The proof treats all finite representations and all isolated singular hypersurface covers at once. A smooth cover is deliberately excluded: quotient singularities of smooth germs can have every reflexive symmetric differential module maximal Cohen–Macaulay.

In the global canonical ample-section setup of the companion selector, one isolated point satisfying these cover hypotheses supplies the required growth. The other singularities need not admit such a cover. For the tangent case, approximants \(L_j=t_j\beta+\varepsilon_j\), with \(\varepsilon_j\to0\) inside the rational envelope, have \(L_j^3=O(t_j\|\varepsilon_j\|^2+\|\varepsilon_j\|^3)\). Choosing \(m_j\) in (CD13), with
\[
m_j\asymp\max\{\sqrt{t_j},\,t_j\sqrt{\|\varepsilon_j\|}\},
\]
gives \(m_j=o(t_j)\) and makes the linear normalized defect dominate that cubic error. The global vanishing and paired Euler argument are proved in the companion note, rather than assumed from local growth alone.

## A rigid nonquotient germ with a crepant resolution

Consider
\[
V=\{x^2+y^2+z^2+w^2=0\}\subset\mathbb C^4,
\qquad
g=\operatorname{diag}(i,i,i,-i),
\qquad
Y=V/\langle g\rangle.
\tag{CD17}
\]
Every nonidentity element of this cyclic group has no eigenvalue one, so its action on the punctured node is free. The equation and ambient volume form both have character \(-1\). The residue three-form is invariant, and the quotient is Gorenstein.

Here is an explicit smooth projective crepant resolution of the germ. Blow up the vertex of \(V\). The result is
\[
B_0=\operatorname{Tot}\mathcal O_Q(-1,-1),
\qquad Q\simeq\mathbb P^1\times\mathbb P^1,
\]
and its canonical divisor is the zero section \(E\). The subgroup generated by \(g^2=-I\) acts trivially on \(Q\) and by minus one on the line fiber. Its quotient is
\[
W=\operatorname{Tot}\mathcal O_Q(-2,-2)=\operatorname{Tot}K_Q.
\tag{CD18}
\]
Ramification along \(E\) cancels the discrepancy of the node blowup, so \(W\to V/\langle g^2\rangle\) is crepant.

The residual involution exchanges the two rulings of \(Q\). Its fixed locus on \(Q\) is a smooth diagonal conic. On \(W\), the canonical lift acts at that zero-section curve with tangent characters \((1,-1,-1)\). Consequently \(W/\mathbb Z_2\) has only transverse \(A_1\) singularities along the curve. Blowing up this singular curve gives a smooth crepant resolution. All maps are projective over the original affine germ. This construction also verifies canonicity of \(Y\). It makes no claim of a compact strict Calabi–Yau realization.

The germ is not a quotient of a smooth germ. The punctured node is the nonzero line bundle
\[
V\setminus\{0\}\simeq\mathcal O_Q(-1,-1)^\times.
\]
Its homotopy sequence gives \(\pi_1=0\), because the map
\[
\pi_2(Q)=\mathbb Z^2\longrightarrow\pi_1(\mathbb C^*)=\mathbb Z
\]
is \((a,b)\mapsto a+b\). Its Gysin sequence gives
\[
H^2(V\setminus\{0\},\mathbb Z)
=\mathbb Z^2/\mathbb Z(1,1)=\mathbb Z.
\tag{CD19}
\]
Thus the universal punctured cover of \(Y\) has nonzero second cohomology. For an isolated quotient of a smooth threefold germ, the universal punctured cover is a punctured smooth germ and has zero second cohomology. These germs cannot be isomorphic.

For \(m=1\), the node's Ext module is its one-dimensional Tjurina algebra, with character \(\chi^{-1}=-1\). Its invariant part is zero. Equations (CD3) and (CD11) show that \(Y\) is infinitesimally rigid.

For \(m=2\), the node's Ext module has generators \(e_x,e_y,e_z,e_w\), with relations
\[
x_i e_i=0,\qquad x_i e_j+x_j e_i=0.
\tag{CD20}
\]
These relations force every coefficient monomial of degree at least two to vanish: cyclic application to three indices makes a term equal to its negative, and repeated indices reduce directly to zero. The module has a four-dimensional degree-zero part and a six-dimensional degree-one part. The generator \(e_j\), including the equation-character twist, has the same character as \(x_j\). There are no invariant degree-zero elements. The invariant degree-one subspace has the three independent representatives
\[
xe_w-we_x,\qquad ye_w-we_y,\qquad ze_w-we_z.
\tag{CD21}
\]
Therefore \(\delta_2(Y)=3\), proving (CD4).

The general growth calculation is also explicit here: \(s=2\), \(h=4\), and \(N=2\). Thus
\[
\frac{\delta_m(Y)}{r_m}\ge\frac m6-C
\qquad(m\text{ odd}).
\tag{CD22}
\]
This example rules out replacing higher tensor defects by the first deformation dimension. It does not refute a possible theorem that vanishing of **all** reflexive symmetric defects forces a quotient singularity; that implication is not proved here.

## The complete transverse exceptional cycle

Return to \(g:Z\to T\) and \(Q=g^*\beta\) from (CD5). For each irreducible singular curve \(C\subset T\), take a transverse surface section at a general point. Its singularity is Du Val. The exceptional curves on its minimal resolution are \(R_1,\ldots,R_{r_C}\), whose dual graph is an ADE tree. The finite transverse surface group is denoted \(G_C\).

A global exceptional prime over \(C\) may meet the transverse section in several components permuted by monodromy. Let \(O_i\) be that orbit and
\[
D_i=\sum_{a\in O_i}R_a.
\]
These sums partition the entire transverse exceptional configuration. A prime mapping to a point does not occur in this general transverse section and contributes zero after pairing with \(Q\), even if it meets other exceptional primes over special points.

Let \(e_{\mathrm{int},C}\) be the number of graph edges whose endpoints lie in the same monodromy orbit. Since \(R_a^2=-2\), adjacent distinct roots meet once, and the graph is a tree,
\[
-\frac12\sum_iD_i^2=r_C-e_{\mathrm{int},C},
\qquad
\left(\sum_iD_i\right)^2=-2.
\tag{CD23}
\]
The second identity uses the whole reduced cycle: it has \(r_C\) vertices and \(r_C-1\) edges. It would not hold for an arbitrary selected subset of exceptional primes.

Projection formula gives the global identities
\[
-\frac12\sum_iQE_i^2
=\sum_C(r_C-e_{\mathrm{int},C})\,\beta C,
\qquad
QE_{\mathrm{red}}^2=-2\sum_C\beta C.
\tag{CD24}
\]
Intersections supported over isolated points disappear under the pushforward to a one-cycle on \(T\). Thus (CD24) includes point exceptional divisors and their intersections without assigning them an artificial curve contribution.

## A uniform shared Chern bound

The established [canonical Chern comparison](general-canonical-null-selection.md#the-singular-curve-correction) gives
\[
c_2(Z)Q
=\widehat c_2(T)\beta+
\sum_C\left(r_C+1-\frac1{|G_C|}\right)\beta C.
\tag{CD25}
\]
The orbifold functional is nonnegative on nef classes. Combining (CD24) and (CD25) gives the more precise identity
\[
c_2(Z)Q+\frac12\sum_iQE_i^2
=\widehat c_2(T)\beta+
\sum_C\left(1-\frac1{|G_C|}+e_{\mathrm{int},C}\right)\beta C.
\tag{CD26}
\]
Every singular transverse group has order at least two. Since \(e_{\mathrm{int},C}\ge0\) and \(\beta C\ge0\), the right side is at least \(\frac12\sum_C\beta C=-\frac14QE_{\mathrm{red}}^2\). This proves (CD5).

The coefficient \(1/4\) in this deduction is sharp at the transverse \(A_1\) level: there \(r_C=1\), \(|G_C|=2\), and there is no internal orbit edge. No list of the remaining ADE types is needed. The estimate strengthens the trace bound \(c_2(Z)Q\ge-\frac12\sum_iQE_i^2\) by retaining the square of the complete reduced exceptional cycle.

A further consequence is an endpoint compatibility test. If
\[
QE_{\mathrm{red}}^2=0,
\]
then (CD24) and nefness force \(\beta C=0\) for every singular curve. The entire matrix \((QE_iE_j)\) is then zero. Thus a negative-semidefinite numerical matrix with zero total entry sum but nonzero entries cannot be the mixed-intersection matrix of this complete exceptional configuration. Exact contraction of the fixed support imposes more than negative semidefiniteness alone.

## Consequence for a shared flop history

For arbitrary finite fixed support \(L=P_0+\sum_i a_iE_i\), suppose the positive part reaches a nef endpoint through a finite directed smooth flop history of half Chern cost \(S\), and the complete fixed support has the compatible simultaneous contraction from [the shared exceptional theorem](general-shared-exceptional-selection.md). Let \(H=(PE_iE_j)\) be its mixed-intersection matrix at that nef endpoint. The subsequent \(P\)-null flops preserve this matrix. The exact shared Chern identity and (CD5) give the general estimate
\[
c_2(X)L\ge
2S+\sum_i a_i c_2(X)E_i
-\frac12\operatorname{tr}H
-\frac14\mathbf1^{\mathsf T}H\mathbf1.
\tag{CD26a}
\]
No plane or disjointness assumption is used in (CD26a).

Use the setting of the [multiple-plane compensation problem](general-canonical-compensation-selection.md#why-several-fixed-planes-require-a-new-estimate). Initially the fixed primes \(E_i\simeq\mathbb P^2\) are pairwise disjoint, with normal bundle \(\mathcal O(-3)\), and
\[
L=P_0+\sum_i a_iE_i,\qquad
N_\sigma(L)=\sum_i a_iE_i,\qquad
L|_{E_i}\equiv0,\qquad b_i=3a_i.
\]
Assume the finite directed smooth flop history takes \(P_0\) to a nef class \(P\), and the exact fixed support has the compatible simultaneous endpoint constructed in [the shared exceptional theorem](general-shared-exceptional-selection.md). For example, the existing rational effective setup supplies these hypotheses under the accepted numerical-semiampleness input.

Index the positive local flop terms by \(j\), and put
\[
u_j=-P_j\gamma_j>0,\qquad
k_j=(E_{1,j}\gamma_j,\ldots,E_{s,j}\gamma_j),\qquad
n_j\in\mathbb Z_{>0}.
\]
Define
\[
B=\sum_i b_i,\qquad S=\sum_jn_ju_j,\qquad
T=\sum_jn_ju_j\|k_j\|^2,\qquad
U=\sum_jn_ju_j\left(\sum_i k_{i,j}\right)^2.
\tag{CD27}
\]
The existing polarized flop formula gives
\[
H=(PE_iE_\ell)_{i,\ell}
=\sum_jn_ju_jk_jk_j^{\mathsf T}-3\operatorname{diag}(b_i),
\]
and consequently
\[
\operatorname{tr}H=T-3B,\qquad
\mathbf1^{\mathsf T}H\mathbf1=U-3B.
\tag{CD28}
\]
The subsequent \(P\)-null smooth flops preserve these mixed intersections and the Chern pairing. At the final crepant morphism the transformed \(E_i\) are exactly all exceptional prime divisors, so (CD5) applies to this same matrix. It gives
\[
c_2P\ge\frac{9B-2T-U}{4}.
\tag{CD29}
\]
Finally, \(c_2E_i=-6\) initially, so the exact shared identity becomes
\[
\boxed{\quad
c_2(X)L=c_2P+2S-2B
\ge\frac{8S+B-2T-U}{4}.
\quad}
\tag{CD30}
\]
Hence
\[
8S+B\ge2T+U
\tag{CD31}
\]
is a sufficient joint history inequality for total compensation. Neither (CD31) nor another inequality implying total compensation is proved here. The gain is a uniform endpoint contribution that retains the complete transverse configuration and avoids charging the same singular curve separately to each prime.

## Remaining boundary

The local defect theorem applies whenever an isolated point has a singular hypersurface quasi-étale cover. It does not prove existence of such a cover for every canonical singularity. The rigid example shows that passing to the first deformation space loses genuine information, while the linear growth proof shows how higher symmetric powers recover it without local smoothability.

The shared exceptional bound is independent of that local defect mechanism. It gives an exact trace-and-total-square constraint at the actual simultaneous endpoint. The remaining history inequality is still a geometric problem, and no unrestricted canonical movable Chern nonnegativity or general deformation-finiteness conclusion follows from it alone.
