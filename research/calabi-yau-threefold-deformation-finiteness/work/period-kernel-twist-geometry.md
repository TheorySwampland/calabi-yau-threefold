# Kernel twists and finite-edge geometry

Date: 2026-10-16. Batch 33. Status: an exact obstruction to bounding an arbitrary choice of Hurwitz carrier, together with a conditional criterion for tracing divergence through a stable degeneration. This note accepts the [finite-neck image theorem](period-finite-neck-image.md) and the previous component compactness and energy results. It does not construct a Hodge realization or settle the remaining global degeneration problem.

## An exact representation stabilizer

Let \(S\) be the ten-punctured sphere with the [specified representation](period-mum-content-counterfamily.md), and let \(\kappa\) enclose the four tail punctures \(R,S,U,V\). Thus

\[
\rho_n(\kappa)=RSUV=I.
\tag{1}
\]

Choose the basepoint outside \(\kappa\), and let \(D_\kappa\) be a Dehn twist supported in an annulus about \(\kappa\). On a generating system adapted to this separating curve, its automorphism fixes the exterior generators and conjugates every interior generator by \(\kappa\), with the sign depending on the twist convention. Therefore

\[
\boxed{\rho_n\circ(D_\kappa^m)_*=\rho_n
\quad(n\ge1,\ m\in\mathbf Z).}
\tag{2}
\]

This is equality of based representations, not merely equality of characters. The twist fixes each puncture label and preserves the isotopy class of \(\kappa\).

Let \(\delta\) be the [constant dense carrier curve](period-crossing-building.md). Its chosen side has exact image

\[
H=\langle W,D,S,U,V\rangle,
\qquad Q=(WDSUV)^{-1},
\qquad Q^6=I+6N_r,
\tag{3}
\]

and \(H\) is Zariski dense in \(\operatorname{Sp}_4\). Put \(\delta_m=D_\kappa^m\delta\), transporting the based subsurface generators by the same twist. Equation (2) gives exactly the same five generator matrices, the same subgroup \(H\), and the same node matrix \(Q\) for every \(m\). The puncture partition and

\[
i(\delta_m,\kappa)=i(\delta,\kappa)>0
\tag{4}
\]

are also unchanged.

## Arbitrarily long carriers with identical data

The standard twist-intersection formulas give

\[
i(\delta_m,\delta)=|m|i(\kappa,\delta)^2
\tag{5}
\]

and, for any essential simple curve \(\gamma\),

\[
\left|i(\delta_m,\gamma)
-|m|i(\kappa,\delta)i(\kappa,\gamma)\right|
\le i(\delta,\gamma).
\tag{6}
\]

