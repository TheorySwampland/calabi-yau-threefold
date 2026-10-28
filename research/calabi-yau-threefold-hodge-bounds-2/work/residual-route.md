# Residual production after the canonical-normalization bound

Date: 2026-10-28. Baseline: 3000d31. This record distinguishes completed new mechanisms and obstructions from repeated sufficient criteria or applications in already bounded classes. The linked deductions are pending separate mathematical review; this synthesis does not independently audit unchanged proofs. The unrestricted Hodge-bound proposition remains unresolved.

The [main result](../output/result.md) and [preceding production record](production-route.md) supply the baseline. The principal residual inputs are existence and degree of a useful RC map, bad valuations of its normalization over the original source, growth of the actual weighted residue $\lambda$, and selection of bounded generic-surface canonical volume.

## Irregular ordinary-curve branches produce a fibration

[cubic-curve-centre-untwisting.md](cubic-curve-centre-untwisting.md) reaches noncanonical and even non-log-canonical covers. Let $L/\mathbf C(X)$ be a connected quadratic extension, with reduced branch $B$ and smooth-model irregularity $q_L$. Require disjoint smooth connected curves $C_i$ such that $B$ is smooth off their union and, after their blowup, the strict transform $B_1$ is smooth, transverse to every exceptional $E_i$, and $B_1\cap E_i\to C_i$ is finite étale of degree equal to the transverse multiplicity $m_i\ge2$.

Under this full ordinary-curve hypothesis, either row gives a fibred smooth CY flop model of $X$ and a uniform Hodge bound:

| Cover irregularity | Even transverse multiplicity | Critical-centre condition |
| --- | --- | --- |
| $q_L=1$ | Every even $m_i\le4$ | $g(C_i)\le1$ when $m_i=4$ |
| $q_L\ge2$ | Every even $m_i\le2q_L+2$ | $g(C_i)\le1$ when $m_i=2q_L+2$ |

Odd multiplicities, the number of centres, and the genera of the other centres are unbounded in the hypotheses, and the source Hodge bound is independent of $q_L$. In the cubic normal-closure setting, the inherited $q_L\le2$ gives the concrete thresholds four and six. No lower RC quotient or degree-minimality assumption is needed for the theorem.

The actual normalized blowup lets the Albanese map descend to the blown-up source. Its complete generic surface has canonical divisor equal to a disjoint union of smooth curves of genus at most one; this bounds the whole permitted pole field and produces the fibration after source flops. No individual local flop is assumed projective, and no smaller RC subfield is constructed.

The remaining branch includes $q_L=0$, higher even multiplicity, higher-genus critical centres, nonordinary collisions, and point-centred defects.

## A larger bounded dynamic sector

[dynamic-chern-escape.md](dynamic-chern-escape.md) gives two conclusions of different strength for an actual biregular automorphism $g$.

* Unequal dynamical degrees $d_1(g)\ne d_2(g)$ produce an effective negative-$c_2$ prime in every Picard rank when $c_2(X)\not\equiv0$. The inherited program reaches a primitive divisorial endpoint after at most two smooth flops. This short path is not a universal Hodge budget.
* If the characteristic polynomial on $N^1(X)_{\mathbf Q}$ has exactly one irreducible noncyclotomic factor, occurring once and nonreciprocal, with every other factor cyclotomic, then a rational nef big $c_2$-null divisor is produced. This gives the existing uniform bound $B_0$ with no Picard-rank hypothesis.

The concrete new corollary is

$$
\boxed{\rho(X)\le6,\qquad d_1(g)\ne d_2(g)
\quad\Longrightarrow\quad h^{1,1}(X)+h^{2,1}(X)\le B_0.}
$$

The previous $\rho\le4$ infinite-automorphism theorem remains stronger within its rank range because it also covers equal dynamical degrees. The new argument uses the exact orbit identity
$D_n^3=2H^3+3H^2(g^{2n*}+g^{-2n*})H$ and a strict source-versus-surface section-growth gap. Under the single-factor hypothesis, actual intersection geometry controls the fixed complement and allows the nef correction.

