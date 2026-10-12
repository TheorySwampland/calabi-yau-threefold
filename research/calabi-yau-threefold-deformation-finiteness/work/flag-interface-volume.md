# A boundary volume identity and its limitation

Date: 2026-10-12. Status: exact boundary calculation and explicit embedded integral boundary families. These are **not** asserted to be unit-tetrahedron models of the prescribed collar and exterior. The stronger family below has primitive interface triangles, the required volumes and interior lattice-point counts, and only eight hinge-determinant mismatches for arbitrarily large collar length. Thus an obstruction must use further chart data, rather than these boundary conditions alone.

## Interface

Write the two ordered paths on the sixteen-triangle interface as

\[
X=(x_0,x_1,x_2,x_3,x_4),\qquad
Y=(y_0,y_1,y_2,y_3,y_4).
\]

Its triangles are \(x_ix_{i+1}y_\epsilon\) and \(x_\epsilon y_jy_{j+1}\), where \(0\le i,j<4\) and \(\epsilon\in\{0,4\}\). Thus it has ten vertices and twenty-four edges. In the flag family these paths are \(A_{\rm near}\) and \(B_{\rm near}\) from [flag-positive-exterior.md](flag-positive-exterior.md#exterior).

For four affine lattice points put

\[
[a,b,c,d]=\det(b-a,c-a,d-a).
\tag{1}
\]

At an interface edge \(e=uv\), whose two triangles have third vertices \(c,d\), the marked primitive-ray invariant is

\[
\kappa(e)=|[u,v,c,d]|.
\tag{2}
\]

As explained in [flag-positive-exterior.md](flag-positive-exterior.md#marked-interface-invariant), a mismatch of these invariants forces positive generic line charge when the two marked toric sector structures are retained. Equality is only a necessary condition for zero-charge gluing.

## Volume

Define the signed determinants

\[
D_i=[x_i,x_{i+1},y_0,y_4],\quad
E_j=[x_0,x_4,y_j,y_{j+1}],\quad
K=[x_0,x_4,y_0,y_4].
\tag{3}
\]

The signed normalized volume enclosed by the oriented interface is

\[
V=\sum_{i=0}^3D_i+\sum_{j=0}^3E_j-K.
\tag{4}
\]

This is a boundary identity, not an assumption that the sixteen join tetrahedra give a geometric triangulation. Indeed their formal oriented sum has the prescribed boundary, and

\[
\sum_{i,j=0}^3[x_i,x_{i+1},y_j,y_{j+1}]
=\sum_iD_i+\sum_jE_j-K.
\tag{5}
\]

To verify (5), expand

\[
[a,b,c,d]=\det(b,c,d)-\det(a,c,d)
+\det(a,b,d)-\det(a,b,c)
\]

and telescope first in \(i\), then in \(j\). Any other oriented filling has the same signed volume because the difference is an affine three-cycle in \(\mathbb R^3\).

Consequently an embedded unimodular collar \(U_L\) and exterior \(C\), oriented with their common interface, satisfy

\[
V_U=6L+18,\qquad V_C=-168.
\tag{6}
\]

The sign is reversed if the interface orientation is reversed. Formula (4) uses signed determinants; taking absolute values separately would destroy the identity.

## Family

Let \(M\ge1\), put \(N=M+1\), and prescribe

\[
\begin{aligned}
x_0&=(0,0,0),&x_1&=(1,0,0),\\
x_2&=(2M+2,3M,-M),&x_3&=(3,0,0),\\
x_4&=(4,0,0),&y_j&=(0,j,1),\quad 0\le j\le4.
\end{aligned}
\tag{7}
\]

Only \(x_2\) varies. The sixteen tetrahedra \(x_ix_{i+1}y_jy_{j+1}\) have signed volumes

\[
-1,-N,-N,-1
\tag{8}
\]

according to \(i\), independently of \(j\). They form an embedded three-ball. One direct verification projects along the common line of the \(y_j\)'s to the \((x,z-1)\)-plane: the five projected \(x_i\)'s lie on the five distinct ordered rays through

\[
(0,-1),(1,-1),(2,-1),(3,-1),(4,-1),
\]

with the middle ray scaled by \(N>0\). The four sector interiors are disjoint. Within a sector the four successive subsegments of the \(y\)-line partition its tetrahedron. This also verifies all face identifications of the abstract join of the two paths.

Let \(R_M\) denote this closed ball. Its normalized volume is

\[
\operatorname{Vol}_{\mathbb Z}(R_M)=16+8M.
\tag{9}
\]

All sixteen boundary triangles are unimodular in their own affine-plane lattices precisely when

\[
\gcd(N,3)=\gcd(N,7)=1.
\tag{10}
\]

For the eight triangles \(x_\epsilon y_jy_{j+1}\) and the four triangles on the outer \(x\)-edges, the cross product of two edges is automatically primitive. On each of the two middle \(x\)-edges, the cross-product content is \(\gcd(N,3)\) at \(y_0\), and \(\gcd(N,7)\) at \(y_4\). This proves (10). In particular the boundary then has exactly its ten displayed lattice points, and all boundary edges and both transverse rays at each edge are primitive.

The complete list of absolute hinge determinants is:

| Interface edge | Number | \(\kappa\) |
| --- | ---: | --- |
| \(x_ix_{i+1}\), \(i=0,1,2,3\) | 4 | \(4,4N,4N,4\) |
| \(y_jy_{j+1}\) | 4 | \(4\) |
| \(x_i y_0\), \(i=1,2,3\) | 3 | \(3M,6M,3M\) |
| \(x_i y_4\), \(i=1,2,3\) | 3 | \(7M,14M,7M\) |
| \(x_\epsilon y_j\), \(\epsilon=0,4\), \(j=1,2,3\) | 6 | \(0\) |
| \(x_\epsilon y_\eta\), \(\epsilon,\eta=0,4\) | 4 | \(1\) |

Thus any two distinct parameters have exactly eight mismatches; the other sixteen invariants agree. More generally, moving only an interior path vertex such as \(x_2\) affects at most these eight hinges, regardless of the coordinates.

To impose the two required volume magnitudes, take

\[
M_U=1+21k,\qquad L=1+28k,\qquad M_C=19,
\quad k\ge1.
\tag{11}
\]

Then (10) holds for both parameter values, and

\[
16+8M_U=6L+18,\qquad16+8M_C=168.
\]

Orient or reflect the two configurations to obtain the opposite signs in (6). Absolute hinge determinants are unaffected. Hence the full primitive interface data, correct signed boundary volumes, and embedded integral boundary spheres are compatible with only eight mismatches for arbitrarily large \(L\).

This is **not** a counterexample to an obstruction for genuine unit-tetrahedron charts: (8) contains tetrahedra of volume \(N\), and no replacement with the required chart combinatorics has been asserted.

## Lattice point

In fact the family fails a necessary interior condition by an exact count. Under (10),

\[
\#(\operatorname{int}R_M\cap\mathbb Z^3)=2M,
\qquad
\#(R_M\cap\mathbb Z^3)=2M+10.
\tag{12}
\]

Here is a direct slice proof. Away from heights \(z=0,1\), all points lie in the two middle large tetrahedra \(x_1x_2y_0y_4\) and \(x_2x_3y_0y_4\). At height \(z=1-h\), with \(1\le h\le M\), the only possible integral \(x\)-coordinate other than the four boundary vertices at height zero is \(x=2h\). Indeed the left and right sector slices respectively have \(x\)-ranges

\[
\left[2h-1+\frac{h-1}{M},2h\right],
\qquad
\left[2h,2h+1-\frac{h-1}{M}\right].
\]

For \(h>1\) their only integral value is \(2h\). For \(h=1\), the extra values \(1,3\) are the boundary vertices \(x_1,x_3\); the two outer tetrahedra add only \(x_0,x_4\). On \(x=2h\), the point lies in the common triangle \(x_2y_0y_4\), and its \(y\)-coordinate lies in

\[
3h-\frac{3h}{N}\ \le y\le\ 3h+4-\frac{7h}{N}.
\tag{13}
\]

The two endpoints are nonintegral by (10). The number of integers in this interval is

\[
4+\left\lfloor\frac{3h}{N}\right\rfloor
-\left\lfloor\frac{7h}{N}\right\rfloor.
\tag{14}
\]

Using \(\sum_{h=1}^{N-1}\lfloor ah/N\rfloor=(a-1)(N-1)/2\) when \(\gcd(a,N)=1\), summing (14) gives \(4M+M-3M=2M\). All these points are interior because the boundary triangles have no extra lattice points. The remaining ten points are the displayed boundary vertices, including the apex at height \(-M\) and five points at height one. This proves (12).

For a ball embedded as a union of unimodular tetrahedra, every lattice point in the closed region is a triangulation vertex: a unimodular tetrahedron has no other lattice points. Thus the required interior counts are fixed by the combinatorics,

\[
I(U_L)=L+1,\qquad I(C)=21.
\tag{15}
\]

The first collar has \(L+11\) vertices and the exterior has \(8+23=31\), with the same ten boundary vertices. In contrast (11) gives

\[
I(R_{M_U})=2+42k\ne2+28k=L+1,
\qquad I(R_{19})=38\ne21.
\tag{16}
\]

The exterior discrepancy alone rules out filling its prescribed boundary by the actual 31-vertex unit-tetrahedron exterior. This is a failure of the specified combinatorics, not a claim that the region admits no unimodular refinement at all.

## Sharpening

The first example makes the lattice-point condition visible, but that condition alone does not repair the interface argument. Retain all the fixed points in (7), and allow

\[
x_2=(X,Y,-M),\qquad M+1<X<3M+3.
\tag{17}
\]

Writing \(N=M+1\), \(p=X-N\), \(q=3N-X\), the four rows of tetrahedron volumes become \(1,p,q,1\) in absolute value. All are positive, the same ordered-ray proof gives an embedded ball, and \(p+q=2N\) keeps its volume equal to \(16+8M\). Only the same eight hinge determinants vary. Their values are

\[
4p,4q;\qquad Y,2Y,Y;\qquad Y+4M,2Y+8M,Y+4M
\tag{18}
\]

when \(Y>0\). The other sixteen entries in the previous table remain unchanged.

For the collar boundary choose

\[
M=12k+7,\quad X=2M-1,\quad Y=4,
\quad L=16k+9,\qquad k\ge0.
\tag{19}
\]

Its volume is \(6L+18\). The contents of the four potentially nonprimitive boundary triangles divide respectively \(\gcd(M-2,4)\), \(\gcd(M-2,12)\), \(\gcd(M+4,4)\), and \(\gcd(M+4,12)\); all are one under (19). Hence the boundary again has precisely ten lattice points.

Its interior count is

\[
I=16k+10=L+1.
\tag{20}
\]

For completeness, here is a finite floor calculation proving (20) for every \(k\). All interior integral points have \(y\in\{1,2,3\}\). Put \(z=1-h\) and \(x=2h-s\). In the left middle tetrahedron, the barycentric coefficient of \(x_2\) is \((h-s)/(N-3)\); in the right one it is \((h+s)/(N+3)\). Nonnegative barycentric coordinates give the respective intervals

\[
\begin{aligned}
\frac{4Ns-(4-y)(N-3)}{12}
&\le h\le
\min\!\left(\frac{Ns}{3},\ s+\frac{y(N-3)}4,\ M\right),
\\
\frac{Ns}{3}
&\le h\le
\min\!\left(\frac{4Ns+(4-y)(N+3)}{12},\ -s+\frac{y(N+3)}4,\ M\right).
\end{aligned}
\tag{21}
\]

Also \(1\le h\le M\). Only \(s=1,2\) can occur on the left, and only \(s=0,1,2\) on the right; the other integer values make these intervals empty. Since \(N=12k+8\) is coprime to three, the common-face bound \(h=Ns/3\) introduces no duplicate interior lattice point. Taking integer endpoints in (21) gives:

| Sector and \(s\) | \(y=1\) | \(y=2\) | \(y=3\) |
| --- | ---: | ---: | ---: |
| Left, \(s=1\) | \(2k+1\) | \(2k+1\) | \(k\) |
| Left, \(s=2\) | \(0\) | \(0\) | \(k+1\) |
| Right, \(s=0\) | \(3k+2\) | \(2k+1\) | \(k\) |
| Right, \(s=1\) | \(0\) | \(2k+2\) | \(k+1\) |
| Right, \(s=2\) | \(0\) | \(0\) | \(k+1\) |

The column totals sum to \(16k+10\), proving (20). The two outer tetrahedra have volume one and supply no additional lattice points.

For the fixed exterior boundary take instead

\[
M=19,\qquad X=26,\qquad Y=1.
\tag{22}
\]

Here \(p=6,q=34\), so the volume is \(168\). The four relevant cross products have coordinates, up to signs,

\[
(1,-6,1),\quad(77,-6,101),\quad
(1,34,3),\quad(77,34,95),
\]

and are primitive. Its twenty-one interior lattice points can be listed by their \(y\)-coordinate; each entry below is the pair \((x,z)\):

| \(y\) | Interior pair \((x,z)\) |
| --- | --- |
| \(1\) | \((2,0),(3,-1),(4,-2),(5,-2),(6,-3),(7,-4),(8,-5),(9,-6),(11,-7),(12,-8),(13,-9),(16,-11),(17,-12),(21,-15)\) |
| \(2\) | \((2,0),(3,-1),(4,-2),(7,-4),(8,-5),(13,-9)\) |
| \(3\) | \((4,-2)\) |

This list follows by intersecting the two middle tetrahedra with the three integral \(y\)-planes and using their barycentric inequalities; equivalently, test the four signed barycentric determinants in each tetrahedron. All coordinates lie in the finite box \(0\le x\le26\), \(0\le y\le4\), \(-19\le z\le1\), so these same inequalities give a direct exact enumeration. There are no extra boundary lattice points.

The two families (19) and (22) therefore satisfy the correct volume and lattice-point counts on **both** sides. Their eight variable hinge values are

\[
\begin{array}{c|c|c}
&\text{collar boundary}&\text{exterior boundary}\\ \hline
\text{middle path edge}&48k+20,\ 48k+44&24,\ 136\\
\text{cross edge at }y_0&4,\ 8,\ 4&1,\ 2,\ 1\\
\text{cross edge at }y_4&48k+32,\ 96k+64,\ 48k+32&77,\ 154,\ 77
\end{array}
\tag{23}
\]

Every listed comparison is a mismatch for every integer \(k\ge0\), and the other sixteen hinges agree. Reflection supplies the opposite signed volume if required.

These are embedded integral regions with exactly the necessary numbers of lattice vertices and unit-volume tetrahedra in any hypothetical unimodular refinement. No refinement with the prescribed collar or exterior incidence, and no strictly convex lifting for such a refinement, has been established. Equality of the other sixteen scalar determinants also does not establish equality of their complete marked transverse sector data.

## Consequence

The volume identity (4) is a universal necessary condition on the interface. However, primitivity, the full twenty-four scalar hinge determinants, boundary embeddedness, the required volumes and even the exact lattice-point counts (15) do not by themselves force more than twelve mismatches. A universal obstruction along this route must use additional interior chart conditions, the actual tetrahedron incidence, or compatibility stronger than the scalar invariant (2). The existence of a pair of positive unit-tetrahedron charts within the twelve-charge budget remains open.
