# Bending in the fixed exterior band

Date: 2026-10-12. Status: a complete-fan consequence of the edge charts, and a reduction of the untouched exterior band to at most five straight segments. Neither a bound on the core length nor a compatible compactification with fixed charge is obtained.

## Vertex fan from edge chart

Let the closed star of a vertex \(v\) in a triangulated three-manifold have one common affine development. Suppose every tetrahedron is nondegenerate, their orientations are coherent, and every edge incident to \(v\) has a complete quotient fan of winding one. Then the developed tetrahedral cones at \(v\) form a complete fan.

Translate the developed image of \(v\) to the origin. Each tetrahedron incident to \(v\) has three linearly independent edge vectors. A nonzero nonnegative combination of those vectors cannot vanish. Radial normalization therefore gives a continuous map

\[
f:\left|\operatorname{lk}(v)\right|\longrightarrow S^2.
\tag{1}
\]

Its restriction to each link triangle is a homeomorphism onto a spherical triangle. Across a link edge, coherent tetrahedral orientations place the two opposite vertices on opposite sides of the common face, so \(f\) is a local homeomorphism there. At a link vertex, the transverse sectors of \(f\) are precisely the quotient fan at the corresponding edge incident to \(v\). Winding one makes \(f\) a local homeomorphism at these points also.

The source is \(S^2\). A continuous local homeomorphism from this compact space to \(S^2\) is a covering map: its image is nonempty, open and closed, and compactness supplies properness. Since the target is simply connected, the covering has one sheet. Thus (1) is a homeomorphism, which proves the assertion about the cones.

The argument is topological and affine. It supplies no algebraic toric chart at \(v\). It also does not apply when an incident edge is charged or when there is no common development. Under its stated hypotheses, however, the complete vertex-fan assumption in [flag-bend.md](flag-bend.md) follows from the edge charts already used to build the affine structure.

## Complementary common ring

The fixed exterior of the flag family contains the unchanged band

\[
V=C_8*B_{\rm far},\qquad
C_8=(a_0,a_1,\ldots,a_7),\qquad
B_{\rm far}=(b_2,b_3,\ldots,b_{21}).
\tag{2}
\]

It is the union of the two seventy-six-tetrahedron bands

\[
A_{\rm near}*B_{\rm far}
\quad\text{and}\quad
A_{\rm far}*B_{\rm far}
\]

from [flag-gluing.md](flag-gluing.md). Neither preparatory subdivision changes a tetrahedron in (2). In particular, \(V\) has nineteen core edges, eight ring vertices, and 152 tetrahedra.

Assume \(V\) has one integral affine development with coherent unit tetrahedra and winding-one fans at every interior edge. Its eighteen interior core vertices are \(b_3,\ldots,b_{20}\). All edges incident to one of these vertices are interior edges of \(V\), so the preceding result supplies their complete vertex fans.

The bend argument of [flag-bend.md](flag-bend.md) works for a ring of any size. Here it gives the following alternative:

* If \(a_0,\ldots,a_7\) are coplanar, at most one of the eighteen bends is nonzero.
* Otherwise, there are at most four nonzero bends. Every bend occurs at the midpoint of two nonadjacent ring vertices, and different bends use disjoint ring pairs.

No straightness assumption on either preparatory path or on the long original core is used in this conclusion.

For clarity, define

\[
\beta_j=b_{j-1}+b_{j+1}-2b_j,
\qquad 3\le j\le20.
\tag{3}
\]

At a nonzero bend, put \(q_i=a_i-b_j\). The adjacent unit tetrahedra imply

\[
(q_i\times q_{i+1})\cdot\beta_j=0
\quad\text{for all }i.
\tag{4}
\]

Projecting the \(q_i\) modulo \(\mathbf R\beta_j\), successive nonzero images are collinear. Unless the ring is coplanar, at least two \(q_i\) must vanish in this quotient. Completeness of the vertex fan permits exactly two such rays, in opposite directions. Their primitiveness then gives

