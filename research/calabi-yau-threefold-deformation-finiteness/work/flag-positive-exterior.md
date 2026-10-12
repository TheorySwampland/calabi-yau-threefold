# A positive model of the full fixed exterior

Date: 2026-10-12. Status: explicit regular unimodular model of the 168-tetrahedron exterior; a marked-model attachment obstruction. No obstruction to all models of the flag sphere is claimed.

## Result

**Proposition.** The fixed 168-tetrahedron exterior has an explicit strict integral lifting and hence an actual normal algebraic toric local smoothing, with primitive component polarization and strictly positive smoothing orders. For every \(L\ge2\) and \(w\in\mathbf Z^2\), it cannot be attached to the collar in [flag-bent-collar.md](flag-bent-collar.md) within an algebraic Calabi–Yau smoothing with \(c_2H=12\), **if the attachment preserves the two displayed marked toric sector structures, including their labelled primitive boundary quotient rays and face maps**.

The obstruction is fourteen distinct interface edges with incompatible pairs of primitive transverse boundary rays. Each mismatch forces a positive generic line charge; fourteen charges exceed the budget.

The marking condition is substantive. These are data of the actual toric sector germs. They are not determined by the central Stanley–Reisner complex alone. The proposition does not rule out another exterior development, a collar with other affine parameters, or a smoothing that changes these marked sector structures.

## Exterior

Write \(A=C_8\) and \(B=C_{23}\) for the original cycles. The two paths bordering the first collar are

\[
A_{\mathrm{near}}=(a_6,a_7,a_0,a_1,a_2),\qquad
B_{\mathrm{near}}=(b_{21},b_{22},b_0,b_1,b_2).
\tag{1}
\]

Put \(A_{\mathrm{far}}=(a_2,a_3,a_4,a_5,a_6)\) and \(B_{\mathrm{far}}=(b_2,b_3,\ldots,b_{21})\). The exterior is the ball

\[
C=(C_8*B_{\mathrm{far}})\cup(A_{\mathrm{far}}*B_{\mathrm{near}}),
\tag{2}
\]

with \(8\cdot19+4\cdot4=168\) tetrahedra. Its interface with the collar consists of sixteen triangles:

\[
\partial C=(\partial A_{\mathrm{near}}*B_{\mathrm{near}})
\cup(A_{\mathrm{near}}*\partial B_{\mathrm{near}}).
\tag{3}
\]

The preparatory and repeated subdivisions occur on the collar side and do not change this exterior or interface.