Multiple interacting noncyclotomic factors and reciprocal/equal-degree dynamics are not covered by the stronger conclusion. Finite automorphism groups remain a separate gap.

## A bounded elliptic cubic-cover sector

[cubic-conductor-production.md](cubic-conductor-production.md) turns the previously known elliptic-translation Hodge data into a canonical-volume bound. Let $L$ be the general-type $S_3$ closure of a non-Galois cubic RC map from $F=\mathbf C(X)$, assume $q(L)=1$, and assume $A_3$ acts nontrivially on its Albanese elliptic curve. If $L$ has a Gorenstein terminal minimal model, then

$$
\boxed{\operatorname{vol}(L)\le192,\qquad
\frac{\operatorname{vol}(L)}{[L:F]}\le96.}
$$

A Gorenstein canonical model also suffices. This yields a uniform source Hodge bound without assuming canonicality of the finite normalization of the original $X$ in $L$.

The mechanism combines the inherited $\chi(\mathcal O_L)=-3$ with terminal threefold Riemann–Roch and the Q-Miyaoka–Yau inequality. For a general terminal minimal model, with Reid basket mass
$\sigma=\sum_Q(r_Q-1/r_Q)$ including multiplicities, it proves

$$
\operatorname{vol}(L)\le192+\frac83\sigma.
$$

Bounded basket mass therefore gives another bounded source sector. The finite double normalization over smooth $X$ is automatically Gorenstein; its terminal minimal model need not be. These two models must not be conflated.

The same note shows that an elliptic connected standard canonical-pencil base forces the ample part of the Fujita decomposition to be a degree-three line bundle. The unitary summand has zero cohomology, and the complete canonical map has plane-cubic image. This further cancellation does not bound the remaining nonunitary $(1,1)$ variation without the basket hypothesis.

Its isolated-point example has fixed branch multiplicity six and threshold $1/2$, but an arbitrarily long elliptic resolution conductor. Those local Gysin classes are killed by trace to the original source. It is a local obstruction to bounding raw resolution corrections, not a global cubic counterfamily or source-Hodge obstruction.

## Surface numerics force actual field production

[relative-surface-image-descent.md](relative-surface-image-descent.md) replaces the earlier assumed image geometry by classical numerical conditions. For a rational fibration with geometric minimal generic surface $S$ of general type, write $v=K_S^2$ and $p=p_g(S)$. Either

$$
\boxed{v<3p-7\quad\text{or}\quad(p,v)=(3,2)}
$$

forces the complete canonical map to be quadratic onto a ruled surface. Its base-defined field extension produces an actual birational involution of $X$ and the inherited uniform quotient bound. In particular, the entire Noether line $v=2p-4$, $p\ge3$, is covered. The classical surface theorem is not claimed as new; the new step is its use to supply the image hypothesis in the source-field construction.

If the canonical image is a surface, its degree $d\ge5$, and $\chi(\mathcal O_S)\ge31$, then the image is ruled and $5\le d\le9$. The exact relative-field replacement therefore decreases an original degree $e\ge10$.

[relative-maximal-singularity-descent.md](relative-maximal-singularity-descent.md) obtains a genuinely bounded optimized sector: if the RC degree is minimal and at least ten, the orbit representation is projectively faithful, its connected orbit base is a curve, and the generic canonical image is two-dimensional of degree at least five, then minimality forces

$$
\chi(\mathcal O_S)\le30,\qquad v\le270.
$$

The existing generic-surface theorem now bounds the source independently of $e$. Minimum degree and projective faithfulness are explicit hypotheses. No non-klt branch-centre inequality has been shown to force these surface numerical conditions.

## Canonicality and actual deformation of a cubic map

[cubic-finite-germ-canonical.md](cubic-finite-germ-canonical.md) proves that a finite degree-three morphism between smooth connected complex threefolds has canonical normalization over its original source. In the non-Galois case,

