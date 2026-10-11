# Bending in a common-ring flag tube

Date: 2026-10-12. Status: a bound of three nonzero core bends under explicit affine hypotheses; an actual normal toric family with one bend, positive smoothing orders, and zero residual charge; and a finite-parameter formulation of the remaining affine attachment problem. No full flag smoothing or charge-growth bound is proved.

## Result

Let a developed tube have vertices \(p_0,\ldots,p_L,r_0,\ldots,r_5\), with tetrahedra

\[
\{p_j,p_{j+1},r_i,r_{i+1}\},
\qquad0\le j<L,\quad i\in\mathbf Z/6\mathbf Z.
\tag{1}
\]

Assume the following:

* All vertices belong to one common affine lattice \(\mathbf Z^3\).
* The coherent ordering satisfies
  \[
  \det(r_i-p_j,r_{i+1}-p_j,p_{j+1}-p_j)=1
  \tag{2}
  \]
  for every tetrahedron.
* At every interior core vertex \(p_j\), the incident tetrahedral cones form a complete fan. In particular, its ring rays are distinct rays, and the fan has the prescribed link \(S^0*C_6\).

Define a bend by

\[
b_j=p_{j-1}+p_{j+1}-2p_j,
\qquad1\le j<L.
\tag{3}
\]

Then:

* If the six ring vertices are coplanar, at most one \(b_j\) is nonzero. It can occur only at the core vertex lying in their plane.
* If the ring is not coplanar, every nonzero bend occurs at the midpoint of two nonadjacent ring vertices. Distinct bend positions require disjoint pairs of ring vertices. There are therefore at most three nonzero bends.

These hypotheses concern one developed common ring. They do not apply across a charged seam whose monodromy prevents such a development.

The conclusion replaces straightness by bounded bending complexity. Straightness itself is not forced by local zero charge, positive orders, or primitive component polarization: the explicit family below has one nonzero bend for every \(L\ge2\).

## Area covector

Put

\[
A=\sum_{i=0}^5 r_i\times r_{i+1}.
\tag{4}
\]

Summing (2) around the ring gives

\[
A\cdot(p_{j+1}-p_j)=6.
\tag{5}
\]

The terms involving \(p_j\) telescope. In particular \(A\ne0\), and the affine function

\[
h(x)=\frac{A\cdot(x-p_0)}6
\tag{6}
\]

satisfies \(h(p_j)=j\).

The covector is independent of the origin: translating every \(r_i\) adds a cross product with \(\sum_i(r_{i+1}-r_i)=0\). Its transformation under a common orientation-preserving integral affine change is the usual covector transformation. Thus (5)–(6) are intrinsic to the developed, oriented lattice tube.

There is also a bounded integrality index. If \(g\) is the positive greatest common divisor of the coordinates of \(A\), then (5) implies \(g\mid6\). The primitive integral covector \(\eta=A/g\) increases by

\[
\delta=\frac6g\in\{1,2,3,6\}
\tag{7}
\]

at every core step. The normalized function \(h\) need not itself be integral, and no extension of it to a global divisor or a fibration is asserted.

## Bend kernel

Fix an interior core vertex \(p=p_j\), and write

\[
q_i=r_i-p,\qquad n_i=q_i\times q_{i+1}.
\]

The two neighboring tetrahedra give

\[
n_i\cdot(p_{j+1}-p)=1,\qquad
n_i\cdot(p_{j-1}-p)=-1.
\]

Consequently

\[
n_i\cdot b_j=0
\qquad\text{for every }i.
\tag{8}
\]

Moreover, \(\sum_i n_i=A\), so every bend is horizontal for (6):

\[
A\cdot b_j=0.
\tag{9}
\]

Suppose \(b_j\ne0\). Every plane \(\operatorname{span}(q_i,q_{i+1})\) contains \(b_j\). Project the \(q_i\) to \(\mathbf R^3/\mathbf Rb_j\). Successive nonzero images are collinear by (8).

If no projected image is zero, all images lie on one line, and all \(q_i\) lie in one plane containing \(b_j\). The same conclusion holds if exactly one image is zero: the remaining cyclic path still has all its images on one line. This is the coplanar case.

Otherwise at least two ring rays are parallel to \(b_j\). A fan has at most one ray in either direction on a fixed line. Thus there are exactly two, in opposite directions. Each \(q_i\) is primitive because it belongs to a unit tetrahedron. Hence, for a primitive vector \(w\),

