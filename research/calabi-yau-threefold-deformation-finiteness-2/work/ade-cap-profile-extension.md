# Integral gluing with nonzero cap cohomology

Date: 2026-10-28. Status: finite-extension and shear argument with explicit marked-data hypotheses; awaiting independent review. It does not extract cap families or face markings from an arbitrary metric limit.

## Result

The cap condition \(H^2(Q;\mathbf Z)=0\) can be replaced by finite marked cap cohomology data. With a fixed outer face decomposition, the integral Mayer–Vietoris extensions and the possible changes of a lifted boundary map have only finitely many possibilities up to a change of generators in the source. Thus nonzero cap second cohomology is not by itself an obstruction to finite global restriction profiles.

The decisive property is the surjection between the two connecting groups in Mayer–Vietoris. For ADE fillings, the interface and its outer seam both have first integral cohomology \(\mathbf Z\), with restriction an isomorphism. Consequently the interior connecting group surjects onto the boundary connecting group. This absorbs the potentially unbounded integral changes of lift, including the free shear terms. The remaining ambiguity is a finite \(\operatorname{Ext}^1\) group.

Together with the [finite-profile degree theorem](adapted-ade-carrier.md#finite-integral-restriction-profile), the result bounds the primitive degree under a fixed core, the marked cap hypotheses below, and one uniformly nonzero normalized Kähler period on a fixed core or boundary two-cycle. Caps may have nonzero \(H^2\) and torsion. Their third cohomology is not part of the required data.

## Marked outer face and local data

Retain an actual decomposition of a complementary domain

\[
W=T\cup_{\coprod_j A_j}\coprod_j Q_j,
\qquad
M=\partial W=N\cup_{\coprod_j E_j}\coprod_j J_j,
\tag{1}
\]

where \(T\to B\) is an ADE filling bundle over a compact connected surface with nonempty boundary. Its filling fiber is \(F\), with spherical boundary \(L\). The interfaces \(A_j\) are the mapping tori of \(F\) over the boundary circles, the seams \(E_j=\partial A_j\) are the corresponding \(L\)-mapping tori, and \(\partial Q_j=A_j\cup_{E_j}J_j\). The intersections are collared, and the usual corner rounding is permitted.

For a sequence of such domains, assume the full outer diagram

\[
(M;N,J_1,\ldots,J_s;E_1,\ldots,E_s)
\tag{2}
\]

is fixed as a diagram of embedded submanifolds and inclusions under the core boundary markings. A finite collection of such marked diagrams also suffices. This is stronger than fixing the abstract diffeomorphism type of \(M\), or the types of the pieces without their embeddings. In particular the number of faces is bounded here; the earlier [single-seam theorem](ade-enhancement-cohomology.md#one-fixed-seam) allowed more freedom because its caps had vanishing second cohomology.

The additional data are the integral cohomology diagrams in degrees one and two. They include the finitely generated source groups of \(T,Q_j,A_j\), all their torsion, and the restriction maps

\[
\begin{aligned}
H^k(T)&\longrightarrow H^k(A_j),\quad H^k(T)\longrightarrow H^k(N),\\
H^k(Q_j)&\longrightarrow H^k(A_j),\quad H^k(Q_j)\longrightarrow H^k(J_j),\\
H^k(A_j)&\longrightarrow H^k(E_j),
\qquad k=1,2.
\end{aligned}
\tag{3}
\]

The outer groups and their maps from (2) keep their fixed markings. The inner groups may be identified by source isomorphisms, but the whole diagram must remain commutative and range over a finite list. In degree two the ADE interface markings must be compatible with the transverse negative Cartan pairing, up to its finite integral isometry group. An arbitrary unrecorded automorphism of a target boundary lattice is not allowed.

The theorem below proves that finite local diagrams (3) assemble into finite global maps \(H^2(W;\mathbf Z)\to H^2(M;\mathbf Z)\). It does not assume that global conclusion as part of its hypotheses.

## Finite extension and lift lemma

**Lemma.** Fix finitely generated abelian groups and homomorphisms in a diagram

\[
\begin{array}{ccccccccc}
0&\longrightarrow&C&\longrightarrow&A&\longrightarrow&P&\longrightarrow&0\\
&&\downarrow c&&\downarrow r&&\downarrow p&&\\
0&\longrightarrow&D&\longrightarrow&B&\longrightarrow&Q&\longrightarrow&0,
\end{array}
\tag{4}
\]

where the lower extension, \(C,P,c,p\) are fixed, while the upper extension and compatible middle map may vary. If \(c:C\to D\) is surjective, only finitely many maps \(r:A\to B\) occur up to an isomorphism of their sources, with the target \(B\) fixed.

**Proof.** The upper extensions with fixed endpoint identifications are classified by \(\operatorname{Ext}^1(P,C)\), which is finite for finitely generated abelian groups: each cyclic torsion summand \(\mathbf Z/n\) of \(P\) contributes \(C/nC\), and free summands contribute zero.

Fix one upper extension and one compatible map \(r_0\), if one exists. Every other compatible map differs from it by a map factoring through \(P\) with image in \(D\). Thus the set of middle maps is a torsor under \(\operatorname{Hom}(P,D)\). For every \(t\in\operatorname{Hom}(P,C)\), the map

\[
\varphi_t(a)=a+\iota_C t(q_A(a))
\tag{5}
\]

is an automorphism of the upper extension, with inverse \(\varphi_{-t}\). Precomposing \(r_0\) by it changes the lift by \(c\circ t\). Put \(K_c=\ker c\). The long exact \(\operatorname{Hom}\)-\(\operatorname{Ext}\) sequence for \(0\to K_c\to C\to D\to0\) gives an injection

\[
\operatorname{coker}\bigl[\operatorname{Hom}(P,C)
\longrightarrow\operatorname{Hom}(P,D)\bigr]
\hookrightarrow\operatorname{Ext}^1(P,K_c).
\tag{6}
\]

The right side is finite. Hence only finitely many lift orbits remain for each of the finitely many upper extensions. This proves the lemma, including all torsion. ∎

In particular, a bound on the number of classes is supplied by \(|\operatorname{Ext}^1(P,C)|\,|\operatorname{Ext}^1(P,K_c)|\), before discarding incompatible extensions. The lemma requires no preferred splitting of either exact sequence. The [algebra companion](ade-cap-extension-algebra.md) records the full integral formulation and the failure of an analogous assertion without control of the connecting-group map.

## Application to the enhancement decomposition

Use integral coefficients throughout. Set

\[
\begin{aligned}
C_W&=\operatorname{coker}\left[
H^1(T)\oplus\bigoplus_jH^1(Q_j)
\longrightarrow\bigoplus_jH^1(A_j)\right],\\
P_W&=\ker\left[
H^2(T)\oplus\bigoplus_jH^2(Q_j)
\longrightarrow\bigoplus_jH^2(A_j)\right].
\end{aligned}
\tag{7}
\]

Define \(D_M,Q_M\) by the corresponding outer diagram, replacing \((T,Q_j,A_j)\) with \((N,J_j,E_j)\). The two Mayer–Vietoris sequences give

\[
0\longrightarrow C_W\longrightarrow H^2(W;\mathbf Z)
\longrightarrow P_W\longrightarrow0,
\qquad
0\longrightarrow D_M\longrightarrow H^2(M;\mathbf Z)
\longrightarrow Q_M\longrightarrow0.
\tag{8}
\]

The second exact sequence is fixed by (2). Since an ADE filling and its spherical boundary both have zero first integral cohomology, restriction gives isomorphisms

\[
H^1(A_j;\mathbf Z)\xrightarrow{\simeq}H^1(E_j;\mathbf Z)=\mathbf Z.
\tag{9}
\]

The induced map \(C_W\to D_M\) is therefore surjective: it is the map of cokernels induced by the isomorphism on the direct sums in (9). Naturality gives the corresponding map \(P_W\to Q_M\). Finite possibilities for (3) give finite possibilities for these endpoint groups and maps. Apply the lemma to (8).

**Theorem.** Under the actual decomposition (1), the fixed marked outer data (2), and finitely many local integral diagrams (3), the complete restriction maps

\[
H^2(W;\mathbf Z)\longrightarrow H^2(M;\mathbf Z)
\tag{10}
\]

belong to a finite list up to isomorphism of the source, with their target boundary marking fixed. No vanishing of \(H^2(Q_j;\mathbf Z)\) is required.

This controls extension and lift ambiguity, not just the rational rank of (10). The unrestricted third cohomology of the caps cannot create an extra ambiguity in this degree-two Mayer–Vietoris argument.

**Primitive degree corollary.** Let \(X_i\) be strict projective Calabi–Yau threefolds with \(b_2(X_i)=1\), primitive positive integral class \(H_i\), degree \(d_i=H_i^3\), and \([\omega_i]=d_i^{-1/3}H_i\). Suppose one fixed compact core \(K\) embeds in every \(X_i\), and every complementary domain has the above actual decomposition with finite marked local diagrams. If one fixed integral two-cycle \(S\subset K\), possibly on its boundary, satisfies

\[
\left|\int_S f_i^*\omega_i\right|\ge p_0>0,
\tag{11}
\]

then \(d_i\le(N/p_0)^3\) for a constant \(N\) depending only on the finite local diagrams, the fixed core boundary inclusion maps, and \([S]\).

Indeed, the theorem supplies finitely many complete integral restriction profiles for the complementary domains. The [frozen global gluing proposition](adapted-ade-carrier.md#finite-integral-restriction-profile) then puts the primitive \(H_i\) in one of finitely many rank-one free gluing kernels. Its evaluation on \([S]\) is a bounded integer. Combining that integer bound with (11) proves the assertion. No new assumption of first-cohomology surjectivity in the global core decomposition is needed.

## Why the ADE tube diagram is finite

For fixed outer data (2), the generic tube portion of (3) has finite possibilities in the indicated root markings. First, \(N\to B\) has an exact fundamental-group sequence

\[
1\longrightarrow\Gamma\longrightarrow\pi_1(N)
\longrightarrow\pi_1(B)\longrightarrow1.
\tag{12}
\]

The punctured surface has \(\pi_2(B)=0\) and torsion-free fundamental group. Thus \(\Gamma\) is precisely the finite set of torsion elements of the fixed group \(\pi_1(N)\). Its order is fixed, so only finitely many ADE fiber lattices occur. Their negative-definite integral intersection forms have finite isometry groups.

The groups \(H^2(T;\mathbf Z)\) and \(H^2(A_j;\mathbf Z)\) are invariant sublattices of the dual root lattice. Their restrictions are induced by inclusion of invariant subspaces and parallel transports in the finite root-isometry group. Therefore they have only finitely many simultaneous possibilities in root-compatible markings. The groups \(H^2(N;\mathbf Z)\) and \(H^2(E_j;\mathbf Z)\) are finite, so homomorphisms to these fixed groups from the bounded-rank tube groups also have finitely many possibilities.

In degree one, restriction identifies \(H^1(T;\mathbf Z)\) with the fixed \(H^1(N;\mathbf Z)\), and \(H^1(A_j;\mathbf Z)\) with the fixed \(H^1(E_j;\mathbf Z)\). The maps between them are the fixed outer restriction maps. Hence no uncontrolled change of a base-surface marking creates an extra degree-one matrix.

This argument retains the requirement that the cap interface markings in (3) agree with these root markings up to the finite Cartan isometry group. It does not identify an arbitrary diffeomorphism of an interface with such an isometry.

## Analytic cap input and remaining scope

A fixed marked reduced isolated complex analytic germ is stronger data than a fixed link diffeomorphism type. A Milnor representative of its miniversal deformation has a trivial smooth boundary family, and a smoothing component has a well-defined Milnor fiber relative to that boundary up to isotopy; see [Némethi–Popescu-Pampu, §5.1 after Definition 5.1.1, items (i) and (iii), pp. 565–566](https://www.renyi.hu/~nemethi/plmscyclic.pdf). Consequently finitely many fixed germs and their actual Milnor boundary markings supply finitely many full cap-to-boundary cohomology maps, without any assertion that cap \(H^2\) vanishes. The intervening item (ii) is specific to rational surface singularities and is not used.

To obtain the diagrams (3), one must additionally control the cap boundary partition \(A_j\cup_{E_j}J_j\), its embedding in the fixed outer faces, and its ADE interface marking. A family preserving those faces and interface markings gives the required finite cap diagrams by relative smooth triviality. The [analytic companion](ade-cap-analytic-family.md) records the precise source and marking hypotheses. Arbitrary reattachment of a fixed cap along its unmarked boundary is not covered.

One concrete sufficient condition is that the labeled cuts defining the boundary faces extend across the central deformation parameter and are transverse there. Compactness gives uniform transversality after shrinking, and their zero sets become normal graphs over fixed cuts in the marked link. The resulting boundary isotopies fix the partition throughout the small family. The actual identifications of those faces with the global gluing diagram must agree with these family markings up to isotopy or a specified finite diagram action. On an ADE attaching face, its actual base circle and negative-definite fiber lattice must also be identified as above.

**Analytic cap corollary.** Suppose a normalized rank-one sequence has a fixed compact core, actual ADE bundle-and-cap decompositions (1), and fixed full outer face diagrams (2). Suppose its caps are actual smooth Milnor representatives of finitely many fixed marked reduced isolated analytic germs, with the compatible boundary-partition and interface markings just described. Then their assembled integral restriction maps have finitely many profiles. A uniformly nonzero period on one fixed core or boundary two-cycle therefore bounds the primitive degree by the preceding corollary.

This conclusion allows non-LCI caps with nonzero \(H^2\); the known degree-six del Pezzo cone smoothing is not excluded merely because its second Betti number is two. It still must satisfy the actual attachment and marking hypotheses to occur in this corollary. Fixed link topology, unmarked analytic isomorphism type, or a collection of abstract cap manifolds is not substituted for those hypotheses.

The new theorem therefore treats non-LCI caps with nonzero second cohomology when these marked local analytic data are available. It does not infer them from “canonical Gorenstein,” a metric tangent cone, or a fixed spherical link. The global extraction issue is left to the separate metric route.
