# A charge-free tube in the flag family

Date: 2026-10-12. Status: an explicit algebraic local model for every length, and an affine construction matching the first exterior collar. No projective Calabi–Yau smoothing of the flag sphere is constructed or excluded here.

## Result

The repeated subdivision region in [low-chern-flag.md](low-chern-flag.md) is

\[
T_L=P_L^{\mathrm{path}}*C_6,
\qquad L=n-28,
\]

where \(P_L^{\mathrm{path}}\) is a path with \(L\) edges. It admits a coherent integral affine realization with unit tetrahedra for every \(L\ge1\). The realization has strictly positive integral smoothing orders, primitive edges, and zero residual node divisor on every interior double plane. It comes from an actual normal toric degeneration, whose nearby fiber is smooth on the neighborhood of the interior under consideration.

Thus the repeated region alone does not require an increasing Euler charge. The complete-graph obstruction for the cyclic connected sums in [smoothing-obstruction.md](smoothing-obstruction.md) has no counterpart in this tube.

The fixed first exterior collar also admits affine data compatible with every length, using the alternative six-ray fan below. All its tetrahedra are unit simplices, all its interior edge fans have winding one, and the developed coordinates of its four exterior vertices are independent of \(L\). Thus neither the tube nor its first collar forces a positive charge by the affine and degree-two node conditions alone.

The scope differs between these statements: the tube is realized by a normal algebraic toric family with positive smoothing orders; the collar construction supplies affine and monomial compatibility. A positive polarizing height function on the whole collar, compatibility with the farther exterior, and a global Calabi–Yau smoothing remain unproved. The restricted obstruction below explains why a prescribed core fan cannot be silently retained when extending the local model.

## Combinatorial region

After the two preparatory subdivisions, the distinguished edge is \(\{a_0,b_0\}\). Its link, in cyclic order, is

\[
(a_1,w_{31},b_1,a_7,w_{32},b_{22})
=(1,31,9,7,32,30).
\tag{1}
\]

The numeric labels are those of [low-chern-flag-calculation.py](low-chern-flag-calculation.py). Repeatedly subdividing the child edge incident to \(a_0\) replaces the original edge by the path

\[
p_0=b_0,\qquad p_j=w_{32+j}\ (1\le j<L),\qquad p_L=a_0.
\tag{2}
\]

When \(L=1\), there is no inserted vertex. Write the six link vertices as \(r_0,\ldots,r_5\) in the order (1). The tube tetrahedra are exactly

\[
\{p_j,p_{j+1},r_i,r_{i+1}\},
\qquad 0\le j<L,\quad i\in\mathbf Z/6\mathbf Z.
\tag{3}
\]

Its boundary is \(\partial P_L^{\mathrm{path}}*C_6\). The core edges and the spokes \(\{p_j,r_i\}\), \(0<j<L\), are interior edges. The six ring edges \(\{r_i,r_{i+1}\}\) are boundary edges, whose full polygonal links acquire their missing path from the fixed exterior.

## Integral realization

Use the smooth complete hexagonal fan with rays

\[
v_0=(1,0),\ v_1=(1,1),\ v_2=(0,1),\
v_3=(-1,0),\ v_4=(-1,-1),\ v_5=(0,-1).
\tag{4}
\]

Consecutive rays have determinant one and satisfy

\[
v_{i-1}+v_{i+1}=v_i.
\]

Develop the vertices by

\[
p_j=(0,0,j),\qquad r_i=(v_i,0)\in\mathbf Z^3.
\tag{5}
\]

Every tetrahedron in (3) has normalized volume

\[
\left|\det(p_{j+1}-p_j,r_i-p_j,r_{i+1}-p_j)\right|=1.
\tag{6}
\]

They triangulate the convex lattice pyramid

\[
\mathcal P_L=\operatorname{conv}\bigl((v_0,0),\ldots,(v_5,0),(0,0,L)\bigr).
\tag{7}
\]

The point \(p_0\) is the center of its base hexagon, and \(p_1,\ldots,p_{L-1}\) subdivide the central segment. All edge displacements in (3) are primitive. The developed vertices need not have distinct classes modulo two unless they are joined by an edge; in particular, nonconsecutive core vertices may repeat such a class.

The lattice points of \(\mathcal P_L\) are exactly the points listed in (5). Indeed, the hexagon is described by six primitive inequalities \(\ell_i(x)\le1\), and its only lattice points are its six vertices and the origin. At an integral height \(0<j<L\), its cross-section satisfies \(\ell_i(x)\le1-j/L<1\). Integrality forces \(\ell_i(x)\le0\) for every \(i\), hence \(x=0\).

