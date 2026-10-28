# Model production and the remaining source bound

Date: 2026-10-28. Baseline: 876fc24. Owner explicitly reactivated the goal after the completed quota pause, and root confirmed the active status. The old 99-percent reading does not authorize another automatic pause. The unrestricted Hodge-bound proposition remains unresolved; this synthesis records the frozen arguments of the current batch. New deductions await separate mathematical review, and unchanged inputs were not independently audited.

## The small-model Chern transfer is now available

The preceding batch produced, for every sufficiently large residual minimum selector $H$, a small crepant contraction $f:X\to Y$ with isolated terminal Gorenstein target and $H=f^*A_0$. Its exact intersection-Hodge identification is retained.

The new [intrinsic Euler comparison](small-resolution-euler-charge.md) defines
$$
\sigma(Y)=\sum_p(\mu_p+n_p),
$$
where $\mu_p$ is the threefold Milnor number and $n_p$ counts reduced exceptional curve components. It proves
$$
f_*(c(T_X)\cap[X])=c_F(Y)+\sum_p(\mu_p+n_p)[p],
\qquad e(X)=e_{\rm vir}(Y)+\sigma(Y).
$$
The comparison is intrinsic to the local complete intersection. No global smoothing is needed. Chern–Mather Euler has the opposite correction, $e_{\rm Ma}(Y)=e(X)+\sum_p(m_p-n_p)$; it must not be substituted for virtual Euler.

[The singular principal-parts theorem](small-model-chern-bound.md) then proves, for very ample Cartier $A$ on $Y$, with $d=A^3$ and $c=c_2(X)f^*A$,
$$
\boxed{e(X)+6c\ge\sigma(Y)+Q(d,c),\quad
Q(d,c)=20d(1-s)^2(1+2s),\quad
s=\sqrt{1-c/(10d)}.}
$$
It also gives the mixed-intersection lower bound and the direct sum estimate
$$
h^{1,1}(X)+h^{2,1}(X)
\le\frac{4d+14c}{3}-\frac{\sigma(Y)+Q(d,c)}2.
$$
The proof uses the full projectivization of the singular principal-parts sheaf, extension across the small exceptional set, and an ample-polarization limit in the section estimate. It does not declare the smooth jet bundle of $f^*A$ nef.

For arbitrary ample Cartier $A_0$, the produced multiple $16A_0$ is very ample. Thus the original minimum data $V=A_0^3$, $c_0=c_2(X)H$ satisfy
$$
e(X)+96c_0\ge\sigma(Y)+Q(4096V,16c_0).
$$
In the explicit free-selector sector of [quadratic generation](nonstandard-selector-production.md), $2A_0$ is already very ample, so the linked corollary is
$$
\boxed{e(X)+12c_0\ge\sigma(Y)+Q(8V,2c_0).}
$$
This stronger version retains freeness, birationality, and the generation theorem's numerical range. Both estimates still depend on source invariants; neither is an absolute Hodge-sum bound.

## Actual smoothing has a separate exact criterion

[The global criterion](small-model-smoothing-criterion.md) and [polarized construction](small-model-deformation.md) identify when the local smoothings globalize. Let $I$ be the original nodes and let $N$ be the span in $H_2(X,\mathbf C)$ of exceptional curves over the nonordinary points. A projective polarized Gorenstein smoothing exists exactly when
$$
\sum_{i\in I}a_i[C_i]=0\quad\bmod N,\qquad a_i\ne0\text{ for every node}.
$$
The empty relation is allowed, so a model with no nodes is smoothable. The given polarization extends, and its cube and second-Chern pairing are preserved.

For an actual smoothing $Y_t$, writing $k$ for the exceptional homology-span rank,
$$
h^{1,1}(X)=h^{1,1}(Y_t)+k,\qquad
h^{2,1}(X)=h^{2,1}(Y_t)+k-\sigma(Y)/2.
$$
The smooth very-ample theorem gives a sharper constant in this sector, including $e(X)+36c_0\ge\sigma(Y)$ when $V>1$. These statements are not used to justify the intrinsic principal-parts theorem.

