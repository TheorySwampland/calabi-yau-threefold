# Lens-space reconstruction and its missing affine input

Date: 2026-10-28. Status: an explicit compact order-five example, a conditional reconstruction criterion, and a structural toric-ambient obstruction. The deductions await independent review. No construction with unbounded covering order is obtained.

## Result

The lens-space approach has an exact algebraic route once the required integral-affine data exist. Let \(B=L(m,q)\) carry a compact polarized positive/simple tropical three-manifold structure with the standard smooth three-dimensional local models. Gross–Siebert reconstruction then produces a smooth projective strict CY3 \(X\) together with a connected finite étale cyclic cover of degree \(m\). Consequently

\[
H_1(X,\mathbf Z)\twoheadrightarrow\mathbf Z/m,
\qquad
m\mid\lvert H_1(X,\mathbf Z)\rvert.
\tag{1}
\]

The second statement uses strictness: \(b_1(X)=2h^1(X,\mathcal O_X)=0\), so its finitely generated first homology is finite. Thus such tropical data for unbounded \(m\) would give infinitely many smooth projective deformation classes. Equality of the fundamental groups of \(X\) and \(B\) is not required.

There is an actual compact benchmark with \(m=5\): the cyclic coordinate-permutation quotient of a Dwork quintic pencil has smooth strict projective fibers with fundamental group \(\mathbf Z/5\) and central dual complex \(L(5,2)\).

There is also a uniform obstruction to extending that construction within one ambient description. A cyclic group acting freely on the boundary dual complex of a four-dimensional toric variety has order at most twelve. This holds while varying the ambient toric variety. Therefore an unbounded lens-space construction cannot consist of such global toric-boundary quotients.

The remaining missing input is a sequence of globally compatible positive/simple integral-affine lens spaces with an integral strictly convex multivalued piecewise-linear polarization. A topological lens space, an arbitrary triangulation, or a compactified topological torus bundle does not provide that input.

## Reconstruction hypothesis

The precise source package is as follows.

