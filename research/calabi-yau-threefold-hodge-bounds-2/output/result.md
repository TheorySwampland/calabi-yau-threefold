# Actual conductor reduction and the surviving boundary

Date: 2026-10-28. Batch baseline: `54d1800`. **The unrestricted Hodge-bound proposition remains unresolved, and the goal is active.** The strongest new results are actual conductor operations, a larger bounded nonordinary cubic sector, and a marked-boundary criterion that permits the nonzero excess now proved necessary in the cubic nonruled case. Several endpoint equalities also give bounded sectors. No projective Calabi–Yau counterexample has been constructed. New deductions await separate mathematical review.

Owner's historical quota pause was completed and superseded by the renewed exploration instruction.

## Target and record

The target is an absolute bound for $h^{1,1}(X)+h^{2,1}(X)$ on smooth connected complex projective threefolds with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$.

[ENTRY.md](../ENTRY.md) and [input authority](../input/README.md) govern the work. [production-geometry-route.md](../work/production-geometry-route.md) contains the detailed synthesis and nineteen-note manifest; [continuation.md](../work/continuation.md) gives the resume boundary. The preceding [geometry](../work/geometry-route.md) and [adjoint](../work/adjoint-route.md) records retain their valid results and scopes.

## Actual conductor reduction

Both constructions use the actual free minimum selector in the residual range $V=H^3\ge730$, $0\le c_2(X)H\le2V$.

[The two-generator conductor theorem](../work/conductor-model-production.md) turns a divisorial defect supported on a **smooth rational normal scroll** into an integral effective nef divisor on a smooth Calabi–Yau flop model:
$$
(D^+)^3=0,\qquad (D^+)^2H^+=2(t-3)>0.
$$
It works for ample $H$, and for the established isolated terminal Gorenstein small ample model through actual Cartierization and $H$-trivial smooth flops. Log abundance gives a genus-one fibration, placing the source in the inherited fibred bounded class. Cone support is excluded when its inverse vertex is regular on the ample model. The singular cone vertex and higher or lower-dimensional defects remain.

For a **one-generator line conductor**, additionally assume $H$ ample, $\rho(X)=1$, and its full inverse conductor $D$ smooth elliptic. [Projection from the actual conductor ideal](../work/projection-source-production.md) gives
$$
W=\operatorname{Bl}_D X,\qquad M=\pi^*H-E,\qquad
M^3=V-6,\qquad 1\le e\le4.
$$
It contracts no prime divisor. The exceptional surface is the only prime over its low-span image. [The support argument](../work/integral-lift-production.md) consequently proves $\kappa_{\rm exc}=0$, retaining every exceptional divisor of a smooth target resolution. **If this actual target is rationally connected, the source is uniformly Hodge bounded.** Degree one and proper non-RC targets remain; properness and rational connectedness are not forced.

## A larger nonordinary cubic sector

[The one-blowup extension](../work/nonordinary-branch-surface.md) treats the actual non-Galois cubic RC normal closure with ample half-branch bundle and isolated branch singularities. If one point blowup at each singularity makes its strict branch surface smooth, tangent curves may be singular or reducible and tangency is allowed. All multiplicities are at most five; the original normalization is canonical and yields an actual finite cubic RC quotient of the original source. The inherited Hodge and normal-closure-volume bounds follow.

[The cluster theorem](../work/nonordinary-branch-production.md) also permits arbitrarily deep finite high-point sequences, provided multiplicities are even and at least six, tangent curves are reduced, centres avoid intersections of earlier exceptional primes, and the final low points satisfy the stated one-blowup condition. Any nonempty high cluster is impossible. Odd high centres, repeated tangent components, exceptional-intersection centres, positive-dimensional singularity and nonample half-branch remain outside the theorem.

## Necessary excess and its marked-boundary replacement

[The cubic fixed-divisor theorem](../work/elliptic-canonical-cover-constraint.md) and [the common-pencil comparison](../work/excess-boundary-production.md) prove that the actual cubic nonruled canonical-image sector with target $p_g=q=0$ and source jet-surface $p_g\ge30$ has **nonzero horizontal $q_*Z$** in
$$
K_W^\Omega=q^*C+Z.
$$
The old zero-excess conditional theorem remains correct, but its hypothesis is empty in this sector.

The new replacement, in the authored degree-two-through-four actual RC pencil setup, is
$$
\Lambda=\Delta-\frac1d q_*Z,\qquad
A_{Q,\Lambda}(u)\ge1/d,\qquad
K_Q+\Lambda\sim_{\mathbf Q}C,\qquad \kappa(C)=0.
$$
Here $\Delta$ is the averaged branch divisor. **If $\Lambda\ge0$ and every full branch prime outside $C$ has positive $\Lambda$-coefficient on the same model**, a good log MMP contracts $C$. Bounded fully marked log Calabi–Yau geometry bounds the normalized normal-closure volume and then the source Hodge numbers. Nonzero excess is permitted; no canonical $K$-trivial finite source is claimed when it survives.

