# A straight core forces straight preparation

Date: 2026-10-12. Status: a symbolic strengthening of the first-collar obstruction. For \(L\ge2\), every coherent integral unit-tetrahedron first collar with a straight core and complete interior edge fans has both preparatory midpoint relations. The two-band exclusion of [flag-attachment-flux.md](flag-attachment-flux.md) therefore applies without a separate straight-preparation hypothesis. Bent cores remain outside this conclusion.

## Statement

Use the first collar \(U_L\) and the labels

\[
(r_0,\ldots,r_5)=(a_1,w_{31},b_1,a_7,w_{32},b_{22}),
\qquad p_0=b_0,\quad p_L=a_0.
\tag{1}
\]

Its outer vertices are denoted

\[
A=b_2,\qquad A'=b_{21},\qquad B=a_2,\qquad B'=a_6.
\]

The three outer tetrahedra at ring edge \(i\) use the path \(p_L,A_i,B_i,p_0\), where

\[
\begin{array}{c|cccccc}
i&0&1&2&3&4&5\\ \hline
A_i&A&A&A&A'&A'&A'\\
B_i&B&B&B'&B'&B'&B
\end{array}
\tag{2}
\]

Suppose \(L\ge2\), the collar has one integral affine development, all its coherently ordered tetrahedra have determinant one, and every interior edge has a complete quotient fan of winding one. If the core path is straight in its path order, then

\[
r_0+r_2=2r_1,
\qquad
r_3+r_5=2r_4.
\tag{3}
\]

Thus the two preparatory paths are straight, with equal primitive subsegments. The proof allows their positions, every outer vertex, and the transverse fan to vary.

## Binary quotient parameter

Straightness and the unit-volume equations make every core step the same primitive lattice vector. After an integral affine change of coordinates, write

\[
p_j=(0,0,j),\qquad r_i=(v_i,z_i).
\tag{4}
\]

The \(v_i\in\mathbf Z^2\) form a smooth complete fan with

\[
\det(v_i,v_{i+1})=1.
\]

For each \(i\), let \(\ell_i\) and \(h_i\) be the integral linear forms determined by

\[
\ell_i(v_i)=\ell_i(v_{i+1})=1,
\qquad
h_i(v_i)=z_i,\quad h_i(v_{i+1})=z_{i+1}.
\tag{5}
\]

The affine quotient by the ring edge is

\[
(x,z)\longmapsto(1-\ell_i(x),\ z-h_i(x)),
\tag{6}
\]

and sends the core to \((1,j)\). The three outer determinant equations imply that the outer quotient points are

\[
A_i=(-s_i,1-Ls_i),\qquad
B_i=(s_i-1,-1),
\qquad s_i\in\{0,1\}.
\tag{7}
\]

Indeed, writing their first coordinates as \(a,c\) gives

\[
(La+1)(Lc+1)=1-L.
\]

For \(L\ge2\), the two factors have opposite signs and are congruent to one modulo \(L\). Their absolute product is \(L-1\), forcing \((a,c)=(0,-1)\) or \((-1,0)\). Equation (7) fixes the convention used below.

In the original three-dimensional coordinates, (7) says

\[
\begin{aligned}
\ell_i((A_i)_{xy})&=1+s_i,
&z_{A_i}-h_i((A_i)_{xy})&=1-Ls_i,\\
\ell_i((B_i)_{xy})&=2-s_i,
&z_{B_i}-h_i((B_i)_{xy})&=-1.
\end{aligned}
\tag{8}
\]

First,

\[
s_0=s_1=:\alpha,
\qquad s_3=s_4=:\beta.
\tag{9}
\]

To prove the first equality, if \(\ell_0=\ell_1\), evaluate either at \(A_{xy}\) in (8). Otherwise \(\ell_0,\ell_1\) are linearly independent: proportional forms taking value one at \(v_1\) would be equal. Both forms take value three at \(A_{xy}+B_{xy}\), so

\[
A_{xy}+B_{xy}=3v_1.
\]

Adding the two height equations in (8) then gives

\[
z_A+z_B=3z_1-Ls_i\qquad(i=0,1).
\]