* [Gross–Siebert, *Mirror Symmetry via Logarithmic Degeneration Data I*, arXiv:math/0309070v3](https://arxiv.org/pdf/math/0309070v3): Theorem 5.4 constructs positive log CY spaces from positive/simple affine data and lifted gluing data; Theorem 2.34 locates the polarization-gluing obstruction in \(H^2(B,\mathbf C^\times)\); Proposition 2.37 computes structure-sheaf cohomology from \(B\); Theorem 2.39 identifies orientability with triviality of the dualizing sheaf.
* [Gross–Siebert, *From real affine geometry to complex geometry*, arXiv:math/0703822v3](https://arxiv.org/pdf/math/0703822v3): Theorem 1.30 constructs a formal degeneration from a locally rigid, positive, pre-polarized toric log CY pair with proper components. Simplicity implies local rigidity by Remark 1.29. Corollary 1.31 supplies projective algebraization when the central fiber is projective and \(H^1(\mathcal O)=H^2(\mathcal O)=0\).
* For smooth nearby fibers, retain the standard three-dimensional models spelled out in [Castaño-Bernard–Matessi, *Conifold transitions via affine geometry and mirror symmetry*, arXiv:1301.2930v2, Section 2.9, Theorem 2.6 and its following paragraph](https://arxiv.org/pdf/1301.2930v2): primitive focus-focus transverse monodromy on the edges of a trivalent discriminant, and the standard positive or negative model at each vertex. Their stated three-dimensional reconstruction has smooth generic fiber.

Here a polarization is a global section of the sheaf of integral multivalued piecewise-linear functions, with positive bending on the relevant quotient fans. It is not a globally single-valued convex function on the compact base. A finite toric polyhedral decomposition and compatible integral-affine vertex fans are part of the data. Positivity and simplicity constrain the local monodromy; they do not follow from a manifold triangulation.

The smoothness qualifier is retained deliberately. [Felten–Filip–Ruddat, *Smoothing toroidal crossing spaces*, arXiv:1908.11235v2, Theorem 1.7 and Definition 6.7](https://arxiv.org/pdf/1908.11235v2) applies to broader toroidal crossing data with a simple log section, but its general conclusion permits terminal orbifold singularities. Standard local simplices give smooth nearby models; Proposition 6.9 and Proposition 6.10 explain this for normal crossing spaces. An arbitrary application of the broader theorem therefore does not establish membership in the problem's smooth class.

## Why lens topology supplies projectivity and strictness

For an oriented lens space,

\[
H_1(B,\mathbf Z)=\mathbf Z/m,\qquad H_2(B,\mathbf Z)=0,
\qquad H^1(B,\mathbf C)=H^2(B,\mathbf C)=0.
\tag{2}
\]

Since \(\mathbf C^\times\) is divisible, the universal coefficient theorem gives

\[
H^2(B,\mathbf C^\times)
\simeq\operatorname{Hom}(H_2(B,\mathbf Z),\mathbf C^\times)=0.
\tag{3}
\]

Thus, once an integral strictly convex multivalued polarization and positive/simple affine data have actually been supplied, the separate obstruction to gluing the component polarizations vanishes. The central log CY space \(X_0\) is projective. The cohomology and orientation statements in the first source give

\[
H^1(X_0,\mathcal O_{X_0})=H^2(X_0,\mathcal O_{X_0})=0,
\qquad \omega_{X_0}\simeq\mathcal O_{X_0}.
\tag{4}
\]

Apply the projective reconstruction result, with no horizontal boundary. Its standard local models make the nearby fibers smooth. The relative CY structure, together with upper semicontinuity applied to (4), gives \(K_X\simeq\mathcal O_X\) and the required intermediate coherent-cohomology vanishings. An ample central line bundle extends through the formal deformation because its obstruction group is \(H^2(\mathcal O)=0\); projective algebraization and spreading give actual complex projective smooth fibers.

Equations (2)–(4) hold more generally for any oriented spherical spaceform. These topological vanishings remove downstream obstructions, but do not construct the global affine polarization that precedes them.

## The cyclic cover survives algebraically

Let

\[
p:\widetilde B=S^3\longrightarrow B=L(m,q)
\]

be the universal topological cover. Pull back the affine charts, the toric decomposition, and the chosen gluing data. The resulting central-fiber map

\[
\widetilde X_0\longrightarrow X_0
\tag{5}
\]

is finite étale of degree \(m\), with its cyclic deck action. Locally on the affine base it is a disjoint union of identical toric charts, so étaleness includes the singular strata of the central fiber. This construction is used explicitly for the orientation double cover in the proof of Gross–Siebert I, Theorem 2.39; the same local argument works for any finite covering.

Finite étale covers lift uniquely through infinitesimal thickenings and algebraize over a proper deformation; the precise proper henselian statement is [Stacks Project, Lemma 58.9.1](https://stacks.math.columbia.edu/tag/0BQC). Full faithfulness also lifts the deck transformations and their relations. Apply it to the projective reconstruction, then spread the polarized family and the finite cover to obtain complex fibers

\[
\widetilde X\longrightarrow X.
\tag{6}
\]

Connectedness is retained: \(H^0(\widetilde X_0,\mathcal O)=H^0(S^3,\mathbf C)=\mathbf C\), and semicontinuity gives connected smooth nearby fibers. Thus (6) is a connected cyclic étale cover of degree \(m\). The corresponding quotient of \(\pi_1(X)\) gives (1).

This argument does not identify the smoothing with a conjectural compactified SYZ torus model. It also does not require \(\widetilde X\) to be simply connected. The first-homology quotient alone suffices for the deformation-class consequence.

## Integral polarization descends by a sum

There is a useful positive reduction for an equivariant construction upstairs.

**Proposition.** Suppose a compact polarized positive/simple integral-affine three-sphere \((\widetilde B,\widetilde{\mathcal P},\widetilde\varphi)\), with the standard smooth local models above, admits a free integral-affine action of a cyclic group \(G\) preserving \(\widetilde{\mathcal P}\). Then its quotient admits an integral strictly convex multivalued polarization. If the quotient is \(L(m,q)\), reconstruction yields (1).

**Proof.** In the additive sheaf of multivalued piecewise-linear functions, form

\[
\Phi=\sum_{g\in G}g^*\widetilde\varphi.
\tag{7}
\]

Each summand is integral and strictly convex on the same toric decomposition. Hence so is \(\Phi\), and it is \(G\)-invariant. Since the action is free, descent is local on the quotient and gives an integral multivalued polarization there. The affine local models and their positive/simple conditions also descend unchanged. Equations (2)–(6) finish the argument. \(\square\)

The quotient cells need not be embedded closed polytopes. This is permitted by [Gross–Siebert I, Section 1.3 opening, Definition 1.22 and Example 1.23(2)](https://arxiv.org/pdf/math/0309070v3): the definition allows faces of one polytope to be identified. In fact their Example 1.19 constructs an integral-affine lens space by a cyclic order-five action on a four-simplex boundary, and Example 1.23 records its quotient decomposition with one three-cell and one vertex. For the proposition, a nonidentity stabilizer of a cell would fix its canonically defined polytope barycenter, contradicting freeness. Thus the quotient map is injective on each cell interior. Vertex fan presentations descend through the local covering map, and the transverse affine submersions in Definition 1.22(5) descend from a sufficiently small neighborhood of a chosen lifted cell interior. These are the required toric compatibility conditions; embedded quotient closures are not an additional hypothesis.

The sum in (7), rather than division by \(|G|\), preserves integrality. One may reconstruct the quotient first and lift its gluing data and its deformation by (5)–(6); an additional equivariant scattering theorem is not needed for this existence argument. The proposition assumes the actual integral-affine action and compatible cells. A free orthogonal action on the underlying round sphere does not establish those hypotheses.

## An actual order-five projective degeneration

Let \(\zeta\) be a primitive fifth root of unity, and consider the pencil

\[
\mathcal Y_t:
F_t(x)=x_0x_1x_2x_3x_4-t\sum_{i=0}^4x_i^5=0
\quad\text{in }\mathbf P^4.
\tag{8}
\]

Let \(g\) cyclically permute the five coordinates. Work over

\[
S=\mathbf A^1\setminus\{t:(5t)^5=1\}.
\]

This explicit pencil gives a direct algebraic construction; no reconstruction theorem is required for its existence.

For \(t\ne0\), a point with a zero coordinate cannot be singular: some nonzero coordinate gives derivative \(-5t x_i^4\ne0\). At a potential singular point with all coordinates nonzero, the derivative equations imply

\[
x_0x_1x_2x_3x_4=5t x_i^5\quad\text{for every }i.
\]

Multiplying them gives \((5t)^5=1\). Thus every fiber over \(S\setminus\{0\}\) is smooth.

For each nonidentity power of \(g\), its fixed points in \(\mathbf P^4\) are the same five eigenlines, represented by

\[
(1,\zeta^a,\zeta^{2a},\zeta^{3a},\zeta^{4a}),
\qquad a=0,\ldots,4.
\]

At each such point the product is one and the sum of fifth powers is five. It lies in (8) only at \(t=1/5\), which was removed. Therefore \(G=\langle g\rangle\) acts freely on the entire family over \(S\), including its central fiber.

The projective quotient

\[
\mathcal X=\mathcal Y/G\longrightarrow S
\tag{9}
\]

is flat, and \(\mathcal Y\to\mathcal X\) is finite étale. A smooth quintic has trivial canonical bundle and \(H^1(\mathcal O)=H^2(\mathcal O)=0\). The coordinate five-cycle has determinant \(+1\), preserves \(F_t\), and hence preserves the residue three-form. That form descends to a nowhere-zero form on the smooth quotient; taking invariants preserves the two vanishings. Thus the smooth fibers of (9) are strict projective CY3s. Lefschetz simple connectedness of the quintic gives

\[
\pi_1(X_t)=\mathbf Z/5.
\tag{10}
\]

The natural linearization of \(\mathcal O_{\mathbf P^4}(1)\) descends over the free action to a relatively ample line bundle \(A\), and

\[
A_t^3=\frac{\mathcal O_{Y_t}(1)^3}{5}=1.
\tag{11}
\]

The central fiber upstairs is the union of the five coordinate hyperplanes. Its dual complex is the boundary of the four-simplex. The quotient central fiber has normal crossings allowing self-intersections; its generalized dual complex is the quotient of that boundary by the five-cycle.

Translate the simplex barycenter to the origin in

\[
V=\{(u_0,\ldots,u_4)\in\mathbf R^5:\textstyle\sum u_i=0\}.
\]

Equivariant radial projection identifies its boundary with \(S(V)\simeq S^3\). The real representation \(V\) is \(\mathbf C^2\) with action

\[
(z_1,z_2)\longmapsto(\zeta z_1,\zeta^2z_2).
\]

Hence the quotient dual complex is \(L(5,2)\), with the lens convention specified by this displayed action. Its affine degeneration data come from an actual projective pencil. The unsplit coordinate-hyperplane degeneration need not itself be simple/locally rigid; it is used as an actual compact lens-space degeneration, not as an unsupported application of the simple-input theorem. Felten–Filip–Ruddat's Example 1.8 explicitly distinguishes the quintic degeneration's complete-intersection-type data from local rigidity.

## Why a four-dimensional toric boundary cannot give unbounded order

**Theorem.** Let a finite cyclic group \(G\) preserve the full toric boundary of a complete four-dimensional toric variety. If its induced action on the boundary dual complex is free, then

\[
|G|\in\{1,2,3,4,5,6,8,10,12\}.
\tag{12}
\]

**Proof.** Preserving the boundary preserves its complement, the dense algebraic torus \(T\simeq(\mathbf C^\times)^4\). Every automorphism of this torus as a variety is a translation followed by an integral lattice automorphism. Thus the action has a linear-part homomorphism

\[
\rho:G\longrightarrow\operatorname{GL}_4(\mathbf Z).
\tag{13}
\]

An element in its kernel is a torus translation, which preserves every toric stratum and acts trivially on the boundary dual complex. Freeness makes the kernel trivial.

Let \(A\) be the resulting integral matrix of order \(m=|G|\). Its characteristic polynomial is a product of cyclotomic polynomials with total degree four, and the least common multiple of their indices is \(m\). The possible indices with Euler totient at most four are precisely those in (12). The only additional least-common-multiple combination within the four-dimensional degree budget is represented already by \(\Phi_3\Phi_4\), giving order twelve. This proves (12). \(\square\)

Equivalently, in the genuinely free sphere action every eigenvalue must have exact order \(m\): otherwise a nontrivial power has a fixed vector and therefore a fixed point on the fan's sphere. Its rational representation is then a sum of copies of \(\Phi_m\), so \(\phi(m)\mid4\), giving the same list.

This argument does not require a classification of four-dimensional reflexive polytopes, and its bound is unchanged by varying the ambient toric variety. Torus translations can enlarge a free action on a smooth CY hypersurface, but they are invisible on the boundary dual complex and therefore cannot increase the order of a free lens-space action on that base. The theorem is restricted to a global four-dimensional toric ambient lattice; it does not bound automorphism groups of arbitrary singular affine three-spheres.

## Fixed affine data and the remaining construction

Two elementary restrictions also prevent producing arbitrarily large covering order by repeatedly using fixed upstairs affine data.

First, a free finite action preserving a fixed finite polyhedral decomposition acts freely on its set of cells in each dimension. If a nonidentity element stabilized a cell, it would fix the image of the barycenter of its abstract polytope presentation. This barycenter is canonical under affine identifications, including when the closed cell has identified faces; see Gross–Siebert I, Definition 1.25. Consequently

\[
|G|\mid f_j(\widetilde{\mathcal P})
\quad\text{whenever }f_j(\widetilde{\mathcal P})>0.
\tag{14}
\]

Second, the branch vertices of the minimal trivalent affine discriminant are intrinsic to its affine singularity structure. If that finite set is nonempty, a free affine action permutes it freely. Therefore \(|G|\) divides its cardinality, independently of cell subdivision. The positive and negative vertex types are separately preserved by integral-affine isomorphisms, so the same divisibility applies separately to their nonzero counts. This restriction is not asserted for a discriminant consisting only of circles.

The pinned predecessor [affine smoothing obstruction](../../calabi-yau-threefold-deformation-finiteness/work/smoothing-affine.md), at input commit \(8fd695b\), already shows that locally permissible toric vertex fans can fail global positive compatibility: its prescribed unit-tetrahedron chain has total monodromy charge twelve. That calculation concerns that polarized complex. It is not a universal charge bound on all affine three-spheres or lens spaces. The pinned [metric-skeleton note](../../calabi-yau-threefold-deformation-finiteness/work/metric-skeleton.md) supplies consequences of an existing smoothing, not a reconstruction of arbitrary lens topology.

The useful unresolved target is now concrete: construct varying positive/simple integral-affine three-spheres with free cyclic actions of unbounded order, compatible finite toric decompositions, and at least one integral strictly convex multivalued polarization. The quotient polarization and the projective strict smoothing then follow by the arguments above; the cover survives and yields the homological obstruction to deformation finiteness. No theorem found in this investigation supplies that global input for arbitrary \(m\), and no general no-go beyond the stated toric-ambient and fixed-data restrictions has been proved.