A purely nodal model failing the all-nonzero-coefficient relation remains nonsmoothable under sufficiently small polarized deformations of its smooth source: its $(-1,-1)$ curves and relation matrix persist. Flop choices or an unrelated local smoothing are not substituted for this global criterion.

## The original canonical field

[Finite canonical-field production](canonical-image-finite-production.md), with its [polarized quotient proof](polarized-canonical-quotient.md), resolves the varying-group issue for the original very-general jet system. If its actual field extension $F/R$ is Galois of degree $d\ge2$, then
$$
\boxed{V<\max\{128,27d^2+3\}^{\,4}.}
$$
In particular the quadratic branch has $V<128^4$, and the cyclic cubic branch has $V<246^4$, at arbitrary Picard number.

The deck group preserves the original full section ring and acts regularly on its ample model. Quotient Weil polarization has cube $V/d$; its Cartier index does not change the real nef comparison. The finite polarized automorphism group permits the jet points to be chosen simultaneously very generally before the quotient is known. Descended effectivity gives
$$
V/d\ge Nm^3(1-1/N)^4,
$$
contradicting the original point budget at large volume. Volume-form descent is unnecessary for this bound; it is needed only for the additional quasi-étale $K$-trivial quotient conclusion.

[The non-Galois extension](nonextracting-field-production.md) proves the same bound when the normal closure is étale over the original smooth source. For the specified one-fewer-point system, its bound is $V<\max\{128,27d^2+4\}^4$; in degree three this is $247^4$. Finite étale covers of bounded degree and their finite polarized automorphism groups resolve the simultaneous very-general choice in this case. Étaleness is not inferred from volume-form descent alone.

The new [cubic fixed-part calculation](cubic-branch-canonical-budget.md) then closes the remaining positive-genus cubic branch for that one-fewer-point system. Beauville gives $d\le3$ and, in the non-Galois cubic case, $v-M_{\rm can}^2\le30$. A source branch component would contribute a unit-coefficient canonical fixed curve and force
$$
\dim U-3\le v-M_{\rm can}^2\le30.
$$
The actual large-volume system has $\dim U>33$ and contracts no source prime, so this branch is empty. Purity gives an étale normal closure, contradicting the preceding packing bound.

The remaining nonuniruled cases use the canonical index cover inside the source field. Its index divides the field degree. Index three in degree three is already Galois; in degree four, index two or four produces a nontrivial subgroup fixing every adjoint ratio, so the same subgroup packing applies. Index one returns the positive-geometric-genus case. No general index-one assertion is used.

Consequently, for this specified one-fewer-point system and $V\ge73^{12}$ outside the inherited bounded alternatives,
$$
\boxed{R=F\quad\text{or}\quad R\text{ is uniruled of degree }2\le[F:R]\le9.}
$$
The finite-fundamental-group residual then has an actual RC target in the second case. **The birational case $R=F$ remains.** A bounded-degree RC map is also not yet a uniform Hodge bound. The canonical nonuniruled field and the RC cubic branch theorem below are distinct constructions.

## A finite smooth-source endpoint gives genuine integral descent

[The aligned finite-model theorem](aligned-source-contraction.md) assumes an actual finite map from a smooth strict Calabi–Yau source, together with descent of its volume form and an actual section space generating the lower field. It produces a smooth projective crepant Calabi–Yau model $Z$ of that new field, including in the non-Galois case.

For the descended integral Weil divisor $B$, the degree-one reflexive section space is preserved by rounding $r^*B$ down on $Z$. Removing its fixed divisor gives an integral big movable $M$ with birational degree-one system and
$$
\boxed{0<\operatorname{vol}(M)\le V/d,\qquad
\mu_{\rm mov}(Z)\le\lfloor\mu_{\rm mov}(X)/d\rfloor.}
$$
Thus the Cartier-index obstruction from the previous batch is removed at this actual finite smooth-source endpoint. The general production of that endpoint remains open; a finite model with only singular source does not automatically suffice.

