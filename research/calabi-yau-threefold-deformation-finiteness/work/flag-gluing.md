# Farther attachment of the flag collar

Date: 2026-10-12. Status: an all-length affine extension through seventy-two fixed exterior tetrahedra, with exact failure at its prescribed final seam. The coordinates differ from the collar with positive height in [flag-collar-height.md](flag-collar-height.md). Positive heights for the extension below and a global Calabi–Yau smoothing remain unproved.

## Fixed complement

Use the labels and \(L=n-28\ge1\) of [flag-affine.md](flag-affine.md). In the original join \(C_8*C_{23}\), divide the two cycles into paths

\[
\begin{aligned}
A_{\rm near}&=(a_6,a_7,a_0,a_1,a_2),&
A_{\rm far}&=(a_2,a_3,a_4,a_5,a_6),\\
B_{\rm near}&=(b_{21},b_{22},b_0,b_1,b_2),&
B_{\rm far}&=(b_2,b_3,\ldots,b_{21}).
\end{aligned}
\tag{1}
\]

The two preparatory stellar subdivisions and every repeated child-edge subdivision occur in \(A_{\rm near}*B_{\rm near}\). Its resulting subdivision is exactly the first collar \(U_L\), with \(6L+18\) tetrahedra. The full sphere has \(6L+186\) tetrahedra. Its remaining 168 tetrahedra are

\[
\begin{array}{c|c}
\text{Region}&\text{Number of tetrahedra}\\ \hline
A_{\rm far}*B_{\rm near}&16\\
A_{\rm near}*B_{\rm far}&76\\
A_{\rm far}*B_{\rm far}&76.
\end{array}
\tag{2}
\]

These interiors are disjoint. Thus this is a fixed complement in the combinatorial sense; its numerical affine coordinates can depend on \(L\).

## Extension with changed collar coordinates

Retain the ring labels

\[
(r_0,\ldots,r_5)=(a_1,w_{31},b_1,a_7,w_{32},b_{22})
\]

and the six transverse rays

\[
(v_0,\ldots,v_5)=((1,0),(0,1),(-1,2),(0,-1),(1,-1),(2,-1)).
\tag{3}
\]

Use the following three-dimensional coordinates:

\[
\begin{aligned}
r_i&=(v_i,z_i),& (z_0,\ldots,z_5)&=(0,0,0,2L,L,0),\\
p_j&=(0,0,j),&0&\le j\le L,\\
b_2&=(-1,2,1),&b_{21}&=(2,-1,1),\\
a_2&=(4-2L,2L-2,-1),&a_6&=(0,-2,4L-1).
\end{aligned}
\tag{4}
\]

Here \(p_0=b_0\) and \(p_L=a_0\). These are new coordinates: the positive height proved for the earlier collar is not being transported to them.

For ring edge \(i\), the outer link vertices are

\[
A(i)=\begin{cases}b_2&i=0,1,2,\\b_{21}&i=3,4,5,\end{cases}
\qquad
B(i)=\begin{cases}a_2&i=5,0,1,\\a_6&i=2,3,4.\end{cases}
\tag{5}
\]

Order its tetrahedra by consecutive pairs in the link cycle

\[
p_0,p_1,\ldots,p_L,A(i),B(i).
\tag{6}
\]

Every ordered tetrahedron \((r_i,r_{i+1},x,y)\) in (6) has determinant \(+1\). More explicitly, quotienting by the ring edge and translating its image to the origin gives

\[
p_j\longmapsto(1,j),\qquad A(i)\longmapsto(0,1),\qquad B(i)\longmapsto(-1,-1)
\tag{7}
\]

in a suitable integral quotient basis, for every \(i\). These rays form a smooth complete fan for every \(L\). Core-edge fans are the complete six-ray fan (3). Every other interior collar edge has valence four, as in the incidence list of [flag-affine.md](flag-affine.md). Coherent positive determinants imply that each successive quotient cone turns through an angle strictly between zero and \(\pi\). Four such turns form a positive integral multiple of \(2\pi\) smaller than \(4\pi\), hence precisely \(2\pi\). Thus the whole collar is a valid integral affine realization.

Now set

\[
b_j=(1-j,\;3j-4,\;2j-3-2L(j-2)),\qquad2\le j\le20.
\tag{8}
\]

This agrees with (4) at \(j=2\). Write the vertices of \(A_{\rm near}\) in their order as \(c_0,\ldots,c_4\). Direct expansion gives the polynomial identity

\[
\det(c_{i+1}-c_i,\ b_j-c_i,\ b_{j+1}-c_i)=1,
\qquad0\le i<4,\quad2\le j<20.
\tag{9}
\]

Consequently the seventy-two tetrahedra of

\[
A_{\rm near}*(b_2,b_3,\ldots,b_{20})
\tag{10}
\]

are coherently oriented unit simplices extending (4). Their orientation agrees with the collar across the attachment triangles: on \((c_i,c_{i+1},b_2)\), the positive normal direction points from the collar into the added strip.

