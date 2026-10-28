# Completed route synthesis

Date: 2026-10-28. Scope: completed research deductions added after commit c259ba9, including the intrinsic-extraction batch committed as e821a9b. The statements below retain their authors' evidence status: **new derivations pending separate mathematical review**. This is a synthesis of the recorded proofs, not an independent audit. The supplied papers remain directly adopted under [input authority](../input/README.md).

The continuation beyond d8741b3 is recorded in [production-route.md](production-route.md), including the subsequent closure of the rank-four dynamic residual described historically below.

The unrestricted uniform Hodge-bound proposition remains unresolved. No unbounded-Hodge family has been constructed. The strongest new results identify the two support obstructions on the smooth source and distinguish selected cover complexity from the complexity of arbitrary maps.

## Result integration

Write $F=\mathbf C(X)$ for a smooth strict projective Calabi–Yau threefold, $K\subset F$ for a finite subfield, and $L/K$ for its normal closure.

1. **Intrinsic extraction becomes a source divisor.** [big-extraction-geometry.md](big-extraction-geometry.md) defines $D_{\mathrm{mix}}\subset X$ as the reduced union of represented source prime divisors whose restricted $K$-valuation also has an extension exceptional over $X$. It proves

    $$
    \kappa_{\mathrm{exc}}(X/K)=\kappa(X,D_{\mathrm{mix}}).
    $$

    Every component maps with degree at most $[F:K]-1$ to an uniruled surface. The source component itself need not be uniruled. Positive weights making the boundary nonpositive on a covering curve class of each component prove nonbigness. The smooth ruled-surface specialization requires an actual morphism to a curve with general fibre $\mathbf P^1$; it is not automatic for these finite covers.

2. **Normal-closure type becomes source branch support.** [orbifold-tensor-descent.md](orbifold-tensor-descent.md) proves, for any finite Galois $L/F$, that

    $$
    \kappa(L)=\kappa(X,B_L),
    $$

    where $B_L$ is the reduced divisorial branch support on the original smooth $X$. No SNC branch condition or canonical-singularity condition on the finite normalization is assumed. For $d=[L:F]$ and $t=\operatorname{lct}(X,B_L)>0$,

    $$
    d(t/2)^3\operatorname{vol}(B_L)\le\operatorname{vol}(L)\le d\operatorname{vol}(B_L).
    $$

    The threshold belongs to the selected divisor; it has no uniform lower bound here. Together with the earlier normal-closure comparison, this gives $\kappa(X,D_{\mathrm{mix}})\le\kappa(X,B_L)$, without asserting equality.

3. **A rational fibration has an exact section field.** [horizontal-surface-production.md](horizontal-surface-production.md) proves on a genuine graph resolution $a:W\to X$, $g:W\to T$ with connected fibres, for $D=a_*g^*H$ and very ample Cartier $H$,

    $$
    I(D)=\operatorname{Frac}\bigcup_mH^0(Y,mR),
    \qquad \kappa(X,D)=\dim T+\kappa(Y),
    $$

    where $Y$ is the proper smooth generic fibre and $R$ consists of all horizontal $a$-exceptional primes restricted to it. If the right side is less than three, the source has a fibred smooth flop model. An arbitrary birational model with omitted source valuations gives only the weaker [pole-field upper bound](horizontal-extraction-tolerance.md). The valence test in the exact note is a sufficient production condition, not a theorem that every pencil has nongeneral-type fibre.

4. **Selected normalized canonical volume suffices, with a stronger target than Hodge boundedness.** [normal-closure-volume.md](normal-closure-volume.md) proves that a uniform bound

    $$
    \operatorname{vol}(L)/[L:F]\le V
    $$

    for one selected finite Galois general-type extension per source makes the collection birationally bounded and hence Hodge bounded. No degree bound or rationally connected lower quotient is required. Existence of such covers, even degree-two covers, is equivalent to birational boundedness for this class. It is not asserted equivalent to Hodge boundedness.

5. **Degree cannot bound every closure volume.** The same note constructs rational degree-four subfields of one fixed strict Calabi–Yau field with normal-closure group $D_8$ and canonical volumes tending to infinity. This is a counterfamily to a proposed auxiliary volume bound, not to the original Hodge conjecture. The fixed source is already fibred and already has a degree-two map to $(\mathbf P^1)^3$. The result therefore does not exclude minimum-degree or otherwise optimized selection, especially in the nonfibred residual class; it does not prove that such optimization succeeds.

