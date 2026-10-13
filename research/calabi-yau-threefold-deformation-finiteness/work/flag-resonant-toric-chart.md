# The resonant component has a non-Q-Gorenstein toric chart

Date: 2026-10-13. Status: a new exact local description and toric modification. The global smoothing problem remains open, and the derived conclusions await independent review.

## Result

Let \(Z\) and \(D\) be the central component and its reduced intersection with the exterior in [flag-resonant-component.md](flag-resonant-component.md). The whole affine chart \(U_b=Z\cap\{b\ne0\}\), with \(b=1\), is a normal affine toric threefold. Its canonical divisor is **not \(\mathbf Q\)-Cartier at \(P_b\)**: there is no finite canonical Cartier index there. This strengthens the previously established failure of the Gorenstein condition.

The pair \((U_b,D\cap U_b)\), however, is exactly a toric variety with its full reduced toric boundary. It is log canonical, and an explicit projective toric resolution is log crepant for this pair. The function \(T:U_b\to\mathbf A^1\) admits a smooth semistable toric model after the quadratic base change \(T=s^2\).

The last statement concerns the function \(T\) on the fixed component. It does not construct a smoothing of the full resonant threefold, whose deformation parameter is a different variable. It gives a local modification mechanism for the doubled boundary, while ruling out any approach requiring \(K_Z\) itself to be \(\mathbf Q\)-Cartier near \(P_b\).

## Exact toric presentation

On \(b=1\), the existing eliminations are
\[
u=pc,\qquad a=p^2c-vp,\qquad q=vc,\qquad d=T^2-v^2.
\tag{1}
\]
Make the polynomial coordinate change
\[
z=pT-y.
\tag{2}
\]
Substitution into the nineteen equations of \(Z\) gives exactly
\[
\mathcal O(U_b)=
\mathbf k[p,c,v,T,x,z]/
(T^2-pcv,\ Tx-p^2c,\ vx-Tp,\ cz-Tv,\ Tz-pv^2,\ xz-p^2v).
\tag{3}
\]
For example, \(cy=T(pc-v)\) becomes \(cz=Tv\), and \(xy=p^2(pc-v)\), together with \(Tx=p^2c\), becomes \(xz=p^2v\). The reverse substitution recovers every original equation, so (3) is an isomorphism of the entire affine chart, without a further localization.

Use the character basis \((p,v,T)\) of \(M\cong\mathbf Z^3\). The six exponent vectors are
\[
\begin{array}{c|rrrrrr}
 &p&v&T&c&x&z\\\hline
m_1&1&0&0&-1&1&1\\
m_2&0&1&0&-1&-1&2\\
m_3&0&0&1&2&1&-1
\end{array}.
\tag{4}
\]
Indeed \(c=T^2/(pv)\), \(x=Tp/v\), and \(z=pv^2/T\) on the dense torus. The chart is already known to be a normal domain of dimension three. Its homomorphism to the Laurent character ring defined by (4) is therefore injective: it has a three-dimensional image and a prime kernel. Thus it is the semigroup algebra of these exponent vectors; normality identifies it with \(\mathbf k[\sigma^\vee\cap M]\).

The dual cone \(\sigma\subset N_{\mathbf R}\) has primitive rays
\[
\begin{aligned}
n_1&=(0,1,2),&n_2&=(0,1,1),&n_3&=(2,0,1),\\
n_4&=(1,3,2),&n_5&=(1,0,1).
\end{aligned}
\tag{5}
\]
Its two-dimensional faces are
\[
\langle n_1,n_2\rangle,\quad
\langle n_2,n_4\rangle,\quad
\langle n_4,n_3\rangle,\quad
\langle n_3,n_5\rangle,\quad
\langle n_5,n_1\rangle.
\tag{6}
\]
They are respectively cut out by the vanishing of the characters \(p,x,c,v,z\). These five facet inequalities describe the cone; the inequality from \(T\) is redundant.

## Canonical obstruction and boundary

