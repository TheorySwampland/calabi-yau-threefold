# Local cap extraction from a metric limit

Date: 2026-10-28. Status: exact source boundary, a proved polarization-scale reduction, and conditional seam extraction; awaiting independent review. This note does not identify arbitrary compact Calabi–Yau degenerations with analytic cap families.

## Result

The local extraction problem separates into three logically different steps: giving the metric limit an analytic structure; realizing the approaching domains in a finite analytic family; and transporting the relevant boundary face into the fixed smooth core. Even the first step does not by itself establish the latter two.

There is a useful scale on which the first step is available without any degree bound. If

\[
[\omega_i]=d_i^{-1/3}H_i,
\qquad \ell_i=d_i^{-1/6},
\]

then every pointed blow-up at a scale \(r_i\le C\ell_i\) has a subsequential limit which is a normal complex analytic space. This follows from the pointed polarized theorem, with no diameter bound at the blown-up scale. It does not apply to the entire interval \(\ell_i\ll r_i\ll1\), and does not give a finite family of cap diagrams.

A fixed metric tangent cone cannot replace a fixed analytic germ. There are infinitely many pairwise nonisomorphic isolated threefold germs carrying actual Ricci-flat metrics with the same metric tangent cone \(\mathbf C\times(\mathbf C^2/\{\pm1\})\). In particular, the line in this tangent cone is not an actual singular curve in those germs.

For the boundary marking, a smaller positive observation is available: locally uniformly convergent holomorphic base coordinates automatically converge smoothly on a fixed regular collar. A transverse level seam is consequently fixed up to ambient isotopy. Thus, once an actual analytic cap family is obtained, its seam need not require a separate metric derivative estimate.

## Exact pointed theorem and its boundary