$$
\boxed{(U,\tfrac12B)\text{ is }\tfrac12\text{-lc},\qquad
v(B)\le2A_U(v)-1.}
$$

Branch germs have multiplicity at most two, and normalized local covers are smooth or compound-$A$ germs $pq=g(u,v)$, allowing nonisolated singularities. The entire finite smooth cover, including every sheet, is required.

For a rational cubic map, every bad valuation $v(B)\ge2A_X(v)$ therefore lies outside its full finite smooth region. This is sharp localization, not new coverage of the globally finite smooth source class already bounded.

[canonical-cover-deformation.md](canonical-cover-deformation.md) gives actual local production beyond localization. Its parameter space must carry real non-Galois cubic RC maps whose normalizations over the original smooth fibres form normal connected flat double covers $z^2=b$ in a line bundle $\mathcal N$. If the parameter derivative generates $\mathcal N_0^2$ at every point of the central non-klt locus, dense-open nearby parameters have canonical normalizations and retain degree three. A total derivative rank of at least four for the relative second-jet section gives another sufficient test.

These conditions concern the actual map-incidence family. A branch section cannot be varied arbitrarily and then assumed to remain a cubic normal closure. For a genuinely realized linear branch family, the exact general-member test is $\operatorname{lct}(\mathfrak b)>1/2$ for its full base ideal. A fixed bad valuation prevents that repair. On a fixed source, flat full mixed-support strata have constant Iitaka dimension, so a big-support stratum cannot reach canonical normalization while those hypotheses persist.

## What a bad normalization permits and forbids

[noncanonical-branch-centre.md](noncanonical-branch-centre.md) provides a new exceptional-valuation descent test. For a non-Galois map with finite $\pi_1(X)$, let $I$ be closure inertia over a valuation $v$, let $H=\operatorname{Gal}(L/F)$, and put

$$
c=[I\cap N_G(H):I\cap H].
$$

If $c>A_X(v)$, an actual cyclic RC quotient of degree $c<e$ is produced. A degree-minimal map must satisfy the opposite inequality at every valuation. But $c\le e/2$, so this test cannot trigger at any exceptional valuation for non-Galois degree at most five. Self-normalizing stabilizers, in particular the cubic $S_3/C_2$ case, supply no operation.

The same note proves a decisive obstruction: a non-klt normalization over fixed $X$ cannot be made canonical by **any** finite field enlargement. The remaining noncanonical cubic normalization is Gorenstein and hence non-klt, so this obstruction applies to the whole remaining cubic normalization case. Changing the lower field, deforming the actual map, or changing the smooth birational source is a different operation and is not excluded.

[branch-pluricanonical-ideal.md](branch-pluricanonical-ideal.md) records the exact invariant defect ideal. At bounded degree, the fixed power $N=(M-1)!$ detects every noncanonical centre. Nevertheless, actual finite smooth degree-four $S_4$ germs with self-normalizing $S_3$ source stabilizer have unbounded isolated defect-ideal colength despite a uniform reduced-branch threshold. This is a local obstruction to a degree/threshold colength bound, not a global optimized CY counterfamily. Invariant intersection cohomology and higher coherent direct-image cancellations prevent identifying this auxiliary ideal size with source Hodge growth.

## Direct Hodge control from a smooth incidence cover

[incidence-cover-boundedness.md](incidence-cover-boundedness.md) bypasses the failed descent of a fibrewise hyperelliptic pairing. If a Galois incidence field of degree $m\ge2$ has a smooth projective $K$-trivial model $W$ with regular deck action, then, writing $b_k$ for total Betti number,

$$
\boxed{b_{\mathbf Q}(X)\le b_{\mathbf Q}(W)
+(m-1)\max_{p\le m,\ p\ {\rm prime}}b_{\mathbf F_p}(W).}
$$

