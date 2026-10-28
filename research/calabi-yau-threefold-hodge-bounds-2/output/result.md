# Source feedback and the remaining Hodge bound

Date: 2026-10-28. Status: **the unrestricted Hodge-bound proposition remains unresolved**. This batch proves new Hodge-bounded source sectors, constructs a canonical-image subfield from the actual minimum system, and controls the full branch and extraction support of the selected map. It also proves precise limitations of the proposed recovery operations. All new deductions await separate mathematical review. No counterexample to the stated proposition has been constructed.

## Target and authority

The target is one integer $B$ such that

$$
h^{1,1}(X)+h^{2,1}(X)\le B
$$

for every smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. No polarization, map-degree, fibration, or fundamental-group bound is an input.

[ENTRY.md](../ENTRY.md) and [input/README.md](../input/README.md) govern the research. The supplied papers remain adopted under their original hypotheses without independent audit. [feedback-route.md](../work/feedback-route.md) gives this batch's detailed result and scope; the [continuation](../work/continuation.md) records the handoff. Earlier valid results remain in the [core](../work/core-route.md), [production](../work/production-route.md), and [residual](../work/residual-route.md) records.

## General source feedback

Let $H$ be an actual integral nef-big minimum positive integral movable-volume selector on a smooth flop model outside the fibred class. Put

$$
V=H^3,\qquad c=c_2(X)H.
$$

For $V\ge20^4$, the [adjoint-section construction](../work/jet-surface-canonical-field.md) uses

$$
m=\lfloor V^{1/4}\rfloor,\qquad
N=\left\lfloor\frac{V-186}{m(m+1)(m+2)}\right\rfloor,\qquad
j=h^1(X,H\otimes I_Q^m).
$$

Outside the inherited Hodge-sum-$42$ and bounded quadratic-quotient alternatives, it proves

$$
\boxed{c+12j<32V^{3/4}-332.}
$$

Thus **every fixed positive Chern-ratio sector $c\ge\varepsilon V$ is uniformly Hodge bounded**. Outside those bounded alternatives, its volume is less than $\max\{20^4,(32/\varepsilon)^4\}$. Any sequence escaping all Hodge bounds must therefore have $V\to\infty$ and $c/V\to0$.

The independent [complete-kernel theorem](../work/normal-selector-feedback.md), using a reserve of six sections, gives $c+12j<48V^{3/4}-36$ for $V\ge27^4$ with only the Hodge-$42$ alternative. Its actual rational map to $\mathbf P^3$ has degree less than $4V^{3/4}$. The two statements use different point counts; their superabundances are not identified.

Neither theorem assumes freeness of $|H|$, normality of its first image, or generation of the fat-point ideal. They retain every additional base condition. The residual Chern estimate also implies full negative-cone rigidity, $T^1_{R(X,H)}(-k)=0$ for all $k\ge1$, once $V\ge256^4$ outside the stated bounded alternatives.

## An actual canonical subfield

For the complete high-jet space $U$ and its full base ideal $\mathfrak b$, the multiplier-ideal space

$$
A=H^0(X,H\otimes\mathcal J(\mathfrak b))
$$

contains $U$ and supplies the complete canonical sections of the resolved generic pencil surface. That surface has canonical volume $0<v<8V^{3/4}$ and geometric genus at least $30$. The [adjoint proof](../work/jet-adjoint-section-field.md) consequently constructs the actual global field

$$
\boxed{
K_{\rm jet}\subseteq R=\mathbf C(a/a_0:a\in A)\subseteq\mathbf C(X),
\qquad [\mathbf C(X):R]\le9.
}
$$

The index divides the degree over $K_{\rm jet}$. In degrees five through nine the target is uniruled, hence rationally connected in the inherited finite-fundamental-group residual class; the infinite-fundamental-group source class is already bounded.

Degree one remains possible, and degrees two through four retain their image conditions. Thus this is a source-linked canonical subfield, **not a universal bounded-degree RC field**. The bounded quadratic alternative above follows when its canonical-surface inequality forces degree two onto a ruled image.

## A direct Hodge bound from the actual inverse quartic

[The apolar theorem](../work/apolar-selector-geometry.md) treats Picard rank one with an actual minimum $H$ whose four-linear-parameter Artinian reduction is generated in degree one. This implies generation of the full ring and very ampleness of $H$ on the smooth source. Mere normality of the first image is insufficient.

If the concise inverse quartic of that actual reduction is reducible, then

$$
\boxed{
h^{1,1}+h^{2,1}\le42,\qquad
V<120^4,\qquad\text{or}\qquad54\le c\le90.
}
$$

The entire stated sector is uniformly Hodge bounded. In the last alternative,

$$
\boxed{h^{2,1}\le270,\qquad h^{1,1}+h^{2,1}\le271,}
$$

without a proved volume bound. The linear-algebra argument permits overlapping quadratic factors. The direct Hodge estimate uses the actual very-ampleness hypothesis and the cited Chern inequality.

There is a firm restriction on deforming toward this sector. Write the Artinian Hilbert vector as $(1,a,b,a,1)$, so $b=4a+22-c/2$. If $a\ge70$, $b>3a-2$, and $c>90$, **the entire fixed Hilbert stratum contains no reducible concise quartic**. Standard Picard-one sources escaping the established Hodge bounds eventually enter this range. A fixed-Hilbert-vector Artinian deformation cannot reach that particular target, even before its lifting obstruction is considered.

## The selected image does not restore a smaller source class

