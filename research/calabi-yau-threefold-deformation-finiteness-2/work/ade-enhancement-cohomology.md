# Integral cohomology across an ADE enhancement cap

Date: 2026-10-28. Status: new enhancement-gluing theorem with a complete conditional proof below, awaiting independent review. The theorem requires actual filling and cap decompositions and a fixed decomposition of the outer boundary. It does not construct them from Gromov–Hausdorff convergence.

## Result

An enhancement cap can restore the integral marking that an open curve stratum otherwise loses. Suppose the generic part is an ADE filling bundle over a punctured compact curve and every enhancement cap has vanishing first and second integral cohomology. Then the entire complementary domain has

\[
H^1(W;\mathbf Z)=\pi^*H^1(C;\mathbf Z),
\qquad
H^2(W;\mathbf Z)=\mathbf Z\beta,
\qquad
\beta=\pi^*[C]^*.
\tag{1}
\]

No hypothesis on the invariant root space is needed: the caps remove its contribution in the Mayer–Vietoris sequence.

The outer boundary need not be a bundle over the closed curve. Write it as the generic link-bundle face together with the outer cap faces. If these faces and their intersections are fixed under the embeddings of a fixed smooth core, the actual class \(\beta|_{\partial W}\) belongs to a finite set of integral cohomology classes. More strongly, one fixed embedded cooriented seam around one cap suffices: its Gysin map applied to a primitive circle class determines \(\beta|_{\partial W}\) up to sign. The other seams and even the number of caps may vary, provided that number is finite in each domain.

Consequently, in the normalized Picard-one Calabi–Yau setting, a uniform nonzero boundary Kähler period bounds the primitive degree. No transverse ALE metric, holomorphic root-period normalization, or differential estimate for the projection is used. The base may have any genus, including zero.

## Actual decomposition

Let \(C\) be a closed connected oriented surface. Remove the interiors of \(s\ge1\) disjoint disks and put

\[
B=C\setminus\bigcup_{j=1}^{s}\operatorname{int}(D_j).
\]

Let \(T\to B\) be an actual smooth oriented bundle of compact ADE Milnor or resolution fillings \(F\). Set \(L=\partial F\), a spherical space form. The boundary of \(T\), before smoothing corners, has faces

\[
N\longrightarrow B,
\qquad
A_j\longrightarrow\partial D_j,
\qquad
E_j=N\cap A_j=\partial A_j.
\tag{2}
\]

Here \(N\to B\) is the \(L\)-bundle, \(A_j\to S^1\) is the mapping torus of the actual monodromy on \(F\), and \(E_j\to S^1\) is its boundary \(L\)-mapping torus.

Attach compact connected oriented six-manifolds \(Q_j\) along the whole faces \(A_j\). Write

\[
\partial Q_j=A_j\cup_{E_j}J_j,
\qquad
W=T\cup_{\bigsqcup A_j}\bigsqcup Q_j,
\qquad
M=\partial W=N\cup_{\bigsqcup E_j}\bigsqcup J_j.
\tag{3}
\]

The indicated faces are collared, their intersections are precisely the indicated \(E_j\), and the usual smoothing of corners does not change any of the cohomology maps. Assume the pieces and intersections in (2)–(3) are connected. Finite disjoint unions can be handled componentwise when their incidence graph is specified.

Assume the cap conditions

\[
H^1(Q_j;\mathbf Z)=H^2(Q_j;\mathbf Z)=0.
\tag{4}
\]

Choose maps \(u_j:Q_j\to D_j\) agreeing with the mapping-torus projection on \(A_j\), and matching the base projection on a gluing collar. They give a global map \(\pi:W\to C\). Such smooth maps always exist for the stated collared topological decomposition: write the boundary-circle map as \(a\mapsto e^{\mathrm i\theta(a)}\), multiply it on an inward collar by a smooth radial cutoff that starts at one and becomes identically zero, and extend by the disk center on the remaining cap. Choose the radial coordinate to agree with the base collar near the attachment. Thus no geometric fibration inside a cap is an extra hypothesis of the cohomology theorem. If an actual holomorphic or singular-fibration map is available, it can be used instead. No bundle assertion is made for \(J_j\to D_j\).

An actual isolated hypersurface Milnor fiber of complex dimension three has the homotopy type of a finite bouquet of three-spheres, so it satisfies (4). This is Milnor's Theorem 6.5; its use concerns the actual cap, not every topological or metric filling with the same boundary. A cap identified with an appropriate truncation must still satisfy (4), which does not follow from the boundary germ alone.

## Cohomology of the interior