The height construction works for a far path of any length \(m\ge1\). Write \(q_j=b_{j+2}\), \(0\le j\le m\), and abbreviate \(A'=b_{22}\), \(B'=b_0\), \(C'=b_1\). The actual exterior has \(m=19\). Use coordinates

\[
\begin{aligned}
(a_0,\ldots,a_7)&=((1,0,0),(0,1,0),(-1,2,0),(-1,1,0),\\
&\hspace{28mm}(-1,0,0),(-1,-1,0),(-1,-2,0),(0,-1,0)),\\
q_j&=(0,0,j),\\
A'&=(-1,0,1),\qquad B'=(-2,0,0),\qquad C'=(-1,0,-1).
\end{aligned}
\tag{4}
\]

The tetrahedra are

\[
\{a_i,a_{i+1},q_j,q_{j+1}\},
\qquad 0\le i<8,\quad 0\le j<m,
\tag{5}
\]

with cyclic \(i\), together with, for \(i=2,3,4,5\),

\[
\{a_i,a_{i+1},q_m,A'\},\quad
\{a_i,a_{i+1},A',B'\},\quad
\{a_i,a_{i+1},B',C'\},\quad
\{a_i,a_{i+1},C',q_0\}.
\tag{6}
\]

Every consecutive pair of planar \(a_i\)-rays has determinant one. For \(i=2,3,4,5\), the quotient by the primitive edge \(\{a_i,a_{i+1}\}\) has integral coordinates \((1+x,z)\). Its cyclic ray list is

\[
(1,0),(1,1),\ldots,(1,m),(0,1),(-1,0),(0,-1).
\tag{7}
\]

All consecutive determinants are one. Thus all tetrahedra are unimodular. Strict lower support below proves that they form an embedded regular subcomplex.

## Height

Put \(P=m(m+1)/2\) and \(\phi(j)=j(j-1)/2\). Define

\[
\begin{aligned}
(H(a_0),\ldots,H(a_7))&=(0,0,1,2,4,7,11,5),\\
H(q_j)&=\phi(j),\\
H(A')&=m+4,\qquad H(B')=P+m+9,\qquad H(C')=5.
\end{aligned}
\tag{8}
\]

For the actual exterior, the last three heights are \(23,218,5\). Set

\[
\begin{aligned}
(\ell_0,\ldots,\ell_7)&=((1,1),(1,1),(-1,0),(-1,0),(-1,0),(-1,0),(1,-1),(1,-1)),\\
(\beta_0,\ldots,\beta_7)&=((0,0),(-1,0),(-3,-1),(-4,-2),(-4,-3),(-3,-4),(-1,-5),(0,-5)).
\end{aligned}
\tag{9}
\]

Write \(s_i(x,y)=\ell_i(x,y)-1\). The supporting plane of a tetrahedron on edge \(\{a_i,a_{i+1}\}\) is

\[
F(x,y,z)=\beta_i(x,y)+a\,s_i(x,y)+bz.
\tag{10}
\]

For \(i=2,3,4,5\), define

\[
\begin{aligned}
(\epsilon_2,\epsilon_3,\epsilon_4,\epsilon_5)&=(1,0,0,1),&
\alpha_i&=m+\epsilon_i,\\
(\gamma_2,\gamma_3,\gamma_4,\gamma_5)&=(P+m+3,P+m+1,P+m+1,P+m+3),\\
(\delta_2,\delta_3,\delta_4,\delta_5)&=(2,1,1,2).
\end{aligned}
\tag{11}
\]

The coefficients in (10) are:

| Remaining pair | \(a\) | \(b\) |
| --- | --- | --- |
| \(q_j,q_{j+1}\) | \(j(j+1)/2\) | \(j\) |
| \(q_m,A'\) | \(P+m\epsilon_i\) | \(\alpha_i\) |
| \(A',B'\) | \(\gamma_i\) | \(\alpha_i\) |
| \(B',C'\) | \(\gamma_i\) | \(-\delta_i\) |
| \(C',q_0\) | \(0\) | \(-\delta_i\) |

In each case \(F=H\) on the tetrahedron and

\[
H(v)-F(v)\ge1
\tag{12}
\]

at every other vertex of the entire exterior. The following calculation proves all these inequalities for every \(m\ge1\).

The fixed ring data satisfy

\[
\ell_i(a_k)\le1,\qquad
H(a_k)-\beta_i(a_k)\ge1\quad(k\notin\{i,i+1\}).
\tag{13}
\]

Since every listed \(a\ge0\), all off-edge ring vertices have positive residual. For a tube tetrahedron and an axis vertex, the residual is

\[
\phi(k)+\frac{j(j+1)}2-jk
=\frac{(k-j)(k-j-1)}2,
\tag{14}
\]

which is at least one away from its two axis vertices. For the four outer types, the axis residual is respectively

\[
\begin{array}{c|c}
q_m,A'&\dfrac{(m-k)(m-k+2\epsilon_i+1)}2\\[2mm]
A',B'&\dfrac{(m-k)(m-k+2\epsilon_i+1)}2+\gamma_i-P-m\epsilon_i\\[2mm]
B',C'&\phi(k)+\gamma_i+\delta_i k\\[1mm]
C',q_0&\phi(k)+\delta_i k.
\end{array}
\tag{15}
\]

The first vanishes only at \(q_m\), and the last only at \(q_0\). The second has additional positive constant \(3,m+1,m+1,3\), respectively. The third is strictly positive.

For \(i=2,3,4,5\), the outer-vertex residuals of (10) are

\[
H(A')-F(A')=\alpha_i-b,\qquad
H(B')-F(B')=\gamma_i-a,\qquad
H(C')-F(C')=\delta_i+b.
\tag{16}
\]

Substitution proves positivity for every vertex outside its tetrahedron. For the remaining tube edges \(i=0,1,6,7\), one has \(s_i(A')=s_i(C')=-2\), \(s_i(B')=-3\), \(\beta_i(A')=\beta_i(C')\in\{0,1\}\), and \(\beta_i(B')\in\{0,2\}\). Thus

\[
\begin{aligned}
H(A')-F(A')&=m+4-\beta_i(A')+j^2\ge m+3,\\
H(B')-F(B')&=P+m+9-\beta_i(B')+\tfrac32j(j+1)\ge P+m+7,\\
H(C')-F(C')&=5-\beta_i(C')+j^2+2j\ge4.
\end{aligned}
\tag{17}
\]

This proves (12) for all parameters.

## Local family

Every displayed tetrahedron is a simplicial lower facet of one lifted configuration, and these lower facets meet along their common faces. Hence the whole exterior is a regular unimodular subcomplex. Other lower cells can be triangulated after a sufficiently small generic rational perturbation, while preserving all displayed tetrahedra. No unimodularity claim is made for those other cells.

Apply the saturated semigroup construction in [flag-collar-height.md](flag-collar-height.md#toric-consequence). A single unit tetrahedron and the base generator generate the full lattice. Saturation gives a normal toric algebra, which is torsion-free and hence flat over \(\mathbf C[t]\). Integral supporting planes have primitive lower normals with final coordinate one. Thus the displayed vertical components are reduced \(\mathbf P^3\)'s, with primitive polarization \(\mathcal O_{\mathbf P^3}(1)\).

Deleting other vertical components and the appropriate horizontal boundary gives an actual algebraic local family on the exterior interior, with smooth nearby fiber. Every interior double plane has a degree-two rational monomial node coefficient, with no residual divisor off the coordinate boundary; its smoothing order is a positive integral height bend. These simultaneous data come from one normal toric family. This assertion concerns the algebraic family, not a bounded analytic Milnor representative or a claimed equality between their fibers. In a prospective projective CY completion, the retained data in the proposition concern the marked sector germs and their face maps; the whole generic algebraic torus is not embedded. The relevant category distinction is proved in [flag-algebraization.md](flag-algebraization.md).

The attachment test below retains the marked toric sector data up to the exterior and collar boundaries. In particular, it retains the primitive quotient rays associated with the two labelled boundary triangles at each interface edge. Requiring only the same central components, or choosing another toric model for their smoothing, would be weaker and is not covered.

## Marked interface invariant

Let \(e=\{u,v\}\) be an interface edge, with interface triangles \(e*\{c\}\) and \(e*\{d\}\). In either displayed integral affine sector, define

\[
\kappa(e)=\left|\det(v-u,c-u,d-u)\right|.
\tag{18}
\]

The tangent vector \(v-u\) is primitive because the edge belongs to a unit tetrahedron. The transverse lattice is \(N_e=\mathbf Z^3/\mathbf Z(v-u)\). The images of \(c-u,d-u\) are primitive because each boundary triangle belongs to a unit tetrahedron. Thus (18) is the absolute determinant of the two labelled primitive vectors in \(N_e\), independent of integral affine coordinates. It is zero if the vectors are collinear.

Suppose a proposed algebraic gluing **retains both marked sector structures** and has zero generic charge at this coordinate line. By [smoothing-zero-local.md](smoothing-zero-local.md), a general transverse smoothing germ is then a full-boundary toric monomial germ. The generic upgrade and intrinsic characteristic-sheaf construction in [smoothing-log-section.md](smoothing-log-section.md) supply one coherent relative transverse fan at this edge.

Both retained sector intervals must sit in this same transverse lattice. The primitive rays belonging to the **same labelled triangles** \(e*c\) and \(e*d\) must match under one lattice identification, so

\[
\chi_e=0\quad\Longrightarrow\quad\kappa_U(e)=\kappa_C(e).
\tag{19}
\]

This uses the marked divisorial log structure of the actual toric sector germs. Unrelated heights or unrelated central-coordinate charts alone would not justify the comparison. Unequal smoothing orders do not change these primitive ray determinants.

A mismatch consequently forces a nonzero generic edge charge, which is a positive integer by [smoothing-chern.md](smoothing-chern.md#local-nonnegativity).

## Determinant table

Put \(n=L-1\ge1\). The interface coordinates on the bent-collar side are

\[
\begin{array}{c|ccccc}
&a_6&a_7&a_0&a_1&a_2\\ \hline
U&(0,-2,0)&(0,-1,0)&(0,0,n)&(1,0,0)&(1,1,0)
\end{array}
\]

and

\[
\begin{array}{c|ccccc}
&b_{21}&b_{22}&b_0&b_1&b_2\\ \hline
U&(2,-1,1)&(2,-1,0)&(w_x,w_y,-1)&(-1,2,0)&(-1,2,1).
\end{array}
\tag{20}
\]

The exterior uses (4) with \(m=19\). The following fourteen edges suffice. Every entry is independent of the bend \(w\).

| Interface edge \(e\) | Remaining triangle vertices \(c,d\) | \(\kappa_U(e)\) | \(\kappa_C(e)\) |
| --- | --- | ---: | ---: |
| \(a_6a_7\) | \(b_{21},b_2\) | \(3\) | \(19\) |
| \(a_7a_0\) | \(b_{21},b_2\) | \(6n-3\) | \(19\) |
| \(a_0a_1\) | \(b_{21},b_2\) | \(3\) | \(19\) |
| \(a_1a_2\) | \(b_{21},b_2\) | \(3\) | \(19\) |
| \(b_{21}b_{22}\) | \(a_6,a_2\) | \(5\) | \(4\) |
| \(b_{22}b_0\) | \(a_6,a_2\) | \(5\) | \(4\) |
| \(b_0b_1\) | \(a_6,a_2\) | \(7\) | \(4\) |
| \(b_1b_2\) | \(a_6,a_2\) | \(7\) | \(4\) |
| \(a_7b_2\) | \(a_6,a_0\) | \(n\) | \(0\) |
| \(a_7b_{21}\) | \(a_6,a_0\) | \(2n\) | \(0\) |
| \(a_0b_2\) | \(a_7,a_1\) | \(4n-1\) | \(0\) |
| \(a_0b_{21}\) | \(a_7,a_1\) | \(2n+1\) | \(38\) |
| \(a_1b_2\) | \(a_0,a_2\) | \(2n-1\) | \(0\) |
| \(a_1b_{21}\) | \(a_0,a_2\) | \(n+1\) | \(0\) |

All fourteen are mismatches for every integer \(n\ge1\). The only variable comparisons with a positive exterior value are \(6n-3\ne19\) and the odd integer \(2n+1\ne38\).

These fourteen distinct coordinate lines all have \(H\)-degree one. A sufficiently general hyperplane section meets them at distinct generic points, avoiding their finitely many special points. The fourteen resulting polygon-cone smoothing germs have charges at least one, and all other local charges are nonnegative. A gluing retaining the two marked models would therefore give

\[
12=c_2(X)H=\sum_{p\in P}\chi(M_p)\ge14,
\tag{21}
\]

a contradiction. This excludes this marked attachment even allowing charged interface lines. It makes no claim about all possible collars, exterior developments, or unmarked global smoothings.

## Calculation

Exact integer arithmetic checked the supporting-plane formulas at \(m=1,2,19,100\): every displayed tetrahedron has normalized volume one and every nonfacet residual is at least one. The determinant table was computed symbolically in \(n,w_x,w_y\), before taking absolute values. Equations (13)–(17) and the explicit determinants prove the assertions for all parameters. No further search over exterior developments is needed for this conditional result.
