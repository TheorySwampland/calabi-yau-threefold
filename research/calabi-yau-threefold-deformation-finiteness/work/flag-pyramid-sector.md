# A boundary with fourteen flat edges

Date: 2026-10-12. Status: an explicit convex integral boundary with fourteen flat interface edges, primitive boundary triangles, normalized volume 168, and exactly twenty-one interior lattice points. Nevertheless, it cannot carry the prescribed unit-tetrahedron exterior: three boundary sectors require at least seven smooth cones, whereas the exterior permits four. No positive collar/exterior pair or algebraic gluing is constructed.

## Boundary

Use the interface labels

\[
(x_0,x_1,x_2,x_3,x_4)=(a_6,a_7,a_0,a_1,a_2),
\qquad
(y_0,y_1,y_2,y_3,y_4)=(b_{21},b_{22},b_0,b_1,b_2).
\tag{1}
\]

Set

\[
\begin{aligned}
x_i&=(2i-1,i,0),&&0\le i\le4,\\
y_j&=(4j,3j,7j),&&0\le j\le3,\\
y_4&=(0,1,0).
\end{aligned}
\tag{2}
\]

The closed region \(P\) is the convex pyramid with apex \(y_3=(12,9,21)\) and base quadrilateral

\[
Q=\operatorname{conv}\{x_0,y_0,x_4,y_4\}\subset\{z=0\}.
\tag{3}
\]

The three points \(x_1,x_2,x_3\) subdivide the base diagonal \(x_0x_4\) into four primitive segments. The points \(y_1,y_2\) subdivide the side edge \(y_0y_3\) into three primitive segments. The sixteen interface triangles

\[
x_ix_{i+1}y_\epsilon\quad(0\le i<4,\ \epsilon\in\{0,4\}),
\qquad
x_\epsilon y_jy_{j+1}\quad(\epsilon\in\{0,4\},\ 0\le j<4)
\tag{4}
\]

give an embedded triangulation of \(\partial P\).

All these triangles are primitive in their affine-plane lattices. For the eight base triangles, the planar determinant is \(\pm1\). For the side triangles with \(j=0,1,2\), the cross products of their two edge vectors, up to sign, are

\[
(0,-7,3),\qquad (-28,49,-5),
\tag{5}
\]

at \(x_0,x_4\), respectively. For the two triangles with \(j=3\), they are

\[
(-21,21,4),\qquad(63,-147,20).
\tag{6}
\]

Every displayed vector has content one. Thus \(\partial P\) contains exactly its ten displayed lattice vertices.

The base has ordinary lattice area four, equivalently normalized area eight. Its lattice height is twenty-one, so

\[
\operatorname{Vol}_{\mathbf Z}(P)=8\cdot21=168.
\tag{7}
\]

## Interior point

The region also has the correct interior lattice-point count for the fixed exterior:

\[
\#(\operatorname{int}P\cap\mathbf Z^3)=21.
\tag{8}
\]

Here is an exact finite slice description. In planar coordinates, the base quadrilateral satisfies

\[
y\ge0,\qquad 7y-4x\ge0,
\qquad3x-7y+7\ge0,\qquad x-y+1\ge0.
\]

At height \(z\), its scaled translate has base coordinates proportional to

\[
(21x-12z,\ 21y-9z),
\qquad \text{scale denominator }21-z.
\]

Hence an interior integral point is exactly an integer triple with \(1\le z\le20\) satisfying

\[
\begin{aligned}
7y-3z&>0,\\
49y-28x-5z&>0,\\
63x-147y+20z+147&>0,\\
21x-21y-4z+21&>0.
\end{aligned}
\tag{9}
\]

The resulting list is:

| \(z\) | Interior pairs \((x,y)\) |
| --- | --- |
| \(1\) | \((1,1),(3,2),(5,3)\) |
| \(2\) | \((1,1),(2,2),(3,2)\) |
| \(3\) | \((2,2),(4,3)\) |
| \(4\) | \((2,2),(4,3),(6,4)\) |
| \(5\) | \((4,3),(6,4)\) |
| \(6\) | \((4,3)\) |
| \(7\) | \((5,4)\) |
| \(8\) | \((5,4),(7,5)\) |
| \(9\) | \((5,4),(7,5)\) |
| \(12\) | \((8,6)\) |
| \(13\) | \((8,6)\) |

All other integral heights have no interior lattice points. The pyramid lies in \(-1\le x\le12\), \(0\le y\le9\), \(0\le z\le21\); the linear inequalities (9) therefore give both an exact enumeration and a direct way to verify completeness of the list. The total is twenty-one.

## Flat edge

Fourteen of the twenty-four interface edges are flat:

| Edge type | Number | Reason |
| --- | ---: | --- |
| \(x_ix_{i+1}\), \(0\le i<4\) | 4 | Both incident boundary triangles lie in the base plane. |
| \(x_i y_\epsilon\), \(i=1,2,3\), \(\epsilon\in\{0,4\}\) | 6 | Both incident triangles lie in the base plane. |
| \(x_\epsilon y_j\), \(\epsilon\in\{0,4\}\), \(j=1,2\) | 4 | The adjacent \(y\)-segments are collinear. |

At these edges the primitive transverse endpoint rays are opposite, so the intrinsic signed invariant of [flag-oriented-sector.md](flag-oriented-sector.md) has \(q=0\). Two retained boundary models with this flat-edge pattern would pass the local fan criterion at all fourteen of these edges. This changes the convexity pattern of the earlier eighteen-failure example substantially.

The remaining ten edges are convex because \(P\) is convex. Doubling this boundary would therefore have fourteen locally compatible edges and ten failures. This is only a diagnostic statement about boundary sectors: no required collar filling is supplied, and counting ten failures gives no upper bound of ten on their eventual algebraic charges.

## Minimal sector

The prescribed exterior cannot realize (2), even before requiring regular heights. Consider any of the three edges

\[
e_j=\{y_j,y_{j+1}\},\qquad j=0,1,2.
\tag{10}
\]

Their common primitive direction is

\[
v=(4,3,7).
\]

The two boundary triangles at \(e_j\) have third vertices \(x_0,x_4\). Since \(y_j=jv\), their images in \(N=\mathbf Z^3/\mathbf Zv\) are independent of \(j\). Put

\[
c=x_0=(-1,0,0),\qquad s=(-2,-2,-5).
\]

The determinant \(\det(v,c,s)=-1\), so \((\bar c,\bar s)\) is an integral basis of \(N\). Moreover,

\[
x_4=17c+28s+20v.
\tag{11}
\]

Thus the convex sector occupied by the pyramid has primitive endpoint vectors

\[
(1,0),\qquad (17,28).
\tag{12}
\]

**Lemma.** Every smooth subdivision of the cone (12) has at least seven two-dimensional cones. Seven are sufficient.

To prove the lower bound, consider the eight primitive vectors

\[
(1,0),(1,1),(2,3),(5,8),(8,13),(11,18),(14,23),(17,28).
\tag{13}
\]

All are indecomposable nonzero lattice points in the semigroup of (12). The first two have value one under the integral functional \(x\), which is strictly positive on every nonzero point of the cone. The remaining six have value one under \(5x-3y\), also strictly positive on the cone: its values at the endpoint vectors are five and one. A sum of two nonzero lattice points would have value at least two under the corresponding functional.

Every indecomposable vector must be a ray generator in any smooth subdivision. Indeed, if it lies in a smooth cone with primitive basis \(u,w\), it is a nonnegative integral combination \(a u+b w\). Unless it equals one generator, this is a decomposition into two nonzero lattice points. Consequently all eight rays in (13) are compulsory, giving at least seven cones.

Their consecutive determinants are all one. For the first three pairs this is immediate; from \((2,3)\) onward successive vectors differ by \((3,5)\), and

\[
\det((x,y),(x+3,y+5))=5x-3y=1.
\]

They therefore give a smooth seven-cone subdivision, proving the exact minimum.

In the actual exterior

\[
C=(C_8*B_{\rm far})\cup(A_{\rm far}*B_{\rm near}),
\]

every near-\(B\) edge belongs to exactly four tetrahedra, one for each edge of

\[
A_{\rm far}=(a_2,a_3,a_4,a_5,a_6).
\tag{14}
\]

Those four unit tetrahedra would give a four-cone smooth subdivision of (12), contradicting the lemma. This excludes the boundary realization (2) for the prescribed exterior, regardless of the assignment of its twenty-one interior lattice points, the positions of the three interior \(a\)-vertices, or a proposed height function.

## Scope

The example meets primitive boundary, embeddedness, convexity, the exterior volume, the exterior interior-point count, and a flat-edge pattern that permits fourteen local matches. It fails because the **actual cone resolution length** is incompatible with the prescribed edge link. The number of tetrahedra alone is not the issue: [flag-interface-incidence.md](flag-interface-incidence.md) shows that all abstract sector-length pairs are individually compatible with some complete smooth fans. Here the marked endpoint lattice vectors make that length impossible.

This supplies a further necessary condition for a constructive attachment search: at a convex boundary edge, the prescribed sector length must accommodate every indecomposable lattice ray of its endpoint cone. The condition is elementary and independent of regularity. It does not prove an all-model thirteen-charge lower bound, and it does not produce a positive collar/exterior attachment.

The slice enumeration first identified the correct twenty-one-point boundary, and a direct unit-edge assignment attempt found no exterior realization. The lemma replaces that assignment search by the explicit local obstruction. No further search or verification of older models is needed for this result.
