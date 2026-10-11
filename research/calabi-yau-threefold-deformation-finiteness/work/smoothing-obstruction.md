# A projective smoothing obstruction

Date: 2026-10-12. Status: a derived obstruction assembled from the local and compatibility arguments below; the new proof awaits independent review.

## Result

Let \(K_r\) be the exact lexicographic connected sum of four boundaries of cyclic four-polytopes on twelve vertices and \(r\) such boundaries on eleven vertices, as implemented in [section-ring-calculation.py](section-ring-calculation.py). Put

\[
Z_r=\operatorname{Proj}\mathbf C[K_r].
\]

The argument gives

\[
\boxed{Z_r\text{ projectively smoothable}\quad\Longrightarrow\quad r\le8.}
\tag{1}
\]

It applies to algebraic projective smoothings and, as an existence obstruction, to analytic or formal projective smoothings. It does not require Picard number one on the smooth fiber, equal local smoothing orders, a toric model at a coordinate vertex, or a prescribed toric model for the whole degeneration. It does not construct a smoothing for any \(0\le r\le8\).

The proof is that every smoothing supplies an effective curve cycle of hyperplane degree twelve, while each of the \(4+r\) retained cyclic blocks requires a positive part of that cycle in its own interior. Their interiors are disjoint.

## Input

The ingredients and their complete arguments are recorded separately.