\[
b_j=\frac{a_s+a_t}{2},\qquad
\beta_j=m\frac{a_s-a_t}{2},
\qquad m\in\mathbf Z\setminus\{0\}.
\tag{5}
\]

The indices \(s,t\) are nonadjacent. The area covector below shows that pairs belonging to different bend positions are disjoint, proving the bound of four.

## Area covector and finite parameter

Define

\[
A_C=\sum_{i=0}^7 a_i\times a_{i+1},
\qquad a_8=a_0.
\tag{6}
\]

Summing the eight unit equations for one core edge cancels the terms involving its initial vertex and gives

\[
A_C\cdot(b_{j+1}-b_j)=8,
\qquad 2\le j<21.
\tag{7}
\]

Consequently \(A_C\ne0\), and

\[
h_C(x)=\frac{A_C\cdot(x-b_2)}8
\tag{8}
\]

satisfies \(h_C(b_j)=j-2\). Equation (4) implies \(A_C\cdot\beta_j=0\). In (5), both paired ring vertices therefore have \(h_C\)-value \(j-2\). Two different bend positions cannot share a ring vertex.

If \(g_C\) is the greatest common divisor of the coordinates of \(A_C\), then \(g_C\mid8\). The primitive integral covector \(A_C/g_C\) increases at every core step by

\[
\delta_C=8/g_C\in\{1,2,4,8\}.
\tag{9}
\]

Both (7) and this index statement are independent of a common integral affine change of coordinates.

In the noncoplanar case, choose the nonzero bend positions

\[
3\le k_1<\cdots<k_s\le20,\qquad s\le4,
\]

and their disjoint ring pairs \((u_\nu,v_\nu)\). With \(e_0=b_3-b_2\), all intermediate vertices are then determined by

\[
b_j=b_2+(j-2)e_0
 +\sum_{\nu=1}^s
 \max(0,j-k_\nu)\,m_\nu\frac{a_{u_\nu}-a_{v_\nu}}2,
\tag{10}
\]

together with the midpoint conditions

\[
b_{k_\nu}=\frac{a_{u_\nu}+a_{v_\nu}}2.
\tag{11}
\]

The band has at most five straight segments. For a fixed segment \(P+qd\), each ring-edge determinant is independent of \(q\):

\[
\det(a_i-P-qd,a_{i+1}-P-qd,d)
=\det(a_i-P,a_{i+1}-P,d).
\tag{12}
\]

Its 152 unit-volume equations therefore reduce to at most forty equations, one for each ring edge on each segment. The prescribed endpoint is imposed by (10) at \(j=21\). There are only finitely many choices of bend positions and ring pairs. The remaining integrality, winding and attachment conditions must still be retained; (10)–(12) do not assert sufficiency.

## Limit

This reduction bounds the number of affine segments, not the size of their slopes. Even a single bend has unbounded integral magnitude under unit-volume and complete-fan conditions alone. For example, use the coplanar six-ray ring and collar of [flag-bent-collar.md](flag-bent-collar.md), \(p_1=0\), and a straight vertical core above \(p_1\). For any integer \(M\), the integral piecewise linear homeomorphism

\[
\Phi_M(x,z)=
\begin{cases}
(x-Mzw,z),&z\le0,\\
(x,z),&z\ge0,
\end{cases}
\tag{13}
\]

where \(w\) is a primitive ring vector, sends the lower endpoint \((0,-1)\) to \((Mw,-1)\). It preserves every tetrahedral determinant and every complete fan, while the bend at \(p_1\) becomes \((Mw,0)\). The positive-height construction in [flag-bent-collar.md](flag-bent-collar.md) applies to every integral bend vector \(Mw\) and realizes this arbitrary bend on the whole first collar as a normal toric local deformation. Compatibility with the fixed exterior remains unresolved.

Thus fixed ring size, a bounded number of bends, and bounded affine integrality indices do not by themselves bound the numerical parameters entering a compact attachment. The coupled long-core and exterior systems still allow unbounded integer shear variables. No compatible fixed-charge compactification has been constructed, and none has been excluded by the reduction above.