These are [Farb–Margalit, *A Primer on Mapping Class Groups*, Propositions 3.2 and 3.4](https://pagine.dm.unipi.it/~a019210/Farb%20Magalit_Primer%20on%20Teichmuller%20theory.pdf#page=82).

Fix any complete finite-area hyperbolic metric \(X\) on \(S\), and write

\[
w(t)=\operatorname{arcsinh}\frac1{\sinh(t/2)}.
\]

The embedded collar about the geodesic \(\delta\) has half-width \(w(\ell_X(\delta))\). Each intersection in (5) contributes a crossing of this collar, so

\[
\ell_X(\delta_m)
\ge 2w(\ell_X(\delta))|m|i(\kappa,\delta)^2
\longrightarrow\infty.
\tag{7}
\]

If \(i(\kappa,\gamma)>0\), equation (6) also makes \(i(\delta_m,\gamma)\) arbitrarily large. This statement does not apply to a curve disjoint from \(\kappa\), whose intersection with \(\delta_m\) is unchanged.

Only the auxiliary choice of carrier curve has changed. In particular, if the representation has a polarized VHS realization on \(X\), the complex structure, period map, Hodge energy, all character values, and \(\ell_X(\kappa)\) are unchanged. For a sequence of such realizations, one may choose \(m_j\) separately to make \(\ell_{X_j}(\delta_{m_j})\) exceed any prescribed sequence.

Consequently no estimate depending only on these unchanged data can bound the length of **every** Hurwitz carrier with exact image (3). This does not disprove the existence of a well-chosen short carrier. A possible invariant replacement is to minimize length over the representation stabilizer orbit; no uniform bound for that minimum is established here.

There is a limited localization statement for a fixed multicurve \(\mathcal C\). If an unbounded sequence \(\delta_{m_j}\), with \(|m_j|\to\infty\), is disjoint from every curve of \(\mathcal C\), then (6) forces \(i(\kappa,\gamma)=0\) for every \(\gamma\in\mathcal C\). The twist then fixes each \(\gamma\), so \(i(\delta,\gamma)=0\) as well. Since \(\kappa\) and \(\delta\) intersect, they lie in the same complementary component of \(\mathcal C\). Conversely, these disjointness conditions keep every \(\delta_m\) in that component. Thus this specific kernel-twist escape either crosses a fixed surviving edge or occurs inside a component that supports intersecting essential curves. The statement gives no uniform estimate for an independently varying multicurve, since the error term \(i(\delta,\gamma_j)\) in (6) can itself escape.

## A lower bound does not localize a curve

The [identity-tail exclusion](period-identity-tail-neck.md) gives \(\ell_{X_j}(\kappa)\ge\varepsilon\) in an unbounded-parameter sequence. Suppose \(\gamma_j\) is a pinching simple curve that meets \(\kappa\). The collar lemma gives

\[
\ell_{X_j}(\kappa)
\ge 2i(\kappa,\gamma_j)w(\ell_{X_j}(\gamma_j)).
\tag{8}
\]

As \(\ell_{X_j}(\gamma_j)\to0\), the right side diverges. This is fully compatible with the available lower bound on \(\ell_{X_j}(\kappa)\). Thus that bound excludes \(\kappa\) itself as a node, but does not force the actual nodes to be disjoint from \(\kappa\).

An upper bound \(\ell_{X_j}(\kappa)\le C\) would have a different consequence: the collar about \(\kappa\) would give \(\ell_{X_j}(\gamma)\ge2w(C)\) for every curve meeting it, so every pinching curve would be disjoint from \(\kappa\). No such upper bound follows from the accepted identity-tail argument. The bounded character of \(Q\), or of the entire group \(H\), does not supply it through an upper Schwarz estimate.

## What finite-edge contraction proves

Consider an actual stable degeneration, after choosing convergent markings on each component core. Its dual graph is a tree. Call a node edge *exactly finite* if its prelimit monodromy \(M_{e,j}\) satisfies \(M_{e,j}^{d_e}=I\) for one fixed positive integer \(d_e\). A finite-order normalized limit alone does not satisfy this definition. Pass to a subsequence if needed to fix the finite combinatorial type and orders.

Contract the exactly finite edges into connected clusters. On each original vertex choose a basepoint flag and normalize it to one fixed flag. The finite-neck image theorem bounds the relative normalizations across every contracted edge. Since the tree has boundedly many edges, the product along any path inside one cluster and its inverse remain bounded. Thus all component generators in that cluster are simultaneously bounded in one real symplectic normalization. This statement concerns the finite generating systems chosen on the convergent cores.

More explicitly, let \(\mathcal G_{C,j}\) be the union of these transported generating systems for one cluster \(C\), together with inverses. There is a normalization \(h_{C,j}\) and a constant \(B>1\) such that

\[
\|h_{C,j}\rho_j(g)h_{C,j}^{-1}\|\le B
\qquad(g\in\mathcal G_{C,j}).
\tag{9}
\]

The bounded transport assertion uses coherent collar lifts. Changing a lift across a finite edge inserts a power of \(M_{e,j}\); its exponent can be reduced modulo \(d_e\), so arbitrary finite-edge twisting contributes only finitely many bounded possibilities.

Suppose a sequence of free homotopy classes \(a_j\) can be conjugated into the cluster subgroup and represented there by words of length at most \(L\) in \(\mathcal G_{C,j}\). Then

\[
|\operatorname{tr}\rho_j(a_j)|\le4B^L.
\tag{10}
\]

This follows by multiplying (9); the trace is unaffected by the conjugation into the cluster. The same argument bounds every fixed polynomial character of these matrices. One can also use a shorter representation-level word obtained by imposing the exact relations \(M_{e,j}^{d_e}=I\).

The bounded-complexity hypothesis is essential. Component compactness bounds each selected generator, not arbitrary words of unbounded length in those generators. Even a loop lying entirely in one component can acquire arbitrarily complicated words when the markings vary. Conversely, bounded word complexity is not the same as bounded source length: a fixed word crossing a finite collar can have divergent hyperbolic length while (10) continues to hold.

Apply the contrapositive to the fixed original word \(AD\), for which

\[
\operatorname{tr}\rho_{n_j}(AD)=4-n_j^2.
\tag{11}
\]

After passage to a subsequence, at least one of the following must occur:

* The conjugacy class of \(AD\) cannot be carried by a single finite-edge cluster. In the graph of surface groups it crosses a surviving edge; equivalently, its action on the associated Bass–Serre tree is nonelliptic.
* It can be carried by one cluster, but its least word length \(K_j\) there in the transported core generators tends to infinity. Indeed, (10) gives \(K_j\ge \log(|4-n_j^2|/4)/\log B\), and the same lower bound applies to any representation-level word shortened by the exact finite-node relations.

If all prelimit nodes are quasi-unipotent, surviving edges have nontrivial unipotent part after a finite power. They are precisely the edges across which the accepted finite-neck theorem gives no comparison of independent normalizations. The alternatives above provide no claim that a bounded-character loop must stay within one cluster: cancellation or unipotent monodromy can keep its trace bounded even when it crosses surviving edges.

The Bass–Serre tree in this statement is the tree of the topological surface group. It need not be a tree on which the monodromy image acts: if a surviving node intersects \(\kappa\), then \(\kappa\) acts nonelliptically on this tree even though \(\rho_j(\kappa)=I\). Thus this source decomposition cannot automatically be identified with a monodromy building action. Such an identification would require an additional statement controlling collapse by the kernel.

## Remaining global input

The kernel-twist calculation identifies a concrete marking ambiguity that any carrier-localization argument must remove. It invalidates a universal length or crossing bound for an arbitrary chosen carrier, while leaving an existence theorem for a controlled representative open.

The finite-edge criterion identifies the remaining two mechanisms compatible with the divergent trace: transport across a genuinely nonfinite neck, and escape of the relevant word complexity in convergent component markings. To force a useful finite edge or a controlled crossing globally, an additional argument must eliminate these mechanisms in the actual ten-puncture VHS problem. The lower bound for \(\kappa\), energy conservation, and the constant character of \(H\) do not by themselves perform that elimination.

The [MUM finite-cluster theorem](period-finite-cluster-escape.md) uses an additional invariant that avoids this word-complexity ambiguity: the original peripheral cubic content. It forces an exact isotropic flag on the MUM cluster, separates that cluster from every absolutely irreducible carrier, and gives a polynomial lower bound on the modulus of some intervening infinite-order neck. It still does not exclude that residual bridge.
