# The target movable spectrum and reflexive selection

Batch-thirty-nine advance: [a generic Schoen section flop](cube-one-schoen-flop-and-section-ring.md) proves full movable minimum one and computes the entire (6,6) weighted section ring. Its first system has two fixed surfaces. Under finite first base scheme, the same note proves the full canonical decic ring. Neither result identifies the minimum on the older (20,20)→(18,21) pair or settles arbitrary small-transition monotonicity.

Batch-thirty-eight comparison: [two full-spectrum small transitions](small-decic-full-movable-spectrum.md) have minima 1→1 and 2→2 and Hodge-twin sources (2,86). The cube-one source class in the first is unique. A finite-base cube-one criterion gives h0=3, c2L=34 and a genus-two fibration after one point blowup. This does not settle the older (20,20)→(18,21) pair or general small monotonicity.

Batch-thirty-seven boundary: [a different explicit divisorial transition](divisorial-decic-movable-volume-jump.md) has complete optimized movable spectra with minima eight to one. Its contraction is divisorial and its source has no small contraction or alternate flop chamber. Thus unrestricted transition monotonicity is false, while this note’s small-transition spectrum question remains open.

Batch-thirty-six obstruction: [the entire rounded section ring](weighted-decic-rounded-section-ring.md) is C[r,q,p] on an actual smooth CY flop model of the weighted decic. Its rational pullback is f*L+(E19+E22)/2, so every coefficientwise dominated integral divisor is non-big on every higher resolution. This rules out higher-degree coefficientwise selection for that rational class, while unrelated cube-one movable classes and the possible optimized pair (2,1) remain open.

Research date: 2026-10-16. Status: new toric constructions and a global selection lemma, pending independent mathematical review. The compact transition and its specified index-three class are accepted from [prepared-repair-hodge-counterexample.md](prepared-repair-hodge-counterexample.md) and [prepared-hyperconifold-polarization-index.md](prepared-hyperconifold-polarization-index.md).

## Result

For the target \(Z\) with Hodge numbers \((18,21)\), two explicit smooth projective toric hypersurface models give

\[
\boxed{2,17\in\Sigma_{\mathrm{mov}}(Z).}
\tag{1}
\]

The cube-two class is the pullback of \(\mathcal O_{\mathbf P^3}(1)\) under a morphism of generic degree two. The cube-seventeen class is integral, nef and big on another smooth model. In particular, an even-cubic-lattice obstruction to cube one is unavailable even on this explicit model of \(Z\).

Together with [the cube-two construction for the source](compact-repair-movable-volume-two.md), this gives

\[
\mu_{\mathrm{mov}}(X),\ \mu_{\mathrm{mov}}(Z)\in\{1,2\}.
\tag{2}
\]

The possible failure of \(\mu_{\mathrm{mov}}(X)\le\mu_{\mathrm{mov}}(Z)\) is narrowed to the pair \((2,1)\), but is not excluded. A separate result below proves a global sufficient condition for optimized transport: a generically finite central reflexive linear system produces an integral big movable class of volume no larger than its rational nef pullback. The final section explains why that first-system criterion cannot itself settle a cube-one case.

## Target polytope

Use the vertices \(v_0,\ldots,v_{23}\) and the 25-point Newton set of [compact-repair-movable-volume-two.md](compact-repair-movable-volume-two.md), with exactly that numbering. Denote those reflexive polytopes by \(Q_9\) and \(\Delta_9\). The eight-point resolution which supplies the target has

\[
Q_8=\operatorname{conv}\{v_j:j\ne6,7\},
\qquad
\Delta_8=\operatorname{conv}\bigl(\Delta_9\cup\{m_*\}\bigr),
\qquad
m_*=(2,-1,2,-2).
\tag{3}
\]

The added monomial is the smoothing parameter monomial. Thus this is the actual 26-point Laurent polynomial of the same compact family, not another hypersurface with the same Hodge numbers. There are 22 boundary lattice points of \(Q_8\), all vertices. The 26 points of \(\Delta_8\) give its anticanonical monomials; some inequalities in this full list are redundant.