Write \(R^*=H^2(F;\mathbf Z)\), the free lattice dual to the transverse root lattice. Since \(F\) is simply connected and \(B\) retracts onto a graph, the integral Serre sequence gives

\[
H^1(T;\mathbf Z)=H^1(B;\mathbf Z),
\qquad
H^2(T;\mathbf Z)=H^0(B;R^*).
\tag{5}
\]

For the mapping torus \(A_j\),

\[
H^1(A_j;\mathbf Z)=\mathbf Z,
\qquad
H^2(A_j;\mathbf Z)=\ker(h_j^*-1:R^*\to R^*),
\tag{6}
\]

where \(h_j\) is the actual monodromy. Restriction from (5) to any one group in (6) is injective: a globally invariant vector remains the same lattice vector after restricting its monodromy conditions to one loop. In particular,

\[
H^2(T;\mathbf Z)\longrightarrow\bigoplus_j H^2(A_j;\mathbf Z)
\quad\text{is injective}.
\tag{7}
\]

Because the cover in (3) has a tree-shaped incidence graph, its degree-zero Mayer–Vietoris map is surjective. Using (4) and (7), the relevant integral sequence reduces to

\[
0\longrightarrow H^1(W;\mathbf Z)
\longrightarrow H^1(B;\mathbf Z)
\xrightarrow{\ r\ }\mathbf Z^s
\xrightarrow{\delta_W}H^2(W;\mathbf Z)
\longrightarrow0.
\tag{8}
\]

With the boundary orientations induced from \(B\), the image of \(r\) is the saturated subgroup

\[
\{(a_1,\ldots,a_s):a_1+\cdots+a_s=0\}.
\tag{9}
\]

Its kernel is the pullback of \(H^1(C;\mathbf Z)\). Therefore \(H^2(W;\mathbf Z)\simeq\mathbf Z\). Naturality with the Mayer–Vietoris sequence for \(C=B\cup\bigsqcup D_j\) identifies the generator with \(\beta=\pi^*[C]^*\). This proves (1), including its integral primitivity.

The computation retains all global root invariants and proves that their classes do not extend across the caps. It does not discard them by rationalization or replace them by a chosen exceptional sphere.

## The outer boundary class

Because \(H^1(L;\mathbf Z)=0\), pullback from each base circle gives integral isomorphisms

\[
H^1(A_j;\mathbf Z)\xrightarrow{\simeq}H^1(E_j;\mathbf Z)\simeq\mathbf Z.
\tag{10}
\]

Let \(\eta_j\) denote the primitive circle class in \(H^1(E_j;\mathbf Z)\), regarded as an element of \(\bigoplus_jH^1(E_j;\mathbf Z)\) with zero other components. Boundary Mayer–Vietoris has a connecting map

\[
\delta_M:\bigoplus_jH^1(E_j;\mathbf Z)\longrightarrow H^2(M;\mathbf Z).
\tag{11}
\]

Restriction from the interior Mayer–Vietoris sequence to the boundary sequence commutes with the connecting maps. Combining (8)–(10) therefore gives the precise formula

\[
\boxed{\beta|_M=\delta_M(\eta_j)\quad\text{for every }j,}
\tag{12}
\]

with consistent induced orientations. Changing an orientation changes only the corresponding sign.

Formula (12) is the integral replacement for a boundary-fibration marking. It does not require the entire \(M\) to be an \(L\)-bundle over \(C\).

There is also a useful necessary condition. Boundary Mayer–Vietoris starts in the relevant degree as

\[
H^1(N;\mathbf Z)\oplus\bigoplus_jH^1(J_j;\mathbf Z)
\longrightarrow\mathbf Z^s
\xrightarrow{\delta_M}H^2(M;\mathbf Z).
\tag{13}
\]

The image of \(H^1(N;\mathbf Z)=H^1(B;\mathbf Z)\) is the subgroup (9). Since each \(J_j\) meets only \(E_j\), any nonzero image from \(H^1(J_j;\mathbf Z)\to H^1(E_j;\mathbf Z)\) kills the remaining rank-one quotient over \(\mathbf Q\). Hence

\[
\beta|_M\ne0\text{ in }H^2(M;\mathbf Q)
\quad\Longleftrightarrow\quad
H^1(J_j;\mathbf Z)\longrightarrow H^1(E_j;\mathbf Z)
\text{ is zero for every }j.
\tag{14}
\]

In that case there is an exact sequence

