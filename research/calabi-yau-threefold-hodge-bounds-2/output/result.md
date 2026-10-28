# Canonical-field and small-model progress

Date: 2026-10-28. **The unrestricted Hodge-bound proposition remains unresolved.** This batch bounds the original Galois and étale-closure canonical-field cases, transfers the Euler–Chern inequality to terminal small models without smoothing, and produces new finite-field and graded-source operations. No counterexample has been constructed. New arguments await separate mathematical review.

**The goal is active.** Owner explicitly reactivated it after commit 876fc24, and root confirmed that status. The earlier quota pause was completed and is historical; its old 99-percent reading does not trigger another pause.

## Target and authority

The target is an absolute integer $B$ with $h^{1,1}(X)+h^{2,1}(X)\le B$ for every smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$.

[ENTRY.md](../ENTRY.md) and [input authority](../input/README.md) govern the research. [model-route.md](../work/model-route.md) gives this batch's detailed synthesis; [continuation.md](../work/continuation.md) records the handoff. The preceding [remainder](../work/remainder-route.md) and [feedback](../work/feedback-route.md) records preserve earlier valid results. The additional external premise discussed below has not been added to the adopted input authority.

## The original canonical field has a sharper alternative

Let $H$ be the actual integral nef-big minimum movable-volume selector outside the fibred smooth flop class, with $V=H^3$ and $c=c_2(X)H$. The inherited source estimate
$$
c+12j<32V^{3/4}-332
$$
holds outside its stated bounded alternatives. Every fixed positive $c/V$ sector is therefore Hodge bounded.

For the actual full jet and adjoint system, [finite quotient production](../work/canonical-image-finite-production.md) now proves
$$
\boxed{F/R\text{ Galois of degree }d\ge2
\quad\Longrightarrow\quad
V<\max\{128,27d^2+3\}^{\,4}.}
$$
This applies at arbitrary Picard number. It preserves the original selector and uses a rational Cartier quotient polarization without paying its index in the volume. The finite polarized automorphism group resolves the dependence of the quotient on the very-general jet points.

[The non-Galois extension](../work/nonextracting-field-production.md) gives the same bound when the normal closure is étale over the original source. For the specified one-fewer-point system the constant is $\max\{128,27d^2+4\}$, giving $247^4$ in degree three.

The [cubic fixed-part theorem](../work/cubic-branch-canonical-budget.md) closes the remaining nonuniruled cubic case for that system: a branch component would force $\dim U-3\le v-M_{\rm can}^2\le30$, while the actual large-volume system has more sections and contracts no source prime. The other nonuniruled cases use the canonical index cover and the subgroup form of the packing bound.

Consequently, outside the inherited bounded alternatives and for $V\ge73^{12}$,
$$
\boxed{R=F\quad\text{or}\quad
R\text{ is uniruled with }2\le[F:R]\le9.}
$$
In the finite-fundamental-group residual class the second target is rationally connected. **The birational case $R=F$ remains.** A bounded-degree RC map also does not by itself give the required Hodge bound.

## The singular-model Chern transfer is proved

For a projective smooth small crepant resolution $f:X\to Y$ of isolated terminal Gorenstein singularities, define
$$
\sigma(Y)=\sum_p(\mu_p+n_p),
$$
with $\mu_p$ the threefold Milnor number and $n_p$ the number of reduced exceptional curve components. The [intrinsic class identity](../work/small-resolution-euler-charge.md) gives
$$
e(X)=e_{\rm vir}(Y)+\sigma(Y),\qquad H^k(X)\simeq IH^k(Y).
$$
It requires no global smoothing. Chern–Mather Euler has a different correction and is not substituted for virtual Euler.

For very ample Cartier $A$ on $Y$, put $d=A^3$ and $c_A=c_2(X)f^*A$. [The full principal-parts argument](../work/small-model-chern-bound.md) proves
$$
\boxed{e(X)+6c_A\ge\sigma(Y)+Q(d,c_A),}
$$
where $Q(d,c_A)=20d(1-s)^2(1+2s)\ge0$ and $s=\sqrt{1-c_A/(10d)}$. Its direct sum estimate is
$$
h^{1,1}(X)+h^{2,1}(X)
\le\frac{4d+14c_A}{3}-\frac{\sigma(Y)+Q(d,c_A)}2.
$$

For an arbitrary ample Cartier selector on the small model, $16A$ is very ample, giving $e(X)+96c\ge\sigma+Q(4096V,16c)$. In the stated free-selector sector, the earlier quadratic-generation theorem gives $2A$ very ample and improves this to $e(X)+12c\ge\sigma+Q(8V,2c)$. The [relative Picard correction](../work/terminal-model-theorem-bridge.md) is absorbed by the local charge, leaving the Cartier Picard rank of $Y$. The remaining sum estimate still depends on volume.

## Actual smoothing has its own exact criterion

[The global smoothing theorem](../work/small-model-smoothing-criterion.md) requires a relation with every node coefficient nonzero, modulo the span of exceptional curves over nonordinary points. The empty relation is allowed, so a model without nodes is smoothable. [The polarized construction](../work/small-model-deformation.md) extends the given ample class and preserves its cube and second-Chern pairing.