For the toric prime divisor \(D_i\) corresponding to \(n_i\), the character valuations and geometric identifications are

| Ray | \(p\) | \(v\) | \(T\) | \(c\) | \(x\) | \(z\) | Boundary surface |
|---|---:|---:|---:|---:|---:|---:|---|
| \(n_1\) | 0 | 1 | 2 | 3 | 1 | 0 | \(E_2\) |
| \(n_2\) | 0 | 1 | 1 | 1 | 0 | 1 | \(\Pi_x\) |
| \(n_3\) | 2 | 0 | 1 | 0 | 3 | 1 | \(S_v\) |
| \(n_4\) | 1 | 3 | 2 | 0 | 0 | 5 | \(E_1\) |
| \(n_5\) | 1 | 0 | 1 | 1 | 2 | 0 | \(Q_y\) |

In particular \(T\) has positive order along every toric prime divisor. The known radical ideal \((T,pc,pv)\) defining \(D\cap U_b\) has minimum valuation one along all five, and its support is the entire toric boundary. Hence
\[
D|_{U_b}=D_1+\cdots+D_5,
\qquad K_{U_b}=-D_1-\cdots-D_5.
\tag{7}
\]

The toric Cartier criterion says that \(K_{U_b}\) is \(\mathbf Q\)-Cartier at the closed torus orbit if and only if a rational linear form takes value one on all the primitive rays; see Cox–Little–Schenck, [*Toric Varieties*, Proposition 8.2.12 and the following paragraph](https://web.ma.utexas.edu/users/ikmartin/pages/additional-pages/toric-page/documents/Toric-Varieties_Cox-Little-Schenck.pdf), printed page 373. But
\[
n_3+n_1=2n_5+n_2.
\tag{8}
\]
Such a form would evaluate the two sides as two and three. This contradiction proves the claimed failure for every finite multiple of the canonical divisor. It also proves that the boundary \(D\) is not \(\mathbf Q\)-Cartier at \(P_b\).

For a class-group refinement, the ray matrix has a three-by-three minor of determinant one, so
\[
\operatorname{Cl}(U_b)\cong\mathbf Z^2.
\]
With \([D_3],[D_4]\) as basis, the principal character relations give
\[
[D_1]=[D_3]+2[D_4],\quad
[D_2]=-[D_3]-5[D_4],\quad
[D_5]=-2[D_3]-[D_4],
\]
and therefore \([K_{U_b}]=[D_3]+3[D_4]\). Its infinite order is consistent with (8); the direct ray argument already proves the local assertion at \(P_b\).

## Singular curve

Every face in (6) is regular except \(\langle n_3,n_4\rangle\), which has lattice index three. Thus the singular locus of \(U_b\) is precisely the coordinate \(c\)-axis, including its origin \(P_b\). In the original projective coordinates it is the open part \(b\ne0\) of the line \(\mathbf P^1_{b,c}\).

The transverse type is explicit. On \(c\ne0\), put \(U=T/c\) and \(V=v/c\), and eliminate \(z=cUV\). Then
\[
\mathcal O(U_b)[c^{-1}]
\cong
\mathbf k[c^{\pm1}]\otimes
\frac{\mathbf k[x,p,U,V]}
{(p^2-xU,\ pU-xV,\ U^2-pV)}.
\tag{9}
\]
The second factor is the third Veronese subring
\[
\mathbf k[A^3,A^2B,AB^2,B^3]
=\mathbf k[A,B]^{\mu_3},
\]
with scalar action of \(\mu_3\). The generic transverse surface is therefore \(\frac13(1,1)\), whose canonical index is three because its volume form has character two modulo three. The failure at \(P_b\) is stronger than this finite generic index.

## Log-crepant resolution

Add the primitive ray
\[
r=(1,1,1)=\frac{n_3+n_4}{3}
\]
and take the star subdivision. The four maximal cones are
\[
(r,n_1,n_2),\quad(r,n_2,n_4),\quad(r,n_3,n_5),\quad(r,n_5,n_1).
\]
The first three have determinant of absolute value one and the last has determinant of absolute value two. Subdivide the last cone at
\[
h=(1,1,2)=\frac{r+n_5+n_1}{2}.
\]
This gives the six maximal cones
\[
\begin{gathered}
(r,n_1,n_2),\quad(r,n_2,n_4),\quad(r,n_3,n_5),\\
(h,r,n_5),\quad(h,n_5,n_1),\quad(h,n_1,r).
\end{gathered}
\tag{10}
\]
Every determinant is \(-1\) in the indicated order. The resulting toric variety \(\widetilde U_b\) is smooth, and the composite star subdivision gives a projective birational morphism \(f:\widetilde U_b\to U_b\). Its full reduced toric boundary \(\widetilde D\) is simple normal crossing, and
\[
K_{\widetilde U_b}+\widetilde D
=f^*(K_{U_b}+D|_{U_b})=0.
\tag{11}
\]
This proves log canonicity of the pair and gives a concrete log resolution. Equation (11) is a pullback of the Cartier divisor \(K+D\); it does not take a rational Cartier pullback of \(K\) alone. The new divisors have \(T\)-multiplicities one at \(r\) and two at \(h\).

## Quadratic semistable model for the local function

On the six smooth charts in (10), \(T\) is a coordinate monomial whose exponent multiset is one of
\[
(1,1,1),\qquad(1,1,2),\qquad(1,2,2).
\tag{12}
\]
After \(T=s^2\), normalization replaces the lattice by
\[
N'=\{n\in N:\langle T,n\rangle\equiv0\pmod2\}.
\tag{13}
\]
The new height function is \(\langle T,-\rangle/2\). An old ray of odd height doubles its primitive vector in \(N'\), and an old ray of height two stays primitive. Every primitive ray therefore has new height one.

For each two-dimensional cone whose old ray heights were both one, add the ray through the sum of its two old primitive generators. All these sums also have new height one. Subdivide these faces in a fixed global order. In a chart of type \((1,1,2)\) there is one such subdivision, giving two regular cones; a chart of type \((1,2,2)\) is already regular in \(N'\). A chart of type \((1,1,1)\) has three such faces and subdivides into four regular cones. In original basis coordinates their determinants have absolute value two, which is one relative to the index-two lattice \(N'\). The subdivisions agree on shared faces because they use the same rays and a single order.

The resulting smooth toric variety maps to \(\mathbf A^1_s\) with local equation
\[
s=t_1\cdots t_k,
\qquad 1\le k\le3,
\tag{14}
\]
up to a unit. This is a semistable model of the local function: the fiber over zero is reduced and simple normal crossing. The generic fiber is smooth already, since inverting \(T\) in (3) makes every character a unit. No claim about properness over \(\mathbf A^1\) is made, since \(U_b\) is affine; the modification of the normalized base change is projective.

## Calculation and scope

The new targeted script [flag-resonant-toric-chart-calculation.m2](flag-resonant-toric-chart-calculation.m2) checks exact equality after the polynomial substitution, the exponent/ray pairing, the incompatible canonical equations, all six resolution determinants, and the local lattice indices after quadratic base change:

~~~sh
M2 --script research/calabi-yau-threefold-deformation-finiteness/work/flag-resonant-toric-chart-calculation.m2
~~~

It completes in approximately half a second. It does not repeat the existing full-family flatness calculation, the tangent enumeration, or the old normality argument.

This identifies both the obstruction and the available local repair. \(Z\) is not a \(\mathbf Q\)-Gorenstein component, so a theorem requiring that hypothesis cannot be applied directly. The boundary pair nevertheless has explicit toroidal log geometry. The unresolved global step is to modify and glue the entire exterior compatibly, supply the required deformation and normal-bundle data, and produce an integral smooth projective fiber. A semistable model of the function \(T\) on one chart establishes none of those global assertions by itself.