\[
0\longrightarrow\mathbf Z\beta|_M
\longrightarrow H^2(M;\mathbf Z)
\longrightarrow
\ker\left[H^2(N;\mathbf Z)\oplus\bigoplus_jH^2(J_j;\mathbf Z)
\longrightarrow\bigoplus_jH^2(E_j;\mathbf Z)\right]
\longrightarrow0.
\tag{15}
\]

This explicitly retains the outer cap cohomology. In particular, it does not identify \(H^2(M)\) with the base line when the cap faces contribute additional classes.

## Fixed boundary face theorem

**Proposition.** Consider any collection of decompositions (2)–(4). Suppose their outer boundaries are identified with one fixed manifold \(M\), and those identifications preserve the actual face decomposition

\[
M=N\cup_{\bigsqcup E_j}\bigsqcup J_j
\tag{16}
\]

as submanifolds with collared intersections. Then their integral classes \(\beta|_M\) belong to a finite subset of \(H^2(M;\mathbf Z)\).

**Proof.** The connecting map (11) is determined by the fixed decomposition (16), so it is fixed. Each fixed group \(H^1(E_j;\mathbf Z)\) is infinite cyclic. The actual fibration class is one of its two primitive generators by (10). Formula (12) therefore places \(\beta|_M\) in the finite set

\[
\{\pm\delta_M(e_j):1\le j\le s\},
\tag{17}
\]

where \(e_j\) is any fixed primitive generator of \(H^1(E_j;\mathbf Z)\). In fact one fixed seam already gives a set of at most two possibilities. ∎

No bound on \(|\Gamma|\), no vanishing of \(H^4(Q_j;\mathbf Z)\), and no bound on the cap's higher topology is needed for this proposition. The fixed face decomposition supplies an actual integral connecting-map marking, which is stronger than a bound on the divisibility of an otherwise moving class.

The hypothesis concerns the markings induced by the fixed core. It is not enough merely to know that the abstract pieces \(N,J_j,E_j\) lie in finitely many diffeomorphism types while allowing arbitrary unrecorded gluing maps on \(M\).

## One fixed seam

**Proposition.** In a collection of decompositions (2)–(4), suppose only that the outer boundary is identified with a fixed manifold \(M\), and at least one cap seam is identified with a fixed embedded cooriented hypersurface

\[
\iota:E\hookrightarrow M.
\tag{30}
\]

Then \(H^1(E;\mathbf Z)=\mathbf Z\), and, for either fixed primitive generator \(e\),

\[
\boxed{\beta|_M\in\{\iota_!e,-\iota_!e\}.}
\tag{31}
\]

Here \(\iota_!:H^1(E;\mathbf Z)\to H^2(M;\mathbf Z)\) is the integral Gysin map for the oriented normal line. A fixed cooriented ambient isotopy class of the seam is enough. More generally, finitely many such classes give finitely many possible restrictions.

**Proof.** The actual seam is an \(L\)-mapping torus. Since \(H^1(L;\mathbf Z)=0\), its circle pullback class is a primitive generator of \(H^1(E;\mathbf Z)\), hence equals \(e\) or \(-e\). The component of the connecting map (11) from that seam is exactly \(\iota_!\), up to the consistent coorientation sign.

For an integral description of this identification, take a cooriented collar \(E\times(-\varepsilon,\varepsilon)\subset M\). The integral Thom class of the oriented normal interval lies in degree one; cup product with a class of \(H^1(E;\mathbf Z)\), followed by extension from the collar to \(M\), is the Gysin construction. It is also the relative-cohomology construction of the Mayer–Vietoris connecting map for the two sides of the seam. Thus the equality is integral, including torsion. In differential-form notation the same map sends a closed one-form \(\alpha\) on \(E\) to the class represented in the collar by \(d\chi(t)\wedge\alpha\), where \(\chi\) changes from zero to one across the collar. Formula (12) now gives (31). An ambient isotopy induces the same map on cohomology, proving the final assertion. ∎

No marking of the fibration on \(E\) is needed beyond recognizing it as the actual seam: its first integral cohomology has only two primitive generators. The seam is two-sided and separates its cap face from the remainder of \(M\); that actual incidence is part of its role in (3).

In this proposition the numbers \(s_i\) of caps need not have a common bound. Each \(W_i\) has a finite decomposition with \(s_i\ge1\); selecting one seam with the stated fixed embedding is sufficient. Likewise, the genus, all remaining face markings, and the higher topology of the caps may vary.

## Primitive degree bound

**Theorem.** Let \(X_i\) be strict projective Calabi–Yau threefolds with \(b_2(X_i)=1\), primitive positive class \(H_i\), degree \(d_i=H_i^3\), and