These five results belong in [the main result](../output/result.md). The earlier [full-support theorem](extraction-support-bound.md), [finite target saturation](extraction-production.md), and [non-general-type closure theorem](non-general-type-normal-closure.md) remain the boundedness mechanism they refine.

## Supporting route

| Route and completed note | Strongest recorded conclusion | Qualification and remaining input |
| --- | --- | --- |
| [Degree production](bounded-degree-production.md), [curve-fibration production](covering-family-production.md) | For every smooth projective threefold, $\operatorname{RCirr}\le\operatorname{irr}\le C_3\operatorname{RCirr}$ with absolute $C_3$. An actual hyperelliptic rational curve fibration of genus at least two produces a degree-two Galois map to a rationally connected threefold and a uniform Hodge bound independent of genus. | Composition to a rational target need not preserve extraction dimension. Fixed prime generic gonality gives bounded degree but no automatic support control beyond degree two. General covering families still need incidence descent; no universal rational fibration is produced. |
| [Atomic projection](selector-extraction-bridge.md), [weighted parameter map](weighted-normalization-projection.md) | A section-atomic bounded-degree map to an uniruled threefold is Hodge bounded if every extraction surface spans a linear subspace of ambient codimension at least two. Whole-support rigidity survives normalization and resolution. | Atomicity is $h^0(H-D)\le1$ for every nonzero effective $D$. The actual weighted parameter map has extraction dimension zero but degree exactly $4H^3$. The old degree-twelve high-Chern sector was already bounded; the surviving low-Chern estimate grows with the deficit. |
| [Controlled deformation](extraction-deformation.md), [Galois specialization](map-specialization.md) | Extraction dimension is constant in the stated simultaneous-resolution family over a fixed target with $H^1(\mathcal O)=0$. A geometric-generic degree-$e$ Galois rational map to $\mathbf P^3$ specializes with the same group and degree in a smooth strict CY family with finite fundamental group. | Intrinsic constancy additionally requires the source-saturation family hypothesis. Specialization runs from generic to special fibre; it does not extend a chosen special map to a general source. Ordinary degree specialization does not preserve extraction data. |
| [Canonical representation](normal-closure-canonical-representation.md), [horizontal residue obstruction](canonical-orbit-base-support.md) | The conjugate volume-form orbit is one irreducible representation of dimension at most $e-1$. For primitive non-Galois extensions it is projectively faithful and realizes the cover as base change from its Stein base. Vertical full fixed support gives a fibration. | A general-type closure with low-dimensional orbit image has horizontal fixed support big on the generic fibre. The fixed divisor must include divisors created by resolving the base ideal. Decomposition-group restrictions give further conditional exclusions, not general elimination of this support. |
| [Cubic field](cubic-field-reduction.md), [resolvent geometry](cubic-resolvent-geometry.md) | A non-Galois cubic extension over a rationally connected field is a base change of a fixed $S_3$ pencil cover. The normal closure and quadratic resolvent have equal irregularity, at most two. A spectral construction realizes an ample canonical closure and horizontal fixed support ample on the pencil's generic surface. | The example lies in an already bounded finite-morphism sector. Universal exceptionality of horizontal fixed primes does not force their generic-surface support nonbig. The sign multiplicity, equivalently the resolvent geometric genus, and canonical volume remain unbounded by this argument. |
| [Orbifold comparison](orbifold-map-reduction.md) | On a smooth equivariant cover model, the defect between the normal-closure orbifold boundary and the canonical norm boundary is effective, has Iitaka dimension $\kappa(L)$, and has support equal to extraction images together with unequal-ramification images. | The larger closure boundary need not pull back regularly to $X$. Specialness, Bochner vanishing, and moduli positivity do not supply the missing closure-volume upper bound. |
| [Direct Hodge transfer](finite-cover-hodge-transfer.md), [exceptional cancellation](decomposition-support-hodge.md) | Source Hodge pieces have exact boundary/local-system formulas. For a source-saturated finite normalization $Z$, $H^k(X)$ is a direct summand of $IH^k(Z)$ for $k=2,3$, with stronger one-sided exceptional terms. | On an arbitrary normal model, source-contracted prime divisors contribute their count and surface irregularities. Ordinary cohomology of a singular model is not substituted for intersection cohomology. Cover-locus topology or invariant intersection cohomology still needs a uniform bound. |
| [Compact completion](persistent-relation-geometry.md), [period estimate](persistent-period-geometry.md) | A uniform logarithmic base-complexity bound for non-isotrivial compact smoothing families with smooth projective total space and isolated rational singular fibres bounds entire small cDV transition chains from terminal Hodge bounds. No initial unipotence hypothesis is required. | If $\ell\le\ell_0$, terminal Hodge numbers are bounded by $(A,H)$, $\beta=1+\pi\ell_0(H+2\sqrt H+2)$, and $c_0=12+6(\ell_0+2)H$, the source Hodge sum is at most $\beta^H(A+c_0)-c_0$. All-nodal boundary gives the sharper $c_0=12$. General boundary needs a negative BCOV-slope budget. Uniform completion and endpoint reachability remain unproved. |
| [Endpoint production](bounded-endpoint-production.md), [ambient production](primitive-endpoint-production.md) | Effective rational divisors of intermediate Iitaka dimension produce fibred smooth flop models; nonbig dimension-zero divisors become entirely exceptional after flops. Extendable central nef integral divisors of cube zero produce fibred very general smoothings. A bounded central algebraic family with $H^2(\mathcal O)=0$ has Hodge-bounded projective smoothing closure. | The family and global divisor must exist. Rank-one sources cannot reach the fibred class by forward projective transitions, a classical obstruction. Uniformly klt smoothings of selected projective cones or uniformly dimensional smooth Fano hosts are sufficient additional inputs, not produced universally. |
| [Quadratic dynamics](nef-arithmetic-selection.md), [rank-four cubic form](rank-four-dynamic-cubic.md) | A biregular automorphism with quadratic first dynamical degree greater than one produces a genus-one fibration in every Picard rank. Outside the earlier bounded sectors, an infinite rank-four automorphism group is virtually cyclic and the intersection form has a totally real cubic-field norm part. | The quadratic criterion uses the actual intersection pairing and accepted semiampleness. A higher-degree eigenplane has no nonzero rational point, without excluding rational points in a larger nef face. The subsequent [geometric escape](cubic-field-geometric-escape.md) closes this rank-four cyclic residual and bounds the entire rank-at-most-four infinite-automorphism sector; the conditional norm-form derivation remains an input. |
| [Spherical selector](stable-selector-general-bound.md), [tangent stability](tangent-stability-absolute-bridge.md) | A spherical perfect selector with nonzero first Chern class carries all $h^{2,1}(X)$ source deformation directions; its pair obstruction-space dimension is $\rho(X)-1$. A Picard-one tangent tilt-stability strip gives an Euler estimate with an absolute inequality constant. | Selector rank and Hilbert polynomial retain the unknown volume. The Euler estimate also retains volume scale and is weaker than existing linear Euler bounds. Neither rigidity nor the absolute constant is a new absolute Hodge bound. |
| [Completed adjoint model](big-adjoint-mechanism.md) | A finite target extraction gives the intrinsic completed-adjoint ring, canonical model, and minimum adjoint volume. Subsequent target corrections are exceptional and fixed in the divisorial negative part. | This removes target-model ambiguity. It supplies no upper bound for that minimum volume. |

