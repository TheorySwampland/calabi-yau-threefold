# A planar exterior attachment obstruction

Date: 2026-10-12. Status: an exact exclusion of the standard planar eight-ray exterior, allowing an arbitrary bent first-collar core. A second calculation excludes one outer-collar branch for every planar eight-ray fan. Neither result excludes all bent exterior models or bounds the charge of an attachment.

## Planar square exterior

Place the eight original vertices in the plane \(z=0\), in the order

\[
(a_0,\ldots,a_7)=
((1,0,0),(1,1,0),(0,1,0),(-1,1,0),
(-1,0,0),(-1,-1,0),(0,-1,0),(1,-1,0)).
\tag{1}
\]

Let the exterior path have \(N\ge3\) unit steps,

\[
b_j=(0,0,j-2-D),\qquad 2\le j\le N+2,
\qquad D\in\mathbf Z.
\tag{2}
\]

Every tetrahedron of \(C_8*(b_2,\ldots,b_{N+2})\) has coherent determinant one. The transverse ring is a complete smooth fan. The actual flag exterior has \(N=19\) and \(b_{N+2}=b_{21}\).

Nevertheless, this exterior cannot be attached to even the eighteen outer tetrahedra of the first collar. This assertion permits arbitrary integral positions of \(b_1,b_{22},w_{31},w_{32},b_0\), and arbitrary positions and bends of the interior core vertices. No condition on the length of that core is needed.

Write

\[
(r_0,\ldots,r_5)=(a_1,w_{31},b_1,a_7,w_{32},b_{22}),
\]

and use the outer vertices

\[
A(i)=\begin{cases}b_2&i=0,1,2,\\b_{N+2}&i=3,4,5,\end{cases}
\qquad
B(i)=\begin{cases}a_2&i=5,0,1,\\a_6&i=2,3,4.\end{cases}
\tag{3}
\]

For each ring edge the three outer tetrahedra are ordered as

\[
(r_i,r_{i+1},a_0,A(i)),\quad
(r_i,r_{i+1},A(i),B(i)),\quad
(r_i,r_{i+1},B(i),b_0).
\tag{4}
\]

All their determinants must be one. This order agrees with the exterior orientation across the attachment triangles.

## Top and middle equation

Put \(w_{31}=(x,y,z)\) and \(b_1=(u,v,w)\). The four equations from the first and third edges of this half of the ring give

\[
x=y,\qquad z=Dy-D-1,\qquad
u=-v,\qquad w=-Dv-D-1.
\tag{5}
\]

The remaining two equations are

\[
y-v-1=0,\qquad 2Dvy+v+y-1=0.
\tag{6}
\]

Thus either

\[
\begin{aligned}
w_{31}&=(1,1,-1),&b_1&=(0,0,-D-1),
\end{aligned}
\tag{7}
\]

or, when \(D\ne0\),

\[
w_{31}=(-1/D,-1/D,-D-2),\qquad
b_1=(1+1/D,-1-1/D,0).
\tag{8}
\]

Integrality restricts (8) to \(D=\pm1\). At \(D=-1\) it coincides with (7), so the only genuinely additional integral branch occurs at \(D=1\).

The opposite half gives the ordinary branch

\[
w_{32}=(1,-1,1),\qquad b_{22}=(0,0,N+1-D),
\tag{9}
\]

or, setting \(v'=(D-N-1)/(D-N)\),

\[
\begin{aligned}
y'&=v'-1,\\
w_{32}&=(-y',y',(N-D)y'+N+1-D),\\
b_{22}&=(v',v',0).
\end{aligned}
\tag{10}
\]

The additional integral branch is possible only for \(D-N=\pm1\). It coincides with (9) at \(D=N+1\), leaving only \(D=N-1\). Since \(N\ge3\), the two additional branches cannot occur together.

## Lower contradiction

Write \(b_0=(X,Y,Z)\). If both ordinary branches occur, the lower equations for ring edges zero and three are

\[
Y=2,\qquad Y=-2,
\tag{11}
\]

a contradiction.

At \(D=1\), the additional lower-half branch has

\[
w_{31}=(-1,-1,-3),\qquad b_1=(2,-2,0),
\]

while the upper half remains ordinary. The lower equations for ring edges zero, two and three are respectively

\[
3Y-2Z-4=0,\qquad Z=1,\qquad Y=-2.
\tag{12}
\]

The first left-hand side is then \(-12\), so this branch also fails.

At \(D=N-1\), the additional upper-half branch has

\[
w_{32}=(-1,1,3),\qquad b_{22}=(2,2,0),
\]

while the lower half remains ordinary. Ring edges zero, three and five require

\[
Y=2,\qquad -3Y+2Z-4=0,\qquad Z=-1,
\tag{13}
\]

again giving \(-12=0\). These cases exhaust the integral solutions of the top and middle equations, proving the assertion.

## Ordinary branch for a general planar fan

There is a useful part of the obstruction which does not depend on the square fan. Normalize an arbitrary smooth planar fan near \(a_0\) as

\[
\begin{aligned}
a_0&=(1,0,0),&a_1&=(0,1,0),&a_2&=(-1,A,0),\\
a_7&=(K,-1,0),&a_6&=(BK-1,-B,0),
\end{aligned}
\tag{14}
\]

where \(A,B,K\) are integers. Suppose the exterior endpoints are \(p e_z,q e_z\), with \(p\ne q\). The top and middle equations always admit the particular branch

\[
(r_0,\ldots,r_5)=
(a_1,a_1-e_z,(p-1)e_z,a_7,a_7+e_z,(q+1)e_z).
\tag{15}
\]

This branch can never satisfy all six lower unit equations.

Indeed, for \(b_0=(X,Y,Z)\), set

\[
U=(A-1)X+Y,\qquad
V=(B-1)X+\bigl(K(B-1)-1\bigr)Y.
\]

The equations for ring edges zero and three give \(U=V=2\). Those for edges two and five are

\[
-(p-1)V-Z+p-2=0,\qquad
(q+1)U+Z-q-2=0.
\tag{16}
\]

Substitution gives \(Z=-p=-q\), contrary to the distinct endpoints. This conclusion allows all choices of the remaining planar fan rays.

## Scope

These are obstructions to specified common integral affine developments, already at the eighteen outer collar tetrahedra. They require neither a straight collar core nor positive-height assumptions. In particular, bending the core cannot repair the square exterior (1)–(2).

The general planar-fan statement excludes only (15). Other outer branches, including degenerate wall coefficients and endpoints in the ring plane, remain possible. A fixed exterior chart can also be joined to a variable collar through charged strata without a common development. No bound on that charge, no obstruction covering all exterior bend branches, and no global Calabi–Yau smoothing follows here.

## Calculation record

The symbolic determinant systems (5)–(6) and their opposite counterparts were expanded with exact SymPy arithmetic. The only two additional integral cases were then substituted into the six lower equations. The proof above contains all equations needed for the exclusion; no unbounded lattice search was used. The general branch identity (16) was obtained from the same determinant formula.