The action preserves the volume form. Orbifold Hodge theory retains its genuine fixed-curve and fixed-point corrections, and Smith theory bounds them. Rational Hodge numbers alone are not substituted for the mod-$p$ input.

Birationally bounded smooth strict CY cover classes supply uniform mod-$p$ topology across smooth deformations and flops. Thus bounded Galois incidence degree, a smooth strict quadratic-RC common-cover model, and a smooth regular deck model give a new bounded source class even when the group generated with the hyperelliptic involution is infinite.

Two Picard-one conclusions have different hypotheses. If $\rho(X)=1$, any Galois incidence field with a smooth $K$-trivial model has finite étale normalization over $X$, so $h^{p,q}(X)\le h^{p,q}(W)$ without a degree bound or initial regular-action hypothesis. If instead the smooth strict common cover has Picard number one and a quadratic RC quotient, boundedness of that cover class uniformly bounds its finite birational automorphism group, producing an actual bounded finite correspondence closure and an RC map from $X$.

No such common-cover model is produced universally. A local symplectic order-three action obstructs an equivariant projective small resolution over the specified completed $cA_2$ germ; it is not a theorem excluding every possible smooth global regularization.

## A potential Kulikov model is produced

[dlt-boundary-production.md](dlt-boundary-production.md) starts from a normal projective degeneration with strict CY3 generic fibre, reduced Cartier central fibre $D$, full strict toroidal boundary exactly $D$, a toroidal map to the curve, and $K_{\mathcal Y/\Delta}\sim_{\mathbf Q}0$.

Under those precise hypotheses, finite base change and a projective toroidal modification produce a smooth projective reduced-SNC Kulikov model, preserving the smooth fibres. Reducedness upgrades relative Q-triviality to an actual trivial canonical line, and toroidal reduction preserves the relative logarithmic canonical line. No bound on the reduction degree is needed for the resulting nonnegative BCOV slope.

This is actual model production from a specified singular minimal model. It does not prove crepant toroidalization of arbitrary dlt models, or bound logarithmic base complexity.

The companion [dlt-period-correction.md](dlt-period-correction.md) identifies the term lost outside the Kulikov case. On a smooth semistable model with evaluation divisor $E=\sum_i a_iD_i$,

$$
12a_{\mathrm{BCOV}}
=\sum_{i<j}e(D_{ij}^{\circ})-\sum_i a_i e(D_i^{\circ}).
$$

The weighted Euler term cannot be discarded merely because $E$ is effective. The note also records further positive boundary classes under their stated birational or isolated-singularity hypotheses; it makes no sign claim for every dlt minimal model.

## Integral descent and exact pencil obstruction

| Completed note | New mechanism | Remaining condition or obstruction |
| --- | --- | --- |
| [Canonical fibre selection](canonical-fibre-volume-selection.md) | For the actual nef trace $D$ of a connected big rational pencil, with canonical base-ideal threshold $\tau$, $2\tau^2(3-\tau)D^3\le\operatorname{vol}(K_{\rm rel})\le6v$. Thus $3v<V_{\rm current}\tau^2(3-\tau)$ makes this specific integral trace a smaller selector. | Producing a pencil satisfying the inequality is unproved. A very small fibre/source volume ratio forces a very small threshold, so canonical-volume loss has a base-discrepancy cost. This is not an automatic new bounded class beyond the earlier bounded-$v$ theorem. |
| [Exact selector splitting](relative-canonical-selector-splitting.md) | One normal Du Val member makes the entire two-section graph canonical. Every relative pluricanonical direct image has the stated exact splitting; generic fibre volume is $H^3$, relative canonical volume is $4H^3$, and $\tau=1$. | Bad special members create no hidden torsion deficit in that graph. Varying such a fixed selector pencil does not provide the new low-volume trace sought above. |
| [Parity selector](parity-selector-descent.md) | On a nef model of the actual parity pole divisor, write $(f)_0=B_0+2E$. The integral big half-branch class is $A=D-E\sim B_0+E$. If $E>0$ and $A$ is movable, its volume is strictly smaller; movability is automatic in Picard rank one. | At the actual minimum, either $E=0$ and $A=D$, or a nonzero fractional fixed part remains on the odd zero support. If both original polar divisors lie in one atomic system of volume $V$, the parity divisor has volume exactly $V$ or $8V$, not a forced decrease. |
| [Atomic nef parity subcase](parity-selector-descent.md) | If $D$ is section-atomic, $E>0$, and $A$ is nef, then $A^3\le6$, $\operatorname{vol}(D)\le48$, and $\mu_{\rm mov}(X)\le6$. | Minimum volume is not assumed in this subcase. At an actual minimum the same strict descent instead excludes $E>0$ with movable $A$; the reduced-zero tie remains. |
| [Common contact geometry](common-contact-geometry.md) | An actual pencil with one smooth connected base curve, contact orders $m,m+k$, connected generic member, and the stated smooth/disjoint leading-normal-divisor conditions cannot have a rational centre. An elliptic centre produces a fibred smooth flop model. | For genus at least two, the exact ratio is $v(K_Y)=((k+1)/(m+k))^2\operatorname{vol}(P)$, with no uniform bound. Multiple or singular centres, repeated tangent cones, and common leading zeros are outside the theorem; no formal configuration is asserted to be realized. |

