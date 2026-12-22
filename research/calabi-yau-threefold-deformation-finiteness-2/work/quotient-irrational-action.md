# Actual finite conjugacy and quotient families

Date: 2026-10-28.

Status: a generic actual-conjugacy descent theorem and a bounded-source consequence through source Picard rank five. Numerical triviality of every finite action in arbitrary rank is not proved. Independent mathematical review remains pending. All earlier rank-four notes remain frozen.

## The weaker finite-action target

For a strict Calabi–Yau threefold \(Y\), write

\[
\mathcal C_0(Y)=\operatorname{Nef}(Y)\cap c_2(Y)^\perp,
\qquad S=\operatorname{span}_{\mathbf R}\mathcal C_0(Y).
\tag{1}
\]

The new case is

\[
\operatorname{Aut}(Y)\text{ infinite},\qquad
\mathcal C_0(Y)\ne0,\qquad
\mathcal C_0(Y)\cap N^1(Y)_{\mathbf Q}=0.
\tag{2}
\]

The frozen [rational-null theorem](quotient-null-face.md#the-rational-null-sector) already bounds every free quotient once a rational null class exists. In (2), that theorem also excludes a big real null class. The full face is entirely nonbig, and the [polynomial-orbit theorem](quotient-null-dynamics.md#polynomial-orbit-theorem) excludes every infinite-order zero-entropy automorphism.

The proposed universal statement that every finite subgroup acts numerically trivially is stronger than necessary. It is enough, on the relevant geometric generic sources, to have finitely many conjugacy classes of finite free actions under **actual** source automorphisms. The family argument below makes this distinction precise.

## Two actual group mechanisms

The frozen common-product theorem supplies a canonical curve ray \(\mathbf R_{>0}\gamma\) with

\[
DE=q_H(D,E)\gamma,\qquad H\gamma=1,\qquad D,E\in S,
\tag{3}
\]

where \(q_H|_S\) is nondegenerate Lorentzian. Each automorphism acts conformally on this form.

The [representation companion](quotient-irrational-representation.md) gives a rational obstruction space. Let \(W_\gamma\) be the smallest rational subspace of \(N_1(Y)_{\mathbf R}\) containing \(\gamma\), and put

\[
W=W_\gamma+\mathbf Qc_2(Y),\qquad K=\operatorname{Ann}(W)\subset N^1(Y)_{\mathbf Q}.
\tag{4}
\]

Every finite subgroup fixes \(W\) pointwise. If \(\dim K\le3\), the actual pointwise stabilizer of \(W\) in \(\operatorname{Aut}(Y)\) is a finite normal subgroup containing every finite action. Its proof uses reciprocal Perron eigenvalues on the rational lattice \(K\), and the already excluded zero-entropy case. It does not identify the actual automorphism group with an arithmetic group.

The [cone companion](quotient-irrational-cone.md) gives a different conclusion. The projective action on the hyperbolic space associated with \(q_H|_S\) has finite kernel and discrete image. An infinite-order element has translation length

\[
\ell(f)=\frac12\log\!\bigl(d_1(f)d_2(f)\bigr)>0.
\tag{5}
\]

Integral matrices of fixed rank have a positive gap between spectral radius one and the smallest possible larger spectral radius. Together with bounded orders for finite numerical actions, this prevents nonidentity images from accumulating at the identity. The finite kernel follows because a projectively scalar action on \(S\) cannot contain the two distinct forward and inverse Perron eigenvalues of a positive-entropy automorphism.

In particular, when \(\dim S=2\), the actual automorphism group is virtually cyclic. A virtually cyclic group has only finitely many conjugacy classes of finite subgroups: modulo a finite normal subgroup it is cyclic or infinite dihedral, and the latter has two reflection conjugacy classes. Thus (2) with two-dimensional span supplies actual finite conjugacy, without numerical triviality of all finite subgroups.

For \(\dim S\ge3\), the discrete hyperbolic action has not been shown to have a compact quotient or a finite collection of torsion conjugacy classes. Discreteness alone is not substituted for either property.

## The source-rank-five reduction

**Proposition 1.** If \(Y\) satisfies (2) and \(\rho(Y)\le5\), then \(\dim S=2\) and \(\operatorname{Aut}(Y)\) is virtually cyclic.

**Proof.** The frozen dynamics result gives two independent nef Perron classes in \(\mathcal C_0(Y)\), so \(\dim S\ge2\). If \(S=\ker c_2(Y)\), its rational span would give a rational point in the relative interior of the cone. This excludes that possibility.

Source ranks at most three were already excluded in the frozen dynamics theorem. Rank four therefore has \(\dim S=2\). In rank five the only additional possibility is \(\dim S=3\). Put \(U=\ker c_2(Y)\), of dimension four.

If \(F|_U\ne0\), the frozen large-face rationality theorem, applied with \(\dim S=\rho-2=3\), makes \(S\) rational, a contradiction. If \(F|_U=0\), write

\[
F=c_2Q
\tag{6}
\]

with a rational quadratic form \(Q\). Restricting the ample Hodge form to \(U\) shows that \(Q|_U\) is nondegenerate of signature \((1,3)\). The actual automorphism group preserves \(Q|_U\) and the Lorentzian three-space \(S\), hence its negative one-dimensional orthogonal complement.

Choose an actual positive-entropy automorphism. On \(U\), its eigenvalues are

\[
\lambda,\lambda^{-1},\epsilon,\delta,
\qquad \lambda>1,\qquad \epsilon,\delta\in\{1,-1\}.
\tag{7}
\]

The first pair lies in \(S\), while the other two eigenvalues come from its orthogonal directions. The matrix on the integral lattice \(U\cap N^1(Y)_{\mathbf Z}\) has integral characteristic polynomial. Dividing by the two factors \(t-\epsilon,t-\delta\) gives an integral reciprocal quadratic polynomial. Its kernel on \(U\) is a rational two-plane containing the two nef Perron rays. The positive cone between those rays contains a nonzero rational nef Chern-null class, again a contradiction.

Thus \(\dim S=2\), and the actual virtually-cyclic conclusion follows from the cone companion. \(\square\)

The integral characteristic polynomial in this proof is that of an actual automorphism. No semisimple or unipotent Jordan factor is promoted to an automorphism.

## A generic actual-conjugacy bridge

**Theorem 2.** Let \(\mathscr Y\to B\) be a smooth projective finite-type family of strict Calabi–Yau threefolds. Fix a finite abstract group \(G\). Form the retained finite \(H^3\)-isometry tuple space \(T_G\to B\), and the separated étale, initially only locally finite-type, actual free-action space

\[
R_G\longrightarrow T_G.
\tag{8}
\]

Let \(T\) be a smooth integral stratum of \(T_G\). Suppose that the geometric generic source \(Y_{\bar\eta}\) has only finitely many \(\operatorname{Aut}(Y_{\bar\eta})\)-conjugacy classes of faithful free \(G\)-actions. Then all quotients represented by \(R_G|_T\) belong to finitely many of the exact smooth-projective deformation classes.

This hypothesis concerns actual conjugating automorphisms. Finiteness of arithmetic conjugacy classes of cohomological representations would not suffice.

**Proof.** Choose finitely many generic action representatives. Each is defined over a finite extension of \(k(T)\). Normalize \(T\) in those extensions and restrict to nonempty smooth opens where the representative automorphisms, their group relations and their free actions spread. This gives finitely many actual free-action families with smooth projective quotient families

\[
\mathscr Q_i\longrightarrow T_i.
\tag{9}
\]

There is no requirement that these good-open covers extend through every special action point.

Take an arbitrary point \(r\in R_G|_T\), and choose a connected smooth affine finite-type action neighborhood \(U\) containing it. Étaleness makes \(U\to T\) dominant onto an open subset. Its generic action is conjugate to one of the chosen representatives over an algebraic closure of \(k(U)\). A finite field extension defines the conjugating automorphism, and this actual automorphism spreads over a nonempty open of a common finite cover of \(U\) and the corresponding \(T_i\).

On that good open it conjugates the two actual group actions. Their quotient families are consequently isomorphic there. Choose a complex closed point of this common open, with images \(u'\in U\) and \(t'\in T_i\). Then

\[
X_{u'}\simeq Q_{i,t'}.
\tag{10}
\]

The original quotient \(X_r\) and \(X_{u'}\) are fibers of the same smooth projective family over the connected smooth affine base \(U\). Hence \(X_r\) belongs to the deformation class of a fiber of one of the finitely many families (9). Those families have finitely many connected smooth strata, so only finitely many specified deformation classes occur. \(\square\)

If generic conjugacy is first stated for image subgroups rather than labeled actions, there are only finitely many labelings of the fixed finite group \(G\). This does not change the proof.

The construction of (8), including its reduced structures, is inherited from [the frozen action-locus argument](quotient-degree-deformation.md#application-to-an-actual-action-locus). The new step is to spread generic **conjugacies**, rather than require the geometric generic fiber of \(R_G\) itself to be finite. Such a fiber can be infinite when one finite subgroup has infinitely many conjugates.

## Bounded quotients through source rank five

**Theorem 3.** Let \(\mathcal B\) be an algebraically bounded collection of smooth projective strict Calabi–Yau threefolds with \(\rho(Y)\le5\). All finite free quotients of members of \(\mathcal B\) meet finitely many of the problem's specified smooth-projective deformation classes. Using the retained deformation-nef-spectrum theorem and Martinelli–Schreieder–Tasin, the whole quotient collection is algebraically bounded.

There is no bound imposed on quotient Picard rank, no no-divisorial-contraction hypothesis, and no assumption of simple connectedness.

**Proof.** Choose finitely many smooth projective bounded source presentations and relative ample bundles. The retained finite-cover theorem uniformly bounds the order of every finite subgroup, so only finitely many abstract \(G\) occur. For each \(G\), form (8) and choose a finite smooth integral stratification of \(T_G\).

On a stratum with finite geometric generic source automorphism group, there are finitely many generic \(G\)-actions, so Theorem 2 applies.

On a stratum whose geometric generic source has a rational nef Chern-null class, every generic free quotient has one by the frozen pullback/norm equivalence. The globally bounded rational-null sector contains an actual closed quotient fiber of every finite-type connected action neighborhood: after a finite field extension, the accepted semiample numerical representative and its generating sections spread over a nonempty good open. The original special quotient is smoothly deformation-equivalent to that closed fiber. Thus every quotient on such a stratum lies in the deformation saturation of the one globally bounded rational-null sector, independently of the number of action branches.

The remaining generic sources have infinite automorphism group and satisfy (2). Their Picard rank is still at most five. Proposition 1 makes their actual automorphism groups virtually cyclic, and therefore gives finitely many generic conjugacy classes of finite free \(G\)-actions. Theorem 2 applies again.

There are finitely many groups and strata. This proves exact deformation finiteness for all the quotients. The retained [deformation-nef-spectrum theorem, Theorems A–B, pinned commit \(3849a09\)](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/deformation-nef-spectrum.md), used with its recorded evidence status, preserves \(\eta\) along that exact relation and bounds the full deformation saturation by Martinelli–Schreieder–Tasin. It supplies the algebraic-boundedness upgrade. \(\square\)

As before, bounded quotient polarizations pull back to actual canonically \(G\)-linearized ample line bundles of uniformly bounded cube on the sources. This supplies a bounded equivariant selector without requiring numerical triviality of the finite action.

## Arbitrary-rank scope

Theorem 2 works in arbitrary source rank whenever its actual generic conjugacy hypothesis can be proved. The companions establish it in either of the residual situations

\[
\dim\operatorname{span}\mathcal C_0(Y)=2
\quad\text{or}\quad
\dim\operatorname{Ann}(W_\gamma+\mathbf Qc_2(Y))\le3.
\tag{11}
\]

The first permits a virtually cyclic group with nontrivial finite torsion; the second places every finite subgroup inside one finite normal subgroup. Both are weaker than requiring every finite action to be numerically trivial.

The remaining universal problem has source rank at least six and may have both

\[
\dim S\ge3,\qquad \dim K\ge4.
\tag{12}
\]

The available discrete action on a closed convex hyperbolic domain supplies no compact fundamental region or general torsion-conjugacy bound in that range. No actual strict CY3 with a full rational-point-free Chern-null face is constructed here, and no statement of numerical triviality for all finite subgroups in arbitrary rank is claimed. The actual irrational minimal-face example from the frozen geometry note has a larger full face containing rational points and is not a counterexample to this hypothesis.
