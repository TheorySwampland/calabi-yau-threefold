# Obstruction to the first stellar smoothing route

Batch-thirty-nine advance: [the intrinsic four-component family](stellar-four-component-integration.md) integrates all twelve old and 3k new vertex directions. Its generic fibre has four integral components, so the earlier sixty-component fixed complement is removed. The whole common-line germs are locally smoothable degenerate cusps for every k; componentwise Q-Gorenstein obstruction does not obstruct them. Global smoothing, irreducibility and Hodge invariants remain open. Excluded construction findings remain unused.

Batch-thirty-eight advance: [the clean intrinsic cubic calculation](stellar-cubic-obstruction-bound.md) improves the conditional bound for a smoothing of exact Γ1 to h21≤69. It does not obstruct the all-new-vertex partial family, remove its sixty fixed components or establish a bound for all longer chains. Excluded construction findings and the excluded temporary computation were not used.

Batch-thirty-seven advance: [an intrinsic all-order partial smoothing](stellar-chain-intrinsic-integration.md) integrates all 3k new-vertex directions of the repeated chain and smooths its new-vertex open region. Its general fibre retains sixty-one irreducible components, so it does not settle actual smoothability. The first-step primary quadratic system is also proved complete; higher obstruction remains separate.

Batch-thirty-six exhaustion: [the reflexive-octagon calculation](stellar-reflexive-octagon-exhaustion.md) treats all three eight-boundary-point reflexive polygons and all 576 endpoint choices. Every one of the 64 valid first-stellar lifts has the same pure rational A1 obstruction, and both specified second-edge subdivisions fail convexity. This exhausts that toric construction class without proving intrinsic nonsmoothability of the Stanley–Reisner fibre.

Date: 2026-10-16. Status: new geometric deductions with explicit proofs, pending independent mathematical review. Two concrete constructions are obstructed: a nodal unprojection starting from the known divisible-polarization smoothing, and a particular integral toric lift of the first positive stellar subdivision. Neither obstruction excludes another smoothing component of the Stanley–Reisner scheme.

Batch-thirty-four update: [the intrinsic obstruction calculation](stellar-intrinsic-obstruction-bound.md) now bounds h21 by seventy-three on every smooth Calabi–Yau smoothing component of this exact first subdivision. Actual smoothability remains open.

## Result

Let

\[
\Gamma_0=C_8*C_8,
\qquad
\Gamma_1=\operatorname{sd}_{e}(\Gamma_0),
\]

where \(e\) joins one vertex from each octagon. The seed smoothing in [the quotient construction](stanley-reisner-quotient-smoothing.md) has polarization \(H=2D\) on its smooth Calabi–Yau fiber.

* A degeneration of that polarized smooth fiber to an integral threefold with only ordinary double points, with \(H^1(\mathcal O)=H^2(\mathcal O)=0\), still has an actual Cartier square root of its polarization. It therefore cannot contain a normal Gorenstein anticanonically polarized del Pezzo surface of degree four. This excludes the usual nodal degree-four unprojection step from this smoothing component.
* There is an explicit normal integral anticanonical toric hypersurface \(X_{\mathrm{tor}}\subset\mathbf P^{16}\) which flatly degenerates to the exact scheme \(\operatorname{Proj}\mathbf C[\Gamma_1]\). It has trivial dualizing sheaf, \(H^1(\mathcal O)=H^2(\mathcal O)=0\), and Hilbert series

    \[
    \frac{1+13t+40t^2+13t^3+t^4}{(1-t)^4}.
    \]

    Nevertheless \(X_{\mathrm{tor}}\) is not smoothable. Its singular locus contains two disjoint smooth rational curves with transverse \(A_1\) singularity everywhere, and the smoothing sheaf on either curve is \(\mathcal O_{\mathbf P^1}(-4)\).

The degree is \(68\). As proved in [the class-group analysis](reducible-smoothing-class-group.md), any smooth fiber of an exact \(\Gamma_1\) smoothing would have primitive polarization modulo torsion; the total space of such a smoothing would necessarily fail to be \(\mathbf Q\)-factorial. Those statements do not imply that a smoothing exists. The nonsmoothable toric lift here also does not imply that \(\operatorname{Proj}\mathbf C[\Gamma_1]\) is nonsmoothable.

## Nodal preservation of a Cartier root

Suppose a proper flat complex one-parameter degeneration has smooth nearby fiber \(X_t\), central fiber \(X_0\) with only three-dimensional ordinary double points, and a relative line bundle \(\mathcal H\). Assume