\[
[\omega_i]=d_i^{-1/3}H_i.
\tag{18}
\]

Assume a fixed compact smooth core \(K\) embeds in each \(X_i\). Suppose every complementary component is a domain \(W_i^a\) of the actual form (2)–(4), with \(s_a\ge1\), and the corresponding outer face decompositions on the fixed boundary components \(M_a\subset\partial K\) are fixed as in (16). Assume the boundary Kähler classes stay uniformly away from zero: after choosing any fixed norm on \(H^2(\partial K;\mathbf R)\),

\[
\|[\omega_i|_{\partial K}]\|\ge p_0>0.
\tag{19}
\]

Then the primitive degrees \(d_i\) are uniformly bounded.

**Proof.** By (1), identify \(H^2(W_i^a;\mathbf Z)=\mathbf Z\beta_i^a\). By the proposition, their boundary restriction maps

\[
r_i:\mathbf Z^m\longrightarrow H^2(\partial K;\mathbf Z)
\tag{20}
\]

belong to a finite set. The core restriction map

\[
r_K:H^2(K;\mathbf Z)\longrightarrow H^2(\partial K;\mathbf Z)
\]

is fixed. Integral Mayer–Vietoris therefore maps \(H^2(X_i;\mathbf Z)\) surjectively onto one of finitely many groups

\[
G_i=\ker\left[H^2(K;\mathbf Z)\oplus\mathbf Z^m
\xrightarrow{\ r_K-r_i\ }H^2(\partial K;\mathbf Z)\right].
\tag{21}
\]

Here the preceding \(H^1\) map need not be surjective; the outer cap faces may contribute extra first cohomology. Nevertheless the kernel of \(H^2(X_i;\mathbf Z)\to G_i\) is torsion. Indeed, over \(\mathbf R\) the source has dimension one and is spanned by \([\omega_i]\). Condition (19) makes its restriction to the boundary, and hence to the pieces, nonzero. Thus restriction is injective over \(\mathbf R\).

A surjection of finitely generated abelian groups with torsion kernel induces an isomorphism of their free quotients. Consequently

\[
H^2(X_i;\mathbf Z)/\mathrm{torsion}
\simeq G_i/\mathrm{torsion}.
\tag{22}
\]

Each \(G_i\) has free rank one. Primitivity of \(H_i\) and the finiteness of the groups (21), inside one fixed ambient group, place the free boundary restrictions \(H_i|_{\partial K}\) in a finite set. Let their norms be bounded by \(N\). From (18) and (19),

\[
p_0\le d_i^{-1/3}\|H_i|_{\partial K}\|\le Nd_i^{-1/3},
\qquad
\boxed{d_i\le(N/p_0)^3.}
\tag{23}
\]

No bound on the torsion of \(H^2(X_i;\mathbf Z)\), or on the preceding integral Mayer–Vietoris cokernel, was assumed: it does not change the free primitive generator in (22). ∎

Unlike the closed nontrivial ADE bundle theorem, this result does not exclude a rational base at the outset. The caps kill global root classes, and their seam circle classes supply the marking used in (12).

**Single-seam corollary.** The primitive degree theorem remains valid if its fixed-outer-face hypothesis is replaced by the following weaker condition: for each complementary boundary component \(M_a\subset\partial K\), at least one actual cap seam belongs to a fixed finite collection of embedded cooriented ambient isotopy classes in \(M_a\). Each complementary domain must still have a finite decomposition of the form (2)–(4), but no uniform bound on its number of caps is required.

Indeed, (31) supplies the same finite set of integral restriction maps (20). The remainder of the proof, including the torsion-kernel argument (22) and the degree bound (23), is unchanged. The number of complementary components remains bounded by the fixed core boundary; only the number of caps within each component is allowed to vary without a uniform bound.

## What an unmarked boundary still controls

The following calculation is useful when only the total outer manifold \(M\) is fixed and the face decomposition has not been controlled. It does not substitute for (16).

Assume in addition that

\[
H^4(Q_j;\mathbf Z)=0.
\tag{24}
\]

This holds for actual isolated hypersurface Milnor fibers of complex dimension three. Conditions (4) imply \(H_1(Q_j;\mathbf Z)=0\): \(H^1=0\) removes its free part and \(H^2=0\) removes its torsion by the universal coefficient theorem. Poincaré–Lefschetz duality and the pair sequence, together with (24), then give

\[
H_1(\partial Q_j;\mathbf Z)=0.
\tag{25}
\]

Put \(e=\exp H_1(L;\mathbf Z)\), with \(e=1\) for a trivial group. The mapping-torus sequence gives

