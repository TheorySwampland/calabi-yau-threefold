# Positive height on the whole flag collar

Date: 2026-10-12. Status: an explicit integral height and an all-length proof of strict lower-face support for every collar tetrahedron. This removes the positive-height gap in the alternative collar of [flag-affine.md](flag-affine.md). It gives a normal toric local deformation around the collar interior. It does not extend the construction through the farther exterior or produce a projective Calabi–Yau smoothing.

## Result

Let \(U_L\) be the tube together with its eighteen outer tetrahedra, in the alternative affine realization of [flag-affine.md](flag-affine.md), where \(L\ge1\). There is an integral height \(H^*\) on its \(L+11\) vertices such that, for every tetrahedron \(\sigma\) of \(U_L\), the affine interpolant \(F_\sigma^*\) satisfies

\[
H^*(v)-F_\sigma^*(v)\ge1
\qquad\text{for every collar vertex }v\notin\sigma.
\tag{1}
\]

Thus every collar tetrahedron is a strict lower face of the lifted vertex configuration. In particular, \(U_L\) is an embedded regular unimodular subcomplex of a subdivision of the convex hull of its vertices. This is stronger than positive bending at adjacent tetrahedra or the existence of unrelated local support functions.

The formula starts with

\[
\begin{aligned}
(H(r_0),\ldots,H(r_5))&=(0,0,1,4,2,1),\\
H(p_j)&=\frac{j(j-1)}2,\\
H(A_1)=H(A_2)&=L+1,\\
H(B_1)&=\frac{L(L+1)}2,\\
H(B_2)&=\frac{L(L+1)}2+8.
\end{aligned}
\tag{2}
\]

Set

\[
H^*(v)=(L+1)H(v)+\mathbf 1_{\{v=A_2\}}.
\tag{3}
\]

The unperturbed height \(H\) already has strictly positive integral bends on all \(12L+28\) interior triangles. It has only two extra coplanar incidences in its global support inequalities. Formula (3) removes those incidences while preserving all other strict inequalities.

## Coordinate convention

Use the ring order \((1,31,9,7,32,30)\), and put

\[
\begin{aligned}
r_i&=(v_i,0),&
(v_0,\ldots,v_5)&=((1,0),(0,1),(-1,2),(0,-1),(1,-1),(2,-1)),\\
p_j&=(0,0,j),&&0\le j\le L,\\
A_1&=(-1,2,1),& A_2&=(2,-1,1),\\
B_1&=(1,1,-1),& B_2&=(0,-2,-1).
\end{aligned}
\tag{4}
\]

Here \(A_1=b_2\), \(A_2=b_{21}\), \(B_1=a_2\), and \(B_2=a_6\). Write

\[
A(i)=\begin{cases}A_1&i=0,1,2,\\ A_2&i=3,4,5,\end{cases}
\qquad
B(i)=\begin{cases}B_1&i=5,0,1,\\ B_2&i=2,3,4.\end{cases}
\tag{5}
\]

For each ring edge, the tetrahedra are the ring edge joined with the consecutive pairs in the cyclic list

\[
p_0,p_1,\ldots,p_L,A(i),B(i).
\tag{6}
\]

This gives \(6L\) tube tetrahedra and eighteen outer tetrahedra. Their coherent unit determinants and complete interior edge fans were proved in [flag-affine.md](flag-affine.md).

## Interior inequality

Suppose an interior triangle \(\tau=\{u_0,u_1,u_2\}\) has opposite vertices \(a,b\). Unit volume and the opposite-side condition give the integral affine relation

\[
a+b=\sum_{k=0}^2 c_k u_k,
\qquad c_k\in\mathbf Z,\quad \sum_k c_k=2.
\tag{7}
\]

The strict convexity inequality is

\[
Q_\tau(H):=H(a)+H(b)-\sum_k c_kH(u_k)>0.
\tag{8}
\]

Indeed, if \(F\) interpolates the heights on \(\tau\cup\{a\}\), then \(H(b)-F(b)=Q_\tau(H)\). The following table lists every interior triangle and its bend under (2). In a vector row, entries are in the indicated order of \(i\). Put

\[
N=\frac{L(L+1)}2,\qquad K=\frac{(L+1)(L+2)}2.
\]

