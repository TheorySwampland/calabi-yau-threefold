# Marked cap diagrams from a fixed analytic germ

Date: 2026-10-28. Status: fixed-germ finiteness and a conditional boundary-pair family theorem. This note permits nonzero cap second cohomology. It does not extract fixed analytic germs or their boundary markings from arbitrary Ricci-flat metric limits.

## Result

For one fixed reduced isolated analytic germ, its sufficiently small smooth Milnor fibers have finitely many integral cohomology restriction diagrams to the full boundary, marked by the Milnor identification with the fixed link. This uses the finite number of smoothing components of the miniversal base and smooth transport that respects the boundary trivialization.

To retain a cap partition \(\partial Q=A\cup_E J\), one needs compatible markings of the embedded faces. A common boundary-pair trivialization, or cuts extending transversely across the central parameter, supplies them. The resulting finite diagrams include all torsion, nonzero \(H^2(Q;\mathbf Z)\), the restrictions to \(A,J,E\), and the connecting maps for these pairs. The full-boundary Milnor marking by itself does not fix arbitrary face embeddings or arbitrary identifications of \(J\) with a face in the global core.

For ADE attaching faces, a transverse root marking may be allowed to vary through the finite isometry group of the negative Cartan lattice. An unrestricted change of the mapping-torus marking is a different assumption and is not absorbed by that finite group.

## Primary input and its exact scope

