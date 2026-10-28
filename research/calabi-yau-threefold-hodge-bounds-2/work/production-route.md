# Production beyond the support reduction

Date: 2026-10-28. Baseline: d8741b3. This continuation records completed new mechanisms, enlarged bounded source sectors, and obstructions to proposed constructions. The linked deductions are **pending separate mathematical review**; this record checks their stated scope and provenance without independently auditing their proofs. The unrestricted Hodge-bound proposition remains unresolved.

The earlier support identities and sufficient volume criteria remain in [the main result](../output/result.md) and [the preceding route synthesis](team-route.md). Re-expressing their unknown input is not counted here as producing it.

## Canonical normalization produces a finite source model

[cubic-residual-bound.md](cubic-residual-bound.md) proves a new bounded general-type sector. Let $K\subset F=\mathbf C(X)$ have a rationally connected model and degree $e\le M$, let $L/K$ be its normal closure, and suppose

$$
Z=\operatorname{Norm}_L(X)\longrightarrow X
$$

is canonical. This is the finite normalization of the **original smooth source**, not the canonical model of the closure. Then $X$ is birationally and Hodge bounded in terms of $M$, and $\operatorname{vol}(L)\le W(M)$. In the general-type branch, the geometric genera of the closure and its intermediate fields are also bounded.

The new mechanism is the construction of an underlying canonical $K$-trivial source model on which the chosen map becomes finite. If $H=\operatorname{Gal}(L/F)$ and $\Delta$ is the branch boundary of $Z\to X$, canonicality identifies the smooth closure's canonical ring with the ring on $Z$. With the invariant pullback of the source form, divisible-degree invariants give

$$
H^0(Z,mK_Z)^H=H^0(X,m\Delta),
\qquad
Y_{\mathrm{can}}/H=\operatorname{Proj}R(X,\Delta)=T.
$$

The supplied pair MMP and abundance make $X\dashrightarrow T$ nonextracting; therefore $K_T=0$ is Cartier and $T$ is canonical. The map $T\to Y_{\mathrm{can}}/G$ is finite of degree $e$ to an RC target. Its effective norm pair has uniform singularity and coefficient bounds, so the existing target boundedness and section-ring transfer apply. The same bounded support bounds the closure volume itself.

For a non-Galois cubic map, $H=C_2$, the finite normalization is a Gorenstein double cover, and the condition is exactly

$$
\boxed{(X,\tfrac12B)\text{ is klt}}
$$

for its reduced branch divisor $B$. This includes singular branch support with $\operatorname{lct}(X,B)>1/2$. It bounds the previously uncontrolled sign multiplicity in the general-type cubic branch. The noncanonical normalization, equivalently the non-klt half-branch pair in degree three, remains a genuine unresolved case; the theorem does not assert that every cubic map avoids it.

The same note produces an actual morphism $X\to\mathbf P^1$ from a canonical double cover of $X$ with positive irregularity, without a lower RC-map assumption. In the remaining cubic case $q(L)=1$ where $A_3$ acts nontrivially on the Albanese elliptic curve, it obtains $p_g(L)=3$ and resolvent $p_g=1$ without canonicality. The latter controls a sign multiplicity, not the source Hodge sum or canonical volume.

## A larger bounded selector sector

[low-chern-extraction-selection.md](low-chern-extraction-selection.md) gives a new source-volume estimate in the actual remaining nonfibred minimum-selector class. Let $H$ be the integral nef-big minimum positive integral movable-volume selector, and put

$$
V=H^3\ge730,\qquad c=c_2(X)H,\qquad
\delta=\frac{2V-c}{4},\qquad
w=q_4(R)=\dim\frac{R_4}{R_1R_3+R_2R_2},
\qquad \Delta=\delta-2w.
$$

The full weighted Francia divisor, including its intrinsic multiplicities, gives