## Positive toric deformation

Assign integral heights

\[
h(p_j)=j^2,\qquad h(r_i)=1.
\tag{8}
\]

There are two types of interior triangular face. For

\[
F_{j,i}=\{p_j,r_i,r_{i+1}\},\qquad 0<j<L,
\]

the opposite vertices obey

\[
p_{j-1}+p_{j+1}=2p_j,
\]

and the height bend is \(2\). For

\[
G_{j,i}=\{p_j,p_{j+1},r_i\},\qquad 0\le j<L,
\]

the affine relation is

\[
r_{i-1}+r_{i+1}=(j+1)p_j-jp_{j+1}+r_i,
\tag{9}
\]

and its height bend is

\[
h(r_{i-1})+h(r_{i+1})-(j+1)h(p_j)
+jh(p_{j+1})-h(r_i)=1+j(j+1)>0.
\tag{10}
\]

Therefore (8) induces a regular unimodular triangulation with exactly the tetrahedra (3). The toric ideal has the Stanley–Reisner ideal of this triangulation as its initial ideal, by [Sturmfels, *Gröbner Bases and Convex Polytopes*, Theorem 8.3, Corollaries 8.4 and 8.9, pp. 65 and 69](https://math.berkeley.edu/~bernd/GBCP.pdf). The resulting Gröbner degeneration is a projective flat family with central fiber \(\operatorname{Proj}\mathbf C[T_L]\) and nearby fiber the projective toric threefold \(Y_L\) associated to \(\mathcal P_L\).

Normality can also be checked directly. The homogeneous Rees semigroup is generated by

\[
(0,0,1),\qquad (a,1,h(a))\quad(a\in\mathcal P_L\cap\mathbf Z^3),
\]

where the last entry is the height and the first generator is the base parameter. In the cone over each unimodular tetrahedron, every lattice point is a nonnegative integral combination of its four degree-one generators. The convex height function is linear there, so every integral point on or above its graph is obtained by additionally using the base generator. The semigroup is saturated, proving that the total toric family is normal.

Remove the horizontal toric boundary from this family. Its central fiber contains exactly the strata whose polyhedral relative interiors lie in the interior of \(\mathcal P_L\), and its nearby fiber is the smooth torus \((\mathbf C^*)^3\). This supplies an actual algebraic local deformation around every interior stratum of the tube. It is not a smoothing of the whole flag sphere. The complete nearby toric threefold \(Y_L\) can be singular along its boundary and has no asserted Calabi–Yau structure.

## Intrinsic node coefficient

The preceding degeneration gives the node parameters in the precise convention of [smoothing-node-parameter.md](smoothing-node-parameter.md). On the two types of interior double plane, they are

\[
\begin{aligned}
q_{F_{j,i}}&=X_{p_j}^{2},
&m_{F_{j,i}}&=2,\\
q_{G_{j,i}}&=X_{p_j}^{j+1}X_{p_{j+1}}^{-j}X_{r_i},
&m_{G_{j,i}}&=1+j(j+1).
\end{aligned}
\tag{11}
\]

Both rational monomials have homogeneous degree two and have no residual divisor away from the coordinate lines. Negative exponents in (11) are allowed: the intrinsic node parameter is a rational section of \(\mathcal O_{\mathbf P^2}(2)\), with possible poles on the coordinate boundary. For example, the second toric equation can be written without denominators as

\[
X_{r_{i-1}}X_{r_{i+1}}X_{p_{j+1}}^{j}
=t^{1+j(j+1)}X_{p_j}^{j+1}X_{r_i}.
\tag{12}
\]

On the generic double-plane chart the three face coordinates are invertible, recovering the ordinary node equation with the coefficient in (11).

The core-edge quotient fan is the hexagon (4). The quotient fan at the interior spoke \(\{p_j,r_i\}\) has cyclic wall coefficients

\[
(j,0,-j,0),
\tag{13}
\]

up to cyclic order and reversing the sign convention. It is a Hirzebruch-surface fan. Thus even the unbounded coefficients occur in smooth complete quotient fans. The full joint product and shear condition hold because (5) is one coherent integral affine development. Every transverse interior polygonal Milnor fiber is a two-torus and has Euler charge zero.

The degree-two condition consequently bounds no individual boundary exponent. Already (11) exhibits arbitrarily large opposite exponents with zero residual degree. Replacing rational node parameters by everywhere regular sections would incorrectly remove these legitimate local models.

## Boundary link

The first exterior data are fixed by the actual flag construction. For each consecutive ring pair, its full link consists of the core path and a path with two additional vertices \(A_i,B_i\):

\[
p_L-A_i-B_i-p_0.
\]

The labels are

| Ring edge index \(i\) | \(A_i\) | \(B_i\) |
| --- | --- | --- |
| \(0,1\) | \(b_2=10\) | \(a_2=2\) |
| \(2\) | \(b_2=10\) | \(a_6=6\) |
| \(3,4\) | \(b_{21}=29\) | \(a_6=6\) |
| \(5\) | \(b_{21}=29\) | \(a_2=2\) |

This follows directly from the unchanged join facets outside the subdivided star. In particular, every boundary ring edge has full link length \(L+3\).

Each individual link permits a zero-charge toric fan for arbitrary \(L\). In clockwise order take

\[
w_j=(-1,j),\quad 0\le j\le L,\qquad
A=(0,1),\quad B=(1,-1).
\tag{14}
\]

All consecutive determinants are \(-1\), and these rays form a complete fan. Its wall coefficients are \(2\) on the interior chain, \(0\) at \(w_0\), \(1\) at \(w_L\), \(L-1\) at \(A\), and \(-1\) at \(B\). Thus the growing polygonal valence alone forces no positive boundary charge either. Formula (14) does not identify the shared exterior vertices simultaneously in three dimensions.

## Restricted collar obstruction

Suppose the selected standard-hexagon tube (5) extends to a coherent unit-tetrahedron affine development containing all three exterior tetrahedra around every boundary ring edge:

\[
\{r_i,r_{i+1},p_L,A_i\},\quad
\{r_i,r_{i+1},A_i,B_i\},\quad
\{r_i,r_{i+1},B_i,p_0\}.
\tag{15}
\]

The six primitive outward normals of the hexagon edges are

\[
\ell_0=(1,0),\ \ell_1=(0,1),\ \ell_2=(-1,1),\
\ell_3=(-1,0),\ \ell_4=(0,-1),\ \ell_5=(1,-1).
\]

Write an exterior vertex as \((x,z)\in\mathbf Z^2\oplus\mathbf Z\). Unit volume and the opposite-side condition across the first and last boundary faces in (15) give

\[
L\ell_i(x_{A_i})+z_{A_i}=L+1,
\qquad z_{B_i}=-1.
\tag{16}
\]

The shared vertex \(b_2\) occurs for \(i=0,1,2\). These three equations force its transverse coordinate to satisfy \(x=y=-x+y\), hence to be zero. Likewise the equations for \(b_{21}\) force zero transverse coordinate. Therefore

\[
b_2=b_{21}=(0,0,L+1)
\]

in the developing map. Coincidence of these nonadjacent vertices is allowed, so this is not itself the contradiction.

Quotient by the ring edge. In coordinates where \(p_j\) projects to \((-1,j)\), the two exterior points project to

\[
A_i=(-1,L+1),\qquad
B_i=(\ell_i(x_{B_i})-1,-1).
\]

The middle tetrahedron in (15) must also be a unit tetrahedron on the required side. Its determinant condition is

\[
(L+1)\bigl(\ell_i(x_{B_i})-1\bigr)=2.
\tag{17}
\]

Hence \(L+1\mid2\), which is impossible for \(L\ge2\).

This proves a matching obstruction for the displayed local model under the coherent-collar hypothesis. The next construction changes the six-ray core fan and removes that obstruction. Thus this restricted calculation cannot be used to infer positive charge for every smoothing.

## Compatible collar

Keep the combinatorics and labels of (1)–(3), but replace (4) by

\[
\begin{aligned}
v_0&=(1,0),&v_1&=(0,1),&v_2&=(-1,2),\\
v_3&=(0,-1),&v_4&=(1,-1),&v_5&=(2,-1).
\end{aligned}
\tag{18}
\]

These are the primitive rays of a smooth complete fan: every consecutive determinant is one. Its wall coefficients are

\[
(a_0,\ldots,a_5)=(2,2,0,-1,2,1).
\tag{19}
\]

Their convex hull is a lattice triangle, with some \(v_i\) lying along its edges. This collinearity is allowed; every tetrahedron in (3) remains nondegenerate and unimodular. Put \(p_j=(0,0,j)\), \(r_i=(v_i,0)\) as before, and assign the shared exterior vertices

\[
\begin{aligned}
b_2&=(-1,2,1),& b_{21}&=(2,-1,1),\\
a_2&=(1,1,-1),& a_6&=(0,-2,-1).
\end{aligned}
\tag{20}
\]

None of the coordinates in (18) or (20) depends on \(L\).

For the \(i\)-th ring edge, let \(\ell_i\) be the integral covector satisfying \(\ell_i(v_i)=\ell_i(v_{i+1})=1\). The cyclic list is

\[
(\ell_0,\ldots,\ell_5)
=((1,1),(1,1),(-3,-1),(0,-1),(0,-1),(1,1)).
\tag{21}
\]

For the actual incidence table above, the coordinates (20) satisfy

\[
\ell_i((A_i)_{xy})=1,\quad z_{A_i}=1,
\qquad
\ell_i((B_i)_{xy})=2,\quad z_{B_i}=-1.
\tag{22}
\]

The quotient coordinates \((1-\ell_i(x),z)\) therefore send the full ring-edge link to

\[
(1,0),(1,1),\ldots,(1,L),(0,1),(-1,-1).
\tag{23}
\]

This is a complete smooth two-dimensional fan for every \(L\ge1\), with consecutive determinants one. In particular all three exterior tetrahedra in (15) have the required unit determinant and orientation. The same holds for the tube tetrahedra by \(\det(v_i,v_{i+1})=1\).

These determinant signs use one coherent orientation. Order each tetrahedron as \((r_i,r_{i+1},x,y)\), with \(x,y\) consecutive in the oriented link cycle \(p_0,\ldots,p_L,A_i,B_i\). Shared faces within one ring-edge star have opposite induced orientations. For a shared face between adjacent ring-edge stars, deletion of the first vertex from \((r_{i-1},r_i,x,y)\) and of the second from \((r_i,r_{i+1},x,y)\) gives opposite boundary signs. These exhaust the shared-face cases.

The whole first collar is the subcomplex consisting of (3) and (15). Its other interior edge fans are also complete. Its interior edges have three types: core edges, ring edges, and valence-four edges. Core edges have the smooth complete fan (18), and ring edges have (23). At a valence-four edge, the coherent positive tetrahedron determinants make each successive quotient cone turn through an angle strictly between zero and \(\pi\). The total turn is a positive integral multiple of \(2\pi\), strictly less than \(4\pi\), hence is exactly \(2\pi\). This proves winding one and gives genuine local affine charts, not just trivial linear monodromy.

For completeness, the valence-four list is: \(\{p_j,r_i\}\) for \(0<j<L\); \(\{p_L,r_i\}\) for \(i=1,2,4,5\); \(\{p_0,r_i\}\) for \(i=0,1,3,4\); and \(\{b_2,r_1\},\{a_2,r_1\},\{b_{21},r_4\},\{a_6,r_4\}\). All remaining collar edges have interval links. This list follows by inspection of the six cyclic stars (3), (15), with their displayed shared exterior labels.

Consequently the entire collar interior, with its coordinate vertices omitted, has a coherent integral affine structure. Every face relation has integral coefficients summing to two, so it defines a degree-two rational monomial node parameter. The full shear compatibility follows from the common three-dimensional development. No independent toric chart at an omitted vertex is asserted or needed for this affine statement.

The displayed collar has

\[
f=(L+11,7L+36,12L+44,6L+18),
\]

sixteen boundary triangles and \(7L+12\) interior edges. These formulas follow from adjoining the eighteen exterior tetrahedra with the identifications in the incidence table. Exact determinant and winding calculations at \(L=1,2,3,10,100\) support the formulas and the general argument; the complete-fan and valence-four arguments prove the all-length assertion.

The alternative core itself also has positive toric smoothing orders. Give its ring vertices heights

\[
(h(r_0),\ldots,h(r_5))=(4,4,7,4,4,7),
\qquad h(p_j)=j^2.
\tag{24}
\]

Writing \((Ah)_i=h(r_{i-1})+h(r_{i+1})-a_i h(r_i)\), one obtains

\[
Ah=(3,3,8,15,3,1)>0.
\]

The bend on \(F_{j,i}\) is again two, while on \(G_{j,i}\) it is

\[
(Ah)_i+(2-a_i)j(j+1)>0,
\tag{25}
\]

because every \(a_i\le2\). Thus the core matching (20) has the same actual normal toric-degeneration realization as the earlier core. Equations (24)–(25) do not claim that these heights extend positively over all exterior tetrahedra in the collar.

## Limit

The old per-block argument succeeds because every cyclic summand contains a complete graph with more than eight vertices. The repeated flag region admits the explicit primitive integral development above instead. Even its fixed first exterior collar can be matched at the level of affine charts and rational node monomials for arbitrary length.

An increasing-charge obstruction for this family would therefore need an additional condition beyond that local affine compatibility. The remaining possibilities include positive smoothing orders and algebraic gluing across the full collar, the farther exterior, or a global Cartier-relation obstruction. No positive lower bound increasing with \(L\), no global Calabi–Yau smoothing, and no forced Picard-rank conclusion are obtained from the tube calculation alone.