[The quadratic quotient calculation](quadratic-quotient-hodge-descent.md) also produces the projective crepant resolution directly and proves, in Picard number one,
$$
h^{1,1}(X)+h^{2,1}(X)
\le2\bigl(h^{1,1}(Z)+h^{2,1}(Z)\bigr)-2.
$$
No separate bound for fixed-curve genera is required. Bare iteration of a factor-two Hodge transfer is not an absolute bound, and subsequent quotients need not retain Picard number one. The Galois jet theorem above gives the actual uniform bound for its original quadratic branch without that recursion.

## The specified jet map has no source-prime repair at large volume

[contracted-support-alignment.md](contracted-support-alignment.md) combines the full-system floor
$$
H^2D\ge h^0(X,H)-3\qquad(H^2D>0)
$$
with the prior whole contracted-source budget. The small ample-model theorem removes zero-degree primes. Therefore the specified one-fewer-point jet map has no contracted source prime at $V\ge73^{12}$ in any Picard rank, outside the inherited bounded alternatives. Its intrinsic extraction dimension is three.

This closes the proposed source-prime repair for that particular high-volume field. It does not exclude all rational fields on the source. Nonextracting source contractions can only enlarge the extraction set at each target valuation, and contracting every originally contracted prime cannot turn this same field into a finite morphism to a projective target. The earlier individual crepant operation remains valid in its own scope.

## An ordinary cubic RC branch sector is now bounded

[conductor-field-descent.md](conductor-field-descent.md) assumes an actual non-Galois cubic RC field and branch smooth off a nonempty finite set of ordinary non-klt points. Let $A$ be the corrected adjoint on their point blowup. If $A$ is nef and either one point has even multiplicity or the half-branch line bundle is ample, then
$$
1\le\kappa(L)\le2,
$$
and the source lies in the fibred smooth-flop bounded sector. The even case includes multiplicity six.

The proof uses global contact from the conjugate volume forms and does not assume normality, rational singularities, or a descended involution on the orbit divisor. It therefore removes the earlier conductor escape within this nef sector.

For ample half-branch and general-type closure, $A$ must be non-nef. An actual rational curve in the branch gives a negative extremal ray with
$$
0<\sum_i(\lfloor m_i/2\rfloor-2)\operatorname{mult}_{p_i}C-NC\le6.
$$
This supplies a first projective operation, not yet an untwisting or a changed RC field. Nonordinary branch remains outside the theorem.

## A conditional nonuniruled cubic model

[cubic-nonextracting-model.md](cubic-nonextracting-model.md) concerns the different non-Galois cubic field over a canonical torsion-$K$ target. Every source branch component is birationally ruled: its paired extension valuation is the ordinary blowup of a curve on the smooth source.

A positive weighted combination of branch components that intersects every chosen covering ruling negatively forces Kodaira dimension zero of the closure and produces finite nonextracting canonical $K$-trivial quotient models. This finite intersection test is not proved automatic. The resulting intermediate source is not asserted smooth, so the smooth-source descent theorem above cannot be applied without its remaining model step.

[The general production theorem](nonextracting-field-production.md) also proves that canonical normalization of the original source in the closure, together with actual volume-form descent, excludes a general-type closure. Outside the fibred case it produces a finite canonical $K$-trivial endpoint after source flops and a crepant contraction. This is nonextracting production, not automatic étaleness over the original source or smoothness of the finite intermediate model.

## Projection and weighted-generator production

[The inner-projection theorem](inner-projection-finite-quotient.md) assumes the actual very ample atomic source system and a point on no contained line. A nonbirational inner projection then has degree two or four, and its target modification produces a finite morphism from the original source to a uniformly $1/4$-lc $\mathbf Q$-Fano target. This bounds the actual selector volume. Normality of the raw projection image is unnecessary. No suitable nonbirational centre is forced.

For a source defined scheme-theoretically by quadrics, every one-point inner projection is birational; the specified two-point-span projection has degree at most two, with a nonbirational case giving a bounded ramified quotient sector. This uses actual quadratic defining equations, not merely ring generation in degrees one and two or a quadratic Artinian target.

