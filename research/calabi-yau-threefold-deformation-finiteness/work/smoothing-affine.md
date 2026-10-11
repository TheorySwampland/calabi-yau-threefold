# An affine monodromy obstruction to a toric degeneration

The subsequent [projective smoothing obstruction](smoothing-obstruction.md) proves \(r\le8\) without the global toric-degeneration hypothesis, using the marked node-parameter and effective-cycle arguments. The original restricted proof below is retained as an input and comparison.

Date: 2026-10-12. Status: an exploration proof within the Gross–Siebert toric-degeneration subclass. It does not prove unrestricted projective nonsmoothability. The argument is new in this unit and remains subject to independent review.

## Result

Let

\[
K_r=C_{12}\#C_{12}\#C_{12}\#C_{12}\#(C_{11})^{\#r},
\qquad Z_r=\operatorname{Proj}\mathbf C[K_r],
\]

with the lexicographic gluing of [section-ring-calculation.py](section-ring-calculation.py). If \(r\ge9\), then \(Z_r\), with its coordinate toric strata, cannot be the central fiber of a polarized toric degeneration in the sense of Gross–Siebert, with the extended polarization restricting to \(\mathcal O(1)\).

More intrinsically, \(K_r\) admits no positive integral affine manifold structure with toric polyhedral decomposition whose maximal cells are the standard unimodular tetrahedra when \(r\ge9\). No simplicity assumption is needed. The restriction to \(\mathcal O(1)\) is automatic for a projective smoothing by [smoothing-picard.md](smoothing-picard.md).

The proof has two ingredients. Positivity gives nonnegative integer coefficients \(n_\tau\), one for each triangle, with

\[
\sum_{\tau\in K_r^{(2)}}n_\tau
=12f_0(K_r)-2f_3(K_r)=12.
\tag{1}
\]

Each of the \(4+r\) cyclic-polytope blocks requires a positive coefficient on a triangle in its own interior. Their interiors are disjoint, forcing \(4+r\le12\).

## Framework

The intrinsic argument has three explicit premises:

* The unit tetrahedra of \(K_r\) form a toric polyhedral decomposition of an integral affine manifold with singularities, regular near every vertex. The incident tangent cones give complete fans, and the quotient fans at opposite endpoints of an edge identify along that edge.
* The monodromy coefficients for every flag consisting of an edge inside a triangle are nonnegative integers, in the orientation specified below.
* The affine structure extends across every barycentric discriminant segment whose coefficient is zero, with the minimal discriminant consisting of the remaining segments.

These premises are not inferred from a Stanley–Reisner central fiber alone. The extra degeneration hypothesis below requires toric local models outside a relative codimension-at-least-two subset that contains no toric stratum. It therefore controls neighborhoods of all zero-dimensional coordinate strata as well.