[Donaldson–Sun, *Gromov–Hausdorff limits of Kähler manifolds and algebraic geometry, II*, Theorem 1.1](https://spiral.imperial.ac.uk/server/api/core/bitstreams/21cf19bb-b2e3-4ea9-b8bc-8848092f9150/content) applies to pointed compact Kähler–Einstein manifolds equipped with line bundles whose curvature is the metric Kähler form, with bounded Einstein constant and uniform lower volume ratios at the base point. Its conclusion is a normal analytic limit. No global volume or diameter bound occurs in this theorem. Their Theorem 1.4, asserting affine algebraicity of rescaled limits, has the stronger bounded-volume polarized-origin hypothesis and cannot be substituted here.

In the same source, Proposition 2.12 gives local maps of approaching spaces that are normalization maps onto their images. Remark 2.13 distinguishes this from local embeddings and flat deformation convergence; those stronger conclusions are not asserted there. The distinction persists in the published manuscript, §2.2, pp. 10–11. Therefore this source cannot be cited as a local cap-deformation extraction theorem.

The unpolarized isolated-point improvement of [Zhang, Theorem 1.1 and §3](https://d-nb.info/137531789X/34) assumes quadratic curvature growth, equivalently a smooth link for one tangent cone in its setting. It constructs an analytic germ in the limit. Its subsequent displayed embeddings \(F_j\) concern rescalings of that limit, not the original approximating manifolds. The [global extraction note](metric-global-extraction.md) and [analytic companion](metric-unpolarized-analytic.md) examine the additional geometric consequences of that hypothesis.

## Primitive polarization scale

**Proposition.** Let \((X_i,g_i,\omega_i)\) be compact Ricci-flat Kähler threefolds with

\[
\operatorname{Vol}_{g_i}(X_i)=1/6,
\qquad \operatorname{diam}_{g_i}(X_i)\le D,
\qquad [\omega_i]=d_i^{-1/3}H_i,
\qquad d_i\longrightarrow\infty,
\]

where \(H_i\) is an integral ample class. Set \(\ell_i=d_i^{-1/6}\). For any base points and any positive scales with \(r_i/\ell_i\) bounded above, every pointed Gromov–Hausdorff subsequential limit of \((X_i,r_i^{-2}g_i)\) is a normal complex analytic space, after passage to the compatible complex-structure subsequence.

**Proof.** The metric

\[
G_i=\ell_i^{-2}g_i=d_i^{1/3}g_i
\]

has integral Kähler class \(H_i\). A Hermitian metric on the corresponding holomorphic line bundle can be chosen with this curvature, by the \(\partial\bar\partial\)-lemma. Bishop–Gromov comparison gives, for \(0<s\le D\),

\[
\operatorname{Vol}_{g_i}B_{g_i}(x,s)
\ge \frac{s^6}{6D^6}.
\]

Hence \(G_i\) has a uniform lower unit-ball volume ratio at every base point. The same holds for every integral scaling \(k_iG_i\), whose polarizing line bundle is \(H_i^{\otimes k_i}\). Ricci curvature remains zero.

Write \(a_i=\ell_i^2/r_i^2\). The hypothesis gives \(a_i\ge c>0\). If a subsequence has \(a_i\to a\in(0,\infty)\), apply the pointed theorem to \(G_i\). The requested limit is the constant homothety by \(a\) of that analytic limit. If \(a_i\to\infty\), choose positive integers \(k_i\) with \(k_i/a_i\to1\). The integral metrics \(k_iG_i\) have the same pointed limit as \(a_iG_i=r_i^{-2}g_i\); apply the theorem to them. These cases exhaust the possible subsequences. ∎

This argument does not bound the total volumes \(\operatorname{Vol}_{G_i}X_i=d_i/6\). It therefore gives normal analytic bubble limits, rather than the stronger affine conclusion under the separate hypothesis of Donaldson–Sun Theorem 1.4.

There is a separate recent improvement when the complete bubble is smooth. [Sun–Zhang, *On complete Ricci-flat Kähler manifolds*, arXiv:2610.29891v1, 21 October 2026, Theorems 1.1–1.2](https://arxiv.org/pdf/2610.29891v1) proves that a complete smooth Ricci-flat Kähler manifold with Euclidean volume growth is a projective crepant resolution of a normal affine variety, with unique asymptotic cone and polynomial pointed GH convergence at infinity. A smooth complete bubble at any shrinking scale here has Euclidean volume growth, because the uniform lower volume ratio passes to every finite radius of the limit. That result therefore applies regardless of its relation to \(\ell_i\). It does not apply as stated to a bubble with interior singularities, give uniform marked cap families across different bubbles, or terminate a nested sequence of scales. The statement is used as a newly posted preprint theorem, rather than an independent verification of its proof.

For \(r_i/\ell_i\to\infty\), the coefficient of \(H_i\) in the rescaled Kähler class is \(a_i\to0\). No positive tensor power of \(H_i\) has a coefficient asymptotic to \(a_i\). Thus integral rescaling cannot bridge the intermediate range between \(\ell_i\) and a fixed macroscopic radius. A sequence of analytic bubbles at or below \(\ell_i\) says nothing by itself about the topology, boundary identifications, or number of intervening regions.

There is also no scale-independent six-dimensional curvature budget in the available \(L^2\) estimate. If a region of radius \(r\) has a fixed positive \(L^2\) curvature integral after rescaling to unit radius, its contribution before rescaling is proportional to \(r^2\). The numerical series \(\sum_j4^{-j}\) illustrates why a uniform total \(L^2\) bound alone does not bound the depth or number of shrinking regions. This is a limitation of that estimate, not an assertion that an infinite bubble tree occurs in a compact rank-one degeneration.

## A fixed cone with infinitely many isolated germs

Let

\[
V_p=\{u^p+x^2+y^2+z^2=0\}\subset\mathbf C^4,
\qquad p\ge5.
\]

The \(A_1\) surface \(\{x^2+y^2+z^2=0\}\) is \(\mathbf C^2/\{\pm1\}\). Its invariant coordinates \(x,y,z\) have metric weight two, so the quadratic equation has metric degree four. [Székelyhidi, *Degenerations of* \(\mathbf C^n\) *and Calabi–Yau metrics*, arXiv:1706.00357v2, Theorem 2](https://arxiv.org/pdf/1706.00357v2) supplies a Calabi–Yau metric near the isolated point of every \(V_p\), with tangent cone

\[
\mathbf C\times(\mathbf C^2/\{\pm1\}).
\]

The theorem's condition is \(p>d\), here \(d=4\); it is a local metric construction, not a compact realization theorem.

The following algebraic deductions are immediate and distinguish the information lost by taking this cone. The Jacobian algebra is

\[
\frac{\mathbf C\{u,x,y,z\}}
{(p u^{p-1},2x,2y,2z)}
\simeq \frac{\mathbf C\{u\}}{(u^{p-1})}.
\]

Thus the Milnor number is \(p-1\); the Tjurina number has the same value because the defining equation lies in its Jacobian ideal. The germs are therefore pairwise analytically nonisomorphic. Their metric cones, cone volume density \(1/2\), transverse quotient group, and transverse root rank are all fixed. Each germ has only one singular point, whereas the common tangent cone has a singular complex line.

Consequently neither fixed cone algebraicity nor fixed transverse ADE type implies a finite collection of enhancement germs, bounded Milnor number, or an actual ADE singular curve. In particular, no finite collection of fixed isolated hypersurface germs can contain all these examples as sufficiently small deformations: upper semicontinuity of the isolated hypersurface Milnor number would give a common bound. The latter is also a consequence of [Steenbrink, *Semicontinuity of the singularity spectrum*, Theorem 2.4](https://www.maths.ed.ac.uk/~v1ranick/papers/steenbrink1.pdf), by partitioning the finite spectrum range into half-open intervals of length one.

This example does not obstruct the [enhancement-profile theorem](ade-enhancement-profile.md). The smooth Milnor fibers here have vanishing first and second cohomology, irrespective of their growing middle homology. Once the actual outer seam is controlled, that theorem deliberately avoids any Milnor-number bound. The example instead shows why insisting on finitely many analytic germ types is stronger than the topology needed for the degree argument.

## Holomorphic coordinate convergence fixes a seam

**Lemma.** Let \(K'\) be a compact regular collar in a smooth Kähler limit region, and let \(\chi_i\) be identifications on a neighborhood of \(K'\) with

\[
\chi_i^*g_i\longrightarrow g_\infty,
\qquad \chi_i^*J_i\longrightarrow J_\infty
\]

smoothly. Let \(p_i\) be holomorphic functions on those neighborhoods such that \(p_i\circ\chi_i\to p\) locally uniformly. Suppose \(\gamma\subset\mathbf C\) is a fixed smooth embedded loop, and \(p\) is transverse to \(\gamma\) on a compact seam \(E=p^{-1}(\gamma)\) in the interior of the collar. Then, after restriction to a smaller collar, the corresponding seams \(E_i=(p_i\circ\chi_i)^{-1}(\gamma)\) are ambiently isotopic to \(E\), with the induced coorientation.

**Proof.** Real and imaginary parts of a holomorphic function on a Kähler manifold are harmonic. Pulling back to the fixed collar gives uniformly elliptic equations whose coefficients converge smoothly. Interior elliptic estimates, together with the local uniform convergence, give convergence of \(p_i\circ\chi_i\) to \(p\) in every \(C^k\) norm on a smaller collar. A signed defining function for \(\gamma\), composed with \(p\), has nonzero normal derivative along \(E\). The nearby zero sets are unique small normal graphs over \(E\). Interpolating these graph functions gives a coorientation-preserving ambient isotopy supported in the collar. ∎

This is a direct way to verify the collar hypothesis in [the enhancement-profile note](ade-enhancement-profile.md#a-geometric-source-of-seam-control). The holomorphic function-approximation output in a suitable analytic compactness theorem can supply the premise; a projection need not satisfy an independent interior Lipschitz bound. The lemma does not manufacture the projection on an actual ADE filling bundle, identify the cap as a Milnor fiber, or cover a collar containing metric singular points.

## A sufficient family criterion

The following concrete hypersurface criterion obtains the actual cap before invoking an abstract parameter family.

**Proposition.** Let \(B\subset\mathbf C^4\) be a fixed compact Milnor ball or collared box, and let \(f_0\) be holomorphic on a neighborhood of \(B\), with its only critical point in \(B\) at the origin. Suppose the chosen boundary faces and all their intersections are transverse to \(f_0^{-1}(t)\) for every sufficiently small \(t\). Let \(f_i\to f_0\) uniformly on a slightly larger neighborhood of \(B\), and suppose

\[
Q_i=B\cap f_i^{-1}(0)
\]

is a smooth hypersurface with \(df_i\ne0\) there. Then, for large \(i\), \(Q_i\), with all its specified faces, is diffeomorphic to a fixed Milnor fiber of \(f_0\). The diffeomorphism can agree with a boundary trivialization extending across the singular parameter. Consequently, under a compatible fixed-core boundary marking, these caps supply one marked integral restriction profile. In complex dimension three they have \(H^1(Q_i;\mathbf Z)=H^2(Q_i;\mathbf Z)=0\).

Here a boundary face is part of the data. The condition includes transversality on a corner, rather than only on the two open faces meeting there. The cohomology conclusion is the usual connectivity of an isolated hypersurface Milnor fiber, already used in [the enhancement-profile note](ade-enhancement-profile.md#actual-decomposition).

**Proof.** Cauchy estimates give convergence in \(C^k\) on \(B\) for every fixed \(k\). Define

\[
f_{i,s}=f_0+s(f_i-f_0),
\qquad |s|<2.
\]

Choose a small disk \(|t|<\delta\). For sufficiently large \(i\), the compact-face transversality bounds hold for \(f_{i,s}^{-1}(t)\), simultaneously for all \(|s|\le3/2\) and \(|t|\le\delta\). Likewise the gradient has no zero on a fixed annulus around the origin. All interior critical points are confined to a smaller ball. At fixed \(s\), their set is a compact complex analytic subset of \(\mathbf C^4\), hence finite. Thus the relative critical locus is proper and finite over the \(s\)-disk. Its image under

\[
(s,z)\longmapsto(s,f_{i,s}(z))
\]

is a proper analytic discriminant in the parameter bidisk. Its complement is path connected. Choose a path in that complement from \((1,0)\) to \((0,t_*)\), where \(t_*\ne0\) is a fixed sufficiently small regular value of \(f_0\).

Along this path the full compact domains form a smooth proper submersion, with all boundary faces preserved. Their boundaries also form a smooth proper submersion over the entire bidisk, including its discriminant. Trivialize that boundary family over the contractible bidisk. The horizontal vector field lifting the chosen path can be chosen to match this trivialization near the boundary and to be tangent to every face; extend it inward using a partition of unity. Its flow gives a diffeomorphism from \(Q_i\) to \(B\cap f_0^{-1}(t_*)\), with the prescribed boundary trivialization and all faces. ∎

This criterion does not require the whole approaching sequence to lie in one previously given miniversal family. It requires actual equations on one common box and the correct boundary marking. Uniform convergence on a larger holomorphic chart supplies all derivatives needed at the boundary. If a face is defined by a fixed base coordinate, the earlier seam lemma identifies its embedding in the smooth metric core.

There is also a useful way to remove the normalization ambiguity in one local branch.

**Lemma.** Suppose a smooth three-dimensional complex domain \(\Omega_i\) admits a finite normalization map onto a reduced pure three-dimensional analytic subset \(W_i\subset U\subset\mathbf C^4\). Suppose \(W_i\) is smooth outside a compact subset of \(U\). Then \(W_i\) is normal and the map is a biholomorphism.

**Proof.** The singular locus of \(W_i\) is a compact complex analytic subset of \(U\subset\mathbf C^4\), so it has dimension zero. A reduced codimension-one analytic subset of a smooth ambient space is a hypersurface and is Cohen–Macaulay. It therefore satisfies Serre's condition \(S_2\); its isolated singular set gives \(R_1\). Hence \(W_i\) is normal, and its finite normalization map is an isomorphism. ∎

Applied to the kind of maps in Donaldson–Sun Proposition 2.12, this lemma would give actual embeddings in the isolated hypersurface branch once smoothness on a fixed outer annulus and proper common domains are supplied. Convergence with multiplicity one on a common Weierstrass box then gives convergent reduced equations: the coefficients of the monic Weierstrass polynomial are the elementary symmetric functions of the finite projection fibers. This supplies the hypothesis of the cap proposition on a smaller transverse box. The multiplicity-one assertion and common-box realization are explicit extraction requirements here; a bare Hausdorff limit of supports is not used as their substitute. The argument relies on the hypersurface \(S_2\) property, and does not establish the corresponding statement for arbitrary non-LCI image germs.

## A general marked family

Here is the precise local family input that would finish the topological part of extraction. Assume that the actual cap pieces, together with every specified interface face, outer face, seam, and collar, are fibers of finitely many proper analytic or subanalytic families over compact parameter representatives. Assume finite compatible Whitney stratifications of the total families and parameter representatives make the map over each parameter stratum a submersion on every total-space stratum; all specified faces are unions of strata. Finally, assume the external boundary identifications with the fixed metric core are the continuous identifications supplied by these families, up to maps ambiently isotopic to the identity on the fixed collar.

Then the full marked integral cohomology diagrams of these caps belong to a finite list. Apply [Mather, *Notes on topological stability*, Proposition 11.1](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/matherj.pdf), the first isotopy lemma, over each parameter stratum. It gives local triviality preserving the specified faces. There are finitely many connected strata, so choose one fiber in each. Along paths within a stratum, the integral cohomology groups, including torsion, and the restriction homomorphisms are transported together. Transport around a loop changes them by source and face isomorphisms induced by the same family transport. The final marking hypothesis prevents an additional uncontrolled automorphism of the fixed core boundary. The finite stratum list therefore gives a finite diagram list.

This criterion applies to a family of the **marked cap pair**. Merely naming a fixed analytic singularity, its semiversal deformation, or an abstract diffeomorphism type of its Milnor boundary does not identify the actual faces in the metric core. The preceding lemma supplies the required seam isotopy when the faces are defined by convergent holomorphic coordinates on a regular collar. If only one seam is needed because the cap has \(H^1=H^2=0\), the stronger full-face hypothesis can be reduced exactly as in the enhancement-profile theorem.

The unresolved step is to obtain these families and compatible collars from a general bounded-diameter normalized sequence. Algebraic tangent cones, a normal analytic structure on a bubble, and a description of one rescaling do not provide that realization or control every intermediate scale.