$$
\boxed{
3V-\frac{4w^2}{V}\le164\Delta+1624,\qquad
\Delta\ge3,\qquad
11V\le656\Delta+6536.
}
$$

The further numerical consequence is $41c+327w\le79V+1629$. On the actual canonical surface resolution, let $Z_L$ and $N$ be the fixed and moving parts of the weighted adjoint system, and let $m_i$ be its successive point-base multiplicities. With

$$
a_L=K_\Sigma Z_L,\qquad
\gamma_L=\frac{NZ_L+\sum_i m_i(m_i-1)}2,\qquad
\lambda=\Delta-a_L-\gamma_L,
$$

where $a_L,\gamma_L$ are nonnegative integers, the same source minimum yields

$$
\boxed{\lambda\ge-10,\qquad V\le160\max\{\lambda,0\}+1624.}
$$

This enlarges the prior bounded-$\delta$ alternative: an upper bound on $\Delta$ suffices even when $\delta,w$ grow, and an upper bound on $\lambda$ suffices even when $\Delta$ grows. These statements concern the currently unbounded low-Chern sector, not another application within the already bounded high-Chern range.

The mechanism transfers a pencil on the actual weighted adjoint moving curve back through the original source minimum. It assigns no minimum property to the surface adjoint. It requires neither freeness of $|H|$, a coordinate-lci hypothesis, a chosen rank-six relation, a projection-degree bound, nor a canonical projected target.

An unbounded sequence must therefore retain

$$
\Delta\ge\frac{11V-6536}{656},
\qquad
\lambda\ge\frac{V-1624}{160}\quad(V>1624).
$$

The theorem does not replace the conditional spinor estimate $e\le12+\delta$ by $12+\Delta$ or $12+\lambda$, and supplies no automatic control of the mixed extraction divisor.

## The rank-four dynamic sector is bounded

[cubic-field-geometric-escape.md](cubic-field-geometric-escape.md) closes the cyclic sector left by [rank-four-dynamic-cubic.md](rank-four-dynamic-cubic.md). The new conclusion is

$$
\boxed{\rho(X)\le4,\quad |\operatorname{Aut}(X)|=\infty
\quad\Longrightarrow\quad h^{1,1}(X)+h^{2,1}(X)\le B_0,}
$$

where $B_0$ is the existing bound for the fibred and classified birational $c_2$-contraction sector. The rank-at-most-three case and quadratic spectral case are inherited; the irreducible cubic-field case at rank four is the new coverage.

The missing effective divisor is actually produced. For the residual norm cubic, orbit sums $D_n=g^{n*}H+g^{-n*}H$ have source section growth faster than their restrictions to a fixed ample surface. This forces an effective divisor of negative $c_2$-degree. The actual surface Hodge-index form places a negative-$c_2$ prime on the fixed rational line; a direct positive correction of $H$ by that prime then gives a rational nef big $c_2$-null divisor, contracting the prime to a point.

This is a source-geometric escape, not rational approximation inside an irrational eigenplane. The previous norm-form derivation remains an input, but its description of the cyclic rank-four case as an unresolved sector is superseded. Finite automorphism groups and higher-Picard-rank dynamic sectors remain outside this conclusion.

## Actual replacement of the lower field

[canonical-orbit-field-descent.md](canonical-orbit-field-descent.md) and its [detailed proof](canonical-orbit-moduli-descent.md) construct a different embedded source subfield. Start with $K\subset F=\mathbf C(X)$ of degree $e$ and rationally connected target, and assume the normal closure's canonical-orbit representation is projectively faithful. For its connected Stein base $T$, put

$$
C=\mathbf C(T),\qquad A=C^G,\qquad B=C^H.
$$

The strengthened identities are $L=KC$ and $F=KB$, with linear disjointness over $A$. If the generic fibre of $K/A$ has a map defined over $A$ of degree $d$ onto a geometrically uniruled image with field $K_0$, then