\[
r_a-p=w,\qquad r_b-p=-w,\qquad b_j=mw
\quad(m\in\mathbf Z\setminus\{0\}).
\tag{10}
\]

In particular,

\[
p_j=\frac{r_a+r_b}{2}.
\tag{11}
\]

The two ring indices cannot be adjacent, since then a tetrahedron in (2) would be degenerate.

If the ring is coplanar and \(p\) is outside its plane, the vectors \(q_i\) cannot all lie in a plane through the origin. Nor can two opposite \(q_i\) occur: their affine midpoint would lie in the ring plane. Thus every core vertex outside that plane has zero bend. Since the ring plane has constant \(h\), at most one core vertex lies in it.

If the ring is not coplanar, only (10)–(11) can occur. Equation (9) implies

\[
h(r_a)=h(p_j)=h(r_b)=j.
\tag{12}
\]

Two different bend positions have different \(h\)-values, so their ring pairs are disjoint. Six ring vertices allow at most three such positions. This proves the result.

Completeness of the local fan is used to exclude repeated ring rays on the same half-line. The determinant condition alone, for an arbitrary folded collection of simplices, is not substituted for that hypothesis.

## An actual one-bend family

Take the standard smooth convex hexagon

\[
(v_0,\ldots,v_5)
=((1,0),(1,1),(0,1),(-1,0),(-1,-1),(0,-1)),
\qquad w=v_0.
\tag{13}
\]

For \(L\ge2\), set

\[
r_i=(v_i,0),\qquad
p_0=(w,-1),\qquad
p_j=(0,0,j-1)\quad(1\le j\le L).
\tag{14}
\]

All tetrahedra (1) have determinant one. The only nonzero bend is

\[
b_1=(w,0).
\tag{15}
\]

The complete local fans can be seen without a search. Start with the straight tube having \(p_0=(0,0,-1)\) and the same other vertices. Apply the integral piecewise linear homeomorphism

\[
\Phi(x,z)=
\begin{cases}
(x-zw,z),&z\le0,\\
(x,z),&z\ge0.
\end{cases}
\tag{16}
\]

Every tube tetrahedron lies in one of these two half-spaces, and each linear branch has determinant one. The image is (14), with coherent unit tetrahedra and complete fans.

There is a simultaneous strictly supporting integral height:

\[
H(r_i)=1,\qquad H(p_j)=(j-1)^2
\quad(0\le j\le L).
\tag{17}
\]

Let \(\ell_i\) be the integral linear form taking value one on \(v_i,v_{i+1}\). Every other hexagon vertex has value at most zero, and \(\ell_i(w)\le1\).

For an upper tetrahedron with core heights \(k,k+1\), \(k\ge0\), its interpolating affine function is

\[
F_{i,k}(x,z)
=(1+k(k+1))\ell_i(x)+(2k+1)z-k(k+1).
\tag{18}
\]

At another nonnegative core height \(l\), its residual is

\[
l^2-F_{i,k}(0,l)=(l-k)(l-k-1),
\]

which is positive at every other integral core height. At \(p_0\), the residual is

\[
(k+1)(k+2)-(1+k(k+1))\ell_i(w)\ge2k+1>0.
\tag{19}
\]

At any other ring vertex it is \((1+k(k+1))(1-\ell_i(v))>0\).

For the lower tetrahedron \(\{p_0,p_1,r_i,r_{i+1}\}\), the interpolant is

\[
F_{i,-}(x,z)=\ell_i(x)+(\ell_i(w)-1)z.
\tag{20}
\]

At every other core vertex of height \(l\ge1\), the residual is

\[
l(l+1-\ell_i(w))\ge l^2>0.
\tag{21}
\]

The other ring residuals are again positive. Hence every tube tetrahedron is a strict lower facet of the same lifted configuration.

The developed tube is the triangulated convex hull of the hexagon and the two endpoints \(p_0,p_L\): their joining segment crosses the hexagon plane at \(((L-1)w/L,0)\), inside the hexagon. Thus the unit tetrahedra form a regular unimodular triangulation of this whole polytope.

The saturated toric construction used in [flag-affine.md](flag-affine.md) and [flag-collar-height.md](flag-collar-height.md) now gives a normal algebraic flat projective degeneration with this Stanley–Reisner ball as central fiber. Its central components are \(\mathbf P^3\), and the induced polarization restricts to \(\mathcal O_{\mathbf P^3}(1)\). Removing the horizontal toric boundary gives a neighborhood of the tube interior whose nearby fiber is the smooth torus \((\mathbf C^*)^3\).