| Triangle | Index | Bend |
| --- | --- | --- |
| \(\{r_i,r_{i+1},p_j\}\) | all \(i\), \(1\le j<L\) | \(1\) |
| \(\{r_i,r_{i+1},p_0\}\) | \(i=0,1,2,3,4,5\) | \((N,N+1,N,N,N+2,N+1)\) |
| \(\{r_i,r_{i+1},p_L\}\) | \(i=0,1,2,3,4,5\) | \((2,1,1,2,1,1)\) |
| \(\{r_i,r_{i+1},A(i)\}\) | \(i=0,1,2,3,4,5\) | \((1,L+1,L,1,L+2,L+1)\) |
| \(\{r_i,r_{i+1},B(i)\}\) | \(i=0,1,2,3,4,5\) | \((K,K,K-1,K,K+1,K)\) |
| \(\{p_j,p_{j+1},r_i\}\) | all \(i\), \(0\le j<L\) | \(b_i+(2-a_i)j(j+1)/2\) |
| \(\{p_L,A(i),r_i\}\) | \(i=1,2,4,5\) | \((1,2N+4,1,N+1)\) |
| \(\{A(i),B(i),r_i\}\) | \(i=1,4\) | \((1,1)\) |
| \(\{B(i),p_0,r_i\}\) | \(i=0,1,3,4\) | \((1,1,7,1)\) |

In the sixth row,

\[
(a_0,\ldots,a_5)=(2,2,0,-1,2,1),
\qquad (b_0,\ldots,b_5)=(1,1,4,7,1,1).
\tag{9}
\]

The first five rows count \(6(L+3)\) triangles; the last four count \(6L+10\). The total is \(12L+28\). These are exhaustive because a shared triangle either contains a ring edge or lies between two adjacent ring-edge stars. In the second case it contains one ring vertex and a pair appearing in both link cycles (6).

Every displayed bend is at least one for \(L\ge1\). The table follows by substituting (2) into (7)–(8), so no numerical feasibility assumption enters the all-length statement.

## Global support

The collar has a nonconvex developed boundary. Therefore the preceding bend table alone does not justify a global lower-hull assertion. We now check every collar tetrahedron against every collar vertex.

For each ring edge, let \(\ell_i\) be its supporting covector and let \(\beta_i\) be the linear form interpolating the two ring heights:

\[
\begin{aligned}
(\ell_0,\ldots,\ell_5)
&=((1,1),(1,1),(-3,-1),(0,-1),(0,-1),(1,1)),\\
(\beta_0,\ldots,\beta_5)
&=((0,0),(-1,0),(-9,-4),(-2,-4),(-1,-3),(0,-1)).
\end{aligned}
\tag{10}
\]

Write \(s_i(x)=\ell_i(x)-1\) for \(x\in\mathbf R^2\), and define

\[
\epsilon=(1,0,0,1,0,0),\qquad d=(0,1,0,0,2,1),
\qquad \alpha_i=L+\epsilon_i,\quad\gamma_i=N+d_i.
\tag{11}
\]

Then

\[
H(A(i))-\beta_i(A(i)_{xy})=\alpha_i,
\qquad
H(B(i))-\beta_i(B(i)_{xy})=\gamma_i.
\tag{12}
\]

Every tetrahedral interpolant has the form

\[
F(x,z)=\beta_i(x)+a\,s_i(x)+b z.
\tag{13}
\]

Its coefficients are as follows; \(T_j=j(j+1)/2\).

| Tetrahedron outside the ring edge | \(a\) | \(b\) |
| --- | --- | --- |
| \(\{p_j,p_{j+1}\}\) | \(T_j\) | \(j\) |
| \(\{p_L,A(i)\}\) | \(N+L\epsilon_i\) | \(\alpha_i\) |
| \(\{A(i),B(i)\}\) | \(N+L+\epsilon_i+d_i\) | \(\alpha_i\) |
| \(\{B(i),p_0\}\) | \(0\) | \(-\gamma_i\) |

All values of \(a\) are nonnegative. Each ring vertex satisfies \(s_i(v_k)\le0\), and the rows of the residual matrix \(H(r_k)-\beta_i(v_k)\) are