$$
\boxed{R=K_0B\subset F,\qquad [F:R]=d.}
$$

The target is uniruled, and is rationally connected when $\pi_1(X)$ is finite; the infinite-fundamental-group class was already bounded. Thus $d<e$ is an actual degree decrease, rather than a change of model of the same subfield. Equal degree supplies no general canonical-volume decrease.

There is a new bounded source sector that needs no initial map to a rationally connected threefold: a rational fibration over a curve whose smooth geometric generic surface is of general type and whose complete canonical, or base-defined pluricanonical, map has degree two onto a geometrically uniruled surface. The quadratic field extension produces a genuine birational involution of $X$, and the inherited uniruled-quotient theorem gives the Hodge bound. A map available only after extending the generic base field does not meet this hypothesis.

For a generically finite complete canonical surface map, the classical degree bound $d\le36$ makes the replacement decrease any original $e>36$. The uniruled-image hypothesis still has to hold, and degree at most thirty-six alone gives no Hodge bound. Hyperelliptic generic curves and the canonical curve-pencil degree $2g-2$ were already covered in the preceding batch and are credited there.

The remaining geometric input is a suitable relative image. Big horizontal fixed support does not force that image to be uniruled, quadratic, or of degree less than $e$.

The cubic case has a second actual construction in [optimized-cover-selection.md](optimized-cover-selection.md). Suppose the generic canonical $j$-surface of a non-Galois cubic RC map admits a non-Galois degree-three projection to $\mathbf P^2$ over $\mathbf C(j)$. The field swap supplies a rational cubic target. The strict source's canonical representation excludes a shared quadratic resolvent, so the common closure has group $S_3\times S_3$. Its third quadratic cover $M/F$ has $p_g(M)\ge2$ and branch support $B_\Delta=B_1\mathbin\triangle B_2$.

The two canonical ratios $t_1,t_2$ produce on the original smooth source

$$
\boxed{
D=((t_1t_2)^2)_\infty,\qquad
0<D\le B_\Delta,\qquad
D\text{ integral, reduced, and movable},\qquad
\kappa(X,D)\ge1.
}
$$

Thus this field operation actually selects an integral source divisor after cancelling common divisorial ramification. Nonbig $D$ gives a fibred smooth flop model, while a uniform bound for its big volume gives the inherited movable-volume bound; bounded parity-support volume suffices as well. Producing the relative projection or controlling this actual residual volume remains open. The third quadratic cover need not be a cubic normal closure, so its improved auxiliary volume is not automatically a contradiction to a degree-three optimum.

## A bounded model from the generic surface

[generic-fibre-support-production.md](generic-fibre-support-production.md) gives a quantitative model construction from an actual rational pencil, with arbitrary base scheme and extraction support. On its smooth graph $g:W\to\mathbf P^1$, suppose the proper smooth generic surface is of general type with intrinsic canonical volume $v$. For $L=K_{W/\mathbf P^1}$ it proves

$$
\boxed{
|5L|\text{ is birational},\qquad
0<\operatorname{vol}_W(L)\le6v,\qquad
\deg Z\le750v,\qquad N\le105v+30,
}
$$

where $Z\subset\mathbf P^N$ is the image. Exact pluricanonical global generation, the equality $h^0(W,nK_W)=1$, and the complete fifth canonical system on the generic surface control the image. The canonical-form subsystem also recovers the curve parameter.

Thus an upper bound for the generic surface's canonical volume gives birational and Hodge boundedness of the source, without a separate map-degree or extraction hypothesis. The conclusion is stronger than Hodge boundedness. The missing production step is to choose a pencil with uniformly bounded intrinsic fibre volume, or obtain a smaller class when every available pencil has large volume. The theorem does not push down a divisor and assume its section ring stays unchanged.

## Additional mechanism and exact limit