[Némethi–Popescu-Pampu, *On the Milnor fibres of cyclic quotient singularities*, Proc. London Math. Soc. 101 (2010), §5.1, pp. 565–566](https://www.renyi.hu/~nemethi/plmscyclic.pdf), states the following general facts for a reduced complex analytic germ with an isolated singularity:

* A miniversal deformation exists, uniquely up to a nonunique isomorphism; item (i) cites Grauert and Schlessinger.
* Milnor representatives can be chosen with a trivial smooth boundary family over the reduced base; item (iii) cites Looijenga.
* The oriented Milnor fiber type is fixed on each smoothing component, and its boundary is identified with the link up to isotopy.

These statements are in §5.1 following Definition 5.1.1, not Remark 4.4.3. The intervening item (ii), asserting that all components are smoothing components, is specific to rational surface singularities and is not used here. The general representative construction is also the subject of [Looijenga, *Isolated Singular Points on Complete Intersections*, Chapter 2, especially §B, pp. 25–29](https://doi.org/10.1017/CBO9780511662720.003).

The analytic base germ is Noetherian and has finitely many irreducible components. We retain only its smoothing components. The input has no complete-intersection hypothesis on the fixed germ; it does not assert that its Milnor fibers have the homotopy type of a bouquet of middle-dimensional spheres.

## A full boundary marking

Fix a reduced isolated analytic germ \((Z,0)\) of pure complex dimension three, together with its identification as the central fiber of a miniversal deformation. Choose a compact Milnor representative of a smooth fiber, denoted \(Q_s\), and let \(L\) be the fixed link of \((Z,0)\). Choose the boundary trivialization supplied above and write

\[
\tau_s:L\longrightarrow\partial Q_s.
\tag{1}
\]

For every degree \(k\), this defines the marked restriction map

\[
\rho_s^k:H^k(Q_s;\mathbf Z)
\longrightarrow H^k(L;\mathbf Z),
\qquad
\rho_s^k=\tau_s^*\circ\operatorname{res}.
\tag{2}
\]

Here and below an isomorphism of a diagram includes the entire finitely generated abelian groups, not merely their free quotients.

**Proposition 1.** For fixed \((Z,0)\) and (1), the maps (2), simultaneously for any finite set of degrees, belong to a finite list up to isomorphism on the source groups and the identity on the marked targets \(H^k(L;\mathbf Z)\). The same holds for the relative cohomology sequence of \((Q_s,L)\), including its connecting maps and torsion.

**Proof.** Choose a reference smooth fiber on each smoothing component. Join two smoothing parameters in the same component by a path in its smooth-fiber locus. Over smooth parameter pieces, the compact family is a proper smooth submersion with boundary. Choose its horizontal lift along the path to agree with the fixed product lift of (1) on a boundary collar. Such a lift exists: start with any lift, use the prescribed product lift near the boundary, and combine them by a partition of unity. Their difference is vertical, so the interpolation remains a lift. Its flow exists for the full path because the fibers are compact.

The resulting orientation-preserving diffeomorphism

\[
T_{s_0,s}:Q_{s_0}\longrightarrow Q_s
\]

satisfies

\[
T_{s_0,s}|_{\partial Q_{s_0}}=
\tau_s\circ\tau_{s_0}^{-1}.
\tag{3}
\]

Consequently \(\rho_s^k\) becomes \(\rho_{s_0}^k\) after the source isomorphism \(T_{s_0,s}^*\). Naturality gives the same statement for the relative sequence. There are finitely many smoothing components.

The usual smoothing-component statement is expressed using generic smooth parameters. A smooth fiber over a lower parameter stratum is treated by a short analytic arc from that parameter into the generic smooth locus: smoothness of the compact fiber persists near it, and the pullback family over the arc is a smooth family with the same boundary trivialization. Equivalently, one may retain a finite stratification of the smoothing locus and use the same pathwise transport. This adds no infinite list of types. ∎

The transport is not claimed to be path-independent. A loop can produce nontrivial, even infinite-order, monodromy on the interior cohomology. Under (1), that monodromy is a source automorphism compatible with the same restriction map to the fixed boundary. It therefore does not produce additional marked profiles in Proposition 1.

## The cap diagram with a partition

Suppose the cap boundary is partitioned into labeled compact faces

\[
\partial Q_s=A_s\cup_{E_s}J_s,
\qquad E_s=\partial A_s=\partial J_s,
\tag{4}
\]

with compatible collars. The face \(A_s\) is used to attach the cap to the punctured tube; \(J_s\) survives in the outer boundary. A cap diagram consists of the integral cohomology groups of

\[
Q_s,\quad \partial Q_s,\quad A_s,\quad J_s,\quad E_s
\tag{5}
\]

and their inclusion maps, together with any needed pair sequences and the Mayer–Vietoris connecting map \(H^1(E_s;\mathbf Z)\to H^2(\partial Q_s;\mathbf Z)\). A diffeomorphism of the labeled manifold pair determines all these maps simultaneously. We may retain all degrees; the degree-one and degree-two part needed by the [cap-profile extension](ade-cap-profile-extension.md) is included.

**Theorem 2.** Fix finitely many marked isolated analytic germs. For each germ assume:

1. The actual caps are sufficiently small smooth Milnor fibers from its chosen miniversal representative.
2. Under a chosen full-boundary trivialization (1), there is a fixed labeled partition \(L=A\cup_E J\), or one of finitely many such partitions, and a compatible family of ambient boundary isotopies identifying it with \(\tau_s^{-1}(A_s,J_s,E_s)\).
3. The actual identifications of the outer faces \(J_s\), their seams, and the attaching faces with the fixed global gluing diagram agree with these family identifications up to isotopy, or up to a specified finite group of integral diagram automorphisms.

Then the marked cap diagrams (5) belong to a finite list. In particular this applies when \(H^2(Q_s;\mathbf Z)\ne0\).

**Proof.** Incorporate the ambient isotopies from condition 2 into (1), obtaining a boundary trivialization that carries \(A,J,E\) to the corresponding faces. Apply the construction of Proposition 1 using this adjusted boundary trivialization. The diffeomorphisms (3) now preserve the labeled faces and agree with their chosen markings. They identify all diagrams on each smoothing component. There are finitely many components and finitely many allowed reference partitions. The finite ambiguities in condition 3 multiply this by a finite number of diagram actions. ∎

The theorem keeps the target markings used by the global Mayer–Vietoris calculation. Merely having finitely many abstract cap manifolds, or finitely many abstract face manifolds, would not give that conclusion.

## A concrete condition on analytic cuts

The partition condition in Theorem 2 is supplied by a simple regularity assumption on the full boundary. Under (1), suppose a real-valued smooth function

\[
\rho:L\times S\longrightarrow\mathbf R
\]

is defined across the central parameter, smooth in an ambient representative of the base, and gives

\[
A_s=\{\rho_s\le0\},\qquad
J_s=\{\rho_s\ge0\},\qquad
E_s=\{\rho_s=0\}
\tag{6}
\]

after pullback by (1). Suppose

\[
d_L\rho_0\ne0\quad\text{on }E_0.
\tag{7}
\]

Compactness makes (7) uniform. After shrinking the base, \(\rho_s\) is \(C^1\)-close to \(\rho_0\), its zero set is a normal graph over \(E_0\), and the two sides retain their labels. The normal-graph isotopy, supported in a fixed tubular collar, can be chosen continuously in \(s\), with the identity at the central parameter. It gives condition 2 on the whole small base, including over the discriminant. The cap interior may remain singular at the central parameter; only its smooth boundary is used in (6)–(7).

This is stronger than choosing cuts independently on each smooth cap. It fixes their embedding in the marked link. The [boundary note](ade-enhancement-boundary.md#one-seam-from-collar-convergence) proves the normal-graph construction directly. An analytic coordinate function \(u\) and a fixed radius \(\delta>0\) provide a useful instance:

\[
\rho_s=|u_s|^2-\delta^2,
\]

provided the central boundary map is transverse to that circle. For a product Milnor box with rounded corners, the labeled faces can similarly be defined by fixed smooth radial cut functions. Transversality on the central boundary makes the construction stable after shrinking the deformation parameters.

For several faces, require the active cut differentials to be linearly independent on each corner and retain compatible collar coordinates. Horizontal vector fields can then be corrected to be tangent to every active face, yielding the same pair-triviality conclusion. Alternatively, a supplied proper Whitney-stratified family with a finite parameter stratification and the labeled faces as unions of strata gives topological pair triviality over each stratum by [Mather, *Notes on topological stability*, Proposition 11.1, Thom's first isotopy lemma](https://www.maths.ed.ac.uk/~v1ranick/papers/matherj.pdf). In that version the agreement with the actual marked outer faces in condition 3 is still required.

No assertion is made that every possible projection or cap cut attached to a fixed germ can be placed into this transverse family. The conditions specify one concrete route to the needed marked finiteness.

## The ADE interface marking

Assume the attaching face is an actual mapping torus

\[
A_s\longrightarrow S^1
\]

of an ADE filling \(F\). Let

\[
R=H_2(F;\mathbf Z),\qquad R^*=H^2(F;\mathbf Z)
\]

with the negative Cartan intersection form on \(R\). Require the interface marking to preserve the oriented base-circle class and identify the actual fiber lattice with \(R\) by an isometry, or allow their orientation signs as a finite ambiguity.

The group \(O(R)\) is finite: it permutes the finite set of roots of square \(-2\), and these roots span \(R\). Thus fixed ADE type gives only finitely many root markings and monodromy actions on \(R\). For actual monodromy \(h\), fiber restriction identifies

\[
H^1(A_s;\mathbf Z)\simeq\mathbf Z,
\qquad
H^2(A_s;\mathbf Z)\simeq(R^*)^{h^*}.
\tag{8}
\]

Any residual change through \(O(R)\) induces only a finite ambiguity in these groups and in the cap restriction map to them. The link has finite \(H^2(L_F;\mathbf Z)\), so its integral torsion marking also has finite automorphism group when the link type is fixed. These observations justify the stated finite allowance in condition 3 for the root data.

They do not justify allowing every diffeomorphism of the five-dimensional mapping torus \(A_s\). A general such diffeomorphism has not been shown to preserve the chosen fiber, its intersection pairing, or its root-lattice marking. The finite Cartan group controls the ambiguity only after those geometric identifications have been supplied. A smooth family of the actual interface fibrations, extending over the boundary family, is one sufficient source of them.

## Nonzero second cohomology and the scope of finiteness

Proposition 1 and Theorem 2 retain the full groups \(H^1(Q_s;\mathbf Z)\) and \(H^2(Q_s;\mathbf Z)\), including torsion. Their finiteness is finiteness of a list of groups and maps for fixed analytic data, not vanishing. In particular, the [fixed degree-six del Pezzo cone germ](metric-lattice-selection.md#a-canonical-smoothing-with-nonzero-local-second-cohomology) has a smoothing with \(b_2=2\); such a component is allowed. Its nonzero classes and their restrictions must be carried into the cap diagram rather than discarded.

Three distinctions remain necessary.

* A fixed **marked analytic germ** and compatible Milnor family give the full-boundary profile in Proposition 1. Merely fixing an abstract analytic isomorphism type while permitting arbitrary changes of its identification with the target link does not fix that target marking. Any resulting germ-automorphism action must be controlled separately.
* A fixed **link diffeomorphism type** does not specify finitely many analytic germs or smoothing components. The theorem does not range over all analytic realizations or all fillings of that link.
* A fixed full-boundary marking does not fix arbitrary **embedded cap faces**. Conditions 2 and 3 are the additional input needed to retain the attaching maps and the marked outer-face diagram.

Within those boundaries, the fixed-germ theorem supplies the analytic half of the [finite cap-profile extension](ade-cap-profile-extension.md). The assembly argument can combine these finite cap diagrams with its finite ADE tube diagrams while keeping nonzero cap cohomology. No global Gromov–Hausdorff extraction statement is asserted here.