[The weighted inverse-form theorem](quadratic-generator-production.md) extends the earlier standard reducibility sector. For the actual free minimum in its stated low-Chern range, reducibility of the weighted degree-four inverse form gives Hodge-$42$, $V<120^4$, or $g\le2$ and $46\le c\le90$, where $g$ counts primitive quadratic algebra generators. In Picard rank one the last case gives Hodge sum at most $541$, and the whole stated sector is uniformly Hodge bounded. No factorization is produced universally.

The same note proves a linear presentation for $R/\mathbf C[R_1]$ as a module over $\operatorname{Sym}R_1$. If $g=1$, the only projective nonnormal-conductor possibilities are a point or a line. Their inverse conductors are respectively a length-two scheme or a connected Gorenstein genus-one double cover of the line with polarization degree two. The first image is normal in codimension one, so an $S_2$ first image is normal. These results do not bound $g$ in general or identify a new smaller source class.

## Syzygy convention and active remainder

The authorized correction to the previous synthesis is retained: shifted $\beta_{1,3}$ means minimal ideal relations of total degree FOUR. Cubic annihilator relations are permitted; generation of the section ring in degrees at most two is a different statement. The graph-quartic target is not excluded by its cubic-relation count. The new [quadratic target calculation](quadratic-apolar-target.md) records exact graph generators and a quadratic Gorenstein target in the residual Hilbert strata, with no smooth or integral source lift asserted.

[The trace-socle construction](quadratic-graded-lift.md) starts instead from the actual smooth standard Picard-one source. For a linear Noether normalization $S$ and a section $u$ with $\bar u^4\ne0$, normalization of $S[u]$ in its own field is Gorenstein with $a$-invariant zero. It produces an actual finite quasi-étale canonical target and a smooth projective crepant model with Cartier cube $V/m$. The degree $m$ may equal one, returning the original field; no strict decrease is claimed without properness.

If the raw five-section hypersurface image is normal, it is a canonical quintic. The source then has $c=0$ or $c/V\ge1/(5L)$, with $L=\operatorname{lcm}(1,\ldots,168)$, giving a bounded source sector through the inherited positive-ratio theorem. A nonnormal image retains its conductor of class $(\delta-5)A$. The same note proves a degree-zero obstruction-space lower bound for the reduced flag-sphere target, at least $\max\{0,(2V-5c)/4\}$. Nonzero obstruction space is not a proof that a particular smoothing fails.

## Separate conditional external premise

[conditional-top-form-hodge-bound.md](conditional-top-form-hodge-bound.md) derives a middle-Hodge bound **conditional on** Theorem 5.1 of [OpenAI, *Uniform indices for semi-log-canonical log Calabi–Yau pairs*, October 5, 2026](https://github.com/openai/math/blob/main/preprints/Uniform-indices-for-semi-log-canonical-log-Calabi-Yau-pairs-October-5-2026/uniform-slc-index.pdf). This manuscript and its October 3 Iitaka companion are outside the three directly adopted inputs. Their proof chain has not been reviewed here.

Under that additional rank assertion, the full deformation space and local Torelli make the very-general top-form rational Hodge substructure equal to $H^3$. The deduction is
$$
h^{2,1}(X)\le\max\{21,\lfloor(R_3-2)/2\rfloor\},
$$
with the same conditional bound on $ih^{2,1}(Y)$ for the small model. The rational-image hypothesis is verified for finite-fundamental-group strict threefolds, and the infinite-fundamental-group case uses the standard finite étale decomposition.

This is not an unrestricted established Hodge bound in the unit's adopted-premise framework. It controls only the middle Hodge number; $h^{1,1}$ remains a separate problem even if the additional theorem is accepted. None of the current small-model, quotient, branch, or graded deductions depends on this external premise.

The remaining central routes are the birational canonical-image case, controlled models of the remaining RC fields, an actual smooth finite endpoint or compatible crepant extraction in other supplied systems, absolute intersection-Hodge/Chern control, and an admissible graded lift. Established obstructions are not reopened as pending steps, and the research goal remains active.
