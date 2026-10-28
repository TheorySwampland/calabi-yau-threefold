# Integral restriction from a resolution cap

Date: 2026-10-28. Status: new deductions with complete arguments at the stated geometric scope, awaiting independent review.

## Result

Let \((U,p)\) be an isolated normal complex threefold germ, and let

\[
f:Y\longrightarrow U
\]

be a proper Kähler resolution which is an isomorphism over \(U\setminus\{p\}\). A projective resolution is sufficient. Choose a sufficiently small conical representative of the germ with smooth link \(L\), and let \(W\) be its resolved compact cap. Thus \(\partial W=L\), using \(f\) away from the exceptional fiber, and \(W\) retracts onto that fiber. These are actual resolution-cap data, not data inferred from a tangent cone.

**Theorem A.** The integral restriction map is surjective:

\[
\boxed{H^2(W;\mathbf Z)\longrightarrow H^2(L;\mathbf Z)
\text{ is onto}.}
\tag{1}
\]

Neither rationality nor crepancy is needed for this assertion. The proof combines the real decomposition theorem with torsion-freeness of \(H_3(W;\mathbf Z)\); it does not assert that this third homology group vanishes.

**Theorem B.** Suppose rank-one strict projective Calabi–Yau threefolds \(X_i\) have a fixed compact smooth core \(K\), and every complementary cap is an actual resolution cap as above, with its actual attaching identification to a component of \(M=\partial K\). The isolated germs and resolutions may vary. If a fixed integral two-cycle \(S\) in \(K\) has normalized Kähler period bounded away from zero, then the primitive ample cubes of \(X_i\) are bounded.

This conclusion needs no finite list of germs or models, and no bound on the action of the attaching diffeomorphisms on boundary cohomology. It does require the actual proper Kähler resolution structure of every cap.

For one fixed canonical germ, a separate argument also shows that all smooth crepant models have isomorphic integral \(H^2\) restriction diagrams over the canonical link, without counting those models. This is recorded below because it directly addresses the fixed-germ question.

## Real restriction

The standard local consequence of the decomposition theorem is

\[
H^k(W;\mathbf R)\longrightarrow H^k(L;\mathbf R)
\text{ is onto for }k<3.
\tag{2}
\]