The [full extraction calculation](../work/high-jet-extraction.md) now controls all residual-base valuations. For the actual selected map, the reduced branch and extraction-image union on $\mathbf P^3$ has degree at most $40V^{3/4}$. This is a quantitative bound for the whole support, while its intrinsic nonbigness and the original-source normal closure's canonicality remain unproved.

Three recovery tests now have exact answers:

* [Relative pluricanonical recovery](../work/crepant-volume-recovery.md): every connected pencil with movable source trace $D$ has moving trace exactly $2nD$ in its complete relative $n$-canonical system. For the minimum pencil, the recorded $|5K_{\rm rel}|$ image can have degree at most $750v$, but its source hyperplane trace is $10H$ with volume $1000V$.
* [Normalization of the jet ring](../work/normal-selector-feedback.md#why-normalizing-the-jet-image-does-not-lower-the-source-minimum): the small moving ring is already normal and is strictly contained in the full source ring with the same fraction field. The source ring is not finite or integral over it. Its normalized projective image retains a nonzero canonical extraction divisor and is not a new $K$-trivial source.
* [A cube-one reset](../work/iterated-degree-production.md): actual point blowups carry nef-big $L$ with $L^3=1$, while every $|kL|$ for $1\le k\le H^3+1$ still has surface image. Growing multiples on a fixed source therefore disprove uniform generically finite generation from blowup cube alone.

The generated-pencil construction also realizes exact recovery costs at the $V^{3/4}$ scale. It does not construct an unbounded minimum-CY family or refute every possible additional reverse inequality with exponent below $4/3$; such an estimate could itself prove boundedness.

Making the point-blowup system uniformly ample and taking general finite projections gives an [actual nonempty map family](../work/jet-map-family-production.md), but every member has intrinsic extraction dimension three and noncanonical original-source normal closure. The [generic branch calculation](../work/jet-projection-branch-defect.md) proves non-log-canonicity at the selected points. This excludes that regularization procedure, not every map from the original high-jet system.

## A cubic replacement has a concrete gate

Two new constructions can yield an actual better field, under explicit geometric conditions.

[Full-image cubic promotion](../work/new-frame-cubic-production.md) builds a field of index exactly one or three from a free birational complete system and a reduced section pair. Properness is equivalent to invariance of the **full actual dualizing-image ideal** under a specified order-three matrix. Success gives a regular cubic quotient of the canonical ample model and a uniform source Hodge bound, without assuming canonical upper normalization. The universal conic relation alone does not force success.

[Ordinary-point production](../work/cubic-point-production.md) proves that a smooth ample double-plane divisor branched in degree at least eight gives a quadratic RC field. For a genuine cubic RC presentation with branch smooth off a nonempty finite set of ordinary non-klt points, its corrected adjoint cannot be ample. In the nef-big case an even point of multiplicity at least eight produces a source orbit divisor birational to a double plane. If that divisor is ample, normal, and has rational singularities, the quadratic replacement applies. A Picard-one source with minimum RC degree three must retain a nonnormal or nonrational defect there.

These conditions are not universally produced. The independent [map-variation obstruction](../work/ample-branch-field-production.md) shows that fixed-resolution cubic morphism families preserve their embedded lower field, and a change preserving the two general projection coordinates cannot give a distinct cubic field.

## Direct Hodge comparison and actual lifting

The [pencil Hodge-trace theorem](../work/jet-pencil-hodge-trace.md) constructs a pencil in the same minimum class whose reduced original base has first Betti number less than $50V^{3/4}$. Its exact mixed-Hodge graph sequence separates this original-base correction from the source summand. Source trace removes it; later resolution Jacobians and trace-surviving conductor or intersection cohomology remain uncontrolled.

[The canonical boundary theorem](../work/non-toroidal-charge-control.md) gives

$$
\kappa_{\rm BCOV}\ge-\frac23h^{2,1}
$$

for every normal canonical central fibre in smooth total space, including arbitrary singular curves and enhancement points. This replaces an unknown negative boundary allowance by a Hodge-controlled term. The aggregate estimate still contains unknown Hodge numbers and base complexity, with no absorption argument. Reducible dlt and singular-total-space boundary remain outside its scope unless the specified comparison is produced.

[Full graded multiplication tables](../work/graded-endpoint-production.md) give genuine flat projective Gorenstein families. Their exact Artinian lifting obstruction is identified, and its vanishing gives local actual lifting through the smooth source. No universal vanishing or suitable endpoint is proved. This degree-zero route differs from the negative full-cone tangent that vanishes in the residual range.

Finally, [normalized numerical packing](../work/normalized-positivity-hodge.md) does not imply Ricci-flat diameter or noncollapse: a fixed-minimum quintic degeneration already disproves that implication while its Hodge numbers stay fixed. Choosing controlled deformation representatives remains open. The [logarithmic point-packing calculation](../work/local-positivity-feedback.md) likewise has zero discriminant charge per point and restores the original source cube upon descent.

## Remaining general step

The surviving problem includes low-Chern-ratio sources, irreducible or nonstandard actual inverse forms, uncontrolled low-degree canonical images or RC-cover singularities, and full-image symmetries not forced by section existence.

Further progress must control an invariant that survives return to the source: an absolute Chern or Hodge bound, a successful field replacement, a controlled operation at a genuinely contracted source prime, or an actual endpoint available in the relevant graded stratum. The new source feedback and direct bounded sectors narrow this problem substantially, but they do not decide the unrestricted proposition.
