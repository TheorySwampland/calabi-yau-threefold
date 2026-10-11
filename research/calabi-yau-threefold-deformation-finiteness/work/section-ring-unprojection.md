# Unprojection of a cyclic connected sum

## Result and boundary

There is an explicit Kustin–Miller presentation that grows
\[
\partial C_4(n)\#\partial C_4(m)
\quad\longrightarrow\quad
\partial C_4(n)\#\partial C_4(m+1),\qquad n,m\ge6.
\]
This is an algebraic extension of the [Huneke–Ulrich construction](section-ring-hu.md) at the level of Stanley–Reisner rings. The immediate homogeneous hyperplane family retains components and stays reducible, so the general presentation alone supplies no further smoothing. The compatible-pair problem has subsequently been solved for \(C_7\#C_7\) in [section-ring-continuation.md](section-ring-continuation.md); the general \((n,m)\) boundary remains unchanged.

The presentation below is derived here by adapting the cyclic construction of [Böhm–Papadakis, Lemma 3.2 and Theorem 3.3](https://doi.org/10.18910/6731). The Gorenstein unprojection input is [Papadakis–Reid, Theorem 1.5 and Remark 1.3](https://arxiv.org/pdf/math/0011094).

## Ring and center

Write \(C_m=\partial C_4(m)\), with cyclic labels \(x_1,\ldots,x_m\). Glue a fixed block \(C_n\) along the facet \(\{1,2,3,4\}\), and denote its exclusive variables by
\[
E=\{e_1,\ldots,e_{n-4}\}.
\]
Let \(I_n,I_m\) be the two cyclic Stanley–Reisner ideals in their respective variables. Put
\[
F=x_1x_2x_3x_4,\qquad K_{n,m}=C_n\#C_m.
\]
In the full polynomial ring,
\[
I_{K_{n,m}}
=I_n+I_m+(e x_j:e\in E,\ 5\le j\le m)+(F).
\tag{1}
\]
For integers \(a\le b\), use the abbreviation
\[
I_{2,a,b}=(x_i x_j:a\le i<j\le b,\ j-i\ge2).
\]
Adjoin a degree-one variable \(z\), and define
\[
\begin{aligned}
R&=\mathbf C[K_{n,m}][z],\\
J_{\rm cyc}&=(I_{2,2,m-1},zx_3,\ldots,zx_{m-2}),\\
J&=(E,J_{\rm cyc})\subset R.
\end{aligned}
\tag{2}
\]
The quotient has the simple presentation
\[
R/J\cong\mathbf C[\partial C_2(m-1)][x_1,x_m].
\tag{3}
\]
Here the polygon has cyclic vertex order \(z,x_2,\ldots,x_{m-1}\). Indeed, its missing edges are the nonconsecutive pairs in \(\{x_2,\ldots,x_{m-1}\}\), together with \(zx_i\) for \(3\le i\le m-2\). Every generator of \(I_m\) and \(F\) already lies in \(I_{2,2,m-1}\), while killing \(E\) kills \(I_n\) because the shared four vertices form a facet.

Thus \(R\) is Gorenstein of dimension five and \(a\)-invariant \(-1\), while \(R/J\) is Gorenstein of dimension four, degree \(m-1\), and \(a\)-invariant \(-2\). In particular \(J\) has codimension one.

## Homomorphism and unprojection

Define a degree-one map \(\phi:J\to R\) on the generators by
\[
\phi(e)=0,\qquad
\phi(q)=0\quad(q\in I_{2,2,m-1}),\qquad
\phi(zx_i)=x_1x_mx_i\quad(3\le i\le m-2).
\tag{4}
\]
This is an \(R\)-linear map. To see the extra compatibility introduced by the connected sum, start with the cyclic map from Böhm–Papadakis. Since \(F=x_1x_3(x_2x_4)\in J_{\rm cyc}\) and \(\phi(F)=0\), it descends to
\[
B_0=\mathbf C[C_m]/(F)[z].
\]
This ring embeds in \(R\), and setting \(E=0\) gives a retraction \(R\to B_0\). Apply the descended cyclic map to the retracted argument. Its image is divisible by \(x_m\), which every \(e\in E\) annihilates in \(R\); hence the extra connected-sum relations also respect (4).

Adjunction gives
\[
\operatorname{Hom}_R(J,R)/(R\cdot\iota)
\cong\operatorname{Ext}^1_R(R/J,R)
\cong(R/J)(-1),
\tag{5}
\]
where \(\iota\) is inclusion. The degree-one part is one-dimensional. The class of \(\phi\) is nonzero: its value \(x_1x_mx_i\) on \(zx_i\) is a nonzero face monomial independent of \(z\), whereas multiplication by any element of \(R\) sends \(zx_i\) to a multiple of the polynomial variable \(z\). Therefore \(\iota,\phi\) generate \(\operatorname{Hom}_R(J,R)\).

Introduce another degree-one variable \(T\). The unprojection ring has the presentation
\[
\begin{split}
S=\mathbf C[x_1,\ldots,x_m,E,z,T]\big/\bigl(
&I_{K_{n,m}},\ Te\ (e\in E),\\
&T x_a x_b\ (2\le a<b\le m-1,\ b-a\ge2),\\
&(zT-x_1x_m)x_i\ (3\le i\le m-2)
\bigr).
\end{split}
\tag{6}
\]
The unprojection theorem makes \(S\) Gorenstein of dimension five. The displayed \(\phi\) need not itself be injective: changing it by a suitable degree-one multiple of \(\iota\) produces an injective lift and only translates \(T\), as in the independence-of-lift statement of Papadakis–Reid.

Setting \(z=0\) in (6) inserts \(T\) between \(x_m\) and \(x_1\) in the growing cyclic block. The added monomials are exactly its new missing triangles, together with the new cross nonfaces \(eT\). Consequently
\[
S/(z)\cong\mathbf C[K_{n,m+1}]
\tag{7}
\]
as standard graded rings. The quotient has dimension four; since \(S\) is Cohen–Macaulay of dimension five, \(z\) is regular. Thus \(a(S)=-1\), and \(\operatorname{Proj}S\) is an arithmetically Gorenstein fourfold with dualizing sheaf \(\mathcal O(-1)\).

## Homogeneous family and surviving component

For a linear form \(L\) in the other variables, introduce a degree-zero parameter \(t\) and take
\[
S[t]/(z-tL).
\tag{8}
\]
This is flat near \(t=0\). If \(tf=(z-tL)g\), reduction modulo \(t\) and regularity of \(z\) force \(g\) to be divisible by \(t\); canceling \(t\) proves that the quotient is \(t\)-torsion-free. The same degreewise discrete-valuation-ring argument used in the Huneke–Ulrich note proves flatness. The central ring is (7), and every regular hyperplane fiber has the appropriate threefold Hilbert series and \(a\)-invariant zero. This explains the grading issue: the allowed substitution is \(z=tL\); replacing \(z\) by a degree-zero nonzero scalar does not preserve the projective grading.

However, (8) is not a smoothing. Every facet of the fixed block other than the gluing facet contains an exclusive vertex. Set all coordinates outside one such facet to zero, except \(z\). The variables \(T\) and \(x_5,\ldots,x_m\) vanish, and (6) restricts to the polynomial ring in the four facet coordinates and \(z\). This is a coordinate \(\mathbf P^4\) component of \(\operatorname{Proj}S\). A general hyperplane \(z=tL\) cuts it in a \(\mathbf P^3\), while the part with \(E=0\) also survives. The resulting hyperplane fiber remains reducible. Its degree-zero cohomology is \(\mathbf C\), so it is connected and cannot be a smooth disjoint union either.

## Compatible-pair problem

The center \(\operatorname{Proj}(R/J)\) is a degree-\((m-1)\), index-two threefold; in this special presentation it is a double projective cone over a polygon. A regular hyperplane section has dimension two and dualizing sheaf \(\mathcal O(-1)\). A smooth deformation of such a section would be an anticanonically embedded del Pezzo surface of degree \(m-1\).

The first two possible transitions from the established Huneke–Ulrich case are therefore:

* Growing the seven-vertex block: \(C_6\#C_7\to C_6\#C_8\), with degree-six surface center.
* Growing the six-vertex block after interchanging the blocks: \(C_6\#C_7\to C_7\#C_7\), with degree-five surface center.

To realize either transition smoothly, one needs a deformation of \(J\subset R\) preserving flat graded Gorenstein base and quotient rings, together with a lift of the degree-one Hom generator, such that the unprojection has a smooth general hyperplane section. The smoothing of the base algebra alone does not give a deformation of its center. This is the concrete remaining construction problem.

A mechanism requiring smooth del Pezzo surface centers has a numerical stopping point: their degree is at most nine. Thus this version can use a growing block only with \(m\le10\); the last prospective target along \(C_6\#C_m\) would be \(C_6\#C_{11}\). This bound concerns the proposed smooth-center mechanism, not every possible smoothing of a larger connected sum.

## Separate format and numerical limit

Increasing the size of the ordinary linear Huneke–Ulrich matrix does not provide an unlimited substitute. For a \(2n\times2n\) alternating matrix and vector, the universal ideal has codimension \(2n-1\), final resolution shift \(4n-3\), and regularity \(2n-2\). A general threefold linear section therefore has
\[
\omega_X\cong\mathcal O_X(2n-6).
\]
Only the \(6\times6\) format is Calabi–Yau. Adding regular equations of degrees \(d_i\ge1\) changes the exponent to \(2n-6+\sum_i(d_i-1)\), so it cannot repair a larger matrix. The shift follows from the bigraded Koszul-homology description in [Sam–Weyman, §3 and Theorem 3.2](https://arxiv.org/pdf/1203.3168).

There is also a direct numerical limit on this particular sequence of connected sums. For \(C_6\#C_m\),
\[
h=(1,m-2,3+(m-3)(m-4)/2,m-2,1),
\]
so a smooth Calabi–Yau with the inherited polarization would satisfy
\[
H^3=\frac{m^2-3m+14}{2},\qquad
c_2\cdot H=-m^2+15m+10.
\]
The second expression is negative for every \(m\ge16\), contradicting nonnegativity of \(c_2\) against an ample class. For orientation, \(m=14\) gives \((H^3,c_2H)=(84,24)\), and \(m=15\) gives \((97,10)\); these arithmetic values do not assert existence. This obstruction is specific to fixing the six-vertex block and enlarging the other one. It does not settle repeated connected sums of many fixed blocks.