* [smoothing-picard.md](smoothing-picard.md#extension-of-the-polarization) proves extension and relative very ampleness of the original hyperplane bundle \(H\).
* [smoothing-chern.md](smoothing-chern.md#hyperplane-budget) proves that a general hyperplane section has total local Milnor Euler charge \(c_2H=12\). Its local nonnegativity argument applies to algebraic smoothings.
* [smoothing-zero-local.md](smoothing-zero-local.md) proves that a polygon-cone \(E_n\) smoothing has \(b_2\ge1\), and that zero Euler charge in the algebraic case forces a full-boundary toric monomial germ. This removes the remaining \((b_1,b_2)=(1,0)\) case in the earlier Chern note.
* [smoothing-log-section.md](smoothing-log-section.md) spreads the zero-charge toric germ to a marked model at the algebraic generic point of a coordinate edge, after a finite extension of its function field.
* [smoothing-node-parameter.md](smoothing-node-parameter.md) constructs the intrinsic rational node parameter, identifies its toric wall valuation and proves its joint product identity, including for unequal positive orders in the base parameter.
* [smoothing-zero-affine.md](smoothing-zero-affine.md#edge-calculation) proves that the resulting identity cancels the full three-dimensional affine shear. Its previously conditional coefficient identification is supplied by the preceding node-parameter note.
* [smoothing-block.md](smoothing-block.md) proves the required retained-block topology and complete-graph property for the actual connected-sum code, for all \(r\).

The following argument supplies the effective-cycle interpretation, the disjoint count, and the scope reduction.

## Effective charge cycle

Begin with an algebraic projective smoothing over a smooth pointed curve with parameter \(t\). For every coordinate double plane \(D\simeq\mathbf P^2\), the intrinsic leading node parameter is a nonzero rational section

\[
q_D\in H^0_{\mathrm{rat}}(D,\mathcal O_D(2)),
\]

regular away from its three coordinate lines. Write its divisor as

\[
\operatorname{div}(q_D)=\sum_{e\subset D}a_{D,e}e+C_D,
\qquad C_D\ge0,
\tag{2}
\]

where \(C_D\) has no coordinate-line component. The integers \(a_{D,e}\) can have either sign, while

\[
\deg C_D=2-\sum_{e\subset D}a_{D,e}\ge0.
\tag{3}
\]

For every coordinate edge \(e\), let \(\mu_e\) be the Euler characteristic of the local Milnor fiber of a general surface slice transverse to \(e\). The central slice is the cone over the polygonal link of \(e\). Algebraic stratification makes this value constant on a nonempty open subset of \(e\), and local nonnegativity gives \(\mu_e\in\mathbf Z_{\ge0}\).

Define the curve cycle on \(Z_r\)

\[
\Gamma=\sum_D C_D+\sum_e\mu_e[e].
\tag{4}
\]

It is effective. Distinct double planes meet only in coordinate strata, so a non-coordinate irreducible component of a residual cycle belongs to exactly one \(D\). Thus (4) counts each such component once. Coordinate vertices do not contribute a curve component.

Choose a general relative hyperplane whose central member avoids the coordinate vertices and all finitely many exceptional points on the curve strata. Require it also to meet the residual curves transversely at their smooth general points and to avoid their intersections with coordinate lines and with each other. These are open conditions on the hyperplane. Its nearby surface is smooth after shrinking the base.

At a point of \(D^\circ\) away from \(C_D\), the local equation is an ordinary node smoothing \(uv=t^m\cdot\text{unit}\), with Euler characteristic zero. At a general point of a component of \(C_D\) of multiplicity \(d\), its transverse surface equation is

\[
uv=t^m h(z,t),\qquad \operatorname{ord}_{z=0}h(z,0)=d.
\]

Projection to a small \(z\)-disk has annular fibers except at the \(d\) simple zeros of \(h(z,t)\). Each exceptional fiber has Euler characteristic one. Thus its local Euler charge is exactly \(d\), as proved in the node-parameter note. At the general hyperplane intersection with a coordinate edge, the charge is \(\mu_e\). All remaining singular points of the central hyperplane section have zero charge. Consequently its local Euler budget is precisely

\[
H\cdot\Gamma
=\sum_D\deg C_D+\sum_e\mu_e
=12.
\tag{5}
\]

This identifies an actual effective cycle of degree twelve. It is stronger than merely knowing a finite nonnegative sum for one chosen surface slice, because its components can now be assigned to disjoint block interiors.

## Block assignment

Write \(B_0,\ldots,B_{N-1}\), where \(N=4+r\), for the retained subcomplexes of the original cyclic blocks in \(K_r\). A triangle \(\tau\) corresponds to a coordinate double plane \(D_\tau\), and an edge of \(K_r\) to the coordinate edge with the same label.

For each block define its assigned charge

\[
Q_j=
\sum_{\operatorname{relint}(\tau)\subset\operatorname{int}(B_j)}
\deg C_{D_\tau}
+\sum_{\operatorname{relint}(e)\subset\operatorname{int}(B_j)}\mu_e.
\tag{6}
\]

Only combinatorial strata in the block interior are assigned. In particular, no charge supported on a shared neck face or neck edge is assigned to both sides. The retained balls have pairwise disjoint interiors, so each summand on the right side of (6) occurs for at most one block. Equations (4)–(5) give

\[
Q_j\in\mathbf Z_{\ge0},\qquad \sum_{j=0}^{N-1}Q_j\le12.
\tag{7}
\]

Suppose that \(Q_j=0\). Every interior double plane has \(C_D=0\), and every interior coordinate edge has \(\mu_e=0\). Hence the node parameters on those double planes are homogeneous coordinate monomials of total degree two. On an interior edge, the zero-charge classification and the generic marked toric model give a smooth complete two-dimensional fan with primitive cyclic rays

\[
v_{i-1}+v_{i+1}=a_i v_i.
\tag{8}
\]

The node-parameter calculation identifies \(a_i\) with the corresponding valuation in (2). If \(c_i(w)\) is the lowest transverse coefficient along the edge with coordinate \(w\), then

\[
\prod_i c_i(w)^{\langle\ell,v_i\rangle}=1
\qquad(\ell\in(\mathbf Z^2)^*).
\tag{9}
\]

Since the residual cycles vanish, \(c_i(w)=\gamma_iw^{b_i}\). Taking valuations of (9) at an endpoint yields

\[
\sum_i b_i v_i=0.
\tag{10}
\]

Equation (3), with zero residual degree, defines consistent integral affine transitions across every interior triangular face. Equations (8)–(10) supply their complete three-dimensional compatibility around each interior edge, including the tangent shear. Thus the open ball \(\operatorname{int}(B_j)\), with its finitely many interior vertices removed, has an integral affine structure with every retained tetrahedron a unit lattice simplex.

No toric model at a removed vertex is used. The punctured open ball is simply connected, so its developing map is affine on each tetrahedron. Its extensions to their closures agree across faces and, by connectedness of the relevant face links in a ball, at all shared edges and vertices. After normalizing one tetrahedron, all developed vertices lie in \(\mathbf Z^3\), and every developed edge displacement is primitive.

Every retained block contains all the edges of a complete graph on \(n=11\) or \(12\) vertices. Two of their developed integral positions must coincide modulo \(2\mathbf Z^3\), since there are only eight residue classes. The edge joining that pair would have displacement divisible by two, contradicting primitivity. Therefore

\[
Q_j\ge1\qquad\text{for every }j.
\tag{11}
\]

Combining (7) and (11) gives \(4+r=N\le12\), proving (1).

## Actual block topology

For clarity, the block input concerns the exact code rather than an arbitrary connected sum presentation. In a block of size \(n\), let

\[
F=\{0,1,2,3\},\qquad G=\{0,1,2,n-1\}.
\]

These are its only facets containing \(\{0,1,2\}\). The connected-sum rule preserves exactly two active global facets containing that triangle. Its lexicographic choice removes the one with the smaller fourth label, while the incoming block replaces it with its local \(G\), whose fourth label is new and larger. It follows inductively that blocks \(0,\ldots,N-3\) lose exactly \(F,G\), and the last two lose only \(F\).

The union of \(F,G\) is a tetrahedral ball because they share a full face. The complement of its interior in the original polytopal three-sphere is a closed PL three-ball, as is the complement of a single tetrahedron. Every original edge belongs to at least three tetrahedra, so deleting at most two preserves every edge. The cyclic sphere is two-neighborly, giving the required complete graph. The details, including uniqueness of interior assignment, are in [smoothing-block.md](smoothing-block.md).

The graph of the performed attachments is a path, but it is not the entire final intersection pattern: the last two blocks also share the triangle \(\{0,1,2\}\). The proof uses the established ball topology and disjoint interiors, and includes this additional boundary intersection.

## Analytic and formal scope

The argument using toric classification is applied only to an algebraic family of finite type. This still gives the projective smoothability obstruction in (1).

First, \(Z_r\) is Gorenstein with \(\omega_{Z_r}\simeq\mathcal O_{Z_r}\) and \(H^1(\mathcal O_{Z_r})=H^2(\mathcal O_{Z_r})=0\). A flat smoothing is relatively Gorenstein near its central fiber. Its relative dualizing line bundle lifts the trivial central line bundle. The same unique formal line-bundle lifting used for the hyperplane bundle makes this relative dualizing bundle formally trivial. Equivalently, cohomology and base change using \(H^1(\omega_{Z_r})=0\) lifts its constant central section; the resulting evaluation map is an isomorphism after shrinking the base. Upper semicontinuity gives \(H^1(\mathcal O)=H^2(\mathcal O)=0\) on the smooth nearby fibers. Hence any such projective smoothing has strict Calabi–Yau nearby fibers, without adding that condition separately.

Next, the original \(H\) extends uniquely over a projective formal smoothing. The vanishing \(H^1(Z_r,H)=0\) lifts its sections, and they give the original embedding on the central fiber and a relative closed immersion. For an analytic projective smoothing one may first pass to its formal completion. Formal GAGA for the projective family produces the same formal embedded deformation. Thus either kind of smoothing supplies a \(\mathbf C[[t]]\)-valued point of the finite-type Hilbert scheme for the original embedding, with central value \([Z_r]\) and smooth generic fiber.

It follows that \([Z_r]\) is in the Zariski closure of the open locus parametrizing smooth fibers. Algebraic curve selection in that Hilbert scheme gives an algebraic curve through \([Z_r]\) meeting the smooth locus. After normalization at the central point, its universal family is an algebraic projective smoothing of precisely \(Z_r\), to which (1) applies. Its nearby fibers are Calabi–Yau by the preceding paragraph.

This reduction replaces a hypothetical analytic or formal smoothing by some algebraic smoothing. It does not claim to algebraize its original arc or any of its local toric witnesses. Consequently \(r\ge9\) excludes projective smoothability in all three senses. The result rules out the proposed unbounded Stanley–Reisner family as a source of projective Calabi–Yau smoothings; it does not settle the original finiteness question by itself.