For algebraic resolutions this is stated explicitly in [Weber, *Purity at the end*, arXiv:0809.1885v3, Remark 15](https://arxiv.org/pdf/0809.1885v3). The proper Kähler analytic scope follows from [Saito, *Some remarks on decomposition theorem for proper Kähler morphisms*, arXiv:2204.09026v5, Theorem 1](https://arxiv.org/pdf/2204.09026v5), applied to the constant real Hodge module. The corrected 2022 theorem is sufficient; no algebraization of the germ or its line bundles is used.

Here is the local sheaf argument fixing the natural map in (2). Embed a representative of \(U\) as a closed analytic subspace of a complex ball and compose \(f\) with that embedding. This is a proper Kähler map from a complex manifold to a complex manifold. Its direct-image decomposition, restricted back to \(U\), contains

\[
Rf_*\mathbf R_Y[3]\simeq IC_U\oplus C_p,
\tag{3}
\]

where \(C_p\) is a sum of shifted complexes supported at \(p\). The full-support intersection complex occurs with multiplicity one, since \(f\) is an isomorphism on the punctured germ. If \(j:U\setminus\{p\}\hookrightarrow U\), then the isolated-point description gives

\[
IC_U[-3]\simeq\tau_{\le2}Rj_*\mathbf R_{U\setminus\{p\}}.
\tag{4}
\]

Choose the inclusion of the summand \(IC_U\) in (3) to restrict to the identity on the punctured germ. Its composite with the natural restriction to \(Rj_*\mathbf R[3]\) is the canonical map in (4), by adjunction. On the degree-two stalk it is an isomorphism. Proper base change and the local cap retraction identify the source stalk with \(H^2(W;\mathbf R)\), while the punctured germ retracts to \(L\). This proves the required real surjectivity for the actual restriction map.

The decomposition is used only with real coefficients. It is not asserted to split integrally.

## Torsion-free third homology

**Lemma 1.** For a smooth resolution cap of an isolated complex threefold germ, \(H_3(W;\mathbf Z)\) is free abelian. Proper Kählerness is not required for this lemma.

**Proof.** Principalize the ideal of the exceptional fiber on the smooth resolution. This is achieved by a finite sequence of blowups along smooth compact centers inside that fiber. Nontrivial centers have complex dimension zero or one. The resulting exceptional fiber \(E\) is a simple normal crossing divisor in a smooth threefold, and the resulting cap \(\widetilde W\) retracts onto \(E\).

Write \(E^{[a]}\) for the disjoint union of intersections of \(a+1\) distinct irreducible components. The integral Mayer–Vietoris homology spectral sequence is

\[
E^1_{a,b}=H_b(E^{[a]};\mathbf Z)
\Longrightarrow H_{a+b}(E;\mathbf Z).
\tag{5}
\]

Its terms in total degree three can only be

\[
E^1_{0,3}=\bigoplus_\nu H_3(E_\nu;\mathbf Z),
\qquad
E^1_{1,2}=\bigoplus_{\nu<\mu}H_2(E_\nu\cap E_\mu;\mathbf Z).
\tag{6}
\]

Each \(E_\nu\) is a compact smooth oriented real four-manifold, so \(H_3(E_\nu;\mathbf Z)\simeq H^1(E_\nu;\mathbf Z)\) is free. The double intersections are compact smooth curves, whose second homology is free. Triple intersections are finite sets, and fourfold intersections are empty.

No differential can enter the term at \((0,3)\): the possible double-curve third homology and triple-point second homology both vanish. Thus it survives as a free group. The term surviving at \((1,2)\) is the kernel of

\[
\bigoplus_{\nu<\mu}H_2(E_\nu\cap E_\mu;\mathbf Z)
\longrightarrow\bigoplus_\nu H_2(E_\nu;\mathbf Z),
\]

so it too is free. There are no further incoming or outgoing differentials affecting it. Consequently \(H_3(E;\mathbf Z)\) is an extension of two free abelian groups and is free.

The integral blowup formula for a smooth center \(C\) of complex codimension \(c\) gives

\[
H_k(\operatorname{Bl}_C W;\mathbf Z)
\simeq H_k(W;\mathbf Z)
\oplus\bigoplus_{a=1}^{c-1}H_{k-2a}(C;\mathbf Z).
\tag{7}
\]

The same formula holds for a compact cap with the center in its interior, by excision, the Thom isomorphism, and the integral projective-bundle formula. In degree three, a curve blowup adds \(H_1(C;\mathbf Z)\), and a point blowup adds nothing. In particular the original \(H_3(W;\mathbf Z)\) is a direct summand of the free group \(H_3(\widetilde W;\mathbf Z)\). It is therefore free. ∎

This proof permits irregular exceptional surface components and positive-genus blowup centers. Replacing freeness by a blanket vanishing claim would discard those possibilities unnecessarily.

## Integral restriction proof

The integral cohomology sequence of the compact oriented pair \((W,L)\) contains

\[
H^2(W;\mathbf Z)\xrightarrow{\rho}H^2(L;\mathbf Z)
\longrightarrow H^3(W,L;\mathbf Z).
\tag{8}
\]

By (2), \(\operatorname{coker}\rho\) is a finite group. By Poincaré–Lefschetz duality and Lemma 1,

\[
H^3(W,L;\mathbf Z)\simeq H_3(W;\mathbf Z)
\]

is free. Exactness embeds the finite cokernel in this free group. The cokernel must therefore be zero. This proves Theorem A, including the torsion in \(H^2(L;\mathbf Z)\).

## Primitive core class

We prove Theorem B directly, without first passing through a finite profile list.

Write

\[
X_i=f_i(K)\cup W_i,
\qquad \partial K=M,
\]

where \(W_i\) is the disjoint union of the complementary resolution caps. Let \(H_i\) be the primitive positive integral divisor class, \(d_i=H_i^3\), and

\[
[\omega_i]=d_i^{-1/3}H_i.
\]

Assume

\[
\left|\int_S f_i^*\omega_i\right|\ge p_0>0
\tag{9}
\]

for a fixed integral two-cycle \(S\) in \(K\).

By Theorem A, the cap restriction

\[
H^2(W_i;\mathbf Z)\longrightarrow H^2(M;\mathbf Z)
\tag{10}
\]

is surjective, after any actual attaching diffeomorphism. For every core class \(a\in H^2(K;\mathbf Z)\), choose a cap class whose boundary restriction is \(a|_M\). Mayer–Vietoris lifts this matching pair to a class on \(X_i\). Hence

\[
H^2(X_i;\mathbf Z)\longrightarrow H^2(K;\mathbf Z)
\quad\text{is surjective}.
\tag{11}
\]

The free rank of the source is one. Condition (9) makes the map nonzero over \(\mathbf R\), so the free rank of \(H^2(K;\mathbf Z)\) is also one. Surjectivity in (11) makes the map of free quotients an isomorphism. Thus, for one fixed primitive free generator \(h\) of the core group,

\[
f_i^*H_i=\pm h+\text{torsion}.
\tag{12}
\]

Put \(N=|\langle h,[S]\rangle|\). This integer is positive by (9), and

\[
p_0\le d_i^{-1/3}N.
\]

Therefore

\[
\boxed{d_i\le(N/p_0)^3.}
\tag{13}
\]

The constants depend only on the fixed core, its cycle, and the lower period bound. They do not depend on the analytic germs, the number of their projective crepant models, their exceptional Betti numbers, or the attaching action on boundary cohomology. The number of boundary components is already fixed by \(K\).

## Fixed-germ diagram

**Proposition 2.** For one fixed isolated canonical germ \((U,p)\), all proper smooth crepant resolutions have isomorphic diagrams

\[
H^2(W;\mathbf Z)\longrightarrow H^2(L;\mathbf Z),
\tag{14}
\]

where the target is identified through their maps to the same canonical link. This does not require a finite count of the models or proper Kählerness.

**Proof.** Let \(Y_1,Y_2\to U\) be two such models. The birational map over \(U\) is an isomorphism in codimension one. Indeed, a prime divisor on one smooth crepant model has discrepancy zero over \(U\). If it were exceptional over the other smooth model, its discrepancy there would still be zero, contradicting terminality of a smooth variety. Thus neither birational direction contracts a divisor.

Choose common isomorphic open subsets by deleting analytic subsets \(A_j\subset Y_j\) of complex codimension at least two. The map is already an isomorphism over the punctured germ, so the deleted subsets can be taken inside the exceptional fibers. Their intersections with the caps are compact analytic sets of real dimension at most two, disjoint from the boundary.

Poincaré–Alexander duality gives

\[
H^a_{A_j}(W_j;\mathbf Z)
\simeq H_{6-a}(A_j;\mathbf Z)=0
\qquad(a\le3).
\tag{15}
\]

Hence restriction induces an isomorphism \(H^2(W_j;\mathbf Z)\simeq H^2(W_j\setminus A_j;\mathbf Z)\). The common open isomorphism is over \(U\), so it identifies the two cap complements and restricts to the identity under their canonical link identifications. The induced integral cohomology isomorphism therefore commutes with the arrows in (14). ∎

This proves equality of the relevant degree-two diagrams even if the analytic category has not supplied a finite-model theorem. It does not assert equality of full cap diffeomorphism types or of their higher cohomology rings.

## Arbitrary attachment and integral profile

For completeness, fixed cap profiles also admit an elementary statement independent of the geometric surjectivity proof.

**Lemma 3.** Fix finitely generated abelian groups \(A,B\) and an integer \(q>0\). Up to an automorphism of the source \(A\), only finitely many homomorphisms \(\rho:A\to B\) with finite cokernel of order at most \(q\) occur.

**Proof.** The image \(I\subset B\) has index at most \(q\); a finitely generated abelian group has only finitely many such subgroups. The kernel has fixed free rank, and its torsion is a subgroup of the fixed finite group \(A_{\rm tors}\), so only finitely many kernel isomorphism types \(K\) occur. For each \(I,K\), surjections with that image and kernel are extensions

\[
0\longrightarrow K\longrightarrow A\longrightarrow I\longrightarrow0.
\]

Their equivalence classes lie in \(\operatorname{Ext}^1_{\mathbf Z}(I,K)\). Writing \(I\simeq\mathbf Z^r\oplus\bigoplus_j\mathbf Z/n_j\), this group is \(\bigoplus_j K/n_jK\), which is finite. An equivalence of such extensions gives an isomorphism of the middle group commuting with its map to the fixed target. This proves the claim. ∎

In particular, if \(\rho\) has finite cokernel, arbitrary postcomposition by automorphisms of \(B\) yields only finitely many profiles after allowing source isomorphisms. For a surjection to torsion-free \(B\), there is only one profile under such postcomposition, because the sequence splits and each target automorphism lifts to the source.

Apply this to (14), using Theorem A when the models are proper Kähler. A fixed germ then supplies finitely many marked integral profiles after arbitrary attaching diffeomorphisms, even without a finite-model theorem. For a finite list of fixed germs, take the finite union. The direct primitive-core argument (11)–(13) is stronger for rank-one gluing, since it permits varying germs and avoids any bound on the source groups in (14).

## Extraction boundary

Theorem A concerns a cap supplied with a proper Kähler resolution map which is an isomorphism on a punctured isolated germ. A Stein smoothing fiber, an arbitrary symplectic filling, or a domain approximating a tangent cone need not have this structure. For example, the Milnor fiber of a threefold ordinary double point has vanishing \(H^2\), while its link has free \(H^2\) of rank one, so its restriction map is not surjective.

A normal analytic neighborhood in a Kähler–Einstein limit does not by itself identify the approximating domains as its resolution caps. Likewise, a fixed tangent cone does not fix the analytic germ. The new carrier argument removes the need to fix that germ once actual resolution maps are available; it does not construct those maps.

The nonzero lower period condition on the fixed core is also retained. No conclusion is drawn from boundary nonvanishing alone without a uniform lower bound, or from rational cohomology alone without the integral argument above. The main remaining task is therefore geometric extraction of the actual cap maps and a fixed core period, rather than a finite count of crepant algebraic models.