\[
H^1(X_0,\mathcal O_{X_0})=H^2(X_0,\mathcal O_{X_0})=0.
\tag{1}
\]

The Milnor fiber of a three-dimensional ordinary double point has reduced integral cohomology only in degree three. The same assertion applies after a ramified choice of smoothing parameter. Thus the vanishing-cycle complex of this degeneration is supported at the nodes and has cohomology only in degree three. The nearby-cycle long exact sequence gives an integral isomorphism

\[
H^2(X_0,\mathbf Z)\xrightarrow{\sim}H^2(X_t,\mathbf Z).
\tag{2}
\]

Here the ordinary cohomology of a nearby proper fiber is identified with the hypercohomology of the nearby-cycle complex. No factoriality assertion about the nodes or the total space is used.

By the analytic exponential sequence, (1) identifies

\[
\operatorname{Pic}(X_0)\xrightarrow{c_1}\ H^2(X_0,\mathbf Z).
\tag{3}
\]

Analytic and algebraic line bundles agree by GAGA. If \(H_t=D_t^{\otimes k}\), pull \(c_1(D_t)\) back through (2), and let \(D_0\) be the corresponding algebraic line bundle in (3). Compatibility with the relative polarization gives

\[
H_0=D_0^{\otimes k}.
\tag{4}
\]

This is divisibility as an actual line bundle, including its possible torsion component. It is stronger than divisibility only in the free Picard lattice.

Now suppose \(E\subset X_0\) is a normal Gorenstein del Pezzo surface and

\[
H_0|_E=\omega_E^{-1},
\qquad
(-K_E)^2=r.
\tag{5}
\]

Putting \(M=D_0|_E\), equation (4) implies \(-K_E=kM\) and

\[
r=k^2M^2.
\tag{6}
\]

Consequently \(r=3\) is impossible whenever \(k>1\). If \(r=4\), the only possible nontrivial index is \(k=2\), with \(M^2=1\). This too is impossible. Indeed \(M\) is ample. Choose a sufficiently large odd integer \(n\) for which \(nM\) is very ample. A general curve \(B\in|nM|\) is smooth and avoids the finite singular locus of the normal surface. Adjunction on a neighborhood of \(B\) gives

\[
2g(B)-2=B(B+K_E)=n(n-2)M^2=n(n-2),
\]

whose right side is odd. This contradiction proves that neither degree three nor degree four in (5) is compatible with a nontrivial Cartier root of \(H_0\). The argument does not require the del Pezzo singularities to be Du Val.

In particular the seed's \(H_t=2D_t\) cannot pass through a nodal degeneration containing the degree-four center in (5). The obstruction concerns nodal degenerations retaining the specified Cartier polarization and the stated cohomology. A more singular degeneration, a different smoothing component, or a construction leaving the anticanonical unprojection format is outside its scope.

## Stellar unprojection center

The degree-four surface is forced by the standard stellar unprojection format, rather than chosen arbitrarily. Let \(R=\mathbf C[\Gamma]\), let \(e=\{u,v\}\), and put

\[
J=0:_R(x_ux_v).
\]

The stellar unprojection ring is

\[
\mathcal U=
\frac{R[w,z]}{(wz-x_ux_v,\ wJ)},
\qquad \deg w=\deg z=1.
\tag{7}
\]

