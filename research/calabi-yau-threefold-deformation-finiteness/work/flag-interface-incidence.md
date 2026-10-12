# Local incidence at the flag interface

Date: 2026-10-12. Status: exact edge-sector incidence and two limitations of an obstruction based only on local fan existence. The eight interfaces with two tetrahedra on each side also give a necessary relation between their internal rays. No actual collar–exterior pair with charge at most twelve, and no universal thirteen-charge obstruction, is obtained.

## Edge incidence

Use the collar \(U_L\), \(L\ge2\), and exterior \(C\) from [flag-bent-collar.md](flag-bent-collar.md) and [flag-positive-exterior.md](flag-positive-exterior.md). This section uses their abstract tetrahedral incidence, without retaining their displayed coordinates. The interface paths are

\[
X=(a_6,a_7,a_0,a_1,a_2),\qquad
Y=(b_{21},b_{22},b_0,b_1,b_2).
\tag{1}
\]

For an interface edge \(e\), let \(t_U(e),t_C(e)\) be the numbers of tetrahedra containing it on the two sides. Equivalently, these are the numbers of two-dimensional cones in its two transverse sector fans. The complete table, grouped by equal pairs, is

| Interface edge | Number | \(t_U\) | \(t_C\) |
| --- | ---: | ---: | ---: |
| Four consecutive edges of \(X\) | 4 | 4 | 19 |
| Four consecutive edges of \(Y\) | 4 | 4 | 4 |
| \(a_0b_2,a_0b_{21},a_2b_0,a_6b_0\) | 4 | 3 | 2 |
| \(\{a_1,a_7\}\times\{b_2,b_{21}\}\) | 4 | 2 | 2 |
| \(\{a_2,a_6\}\times\{b_1,b_{22}\}\) | 4 | 2 | 2 |
| \(a_2b_2,a_6b_{21}\) | 2 | 2 | 3 |
| \(a_2b_{21},a_6b_2\) | 2 | 1 | 3 |

Here \(\times\) denotes all four edges between the displayed vertex pairs. The twenty-four edges are distinct, and the counts do not depend on \(L\).

The table follows directly from the incidence descriptions. On the collar side the ring is

\[
(r_0,\ldots,r_5)=(a_1,w_{31},b_1,a_7,w_{32},b_{22}),
\]

and the tetrahedra over its \(i\)-th edge use consecutive pairs in

\[
p_0,p_1,\ldots,p_L,A(i),B(i),
\]

cyclically, where \(p_0=b_0,p_L=a_0\), \(A(i)=b_2\) for \(i=0,1,2\) and \(b_{21}\) otherwise, and \(B(i)=a_2\) for \(i=5,0,1\) and \(a_6\) otherwise. On the exterior side the tetrahedra are the joins in

\[
C=(C_8*B_{\rm far})\cup(A_{\rm far}*B_{\rm near}),
\tag{2}
\]

with far path lengths nineteen and four. For example, each \(X\)-edge belongs to the nineteen tetrahedra over \(B_{\rm far}\); a corner cross edge belongs to three exterior tetrahedra because the corresponding endpoint belongs to two \(C_8\)-edges and one additional near-path tetrahedron. Counting the collar cyclic lists gives the distinction between its one- and two-cone corner sectors.

Every pair in the table occurs as the cone counts of two complementary smooth sectors. More generally, if positive integers \(s,t\) satisfy \(s+t\ge3\), start with the three-ray fan

\[
(1,0),(0,1),(-1,-1).
\]

Insert sums of adjacent primitive rays until it has \(s+t\) rays. These are smooth star subdivisions, so the result remains a complete smooth fan. Splitting its cyclic cone list after \(s\) cones gives embedded complementary sectors of lengths \(s,t\). In particular, the prescribed edge-sector lengths, considered independently, force no interface failure at all. This construction does not assign their rays consistently across different edges.

## Four-cone relation

The eight \((2,2)\) edges in the table impose a more specific coupling condition than their cone counts alone suggest. Let \(c,d\) be the labelled primitive endpoint rays in the transverse lattice, and let \(u\) and \(v\) be the internal rays on the collar and exterior sides after a proposed identification. Orient the complete fan so that its cyclic order is

\[
c,u,d,v.
\tag{3}
\]

Because \((c,u)\) is a unimodular basis, use coordinates

\[
c=(1,0),\qquad u=(0,1),\qquad d=(-1,q).
\tag{4}
\]