## Obstruction to non-isotrivial endpoint production

[nonisotrivial-endpoint-production.md](nonisotrivial-endpoint-production.md) extends the earlier isotrivial restrictions.

* Any actual flat projective smoothing of the full projective cone over $(X,L)$ becomes a smooth Fano fourfold family and extends the infinity section to a smooth anticanonical deformation of $(X,L)$, without a grading or separate Q-Gorenstein assumption. Hence $\pi_1(X)=1$, and $L=M^q$ forces $q\le5$. The explicit $L^3\le625$ conclusion requires $\rho(X)=1$; higher rank has only the stated qualitative smooth-Fano bound. A singular canonical general fibre does not imply simple connectivity.
* A rational-singularity model birational to a projective bundle over $X$ retains $h^3(\mathcal O)=1$ through Du Bois smoothing, excluding a smooth Fano or weak-Fano outcome even in non-isotrivial families. This observation is credited to the stable-selector collaboration.
* Actual primitive type-II transitions with smooth del Pezzo exceptional surfaces preserve maximal pro-odd fundamental group through arbitrary zigzags, also allowing small isolated-cDV transitions, flops, and smooth deformations. They cannot connect a source with an odd finite quotient to a simply connected endpoint. This does not exclude all fibred endpoints or unrestricted divisorial transitions.

No universal inverse transition, projective cone smoothing, or bounded primitive endpoint is produced.

## Remaining selector subcase

The weighted-residue lead reports no new escape in this batch and creates no additional theorem note. In the free selector case with no Francia contribution or residual adjoint base, one still has $w=a_L=\gamma_L=t=0$ and $\lambda=\delta$. The available curve-cover refinements do not force their required large-section range when this quantity grows with volume. A high-multiplicity pencil calculation without global jet, nefness, and minimum-class control is not promoted to a production result.

The stable-selector lead also creates no new note. Its weighted coherent-system calculation is an application of inherited selector stability and determinant bounds, and supplies no $\lambda$ bound, lower-degree map, or smaller movable class. The projective-bundle cohomology obstruction is credited in the endpoint note; the relative canonical splitting is recorded only by its owning route.

The next research priorities are the still-uncovered $q_L=0$ closure, nonordinary or point-centred defects, large even multiplicities or higher-genus critical centres, and the free/no-Francia source with $\lambda=\delta$. Extending already bounded irregular or dynamic sectors should not displace the central finite-automorphism and Picard-one selection problem. This is a prioritization based on the current gap, not a new restriction on possible routes.

The universal task still requires an actual operation at the surviving bad centre or a uniform estimate for the surviving source quantities. No completed statement currently forces one of the bounded alternatives for every source.
