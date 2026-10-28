# Integral gluing across a closed ADE tube

Date: 2026-10-28. Status: new topological degree-bound argument, with its proof recorded below; awaiting independent review. It retains actual closed ADE filling bundles and a fixed smooth core. It does not construct those bundles from a metric tangent cone.

## Result

The projection bound in the [closed-tube carrier theorem](metric-curve-topology.md) can be removed. Once a fixed smooth core, actual closed ADE filling bundles, and nonvanishing limiting boundary Kähler periods are supplied, the integral Mayer–Vietoris sequence itself bounds the primitive degree. No holomorphic projection, transverse ALE metric, inherited root-period regularity, or bound on the differential of the projection is required.

There are two integral points behind this strengthening. First, zero root invariants give the exact integral identity \(H^2(W;\mathbf Z)=\mathbf Z\beta\), where \(\beta\) is pulled back from the oriented base. Second, the possible divisibility of \(\beta|_{\partial W}\) is bounded by the fundamental group of the spherical link. For a fixed boundary manifold fibering over a positive-genus curve, that finite group is intrinsic: it is precisely the set of torsion elements of the boundary fundamental group. Thus its order cannot escape while the boundary is fixed.

The resulting gluing map belongs to a finite set of integral matrices. Rank one makes the primitive global class a generator of one of finitely many kernels. Its boundary periods are consequently bounded integers, whereas the normalized Kähler boundary period stays bounded away from zero.

## Setup

Let \(X_i\) be smooth strict projective Calabi–Yau threefolds with \(b_2(X_i)=1\). Write \(H_i\) for the primitive positive numerical divisor class, \(d_i=H_i^3\), and

\[
[\omega_i]=d_i^{-1/3}H_i.
\tag{1}
\]

Strictness identifies the free part of the divisor lattice with \(H^2(X_i;\mathbf Z)/\mathrm{torsion}\), so \(H_i\) is primitive in that free lattice.

Suppose a fixed compact oriented smooth six-manifold \(K\), with \(m\ge1\) boundary components

\[
\partial K=M_1\sqcup\cdots\sqcup M_m,
\]

embeds by \(f_i:K\hookrightarrow X_i\), and the complementary domain at \(M_a\) is an actual smooth bundle

\[
\pi_i^a:W_i^a\longrightarrow C_i^a
\tag{2}
\]

of nontrivial ADE Milnor or resolution fillings over a closed connected oriented surface. Its boundary bundle has fiber

\[
L_i^a=S^3/\Gamma_i^a.
\]

The identifications \(\partial W_i^a=f_i(M_a)\) are the actual gluing identifications. No marking of the boundary fibration is fixed.

Each \(M_a\) has \(H^2(M_a;\mathbf R)\simeq\mathbf R\). Fix an integral two-cycle \(S_a\) generating the free homology lattice dual to a primitive generator of \(H^2(M_a;\mathbf Z)/\mathrm{torsion}\). Assume a uniform boundary-period lower bound

\[
\left|\int_{S_a}f_i^*\omega_i\right|\ge p_0>0
\quad\text{for all }i,a.
\tag{3}
\]

Smooth Kähler convergence on the fixed boundary collars to classes that are nonzero in \(H^2(M_a;\mathbf R)\) supplies (3). The condition that each period is merely nonzero, with no uniform lower bound, is not enough for the quantitative conclusion below.

## Integral boundary index