The [circuit relation budget](circuit-relation-budget.md) remains a local obstruction: a short-support relation quotient survives controlled cDV coalescence. The compact-completion route adds an independent global cost; it does not make arbitrary local smoothing curves admit the required completions.

## Universal gap

The present reductions leave three substantive selection problems.

* Select a rationally connected subfield of uniformly bounded degree with nonbig $D_{\mathrm{mix}}$, or obtain another boundedness alternative for its big-support branch. Finite target saturation already resolves the choice of model for a fixed subfield.
* Select a Galois cover with uniformly bounded normalized canonical volume, or directly control primitive integral movable volume or middle cohomology. The selected-cover condition is a birational-boundedness reformulation; the arbitrary-cover version is false.
* Produce suitable nongeneral-type or hyperelliptic rational fibrations, or bounded-complexity compact transition completions and bounded endpoints. None is known uniformly in the remaining nonfibred class, including Picard number one. The classical obstruction to forward reachability of a fibred endpoint requires an enlarged endpoint class containing primitive sources.

The support equality, the one-sided extraction/closure comparison, the direction of specialization, and the distinction between selected and arbitrary cover volume must be retained together. No contradictory scope claim among the completed headline notes has been found during synthesis; this is a provenance and hypothesis check, not independent mathematical verification.
