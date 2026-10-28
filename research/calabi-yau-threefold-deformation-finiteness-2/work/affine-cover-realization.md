# Integral-affine cyclic covers and compact realization

Date: 2026-10-28. Status: actual compact order-five example, conditional realization criterion, and obstruction deductions. No sequence of unbounded order has been constructed. The finiteness question remains unresolved.

## Result and scope

An oriented lens space can occur as the essential skeleton of a degeneration whose nearby fibers belong to the exact strict projective Calabi–Yau threefold class of the input. A free cyclic coordinate permutation on the Dwork quintic pencil gives the example with skeleton \(L(5,2)\) and smooth-fiber fundamental group \(\mathbb Z/5\). Thus the stronger claim that every such skeleton must be \(S^3\) or \(\mathbb {RP}^3\) is false for this input class.

There is also a precise conditional route to a counterexample. A sequence of compact positive simple integral-affine lens spaces \(B_m=L(m,q_m)\), with finite compatible toric polyhedral decompositions, strictly convex integral multivalued piecewise-linear polarizations, and the standard smooth local models, would give reduced toric degenerations of smooth projective strict Calabi–Yau threefolds with a quotient

\[
H_1(X_m,\mathbb Z)\twoheadrightarrow\mathbb Z/m.
\tag{1}
\]

Here the Gross–Siebert reconstruction hypotheses, including the smoothness condition on the generic fiber, are part of the assumption; an arbitrary triangulated lens space is insufficient. Since \(H^1(X_m,\mathcal O)=0\), the group on the left of (1) is finite. Unbounded \(m\) would therefore distinguish infinitely many smooth projective deformation classes.

The genuine missing construction is positive simple integral-affine sphere data with free cyclic actions of unbounded order. Positivity, an integral polarization, and simplicity must hold simultaneously on the quotient. The companion [reconstruction note](affine-cover-reconstruction.md) explains why polarization descent, strictness, and algebraic smoothing can then be handled. The [topology note](affine-cover-topology.md) proves the endpoint invariant and the actual order-five example using primary degeneration theorems.

Two substantial subclasses cannot realize this growth. Quotients of the full boundary of a proper toric fourfold have cyclic order at most \(12\). More generally, a skeleton that is also the dual complex of a boundary on a proper log Calabi–Yau fourfold has dimension-bounded fundamental-group order by Moraga's theorem. A relative degeneration does not automatically have such a proper log Calabi–Yau compactification.

## Provenance boundary

The predecessor search used the old unit at commit 8fd695b4692cba500887221f9a827c61d0c0cb93 and the cache entry specified in the current input. It found the following relevant earlier results, which are not new deductions of this note.

* [The earlier affine obstruction](../../calabi-yau-threefold-deformation-finiteness/work/smoothing-affine.md) rules out the prescribed original-stratum positive affine structure for one family of Stanley–Reisner three-spheres with unit \(\mathbb P^3\) pieces. Its charge calculation is \(12f_0-2f_3=12\) in that family. It does not treat arbitrary affine lens spaces, arbitrary toric components, or modified degeneration models.
* [The earlier metric-skeleton note](../../calabi-yau-threefold-deformation-finiteness/work/metric-skeleton.md) records genuine essential-skeleton and nonarchimedean SYZ theorems, while explicitly separating the skeleton of a modified dlt model from the original polarized intersection complex. It does not reconstruct a Calabi–Yau variety from an arbitrary rational homology three-sphere.
* [The earlier Stenzel countermodel](../../calabi-yau-threefold-deformation-finiteness/work/primitive-unwrapped-stenzel-countermodel.md) constructs actual noncompact Calabi–Yau cyclic quotients \(T^*S^3/(\mathbb Z/m)\) with lens-space cores for every \(m\). It explicitly leaves compact algebraic realization unresolved. The present route must supply that missing global step, rather than reuse the noncompact examples as compact endpoints.
* [The earlier finite-quotient note](../../calabi-yau-threefold-deformation-finiteness/work/finite-quotient.md) proves a deformation-invariant order bound for free finite actions on simply connected strict Calabi–Yau covers. With \(b=b_2(Y)\) and \(\iota_\chi(Y)=\gcd_L\chi(Y,L)>0\), its bound is

    \[
    |G|\mid\iota_\chi(Y)^2\,|\mathrm {GL}_b(\mathbb F_3)|.
    \tag{2}
    \]

    Consequently, changing the polarization, subdivision, or degeneration of covers lying in finitely many fixed deformation classes cannot produce free cyclic quotient orders tending to infinity. This obstruction was already present before the current route.