This is an actual normal family around the bent tube, rather than affine data alone. Its projective compactification is a toric threefold with boundary; no projective Calabi–Yau smoothing of the full flag sphere is claimed.

## Node parameter at the bend

Write \(w=\beta_i v_i+\gamma_i v_{i+1}\). At the face \(\{p_1,r_i,r_{i+1}\}\), the affine relation is

\[
p_0+p_2
=(2-\beta_i-\gamma_i)p_1+\beta_i r_i+\gamma_i r_{i+1}.
\tag{22}
\]

The leading node parameter is the degree-two rational monomial

\[
q_i=X_{p_1}^{\,2-\beta_i-\gamma_i}
X_{r_i}^{\,\beta_i}X_{r_{i+1}}^{\,\gamma_i}.
\tag{23}
\]

It has no residual divisor off the coordinate lines. Under (17), the smoothing order is

\[
m_i=2-\beta_i-\gamma_i=2-\ell_i(w)>0.
\tag{24}
\]

For the hexagon (13), these six orders are \((1,2,3,3,2,1)\). Negative exponents in (23) are interpreted in the usual localized transverse node chart. The full saturated toric family supplies regular equations before localization.

Thus a nonzero bend is compatible with the intrinsic degree-two node-parameter identity, zero residual charge, positive integral smoothing orders, and primitive polarization on every central component. Those local conditions do not imply straightness.

## Piecewise-straight attachment parameter

The bound of three bends turns a common-ring tube into a bounded number of affine segments. If its nonzero bends occur at

\[
1\le k_1<\cdots<k_s<L,\qquad s\le3,
\]

and \(d_0=p_1-p_0\), then

\[
p_j=p_0+j d_0+\sum_{\nu=1}^s
\max(0,j-k_\nu)b_{k_\nu}.
\tag{25}
\]

In the noncoplanar case, every bend is constrained further by

\[
p_{k_\nu}=\frac{r_{a_\nu}+r_{b_\nu}}2,\qquad
b_{k_\nu}=m_\nu\,\frac{r_{a_\nu}-r_{b_\nu}}2,
\tag{26}
\]

with disjoint ring pairs and nonzero integers \(m_\nu\). In the coplanar case there is at most one bend, lying in the ring plane.

The unit equations on each straight segment need be imposed only once. Indeed, for fixed \(P,d\),

\[
\det(r_i-(P+qd),r_{i+1}-(P+qd),d)
=\det(r_i-P,r_{i+1}-P,d).
\tag{27}
\]

Thus all \(6L\) core tetrahedral volume equations reduce to at most twenty-four equations, one for each ring edge on at most four segments, together with the bend, incidence, and complete-fan requirements. This is a reduction in parameter count, not a proof that all such parameters are realizable.

The exterior flux identity of [flag-attachment-flux.md](flag-attachment-flux.md) remains valid without straightness. For \(c=(a_6,a_7,p_L,a_1,a_2)\) and exterior endpoints \(P=b_2,Q=b_{21}\), it is

\[
(c_{i+1}-c_i)\cdot S
+(c_i\times c_{i+1})\cdot(Q-P)=N,
\qquad i=0,1,2,3.
\tag{28}
\]

Here

\[
p_L=p_0+L d_0+\sum_{\nu=1}^s(L-k_\nu)b_{k_\nu}.
\tag{29}
\]

Consequently the entire intermediate core enters this necessary band condition only through the endpoint (29). Collar compatibility still sees each segment through the quotient fans, and has not been eliminated. The earlier straight-collar classification cannot be imported after changing these parameters.

This formulation retains a fixed number of ring, segment, bend, and exterior variables as \(L\) grows. Their values, and the bend positions \(k_\nu\), may grow with \(L\). No charge lower bound follows merely from the bounded number of bends.

## Scope

The local counterexample rules out deriving straightness solely from zero-charge node parameters, positive smoothing orders, or the primitive polarization of the component tetrahedra. A global projective matching condition could still restrict the bend parameters; none has been proved here.

For a genuinely charge-free tube arising from an algebraic smoothing, the previously established intrinsic affine construction applies away from vertices. A common development and complete local fans must be justified as in the stated hypotheses before using the bend bound. Across a charged seam, one cannot identify all ring coordinates in a single lattice without accounting for monodromy.

The next attachment problem is therefore the bounded segment system (25)–(29), coupled to the fixed complement and positive compatible heights. A full exterior attachment, a normal family on it, and a projective Calabi–Yau smoothing remain open.