| Completed note | New mechanism | What it does not produce |
| --- | --- | --- |
| [Local favorable-map locus](favorable-map-locus.md), [relation deformation](selector-relation-deformation.md) | A faithful regular finite action with rationally connected quotient extends over the smooth equivariant Kuranishi fixed germ, producing actual Galois presentations there. Its tangent codimension and the volume-character obstruction are explicit. Actual selector multiplication gives separate first-order and higher-order relation-lifting tests. | The initial favorable action or transverse relation is an input. No arbitrary deformation component is shown to meet this locus, and no new global Hodge-bounded sector follows merely from propagation. Spherical self-rigidity does not imply relation lifting. |
| [Optimized cover selection](optimized-cover-selection.md) | The degree/normalized-volume lexicographic minimum is attained. A relative degree-$q$ projection in the cubic canonical pencil produces a rational target of degree $q$ from $X$; a cyclic cubic replacement has closure volume zero. In the non-Galois cubic swap, the strict source's canonical representation excludes a shared quadratic resolvent and forces an $S_3\times S_3$ common closure. | Attainment supplies no upper bound. The third quadratic cover cancels common divisorial ramification, but its residual support still needs control. That auxiliary cover need not itself be a cubic normal closure, so decreasing its volume is not automatically a contradiction to the optimized cubic minimum. |
| [Normal-closure local constraint](normal-closure-local-constraint.md) | For a finite degree-$e$ map between smooth varieties, the normal closure's reduced branch support on the source has log canonical threshold at least $1/e^2$, with a stated $1/e^2$-lc full-pullback pair. | This applies on the finite smooth locus of a rational map. It gives no global threshold bound across the omitted source locus, and is not an assertion that the full normalization is canonical. |
| [Finite smooth branch control](normal-closure-branch-production.md) | For every globally finite degree-$e\le M$ map from a smooth strict CY3 to a smooth projective RC threefold, normalized closure volume and source branch volume are bounded in terms of $M$. No canonical-normalization hypothesis is needed. | This controls auxiliary covers of an already bounded source class; it is not new universal source coverage. The earlier unbounded-volume counterfamily uses rational maps and does not contradict the theorem. A finite smooth model is not produced for every selected field. |
| [Normalizer-inertia descent](normal-closure-branch-production.md) | For finite $\pi_1(X)$ and non-Galois $F/K$, an actual source-prime inertia group $I$ with $I\cap N_G(H)>I\cap H$ gives a cyclic source quotient of degree $|(I\cap N_G(H))/(I\cap H)|<e$ and an RC intermediate field. | This is actual degree reduction when the pattern occurs. A degree-minimal RC field excludes that pattern, but self-normalizing stabilizers, including the primitive nonregular case, survive. No useful inertia pattern is forced universally. |
| [Kulikov boundary charge](kulikov-boundary-charge.md) | Smooth projective semistable Kulikov CY3 germs, and germs admitting such models after finite base change, have nonnegative BCOV slope. The exact formula is a sum of nonnegative double-stratum Euler characteristics. They need no negative boundary allowance in the compact-completion estimate; the Kulikov condition has a finite intersection test on a smooth semistable model. | A smooth Kulikov model and uniformly bounded logarithmic base complexity are not produced. A relative MMP may introduce terminal singularities; numerical minimality on a smooth SNC model does not establish existence of such a model. |
| [Full cycle trace](covering-correspondence-descent.md) | For generically finite $W\to X$ and $W\to S$ of degrees $a,d$, the full cycle map $X\dashrightarrow\operatorname{Sym}^a S$ is generically finite onto its image, with degree dividing $d$. For prime $d$ and rationally connected $S$, it is either birational onto its image or gives an RC map of degree $d$. | This sharpens the previous trace warning: full cycle coordinates automatically retain transcendence degree. A small chosen trace collection may not, and rational connectedness of the full trace image still fails in the birational branch. |
| [Cubic invariant Hodge control](invariant-hodge-control.md) | The connected canonical-pencil base has exactly $(g,d)=(0,1),(0,2),(1,3)$. The transcendental source $H^3$ is a Hodge quotient of a parabolic cohomology group whose explicit monodromy conductor cancels generic divisor classes and constant transcendental summands. | This is finer than the earlier raw transfer condition, but neither the conductor, the source divisor-supported contribution $a(X)$, nor the Picard number is uniformly bounded. The finite list of base curves does not bound the variation or the genera of curves in the pencil's base locus. |

