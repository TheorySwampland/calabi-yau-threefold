# Integral profile across an enhancement cap

Date: 2026-10-28. Status: new interface-gluing mechanism, with exact hypotheses and proof recorded below and in the companion note; awaiting independent review. No arbitrary metric degeneration is identified with this decomposition.

## Result

Actual enhancement caps can strengthen the integral control. Suppose an ADE filling bundle over a punctured closed surface is completed by compact six-dimensional caps whose first and second integral cohomology vanish. The cap interfaces kill all invariant transverse second cohomology, while the boundary circles restore exactly the base class. Consequently the completed domain has

\[
H^2(W;\mathbf Z)=\mathbf Z\beta,
\qquad \beta=\pi^*[C]^*.
\tag{1}
\]

One fixed embedded cooriented outer seam \(E\subset\partial W\) already fixes the restriction \(\beta|_{\partial W}\): it is the integral codimension-one Gysin image of a primitive generator of \(H^1(E;\mathbf Z)=\mathbf Z\), up to sign. Fixing all outer faces is a sufficient stronger condition. This supplies finite marked integral restriction profiles; knowing only the diffeomorphism type of the total boundary is weaker.

The [finite-profile theorem](adapted-ade-carrier.md#finite-integral-restriction-profile) then bounds primitive degree whenever one normalized Kähler period on a fixed core or boundary two-cycle stays bounded away from zero. No holomorphic projection estimate, normalized ALE period, bound on the cap Milnor number, or restriction on the genus is needed once the stated topology and face markings are supplied.

## Actual decomposition

Let \(C\) be a closed connected oriented surface and let

\[
B=C\setminus\bigcup_{j=1}^{s}\operatorname{int}D_j,
\qquad s\ge1.
\]

An actual smooth ADE filling bundle \(T\to B\) has compact simply connected fiber \(F\), with boundary a spherical space form \(L\). Write

\[
A_j=T|_{\partial D_j},\qquad
N=\partial_{\mathrm{vertical}}T,\qquad
E_j=\partial A_j=N|_{\partial D_j}.
\]

Attach connected compact oriented six-manifolds \(Q_j\) along the whole horizontal faces \(A_j\). Their remaining boundary faces are denoted \(J_j\), so

\[
\partial Q_j=A_j\cup_{E_j}J_j,
\qquad
W=T\cup_{\coprod A_j}\coprod Q_j,
\qquad
M=\partial W=N\cup_{\coprod E_j}\coprod J_j.
\tag{2}
\]

Corners are collared and may be rounded. Maps \(Q_j\to D_j\) extending the interface projections exist by multiplying the circle map on an inward collar by a radial cutoff and extending by the disk center. They and \(T\to B\) define a continuous map \(\pi:W\to C\). Thus a geometric projection on the cap interior is not an extra hypothesis. The cap condition is

\[
H^1(Q_j;\mathbf Z)=H^2(Q_j;\mathbf Z)=0.
\tag{3}
\]

Actual isolated hypersurface or ICIS Milnor smoothing caps in complex dimension three satisfy (3). Their third cohomology is unrestricted. General canonical Gorenstein smoothing caps do not automatically satisfy (3): the [degree-six del Pezzo cone example](metric-lattice-selection.md#a-canonical-smoothing-with-nonzero-local-second-cohomology) has \(b_2=2\).

## How the interface fixes the integral class

Since \(B\) retracts onto a graph and \(H^1(F;\mathbf Z)=0\), the integral Serre sequence gives

\[
H^1(T;\mathbf Z)=H^1(B;\mathbf Z),
\qquad
H^2(T;\mathbf Z)=H^0(B;H^2(F;\mathbf Z)).
\]

Restriction of the latter invariant group to the mapping torus \(A_j\) is injective for every \(j\). Thus (3) makes the degree-two kernel term in Mayer–Vietoris vanish. Its preceding term is

\[
\operatorname{coker}\left[H^1(B;\mathbf Z)
\longrightarrow\bigoplus_jH^1(\partial D_j;\mathbf Z)\right]
\simeq\mathbf Z.
\tag{4}
\]

The boundary-circle restrictions have the single primitive sum relation, and naturality with the decomposition of \(C\) identifies (4) with the generator \(\beta\) in (1). In particular this calculation does not require the original root invariant space to vanish: the cap attachments remove it.

Now restrict the Mayer–Vietoris diagram to the boundary decomposition in (2). Each map

\[
H^1(A_j;\mathbf Z)\longrightarrow H^1(E_j;\mathbf Z)
\]

is an integral isomorphism, with both groups pulled back from the base circle. If \(e_j\) is a primitive generator of \(H^1(E_j;\mathbf Z)\), naturality gives

\[
\boxed{\beta|_M=\pm\delta_M(e_j),}
\qquad
\delta_M:\bigoplus_j H^1(E_j;\mathbf Z)\longrightarrow H^2(M;\mathbf Z).
\tag{5}
\]

For a fixed marked outer decomposition \(M=N\cup J_j\), the homomorphism \(\delta_M\) is fixed. Every \(H^1(E_j;\mathbf Z)\) is infinite cyclic. Equation (5) therefore puts the full integral boundary class, including torsion, in a finite set.

More intrinsically, the component of \(\delta_M\) belonging to one seam \(\iota_j:E_j\hookrightarrow M\) is its integral codimension-one Gysin homomorphism. A cooriented collar gives the Thom class of its oriented normal line; extending the Thom product of a one-class on \(E_j\) is exactly the Mayer–Vietoris connecting construction. Thus

\[
\boxed{\beta|_M=\pm(\iota_j)_!(e_j).}
\tag{6}
\]

It suffices to fix the embedded cooriented seam \(E_j\), rather than the entire face decomposition. Its primitive one-class has only two choices. This proves finite integral profile control directly; no bound on a real stable norm or on an unmarked lattice index is substituted for it.

The [companion cohomology note](ade-enhancement-cohomology.md) records the full gluing theorem. The [boundary note](ade-enhancement-boundary.md) examines when actual analytic Milnor caps supply the specified boundary faces and why the total boundary diffeomorphism type alone is weaker.

## Primitive degree with a fixed seam

**Theorem.** Let \(X_i\) be strict projective Calabi–Yau threefolds with \(b_2(X_i)=1\), primitive positive class \(H_i\), degree \(d_i=H_i^3\), and normalized Kähler class \([\omega_i]=d_i^{-1/3}H_i\). Suppose one fixed compact smooth core \(K\) embeds into \(X_i\), with fixed boundary components \(M_a\). Suppose each complementary domain is of one of the following types:

* An enhanced ADE domain satisfying (2)–(3), with at least one seam whose pullback to \(M_a\) belongs to a fixed finite collection of embedded cooriented ambient isotopy classes. A single fixed seam \(E_a\) suffices. The base genus, fiber rank, number of caps, and cap third cohomology need not have separately supplied uniform bounds.
* A domain with \(H^2(W_i^a;\mathbf Z)=0\).

If one fixed integral two-cycle \(S\) in \(K\), including a boundary cycle, satisfies

\[
\left|\int_S f_i^*\omega_i\right|\ge p_0>0,
\tag{7}
\]

then \(d_i\le(N/p_0)^3\). The constant \(N\) depends only on the fixed core, the marked seam Gysin maps, and \([S]\).

**Proof.** An enhanced component has \(H^2(W_i^a;\mathbf Z)=\mathbf Z\), whose generator restricts to one of the finitely many classes \(\pm(\iota_a)_!e_a\) supplied by the permitted seams. A component of the second type has the zero restriction profile. Since the number of boundary components of \(K\) is fixed, only finitely many complete integral restriction profiles occur. Apply the frozen [finite-profile proposition](adapted-ade-carrier.md#finite-integral-restriction-profile) to (7). ∎

The fixed seam is an actual marked embedding, not an abstract diffeomorphism class of a four-manifold. Conversely, no full marking of the ADE root lattice, interior fibration, or cap handle decomposition is required. Isotopic seam embeddings give the same Gysin map after the ambient isotopy identifies the core boundary.

## A geometric source of seam control

There is a direct sufficient collar condition. Suppose a compact hypersurface \(E\subset M\) is the inverse image of a smooth embedded loop \(\ell\) under a submersion \(p\) defined on a neighborhood of \(E\). Suppose the actual boundary projections, pulled back under the smooth core identifications and with their local base annuli identified, converge to \(p\) in \(C^1\). Suppose their cap interface loops are the corresponding \(\ell\).

The resulting seams \(E_i\) are then ambiently isotopic to \(E\) for all sufficiently large \(i\), preserving coorientation. To see this, choose a signed defining function \(r\) for \(\ell\); the function \(r\circ p\) has nonzero normal derivative along the compact \(E\). The \(C^1\)-close functions defining \(E_i\) have unique nearby zero graphs in a fixed normal collar. Interpolating the graph functions gives an isotopy, which extends over that collar and is the identity outside a slightly larger collar. Composing the core embeddings with this isotopy supplies the fixed seam required by the theorem.

This condition only concerns a regular boundary annulus. It imposes no interior differential bound on the projection, no nonzero slope at every bubble scale, and no completeness assertion for individual transverse fibers. It remains an explicit extraction hypothesis: a generic tangent cone does not construct the actual boundary projections or identify them with a fixed limiting annulus.

## An actual hypersurface cap

The normalized root-period-zero model gives an explicit cap package with arbitrary vanishing order. For

\[
Q_{m,\varepsilon}
=\{z_1^2+z_2^2+z_3^2-u^{2m}=\varepsilon,
\ |z|\le R,\ |u|\le\delta\},
\qquad m\ge1,
\tag{8}
\]

assume

\[
0<|\varepsilon|<\delta^{2m},
\qquad \delta^{2m}+|\varepsilon|<R^2.
\tag{9}
\]

The face \(J=Q_{m,\varepsilon}\cap\{|z|=R\}\) is a smooth trivial \(\mathbf{RP}^3\)-bundle over the whole base disk, including its interior critical values. Indeed, the restricted quadratic map \(q:S_R^5\to\mathbf C\) can fail to be a submersion only where \(|q|=R^2\), whereas (9) keeps every value strictly inside that circle.

Projection to \(u\) has exactly \(2m\) interior nondegenerate holomorphic Morse points, at \(z=0\), \(u^{2m}=-\varepsilon\). Each vanishing cycle generates the \(H_2\simeq\mathbf Z\) of the regular \(A_1\) fiber. The Lefschetz handle complex therefore has a surjective differential \(\mathbf Z^{2m}\to\mathbf Z\) with all entries \(\pm1\), giving

\[
H^1(Q_{m,\varepsilon};\mathbf Z)
=H^2(Q_{m,\varepsilon};\mathbf Z)=0,
\qquad H_3(Q_{m,\varepsilon};\mathbf Z)=\mathbf Z^{2m-1}.
\tag{10}
\]

The [boundary note](ade-enhancement-boundary.md#an-explicit-product-milnor-box) gives the direct domain and transversality proof; the repeated-zero-section Lefschetz description is recorded in [Casals–Murphy, §3.3](https://itd.ucdavis.edu/~casals/LefsFronts_Reviewed.pdf). The weighted scaling \((z,u)\mapsto(\lambda^m z,\lambda u)\) makes these caps arbitrarily small. Thus arbitrary growth of the Milnor number in this cap mechanism does not defeat the degree theorem once one seam remains controlled.

There is also a general ADE boundary criterion. In a fixed holomorphic family of ADE surface equations, choose a transverse Milnor sphere for the central member. On a compact neighborhood of its link the restricted differential has a positive smallest singular value; on the remaining sphere the equation has modulus bounded below. Uniformly small \(C^1\) perturbations preserve these two bounds. Pullback along any parameter disk staying in that neighborhood therefore gives a smooth outer link bundle over the whole disk, even when interior fibers meet the discriminant. The actual total cap must separately satisfy (3). Neither the word “hypersurface” nor boundary transversality alone identifies an arbitrary filling with a Milnor representative.

## Relation to the predecessor

The [predecessor map](predecessor-route-map.md#closed-ade-tube-and-normalization) records the retained root-invariant argument and the exterior divisibility warning. Those statements do not identify the new connecting class (5). In particular, the old torsion-transport comparison shows that unbounded ambient primitive cubic alone does not control an exterior restriction index. Here the control comes from the actual marked enhancement interface, not from ambient degree or a generic tangent cone.

## Remaining extraction

The theorem requires the actual cap topology and at least one fixed cooriented outer seam under the core embeddings. A transverse ADE tangent cone does not supply either one. A family with nonzero cap \(H^2\), such as the del Pezzo cone smoothing, contributes additional restriction data that (1)–(6) do not remove. Likewise arbitrary changes of the seam embeddings inside a fixed total boundary can change the marked Gysin map.

The next geometric task is therefore to obtain these faces from a metric or analytic degeneration, or to control the extra cap cohomology and its marked restriction map when (3) fails. This note does not claim unrestricted deformation finiteness or a universal diameter bound.
