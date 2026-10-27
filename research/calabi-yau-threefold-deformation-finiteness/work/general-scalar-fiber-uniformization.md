# Uniformization of a scalar first-wall fiber

Date: 2026-10-27. Status: a finite-cover criterion for an actual selected first wall, an order-three regional fundamental-group theorem, and an exclusion when its old reduced fiber is irreducible. Two scalar marks on an irreducible fiber force a transverse A2 curve on the opposite side. The cover criterion constructs the required opposite-side isolated-hypersurface cover; it does not assume crepant ascent of an arbitrary cover. The general prepared weighted charge inequality remains open. The deductions await independent mathematical review.

## The selected local setting

Let

\[
Y\xrightarrow{g}Z\xleftarrow{g^+}Y^+
\tag{FU1}
\]

be the selected elementary small crepant wall from the scalar-source reduction. Work over the strict henselization at one exceptional image \(z\in Z\). The source \(Y\) is smooth except for isolated points of type \(\frac13(1,1,1)\), its canonical class is trivial, and \(g\) is an isomorphism away from the closed fiber. Write \(\mathcal Y\) for its smooth canonical Deligne–Mumford stack and

\[
\mathcal C=(\mathcal Y\times_Z z)_{\mathrm{red}},
\qquad C=(g^{-1}z)_{\mathrm{red}}.
\tag{FU2}
\]

The stack \(\mathcal C\) retains the inertia inherited from the actual threefold. It is not an independently assigned orbifold structure on a curve.

The common base is Gorenstein canonical. Indeed the common rational volume form has zero divisor, and the small morphism is crepant. Away from \(z\), the base is smooth in this local setting.

## A finite cover of the fiber pays the adjacent target

**Fiber-cover criterion.** If \(\mathcal C\) admits a finite étale cover by an algebraic space, then every germ of \(Y^+\) above \(z\) admits an étale-local finite quasi-étale cover whose source is smooth or an isolated Gorenstein terminal hypersurface singularity.