For an actual smoothing and exceptional homology-span rank $k$,
$$
h^{1,1}(X)=h^{1,1}(Y_t)+k,\qquad
h^{2,1}(X)=h^{2,1}(Y_t)+k-\sigma(Y)/2.
$$
Purely nodal failures of the relation persist under small polarized deformations of the smooth source. The intrinsic Chern theorem above does not assume this smoothing criterion holds.

## A finite smooth-source endpoint gives integral volume descent

[The aligned finite-model theorem](../work/aligned-source-contraction.md) assumes an actual finite map from a smooth strict Calabi–Yau source, descent of its volume form, and the actual section space generating the lower field. It produces a smooth projective crepant Calabi–Yau model $Z$ of that field. Rounding the descended integral Weil polarization and removing its fixed part gives
$$
\boxed{\mu_{\rm mov}(Z)\le
\lfloor\mu_{\rm mov}(X)/d\rfloor<\mu_{\rm mov}(X).}
$$
No Cartier or Galois hypothesis is required. This removes the previous index obstruction at the finite smooth-source endpoint; a singular finite intermediate source is not automatically covered.

[The quadratic calculation](../work/quadratic-quotient-hodge-descent.md) also gives $h^{1,1}(X)+h^{2,1}(X)\le2(h^{1,1}(Z)+h^{2,1}(Z))-2$ in Picard number one, without separately bounding fixed-curve genera. Bare iteration does not give a uniform bound and need not preserve Picard number one.

The [canonical-normalization construction](../work/nonextracting-field-production.md) and [negative-branch criterion](../work/cubic-nonextracting-model.md) produce other finite nonextracting canonical endpoints. Their remaining smoothness and polarization gates are retained.

## A new ordinary cubic RC sector is bounded

[Global contact at the orbit divisor](../work/conductor-field-descent.md) treats a non-Galois cubic RC field whose branch is smooth off a nonempty finite set of ordinary non-klt points. If its corrected adjoint is nef and either one multiplicity is even or the half-branch bundle is ample, then $1\le\kappa(L)\le2$ and the source belongs to the fibred bounded sector.

This removes the earlier normality and conductor escape in that nef sector; no descended surface involution is assumed. For ample half-branch and general-type closure, an actual branch-contained rational curve supplies a negative extremal ray with deficit at most six. It gives a first projective operation, not yet a new RC field. This RC target is distinct from the nonuniruled canonical field analyzed above.

## Projection and graded operations retain their gates

[An inner projection](../work/inner-projection-finite-quotient.md) from the stated very ample atomic source, at a point on no contained line, gives a bounded source sector whenever it is nonbirational: its degree is two or four and a target contraction produces a finite map from the original source to a uniformly $1/4$-lc $\mathbf Q$-Fano threefold. No useful centre is universally produced.

[Weighted inverse-form reducibility](../work/quadratic-generator-production.md) extends the standard apolar bounded sector to the actual free nonstandard source setup. In Picard number one it gives Hodge-$42$, bounded volume, or $46\le c\le90$ with Hodge sum at most $541$. Its separate linear-presentation theorem confines a single quadratic normalization defect to the stated vertex, point, or genus-one double-curve alternatives. It does not bound the general quadratic-generator count.

[The trace-socle construction](../work/quadratic-graded-lift.md) produces an actual canonical finite target from four linear normalization parameters and a section with nonzero fourth socle power. A proper field gives a smooth crepant endpoint of smaller Cartier cube; the field may equal the original one. A normal raw five-section image gives a bounded source sector. The reduced flag target has a quantified obstruction-space cost, which is not a proof that smoothing fails.

**Syzygy correction:** shifted $\beta_{1,3}$ counts ideal relations of total degree four. Cubic annihilator relations are allowed; absence of primitive cubic ring generators is a different theorem. [Graph and quadratic Artinian targets](../work/quadratic-apolar-target.md) remain candidates, with no smooth or integral lift through the prescribed source proved.

The [whole-support alignment theorem](../work/contracted-support-alignment.md) also closes one former loop: at large volume the specified one-fewer-point jet map has no contracted source prime in any Picard rank and has intrinsic extraction dimension three. Source contraction does not repair that same field.

## Separate conditional external premise

[The conditional Hodge note](../work/conditional-top-form-hodge-bound.md) assumes Theorem 5.1 of OpenAI's *Uniform indices for semi-log-canonical log Calabi–Yau pairs*, October 5, 2026. That manuscript and its October 3 companion are outside the three adopted inputs; their proof chain has not been reviewed here.

Under that additional rank assertion, local Torelli and a very-general full deformation give
$$
h^{2,1}(X)\le\max\{21,\lfloor(R_3-2)/2\rfloor\},
$$
and the same conditional bound for $ih^{2,1}(Y)$. **This is not an unrestricted established bound under the unit's adopted premises.** Even accepting the extra theorem leaves $h^{1,1}$ uncontrolled. No main result above depends on it.

## Remaining general step

The active remainder includes the birational canonical-image case, controlled models for the remaining RC fields, actual proper finite fields and admissible graded lifts, and absolute intersection-Hodge or Cartier-Picard control on the small ample model. The new bounded sectors and model constructions narrow the problem, but the requested uniform Hodge-sum proposition is not decided.