Since \(L\ne0\), the two values of \(s_i\) agree. The proof for edges three and four is identical. This includes the parallel-normal cases rather than assuming independence.

## Projected midpoint

The first projected midpoint relation fails precisely when \(\ell_0\ne\ell_1\). In that case, (8)–(9) give

\[
A_{xy}=(1+\alpha)v_1,
\qquad B_{xy}=(2-\alpha)v_1.
\tag{10}
\]

Similarly, if the second projected midpoint relation fails, then

\[
A'_{xy}=(1+\beta)v_4,
\qquad B'_{xy}=(2-\beta)v_4.
\tag{11}
\]

Suppose both fail. Write \(s_2=\gamma\) and \(s_5=\delta\). At edge two, (8), (10) and (11) require

\[
\ell_2(v_1)=\frac{1+\gamma}{1+\alpha},
\qquad
\ell_2(v_4)=\frac{2-\gamma}{2-\beta}.
\tag{12}
\]

If \(\alpha=1,\beta=0\), integrality forces both \(\gamma=1\) and \(\gamma=0\), a contradiction. At edge five, the corresponding equations are

\[
\ell_5(v_4)=\frac{1+\delta}{1+\beta},
\qquad
\ell_5(v_1)=\frac{2-\delta}{2-\alpha}.
\tag{13}
\]

These exclude \(\alpha=0,\beta=1\). Hence \(\alpha=\beta\), and (12)–(13) force \(\gamma=\delta=\alpha\). In particular,

\[
\ell_2(v_1)=\ell_2(v_4)=\ell_5(v_1)=\ell_5(v_4)=1.
\tag{14}
\]

If \(v_1,v_4\) are linearly independent, (14) gives \(\ell_2=\ell_5\), and that form takes value one on all six rays. They cannot then form a complete fan. If \(v_1,v_4\) are dependent, their primitiveness and distinctness in a complete fan give \(v_4=-v_1\), also contradicting (14). Thus at least one projected midpoint relation holds.

Suppose now that only the first one fails. Normalize

\[
v_0=(1,0),\qquad v_1=(0,1),\qquad v_2=(-1,t),
\qquad t\in\mathbf Z,
\tag{15}
\]

and use the second midpoint relation

\[
v_3+v_5=2v_4.
\tag{16}
\]

If \(\alpha=0\), equation (13) involving \(B\) alone forces \(\delta=0\) and \(\ell_5(v_1)=1\). Since \(\ell_5(v_0)=1\), the lines for edges five and zero agree. Their unit determinants give \(v_5=(2,-1)\). Write \(v_4=(x,y)\). The equations \(\det(v_4,v_5)=1\) and (16) give

\[
x=-1-2y,
\qquad v_3=(-4-4y,2y+1).
\]

The remaining determinant \(\det(v_2,v_3)=1\) becomes

\[
(2t-1)(y+1)=0.
\]

Thus \(y=-1\) and \(v_3=(0,-1)\). The edge-two form consequently satisfies \(\ell_2(v_1)=-1\), contradicting its required value \(1+\gamma>0\).

If \(\alpha=1\), equation (12) involving \(A\) alone forces \(\gamma=1\) and \(\ell_2(v_1)=1\). Hence edges one and two lie on the same line, and

\[
v_3=2v_2-v_1=(-2,2t-1).
\]

Write \(v_5=(k,-1)\), using \(\det(v_5,v_0)=1\). By (16),

\[
v_4=((k-2)/2,t-1).
\]

The condition \(\det(v_4,v_5)=1\) gives \(k(1-2t)=0\), hence \(k=0\). Now \(\ell_5(v_1)=-1\), contradicting the required value \(2-\delta>0\).

Both possibilities are impossible. Rotating the ring labels by three gives the same conclusion when only the second midpoint fails. Therefore

\[
v_0+v_2=2v_1,
\qquad
v_3+v_5=2v_4.
\tag{17}
\]

## Lifted midpoint