The Kulikov result enlarges the allowed compact-completion boundary class beyond the isolated-rational-singularity case. It does not establish the uniform compact completions needed for a universal Hodge bound.

## Obstruction to a proposed construction

| Completed note | Exact obstruction | Retained scope |
| --- | --- | --- |
| [Selector pencil support](selector-pencil-support.md) | For section-atomic nef-big $H$, every pencil has trace $H$ and general-type resolved generic surface. Its complete base curves form an entire smooth connected Hilbert component isomorphic to $\operatorname{Gr}(2,H^0(H))$, including nonreduced limits. | Embedded deformation in the fixed source stays within this pencil family and cannot lower its trace volume. This does not exclude changing the source, using higher-degree systems, or constructing a different field. |
| [Primitive endpoint selection](primitive-endpoint-selection.md) | An actual polarized isotrivial projective $\mathbf Q$-Gorenstein family with normal total space and normal klt $K$-trivial central fibre is the product. The universal principal Rees degeneration instead has a dualizing-trivial cone with ordinary discrepancy $-2$; its explicit relative log MMP returns the product. | The separatedness input is classical. The obstruction applies to the stated isotrivial family, not arbitrary non-isotrivial degeneration. The smooth-del-Pezzo type-II path bound uses the inherited local gain table and supplies no inverse step. |
| [Finite-incidence counterexample](covering-correspondence-descent.md) | A strict CY3 has one irreducible covering family of smooth embedded genus-three hyperelliptic curves with incidence degree two and Galois incidence cover, yet every rational quotient identifying their hyperelliptic pairs is constant. The full trace realizes the birational-image alternative. | The group generated by incidence and fibre involutions is infinite. Finite incidence and uniqueness of the fibrewise involution do not supply descent. This does not exclude a different favorable map on the same source or bound Hodge numbers for every source admitting such a family. |
| [General theorem bridge](global-theorem-bridge.md) | On a finite-fundamental-group strict CY3 there is no proper nonzero tangent subsheaf with numerically trivial determinant. A generalized log Calabi–Yau presentation directly on a smooth $K$-trivial fibration has no horizontal effective boundary component for a Stein-degree theorem to control. | This excludes the proposed direct uses of those structure theorems. The infinite-fundamental-group complementary sector was already bounded; no new universal foliation or subvariety is produced. |

## Remaining production task

At bounded covering degree, the canonical-normalization theorem leaves the genuinely noncanonical closure normalization; the cubic branch leaves a non-klt half-branch pair whose bad valuations have centres of codimension at least two on smooth $X$. A promising unproved direction is to seek an actual degree-reducing operation at such a singularity for an optimized or minimum-degree map; no Noether–Fano theorem is being asserted. The new selector bound leaves a residual adjoint-curve quantity growing linearly with source volume. The field-replacement theorem leaves the existence and geometry of a usable relative canonical image. The rational-pencil theorem leaves the selection of bounded intrinsic generic-surface volume. Local map propagation, controlled boundary charge, and degree/volume minimization each need an initial global construction.

The mixed-sheet and fixed-rank-selector leads report no new bounded sector in this batch. Generic sheet data do not control the common contact contribution in the actual divisor correspondence; reducing the evaluation-sheaf rank reproduces maps whose degree still equals the original volume. No additional conditional theorem is counted from those failed routes.

The universal task remains to force one of the new or prior bounded alternatives for every source, including nonfibred Picard number one. None of the completed results in this record presently does so.