Fix the nonzero parameter and the other coefficients in the common nonempty open subset already allowed in the compact construction, including \(\Delta_8\)-regularity. Every model below uses this same polynomial. A maximal projective crepant partial toric resolution then gives a smooth projective Calabi–Yau hypersurface, by [Batyrev, Theorem 4.2.2 and Corollary 4.2.3](https://arxiv.org/pdf/alg-geom/9310003#page=21). The models are birational to the named target \(Z\).

## A degree-two target projection

Use the primitive kernel vector \(u=(0,0,1,1)\), and the surjective lattice map

\[
\pi_8:N\longrightarrow\mathbf Z^3,
\qquad
\pi_8(n)=(n_4-n_3,\ n_2+n_4-n_3,\ n_1).
\tag{4}
\]

The four characters of the target simplex are

\[
(s_0,s_1,s_2,s_3)
=\bigl(0,(0,0,-1,1),(0,1,-1,1),(1,0,0,0)\bigr).
\tag{5}
\]

Their differences generate the saturated rank-three lattice \(u^\perp\cap M\). Consequently the target fan is the fan of \(\mathbf P^3\). Set

\[
K_i=\{n:\langle s_j-s_i,n\rangle\ge0\text{ for every }j\}.
\tag{6}
\]

The following is the exact global fan certificate, in the original \(v_j\) numbering:

\[
Q_8\cap K_i=\operatorname{conv}\{v_j:j\in I_i\}.
\tag{7}
\]

| \(i\) | \(I_i\) | Vertex count |
| ---: | --- | ---: |
| 0 | \(0,1,4,10,11,12,13,16,18,19,22,23\) | 12 |
| 1 | \(0,1,3,5,8,9,11,12,14,15,18,20,21,23\) | 14 |
| 2 | \(0,2,3,8,10,11,12,13,14,15,16,17,23\) | 13 |
| 3 | \(1,2,5,8,9,10,11,12,13,15,18\) | 11 |

For each row, take the 25 nonzero Newton points in (3), giving inequalities \(\langle m,n\rangle+1\ge0\), and the three nontrivial inequalities in (6). Exhaustive integer Cramer enumeration of the \(\binom{28}{4}=20475\) choices of four equalities gives:

| \(i\) | Nonsingular systems | Feasible systems before deduplication | Distinct feasible solutions |
| ---: | ---: | ---: | --- |
| 0 | 10632 | 989 | precisely \(\{v_j:j\in I_0\}\) |
| 1 | 10494 | 1056 | precisely \(\{v_j:j\in I_1\}\) |
| 2 | 10265 | 865 | precisely \(\{v_j:j\in I_2\}\) |
| 3 | 10265 | 1006 | precisely \(\{v_j:j\in I_3\}\) |

Thus the common refinement of the fan over \(Q_8\) and the inverse image of the target fan introduces no new ray. Adding their convex support functions gives a projective refinement, and a generic rational perturbation at the existing rays gives a simplicial projective refinement. Since all boundary lattice points are included, it is crepant and maximal. The resulting toric fourfold has a morphism to \(\mathbf P^3\), whose restriction to the smooth hypersurface will be denoted \(\phi_8:Z_2\to\mathbf P^3\).

For a Laurent exponent \(m=(a,b,c,d)\), its degree along the kernel is \(c+d\). The 26 monomials have layer counts

\[
\#\{c+d=-1\}=6,
\qquad
\#\{c+d=0\}=14,
\qquad
\#\{c+d=1\}=6.
\tag{8}
\]

In particular \(m_*\) belongs to the middle layer. The two kernel rays are \(v_{11}=u\) and \(v_{12}=-u\), both present in \(Q_8\). The ambient fibre over the target torus is \(\mathbf P^1\), and the hypersurface equation is quadratic in its torus coordinate with nonzero leading and constant coefficients. Irreducibility gives generic degree two. Hence

\[
H_2=\phi_8^*\mathcal O_{\mathbf P^3}(1),
\qquad H_2^3=2.
\tag{9}
\]

This is an integral generated nef and big class. Birational smooth Calabi–Yau models are related by flops, so its strict transform gives the first value in (1).

## An odd nef cube

An explicit second chamber shows that parity cannot remove the remaining value one from (2). For this calculation renumber the 22 rays as

\[
(w_0,\ldots,w_{21})=(v_0,\ldots,v_5,v_8,\ldots,v_{23}).
\tag{10}
\]

Assign the integer heights

\[
h_j=10000+[79j+31j^2+17]_{997},
\qquad 0\le j\le21,
\tag{11}
\]

where the bracket is the residue in \(\{0,\ldots,996\}\). This specifies the complete fan without listing its 80 maximal cones: for every four-element set \(I\), let \(W_I\) be the matrix with rows \(w_i\), \(i\in I\). Retain \(I\) exactly when \(W_I\) is invertible and

\[
h_j-w_jW_I^{-1}h_I\ge0
\quad\text{for every }j.
\tag{12}
\]

Exhaustive exact enumeration of all \(\binom{22}{4}=7315\) sets gives 80 retained sets. Every one lies in a facet of \(Q_8\), and every gap for \(j\notin I\) is strictly positive; the smallest is 21. Therefore (12) is a projective simplicial refinement of the fan over \(Q_8\). Of its maximal cones, 79 have determinant of absolute value one. The remaining cone has indices \((1,2,4,16)\) and absolute determinant two. The anticanonical hypersurface \(Z_{17}\) is smooth and avoids this isolated ambient quotient point.

Let \(D_j\) be the toric prime divisor belonging to \(w_j\), and set \(D=\sum a_jD_j\), with

\[
(a_0,\ldots,a_{21})
=(0,0,1,0,1,2,1,1,1,0,2,2,0,1,0,0,1,1,0,1,0,0).
\tag{13}
\]

For every cone retained in (12), exact calculation gives

\[
a_j-w_jW_I^{-1}a_I\ge0
\quad\text{for every }j.
\tag{14}
\]

These are the convex support-function inequalities, so \(D\) is a nef \(\mathbf Q\)-Cartier toric divisor. Its integral Weil coefficients are important: because \(Z_{17}\) lies in the smooth locus of the ambient variety, \(L_{17}=D|_{Z_{17}}\) is an integral Cartier divisor.

Here is the exact intersection certificate. Put \(\xi=(1,7,31,137)\), and for each retained cone let \(t_{I,i}\) be the entries of the row vector \(\xi W_I^{-1}\). None is zero. With \(A=-K_V=\sum D_j\), toric localization gives

\[
D^3A
=\sum_I
\frac{\bigl(\sum_{i\in I}a_it_{I,i}\bigr)^3
      \bigl(\sum_{i\in I}t_{I,i}\bigr)}
     {|\det W_I|\prod_{i\in I}t_{I,i}}
=17.
\tag{15}
\]

The rational extension of the mixed-volume localization formula is described in [Katz–Payne, Theorem 5.1](https://arxiv.org/pdf/math/0703672#page=13); the factor \(|\det W_I|\) accounts for the simplicial quotient chart. The same evaluation with four copies of \(A\) gives \(A^4=96\). Thus \(L_{17}\) is nef with positive integral cube 17, hence big. This proves the second value in (1), without any assumption about how cubic parity behaves under flops.

## A non-Cartier weighted model

There is also a concrete reason not to read a cube-one polarization off a weighted equation obtained from the degree-two projection. On the base torus of (4), put \(r=w/z\), \(q=yw/z\), and \(p=x\), and homogenize with a fourth coordinate \(h\). Completing the square in the fibre coordinate gives a double-octic presentation

\[
\eta^2=B_4^2-4hrqp\,U_2V_2,
\tag{16}
\]

where subscripts indicate homogeneous degree. The monomial list gives the forms

\[
\begin{aligned}
U_2&=h\ell_1+p\ell_2,&
V_2&=h\ell_3+q\ell_4,\\
B_4&=h^2r\ell_5+hG_3+rqp\ell_6.
\end{aligned}
\tag{17}
\]

Here the \(\ell_i\) are linear in \((r,q,p)\), and \(G_3(r,0,0)=0\). These identities follow directly by rewriting a Laurent monomial \(x^ay^bz^cw^d\) as \(p^aq^br^{d-b}z^{c+d}\). In particular the parameter monomial contributes the \(hp^3\) term of \(B_4\).

Make the birational substitution \(T=hr\), \(\theta=r\eta\). The resulting equation has weighted degree ten in \(\mathbf P(1_r,1_q,1_p,2_T,5_\theta)\):

\[
\theta^2
=\bigl(T^2\ell_5+TG_3+r^2qp\ell_6\bigr)^2
-4Tpq\bigl(T\ell_1+rp\ell_2\bigr)
       \bigl(T\ell_3+rq\ell_4\bigr).
\tag{18}
\]

For the general coefficients under consideration this is a normal irreducible hypersurface \(\overline Z_{10}\), birational to \(Z\). Its rational hyperplane class \(D=\mathcal O_{\overline Z_{10}}(1)\) satisfies \(D^3=10/(1\cdot1\cdot1\cdot2\cdot5)=1\), but is not Cartier. Indeed (18) necessarily passes through the weight-two point \([0:0:0:1:0]\). On its index-two chart the four coordinates \((r,q,p,\theta)\) have odd character, and the equation is invariant. The character-one rank-one sheaf cannot be locally free there: trivializing its descent would require an odd unit, which is impossible because a unit has a nonzero constant term. The weight-five point is absent from (18), so \(2D\) is Cartier globally.

There is also a proper curve detecting numerical, rather than merely local, nonintegrality. Put \(p=q=0\), and write \(a\) for the nonzero coefficient of \(r\) in \(\ell_5\). The two curves

\[
C_\pm:\quad p=q=0,\qquad \theta=\pm aT^2r
\tag{19}
\]

are copies of the coarse weighted line \(\mathbf P(1,2)\simeq\mathbf P^1\). Their generic points are smooth points of the hypersurface, and on either curve \(\mathcal O(2)\) has degree one. Choose a projective resolution \(g:\widetilde Z\to\overline Z_{10}\) that is an isomorphism over the smooth locus. Its rational nef pullback satisfies

\[
(g^*D)^3=1,
\qquad
g^*D\cdot\widetilde C_\pm=\frac12,
\qquad
2g^*D\text{ Cartier}.
\tag{20}
\]

It has exact numerical integralization index two. This birational weighted presentation therefore supplies no integral cube-one movable class. The calculation makes no assertion that every possible cube-one class must arise from this presentation.

## A global selection lemma

Let \(Y_0\) be a normal projective threefold, let \(D_0\) be an integral \(\mathbf Q\)-Cartier Weil divisor that is nef and big, and suppose there is a projective birational morphism

\[
g:W\longrightarrow Y_0
\tag{21}
\]

with \(W\) a smooth projective Calabi–Yau threefold. Write \(P=g^*D_0\). Suppose that the complete reflexive linear system \(|D_0|\), meaning the sections of \(\mathcal O_{Y_0}(D_0)\), defines a generically finite rational map. Then there is an integral big movable divisor \(M\) on \(W\) with

\[
\operatorname{vol}_W(M)\le P^3=D_0^3.
\tag{22}
\]

No bound on the Cartier index of \(D_0\) is required.

To prove this, choose a Weil representative and put \(T=\lfloor P\rfloor\). The coefficients of the nonexceptional part of \(P\) are integral, so its fractional part is exceptional and effective. There is an equality

\[
g_*\mathcal O_W(T)=\mathcal O_{Y_0}(D_0).
\tag{23}
\]

Indeed a rational function \(f\) representing a section on the right satisfies \(\operatorname{div}(f)+D_0\ge0\). Its pullback is an effective \(\mathbf Q\)-Cartier divisor, and taking its coefficientwise floor gives \(\operatorname{div}(g^*f)+T\ge0\). Conversely, pushing down this latter inequality gives the former. The argument is local on \(Y_0\), proving the sheaf equality.

Thus \(|T|\) has the same sections and the same rational map as \(|D_0|\). Remove its integral fixed divisor \(F\), and put \(M=T-F\). Then \(|M|\) has no fixed divisor and is generically finite. Hence \(M\) is integral, movable and big. Moreover

\[
P-M=\{P\}+F\ge0.
\tag{24}
\]

For divisible positive multiples, (24) gives inclusions of section spaces, so volume monotonicity gives (22). This proof uses global sections and their map; relative generation near the exceptional locus is not a substitute for its hypothesis.

In a prepared smoothing repair, suppose \(W\) is birational to the source \(X\), \(P^3=L^3\), and \(L\) realizes \(\mu_{\mathrm{mov}}(Z)\) on a smooth nef model of the target. If its central reflexive system satisfies the hypothesis, (22) gives the genuine optimized comparison

\[
\mu_{\mathrm{mov}}(X)\le\mu_{\mathrm{mov}}(Z).
\tag{25}
\]

The hypothesis can be checked by exhibiting four central sections whose three ratios are algebraically independent. Generic-fibre generation or generic finiteness alone does not prove it on the central fibre.

## The cube-one limitation

There is a precise reason that the selection lemma does not dispose of the last case in (2). On a smooth projective Calabi–Yau threefold, an integral big divisor of volume one cannot have a generically finite first complete linear system.

For if it did, resolve the system and write its pullback as \(A+E\), where \(A\) is generated and \(E\) is effective. Its map has three-dimensional image, so

\[
1\le A^3\le\operatorname{vol}(A+E)=1.
\tag{26}
\]

The degree of the map times the degree of its nondegenerate image is therefore one. The image is a linear \(\mathbf P^3\), and the map is birational. This would make the Calabi–Yau threefold rational, contradicting its nonzero holomorphic three-form.

Consequently a cube-one movable class, if present on \(Z\), must have a first system of image dimension at most two. The same argument shows that the hypothesis of the selection lemma cannot hold with \(D_0^3=1\). This is a limitation of that criterion, not an exclusion of cube-one classes: the smooth degree-ten hypersurface in \(\mathbf P(1,1,1,2,5)\) supplies the familiar cube-one polarization with only three degree-one sections; see [Liu, Theorem 1.2 and its sharpness example](https://arxiv.org/pdf/1809.00481#page=1).

The concrete conclusions are therefore (1)–(2), the failure of an even-cubic obstruction, the weighted-model index-two warning, and the sufficient condition (25). Determining whether one belongs to the full movable spectrum of this particular \(Z\) remains open here. No claim that toric chambers exhaust that spectrum, or that parity is preserved by arbitrary flops, enters the argument.