The element \(z\) is regular and \(\mathcal U/(z)=\mathbf C[\operatorname{sd}_e\Gamma]\). This is the edge case of [Böhm–Papadakis, *Stellar subdivisions and Stanley–Reisner rings of Gorenstein complexes*, Theorem 1.1](https://arxiv.org/abs/0912.2151). Replacing the hyperplane \(z=0\) by \(z=t\ell\), where \(\ell\) is linear, gives for \(t\ne0\) the degree-one unprojection associated with the center ideal \((J,\ell)\subset R\), whenever the usual unprojection hypotheses hold.

If \(\operatorname{lk}_{\Gamma}(e)=C_r\), then

\[
R/J=\mathbf C[\overline e*C_r]
=\mathbf C[x_u,x_v]\otimes\mathbf C[C_r].
\]

For a regular linear form \(\ell\), the center ring has Hilbert series

\[
\operatorname{Hilb}_{R/(J,\ell)}(t)
=\frac{1+(r-2)t+t^2}{(1-t)^3}.
\tag{8}
\]

It is Gorenstein with canonical twist \(-1\). Thus a geometric deformation of this center retaining the graded Gorenstein format is an anticanonically polarized surface of degree \(r\). For the cross-edge of \(C_8*C_8\), the link is \(C_4\), so the standard normal del Pezzo center has degree four. The preceding nodal obstruction applies to an attempted first unprojection from the known quotient smoothing component.

The specialization \(z=1\) in (7) recovers \(R\) only after forgetting the standard grading. It is not a polarized projective smoothing of the stellar subdivision. Likewise, (7) does not show that every possible smoothing of the stellar scheme must preserve this unprojection format.

## Polytope of the first subdivision

Work in \(M=\mathbf Z^4\), with standard basis \(e_1,e_2,e_3,e_4\). Set

\[
P_0=
\operatorname{conv}\bigl(
([-1,1]^2\times\{0\}^2)
\cup
(\{0\}^2\times[-1,1]^2)
\bigr).
\]

Its sixteen boundary lattice points are the eight boundary lattice points of each square, and its remaining lattice point is the origin. Subdividing each square boundary into its eight primitive intervals identifies the boundary triangulation of \(P_0\) with \(\Gamma_0\).

Choose

\[
u=e_1,\qquad v=e_3,\qquad w=e_1+e_3,
\qquad P_1=\operatorname{conv}(P_0,w).
\tag{9}
\]

The point \(w\) lies beyond just one facet of \(P_0\), namely

\[
F=\operatorname{conv}(u+e_2,u-e_2,v+e_4,v-e_4),
\qquad x_1+x_3=1.
\]

That facet contains the four tetrahedra of \(\Gamma_0\) incident to the edge \(\{u,v\}\). Its boundary triangulation is the suspension of the four-cycle link of that edge. Replacing those four tetrahedra by the cone from \(w\) over this boundary gives exactly the eight tetrahedra of the stellar subdivision. All other tetrahedra are retained. Therefore \(\Gamma_1\) is a boundary triangulation of \(P_1\).

Coning this triangulation from the origin gives a unimodular triangulation of \(P_1\). For an old tetrahedron, the determinant is the product of the determinants of two consecutive primitive square-boundary pairs, hence is \(\pm1\). For each new tetrahedron, one replaces either \(u\) or \(v\) by \(w=u+v\) in a previously unimodular four-column matrix; the determinant remains \(\pm1\). Consequently

\[
P_1\cap M=\{0\}\cup\operatorname{Vert}(\Gamma_1),
\qquad |P_1\cap M|=18,
\qquad \operatorname{Vol}_{\mathbf Z}(P_1)=64-4+8=68.
\tag{10}
\]

Here \(\operatorname{Vert}(\Gamma_1)\) means its seventeen triangulation vertices, some of which are not vertices of the convex polytope.

This triangulation is coherent. The complete fan obtained by coning over \(\Gamma_0\) is the product of two smooth projective eight-ray surface fans. Inserting the ray \(w=u+v\) is a star subdivision of its two-dimensional cone \(\langle u,v\rangle\); it is the fan of the blow-up of the corresponding invariant codimension-two subvariety. It remains projective. A strictly convex rational support function on this fan, evaluated at the seventeen boundary points and at the origin, supplies the required coherent heights for the origin-star triangulation of \(P_1\).

## Dual face calculation

Use the polar convention \(\langle n,m\rangle\ge-1\). Write

\[
D_{12}=\operatorname{conv}(\pm e_1,\pm e_2),
\qquad D_{34}=\operatorname{conv}(\pm e_3,\pm e_4)
\]

in the dual lattice \(N\), reusing the standard coordinate notation. Then

\[
Q_1=P_1^\circ
=(D_{12}\times D_{34})\cap\{n_1+n_3\ge-1\}.
\tag{11}
\]

The inequality removes the single vertex \(-e_1-e_3\) of the product. Its four adjacent vertices lie on the cutting hyperplane, so no new fractional vertex is created. The remaining fifteen product vertices are all the vertices of \(Q_1\). Thus \(P_1\) is reflexive.

The new facet of \(Q_1\) is the tetrahedron with vertices

\[
a=-e_1+e_4,\quad b=-e_1-e_4,
\quad c=e_2-e_3,\quad d=-e_2-e_3.
\tag{12}
\]

Its two opposite edges

\[
E_1=[a,b],\qquad E_2=[c,d]
\tag{13}
\]

have lattice length two. Each is contained in exactly three two-dimensional faces, all triangles:

\[
\begin{array}{c|c}
\text{edge}&\text{third vertex of the three triangles}\\ \hline
E_1&c,\ d,\ f=-e_1+e_3\\
E_2&a,\ b,\ g=e_1-e_3.
\end{array}
\tag{14}
\]

Indeed two triangles are faces of the new tetrahedron, and the third is the truncated old diamond face in the corresponding product factor. This also accounts for every two-face through the edge.

For \(E_1\), put \(m=-e_1\) and \(\delta=e_4\). Its endpoints are \(m+\delta,m-\delta\). For each \(z\in\{c,d,f\}\), the vectors

\[
m,\delta,z
\]

form a basis of the saturated rank-three lattice in their real span: a maximal coordinate minor has absolute value one. In this basis the cone over the corresponding triangle is

\[
\operatorname{cone}(m+\delta,m-\delta)\times\mathbf R_{\ge0}z.
\]

The first factor is the standard two-dimensional \(A_1\) cone. The same calculation for \(E_2\), with \(m=-e_3\), \(\delta=e_2\), proves the identical assertion. Therefore the ambient four-dimensional toric variety has transverse surface \(A_1\) singularity over each edge orbit, and near each adjacent one-dimensional orbit it is locally

\[
(\text{surface }A_1)\times\mathbf A^1\times\mathbf G_m.
\tag{15}
\]

There is no increase in the transverse singularity at these one-dimensional orbits.

## Rational singular curve

Let \(V_{P_1}\) be the projective toric variety of the Ehrhart ring of \(P_1\). Its fan consists of cones over faces of \(Q_1\). Reflexivity gives

\[
\mathcal O_{V_{P_1}}(1)=\omega_{V_{P_1}}^{-1}.
\]

Let \(X_{\mathrm{tor}}\) be a general member of this complete anticanonical linear system. It is normal and integral by toric nondegeneracy and Bertini, and adjunction gives \(\omega_{X_{\mathrm{tor}}}\simeq\mathcal O_{X_{\mathrm{tor}}}\). The toric vanishing of higher cohomology of \(\mathcal O_{V_{P_1}}\), duality, and the hyperplane exact sequence give

\[
H^1(X_{\mathrm{tor}},\mathcal O)=H^2(X_{\mathrm{tor}},\mathcal O)=0.
\]

Write \(S_i\) for the orbit-closure surface corresponding to the cone over \(E_i\). The Newton faces governing the curves \(C_i=X_{\mathrm{tor}}\cap S_i\) are

\[
F_1=\operatorname{conv}(w,u+e_2,u-e_2),
\qquad
F_2=\operatorname{conv}(w,v+e_4,v-e_4).
\tag{16}
\]

For example the equations dual to \(a,b\) are \(x_1=1\) and \(x_4=0\), giving exactly \(F_1\). In its affine lattice this triangle has coordinates

\[
(1,0),\quad(-1,0),\quad(0,1).
\]

Its area is one, it has four boundary lattice points, and it has no interior lattice point. More explicitly its general torus polynomial is

\[
\alpha s+\beta s^{-1}+\gamma t+\delta,
\qquad \gamma\ne0,
\]

so the torus curve is a rational irreducible curve parametrized by \(s\). A general nondegenerate section has smooth compactification \(C_i\simeq\mathbf P^1\).

A general anticanonical section avoids every toric fixed point: its coefficient at the corresponding vertex monomial is nonzero. At an adjacent one-dimensional orbit, it cuts the smooth factors of (15) transversely; the roots of the corresponding edge polynomial are simple. Hence along the entire compact curve \(C_i\), the analytic singularity of \(X_{\mathrm{tor}}\) is a surface \(A_1\) singularity times a smooth curve. There are no exceptional points with a larger transverse singularity on either \(C_i\).

The two opposite edges \(E_1,E_2\) have only the new tetrahedral facet as their smallest common face. Thus \(S_1\cap S_2\) is a toric fixed point, which the hypersurface avoids. The curves \(C_1,C_2\) are disjoint. Other singularities of the hypersurface, if present, lie away from these curves and are immaterial to the following obstruction.

## Smoothing sheaf and all-order obstruction

We use the following local-to-global fact. Suppose a Gorenstein threefold \(X\), with \(\omega_X\simeq\mathcal O_X\), has a smooth complete curve \(C\) along which its analytic singularity is everywhere a surface \(A_1\) times a smooth curve, with no enhanced singularities. Then

\[
\mathcal T^1_X|_C
\simeq\omega_C^{\otimes2},
\qquad
\mathcal T^1_X=\mathcal Ext^1(\Omega_X,\mathcal O_X).
\tag{17}
\]

To see this, let \(E=(I_C/I_C^2)^\vee\), the rank-three normal-coordinate bundle of the transverse quadratic tangent cone. Write its nondegenerate quadratic equation as a form with values in a line bundle \(L\):

\[
q\in H^0(C,\operatorname{Sym}^2E^\vee\otimes L).
\]

The nondegenerate form identifies \(E\simeq E^\vee\otimes L\), and therefore

\[
(\det E)^2\simeq L^3.
\tag{18}
\]

The hypersurface adjunction calculation, applied in the local smooth ambient neighborhoods and glued along \(C\), gives

\[
\omega_X|_C\simeq\omega_C\otimes(\det E)^{-1}\otimes L.
\]

Its left side is trivial, so \(\det E\simeq\omega_C\otimes L\). Substitution in (18) gives \(L\simeq\omega_C^2\). Finally the Jacobian ideal of a nondegenerate transverse quadratic form is the ideal of \(C\); the hypersurface deformation calculation consequently identifies \(\mathcal T^1_X|_C\) with \(L\). This proves (17).

For \(C\simeq\mathbf P^1\) this sheaf is \(\mathcal O_{\mathbf P^1}(-4)\), so it has no global section. The resulting obstruction is not restricted to first-order deformations. In a deformation over a formal disk, take local transverse Morse normal forms near \(C\). If the deformation has no smoothing term modulo \(t^n\), the coefficient of its first possible smoothing term at order \(t^n\) transforms on overlaps as a section of the central \(\mathcal T^1_X|_C\). Changes of coordinates and multiplication of the local defining equations only give its usual line-bundle transition maps at that first order. Its vanishing makes the deformation locally trivial as a family of transverse singularities modulo \(t^{n+1}\). Starting with \(n=1\), induction shows that the singular curve persists at every order.

Equivalently, any first nonzero order of a smoothing would supply a nonzero section of (17), which is impossible. A smoothing over an algebraic or analytic curve would have such a finite first order after completing the base, so it too is excluded. Local triviality here permits deformation of the curve and its neighborhood; it means that the transverse \(A_1\) singularity persists.

Applying this argument to either \(C_1\) or \(C_2\) proves

\[
\boxed{X_{\mathrm{tor}}\text{ is not smoothable}.}
\tag{19}
\]

## Exact Stanley–Reisner degeneration

The coherent unimodular origin-star triangulation of \(P_1\) gives a squarefree toric initial ideal. The corresponding degeneration of the Ehrhart ring has special ring

\[
\mathbf C[\{0\}*\Gamma_1]
=\mathbf C[\Gamma_1][x_0].
\tag{20}
\]

Unimodularity also implies that the Ehrhart ring is generated in degree one. Hence this is an embedded flat degeneration of \(V_{P_1}\subset\mathbf P^{17}\).

Choose a relative hyperplane whose special equation is \(x_0=0\) and whose general equation is a general anticanonical section of the toric fiber. The variable \(x_0\) is regular in (20); the hyperplane family is therefore flat after restricting near the special parameter. Its exact special ring is \(\mathbf C[\Gamma_1]\). Eliminating the hyperplane coordinate gives the family in \(\mathbf P^{16}\).

For an edge stellar subdivision the Hilbert numerator changes by \(t\) times the numerator of the link. Here the link is \(C_4\), with numerator \(1+2t+t^2\). Thus

\[
\begin{aligned}
h_{\Gamma_1}(t)
&=(1+12t+38t^2+12t^3+t^4)+t(1+2t+t^2)\\
&=1+13t+40t^2+13t^3+t^4.
\end{aligned}
\]

This agrees with degree \(68\) in (10). It establishes an actual integral projective lift of the exact stellar scheme, but the lift is singular and cannot be deformed further to a smooth threefold.

## Scope

The first obstruction prevents starting the usual nodal anticanonical degree-four unprojection from the known \(H=2D\) smoothing component of the octagon join. The second obstruction exhibits and rules out one natural toric integral lift of the first subdivision. It is possible for the Stanley–Reisner point to lie on several Hilbert-scheme components; a component containing this nonsmoothable toric lift need not contain any smooth point, while a different component might.

Consequently no positive stellar subdivision has been proved smoothable or nonsmoothable here. The remaining target is an actual smooth component, with its Picard rank and Euler characteristic computed independently. The primitive rank-one construction problem and the unrestricted Calabi–Yau threefold Hodge boundedness problem remain open.