The two-dimensional classification in [flag-attachment-flux.md](flag-attachment-flux.md#change-of-transverse-fan) uses only (17), not any relation among the \(z_i\). It gives four transverse fans, all equivalent under the collar relabelings described there. We may therefore use the representative

\[
(v_0,\ldots,v_5)
=((1,0),(0,1),(-1,2),(0,-1),(1,-1),(2,-1)).
\tag{18}
\]

Its supporting forms are

\[
\ell_0=\ell_1=\ell_5=(1,1),\qquad
\ell_2=(-3,-1),\qquad
\ell_3=\ell_4=(0,-1).
\tag{19}
\]

All six binary choices agree. Indeed, the repeated form on edges five, zero and one, evaluated at \(B_{xy}\), gives \(s_5=s_0=s_1=\alpha\). Put \(s_2=\gamma\) and \(s_3=s_4=\beta\). Solving the two equations for \(A_{xy}\) gives first coordinate

\[
-1-\frac{\alpha+\gamma}{2}.
\]

Its integrality forces \(\alpha=\gamma\). The two equations for \(B'_{xy}\) give first coordinate \((\gamma-\beta)/3\), whose integrality forces \(\gamma=\beta\). Write the common choice as \(s\), and put \(a=1+s\ne0\). Equation (8) now gives

\[
A_{xy}=a v_2,
\qquad A'_{xy}=a v_5.
\tag{20}
\]

The height equations for \(A\) on edges zero and one have the same right side. Thus

\[
h_0(v_2)=h_1(v_2).
\]

By (17), these values are \(2z_1-z_0\) and \(z_2\), respectively. Likewise the equations for \(A'\) on edges three and four give

\[
h_3(v_5)=h_4(v_5),
\]

whose values are \(2z_4-z_3\) and \(z_5\). Consequently

\[
z_0+z_2=2z_1,
\qquad z_3+z_5=2z_4.
\tag{21}
\]

Together with (17), this proves the full three-dimensional relations (3).

## Attachment consequence

The two-band theorem in [flag-attachment-flux.md](flag-attachment-flux.md) now applies to every first collar satisfying the hypotheses above. No such straight-core collar can extend through both

\[
A_{\rm near}*B_{\rm far}
\quad\text{and}\quad
A_{\rm far}*B_{\rm near}
\tag{22}
\]

by coherent integral unit tetrahedra. This allows all intermediate exterior vertices and all initial collar coordinates to vary. It is not merely the endpoint failure of a prescribed arithmetic progression.

In a smoothing to which the intrinsic zero-charge affine construction applies on the collar and these attachment regions, a straight core therefore requires charge in an exterior attachment. The result does not bound that charge in terms of \(L\).

The arbitrary-bend collar of [flag-bent-collar.md](flag-bent-collar.md) remains outside the straight-core hypothesis when its bend is nonzero. Neither that family nor a general core with up to three bends is excluded here. A successful zero-charge band repair must change the core geometry as well as any relevant outer coordinates; changing preparatory coordinates alone cannot repair a straight core.

## Endpoint content

There is also a necessary condition for the full band \(C_8*B_{\rm far}\) which does not assume a straight core or a straight far path. Suppose all its 152 tetrahedra have one coherent integral unit development. Put

\[
A_C=\sum_{i=0}^7 a_i\times a_{i+1},
\qquad a_8=a_0.
\]

Summing the eight unit equations for each step of \(B_{\rm far}\), then its nineteen steps, gives the area identity from [flag-exterior-bend.md](flag-exterior-bend.md):

\[
A_C\cdot(b_{21}-b_2)=8\cdot19=152.
\tag{23}
\]

Since \(A_C\) is integral, the positive greatest common divisor of the coordinates of \(b_{21}-b_2\) must divide 152. This lattice content is invariant under a common integral affine coordinate change.

The retained arbitrary-\(w\) collar in [flag-bent-collar.md](flag-bent-collar.md) has

\[
b_{21}-b_2=(3,-3,0).
\]

Its content is three, which does not divide 152. Thus that marked collar cannot extend through the full \(C_8*B_{\rm far}\), regardless of bends in the far path or the positions of the three unknown \(A_{\rm far}\) vertices. This excludes no collar with changed endpoint data and gives no bound on the charge of a non-affine attachment.