\[
0\longrightarrow H_1(L;\mathbf Z)_{h_j}
\longrightarrow H_1(E_j;\mathbf Z)
\longrightarrow\mathbf Z\longrightarrow0.
\tag{26}
\]

The map from \(H_1(E_j)\) to \(H_1(A_j)=\mathbf Z\) is exactly the last map in (26). Homology Mayer–Vietoris for \(\partial Q_j=A_j\cup J_j\), using (25), shows that

\[
H_1(J_j;\mathbf Z)
\text{ is a quotient of }H_1(L;\mathbf Z)_{h_j}.
\tag{27}
\]

Indeed, a class \((0,y)\in H_1(A_j)\oplus H_1(J_j)\) must come from \(H_1(E_j)\), and its preimage lies in the kernel in (26). Thus \(H_1(J_j)\) is finite and killed by \(e\). In particular \(H^1(J_j)=0\), so \(\beta|_M\) is nonzero and (15) holds.

The groups \(H^2(N;\mathbf Z)\) and \(H^2(E_j;\mathbf Z)\) are invariant subgroups of \(H^2(L;\mathbf Z)\), hence finite and killed by \(e\). By (27) and the universal coefficient theorem, the torsion of every \(H^2(J_j;\mathbf Z)\) is also killed by \(e\). Therefore the torsion of the rightmost group in (15) is killed by \(e\).

Write the image of \(\beta|_M\) in the free cohomology lattice as \(k v\), where \(v\) is primitive and \(k\ge1\). Sequence (15) now gives

\[
\boxed{k\mid e.}
\tag{28}
\]

To see the divisibility directly, lift \(v\) to \(H^2(M;\mathbf Z)\). Its image in the quotient by \(\mathbf Z\beta|_M\) is torsion, so multiplication by \(e\) kills it. Thus \(ev=n\beta|_M\) for an integer \(n\), up to the chosen integral lift; passing to the free quotient gives \(e=nk\).

This bound is independent of the number of caps. However (15) also gives

\[
b_2(M)=1+\sum_j b_2(J_j).
\tag{29}
\]

When the right side exceeds one, bounded divisibility does not select finitely many primitive directions in the fixed lattice \(H^2(M;\mathbf Z)/\mathrm{torsion}\). Thus (28) alone is insufficient for the marked gluing theorem. Formula (12) supplies the missing direction precisely when the outer face decomposition is fixed.

For comparison, if the generic face \(N\) itself is fixed, its link group is intrinsically bounded even for a rational closed base. Since the punctured base \(B\) has \(\pi_2(B)=0\) and torsion-free fundamental group,

\[
1\longrightarrow\Gamma\longrightarrow\pi_1(N)\longrightarrow\pi_1(B)\longrightarrow1,
\]

so \(\Gamma\) is exactly the set of torsion elements of \(\pi_1(N)\). This is a useful weaker source of the exponent bound in (28), but it is unnecessary when the full marked decomposition gives (12).

## Remaining extraction problem

The theorem supplies an actual enhancement mechanism beyond the closed constant-type branch: an open ADE filling bundle, caps satisfying (4), and one controlled outer seam per complementary domain suffice for a degree bound. The topology inside the caps and their finite number may vary, and their outer faces need not remain spherical-link bundles over disks.

The missing metric theorem would have to construct those domains, the punctured-base bundle, and a controlled embedded seam from a Ricci-flat limit. A cap projection is not a further obstacle at the topological level, because the collar extension above supplies one. Generic ADE tangent cones alone do not provide the required decomposition. Caps with nonzero \(H^2(Q_j;\mathbf Z)\), nonisolated smoothing topology not satisfying (4), uncontrolled seams, or a singular set not covered by finitely many such caps in each domain remain outside the result.

The [predecessor map](predecessor-route-map.md#closed-ade-tube-and-normalization) records earlier exterior-index and cap-torsion warnings. The present conclusion uses the actual cap-seam connecting map (12), rather than assuming that those exterior indices are automatically bounded.

## Source

* John Milnor, *Singular Points of Complex Hypersurfaces*, Annals of Mathematics Studies 61 (1968), Theorem 6.5, pp. 57–58: an isolated hypersurface Milnor fiber of complex dimension \(n\) has the homotopy type of a bouquet of \(n\)-spheres. [Publisher DOI](https://doi.org/10.1515/9781400881819); [consulted reproduction of the original text](https://djvu.online/file/kCFrJq27uCPRi). The remaining statements above are the displayed integral Serre, Mayer–Vietoris, universal-coefficient, and duality deductions.