\[
\begin{pmatrix}
0&0&1&4&2&1\\
1&0&0&4&3&3\\
9&4&0&0&7&15\\
2&4&7&0&0&1\\
1&3&6&1&0&0\\
0&1&3&3&1&0
\end{pmatrix}.
\tag{14}
\]

Thus every ring vertex outside the tetrahedron has residual at least one.

For an axis vertex \(p_k\), the residuals of the four rows of the table are respectively

\[
\begin{aligned}
&\frac{(k-j)(k-j-1)}2,\\
&\frac{(L-k)(L-k+2\epsilon_i+1)}2,\\
&\frac{k(k-1)}2+\gamma_i-\alpha_i(k-1),\\
&\frac{k(k-1)}2+\gamma_i k.
\end{aligned}
\tag{15}
\]

The first vanishes only at \(k=j,j+1\), and the second only at \(k=L\). The third decreases on the integers \(0\le k\le L\) and has minimum

\[
L(1-\epsilon_i)+\epsilon_i+d_i\ge1.
\tag{16}
\]

The fourth vanishes only at \(k=0\). Hence every axis vertex outside the tetrahedron has residual at least one.

It remains to check the four exterior vertices. Write \(\overline A(i)\) and \(\overline B(i)\) for the other vertex of the corresponding letter. Define the following six-entry vectors, in ring-edge order:

\[
\begin{aligned}
c&=(0,3,15,6,6,3),& t&=(0,0,6,3,3,0),\\
g&=(8,8,13,6,4,6),& u&=(3,3,5,2,2,3).
\end{aligned}
\tag{17}
\]

Direct substitution of (4) and (10) gives

\[
\begin{aligned}
s_i(\overline A(i)_{xy})&=-t_i,&
H(\overline A(i))-\beta_i(\overline A(i)_{xy})&=\alpha_i+c_i,\\
s_i(\overline B(i)_{xy})&=-u_i,&
H(\overline B(i))-\beta_i(\overline B(i)_{xy})&=N+g_i.
\end{aligned}
\tag{18}
\]

For a tube tetrahedron, the four exterior residuals are

\[
\alpha_i-j,\quad
\gamma_i-\frac{j(j-1)}2,\quad
\alpha_i+c_i+t_iT_j-j,\quad
N+g_i+u_iT_j+j.
\tag{19}
\]

All are at least one because \(0\le j<L\).

For a top or middle outer tetrahedron, with coefficient \(a\) from (13), the residual at \(\overline A(i)\) is

\[
c_i+t_i a.
\tag{20}
\]

This is positive except when \(i=0\), when it is zero. The residual at \(\overline B(i)\) is

\[
N+g_i+u_i a+\alpha_i>0.
\tag{21}
\]

The own \(A(i)\) belongs to both tetrahedra. The own \(B(i)\) belongs to the middle tetrahedron, and its residual at the top tetrahedron is (16).

Finally, for a bottom tetrahedron, the residuals at the two \(A\)-vertices are \(\alpha_i+\gamma_i\) and \(\alpha_i+c_i+\gamma_i\), both positive. Its residual at \(\overline B(i)\) is

\[
g_i-d_i=(8,7,13,6,2,5)_i>0.
\tag{22}
\]

This exhausts all vertex–tetrahedron pairs. The only zero residuals outside the relevant tetrahedron are

\[
\begin{aligned}
\sigma&=\{r_0,r_1,p_L,A_1\},&v&=A_2,\\
\sigma&=\{r_0,r_1,A_1,B_1\},&v&=A_2.
\end{aligned}
\tag{23}
\]

Every other nonfacet residual is an integer at least one.

## Strict perturbation

If \(A_2\notin\sigma\), passing from \(H\) to \(H^*\) multiplies its interpolant by \(L+1\). The residual at \(A_2\) additionally increases by one. Thus (23) becomes strict, and every other strict inequality remains strict.

If \(A_2\in\sigma\), then \(\sigma\) is a top or middle tetrahedron with \(i=3,4,5\). Its barycentric coordinate \(\lambda_{A_2}\), viewed as an affine function on the developed space, is

\[
\lambda_{A_2}(x,z)=
\begin{cases}
L s_i(x)+z,&\sigma\text{ is top},\\
s_i(x)+z,&\sigma\text{ is middle}.
\end{cases}
\tag{24}
\]

For every collar vertex \(v\notin\sigma\),