To prove this, first extend the finite étale cover from the reduced fiber to \(\mathcal Y\). Nilpotents do not change finite étale covers, and [Rydh, *Compactification of stacks and extending stackiness across the boundary*, Theorem 4.5](https://davidrydh.se/papers/compactification-survey20140916.pdf#page=11), gives the required equivalence for a proper stack with finite diagonal over a henselian local base. Take a connected Galois cover after replacing the original cover by a connected component of its Galois closure. Denote the extension by

\[
V\longrightarrow\mathcal Y.
\tag{FU3}
\]

All inertia of \(\mathcal Y\) lies on the closed fiber. Since the chosen fiber cover has trivial inertia, \(V\) is an algebraic space. It is smooth because (FU3) is étale. Its map to the coarse space \(Y\) is proper and quasi-finite, hence finite; consequently \(V\) is a scheme. The coarse finite map is étale away from the scalar points.

Take the Stein factorization

\[
V\longrightarrow\widetilde Z\longrightarrow Z.
\tag{FU4}
\]

The first map is a small birational morphism and the second is finite and quasi-étale. The common volume form makes the first map crepant and \(K_{\widetilde Z}\) Cartier. Every divisorial valuation exceptional over \(\widetilde Z\) is exceptional over the smooth small model \(V\), so has positive discrepancy. Thus \(\widetilde Z\) is terminal Gorenstein. By [Reid, *Minimal models of canonical 3-folds*, Theorem 1.1](https://scispace.com/pdf/minimal-models-of-canonical-3-folds-3ae4q7zekq.pdf#page=8), its singularities are isolated cDV hypersurfaces.

Let \(V^+\) be the normalization of the opposite side in the function field of \(V\). Then

\[
V^+\longrightarrow Y^+
\quad\text{is finite quasi-étale},
\qquad
V^+\longrightarrow\widetilde Z
\quad\text{is small and crepant}.
\tag{FU5}
\]

The first assertion follows because the cover is étale off the new exceptional curves. A finite map cannot introduce a divisor above one of those curves. The second assertion follows from the same dimension observation and the common volume form. Terminality of \(\widetilde Z\) therefore makes \(V^+\) terminal; its canonical class remains Cartier. Its singularities are again isolated cDV hypersurfaces. The finite-presentation data descend from the strict henselization to an étale neighborhood.

This proves the criterion. In particular, the [local-stack compensation theorem](general-stack-conormal-compensation.md) applies to these new germs, even when \(Y^+\) itself has singular curves. If the condition holds over every affected image, the unchanged scalar points are already quotient charts, so the whole adjacent target has the local uniformization required by that theorem.

The argument does not assert that a crepant resolution pulls back to a crepant resolution under an arbitrary quasi-étale cover. Smoothness in (FU3) is obtained first, from a finite étale cover of the actual smooth source stack.

## An irreducible coarse fiber is an orbifold projective line

Assume now that \(C\) is irreducible. Both \(Y\) and \(Z\) have rational singularities, so

\[
R^1g_*\mathcal O_Y=0.
\tag{FU6}
\]

Since \(g\) has fibers of dimension at most one, \(R^2g_*\mathcal I_C=0\). The ideal sequence of the reduced fiber gives \(H^1(C,\mathcal O_C)=0\). Connectedness gives \(H^0(C,\mathcal O_C)=\mathbb C\). An irreducible reduced proper curve of arithmetic genus zero is smooth, hence

\[
C\simeq\mathbb P^1.
\tag{FU7}
\]

There is a local point that is needed before assigning orbifold marks. At a scalar point, write an index-three chart as \(\mathbb A^3/\mu_3\), with all ambient coordinates of character one. The inverse image of the reduced curve could a priori be singular or have several branches. Its invariant local ring is the normal ring of the smooth coarse curve.

If the group permuted three branches, normality of the coarse curve would give an invariant function restricting to a uniformizer on one branch. This is impossible: every nonconstant invariant ambient power series starts in total degree at least three, so restricts to order at least three. If one branch is preserved, linearize the action on its normalized parameter \(s\). Normality of the invariant ring requires the order-three invariant parameter \(s^3\). If every ambient coordinate had order at least two on that branch, every invariant ambient series would have order at least six. Hence an ambient coordinate has order one and the branch is smooth. Multiple branch orbits would make the coarse curve reducible at the point.

Thus the actual reduced stack fiber is smooth. Its coarse curve is (FU7), its generic stabilizer is trivial, and every nontrivial stabilizer has order three. If there are \(n\) scalar points on \(C\),

\[
\mathcal C=\mathbb P^1\text{ with }n\text{ orbifold points of order }3.
\tag{FU8}
\]

## There are at most two scalar marks

Purity on the smooth stack \(\mathcal Y\), whose removed fiber has codimension two, and the same proper specialization theorem identify the finite étale cover categories of

\[
\mathcal C,
\qquad\mathcal Y,
\qquad Z\setminus\{z\}.
\tag{FU9}
\]

Rydh uses precisely this purity-and-specialization combination in the proof of Theorem 4.6 of the cited paper. The last fundamental group is finite by [Xu, *Finiteness of algebraic fundamental groups*, Theorem 1](https://arxiv.org/abs/1210.5564), because \(Z\) is klt.

The orbifold group of (FU8) has presentation

\[
\left\langle a_1,\ldots,a_n\;\middle|\;
a_i^3=1,\ a_1\cdots a_n=1\right\rangle.
\tag{FU10}
\]

For \(n\ge3\), setting the later generators to one gives the Euclidean triangle group \((3,3,3)\). This group has a finite-index rank-two translation lattice, and therefore finite quotients of unbounded order. Its profinite completion is infinite, contradicting (FU9). Consequently

\[
\boxed{n\le2.}
\tag{FU11}
\]

If \(n=2\), the two orders are equal. The degree-three map \(\mathbb P^1\to\mathbb P^1\), fully ramified at the two marked points, is a finite étale cover of the stack \(\mathcal C\). The fiber-cover criterion therefore applies. If \(n=0\), the stack fiber itself is a scheme and the same criterion applies with degree one.

For \(n=1\), the orbifold curve is the nonuniformizable weighted projective stack \(\mathbb P(1,3)\). Its finite étale fundamental group is trivial; this is also the special case of Rydh's Proposition 4.4. No cover-removal conclusion is inferred in this case.

## Two marks force a transverse A2 curve on the opposite side

There is a stronger conclusion when \(n=2\). The cover (FU3) has reduced exceptional curve \(\widetilde C\simeq\mathbb P^1\), with a \(\mu_3\)-action fixing exactly its two marked preimages. Write

\[
N_{\widetilde C/V}
\simeq\mathcal O(a)\oplus\mathcal O(-2-a),
\qquad a\ge-1.
\tag{FU12}
\]

The sum of the degrees follows from adjunction. Rationality of \(\widetilde Z\) and relative cohomological dimension one imply \(H^1(\mathcal O_{2\widetilde C})=0\). Constants on \(\widetilde C\) lift to its first thickening, so the sequence with kernel \(N^*_{\widetilde C/V}\) gives \(H^1(N^*_{\widetilde C/V})=0\). Therefore \(a\le1\).

Choose the generator so that the tangent weight at zero is \(\zeta\); its tangent weight at infinity is \(\zeta^2\). Both points were scalar quotient points, so the two normal weights are respectively \((\zeta,\zeta)\) and \((\zeta^2,\zeta^2)\). If \(a=0\) or \(1\), the unique maximal-degree subline in (FU12) is equivariant. A linearization of \(\mathcal O(a)\) changes its fiber character between these fixed points by \(\zeta^{-a}\). It would consequently require

\[
a\equiv-1\pmod3,
\tag{FU13}
\]

excluding both possibilities. Hence \(a=-1\) and the lifted wall is an ordinary flop.

Blow up \(\widetilde C\). On the exceptional quadric, the group acts on the old ruling, while it acts trivially on the projectivized normal factor: the two normal characters at zero are equal. The other contraction therefore makes the new curve pointwise fixed. The lifted volume form is invariant, so the two transverse characters at its generic point are \(\zeta\) and \(\zeta^2\). Thus

\[
\boxed{
n=2\quad\Longrightarrow\quad
Y^+\text{ has a transverse }A_2\text{ singular curve above }z.
}
\tag{FU14}
\]

In particular this case cannot occur when the opposite target is isolated. The argument concerns every irreducible two-mark scalar fiber; no toric presentation is assumed.

## The inertia group of a reducible scalar fiber

The same cover categories give a restriction without irreducibility. The argument proving (FU6) gives \(H^1(C,\mathcal O_C)=0\) for every reduced fiber. For a connected reduced proper curve, the normalization formula writes its arithmetic genus as the sum of the component genera, the cycle rank of its incidence graph, and the nonnegative excess of each local delta invariant over the number of branches minus one. Hence every component of \(C\) is \(\mathbb P^1\), every intersection is seminormal, and the bipartite component/intersection graph is a tree.

Apply the scalar-branch argument separately to each smooth coarse branch. Its lifted branch is smooth, invariant, and has full \(\mu_3\) inertia at a scalar point. Seminormalizing the stack curve does not change its finite étale cover category: it is a universal homeomorphism, and [topological invariance of finite étale covers](https://stacks.math.columbia.edu/tag/0BTT) applies on an atlas and descends. That category is consequently obtained by gluing the orbifold normalizations of the components along the residual gerbes of their intersection points. Ordinary intersections glue along a point; scalar intersections glue along \(B\mu_3\). Equivalently, use [Noohi's stack van Kampen theorem, Corollary 5.11](https://maths.qmul.ac.uk/~noohi/papers/fibrations.pdf), together with the stack Riemann existence theorem in [*Foundations of topological stacks I*](https://arxiv.org/abs/math/0503247).

This gives an elementary presentation. There is a generator \(a_p\) of order three for each scalar point. For each component \(C_v\simeq\mathbb P^1\), the product of the generators at its scalar points, with the choices of local orientation, is one. Gluing at ordinary intersections introduces no relation between those generators; the incidence graph has no cycle that would add a free generator.

The following reduction computes the finite possibilities while retaining the map of every inertia group.

* A component with no remaining scalar generator contributes no relation.
* A component with one remaining generator kills that generator in the whole group.
* A component with two remaining generators identifies them inversely; eliminate one generator and the component relation.

The scalar-incidence graph is a forest, so the last operation creates neither a repeated generator in a remaining component relation nor a graph cycle. Repeat these operations. If a component with at least three generators remains, its orbifold group is a retract of the full remaining group: each attached tree retracts to its attaching order-three group, by sending one further generator to the inverse and all other generators to one. That component group has an infinite profinite completion, as in (FU10). This is forbidden by (FU9). If no component relation remains, the group is a free product of copies of \(\mu_3\). Its profinite completion is finite only with zero or one such factor. Thus the actual regional algebraic group satisfies

\[
\boxed{
\pi_1^{\mathrm{\acute et}}(Z\setminus\{z\})
\simeq 1\quad\text{or}\quad\mu_3.
}
\tag{FU15}
\]

In particular every old scalar inertia map is either injective or trivial. If all are injective, the finite universal cover of \(\mathcal C\) has trivial stabilizers, and the fiber-cover criterion applies. Therefore every still-uncovered fiber has an old scalar point whose entire order-three inertia is killed in the regional group. The reduction above records where that killing occurs; finiteness of the regional group alone is not being confused with uniformizability.

This is a statement about the actual reduced old fiber and its inherited stabilizers. It does not contract its components inside the threefold, change the selected extremal ray, or remove their contribution from the weighted charge.

## Consequence for the uncovered isolated target

The two positivity classes used below can be assembled locally. Suppose an isolated canonical target with a smooth strict projective crepant source has, at every singular point, either a finite isolated-LCI cover or an integral single-prime point fiber. On a single-prime neighborhood use, for \(3\mid m\), the actual reflexive tower

\[
\mathcal B_m=
\left(\operatorname{Sym}^m\mathcal F_E
\otimes\mathcal O_X(-mE/3)\right)^{**}.
\tag{FU16}
\]

Its initial charge is \(a_m\Theta_E\), where \(a_m=\binom{m+3}{4}\), and the single-prime calculation gives \(\Theta_EE\ge0\), including a nonnormal prime. On a finite-LCI-cover neighborhood use the actual tower of [finite-cover compensation](general-cotangent-hull-compensation.md). Both towers identify canonically with \(\operatorname{Sym}^m\Omega^1\) off the point fiber, using the fixed volume form for determinant normalization. They therefore glue over disjoint point-fiber neighborhoods and their common regular complement. Their ranks agree; no matching of their formulas on the exceptional fibers is required.

The initial charges add. The finite-cover errors are subquartic, the single-prime initial charge is nonnegative, and the transport and full-exceptional-boundary endpoint arguments use only the common punctured tower. Dividing by \(a_m\) and letting \(m\) tend to infinity gives whole-closed-movable orbifold Chern positivity for this mixture. No single global finite cover is assumed, and no additional equality assertion is made here.

Suppose the adjacent target is isolated, as in the prepared weighted point-fiber problem. When the old irreducible fiber has one scalar point, it supplies exactly one discrepancy-zero divisorial valuation. Every new singular point above \(z\) has at least one exceptional prime in a projective smooth crepant resolution: a nontrivial projective small morphism to a \(\mathbb Q\)-factorial target is impossible. The valuation is therefore the only prime over its new point. This is the already covered [single-prime point-fiber sector](general-single-fiber-chern-selection.md).

Combining this with (FU11) and the cases \(n=0,2\) proves the new restriction:

\[
\boxed{
\begin{gathered}
\text{An uncovered isolated negative adjacent target must arise from}\\
\text{a reducible old fiber containing at least two scalar points,}\\
\text{and its old canonical stack fiber must be nonuniformizable.}
\end{gathered}
}
\tag{FU17}
\]

The requirement of at least two points is the earlier discrepancy-zero ancestry argument. Reducibility and nonuniformizability are the additional conclusions here. For a general reducible fiber, its stack structure at component intersections is retained; it cannot be replaced without proof by an arbitrarily marked smooth curve. The one-mark case with an opposite singular curve also remains outside the isolated conclusion (FU17).

## Relation to the weighted charge

The [neighbor calculation](general-log-negative-boundary-compensation.md) separates the smooth SNC weighted row into a favorable anti-nef curve term and a remaining weighted topological term. An actual point contraction and anti-nefness alone do not make the row nonnegative: the existing \(\frac15(1,1,3)\) fiber \(\mathbb F_3\cup\mathbb P^2\) has both rows equal to \(-5\). That covered quotient fiber is not a counterexample to a selected scalar first-wall assertion.

The present criterion uses the actual source fiber and common small contraction to place the adjacent target inside the independently proved positivity class. It does not claim that its particular ancestral row \(JM\) becomes nonnegative; subsequent transport and the endpoint may still be needed. A general bound on the negative maximal prepared row, or a proof that every remaining reducible nonuniformizable fiber supplies enough compensation, is still missing.

The [actual point-ideal budget](general-antinef-cycle-charge.md) retains another constraint absent from a bare anti-nef cycle: after clearing denominators, its ideal quotient injects into \(H^1(kP)\), and this cohomology has the exact finite-flop binomial budget. A nonzero fixed part excludes a history consisting entirely of ordinary degree-minus-one steps in that integral normalization. The degree gap is not uniform under unbounded denominators. Moreover, the scalar section equality and line-bundle vanishing cannot simply be tensored with the ancestral rank-ten sheaf, so this budget is not yet a lower bound for the missing weighted compensation.

No coefficient-one log-canonicity assertion about a nonnormal type-III divisor is used. The [source-driven correction](general-type-iii-singularity-correction.md) remains in force, and singular-curve orbifold corrections remain part of the adjacent comparison.