The coefficient \(-1\) follows from \(\det(u,d)=1\). Thus a two-cone sector has endpoint residue \(p=-1\); for two such sectors the residue condition in [flag-oriented-sector.md](flag-oriented-sector.md#criterion) is automatic whenever their signed determinants are opposite.

Write \(v=(r,-1)\), as required by \(\det(v,c)=1\). The remaining unit equation is

\[
1=\det(d,v)=1-qr,
\qquad\text{so}\qquad qr=0.
\tag{5}
\]

Consequently:

* If \(q\ne0\), compatibility forces \(v=-u\). The two internal primitive rays are opposite.
* If \(q=0\), the boundary rays satisfy \(d=-c\), while \(r\) is unrestricted. In this flat case the internal rays need not be opposite.

This is also a direct elementary proof that a smooth complete four-ray fan has an opposite pair, with the stronger identification of that pair when the common endpoint rays are noncollinear.

Suppose, additionally, that the two sectors have been put in one integral affine development near the edge \(e=\{a,b\}\). Let \(z_U,z_C\) be the vertices supplying their internal rays, and suppose \(q\ne0\). Equation (5) then says

\[
\overline{z_U-a}+\overline{z_C-a}=0
\quad\text{in}\quad
\mathbf Z^3/\mathbf Z(b-a).
\]

Equivalently, for some integer \(k\),

\[
z_U+z_C=(2-k)a+kb.
\tag{6}
\]

The statement is local to that identified edge lattice. Separate edgewise compatibilities do not automatically place all eight equations (6) in a single common affine coordinate system. Deriving such a common system, or an invariant substitute that couples these equations around interface triangles, is an unresolved additional step.

## Vertex link

There is no obstruction coming merely from the existence of a smooth projective three-dimensional fan with the combinatorics of an individual vertex link. In fact every vertex link of the full prepared and repeatedly subdivided flag sphere has such a realization.

Here is an inductive proof that covers every edge stellar subdivision of a join of two cycles.

Initially, a vertex link in \(C_8*C_{23}\) is either \(S^0*C_{23}\) or \(S^0*C_8\). A cycle of any length \(m\ge3\) is the combinatorial fan of a smooth projective toric surface: start with the fan of \(\mathbf P^2\) and perform \(m-3\) smooth star subdivisions. Taking its product with the fan of \(\mathbf P^1\) gives a smooth projective three-dimensional fan whose underlying link is \(S^0*C_m\).

Now stellarly subdivide an edge \(ab\) of a simplicial three-sphere, with new vertex \(z\).

* The link of \(a\) is combinatorially unchanged, with \(b\) relabelled as \(z\); the same holds at \(b\).
* If an old vertex \(w\) lies in \(\operatorname{lk}(ab)\), its link undergoes stellar subdivision at the edge \(ab\). In an existing smooth fan this is realized by inserting the primitive sum of the two ray generators. It remains smooth, and the toric blowup preserves projectivity.
* Every other old vertex link is unchanged.
* The new vertex link is \(S^0*\operatorname{lk}(ab)\). The latter edge link is a cycle, so the product construction above applies again.

Induction proves the claim for both preparatory subdivisions and every repeated child-edge subdivision. These vertex-fan realizations are independent choices. The argument supplies no agreement of primitive generators, heights, or lattice identifications between neighboring vertex stars.

Thus the incidence tables admit individual complete smooth fans at both edge and vertex levels. A universal obstruction must use compatibility of these local realizations, their actual embeddings and primitive vectors, or further algebraic data.

## Topological threshold

Even the particular interface sphere, together with embedded positive unit tetrahedral fillings on both sides considered separately, does not force thirteen failures if their prescribed interior incidence is omitted. Put

\[
x_i=(i,0,0),\qquad y_j=(0,j,1),\qquad 0\le i,j\le4.
\tag{7}
\]

The sixteen tetrahedra \(x_ix_{i+1}y_jy_{j+1}\) triangulate the convex join of the two line segments and have determinant of magnitude one. They admit a strict integral lower lifting, for example

\[
H(x_i)=i^2,\qquad H(y_j)=j^2.
\tag{8}
\]

For a tetrahedron indexed by \(i,j\), its affine interpolant has residual \((k-i)(k-i-1)\) at \(x_k\), and \((l-j)(l-j-1)\) at \(y_l\); these residuals are positive exactly off its four vertices. Thus (8) proves strict regularity directly.

Take two copies of this ball with the same boundary marking. The twelve cross edges with one internal path vertex are flat on both sides and pass the exact oriented sector criterion. The eight path edges and four corner cross edges are nonflat convex on both sides and fail it. There are exactly twelve compatible and twelve incompatible interface edges.

Each ball has normalized volume sixteen and no interior lattice points. These fillings therefore cannot be the required collar and exterior, whose volumes are \(6L+18\) and 168. Nor does counting twelve failures construct charged local germs or establish an upper bound of twelve on their total charge. The example only isolates the role of the prescribed fillings: the interface topology and separate positive unit fillings alone do not yield a thirteen-edge lower bound.