Fix one tube and suppress the indices. Let \(\mathcal R\) be its real root local system. The extension-by-zero argument of [metric curve locus, Lemma 1](metric-curve-locus.md#boundary-period-removes-invariant-roots) applies because \(b_2(X)=1\) and the boundary Kähler class is nonzero. It gives

\[
H^0(C;\mathcal R)=0.
\tag{4}
\]

The ADE filling \(F\) is simply connected, \(H^1(F;\mathbf Z)=0\), and \(H^2(F;\mathbf Z)\) is a free abelian group carrying the action dual to that on the root lattice \(H_2(F;\mathbf Z)\). No integral identification by the Cartan pairing is needed. In the integral Serre spectral sequence for \(W\to C\), the only possible terms in total degree two are \(H^2(C;\mathbf Z)\) and \(H^0(C;H^2(F;\mathbf Z))\). The latter is zero by (4), since the finite real root representation and its dual have the same invariant dimension. No differential enters or leaves the former, since \(H^1(F;\mathbf Z)=0\) and the base has dimension two. Therefore

\[
H^2(W;\mathbf Z)=\pi^*H^2(C;\mathbf Z)=\mathbf Z\beta.
\tag{5}
\]

The boundary fiber has

\[
H^1(L;\mathbf Z)=0,
\qquad
H^2(L;\mathbf Z)\simeq H_1(L;\mathbf Z),
\]

where the second group is finite. The boundary Serre sequence gives

\[
0\longrightarrow \mathbf Z\beta|_M
\longrightarrow H^2(M;\mathbf Z)
\longrightarrow H^0\bigl(C;H^2(L;\mathbf Z)\bigr)
\longrightarrow0.
\tag{6}
\]

Write \(e\) for a primitive free generator of \(H^2(M;\mathbf Z)\), and write the free part of \(\beta|_M\) as \(k e\), with \(k\ne0\). Taking the order of the finite quotient in (6) yields

\[
|k|\le\left|H^0\bigl(C;H^2(L;\mathbf Z)\bigr)\right|
\le |H_1(L;\mathbf Z)|
\le |\Gamma|.
\tag{7}
\]

In fact the first finite quotient has order \(|k|\,|\mathrm{torsion}\,H^2(M;\mathbf Z)|\); the weaker bound (7) suffices.

Because the ADE root space is nonzero, (4) excludes \(C=S^2\). Thus \(C\) has positive genus, \(\pi_2(C)=0\), and the homotopy exact sequence of the boundary bundle gives

\[
1\longrightarrow\Gamma\longrightarrow\pi_1(M)
\longrightarrow\pi_1(C)\longrightarrow1.
\tag{8}
\]

The surface group \(\pi_1(C)\) is torsion-free. Consequently every torsion element of \(\pi_1(M)\) lies in \(\Gamma\), and every element of \(\Gamma\) is torsion. Therefore

\[
\boxed{\Gamma=\{\text{torsion elements of }\pi_1(M)\}.}
\tag{9}
\]

The right side is intrinsic to the fixed boundary manifold. In this setting it is a finite subgroup, and its order is fixed even when the fibration marking varies. Hence (7) bounds the free coefficient \(k\) by a constant depending only on \(M\). Since \(H^2(M;\mathbf Z)\) has fixed finite torsion, the full class \(\beta|_M\) belongs to a finite subset of \(H^2(M;\mathbf Z)\).

This is not a claim that a finite torsion subgroup is intrinsic in every finitely generated group. It uses the exact extension (8) with finite kernel and torsion-free quotient.

## Primitive gluing theorem

**Theorem.** Under (1)–(3), the primitive degrees \(d_i\) are uniformly bounded. The bound depends only on the topology of the fixed core with its boundary inclusions and the lower period bound \(p_0\).

**Proof.** The preceding argument applies to each tube. Put

\[
A=H^2(K;\mathbf Z),
\qquad B=\bigoplus_{a=1}^m H^2(M_a;\mathbf Z).
\]

These are fixed finitely generated abelian groups, and the boundary restriction map \(r_K:A\to B\) is fixed. After identifying \(H^2(W_i^a;\mathbf Z)=\mathbf Z\beta_i^a\), the other boundary map is

\[
r_i:\mathbf Z^m\longrightarrow B,
\qquad e_a\longmapsto\beta_i^a|_{M_a}.
\tag{10}
\]

By (7)–(9), only finitely many maps \(r_i\) can occur.

Both \(H^1(W_i^a;\mathbf Z)\) and \(H^1(M_a;\mathbf Z)\) are pulled back isomorphically from \(H^1(C_i^a;\mathbf Z)\). This follows either from the integral Serre sequence or from the fundamental groups, since both the filling and boundary fiber have zero first integral cohomology. Their restriction map is therefore an isomorphism. Thus the preceding boundary map in the integral Mayer–Vietoris sequence is surjective, and that sequence identifies

\[
H^2(X_i;\mathbf Z)
\simeq
\ker\left[
A\oplus\mathbf Z^m
\xrightarrow{\ r_K-r_i\ }B
\right].
\tag{11}
\]

There are only finitely many kernels in the fixed group \(A\oplus\mathbf Z^m\). Each has free rank one, because \(b_2(X_i)=1\). Choose a primitive free generator in each of these finitely many kernels. The class \(H_i\) maps to that generator up to sign and torsion. Hence its free restriction to every \(M_a\) belongs to a finite set. In particular there is \(N<\infty\), determined by the fixed core and boundary topology, such that

\[
\left|\langle f_i^*H_i,[S_a]\rangle\right|\le N
\quad\text{for all }i,a.
\tag{12}
\]

By (1) and (3), for any fixed boundary component,

\[
p_0\le
\left|\int_{S_a}f_i^*\omega_i\right|
=d_i^{-1/3}
\left|\langle f_i^*H_i,[S_a]\rangle\right|
\le Nd_i^{-1/3}.
\]

Therefore

\[
\boxed{d_i\le(N/p_0)^3.}
\tag{13}
\]

No interior metric estimate enters the proof. ∎

## Finite integral restriction profile

The Mayer–Vietoris mechanism has a useful formulation that does not require a bundle or surjectivity in first cohomology. All integral groups and the markings on the fixed boundary must be retained.

**Proposition.** Let \(X_i,H_i,d_i,\omega_i\) satisfy (1), with \(b_2(X_i)=1\). Suppose \(X_i=f_i(K)\cup W_i\) is a decomposition along the fixed collared boundary \(M=\partial K\), where \(K\) is one fixed compact smooth manifold and \(W_i\) may be disconnected. Assume that the integral restriction homomorphisms

\[
\rho_i:H^2(W_i;\mathbf Z)\longrightarrow H^2(M;\mathbf Z)
\tag{14}
\]

belong to a finite list of marked integral profiles: there are finitely many finitely generated abelian groups \(A_\nu\), including their torsion, and homomorphisms \(\rho_\nu:A_\nu\to H^2(M;\mathbf Z)\), such that each \(\rho_i\) becomes one \(\rho_\nu\) after an isomorphism of its source. The target is marked by the fixed boundary identification and is not allowed an uncontrolled automorphism.

If a fixed integral two-cycle \(S\) in \(K\), possibly contained in its boundary, satisfies

\[
\left|\int_S f_i^*\omega_i\right|\ge p_0>0,
\tag{15}
\]

then \(d_i\) is bounded. The bound depends only on the finite profile list, the fixed core restriction map, \([S]\), and \(p_0\).

**Proof.** Integral Mayer–Vietoris identifies the image of

\[
j_i:H^2(X_i;\mathbf Z)\longrightarrow H^2(K;\mathbf Z)\oplus A_\nu
\]

with

\[
Q_\nu=\ker\left[
H^2(K;\mathbf Z)\oplus A_\nu
\xrightarrow{\ r_K-\rho_\nu\ }H^2(M;\mathbf Z)
\right].
\tag{16}
\]

Condition (15) makes \(j_i\) nonzero over \(\mathbf R\). Since \(b_2(X_i)=1\), its real kernel is zero; its integral kernel, which may receive the preceding \(H^1(M;\mathbf Z)\) term, is therefore torsion. The surjection \(H^2(X_i;\mathbf Z)\to Q_\nu\) with torsion kernel consequently induces an isomorphism of free quotients. In particular \(Q_\nu\) has free rank one, and the image of \(H_i\) is a primitive generator of its free quotient, up to sign.

There are finitely many groups (16) as subgroups of their fixed ambient groups. Choose a primitive free generator for each occurring profile. Its core component has a fixed integer evaluation on \([S]\), unaffected by a torsion change of lift. Thus \(|\langle f_i^*H_i,[S]\rangle|\le N\) for one finite \(N\). Equations (1) and (15) give \(d_i\le(N/p_0)^3\). ∎

This proposition is conditional on finite marked integral profiles. Finite-dimensional rational cohomology, fixed generic ADE type, or an unmarked abstract group does not establish that condition. The closed-tube theorem proves it in its particular geometry by bounding the integral boundary classes. Establishing it for actual enhancement fillings is a separate extraction problem.

## Scope

This theorem closes the closed constant-type ADE tube branch under the fixed-core and nonzero limiting boundary-period hypotheses. It strengthens the previous conditional carrier theorem by removing its global Lipschitz projection and base-area assumptions. An actual topological bundle suffices, and root-period normalization is unnecessary for this branch.

The remaining geometric extraction problem is substantial. A generic tangent cone \(\mathbf R^2\times\mathbf C^2/\Gamma\) does not provide an actual bundle over a closed curve. Enhancement points, open strata, and extra topology of the complementary domain can invalidate (5), the surjectivity preceding (11), or both. This note does not infer the required tube topology from Ricci-flat Gromov–Hausdorff convergence.

The argument also makes clear why an arbitrary local foliation does not contradict the result: it has no closed positive-genus base and no fixed global core decomposition satisfying the hypotheses.