The newly completed seam edge \(\{a_0,b_2\}\) has link vertices

\[
(a_1,w_{31},b_1,a_7,b_3).
\]

The integral basis

\[
(b_2-a_0,\ a_1-a_0,\ w_{31}-a_0)
\]

has determinant one. Projecting to its last two coordinates gives the smooth complete fan

\[
(1,0),\ (0,1),\ (-1,2),\ (0,-1),\ (1,-1).
\tag{11}
\]

The other newly completed seam edges are \(\{a_7,b_2\}\) and \(\{a_1,b_2\}\), both of valence four. All farther interior cross edges of the added strip also have valence four. The preceding angle argument therefore proves completeness at every new interior edge. This establishes an affine extension of the valid whole collar.

## Prescribed endpoint

The extension (8) reaches

\[
b_{20}=(-19,56,37-36L),
\]

but its prescribed endpoint in the collar is \(b_{21}=(2,-1,1)\). The four ordered tetrahedra \((c_i,c_{i+1},b_{20},b_{21})\) have determinants

\[
(114L-21,\ 93,\ 93,\ 201-108L).
\tag{12}
\]

They therefore fail the unit-volume requirement for every \(L\ge1\); the last also has the wrong orientation when \(L\ge2\).

The exact endpoint equations for an unknown \(W=(x,y,z)\) are

\[
\det(c_{i+1}-c_i,\ b_{20}-c_i,\ W-c_i)=1,
\qquad i=0,1,2,3.
\tag{13}
\]

For \(L\ge2\), their unique solution is

\[
W=(-20,59,39-38L),
\tag{14}
\]

the continuation of the same progression. For example, the coefficient determinant of the first three equations is \(703(L-1)\). At \(L=1\), the complete solution is instead

\[
z=1,\qquad56x+19y=1.
\tag{15}
\]

The prescribed endpoint satisfies neither (14) nor (15). This excludes this particular developed strip from closing onto its fixed endpoint. It does not exclude another collar fan, another strip development, or a charged attachment. After the seventy-two tetrahedra, 96 tetrahedra of the full sphere remain outside the constructed region.

## Restriction on the collar with proved height

There is also a precise failure if one insists on preserving the original positive-height collar coordinates. Those coordinates have

\[
A_{\rm near}=((0,-2,-1),(0,-1,0),(0,0,L),(1,0,0),(1,1,-1)),
\qquad b_2=(-1,2,1).
\tag{16}
\]

For an attempted first new vertex \(b_3=(x,y,z)\), the four coherent unit-volume equations are \(M_L(x,y,z)^T=q_L\), where

\[
M_L=\begin{pmatrix}
-2&-1&1\\
1-3L&-L&1\\
2L&2L-1&2\\
3&2&2
\end{pmatrix},
\qquad
q_L=\begin{pmatrix}2\\L+1\\2L+1\\4\end{pmatrix}.
\tag{17}
\]

The augmented determinant is

\[
\det[M_L\mid q_L]=2(L-1)(2L-3).
\tag{18}
\]

Thus for every integer \(L\ge2\) there is no real solution. At \(L=1\), the unique solution is \((-4/3,7/3,5/3)\), which is not integral. The earlier positive-height collar therefore has no coherent integral affine extension through these first four tetrahedra while its coordinates are kept fixed, even up to an integral affine change of coordinates. The changed collar (4) demonstrates why this is a restriction on a marked model, not a universal obstruction.

## Discarded candidate

An earlier search output used transverse rays

\[
((1,0),(0,1),(-1,2),(-1,1),(-1,0),(-1,-1))
\]

with ring heights \((0,0,0,L,2L,3L)\), together with

\[
b_2=(-2,3,1),\quad b_{21}=(-1,-1,3L+1),\quad
a_2=(2,0,-1),\quad a_6=(-1,0,2L-1).
\tag{19}
\]

Its middle collar tetrahedra have determinant list \((1,1,1,0,0,1)\). In particular, the tetrahedra at ring edges 3 and 4 lie in the plane \(x=-1\). The linear search had incorrectly accepted an inconsistent right-hand side when repeated ring normals reduced the coefficient rank. Although its separately appended strip tetrahedra had unit determinants, it did not extend a valid collar. That candidate and its claimed collar extension are withdrawn. It is not used in (3)–(15).

## Scope

The positive-height collar of [flag-collar-height.md](flag-collar-height.md) remains an actual normal toric local deformation. The different collar and farther strip (3)–(11) give complete integral affine data through seventy-two more tetrahedra for every length. Positive compatible smoothing orders on this changed region have not been constructed. Its final prescribed seam fails exactly by (12)–(15), and the rest of the fixed complement remains unmodeled.

None of these statements bounds the length, proves a charge growing with length, or constructs a projective Calabi–Yau smoothing. The retained progress separates the solved first-collar positivity problem from the unresolved farther attachment problem.