There is also an actual cubic preparation: resolving the full branch support together with $\operatorname{Supp}\Lambda$ makes every original source branch prime divisorial on the target. Its coefficient is $1/3$ or zero; the zero case has an ordinary curve-blowup companion and a birationally ruled source prime. This preparation can lose effectivity and leaves zero-coefficient branch unmarked. Neither required hypothesis is universally produced.

## Exact endpoint control

* [Orbifold equality](../work/global-hodge-charge.md), with [the quantitative proof](../work/orbifold-flat-hodge-charge.md): for an actual projective crepant resolution $F:X\to Z$, vanishing $\widehat c_2(Z)B=0$ for one ample Cartier $B$ gives
  $$
  \boxed{R(F)\le185{,}794{,}496,\qquad
  h^{1,1}(X)+h^{2,1}(X)\le185{,}794{,}514.}
  $$
  The class-group defect vanishes. This uses projective abelian-quotient uniformization and cohomological McKay, without a Cartier-rank or external middle-Hodge bound. The original minimum ratio $c_2(X)H/H^3\to0$ does not imply that endpoint equality.

* [Final quartic quotient](../work/quotient-endpoint-production.md): on the stated nodal model with $G=C_4$ or $V_4$ and normal antipodal involution,
  $$
  s(X)\le4s(Z)+2(r-r_G)\le4s(Z)+2(r-1),
  $$
  where $s=h^{1,1}+h^{2,1}$, $r=\rho_{\rm Cartier}(W)$, and $r_G=\dim\operatorname{Pic}(W)_{\mathbf Q}^G$. An actual Picard-one Galois quartic trace–socle field gives both $\mu_{\rm mov}(Z)\le\lfloor V/4\rfloor$ and $s(X)\le4s(Z)$. The action and a common Wilson/group endpoint are not universally produced.

* [Zero canonical charge](../work/adjoint-model-production.md): an attained adjoint minimum with $K_T^\Omega L^2=0$ transports to an **integral** nef-big Cartier class on a smooth Calabi–Yau model with $\mu_{\rm mov}=\mu_{\rm adj}$. Outside the already bounded fibred class, this value is at most $729$. Positive canonical charge remains the general case.

## Further actual operations and remaining quantities

[Canonical-support rounding](../work/canonical-section-production.md) produces smaller admissible integral pairs for disjoint curve-and-point presentations with trace divisible by at least three, and for point-only presentations with trace divisible by at least two. It also proves genuine nef indecomposability of the adjoint at a minimum in that model class. Primitive traces and overlapping centres remain.

[The adjoint pencil](../work/adjoint-pencil-production.md) supplies $\operatorname{vol}(A-tS)\ge a-3td$. If $M=A-S$ is nef-big and has no canonical-negative null curve, actual smooth point blowdowns give a smaller admissible pair. At a minimum,
$$
\tau_{\rm nef}(A;S)\le1,\qquad \tau_{\rm big}(A;S)\ge a/(3d).
$$
The model note gives additional single-point integral repairs under explicit generation and finite-fibre hypotheses. No uniform canonical ratio $\theta$ or general repair is produced.

[Map selection](../work/rational-map-selection.md) defines an attained weighted branch-degree minimum $\beta_{\min}(F/K)\ge4[F:K]$. Bounded field degree and bounded $\beta_{\min}$ suffice for Hodge boundedness even with extracted primes. A concrete Cremona operation decreases it under a corrected multiplicity inequality, but that inequality is not forced.

[The elliptic target theorem](../work/elliptic-target-production.md) controls the actual arithmetic torsor using $a=L\cdot G$, with $\operatorname{ind}(E)\mid a$. In the quartic case $a\le18\eta$ and the compatible rational-field degree is at most $72\eta$, where $\eta$ is the actual image-degree excess. This remains nonabsolute, with total variation uncontrolled.

[The projective point-charge correction](../work/projective-resolution-charge.md) counts primitive point divisors with negative $c_2$-pairing and $H^2E>0$, allowing singular and nonnormal exceptional surfaces. Its bound is $O(c/\sqrt V)=O(V^{1/4})$, not absolute. The positive-orbifold-Chern residual charge and complementary exceptional classes remain.

The remaining transport attempts have precise limitations: [disjoint smooth-or-nodal centres](../work/singular-centre-production.md) satisfy $\liminf\delta_{\rm fin}/V^{3/4}\ge101/64$; [rank-one reflexive sheaves](../work/node-polarization-production.md) cannot carry nonzero node degree through smoothing; and [nodal metric limits](../work/minimal-polarization-metric.md) can have unbounded scale-invariant curvature with finite Chern energy. None supplies an unbounded-Hodge projective family or removes the required global geometry.

The main next steps are effective complete branch marking, useful targets for the residual conductor projections, the singular cone vertex, positive canonical charge at a general minimum, and positive-orbifold-Chern Picard charge. The optional [October middle-Hodge premise](../work/conditional-top-form-hodge-bound.md) remains unadopted; no current theorem depends on it.