The precise external input is [Gross–Siebert, *Mirror Symmetry via Logarithmic Degeneration Data I*](https://arxiv.org/pdf/math/0309070): Definition 4.1 specifies toric degenerations; §4.2 constructs the polarized intersection complex; Proposition 4.20, Proposition 4.19 and Proposition 1.55 imply positivity of that complex. Definition 1.35 and the paragraph preceding Definition 1.37, printed pp. 27–28, construct the complete quotient fans and identify them canonically under passage from a vertex to an edge. Section 1.5, printed p. 41, identifies the minimal discriminant by the nonzero coefficients attached to flags consisting of an edge inside a codimension-one cell.

The extension statement here is stronger than trivial linear holonomy. Proposition 1.27, printed p. 23, constructs an actual affine extension across the zero-holonomy locus. The proof of Proposition 1.50 on printed p. 36 invokes Proposition 1.29 to pass from trivial linear holonomy to trivial full affine holonomy. Remark 4.22 on printed p. 119 explicitly applies this extension when a flag coefficient is zero. These statements justify removing the zero-coefficient discriminant segments in the parity argument.

Here the intersection complex, rather than the dual intersection complex, is the relevant object. Its maximal cells are the moment polytopes of \((\mathbf P^3,\mathcal O(1))\), hence unit tetrahedra, and its underlying triangulation is \(K_r\). The integral affine structure is regular near every vertex. The tangent cones of the incident tetrahedra therefore form a smooth complete three-dimensional fan. Quotienting along an edge produces a smooth complete two-dimensional fan.

There is no obstruction from the separate vertex links. They are stacked two-spheres, and repeated toric blowups at fixed points realize each as a smooth projective complete fan; see [section-ring-local.md](section-ring-local.md). The obstruction below concerns compatibility of these fans across the whole complex.

## Monodromy identity

Let \(K\) be a triangulated three-sphere with an integral affine structure of the preceding type. Fix a triangle \(\tau=\{i,j,k\}\), with adjacent tetrahedra \(\tau\cup\{a\}\) and \(\tau\cup\{b\}\). Write \(u_{vw}\) for the primitive tangent vector at \(v\) toward its neighboring vertex \(w\). Smoothness gives wall relations

\[
u_{ia}+u_{ib}=a_{\tau,j}u_{ij}+a_{\tau,k}u_{ik},
\tag{2}
\]

and the corresponding relations at \(j\) and \(k\). The notation is consistent: after quotienting by the tangent line of the edge \(\{i,j\}\), the coefficient of the ray toward \(k\) is the same whether the quotient fan is read at \(i\) or \(j\). This follows from the toric polyhedral compatibility along that edge. Thus there are three well-defined integers \(a_{\tau,i},a_{\tau,j},a_{\tau,k}\).

Set

\[
n_\tau=2-a_{\tau,i}-a_{\tau,j}-a_{\tau,k}.
\tag{3}
\]

This is the monodromy coefficient for every flag \(e\subset\tau\), where \(e\) is an edge of \(\tau\). To see the formula, transport tangent vectors from \(j\) to \(i\) through the tetrahedron containing \(a\):

\[
u_{ji}\mapsto-u_{ij},\quad
u_{jk}\mapsto u_{ik}-u_{ij},\quad
u_{ja}\mapsto u_{ia}-u_{ij}.
\]

The relation at \(j\) then transports \(u_{jb}\) to

\[
-u_{ia}+(1-a_{\tau,i}-a_{\tau,k})u_{ij}
+a_{\tau,k}u_{ik}.
\]

Transport through the tetrahedron containing \(b\) instead gives

\[
u_{ib}-u_{ij}
=-u_{ia}+(a_{\tau,j}-1)u_{ij}
+a_{\tau,k}u_{ik}.
\]

Their difference is \(n_\tau u_{ij}\). With the orientation in the Gross–Siebert positivity convention, this is a nonnegative multiple precisely when \(n_\tau\ge0\). For example, the boundary of a four-simplex has every \(a_{\tau,v}=-1\), giving \(n_\tau=5\), consistent with the coordinate-hyperplane quintic degeneration. Relabeling proves independence of the chosen edge in \(\tau\).

Fix an edge \(e\) of valence \(m_e\). The quotient fan along \(e\) has \(m_e\) rays, indexed by the triangles \(\tau\supset e\). For its smooth complete toric surface \(S_e\), the invariant divisor indexed by \(\tau\) has self-intersection \(-a_{\tau,\tau\setminus e}\). Since \(S_e\) is rational, Noether's formula and its toric orbit decomposition give

\[
K_{S_e}^2+c_2(S_e)=12,\qquad
c_2(S_e)=m_e,\qquad
K_{S_e}^2=2m_e-\sum_{\tau\supset e}a_{\tau,\tau\setminus e}.
\]

Therefore

\[
\sum_{\tau\supset e}a_{\tau,\tau\setminus e}=3m_e-12.
\tag{4}
\]

Summing (3) over triangles and then using (4) yields

\[
\begin{aligned}
\sum_\tau n_\tau
&=2f_2-\sum_e(3m_e-12)\\
&=2f_2-18f_3+12f_1\\
&=12f_0-2f_3.
\end{aligned}
\tag{5}
\]

Here \(\sum_em_e=6f_3\), \(f_2=2f_3\), and \(f_1=f_0+f_3\). For \(K_r\), the right side is \(12(36+7r)-2(210+42r)=12\). This is also the previously computed \(c_2\cdot H\), but the proof of (5) uses only the affine fans and the face numbers. In particular, (5) is not an invocation of a tropical Chern-class formula with unspecified correction terms. Unit tetrahedra and unit edges are essential: they make the vectors in (2) primitive and put coefficient one on both opposite rays. For nonunit moment polytopes, this unweighted calculation is not asserted.

## Primitive-edge parity

**Lemma.** Let \(B\) be a triangulated closed three-ball inside such an integral affine complex. Suppose every triangle not contained in \(\partial B\) has zero coefficient \(n_\tau\). If the one-skeleton of \(B\) contains a complete graph on \(q\) vertices, then \(q\le8\). An interior triangle here means a triangle whose relative interior lies in \(\operatorname{Int}(B)\); its edges or vertices may lie on the boundary.

**Proof.** In the minimal barycentric discriminant, the potentially singular segments join the barycenter of an edge \(e\) to the barycenter of a triangle \(\tau\supset e\); their monodromy is determined by \(n_\tau\). Thus no discriminant remains in \(\operatorname{Int}(B)\). Segments from boundary triangles lie entirely in \(\partial B\). The open ball is simply connected and carries an ordinary integral affine structure, so it has a developing map to \(\mathbf R^3\).

Normalize this developing map on one tetrahedron to identify its vertices with the standard lattice simplex. Its restriction to the relative interior of every tetrahedron is affine and extends to that closed tetrahedron. The extensions from two tetrahedra sharing an interior triangle agree on the relative interior of that triangle and therefore on its whole closure. For any face of the triangulated ball, the tetrahedra containing it are connected through such shared triangles: its link is a sphere or a ball. Thus the extensions also agree at boundary edges and vertices, giving a cellwise affine map on the whole closed ball. Boundary discriminant does not affect this one-sided continuation. Starting from the normalized tetrahedron and using integral affine transitions across faces shows that all developed vertices are integral.

Consequently every vertex of \(B\) receives an integral developed position. On each tetrahedron the map is integral affine and unimodular, so the displacement of every edge is a primitive lattice vector. Injectivity of the whole developing map is unnecessary. Two vertices joined by an edge cannot have positions in the same class modulo \(2\mathbf Z^3\), since their difference would then be zero or divisible by two. A complete graph therefore requires distinct classes in \((\mathbf Z/2)^3\), which has eight elements. \(\square\)

## Application to the block

In each cyclic block, the two tetrahedra containing the local triangle \(\{0,1,2\}\) are \(\{0,1,2,3\}\) and \(\{0,1,2,n-1\}\). The lexicographic gluing identifies the three smallest labels with the common global triangle \(\{0,1,2\}\). At every stage exactly two retained tetrahedra contain that triangle. The next gluing consumes the one with the smaller fourth label and attaches a new block along its local \(\{0,1,2,3\}\), which supplies a new retained tetrahedron with larger fourth label. Thus every block is attached to at most two others, and the graph of block attachments is a path. Its two end blocks need not be the chronologically first and last blocks. In each block attached twice, the two consumed tetrahedra share \(\{0,1,2\}\).

For the two end blocks of this path, remove the single consumed tetrahedron. For every other block, remove its two consumed tetrahedra. These two tetrahedra meet in one triangle and their union is a closed three-ball. In either case, the closure of the complement in the polytopal three-sphere \(C_n\) is a triangulated three-ball, denoted \(B_\alpha\). Removing two adjacent tetrahedra also removes their common triangle from this ball, as it should. The \(B_\alpha\) cover the final complex and have pairwise disjoint topological interiors.

Every \(B_\alpha\) retains all \(n\) vertices and all \(\binom n2\) edges of \(C_n\). Indeed, cyclic four-polytopes are two-neighborly, and every edge in a simplicial three-sphere has a cycle of at least three incident tetrahedra. Deleting at most two tetrahedra cannot remove an edge. Thus its one-skeleton contains a complete graph on \(n=11\) or \(12\) vertices.

The parity lemma shows that at least one interior triangle of every \(B_\alpha\) must satisfy \(n_\tau\ne0\). Under positivity its coefficient is at least one. An interior triangle belongs to only one block, so (1) gives

\[
4+r\le\sum_\tau n_\tau=12.
\]

Therefore \(r\ge9\) is impossible in the stated class.

## Scope

The later [zero-charge analysis](smoothing-zero-local.md) classifies the transverse equality case without assuming the original toric framework. The [affine continuation](smoothing-zero-affine.md) isolates the additional marked node-parameter compatibility required to reconstruct the full three-dimensional affine charts. It proves conditional shear cancellation, but does not remove that compatibility hypothesis or extend the preceding bound to arbitrary projective smoothings.

The subsequent [modification analysis](smoothing-modification.md) gives actual projective quintic smoothings that fail the original-stratum toricity hypothesis, including after finite base change. The [metric and skeleton theorems](metric-skeleton.md) provide torus fibrations without the required identification of their affine cells with the original polarized complex. The separate [local Euler budget](smoothing-chern.md) holds without toric hypotheses, but zero-charge local smoothings at arbitrary polygonal valence prevent a purely local positivity replacement.

This excludes all sufficiently large members of the proposed family as central fibers of Gross–Siebert toric degenerations with the original component and stratum structure. It allows arbitrary positive integral thickness in local equations such as \(uv=t^m\), so it is independent of the first-order obstruction at the double plane \(012\). The monodromy coefficients \(n_\tau\) are not those thicknesses.

The argument does not exclude \(0\le r\le8\), construct a compatible affine structure for those cases, or apply to an arbitrary projective smoothing. Such a smoothing need not be toroidal near every coordinate stratum, as required by Definition 4.1. Passing to a semistable or toroidal modification can change the central components and the unit-tetrahedron decomposition; the above bound cannot simply be transferred to that changed central fiber.