\[
\lambda_{A_2}(v)\le\max\{1,L-1\}.
\tag{25}
\]

To see this, ring vertices have \(s_i\le0\), and axis vertices give \(k-L\) in the top case or \(k-1\) in the middle case. The other \(A\)-vertex has \(s_i=0\) or \(-3\) and \(z=1\). The own \(B\)-vertex has \(s_i=1,z=-1\), and the other \(B\)-vertex has negative \(s_i\) and \(z=-1\).

Consequently every nonfacet residual in this case satisfies

\[
\begin{aligned}
H^*(v)-F_\sigma^*(v)
&=(L+1)\bigl(H(v)-F_\sigma(v)\bigr)-\lambda_{A_2}(v)\\
&\ge L+1-\max\{1,L-1\}\ge1.
\end{aligned}
\tag{26}
\]

This proves (1) for all \(L\ge1\). Since lower facets of a convex lifted polytope project with disjoint interiors, it also proves that the common affine development embeds the collar. The argument does not presume this embedding.

## Toric consequence

Let \(A\subset\mathbf Z^3\) be the collar vertex configuration. The regular subdivision obtained from \((A,H^*)\) contains every collar tetrahedron as a full lower cell. A sufficiently small generic rational perturbation of the heights can triangulate the remaining lower cells while preserving all strict collar inequalities; clearing denominators makes the perturbed heights integral. This refinement is optional for the local construction, and no unimodularity is claimed for its added tetrahedra.

One can take the usual projective toric degeneration associated to the lifted configuration and normalize its total space. Equivalently, use the saturated semigroup in the cone generated by

\[
(0,0,1),\qquad (v,1,H^*(v))\quad(v\in A)
\tag{27}
\]

in \(\mathbf Z^3\oplus\mathbf Z\oplus\mathbf Z\), with the final coordinate containing the base parameter. The generators from \(p_0,p_1,r_0,r_1\), together with the base generator, span this full lattice. The saturated semigroup algebra is a domain and is therefore torsion-free, hence flat, over \(\mathbf C[t]\).

Every collar lower cell is unimodular, so its supporting affine function has integral coefficients. Its primitive supporting normal has final coordinate one. The corresponding vertical divisor therefore has multiplicity one in \(t=0\), and its central toric component is \(\mathbf P^3\). Along faces internal to the collar, these components glue by their coordinate strata as in the Stanley–Reisner central fiber. Thus the saturated construction gives the required reduced local central fiber, regardless of the behavior of the discarded lower cells.

Remove the horizontal toric boundary and the vertical components corresponding to lower cells outside the collar. This gives a normal algebraic family whose central fiber contains precisely the open collar strata with complete stars in \(U_L\). Its nearby fiber is the smooth torus \((\mathbf C^*)^3\). Collar-boundary strata shared with the discarded components are excluded; this is the expected limitation of a local collar construction.

At every interior double plane, (7) gives the rational degree-two monomial

\[
q_\tau=\prod_{k=0}^2 X_{u_k}^{c_k},
\qquad
m_\tau=Q_\tau(H^*)>0.
\tag{28}
\]

The generic transverse node equation is

\[
X_aX_b=t^{m_\tau}\prod_k X_{u_k}^{c_k},
\tag{29}
\]

after inverting the face coordinates, or after clearing any negative exponents. Formula (1) proves that all \(m_\tau\) are positive integers simultaneously. The monomial has no residual divisor away from the coordinate lines. The shared lifting supplies their algebraic toric compatibility, beyond the affine shear compatibility established earlier.

The construction therefore removes positive smoothing orders and local toric algebraic gluing on the first collar as possible sources of an unavoidable charge growing with \(L\). The farther exterior and global Calabi–Yau compatibility remain separate questions.

## Calculation record

The strict system (8) was first solved by linear programming for \(L=1,2,3,4,5,10,20\), after fixing the affine gauge \(H(p_0)=H(p_1)=H(r_0)=H(r_1)=0\). Those solutions led to (2). Exact rational arithmetic then checked the full global support inequality for \(L=1,2,3,4,10,100\). Before (3), there were exactly the two zero incidences (23); after (3), the minimum nonfacet residual was one. Exact checks also gave positive bends at every interior triangle. The symbolic tables and (24)–(26), rather than those finite checks, prove the statement for arbitrary length.