All predecessor links refer to the recorded results at the stated pin. No exact unbounded lens-space reconstruction construction was located in the pinned predecessor or cache. This is a scoped search result, not a claim that the whole literature has been exhausted.

## The reconstruction interface

The input to the reconstruction theorem is integral-affine and logarithmic geometry, not just a triangulated manifold. One needs a finite toric polyhedral decomposition, compatible fans and affine monodromy, positivity and local rigidity or the stronger simplicity condition, a strictly convex integral multivalued piecewise-linear function, and gluing/log data satisfying the stated reconstruction hypotheses. Generic smoothness is also required; producing a formal family with singular generic fiber would not meet the task. The central toric fiber is reduced; this is a material condition in the endpoint topology argument.

For a lens space, several global algebraic issues have clean solutions once these geometric hypotheses hold. In [Gross–Siebert I, arXiv math/0309070v3](https://arxiv.org/abs/math/0309070v3), Theorem 2.34 places the line-bundle gluing obstruction in \(H^2(B,\mathbb C^\times)\). For an oriented lens space this group vanishes: \(H_2(B,\mathbb Z)=0\) and the coefficient group \(\mathbb C^\times\) is divisible. Proposition 2.37 identifies coherent cohomology of the toric central fiber with \(H^i(B,\mathbb C)\), so \(H^1(\mathcal O)=H^2(\mathcal O)=0\). Theorem 2.39 supplies the trivial dualizing bundle in the oriented case. The exact reconstruction and algebraization statements are recorded in the companion note; they are not replaced here by an assertion that all affine manifolds are smoothable.

Suppose instead that one starts upstairs with positive simple polarized integral-affine \(S^3\) data and a free integral-affine action of \(C_m\) preserving a finite compatible decomposition. Quotient cells are understood in the sense of Gross–Siebert I, Definition 1.22, which permits self-identifications. Their Examples 1.19 and 1.23(2) already exhibit the order-five lens quotient, with one three-cell and one vertex. The companion note checks the inherited affine fans and local compatibility.

The sum of the \(m\) translates of the upstairs polarization is still integral and strictly convex and is invariant. It descends to the quotient; no division by \(m\) is needed. Reconstruction can be performed downstairs. The finite covering of the affine base induces a finite étale cover of its toric central fiber, and finite étale lifting transports that cover through the formal smoothing. This avoids assuming an unproved equivariance statement for a chosen scattering construction.

The sum can have large degree and need not be primitive. Nothing in this operation bounds the minimum ample cube or ensures that the upstairs smooth fibers remain in one deformation class. Those distinctions are essential to the counterexample question.

## A cyclic refinement of the inherited order bound

The cyclic case admits a sharper Euler-index argument than (2). This is a deduction from actual free algebraic actions, independent of any guessed torus-fibration topology.

**Proposition.** Let \(Y\) be a smooth projective strict Calabi–Yau threefold, and let \(C_m\) act freely on \(Y\). Put

\[
b=\operatorname {rank}H^2(Y,\mathbb Z),\qquad
t=\exp\operatorname {Tor}H^2(Y,\mathbb Z),
\]

where \(t=1\) for the zero torsion group, and define

\[
\iota_t(Y)=\gcd\{\chi(Y,L^{\otimes t}):L\in\operatorname {Pic}(Y)\}>0.
\tag{3}
\]

Then

\[
\boxed{\quad m\mid \iota_t(Y)\,|\mathrm {GL}_b(\mathbb F_3)|.\quad}
\tag{4}
\]

If the action fixes every line-bundle isomorphism class, then \(m\mid\iota_\chi(Y)\). In particular, when \(H^2(Y,\mathbb Z)\) is torsion-free, the square in the inherited bound can be removed for cyclic actions.

**Proof.** The exponential sequence gives \(\operatorname {Pic}(Y)\simeq H^2(Y,\mathbb Z)\). Let \(K\) be the kernel of the action of \(C_m\) on the free quotient of this group, and let \(F=C_m/K\). The finite subgroup \(F\subset\mathrm {GL}_b(\mathbb Z)\) injects under reduction modulo three, so \(|F|\mid|\mathrm {GL}_b(\mathbb F_3)|\). This is the congruence-kernel lemma used in the pinned predecessor.

For every \(L\), the bundle \(L^{\otimes t}\) is \(K\)-invariant. Any invariant line bundle for a cyclic group over \(\mathbb C\) is linearizable: choose a lift of a generator to the bundle; its \(|K|\)-th power is a nonzero scalar, and rescale the lift by an appropriate scalar root. The resulting lift satisfies the cyclic relation. As the action is free, the linearized bundle descends to \(Y/K\).

Finite étale Riemann–Roch then gives

\[
|K|\mid\chi(Y,L^{\otimes t})
\]

for every \(L\), hence \(|K|\mid\iota_t(Y)\). Multiplying by the divisibility for \(|F|\) proves (4). Positivity of the gcd in (3) follows from a sufficiently positive ample power. If all line bundles are invariant, apply the same linearization directly to \(C_m\). \(\square\)

The data \(b,t,\iota_t\) are invariant under the allowed smooth projective deformation relation. Indeed, the integral cohomology and its torsion are locally constant, all degree-two classes remain Chern classes of unique line bundles, and

\[
\chi(Y,L^{\otimes t})
=\frac{t^3}{6}c_1(L)^3+\frac{t}{12}c_2(Y)c_1(L).
\tag{5}
\]

Thus cyclic orders are bounded on any finite set of strict covering deformation classes, even without assuming those covers simply connected. If \(b\) is bounded and the covers have torsion-free \(H^2\), an unbounded cyclic order forces the Euler index \(\iota_\chi(Y)\) to grow. If the torsion exponent already grows, the covers themselves already leave every finite set of deformation classes.

There is a useful single-polarization test. If \(L\) is invariant under the full cyclic action, all its powers linearize. Riemann–Roch yields

\[
\chi(Y,L^{\otimes k})
=k\chi(Y,L)+L^3\frac{k^3-k}{6}.
\]

The gcd of these integers is exactly \(\gcd(\chi(Y,L),L^3)\), since \(k=1,2\) recover the two generators. Therefore

\[
\boxed{\quad m\mid\gcd\bigl(\chi(Y,L),L^3\bigr).\quad}
\tag{6}
\]

For the quintic polarization this gcd is \(5\), matching the actual \(C_5\) example. A norm polarization may make the right side grow with \(m\), so (6) is an obstruction on specified geometric data, not a universal order bound.

## The global toric and proper-pair obstruction

Let \(V\) be a proper toric fourfold with full toric boundary \(D\). Any automorphism of the pair restricts to an automorphism of the dense torus. Its action on the fan and on the boundary dual complex factors through \(\mathrm {GL}_4(\mathbb Z)\); the torus-translation kernel acts trivially there. If a cyclic group acts freely on the boundary sphere, this lattice action is faithful. A finite-order integral matrix of size four has eigenvalues whose cyclotomic polynomials consume at most four dimensions. The possible cyclic orders are

\[
1,2,3,4,5,6,8,10,12.
\tag{7}
\]

This holds while varying the toric ambient variety and its complete fan. It rules out unbounded lens-space quotients obtained solely from full global toric boundaries. It does not bound finite-order deck transformations of a general singular affine three-sphere, whose affine structure need not come from one four-dimensional lattice fan.

The proper-pair obstruction is wider. [Moraga, On a toroidalization for klt singularities, arXiv 2106.15019v3, Theorem 2 and Corollary 1](https://arxiv.org/abs/2106.15019v3), bounds the finite fundamental group of a dual complex of dimension at least two for proper log Calabi–Yau pairs in fixed dimension. The exact statement and hypotheses are recorded in the topology note. Consequently, if a proposed \(B_m\) is identified with the dual complex of such a proper fourfold pair, \(m\) is bounded.

A family over a formal disk or an affine curve is only relatively proper. The equality \(K_{\mathcal X/\Delta}\sim0\) is not a proper log Calabi–Yau compactification of \(\mathcal X\). Applying the proper-pair theorem directly to this total space would erase the central global issue rather than resolve it. Adjoining a compact boundary with \(K+\text{boundary}\sim_{\mathbb Q}0\) is an additional geometric construction, and is not supplied by Gross–Siebert reconstruction in general.

## A multiplicity trap in the skeleton invariant

The endpoint implication cannot be applied to an arbitrary essential skeleton before controlling multiplicities. The topology note gives an actual projective example. With \(\zeta\) a primitive fifth root of unity, take

\[
Q_s=\left\{\prod_{i=0}^4x_i+s\sum_{i=0}^4\zeta^i x_i^5=0\right\}\subset\mathbb P^4.
\]

Combine cyclic coordinate permutation \(g\) with \(s\mapsto\zeta s\), so the equation is invariant, and take the quotient over \(t=s^5\). The action on the total space is free: off the central fiber it moves the base, and on the central fiber the projective fixed eigenvectors have all coordinates nonzero and are absent from \(\prod x_i=0\). A nonzero quotient fiber is one quintic \(Q_s\), hence is simply connected. Its central fiber has multiplicity five, while the skeleton is \(\partial\Delta^4/C_5=L(5,2)\). After the degree-five base change, the sphere skeleton is recovered.

Thus a lens skeleton can record base monodromy without contributing any torsion to the smooth fiber. This is an actual compact algebraic failure of the unqualified inference, not merely a formal topological possibility.

More generally, write the central divisor of a suitable dlt degeneration as \(\sum_iN_iD_i\), let \(B\) be its dual complex, and put

\[
g_0=\gcd_iN_i,\qquad e=\exp H_1(X_t,\mathbb Z).
\]

The fundamental-group comparison in [Kollár–Xu, arXiv 1503.08320v2, §34](https://arxiv.org/abs/1503.08320v2), together with the meridians at smooth points of the \(D_i\), gives the following refinement. The quotient of \(\pi_1(B)\) by the image of \(\pi_1(X_t)\) is cyclic of order dividing \(g_0\). Consequently, if \(\pi_1(B)=\mathbb Z/m\) and the nearby fiber is strict, then

\[
\boxed{\quad m\mid g_0e.\quad}
\tag{8}
\]

The hypotheses and full argument are in the topology note. In particular, a reduced central fiber, or more generally \(g_0=1\), gives \(m\mid e\). The semilinear quintic example has \(m=g_0=5\) and \(e=1\). Genuine reduced Gross–Siebert reconstruction therefore supplies the needed invariant; a twisted nonreduced model by itself does not.

## Remaining construction

The branch is open at one explicit geometric step: produce compact positive simple integral-affine \(S^3\) data, with compatible finite toric decomposition and polarization, admitting free cyclic actions whose orders tend to infinity, while retaining the smooth generic-fiber hypotheses after passage to the quotient. Existing positivity on individual charts, a lens-space triangulation, or the noncompact Stenzel quotient does not give that data.

Such a construction must leave the global toric-boundary subclass, cannot be a change of polarization or subdivision of bounded covering deformation types, and cannot admit the proper log Calabi–Yau caps described above. These are necessary escape conditions, not a proof that the construction is impossible. No actual compact counterexample sequence has been obtained.
