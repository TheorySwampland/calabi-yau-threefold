# Calabi–Yau threefold Hodge bound

The task instruction is [ENTRY.md](ENTRY.md), which must be read in full when resuming. The fixed mathematical target is [Physics Atlas #2](input/02-calabi-yau-threefold-hodge-bounds.md).

Current update, 2026-10-23: the unrestricted proposition remains unresolved and the goal is active. The all-rank-at-most-six standard theta endpoint is now uniformly Hodge bounded by two actual section regenerations. Integral Stein descent removes arbitrary null non-lci curves from the numerical projection budget, and normal $\mathbf Q$-factorial targets are closed without a klt assumption. Full-cone HN vanishing now applies without a finite-base hypothesis; curvilinear finite bases have no tangent weight at most minus five under the stated Chern ceiling. Actual small smoothings give a new way to remove null primes, while an even degree-eight scroll reduces to a strict cover with carried Chern pairing at most thirty-six. The remaining rank-eight endpoint, nonnormal or non-$\mathbf Q$-factorial non-klt target, low-weight obstruction, and residual transition cases are explicit below. No absolute Hodge bound or unbounded sequence is claimed. New deductions await separate review. The AI forum is closed and there is no partner unit.

* [Current result](output/result.md): strongest supported conclusions and remaining obstruction.
* [Continuation record](work/continuation.md): research direction, status, and next action.
* [Theta rank-six closure](work/endpoint-theta-rank-six-closure.md): Two actual section regenerations and integral Stein descent give $k\le44$, contradicting $k\ge b+2\ge244$. The entire all-rank-at-most-six standard theta endpoint is uniformly Hodge bounded; the rank-eight case remains.
* [Null Serre descent](work/null-serre-curve-numerical-descent.md): For an actual rank-six relation with positive-degree generically lci base, arbitrary null non-lci components preserve the integral Stein genus and the inequalities $t_E\ge3h^2(E)$ and $t_F\ge3h^2(F)$. With $\gamma=0$, the moving cube is at most $48-4s$.
* [Null-curve nonplane charge](work/null-curve-nonplane-charge-bound.md): Finite birational descent subtracts twice the conductor length from residual contact. The cDV multiplicity bound gives nonplane charge at most $182294$ and reduced exceptional-image degree at most $209942$, allowing arbitrary null base structure.
* [Theta entry scheme](work/endpoint-theta-entry-plane-scheme.md): The positive entry-base cycle has degree at most two. The degree-two case has planar entry span; finite residual lengths are at most one for a conic, four for a line, and twenty in the stated three-space line case.
* [Planar hull point charge](work/endpoint-theta-planar-hull-point-charge.md): At a smooth threefold point, an entry ideal with a linear element bounds the fixed reflexive hull first-extension length by the intrinsic finite torsion length. In the planar endpoint scope the resulting charge is at most four; singular null points are retained.
* [Finite entry volume](work/endpoint-finite-entry-base-volume-bound.md): A finite entire entry base on the cDV model has length at most $81$ and total Samuel multiplicity at most $972$. Integral-closure preservation and graph specialization give $H^3\le3984$ in this endpoint branch.
* [Q-factorial target](work/minimum-selector-q-factorial-target-bound.md): Grothendieck–Lefschetz and rigidity force every contained plane of a normal coordinate target to be non-$\mathbf Q$-Cartier. A normal $\mathbf Q$-factorial target is plane-free and uniformly Hodge bounded, including non-klt targets under the source hypotheses.
* [Normal quadric target](work/general-quadric-canonical-reduction.md): Every normal $(2,2)$ threefold inside a smooth four-dimensional quadric is canonical. A normal non-klt $(2,3)$ target has a positive-dimensional non-klt locus. The proof uses del Pezzo surface classification and the stated Ishii theorem; it does not treat $A\ge4$.
* [Normalization conductor](work/minimum-selector-normalization-conductor-budget.md): The weighted conductor of a $(2,A)$ target has degree at most $2(A-1)^2\le1058$. Normalized plane sums remain rigid; a conductor supported on those planes gives a direct bound. General shifted-module finite generation remains open.
* [Gorenstein Rees discrepancy](work/gorenstein-rees-discrepancy-bound.md): The parameter extension and dualizing trace prove $A_R(F)\le c\,v_F(I)$ on a canonical Gorenstein local ring of centre codimension $c$. Together with null descent this leaves complete branch degree at most $757956+eJ_{\rm pp}$.
* [Quintic relation count](work/quintic-relation-count-from-residual-position.md): Under the exact cubic quotient and stated residual linear-general-position hypotheses, the minimal quintic equation count is $\beta(\delta_2-1)$, where $\beta$ is base length and $\delta_2$ the quadratic generator count.
* [Sextic tangent generation](work/square-zero-base-sextic-tangent-generation.md): A square-zero residual base ideal, or total local annihilator-square intersection dimension at most one, makes every sextic-only weight-minus-five tangent a linear multiple of a weight-minus-six tangent in the full domain section ring. The Chern ceiling therefore kills all weights at most minus five for every curvilinear base in the stated scope.
* [Length-five local obstruction](work/cdv-length-five-annihilator-intersection.md): An isolated cDV germ with base quotient of length five has a general parameter reduction of length fifteen and annihilator-square intersection dimension two. All noncurvilinear length-three quotients satisfy the bound one. This is a local proof-strategy obstruction, not a global Calabi–Yau example. The [exact supporting script](work/cdv-length-five-parameter.m2) is retained.
* [Quartic constant obstruction](work/quartic-cone-constant-obstruction.md): A weight-minus-four primary zero integrates, but a nonzero quartic constant would force $\Phi_4\mid P_R$, hence $c=4V+24$, contradicting the minimum Chern ceiling. The primary zero locus lies in the constant-map kernel. For $\beta=\delta_2=1$ with the stated residual position, that kernel is zero.
* [Orbifold extension Chern class](work/cdv-cotangent-extension-orbifold-chern.md): For an ordinary-cotangent extension on the cDV model, its reflexive hull satisfies $\widehat c_2(E^{**})A\le c_2(X)H$. The difference is an explicit nonnegative orbifold length; the argument retains the ordinary-to-reflexive defect.
* [Full-cone HN vanishing](work/cdv-full-cone-negative-tangent-vanishing.md): If every prime Weil divisor has degree at least $\delta$, then $c<m\delta-\delta^2/V$ forces $\operatorname{Ext}^1(\Omega_Y^1,\mathcal O_Y(-mA))=0$. For the actual minimum with $V\ge137$ and $c\le2V+24$, all full cone weights $m\ge7$ vanish without a finite-base assumption.
* [Special-point cotangent duality](work/semismall-special-point-cotangent-duality.md): Local duality identifies the point part of $\mathcal T_Y^1$ with two resolution defect terms and gives their exact length sum. The curve term in $R^1f_*T_X$ maps to zero, while its point quotient injects into the local deformation sheaf.
* [Conormal torsion degree](work/conormal-torsion-degree-bound.md): For every complete very ample embedding, without projective normality, depth at least one of $I/I^2$ forces $h^0(H)\le44$ and $H^3\le264$. Unconditionally its cubic vertex torsion has dimension at least $\binom{r+2}{3}-r(V+2r)$ and equals the cubic secant-variety ideal.
* [Jacobi differential syzygy](work/reflexive-differential-jacobi-syzygy.md): The actual primary obstruction annihilates the degree-three reflexive-differential action. A nonzero resulting linear syzygy among exactly $v_1$ independent quadrics forces a nonzero primary zero. Nonvanishing of that action and higher integration are not established.
* [Small-transition null-prime decrease](work/small-transition-null-prime-decrease.md): An actual small smoothing satisfies $e_{\rm new}\le e-\operatorname{rank}(E_j\cdot C_i)$. A primitive small contraction meeting a null prime gives a nondecreasing-Hodge step when its stated smoothing criterion holds; the nonsmoothable single-node case is excluded.
* [Nonprimitive conic Hodge cost](work/nonprimitive-conic-smoothing-hodge-cost.md): For an actual joint normal rational conic contraction and smoothing, $\Delta(h^{1,1}+h^{2,1})\ge2\kappa-4\ge-4$. The carried minimum above forty-eight persists; the existence of that smoothing is a separate hypothesis.
* [Nonprimitive prime specialization](work/nonprimitive-null-prime-specialization.md): When the remaining null primes avoid the singular locus of the joint target, Cartier specialization bounds their new count by the remaining old count. At most five eligible steps then cost at most twenty in Hodge sum.
* [Ruled restriction index](work/residual-ruled-restriction-index.md): The integral restriction lattice on a normal degree-seven or degree-eight residual scroll retains an independent unbounded ruling index. The parity restriction in degree eight does not bound the image degree or selector volume.
* [Even-scroll cover](work/even-scroll-cover-reduction.md): An actual Picard square root of a normal primitive degree-eight null divisor gives a smooth strict Calabi–Yau double cover with carried Chern pairing in $[0,36]$. The original divisor is the sole null prime and the cover has a small ample-model morphism. Its carried polarization need not be minimal, and its Hodge bound remains open.
* [Norm negative mass](work/norm-negative-mass-branch-bound.md): bounded negative canonical norm degree bounds the entire branch support and both source Hodge numbers, including effective-boundary uniruled or nonnormal targets.
* [Exceptional discrepancy budget](work/minimum-selector-exceptional-discrepancy-budget.md): Rees discrepancy is at most centre codimension times base order; only point-centred plane mass remains outside an explicit canonical charge of 273463.
* [Fixed-target rigid boundary](work/fixed-target-cox-rigid-boundary-bound.md): finite Cox generation makes every sufficiently large rigid plane coefficient a fixed factor after a bounded class shift.
* [Uniform Mori chamber bound](work/uniform-mori-chamber-rigid-boundary-bound.md): the Choi–Li–Zhou family theorem makes the fixed-part maps uniform and closes every normal canonical rank-six target under the stated source hypotheses.
* [Unramified normal closure](work/minimum-selector-unramified-normal-closure.md): a normal closure unramified over the source removes the conjugate-divisor error; Galois maps, including degree two, are already covered.
* [General-pencil curve cutoff](work/general-pencil-curve-evaluation-cutoff.md): order at most two along every curve and a determinantal generator bound force $\gamma=0$ on the relevant general rank-six component, including non-lci and null curves.
* [Finite-base Koszul cancellation](work/finite-base-cone-high-weight-koszul-cancellation.md): relation degree at most six and first-syzygy degree at most nine sharpen the full cone cutoff and reduce weight-one integration to a compatible order-nine jet.
* [Highest-weight cyclotomic restriction](work/highest-cone-weight-cyclotomic-restriction.md): a weight-minus-six tangent forces $c_2H=10H^3+12$, while a quintic constant tangent forces the quintic numerical row; the minimum Chern ceiling excludes both.
* [Euler contraction and cone duality](work/euler-contraction-cone-obstruction-duality.md): for the lci Calabi–Yau model, full negative cone tangents and obstructions are dual to cohomology of ordinary differentials.
* [Singular-curve cotangent defect](work/lci-cotangent-defect-and-cone-obstruction.md): local duality identifies the ordinary-to-reflexive quotient and gives explicit quadratic and discriminant criteria retaining the unknown reflexive cohomology.
* [Cusp tangent lifting barrier](work/finite-base-cusp-tangent-lifting-barrier.md): local cubic cusp data do not force a global negative cone tangent because lower relations and their syzygies intervene.
* [Annihilator top tangent](work/indecomposable-annihilator-top-tangent-vanishing.md): an indecomposable quadratic annihilator can kill the top Artinian tangent; it is not a nonvanishing mechanism.
* [Socle-five syzygy barrier](work/socle-five-high-syzygy-barrier.md): exact geometric residue and annihilator calculations retain the missing global tangent-generation step.
* [Curvilinear parameter thickening](work/curvilinear-base-parameter-square-zero.md): a general parameter reduction at a curvilinear smooth or multiplicity-two base point has square-zero residual ideal and length at most twice the base length.
* [Sextic count and single-base tangent](work/sextic-relation-count-and-single-base-tangent.md): residual general position gives exactly $\beta(\beta+1)/2$ sextic equations; for base length one, the full normal-domain syzygies and Chern ceiling kill every tangent of weight at most minus five.
* [Linear sextic Artin barrier](work/sextic-linear-tangent-artin-barrier.md): a socle-five Artin algebra with two primitive cubics has a sextic-only weight-minus-five tangent but no weight-minus-six tangent, so the single-base generation step cannot be extended using those Artin conditions alone.
* [Quadratic-zero Euler criterion](work/quadratic-zero-euler-rank-closure.md): an actual Fano extension follows when the primary common radical has codimension $r$ with $r+g_3\le2$ and $v_1>r+g_3$, without requiring degree-two generation.
* [Primitive cube under flops](work/primitive-type-iii-cube-flop-invariance.md): the same rational divisor has unchanged cube between primitive exposures over the fixed ample model.
* [Rational null-prime persistence](work/rational-null-prime-deformation-persistence.md): the stated primitive rational contraction persists with unchanged degree under small smooth deformation.
* [Residual ruled numerical obstruction](work/residual-ruled-divisor-numerical-obstruction.md): subtraction yields no moving system, addition yields no new sections, and the retained numerical constraints alone allow unbounded abstract volume.
* [Theta residual birationality](work/endpoint-theta-residual-birationality.md): every gonality pencil has birational residual moving system and residual fixed degree plus section excess at most three.
* [Global theta Pfaffian completion](work/endpoint-theta-global-pfaffian-completion.md): coupled theta families give one Grassmann matrix with positive base cycle of degree at most three and a fixed hull whose remaining charge lies on the original non-lci, embedded or isolated base.
* [Bounded branch support](work/minimum-selector-nonuniruled-branch-support.md): every rank-six minimum target has at most 27648 planes; nonuniruledness confines the cover's branch locus to surfaces of total degree at most 118817.
* [Tame-cover compactification](work/bounded-tame-cover-compactification.md): bounded pairs and bounded covering degree give a smooth projective compactification with uniformly bounded Betti numbers, using finitely many toroidal types and constructible cohomology.
* [Birational Hodge injection](work/birational-calabi-yau-low-degree-hodge-injection.md): the cohomology of a smooth projective variety with trivial canonical bundle splits into that of every smooth projective birational model in degrees at most three.
* [Middle-Hodge projection bound](work/nonuniruled-projection-middle-hodge-bound.md): for a period-general source, bounded-degree nonuniruled targets bound $h^{2,1}$ without any branch-support hypothesis; the canonical index divides the map degree.
* [Mixed vertical-curve elimination](work/mixed-envelope-vertical-curve-elimination.md): Stein factorization and Mumford pullback leave at most forty-four geometric planes outside the source-null negative lattice.
* [Conjugate plane reduction](work/minimum-selector-conjugate-plane-reduction.md): Galois comparison bounds mixed-plane coefficients when every exceptional image spans at most a three-space; the remaining error lies over spanning four- or five-space images.
* [Birational finite-base freeness](work/birational-finite-base-quadratic-freeness.md): the entire parameter reduction at the complete base is separated by quadrics, $|2H|$ is free, the ring is generated in degrees at most three, and $|6H|$ is projectively normal.
* [Reflexive minimum transport](work/reflexive-floor-polarization-transport.md): degree-one specialization and integral moving parts give $\mu_X\le\max\{48,\mu_Z\}$, preserving a carried minimum greater than forty-eight.
* [Compound Du Val ample model](work/minimum-selector-cdv-ample-model.md): absence of point-centred crepant valuations makes the actual minimum model a hypersurface at every point once it has at least three sections.
* [Relative null-prime exposure](work/relative-null-prime-exposure-and-polarization.md): a selected exceptional prime is exposed over the fixed target by smooth flops; an actual smoothing carries the Cartier polarization and its Hilbert polynomial.
* [Finite type-III smoothing](work/finite-minimum-type-iii-smoothing.md): at most five admissible normal rational degree-at-most-six steps preserve the high minimum and never decrease the Hodge sum; degree-seven/eight residue remains.
* [Cone tangent source injection](work/semismall-cone-tangent-source-injection.md): depth-four cotangent comparison identifies actual cone tangents, and the semismall source injects in every negative weight when exceptional irregularity is at most one.
* [Full-cone degree bound](work/section-ring-negative-cotangent-degree-bound.md): general Noether normalization gives uniform relation and syzygy bounds; the later finite-base cancellation sharpens them to six and nine.
* [Nef-big extension integration](work/nef-big-negative-weight-extension-integration.md): intrinsic cone obstructions yield actual Fano extensions; in the finite-base birational branch weights minus five and minus six integrate automatically.
* [Weighted A1 obstruction](work/a1-weighted-torsion-quadratic-obstruction.md): discriminant torsion has an explicit square-principal-part obstruction; a nonzero local weight-minus-$m$ class needs $\deg\Delta\ge m\deg(A|_\Gamma)+2$ to integrate.
* [Cubic generator bound](work/degree-three-lefschetz-generator-bound.md): in the very ample Chern-poor range with $V_2=0$, the linear cubic generator dimension is strictly smaller than a nonzero $v_1$.
* [Quartic obstruction on cubic zeros](work/cubic-zero-quartic-obstruction.md): under degree-two generation, at most two cubic generators leave no quartic obstruction; a general sufficient criterion is $v_1>g_3+d_4$.
* [Degree-two curve residue](work/degree-two-multiplication-residue.md): an exact Koszul budget gives $\dim C_2\le h^{2,1}-2v_1+2h^0(H)-4$, with a strict rank-one refinement; universal generation remains open.
* [Theta rank-eight charge](work/endpoint-theta-rank-eight-charge.md): the theta family has generic rank six or eight; a rank-eight member gives $V\le(k+1)^2$ in terms of gonality.
* [Theta rank-six common vertex](work/endpoint-theta-rank-six-common-vertex.md): the other theta case has a bounded finite-base member or a fixed positive-degree or contracted vertex curve.
* [Cubic conormal moving part](work/endpoint-cubic-conormal-moving-part.md): the cubic quotient produces a nontrivial big movable divisor of volume at least the minimum; the divisorial saturation defect is retained.
* [Generic period and semismall genus](work/generic-period-orthogonality-and-semismall-genus.md): a period-general source has rational exceptional component covers, Hodge correction at most five and component-monodromy ramification at most four.
* [Semismall Hodge transfer](work/minimum-selector-semismall-hodge-transfer.md): the exact intersection-Hodge decomposition includes finite component covers and has no separate point-stratum summand.
* [Four-centre defect budget](work/four-a1-centre-defect-budget.md): four transverse $A_1$ centres have total normalization genus, delta invariant and restricted base length at most sixteen.
* [Semismall cotangent direct image](work/semismall-cotangent-direct-image.md): the curve quotient is the sum of finite pushforwards of the component-cover structure or canonical sheaves, with a separate point term.
* [Uniform negative-weight vanishing](work/nef-big-negative-weight-uniform-vanishing.md): the whole $H^1(T_X(-mH))$ vanishes for $m\ge7$ in the stated generic nef-big minimum-selector range.
* [Finite exceptional thickening](work/exceptional-annihilator-finite-thickening.md): on arbitrary representatives in the high-volume range, one fixed $4E_{\mathrm{red}}$ annihilates every such high-weight class.
* [Discriminant local deformation](work/a1-discriminant-negative-weight-local-term.md): the specified primitive smooth $A_1$ conic contraction has point torsion of length $\deg\Delta$ and quotient $K_\Gamma^2(\Delta)$; global lifting remains separate.
* [Controlled null-base transition](work/null-base-controlled-rank-transition.md): directed flops make the selected nonnodal fibres contractible with controlled numerical rank, Hodge cost at most two and at most two remaining ordinary base curves.
* [Section atomicity transport](work/section-atomicity-deformation-transport.md): the two-section base condition, low-rank relation exclusion and high-volume birationality survive; reflexive-floor transport now also preserves the carried minimum above forty-eight.
* [Thick-base persistence](work/thick-base-flat-persistence-classification.md): length-at-most-five unit-smoothing survivors are parameter-ideal; quadratic sections separate those components, and $|3H|$ is free for any finite complete base when $H^3>1$.
* [Mixed linkage budget](work/minimum-selector-mixed-linkage-budget.md): moving cube at most forty-eight and nonplane charge at most 91,169 feed the bounded-cover theorem; the latest norm and chamber argument includes normal canonical uniruled targets.
* [Paired curve evaluation](work/minimum-selector-paired-curve-evaluation.md): generic relation stationarity preserves both spinor residue ranks; any surviving canonical-image enlargement needs at least five module generators.
* [Quadratic component isolation](work/endpoint-quadratic-component-isolation.md): every free high-Chern first image is a three-dimensional quadratic component, without projective normality or a finite-small-hull assumption.
* [Theta-pencil rank-eight family](work/endpoint-theta-pencil-rank-eight-family.md): actual endpoint curve geometry supplies a large linear family of rank-at-most-eight quadrics and finite lci four-section bases.
* [Negative cubic normal vanishing](work/endpoint-negative-cubic-normal-vanishing.md): exact syzygy lifting and a Hilbert-series obstruction rule out global constant cubic normal directions.
* [Euler action on higher obstruction](work/euler-action-higher-negative-obstruction.md): actual gauge covariance integrates every weight-minus-one direction under two successive cohomology-generation hypotheses.
* [Lefschetz obstruction bound](work/lefschetz-pencil-obstruction-generator-bound.md): $V_3=0$ makes the quartic generator dimension strictly smaller than a nonzero $V_2$; one degree-three generation condition then forces a normal-$2H$ Fano extension.
* [Conormal depth bound](work/conormal-depth-degree-bound.md): a projectively normal smooth strict Calabi–Yau threefold with Cohen–Macaulay conormal module has degree at most 228.
* [Exact rank-six existence](work/rank-six-relation-degree-divisibility.md): two-adic determinantal degree and the square root on the odd-rank locus exclude the rank-five-only alternative, including excess and nonreduced relation intersections.
* [Lci cycle descent](work/minimum-selector-lci-cycle-descent.md): a general entire pure lci curve base forces volume at most forty-eight, allowing reducible, disconnected, nonreduced and selector-null curves.
* [Generic curve defect budget](work/minimum-selector-generic-curve-defect-budget.md): with generically lci curve base and arbitrary finite bad points, curve degree is at most eleven and all unbounded volume lies in point-supported reflexive charge and canonical-cokernel torsion.
* [Positive prime degree](work/minimum-selector-positive-prime-degree.md): a nef-big minimum selector has positive prime degree at least $r-3$, no point-contracted divisor for $r\ge3$, and exceptional image-curve degree at least $r-2$.
* [Exceptional curve rank](work/minimum-selector-exceptional-curve-rank.md): the orbifold Chern correction bounds total transverse ADE rank by five and the number of singular-curve blocks by four in the high-volume range.
* [Nef-big negative tangent annihilator](work/nef-big-negative-tangent-annihilator.md): the complete HN argument extends to nef-big polarizations, retaining the effective null-divisor alternative.
* [Locally trivial weight cutoff](work/nef-big-locally-trivial-weight-cutoff.md): for the actual minimum, $V\ge137$ and $c\le2V+24$ give $H^1(Y,T_Y(-mA))=0$ for every $m\ge7$; the whole smooth-source group also vanishes in that range if the contraction is small.
* [Negative-weight local tail](work/nef-big-negative-weight-local-tail.md): the eventual cohomology tail is the sum of resolution irregularities of point-contracted surfaces; minimum volume removes every such surface.
* [Reduced null-base transition](work/reduced-null-base-transition-reduction.md): global unit smoothing removes reduced nonnodal hypersurface base points; the later controlled-rank theorem closes its projective-face and Hodge-cost gap while retaining thick-base persistence.
* [Curvilinear quadratic component](work/endpoint-quadratic-curvilinear-component.md): the generic endpoint thickening is curvilinear, and its multiplicity multiplies the forced torsion length.
* [Three-cubic component degree](work/endpoint-three-cubic-component-degree.md): exactly three minimal cubics force $27\deg U\le3b+6$ for every degenerate fourfold in the endpoint quadratic hull.
* [Quadratic separator filtration](work/endpoint-quadratic-separator-filtration.md): an exact graded filtration separates the endpoint degree contribution from the remaining torsion, without imposing a new upper bound.
* [Picard-marked obstruction](work/picard-marked-negative-obstruction.md): marking all Picard classes preserves cone deformations and shrinks every negative obstruction target to an explicit multiplication quotient.
* [Generic-moduli primary obstruction](work/generic-moduli-primary-obstruction.md): base change at a general polarized point kills mixed brackets and strengthens the actual Fano-integration criterion, including pure weight minus two.
* [Arbitrary-base surface projection](work/minimum-selector-surface-projection-bound.md): minimum volume, surface adjunction and the differential determinant give Hodge sum at most forty-two without a coordinate-base restriction.
* [Integral curve vertex](work/minimum-selector-integral-curve-vertex-bound.md): movable quotient stability gives volume at most 123 for an entire reduced integral lci rank-six base, allowing singular curves and selector-null curves.
* [Endpoint torsion length](work/endpoint-quadratic-torsion-length.md): every general endpoint quadratic reduction has irrelevant torsion length at least $m(3b+6)$; the general free high-Chern first image contributes at least its full degree.
* [Endpoint cubic generator count](work/endpoint-minimum-cubic-generator-count.md): the same branch requires at least three minimal cubic generators; both new conditions exclude the recorded two-cubic torsion family.
* [Ambient negative tangent annihilator](work/ambient-negative-tangent-annihilator.md): the complete Harder–Narasimhan filtration produces an actual low-degree divisor quotient and, with curve exclusion, negative-tangent vanishing in the stated very ample range.
* [Ambient determinant curve exclusion](work/ambient-determinant-curve-exclusion.md): surface intersection and normalization of integral curves exclude the low-degree quotient, including nonreduced divisor components.
* [Surface negative tangent determinant](work/negative-tangent-determinant-exclusion.md): rank-two maximal destabilizers cannot occur at twist at least three; arbitrary surface rank-one terms remain distinct from actual ambient classes.
* [Finite base multiplication](work/finite-base-multiplication-and-deformation.md): fifth-degree multiplication detects the entire finite complete base, with a fourth-degree refinement and a deformation-rank criterion.
* [Base persistence Atiyah class](work/base-persistence-atiyah-class.md): explicit Yoneda classes describe the global excess section-evaluation obstruction at an isolated hypersurface base point.
* [Ruled fixed multiple](work/ruled-fixed-multiple-anticanonical-obstruction.md): exact cohomology for every fixed multiple cancels the ruled base degree and excludes every anticanonical multiple on the surviving prime in the stated range.
* [Two-exceptional curve charge](work/two-exceptional-curve-charge.md): curve-only reduced triple support has half or third coefficients; regular configurations have exact charge and volume inequalities, retaining an unbounded base degree.
* [Finite surface projection](work/minimum-selector-finite-surface-projection.md): the exact descended class $sA$, surface adjunction and a torsion differential determinant give Hodge sum at most forty-two, closing the finite rank-six projection remainder.
* [Quadratic saturation obstruction](work/endpoint-quadratic-saturation-obstruction.md): a small finite general quadratic section must retain irrelevant torsion; the LGP power-sum endpoint reductions are excluded.
* [Quadratic torsion family](work/endpoint-quadratic-torsion-family.md): saturation defect, strong Lefschetz and quadratic/cubic generation coexist in arbitrary Artinian embedding dimension; the new torsion-length and cubic-count conditions exclude this family as a general geometric reduction.
* [Quadratic component span](work/endpoint-quadratic-component-span.md): rank-four avoidance constrains both the span of a degenerate fourfold and the degree of a nondegenerate fourfold in the endpoint quadratic hull.
* [Small-degree fourfold scroll](work/small-degree-fourfold-scroll-model.md): line incidence and Segre's theorem produce the projective-bundle model used in the nondegenerate component exclusion, without a normality hypothesis.
* [Null rank and base persistence](work/null-base-rank-and-persistence-obstruction.md): arbitrary local null rank survives charge two and a reduced lci base; a global deformation and section-evaluation map detects disappearance of an actual maximal-ideal base point.
* [Ruled normality obstruction](work/ruled-rounding-normality-obstruction.md): coefficient three forces a nonnormal prime with $q(F)=2u+4$; coefficient one has $F^3\le-1$ and $V\le12u$ under all-multiple rigidity.
* [Sequential Weil pullback](work/sequential-weil-pullback-fixed-support.md): cohomology-preserving sequential floors leave an acyclic surviving prime in the reduced two-exceptional branch, with $F^3\le9$ and an exact remaining correction.
* [Bounded normalization module](work/free-selector-bounded-normalization-module.md): bounded presentations, finitely many defect Hilbert series, uniform regularity and an absolute linear section-defect bound.
* [Endpoint algebra and fourfold host](work/endpoint-lefschetz-and-quadratic-hull.md): the general fourfold degree lower bound and an unbounded strong-Lefschetz Artinian family; the saturation follow-up now excludes that family's general geometric lift.
* [Finite rank-six projection](work/free-selector-finite-vertex-bound.md): arbitrary finite thickness is bounded when projection is generically finite; the new surface-projection theorem supplies the remaining Hodge bound.
* [Product-vertex charge](work/product-vertex-nonplane-charge-bound.md): nonplane Samuel charge is at most $(M+1)^2\le529$, with coefficient and marking-degree bounds.
* [Du Val embedded base length](work/du-val-embedded-base-length.md): actual embedded-plus-isolated length is at most three in the curve-base branch, including singular section points and arbitrary ADE rank.
* [Small-support contraction and rounding](work/small-support-divisor-rounding.md): all-multiple rigidity of low-degree primes, a support-dependent positive-part index, point-extraction bounds and the surviving ruled correction.
* [Free section algebra](work/free-endpoint-projective-normality.md): all-degree multiplication defects, exclusion of divisorial normalization defects, and the standard graded Gorenstein endpoint.
* [Free minimum selector and finite vertex](work/free-minimum-reduced-vertex-bound.md): arbitrary-rank volume bounds for finite reduced rank-six and finite positive-Jacobian rank-five vertices; unbounded rank-six survivors force total incidence differential rank at most two.
* [Thick rank-five vertex](work/rank-five-positive-jacobian-vertex-bound.md): the local parameter-square ideal $(x,(a,b)^2)$ and spinor calculation bound its total thickness.
* [Canonical fixed curve and residual scheme](work/canonical-fixed-curve-residual-scheme.md): fixed degree at most two, curvilinear residual length at most two, and a nontrivial two-torsion normal bundle in the clean genus-two case.
* [Chern-poor determinant restriction](work/chern-poor-determinant-restriction.md): the historical surface instability and restriction alternatives, now closed for actual ambient classes by the new negative-tangent theorem in its very ample scope.
* [Isolated base-scheme length](work/isolated-base-scheme-length-bound.md): total isolated Hilbert–Samuel multiplicity and scheme length are at most four; the extreme discrepancy row has two explicit local ideals, and every non-complete-intersection case is unique.
* [Nef-big conductor normality](work/nef-big-conductor-normality.md): all hypersurface cusp corrections have the required sign, including null conductor components; both general selector sections are Du Val at arbitrary Picard rank.
* [Primary canonical-image scroll exclusion](work/primary-canonical-image-scroll-exclusion.md): three low moving-image degrees and a nonfree endpoint force a free genus-three pencil, sharpening the Chern, base and discrepancy bounds.
* [Isolated-point cubic budget](work/isolated-base-point-cubic-budget.md): isolated base order $a$ costs at least $a^3$ in volume and $2a^2$ in discrepancy degree; at most four isolated points survive, with rigidity at equality.
* [Rank-six base-selection obstruction](work/rank-six-complete-base-selection-obstruction.md): complete-base reduction for rank five or six forces volume at most 168 or a forbidden rank-three/four relation; minimum selectors therefore force a tangent defect.
* [Mixed cubic ruled-sheet contraction](work/mixed-cubic-ruled-sheet-contraction.md): simultaneous contraction of disjoint smooth positive-genus ruled sheets aligns the mixed fibre cycles and removes extraction after changing the target.
* [Calabi–Yau vertical-tail contraction](work/cy-vertical-tail-contraction.md): contractions over the graph preserve both global maps and remove point-image tails; exact incidence conditions retain a terminal blowup presentation.
* [Rigidity and wall-collision obstruction](work/rigidity-obstructs-wall-collision.md): a classified rigid fibred class has infinite small-wall accumulation without roots anywhere in its deformation/flop saturation; bounded Hilbert components do not capture that accumulation.
* [Canonical image and base defect](work/canonical-image-base-defect-bound.md): in the nonfibred high-Chern range, $\beta\le9-j$ and $\dim(R_4/B_4)\le99-10j$, with geometric base-degree and discrepancy bounds.
* [Conductor normality](work/primitive-conductor-normality.md): the hypersurface conductor cost and ambient normal bundles exclude all nonnormal primitive high-Chern sections; a singular ample-model survivor must meet the ambient singular locus.
* [Resolved rank-eight product](work/rank-eight-resolved-canonical-product.md): equality of normalized coordinate and complete base ideals supplies a smooth resolved product and cancels the exceptional cohomology correction, with no lci or original-surface smoothness hypothesis.
* [Cubic exceptional-image contraction](work/cubic-rational-map-exceptional-contraction.md): fibre cycles contract saturated extraction and produce a finite degree-three morphism from the original smooth source; mixed sheets remain an explicit obstruction.
* [Root-free birational persistence](work/root-free-birational-persistence.md): a dense analytic open region avoids roots, while powers of prescribed birational actions survive; ordinary small walls can still give infinite chambers without a fibre-type model.
* [Negative normal-degree fibre cost](work/negative-normal-degree-fibre-cost.md): the exact correction comes from rational $(-1)$-tails on earlier vertical exceptional divisors; the general fibration geometry alone cannot bound it.
* [Minimum-volume Castelnuovo descent](work/minimum-volume-castelnuovo-descent.md): the singular Cartier ample model transfers the surface-pencil reduction to arbitrary Picard rank and gives $c_2L\le2L^3+32$ for the high-volume minimum selector.
* [Semismooth conductor exclusion](work/semismooth-conductor-exclusion.md): the regular-resolution and canonical-section equalities exclude semismoothness along the entire nonnormal locus; a precise local-correction identity describes what a survivor must supply.
* [Generic root-free representative](work/generic-root-free-representative.md): every deformation class has a very general fibre without positive-genus conic roots on any flop model; the terminal Hodge-monotone reduction can end there.
* [Degree-one base obstruction](work/degree-one-normalization-base-obstruction.md): the normalized first-image ring equals the full section ring exactly when their fourth pieces agree; nonfreeness forces a positive-canonical extracted divisor and survives nef flop traces.
* [Rational-map divisorial criterion](work/rational-map-divisorial-base-criterion.md): vanishing of the resolved moving square on every source-exceptional divisor is equivalent to same-degree morphism realization after smooth flops.
* [Primitive Castelnuovo descent](work/primitive-castelnuovo-pencil-descent.md): the high-Chern birational range has regular canonical resolution, no free genus-at-most-four pencil, and $c_2L-2L^3\le32$; its conductor rows are now excluded in rank one by the normality follow-up.
* [Divisorial subpencil correction](work/rank-eight-divisorial-subpencil-reduction.md): a determinant $K_S-D$ retains the rank-five-or-six reduction with correction bounded by total $H$-degree, including nonreduced degree-two support.
* [Normal-base vertical descent](work/normal-base-vertical-descent.md): a terminal degree-zero-normal-bundle vertical blowup descends over every normal base under global equidimensionality; its image is automatically a smooth rational curve.
* [Full finite-small Chern budget](work/finite-small-wilson-chern-budget.md): all finite-small root primes, including folded and nonnormal configurations, satisfy $r\le4c_2H/3$ for integral ample $H$ and $r\le4c_2H/9$ for very ample $H$.
* [Minimum-volume birationality](work/minimum-volume-birationality.md): at arbitrary Picard rank, a nonfibred class with minimum movable volume at least 730 has a birational complete system, with pair separation on one common Zariski open set.
* [Primitive conductor volume](work/primitive-conductor-canonical-volume-bound.md): canonical-volume inequalities give $c_2L\le2L^3+40$ above the primitive birational threshold and total reduced conductor degree at most two when $c_2L\ge2L^3$.
* [Uniform finite Wilson geometry](work/finite-small-wilson-uniform-ade.md): all simultaneous image curves are embedded smooth elliptic curves with constant ADE type; every smoothing of a single connected block preserves Hodge numbers.
* [Disconnected ADE deformation neutrality](work/finite-small-wilson-deformation-neutrality.md): the full target deformation germ is smooth and irreducible; all smoothing components preserve both Hodge numbers, including multiple disjoint elliptic root blocks.
* [Rank-eight canonical subpencil](work/rank-eight-canonical-subpencil-reduction.md): a ruling degree below $h^0(H)-2$ forces a genuine rank-five or rank-six relation, without an embedding hypothesis.
* [Successive-curve genus reduction](work/successive-curve-genus-reduction.md): transverse-centre degree bounds and a conditional degree-zero-normal-bundle descent remove specific cancellations while retaining the general successive-centre gap.
* [Bounded-degree rationally connected map](work/bounded-degree-rationally-connected-map.md): an arbitrary-rank proper morphism supplies bounded integral movable volume via the norm boundary and a bounded target in codimension one; uniruled and ramified targets are Hodge bounded.
* [Uniruled target reduction](work/finite-map-uniruled-base.md): a finite-fundamental-group source forces the target's MRC base to be a point, without changing the original morphism or degree.
* [Section-preserving volume replacement](work/section-preserving-volume-replacement.md): one removal of the entire fixed part lowers volume at unchanged section count; the actual minimum-volume class is a primitive movable atom with no fixed divisor above volume six.
* [Canonical-section pencil descent](work/canonical-section-pencil-descent.md): horizontal Du Val exceptional curves have an explicit degree budget, and complete-map degrees four through six have rationally connected large-section images.
* [Disjoint curve genus bound](work/disjoint-curve-base-genus-bound.md): any number of disjoint smooth curve centres followed by points, over any normal base, has a genus-dependent volume bound when the fibration is global; genus two gives $L^3\le1728$.
* [Exceptional normalization budget](work/exceptional-normalization-fibre-budget.md): at most four high-degree conductor components, normalization fibres of genus at most one, and bounded conductor and covering degrees; a one-sheeted marked conductor is excluded by descent.
* [Nef-big pencil and complete map](work/nef-big-pencil-map-bound.md): a smooth canonical section of a surface image gives volume at most 53 or a fibred model; complete map degree at least seven gives volume at most 119.
* [Negative-Chern short path](work/negative-chern-prime-short-path.md): four numerical prime types, at most two flops to primitive contraction, and exclusions for a fixed part supported on one degree-seven or degree-eight type-II prime.
* [Rank-eight tangent selection](work/rank-eight-tangent-base-selection.md): a generically reduced expected-dimensional relation component yields equality of normalized base ideals, and exact equality for a complete-intersection base.
* [Rank-eight triality descent](work/rank-eight-triality-vertex-descent.md): a full halfspinor section escaping the canonical image replaces a clean curve vertex by finite lci points of total length at most its degree.
* [Finite lci vertex cancellation](work/rank-eight-finite-lci-vertex-pencil-bound.md): arbitrary finite complete-intersection thickness cancels from the pencil bound whenever each support point has a nonzero linear term.
* [Positive-genus rank reduction](work/positive-genus-rank-reduction.md): actual non-quasi-ruled positive-genus contractions lower Picard rank without lowering Hodge sum, reducing the universal question to an explicitly stated terminal class.
* [Finite Wilson smoothing component](work/finite-small-wilson-smoothing-component.md): the natural smoothing component is finitely covered by the source deformation space and preserves both Hodge numbers; its intersection-cohomology deficit is restored on smoothing.
* [Stable section and exceptional surface](work/primitive-stable-section-exceptional-surface.md): an arbitrary-ample Chern bound, valuation bounds for the complete base ideal, and a nonnormal exceptional surface forced by a high-degree conductor curve.
* [Minimal Chern section geometry](work/minimal-chern-section-reduction.md): a genuine intrinsic Chern minimizer has bounded volume in the one-section or fixed-free pencil branch; any nonzero fixed part contains a negative-Chern prime.
* [Conic-root movable kernel](work/conic-root-movable-kernel.md): an exact matrix description of supported movability, with a nonnegative rational kernel producing a nonbig effective divisor and a fibration after flops.
* [Finite small Wilson contraction](work/finite-small-wilson-contraction.md): a common semismall contraction and equal rank contributions to $h^{1,1}$ and $h^{2,1}$, with no absolute rank bound.
* [Clean curve vertex correction](work/rank-eight-clean-curve-vertex-correction.md): the divisorial spinor correction and pencil bound; the low-degree smooth-curve class is Hodge bounded when its blowup embeds in the six-quadric.
* [Complete base thickness bound](work/rank-eight-complete-base-thickness-bound.md): arbitrary multiplicities and numbers of degree-at-most-two base components disappear from the pencil estimate, conditional on the complete lci base and a smooth product surface.
* [Iterated blowup genus bound](work/iterated-blowup-covering-genus-bound.md): global fibrations after arbitrary point blowups satisfy $L^3\le(g-1)^3$; one smooth curve followed by point blowups also has a genus-dependent bound over any normal base.
* [Primitive birationality](work/primitive-birationality-divisible-dual-span.md): primitive ample cube at least 730 gives a birational system; its remaining base points lie on low-degree curves, and the surface dual-span inequality accounts for divisible determinants.
* [Chern envelope and actual nef fan](work/chern-envelope-rational-fan.md): the minimum marked Chern functional identifies nef cones and gives a finite actual nef cover on every rational polyhedral movable subcone, including its nonbig real faces.
* [Wilson reflection fibration](work/wilson-affine-pair-fibration.md): an affine big-root pair produces a central integral nonbig movable divisor; every infinite small Wilson group produces a fibred deformation.
* [Six-quadric pencil extension](work/rank-eight-ruling-pencil-extension-bound.md): every smooth strict Calabi–Yau embedding in a six-quadric has degree at most 169 or is fibred, hence has uniformly bounded Hodge sum at every Picard rank.
* [Ramified finite-map bound](work/bounded-degree-ramified-finite-map.md): bounded covering degree and nonzero divisorial ramification force a rank-one source's normal target into an epsilon-lc Fano bounded family, without Galoisness.
* [Branch discrepancy and exceptional evaluation](work/ramification-discrepancy-genus-bound.md): canonical half-branch pairs replace quasi-finiteness; genus one makes evaluation étale automatically, and global fibrations after distinct-point blowups satisfy $L^3\le(g-1)^3$.
* [Hyperbolic Chern envelope](work/hyperbolic-chern-envelope.md): rank-two dynamics gives a square-root Chern profile and negative-cube orbit tails, while the intrinsic Chern cost remains unchanged by model and orbit transport.
* [Rank-eight surface residual](work/rank-eight-surface-residual-cycle.md): a smooth product surface meeting the vertex properly has an exact residual complete-intersection zero-cycle; its length is the remaining input for pencil extension.
* [Clean point vertex cancellation](work/rank-eight-clean-point-vertex-pencil-bound.md): the pencil-extension bound survives any number of reduced isolated coordinate base points, whose local hull and cokernel contributions cancel.
* [Small-chamber Chern criterion](work/volume-jet-small-chamber-bound.md): finite marked nef cones are equivalent to bounded cubic tensors and one bounded Chern evaluation; an actual rank-two volume profile excludes universal boundary-Hessian regularity.
* [Chern-null face and singular quadric](work/chern-null-face-singular-quadric.md): a nonbig nef face has a rank-one multiplication law and forces a singular Lorentz quadric in the intersection cubic; the low-rank nonfibred residual has finite regular automorphism group.
* [Branch monodromy and genus](work/branch-monodromy-genus-bound.md): any nontrivial Galois intermediate cover gives the degree–genus bound; nilpotent monodromy and branch normal crossings outside finitely many points are sufficient criteria.
* [Rank-eight halfspinor reduction](work/rank-eight-halfspinor-reduction.md): arbitrary vertices retain a halfspinor section bound unless a genuine rank-six relation exists; every primitive Picard-one smooth six-quadric embedding of degree greater than 169 forces such a rank-six relation.
* [Universal finite quadric map](work/universal-finite-quadric-map.md): every projective threefold maps finitely to one fixed normal degree-nine threefold in a smooth six-quadric using a divisible polarization; normality of the image alone does not narrow the original class.
* [Birational unipotent fibration](work/birational-unipotent-fibration.md): an infinite-order birational action of spectral radius one produces an integral movable class of volume zero and hence a fibred smooth model with uniformly bounded Hodge numbers.
* [Galois covering genus bound](work/galois-covering-genus-bound.md): actual quasi-finite Galois evaluation with complete genus-$g\ge2$ normalization fibres gives $L\cdot C\le4(g-1)$ and $L^3\le1728(g-1)^3$; unramified sheets are the non-Galois obstruction.
* [Divisorial lattice fan](work/uniform-sigma-lattice-fan.md): uniform negative-part denominators force discrete rational slopes and a finite Zariski fan on every rational polyhedral subcone; an ample intersection bounds the entire canonical divisor-program length.
* [Rank-eight quadric and ruling](work/rank-eight-quadric-ruling-obstruction.md): an absolute Chern threshold produces a quadratic relation of rank at most eight; actual smooth six-quadric embeddings have a finite ruling-degree tail, with additional exclusions for finite and Galois projections.
* [Finite canonical divisor program](work/canonical-boundary-rationality.md): a common Cartier multiplier, negative-part mass and corrected Chern pairing give finite nef termination for every rational pseudoeffective divisor; optimal canonical endpoints have no nonzero rational pseudoeffective boundary.
* [Covering-curve multiplicity](work/curve-center-multiplicity.md): every covering family on a smooth Picard-one threefold gives $\mu\le3e$ and $L^3\le27e^3$; the Calabi–Yau jet estimate improves to $\mu\le\max\{v+6,5.451118\ldots v\}$.
* [Fixed-point covering](work/genus-two-point-evaluation.md): complete-curve propagation through a common point gives $\mu\le2e$ in every dimension, without a genus bound.
* [Integral Chern selection](work/integral-movable-chern-selection.md): Chern-null rays admit integral ample approximants of exactly constant Chern degree and unbounded positive cube; divisibility above six forces Chern nonnegativity on the entire pseudoeffective cone.
* [Chern-controlled nef realization](work/small-wall-nef-trace-production.md): every rational closed movable class reaches nef in a bounded number of strict negative flops; volume defect is at most the Chern pairing cubed divided by eight.
* [Pseudoeffective Chern descent](work/pseudoeffective-chern-flop-bound.md): every prime has Chern pairing at least minus six; the fixed divisorial Zariski negative part bounds all strict negative smooth flop steps for an arbitrary rational pseudoeffective divisor.
* [Maximal nonbig support](work/nonbig-support-terminal-reduction.md): an optimal canonical endpoint has every effective divisor big; the finite-program follow-up excludes its formerly possible rational singular boundary.
* [Jet-center incidence](work/jet-center-incidence.md): complete normalized curves propagate multiplicity through ramified and exceptional junctions; the covering-curve follow-up closes the genus-two horizontal exceptional alternative.
* [Smooth-section Chern exclusion](work/smooth-section-chern-jet-exclusion.md): the earlier $c_2L\le36L^3+12$ excludes the recorded low-genus Riemann–Roch triggers; the stable-section follow-up strengthens it to $10L^3+24$ without a cube restriction.
* [Accepted semiampleness and branch closure](work/accepted-semiampleness-branch-closure.md): every rational nef divisor on a projective klt $K$-trivial variety with $q=0$ is semiample; every nonzero nonbig one places a target threefold in the bounded fibered class.
* [Accepted semiampleness and cone alternative](work/accepted-semiampleness-cone-reduction.md): for nonfibered $\rho\ge19$, finite small contractions, rational polyhedral nef cone and positivity of the cube on every nonzero real nef class are equivalent.
* [Accepted MMP and nef trace](work/accepted-mmp-transition-reduction.md): a rational divisor with a nef lift reaches a semiample divisor by smooth flops; nonbig trace gives a fibered model, while effective nonbig support in a nonfibered class is independent and contractible.
* [Accepted semiampleness and polarization](work/accepted-semiampleness-polarization-gap.md): a general genus bound follows from excessive rank-one jet multiplicity; the exact low-genus Chern triggers are now excluded by the linked smooth-section follow-up.
* [Elliptic covering and degree–volume](work/elliptic-cover-degree-volume.md): a published bounded rank-one family excludes the implication from low-degree elliptic covering to a fibration; evaluation multiplicity is an additional geometric issue.
* [Hyperplane spinor rank-six production](work/hyperplane-spinor-rank-six-production.md): c₂H−H³>48 guarantees genuine rank six without a vertex hypothesis, and a smooth (2,4) example makes the threshold sharp.
* [Nonreduced lci curve descent](work/nonreduced-lci-vertex-cycle-descent.md): an entire lci vertex above the four-section bound admits strict weighted curve-cycle descent, including nilpotent structure.
* [Stationary non-lci evaluation](work/stationary-three-generator-curve-evaluation.md): five no-subpencil sections can have full colength six while every optimal four-section choice has colength seven.
* [Weak point deformation](work/weak-point-pfaffian-smoothing-topology.md): the actual weak degree-five point has the local deformation and conditional smoothing invariants recorded in the note.
* [Elliptic quartic point-blowup obstruction](work/elliptic-quartic-point-blowup-obstruction.md): global quintic equations exclude a low-degree elliptic branch attached once in a finite point blowup of projective four-space.
* [Cube-one character descent](work/cube-one-character-descent-hyperconifold.md): character cancellation transports a one-section cube-one class to a simply connected hyperconifold resolution with full minimum one.
* [Stellar endpoint local ring](work/stellar-endpoint-local-ring.md): the degree-68 fibre has an explicit endpoint ring and an entire singular line with a degree-five genus-one transverse tangent cone.
* [Canonical elliptic vector linearization](work/canonical-vector-elliptic-linearization.md): normal derivative isolates the possible nilpotent residue, and mixed numerical twists agree up to actual torsion.
* [Collar Chern restriction](work/collar-chern-restriction.md): the HYM estimates force vanishing rational c₂ restriction and first Pontryagin class on every active compact collar level.
* [Integral lci curve vertex](work/integral-lci-curve-vertex-degree-bound.md): the entire reduced integral lci curve, including singular curves, retains degree at most 123; reducible multiplication defects are explicit.
* [Small-section curve vertex](work/small-section-curve-vertex-bound.md): arbitrary reduced lci curves obey d≤147+24q; one four-section hull gives d≤147 even for disconnected support.
* [Global section quadric regeneration](work/global-section-quadric-regeneration.md): five sections create actual rank-six quadrics, remove every movable curve and extend the integral bound to rank five.
* [Weak pencil reflection](work/weak-pencil-reflection-escape.md): every lifted pencil in the remaining weak degree-five rows gives an actual small transition after at most one root flop.
* [Projective bundle elliptic-tree exclusion](work/elliptic-tree-exclusion-projective-three-space-bundle.md): no exact neutral crossed elliptic tree occurs in an integral anticanonical hypersurface in any smooth projective three-space bundle over a curve.
* [Godeaux cube-one quotient](work/godeaux-cube-one-quintic-quotient.md): the classical free quintic quotient realizes the one-section row with its full invariant ring and movable-volume spectrum.
* [Integral short stellar chain](work/stellar-integral-short-chain-family.md): exact families for m=2,3,4,5 have integral Gorenstein fibres of degrees 68,72,76,80, with explicitly persistent singular vertices.
* [Zero-Lelong foliation canonicity](work/zero-lelong-foliation-canonicity.md): occupied endpoint foliations are canonical and the total vector dimension is at most one, across all actual degrees.
* [Collar adiabatic curvature](work/collar-adiabatic-curvature.md): HYM energy gives quantitative leafwise curvature and conormal variation estimates, with the transverse extension gap retained.
* [Linked curve nonplane valuation](work/linked-curve-nonplane-valuation-bound.md): horizontal strict Serre branches give the unrestricted bound 2m, closing every finite rank-six vertex; a free hull improves the coefficient to one.
* [Two-kernel nonplane valuation](work/two-kernel-nonplane-valuation-bound.md): an intrinsic proof with arbitrary reflexive-hull generators gives the same universal finite-vertex bound.
* [Smooth curve vertex degree](work/smooth-curve-vertex-degree-bound.md): the entire smooth connected curve base has automatic projection and section properties, degree at most 123 and Hodge sum at most 4674.
* [Singular weak negative ray](work/singular-weak-negative-ray-escape.md): any singular normal rational weak del Pezzo prime forces a projective transition without a restriction-rank hypothesis.
* [Neutral crossing ambient obstruction](work/neutral-crossing-ambient-normal-obstruction.md): nef normal bundles and the standard obstructed scroll exclude every neutral exact crossed elliptic tree.
* [Cube-one section-ring trichotomy](work/cube-one-section-ring-trichotomy.md): every nef cube-one class has one, two or three first sections; the latter two cases determine the entire weighted ring.
* [Stellar two-component integration](work/stellar-two-component-integration.md): an exact all-length flat family has two integral components and a locally smoothable hypersurface along the general common line.
* [Vector zero Atiyah residue](work/vector-zero-atiyah-residue.md): every occupied vector has elliptic zeros carrying divisor classes; same-degree pencils force a common noncanonical zero curve.
* [Single collar conormal cohomology](work/single-collar-conormal-cohomology.md): one boundary collar forbids global conormal extension and, under smooth nonrigidity, a real-analytic semipositive representative.
* [Three generator spinor valuation](work/three-generator-spinor-valuation-bound.md): either hull with at most three generators gives the nonplane bound 2m and total charge 91,125; a nonsplit family has actual deep Veronese charge.
* [Smooth vertex curve spinor defect](work/smooth-vertex-curve-spinor-defect.md): complementary curve cokernels give exact moving identities; the linked follow-up corrects the earlier four-section caveat and bounds the original degree.
* [Normal weak full-restriction escape](work/normal-weak-full-restriction-escape.md): normal singular degree five escapes at full restriction rank; the A4 row is eliminated automatically.
* [Elliptic-tree deformation branch](work/elliptic-tree-deformation-branch-obstruction.md): neutrality forces a reducible deformation germ; a single tail has a precise regular/obstructed gain dichotomy.
* [Reducible Schoen cube-one transport](work/reducible-schoen-cube-one-small-transport.md): semistable fibre-product resolutions and compatible small smoothings have full minimum one, including (83,2)→(31,3).
* [Stellar global cusp compatibility](work/stellar-global-cusp-compatibility.md): an exact two-weight compatibility equation admits a global flat branch merging four components into three.
* [Boundary Weil acyclicity](work/weil-boundary-acyclicity-and-collar-obstruction.md): actual boundary Weil scalar twists are fully acyclic, excluding the remaining full global collar-line extension.
* [Boundary Weil form structure](work/boundary-weil-form-structure.md): all occupied degrees share one ray; one-forms have invariant elliptic zeros, and isolated cyclic indices have an exceptional-divisor cost.
* [Split-product vertex valuation](work/split-product-vertex-valuation-bound.md): two nonfree hulls in a split-product presentation still give nonplane normalized order at most 2m and total charge 91,125, with unbounded planar tails allowed.
* [Reduced initial-base spinor charge](work/reduced-initial-base-spinor-charge-bound.md): finite reduced initial base schemes leave only the first exceptional divisor nonplane, with charge h(h²−b), m≥2h−2 and total 1728.
* [Linked curve order](work/linked-curve-order-bound.md): every reduced CI partition satisfies m≥2h−2, giving ordinary vertex order at most twelve; the stronger unequal sum-of-orders bound remains conditional.
* [Connected conductor one-defect escape](work/connected-conductor-one-defect-escape.md): the last nonnormal degree-five branch has an actual projective smoothing factor through a node circuit or a connected nonordinary pair.
* [Elliptic-tail crossing complete intersection](work/elliptic-tail-crossing-complete-intersection.md): an actual (4,54)→(3,55) transition has a regular fifty-five-dimensional deformation germ and gain one on every smoothing.
* [Cube-one Schoen flop and section ring](work/cube-one-schoen-flop-and-section-ring.md): one flop gives full movable minimum one with a (6,6) ring and fixed first-system surfaces; finite first base scheme instead forces the full decic ring.
* [Stellar four-component integration](work/stellar-four-component-integration.md): a flat A^(12+3k) family integrates all old and new directions into four generic integral components; each whole common-line germ is locally smoothable.
* [Weil-form boundary twist](work/weil-form-boundary-twist.md): all occupied null Weil forms have nonzero numerical-dimension-one boundary twist, closing the non-Cartier tensor and stability gap at zero radical.
* [Collar excision and determinant cohomology](work/collar-excision-and-determinant-cohomology.md): under collar and global-extension hypotheses, compact support gives H²(Y,G)≠0 for the actual reflexive tangent line and forces a boundary determinant.
* [Free-spinor nonplane valuation](work/free-spinor-nonplane-valuation-bound.md): one free local hull gives v(I)/v(m)≤2m and total nonplane charge at most 91,125, without an initial-form restriction.
* [Ordinary initial spinor charge](work/ordinary-initial-spinor-charge-bound.md): basepoint-free leading forms give m≥2h−2 and charge at most 1728 even with two nonfree hulls; an explicit m=2 example makes that distinction necessary.
* [Degree-five nonnormal escape](work/degree-five-conductor-flop-escape.md): the two-branch and full-rank connected conductor types escape; the linked follow-up completes the one-defect branch.
* [Crossing smoothing period gap](work/crossing-smoothing-period-gap.md): first-nonzero-order volume periods give G≥max(1−q,2p_a−3), strict for rational normalization and nonnegative throughout the exact A1 crossing scope.
* [Small decic full movable spectrum](work/small-decic-full-movable-spectrum.md): two actual small transitions have complete spectra and Hodge-twin sources with different minima; a finite-base cube-one class gives a genus-two fibration after blowing up one point.
* [Weil null-twist periodicity](work/weil-null-twist-periodicity.md): actual non-Cartier positive-ray twists are fully acyclic with singular corrections retained, while explicit quotient germs realize the remaining pairing and divergence obstruction.
* [Collar extension and analytic metric](work/collar-extension-and-analytic-metric-obstruction.md): extension of the full common projective line, or one real-analytic interior metric, contradicts smooth strict stability under the collar assumptions.
* [Stellar cubic obstruction](work/stellar-cubic-obstruction-bound.md): thirty-two genuine cubic initial equations improve the exact first-subdivision smoothing bound to h21≤69; actual smoothability remains open.
* [Primitive finite-base projection](work/finite-base-primitive-projection-dimension.md): every finite-base subsystem of dimension at least four has three-dimensional image when Pic(X)=ZH and H is very ample.
* [Artinian linkage and nonplane truncation](work/artinian-linkage-nonplane-truncation.md): the linked intersection is Gorenstein; at most eleven zero-Jacobian non-CI vertices remain, with charge reduced to a strict valuation bound.
* [Low-degree anticanonical escape](work/low-degree-anticanonical-filtration-escape.md): relative-nef single point primes of cube one through four escape even when nonnormal, with the node and global hypotheses explicit.
* [Rational normalization smoothing sign](work/rational-normalization-smoothing-sign.md): rational normalized crossing components force nonnegative gain on every smoothing branch; a split-residual double-cover branch is strictly positive.
* [Divisorial decic movable-volume jump](work/divisorial-decic-movable-volume-jump.md): a full-spectrum divisorial transition has optimized minima eight to one; small-transition monotonicity remains open.
* [Null tensor conversion](work/null-tensor-form-conversion.md): a higher null-twisted tensor forces an ordinary form on a smooth or locally factorial endpoint, but fixed-representation Euler characteristics still vanish.
* [Two-collar abelian model](work/two-collar-abelian-model-and-quotient-obstruction.md): bounded potentials coexist with nonalgebraic recurrent orbits; a genuine irregularity-zero finite abelian quotient has a complementary rigidity obstruction.
* [Intrinsic stellar-chain integration](work/stellar-chain-intrinsic-integration.md): all 3k new-vertex directions integrate in a flat partial smoothing with sixty-one components, and the first-step primary quadrics are complete.
* [Arbitrary finite-vertex linkage](work/arbitrary-finite-vertex-spinor-linkage-bound.md): linked CM spinor curves give moving volume at most forty-eight and at most twenty-two non-CI vertices, with image dimension now automatic.
* [Determinantal zero-Jacobian vertex](work/determinantal-zero-jacobian-vertex-bound.md): projectively full-rank initial rows give exact local defects and nonplane charge at most 133, hence a qualitative degree bound.
* [Persistent point and curve target](work/persistent-point-curve-obstruction.md): a globally persistent nonterminal degree-five point obstructs smoothing every crepant partial model with at most one-dimensional fibre there.
* [Smoothable rational tree](work/rational-tree-double-cover-smoothing.md): a compact rational-star double cover actually smooths and has positive gain on every smoothing component.
* [Weighted-decic rounded section ring](work/weighted-decic-rounded-section-ring.md): on a smooth CY model, the entire rounded ring is C[r,q,p], so no dominated integral divisor is big on any higher resolution.
* [ADE curve torsion twist](work/ade-curve-twist-torsion.md): occupied twists restrict torsion to ambient ADE elliptic curves; zero radical leaves only the form-free endpoint.
* [Simultaneous collar and volume flow](work/simultaneous-collar-and-volume-flow.md): two smooth isotropic collar structures give a complete common local flow and nondiscrete joint periods, with smoothness and extension gaps explicit.
* [Reflexive octagon exhaustion](work/stellar-reflexive-octagon-exhaustion.md): all 64 valid lifts among 576 reflexive-octagon choices are nonsmoothable, and both prescribed next-edge subdivisions fail convexity.
* [Finite-center numerical envelope](work/finite-center-numerical-envelope-bound.md): arbitrary finite rank-six centers have bounded degree once moving volume and nonplane Samuel charge are bounded; Mumford pullback removes the rational-singularity condition.
* [Arbitrary complete-intersection spinor bound](work/arbitrary-complete-intersection-vertex-spinor-bound.md): finite complete-intersection vertices, including zero Jacobian, have moving volume at most forty-eight and hence uniformly bounded degree.
* [Degree-five pencil small escape](work/degree-five-pencil-small-escape.md): every restriction-rank defect yields an actual positive-gain transition; the no-escape surface block has relative rank five.
* [Intrinsic nodal A1 cost](work/nodal-a1-curve-intrinsic-cost.md): arbitrary twisted nodal crossings have an intrinsic deformation sequence and all-smoothing Euler cost; arithmetic genus at least two forces positive gain.
* [Target volume and reflexive selection](work/target-movable-volume-and-reflexive-selection.md): the compact target has movable volumes two and seventeen; a generically finite central reflexive system gives optimized transport with an explicit cube-one limitation.
* [Regular foliation Atiyah-square obstruction](work/regular-foliation-atiyah-square-obstruction.md): scalar acyclicity excludes the regular occupied branch on the smooth zero-radical endpoint.
* [Levi collar divisor and extension obstruction](work/levi-collar-divisor-and-extension-obstruction.md): under two smooth semipositive representatives, divisor incidence obstructs meromorphic continuation of the side connections and transverse differential.
* [Geometric reduction](work/geometric-reduction.md): finite covers, fibered saturation, and nef divisors.
* [Exceptional surface](work/exceptional-surface.md): a derived Hodge-number criterion for semiampleness.
* [Numerical dimension one](work/nef-dimension-one.md): full nef dimension, orthogonal-surface bounds, and the remaining cohomology obstruction.
* [Cotangent obstruction](work/cotangent-obstruction.md): why ordinary positivity fails and what a surface vanishing argument would require.
* [Tensor section trigger](work/tensor-section-trigger.md): a section-count or invariant criterion forces nef semiampleness; a hypothetical nonabundant one-form gives a canonical nondicritical foliation whose algebraicity remains open.
* [Foliation Chern defect](work/foliation-chern-defect.md): an exact Euler identity and a bounded singular-curve degree leave point defects and nonreduced structure uncontrolled.
* [Foliation pullback exclusion](work/foliation-pullback-exclusion.md): the residual foliation cannot come from a rational surface pullback or a closed rational one-form on the original threefold.
* [Closed form cover exclusion](work/closed-form-cover-exclusion.md): the residual foliation cannot become a closed rational one-form after any generically finite cover, and cannot be meromorphically transversely affine.
* [Foliation modular exclusion](work/foliation-modular-exclusion.md): the polydisk Riccati branch produces too much positive curvature in numerical dimension one; together with the cover theorem this excludes every meromorphic transversely projective structure in the residual case.
* [Simple foliation multiple curve](work/simple-foliation-multiple-curve.md): under everywhere simple singularities, the full nonreduced curve gives $h^{2,1}-\rho\le c_2H$ and no point defect.
* [Kupka scheme adjunction](work/kupka-scheme-adjunction.md): compact everywhere Kupka components have zero arithmetic contribution in the residual case, including their nilpotent structure.
* [Isolated foliation defect](work/isolated-foliation-defect.md): terminal local defects are unbounded; a fixed quintic also has unbounded global defects when the normal bundle is ample instead of numerical dimension one.
* [Foliation singularity globalization](work/foliation-singularity-globalization.md): an invariant divisor avoiding singular curves forces semiampleness, while the singular Ricci-flat quotient metric cannot supply the required positive current.
* [Nef extension and Bott class](work/nef-extension-bott.md): a simply connected nef numerical-dimension-one class with no effective power has vanishing negative-power first cohomology; the residual foliation must have a nontrivial singular-curve obstruction.
* [Persistent Kupka curve](work/persistent-kupka-curve.md): that obstruction forces a generically Kupka curve; when all curve components are generically Kupka, the remaining Euler sign is an explicit comparison of two punctual lengths.
* [Persistent curve decomposition](work/persistent-curve-decomposition.md): the persistent class controls every nonreduced pure-curve contribution, giving $\chi(\mathcal O_C)\le c_2H-1$ in the full canonical residual case.
* [Serre target budget](work/serre-target-budget.md): the persistent subcurve has degree at least three; the existing polarized Euler theorem gives the global punctual bound $\lambda\le c^2+c+2$ for very ample Chern pairing $c$, without proving the missing Euler sign.
* [Derived defect comparison](work/derived-defect-comparison.md): the global Serre–Atiyah diagram separates the two punctual defects, while fixed-curve canonical local germs have $Q=0$ and arbitrarily large embedded length.
* [Transverse Schwarzian obstruction](work/transverse-schwarzian-obstruction.md): ordinary Schwarzian vanishing automatically gives basicness, but a linear canonical Kupka model has a nonzero local class; controlled invariant poles remain necessary.
* [Kupka strong separatrix](work/kupka-strong-separatrix.md): an everywhere-Kupka elliptic saddle-node curve has torsion normal eigenlines; its convergent strong separatrix algebraizes unless the foliation is a rational surface pullback.
* [Kupka rational normalization](work/kupka-rational-normalization.md): the algebraized strong separatrix cannot have rational normalization with numerically trivial restricted normal bundle, even allowing a nonnormal closure and a returning weak branch.
* [Kupka genus-one pencil](work/kupka-genus-one-pencil.md): positive rational normalization carries a genus-one pencil with semiample restricted normal bundle; a normal extension isolates the obstruction to deforming its fibers across the threefold.
* [Kupka bisection exclusion](work/kupka-bisection-exclusion.md): a numerically trivial restriction on an irrational ruled strong-separatrix normalization forces a section; the bisection is impossible.
* [Kupka symplectic suspension](work/kupka-symplectic-suspension.md): actual Calabi–Yau neighborhood models have nonsplit elliptic normal bundles, or split bundles with higher transverse-deformation obstructions.
* [Nonisotrivial fiber holonomy](work/nonisotrivial-fiber-holonomy.md): elliptic monodromy removes full fiber holonomy on the regular part of a nonisotrivial rational strong-separatrix pencil.
* [Rational pencil normal extension](work/rational-pencil-normal-extension.md): under global immersion, normal extensions vary in a degree-two or degree-one line bundle, with explicit multiple-fiber and conductor limitations.
* [Kupka parabolic period](work/kupka-parabolic-period.md): for an ordinary strong fiber with trivial full nearby fiber holonomy, volume-period invariance gives actual transverse elliptic curves and excludes maximal nef dimension.
* [Kupka multiple-fiber descent](work/kupka-multiple-fiber-descent.md): the transverse elliptic family descends through every strong-fiber multiplicity, excluding all nonisotrivial rational pencils under the stated Kupka hypotheses.
* [Ruled Kupka section pencil](work/kupka-ruled-section-pencil.md): a numerically trivial restricted normal bundle on the irrational ruled normalization gives an isotrivial genus-one pencil and is actually trivial.
* [Isotrivial holonomy flow](work/isotrivial-holonomy-flow.md): elliptic monodromy of order three, four, or six makes surviving nonlinear fiber holonomy an analytic zero-residue flow; order two retains a convergence gap.
* [Isotrivial weak algebraization](work/isotrivial-weak-algebraization.md): that analytic flow makes the weak saddle-node separatrix converge and algebraize unless a rational pullback occurs.
* [Smooth invariant surface](work/smooth-invariant-surface.md): a smooth nonuniruled surface with vanishing mixed square forces nef dimension at most two, so every smooth invariant surface in the residual case is uniruled.
* [Singular invariant surface](work/singular-invariant-surface.md): the normalization of every invariant prime surface in the residual case is uniruled, without normality or singularity-type assumptions on the surface.
* [Baum–Bott normal sheaf](work/baum-bott-normal-sheaf.md): the virtual normal sheaf detects the point defect, but its global third Chern number is an unknown rather than a vanishing class.
* [Simply connected real-nef obstruction](work/simply-connected-real-nef.md): an actual irrational nef class of numerical dimension two and Chern pairing twelve has no effective real representative; [the Type K variant](work/real-nef-nonvanishing.md) gives a simpler infinite-fundamental-group example.
* [Strict Chern cone gap](work/strict-chern-cone-gap.md): global strict positivity plus the cone conjecture gives a rational polyhedral nef cone; formal rank-two data isolate the missing rationality input.
* [Large Picard rank](work/high-picard.md): the exact rank-40 reduction and the three ways an unbounded sequence could escape.
* [High-rank cubic boundary](work/high-rank-cubic-boundary.md): at rank at least nineteen, a Chern-positive real null boundary without a fibration forces infinitely accumulating birational walls; explicit arbitrary-rank numerical cones satisfy this alternative without a Calabi–Yau realization.
* [Fixed-model conic sign finiteness](work/fixed-model-conic-sign-finiteness.md): global strict Chern positivity makes nonnormal type-III divisors and all normal members with $HE^2\le0$ finite on the fixed threefold.
* [Smooth-cubic type-III finiteness](work/smooth-cubic-type-iii-finiteness.md): a smooth projective intersection cubic makes every normal primitive type-III contraction finite in number on the fixed threefold, using its rank-two Hessian locus and integral points on curves.
* [Singular-cubic type-III finiteness](work/singular-cubic-type-iii-finiteness.md): finiteness persists whenever no singular point of the projective cubic has Hessian rank at most two, including nodal cubics in rank at least four.
* [Reducible-cubic contraction finiteness](work/reducible-cubic-contraction-finiteness.md): a reducible cubic in rank at least four forces every type-III divisor to have cube zero, excludes type II, and closes the high-rank no-small branch under strict Chern positivity.
* [Linear Hessian contraction finiteness](work/linear-hessian-contraction-finiteness.md): a linear rank-two Hessian locus has a common kernel or identically zero cubic; each alternative gives contraction finiteness under the stated hypotheses.
* [Conic Hessian accumulation](work/conic-hessian-accumulation.md): actual conic divisors satisfy an additional positive-integer constraint; infinite sequences have a Chern-positive real nef limit of numerical dimension one or two.
* [Integral conic factor](work/integral-conic-factor.md): the positive-integer constraint is an integral Mori-cone functional; bounded factors give finitely many rays and exclude numerical-dimension-two accumulation.
* [Nef square-zero contraction finiteness](work/nef-square-zero-contraction-finiteness.md): pairwise effectivity excludes the remaining accumulation, proving finiteness of primitive divisorial contractions under strict Chern positivity and the high-rank fibration consequence without a cubic hypothesis.
* [Positive-sign type-III finiteness](work/type-iii-positive-sign-finiteness.md): only finitely many primitive type-III divisors have $HE^2>0$, without any Chern-positivity hypothesis and including nonnormal divisors.
* [Chern-sector contraction finiteness](work/chern-sector-contraction-finiteness.md): positive exceptional-divisor Chern sectors are finite; all infinite accumulation is square-zero and Chern-null.
* [Nonzero-cube contraction finiteness](work/nonzero-cube-contraction-finiteness.md): only finitely many primitive type-III divisors have nonzero cube; every infinite tail has cube zero and Chern pairing zero or twelve.
* [Infinite contraction fibration](work/infinite-contraction-fibration.md): infinitely many primitive type-III contractions force an effective nef sum of three exceptional primes with zero cube, hence a proper fibration without Chern positivity.
* [Chern-null polyhedral reduction](work/chern-null-polyhedral-reduction.md): a nonfibered simply connected model of rank at least nineteen with no small contraction has rational polyhedral nef cone; rank above forty produces a rational Chern-null non-effective nef divisor.
* [Chern-null facet fibration](work/chern-null-facet-fibration.md): an effective Perron–Frobenius sum excludes a nonbig nef facet and the reducible-cubic branch under the stated finite-cone hypotheses.
* [Chern-null active facet](work/chern-null-active-facet.md): nonsemiampleness requires double-ruling del Pezzo exceptional primes, with degree list and Hessian-rank bounds.
* [Paired-prime elimination](work/chern-null-paired-elimination.md): inherited numerical triviality repairs the divisorial induction, proving that a simply connected threefold of Picard rank above forty without a small contraction admits a fibration.
* [Double-ruling lattice](work/double-ruling-lattice.md): a Chern budget bounds paired primes sharing a nonbig nef support; the saturated surface lattice leaves all four paired degrees possible.
* [Paired ruling cone](work/paired-ruling-cone.md): the ruling-difference rank controls the span of paired rays; an exact simultaneous contraction exists precisely when an ample class balances every chosen pair.
* [Intersecting null-divisor budget](work/intersecting-null-divisor-budget.md): a logarithmic residue transform counts all prime divisors annihilated by a nonsemiample nef class, including intersecting divisors, and bounds the active-face Picard rank at fixed Chern pairing.
* [Chern-null smoothing transport](work/chern-null-smoothing-transport.md): a divisor numerically trivial on the contracted del Pezzo surfaces descends integrally and retains nefness, numerical dimension, Chern pairing, and non-effectivity on a very general smoothing.
* [Paired del Pezzo smoothing](work/paired-delpezzo-smoothing.md): degree-one, degree-two, and degree-four paired contractions have projective smoothings despite their non-$\mathbb Q$-factorial targets.
* [Degree-eight ruling obstruction](work/degree-eight-ruling-obstruction.md): a global smoothing requires a full-support relation among ruling differences; one paired degree-eight contraction is nonsmoothable.
* [Numerical-dimension-two nef ray](work/nef-dimension-two-ray.md): unique exceptional primes on active facets give an effective nef sum and a fibration, without a Chern-null hypothesis.
* [Lorentzian Hessian germ](work/lorentzian-hessian-germ.md): a smooth real cubic point of positive ample norm has a linear or transverse-curve rank-two Hessian germ; a nonlinear example shows the distinction is necessary.
* [Polarized bound](work/polarized-bound.md): a direct degree-dependent Hodge-sum estimate.
* [Chern energy](work/chern-energy.md): primitive very ample polarizations with fixed second-Chern pairing and vanishing normalized curvature energy on one fixed threefold.
* [Rank-one energy](work/rank-one-energy.md): a diameter-dependent energy gap and the separate Hodge bound from the primitive second-Chern pairing.
* [Near-flat topology](work/near-flat-topology.md): vanishing curvature energy with bounded normalized diameter bounds Betti numbers, giving Hodge boundedness at fixed Chern pairing and diameter.
* [Abelian diameter escape](work/abelian-diameter-escape.md): fixed simply connected Beauville geometry has primitive very ample fixed-Chern polarizations with unbounded normalized diameter.
* [Rank-one diameter escape](work/rank-one-diameter.md): primitive polarized quintics have diameter growing like the square root of a logarithm, despite fixed degree, Chern pairing, and Hodge numbers.
* [Integral collapse](work/integral-collapse-example.md): an integral polarization does not impose a positive curvature-energy cost on homology in a collapsed metric ball.
* [Collapse spectrum](work/collapse-spectrum.md): sharp scalar Weitzenböck comparison still loses spectral multiplicity under collapse; the integral magnetic gap leaves a degree-dependent kernel.
* [Deformation selection](work/deformation-selection.md): bounded-degree representative selection is equivalent to deformation finiteness, and a weighted cone cubic isolates the missing uniform input.
* [Quotient cap](work/quotient-cap.md): an exact holomorphic quotient collar forces a projective crepant filling and bounds its second homology.
* [Fixed Chern pairing](work/fixed-chern.md): the derived Euler bound $-6c<e<15c$ and the remaining Picard-rank question.
* [Reduced type-II budget](work/reduced-type-ii-budget.md): at pairing twelve, at most five primitive type-II exceptional divisors of any degree, including singular and nonnormal ones.
* [Smooth logarithmic refinement](work/logarithmic-type-ii-budget.md): the equality case and sharper degree-specific counts, including at most two smooth degree-six divisors.
* [Earlier type-II correction](work/type-ii-chern-budget.md) and [degree-six smoothing](work/degree-six-smoothing-budget.md): alternative mechanisms retained after the stronger logarithmic bound.
* [Type-III Chern budget](work/type-iii-chern-budget.md): at pairing twelve, at most five pairwise disjoint smooth elliptic ruled exceptional divisors.
* [Positive-genus ruled budget](work/ruled-type-iii-budget.md): at pairing twelve, at most 21 pairwise disjoint smooth projective-line-bundle exceptional divisors over curves of arbitrary positive genus.
* [Adjoint conic budget](work/adjoint-conic-budget.md): a positive charge for disjoint smooth rational conic divisors with at most seven ordinary reducible fibers; at pairing twelve the two-fiber class has at most two members.
* [Conic cotangent transform](work/conic-type-iii-transform.md): the reflexive transform retains an unfavorable singular-fiber term that node-supported repairs cannot remove.
* [Balanced conic surface](work/balanced-conic-surface.md): explicit very ample surfaces make the general weighted charge tend to zero; their local Calabi–Yau contractions are nonprimitive.
* [Intersecting type-III extraction](work/intersecting-type-iii-extraction.md): a common birational face admits bounded coloring and transferred charge bounds; no such coloring bound holds for the full global divisor graph.
* [Compact conic anticanonical obstruction](work/compact-conic-anticanonical-obstruction.md): actual compact primitive eight-fiber divisors have nonsemiample anticanonical class or arbitrarily large first pencil multiple, at fixed ambient Hodge and polarization data.
* [Rational conic mixed Hodge structure](work/rational-conic-mixed-hodge.md): the number of reducible fibers appears in weight two of the singular target, not as a bound by the source's complex moduli; an actual compact primitive example has twenty-two fibers.
* [Abelian-null conic restriction](work/abelian-null-conic-restriction.md): a rational primitive conic divisor horizontal to an abelian-surface fibration has at least eight reducible fibers; the threshold case forces an anticanonical pencil.
* [Split conic completion](work/split-conic-completion-bound.md): infinity smoothness bounds the stated split quartic completion by sixteen reducible fibers, with a smooth compact sharp example whose contraction primitivity is not established.
* [Elliptic ADE budget](work/elliptic-ade-budget.md): at pairing twelve, at most five independent rays in the specified intersecting smooth elliptic configurations.
* [Nonnormal type-III budget](work/nonnormal-type-iii-budget.md): a combined charge for the rational and unramified elliptic normalization cases.
* [Small-ray obstruction](work/small-ray-chern-obstruction.md): exceptional bundle modifications have the wrong Chern sign, and a fixed polarized Schoen threefold has infinitely many individually contractible disjoint small curves.
* [Schoen small transition](work/schoen-small-transition.md): every small contraction on the general original model is a section grid; its smoothings have Hodge sum at most eighty-five, while all primitive small contractions are nonsmoothable.
* [Small-face factorization obstruction](work/small-face-factorization-obstruction.md): a smoothable four-node rank-three contraction has no smoothable proper sub-contraction, even after flops over its target.
* [Small-face circuit](work/small-face-circuit.md): bounded circuit support gives a conditional rank estimate; formal arbitrary-rank circuits remain geometrically unrealized.
* [Embedded node budget](work/embedded-node-budget.md): an ambient Chern identity counts exceptional curves; a one-dimensional relation space forces all nodes into one anticanonical-map fiber.
* [Complete-intersection node circuit](work/complete-intersection-node-circuit.md): a global complete-intersection node scheme in a quintic has one of three degree types and only two-curve circuits, even when the full relation space is large.
* [Gorenstein node circuit](work/gorenstein-node-circuit.md): an entire arithmetically Gorenstein node scheme in a projectively small-resolvable quintic has rank one and at most fifty nodes, sharply realized by the determinantal quintic.
* [Two-plane circuit model](work/two-plane-circuit-model.md): a compact thirty-one-node quintic resolution has two independent exceptional classes, circuits of size two and three, and very ample Chern pairing ninety-eight.
* [Reflexive polarization obstruction](work/reflexive-polarization-obstruction.md): a prescribed ample class cannot cross a nodal smoothing through a flat family of rank-one reflexive sheaves.
* [Semistable abelian budget](work/semistable-abelian-budget.md): the critical-curve Chern identity, explicit Picard bound, and very ample Chern floor sixteen on an original semistable abelian-surface fibration.
* [Critical locus budget](work/critical-locus-budget.md): original-model bounds $\rho\le5c_2H+13$ for every abelian-surface fibration, allowing arbitrary singular and nonreduced fibers.
* [Toric Chern rank](work/toric-chern-rank.md): the bound $\rho\le c_2H$ for generic Batyrev MPCP hypersurfaces.
* [Nef lattice budget](work/nef-lattice-budget.md): the exact cone-index bound and why fixed-variety finiteness is not a uniform rank theorem.
* [Cubic lattice obstruction](work/cubic-lattice-obstruction.md): arbitrary-rank data saturate the cone-index bound while satisfying full Riemann–Roch, Hodge signature, and smooth almost-complex realization; no projective Calabi–Yau realization is claimed.
* [Elliptic null contraction](work/elliptic-null-bound.md): explicit Hodge bounds for a semiample numerical-dimension-two Chern-null divisor.
* [Heisenberg polarization](work/heisenberg-chern.md): primitive very ample pairing twelve and unbounded degree on a fixed threefold of Hodge pair $(4,0)$.
* [Heisenberg degree congruence](work/heisenberg-progression.md): every ample pairing-twelve divisor on that model has cube $18m^3-12$, excluding the partner's proposed degree progression.
* [Heisenberg minimum](work/heisenberg-minimum.md): an explicit equivariant theta bundle realizes the exact minimum Chern pairing eight on the same model.
* [Cyclic quotient minimum](work/classification-minimum.md): exact very ample Chern minimum eighteen on all four cyclic Beauville quotients; [Klein minimum](work/klein-chern.md) proves the sharp value eighty-four on the simply connected Klein resolution.
* [Polarized quotient neck](work/polarized-neck.md): the integral neck-scale constraint and a conditional count of separated curvature caps.
* [Small Chern polarization](work/small-chern-polarization.md): synthesis of the fixed-pairing construction and remaining rank question.
* [Canonical surface](work/small-chern-surface.md): simply connected canonical surfaces with the pairing-twelve section invariants in unbounded degree.
* [Surface extension](work/small-chern-extension.md): a sharp Chern threshold of eighty for Calabi–Yau sections in the simple bidouble-cover class.
* [Complete-intersection extension](work/complete-intersection-extension.md): any smooth ample ordinary complete-intersection surface forces its Calabi–Yau extension into nine deformation families, with Hodge sum at most 150.
* [Pfaffian extension](work/pfaffian-extension.md): a rank-one Calabi–Yau with an ample arithmetically Gorenstein non-complete-intersection surface in $\mathbf P^5$ belongs to three formats, with Hodge pairs $(1,61)$, $(1,50)$, or $(1,59)$.
* [Ample fourfold extension](work/ample-fourfold-extension.md): every normal nonconical ample fourfold extension is canonical Gorenstein Fano; BAB gives absolute degree and deformation bounds without a Picard-rank assumption.
* [Nef and big fourfold extension](work/nef-big-fourfold-extension.md): the cone-or-Fano alternative and Hodge bound persist when both the ambient divisor and its restriction are only nef and big.
* [Crepant bounded family](work/crepant-bounded-family.md): bounded nef volume gives finitely many crepant Hodge diamonds; a separate threefold comparison bounds every crepant resolution by any ordinary resolution of its canonical target.
* [Ample bundle zero locus](work/ample-bundle-zero-locus-bound.md): a regular-section presentation by an ample bundle of bounded rank is algebraically bounded, including nonsplit bundles; ambient Fano adjunction and a degree bound follow automatically.
* [Ample bundle Picard bound](work/ample-bundle-picard-bound.md): the sharp bound $h^{1,1}\le16$ holds in every presenting rank; the full $h^{1,1}\ge2$ subfamily is algebraically bounded.
* [Projective ample bundle splitting](work/projective-ample-bundle-splitting.md): over $\mathbf P^n$, nefness of $E(-1)$ yields splitting and the five ordinary complete-intersection families; the new comparison proves that nefness for $n\ge10$.
* [Ample bundle minimal-lift comparison](work/ample-bundle-minimal-lift-comparison.md): normalized nefness holds for Picard-one Fano ambient dimension at least eleven; the entire projective-space ample-bundle subclass is bounded in arbitrary rank.
* [Quadric ample-bundle degree bound](work/quadric-ample-bundle-degree-bound.md): the entire quadric subclass is bounded in arbitrary rank, with hyperplane degree at most twenty-six in ambient dimension at least eleven.
* [Ample bundle minimal-length reduction](work/ample-bundle-minimal-length-reduction.md): equality of minimal free rational length with bundle rank reduces the presentation to an anticanonical divisor in a smooth Fano fourfold.
* [Excess-one fiber exclusion](work/ample-bundle-excess-one-fiber.md): in ambient dimension at least eleven and minimal free length one above rank, the second projective-bundle contraction must be divisorial.
* [Mukai split bundle reduction](work/mukai-split-bundle-rank-reduction.md): the excess-one split presentation deforms to an anticanonical divisor in a smooth Fano fourfold, giving a bound independent of presenting rank.
* [Exceptional relative degree](work/ample-bundle-exceptional-degree.md): an excess-one exceptional divisor of arbitrary relative degree has intersection minus one with every general minimal lift, while those lifts miss its singular locus.
* [Excess-one linear fiber](work/ample-bundle-excess-one-linear-fiber.md): polarized projective-space restrictions close all general fiber dimensions except a nonsmooth fiber of dimension two above bundle rank.
* [Del Pezzo fiber normalization](work/ample-bundle-del-pezzo-fiber-normalization.md): the remaining excess-one general fiber is a normal geometrically integral polarized del Pezzo variety of delta genus one.
* [Del Pezzo weighted model](work/ample-bundle-del-pezzo-weighted-model.md): the precise ladder and section-ring hypotheses give weighted low-degree models without assuming canonical singularities.
* [Del Pezzo polarized plane](work/ample-bundle-del-pezzo-plane.md): high-dimensional polarized planes force splitting and close algebraic boundedness of the entire excess-one branch in arbitrary rank.
* [Excess-two general-fiber exclusion](work/excess-two-general-fiber-exclusion.md): normalized fibers of the second contraction reduce its possible fiber-type geometry to maximal fiber dimension.
* [Excess-two large-fiber exclusion](work/excess-two-large-fiber-exclusion.md): the maximal fiber also contradicts the determinant, so the second contraction is birational in ambient dimension at least eleven.
* [Del Pezzo nef excess-two bound](work/del-pezzo-nef-excess-two-bound.md): when the ambient index equals the minimal free length, the normalized nef branch has restricted primitive degree at most 124 and is algebraically bounded.
* [Primitive surface host](work/primitive-surface-host.md): a primitive smooth section with the specified Fano threefold host has $c_2L\le192$, improving sharply to $92$ for a smooth rank-one host.
* [Abelian quotient Hilbert bound](work/abelian-quotient-hilbert-bound.md): strict canonical rank-one abelian quotients have bounded primitive Hilbert data; every smooth projective crepant resolution of a volume-preserving abelian threefold quotient has a coarse uniform Hodge bound.
* [Quadratic smoothing obstruction](work/quadratic-smoothing-obstruction.md): locally factorial primitive rank-one quadratic Gorenstein threefolds have unbounded Hilbert data and moduli, but their two general K3-cone singularities cannot be smoothed.
* [Gorenstein Hilbert obstruction](work/gorenstein-hilbert-obstruction.md): even quadratic Gröbner and Koszul conditions allow unbounded primitive singular presentations; an explicit local deformation obstruction and a conormal-module criterion retain the missing smoothness input.
* [Symmetric determinantal primitive class](work/symmetric-determinantal-primitive.md): arbitrary-size positive-degree split symmetric rank loci with smooth primitive Calabi–Yau threefold output reduce to the Reye family with Hodge pair $(1,26)$.
* [Nonnegative matrix bound](work/nonnegative-matrix-bound.md): constant elimination and adjunction reduce arbitrary-size split symmetric and alternating nonnegative-degree rank loci to nine smooth families, with Hodge sum at most $102$.
* [Persistent Picard extension](work/persistent-picard-extension.md): stability of a finite map forces persistent Picard classes and obstructs special as well as general rank-one Calabi–Yau hyperplane extensions; sufficiently positive bidouble covers admit no such ample-divisor extension.
* [Small Chern quotient](work/small-chern-quotient.md): ordinary complete-intersection restrictions and the Gross–Popescu floor; [Schoen quotient](work/schoen-quotient-chern-floor.md) gives a separate elliptic-curve floor.
* [Birational route](work/birational-route.md): exact transition loss and terminal obstruction.
* [Primitive transition](work/primitive-transition.md): nondecreasing primitive small transitions and broad type-II and type-III classes.
* [Rational-conic transfer obstruction](work/rational-conic-transfer-obstruction.md): source deformations retain the exceptional conic family, while a component flop makes the marked divisor nonprojective.
* [Bounded source](work/small-source.md): rank-two families have at most two primitive-small smoothing Hodge pairs; vertical contractions and a movable-divisor certificate.
* [Small smoothing deformation class](work/small-smoothing-class.md): finite generic automorphism orbits of small faces give finitely many smooth successor deformation classes across a source family, including nonprimitive contractions.
* [Small deformation closure](work/small-deformation-closure.md): a very general local representative captures all small-successor classes of the entire source deformation class; the cone conjecture at every reached class gives finite forward transition closure.
* [Schoen deformation successor](work/schoen-deformation-successor.md): local completeness extends the exact grid Hodge list to the entire Schoen deformation class, giving exactly thirty-six possible pairs and sharp Hodge-sum bound eighty-five.
* [Schoen forward small closure](work/schoen-forward-small-closure.md): every forward small-transition descendant lies in an explicit del Pezzo-product or double-cover family, with sharp Hodge-sum bound 130 and 43 descendant Hodge pairs.
* [Double-cover small terminal](work/double-cover-small-terminal.md): the full deformation class of the indicated double cover of a projective-line–del-Pezzo product has no small contraction.
* [Bounded rank-one target](work/bounded-small-target.md): effective base-point-freeness upgrades the rank-two source result to algebraic boundedness of its smooth successors.
* [Cartier descent](work/cartier-descent.md): consecutive base-point-free powers remove the descent multiplier; [integral transition](work/integral-small-transition.md) gives a cohomological proof and a smaller embedding multiple.
* [Construction route](work/construction-route.md): fiber products, cyclic covers, and product quotients.
* [Determinantal reflection](work/determinantal-reflection.md): the full pure tautological determinantal threefold class has only Hodge pairs $(2,52)$ and $(2,34)$.
* [Scroll obstruction](work/scroll-obstruction.md): fixed branch components and normalization at large twist.
* [Log gluing](work/log-gluing.md): normal-bundle matching forces a weak Fano complement and bounds the twisting parameter.
* [Logarithmic degeneration budget](work/log-chern-degeneration.md): nonnegative component charges and a double-surface bound in semistable models with the stated polarization hypotheses.
* [Toric Hodge localization](work/toric-log-hodge-localization.md): exact dual-complex correction and cancellation of graph-shaped zero-charge toric clusters.
* [Toric curve charge](work/toric-curve-charge.md): actual Chern-cycle representatives bound genus and individual logarithmic Hodge cohomology for disjoint boundary-curve blowups, independently of toric fan size.
* [Positive interface](work/positive-interface-cohomology.md): residue and normalization bounds for cohomology on the union of positive components.
* [Toric dual forest](work/toric-dual-forest-bound.md): a conditional complement calculation; the original boundary-blowup component class cannot realize its forest hypothesis with projective strict Calabi–Yau nearby fiber.
* [Forest degeneration bound](work/forest-degeneration-bound.md): retained conditional estimates with empty geometric hypotheses, superseded as an applicable bound by the boundary-balance obstruction.
* [Boundary balance cycle](work/boundary-balance-cycle.md): every positive vertex in the original component class has at least two positive incidences; this corrects the earlier forest application and forces an exact Euler formula.
* [Subdivided interface bound](work/subdivided-interface-bound.md): a coherent degree-two semistable modification bounds the positive-union cohomology without a forest assumption; twisted cohomology of the toric complement remains.
* [Twisted complement reduction](work/twisted-complement-reduction.md): exact Fox-nullity and Alexander-module formulas, with a conditional bound by spatial-graph tunnel number.
* [Localization rank obstruction](work/localization-rank-obstruction.md): at fixed charge, Hodge boundedness is equivalent to bounded actual twisted correction; localization removes at most $c$ dimensions after the boundary-section refinement.
* [Boundary section rank](work/boundary-section-rank.md): injective corner evaluation gives $h^0(P',\bigwedge^pE')\le2b_0(P')\le c$ for $p=1,2$.
* [Toric supported real lift](work/toric-supported-real-lift.md): nearby-cycle weights supply the rational structure needed for Hodge index, bounding geometrically real cup-zero supported subspaces by $2b_0(P')+1$.
* [Separating surface charge](work/separating-surface-charge.md): separator defect is at most $2b_0(P')+1\le c+1$; for connected positive union the square-knot sequence has at most three blocks.
* [Domination and cup obstruction](work/domination-cup-obstruction.md): nonzero-degree maps transfer the projective cup-zero obstruction to prime hyperbolic knot exteriors, including irreducible integral rank-three systems with fixed image and peripheral data.
* [Polarized cup rank](work/polarized-cup-rank.md): the actual polarized cup operator has nullity between $u$ and $u+1$; ordinary cup vanishing bounds the full correction, while an unbounded negative index remains possible.
* [Negative cup mapping torus](work/negative-cup-mapping-torus.md): actual homology solid tori with a fixed order-six integral local system have unbounded negative-definite cup rank and no nonzero cup-zero subspace.
* [Cremona pentagon interface](work/cremona-pentagon-interface.md): two different toric blowdowns realize matched normals, charge two per component, and order-six boundary transport in an actual projective interface, with a remaining global kernel obstruction.
* [Peripheral residue polarization](work/peripheral-residue-polarization.md): naturality bounds the supported kernel by the relative-to-ordinary kernel; rational toric-link residues rule out the order-six negative-cup candidate and sharpen earlier knot bounds independently of charge.
* [Pentagon polarization obstruction](work/pentagon-polarization-obstruction.md): the pentagon's vanishing logarithmic surface cohomology forces zero meridian period and excludes all positive-genus mapping-torus candidates under the actual toric-link comparison.
* [Pentagon completion obstruction](work/pentagon-completion-obstruction.md): the original pair and its single-center endpoint repair cannot be completed within the specified component class.
* [Pentagon protected corner](work/pentagon-protected-corner.md): an untouched negative section and adjacent fiber exclude the two-center repair and every allowed further modification in its parameter range.
* [Pentagon nef residual obstruction](work/pentagon-nef-residual-obstruction.md): persistent nef endpoint normals close the remaining parameters; every fixed-predecessor, shared-section-preserving modification of the Cremona pair is excluded.
* [Toroidal pentagon repair](work/toroidal-pentagon-repair.md): boundary-stratum blowups repair both bad faces without changing logarithmic Chern charge, but the chosen new partner has another nef-endpoint obstruction.
* [Sequential corner repair](work/sequential-corner-repair.md): two successive intersecting-center blowups realize an actual opposite normal and common ample polarization, with charge seven in an explicit choice; global completion remains open.
* [Anticanonical pentagon completion](work/anticanonical-pentagon-completion.md): an explicit eight-component projective semistable degeneration preserves the exact parameter-one interface and carries a global ample extension.
* [Pentagon cubic invariant](work/pentagon-cubic-completion-invariant.md): semismall weak Lefschetz and Chern computation give smooth-fibre Hodge pair $(6,48)$ and a very ample divisor of degree $99$ and Chern pairing $114$.
* [Cremona cubic crepant repair](work/cremona-cubic-crepant-repair.md): two explicit blowups resolve the parameter-two cubic's rational curve of transverse $A_2$ singularities; boundary-compatible semistable completion remains separate.
* [Cremona crepant cubic invariant](work/cremona-crepant-cubic-invariant.md): both ambient blowups give resolved Euler characteristic minus sixty; the individual Hodge numbers remain undetermined.
* [Cremona normal parameter bound](work/cremona-normal-parameter-bound.md): every possible smooth projective Calabi–Yau birational model in the split cubic family has parameter between minus two and three.
* [Cremona terminal parameter](work/cremona-terminal-parameter.md): the parameter-three endpoint has an explicit crepant resolution with Euler characteristic minus thirty-six.
* [Cremona section killing](work/cremona-section-killing.md): an allowed conic blowup kills the compatible logarithmic section while preserving the chosen interface and projectivity, but creates new boundary-normal obstructions.
* [Finite affine holonomy](work/finite-affine-holonomy.md): finite global linear holonomy in standard toric Gross–Siebert data removes the discriminant and gives a finite torus cover; a finite-order coarse boundary product need not be finite global holonomy.
* [Toric supported Chern annihilator](work/toric-supported-chern-annihilator.md): the actual supported image lies in $c_2^\perp$, forcing a nonzero interface remainder but no negative-rank bound.
* [Monodromy weight plateau](work/monodromy-weight-plateau.md): degree-two specialization identifies the surviving classes with matched component divisors modulo component relations; middle monodromy does not bound their negative index by itself.
* [Reducible holonomy cup](work/reducible-holonomy-cup.md): invariant real lines, split characters, and integral invariant planes give explicit dimension or signature restrictions, without inferring orthogonality from determinant one.
* [Transvection knot obstruction](work/transvection-knot-obstruction.md): fixed integral image and peripheral monodromy allow unbounded twisted cohomology on actual knot exteriors; no Calabi–Yau realization is claimed.
* [Affine cycle radiance obstruction](work/affine-cycle-radiance-obstruction.md): the square-knot representations cannot occur in the standard affine discriminant-link model; identifying the full degeneration complement with that model remains unproved.
* [Polarized affine knot obstruction](work/polarized-affine-knot-obstruction.md): under the stated polarized affine edge and duality hypotheses, holonomy is irreducible, the discriminant has meridional rank at least four, and a single torus knot is excluded.
* [Logarithmic meridian](work/log-meridian-normal-monodromy.md): normal-bundle transport, a splitting criterion, and projective log Calabi–Yau pairs with fixed charge nine and infinitely many integral meridian types.
* [Cyclic scroll normal obstruction](work/cyclic-scroll-normal-obstruction.md): section-glued cycles of split scroll components cannot have only full-boundary toric vertical neighbors.
* [Degree-two centre normal bundle](work/degree-two-centre-normal.md): degree-two positive components have explicit centre normal bundles and, for nonopposite endpoint rays, split residue transport with a constant cycle charge; no global scroll classification is assumed.
* [Surface blowdown matching](work/surface-blowdown-matching.md): aligned point-blowdown systems must exchange complementary ruling components, excluding two opposite hosts at a nonopposite-endpoint vertex.
* [Elementary-transform interface](work/elementary-transform-interface.md): actual original-class projective interfaces admit arbitrary surface charge with matched normal bundles and a common ample polarization; their remaining boundary is not completed.
* [Ample degree transport](work/ample-degree-transport.md): positive normal coefficients impose a charge bound, while actual fixed-charge interfaces can have unbounded very ample surface degrees.
* [Triple elliptic construction](work/triple-elliptic-budget.md): an explicit projective three-component smoothing with fixed Hodge pair $(19,19)$.
* [Mixed boundary obstruction](work/mixed-boundary-obstruction.md): actual high-genus curves on a negative anticanonical boundary cannot exceed the specified caps' normal budget; split insertions and a single automorphism correction also fail.
* [Mixed boundary topology](work/mixed-boundary-topology.md): the single automorphism correction forces $b_2=0$ on any analytic semistable smoothing, excluding projective nearby fibers as well.
* [Split correction Chern obstruction](work/split-correction-chern-obstruction.md): actual unbounded-genus corrections give conditional $b_2=1$, but incompatible cubic and Chern signs still exclude Kähler nearby fibers.
* [Mixed correction ample bound](work/mixed-correction-ample-bound.md): every centrally projective mixed-cap correction has gluing degree at most five, at most nine centers and total genus at most ten; the actual nontrivial cubic-involution subgroup is excluded entirely.
* [Repeated correction obstruction](work/repeated-correction-obstruction.md): the rank-one nearby cubic/Chern contradiction survives every order and distribution of an equal numerical pair of positive-genus centers.
* [Multicomponent gluing](work/multicomponent-gluing.md): section transport extends the twisting obstruction through arbitrary smooth K3 links.
* [Big cap obstruction](work/big-cap-obstruction.md): a section and volume bound even when the boundary normal is not nef.
* [Cap boundedness](work/cap-boundedness.md): the original smooth caps form a bounded family, excluding an unbounded fixed rational-curve correction.
* [Link projectivity and topology](work/link-topology-projectivity.md): integral normal defects, zero-defect rigidity, and exact smoothing formulas.
* [Link localization](work/link-localization.md): the automatic torus action and the fixed loci carrying the cohomology.
* [Boundary blowup budget](work/link-topology-budget.md): degree and genus control for the explicit boundary-blowup subclass, independent of chain length.
* [Arbitrary link budget](work/link-divisor-budget.md): valuation bounds on fixed curves and isolated points close the Hodge-bound problem for all smooth internal links in the Bini–Favale chain class.
* [Quotient wall budget](work/link-wall-budget.md): the same link bounds from symplectic quotient surfaces and their rational Euler-class jumps.
* [Conic model](work/link-conic-bound.md): a second proof through bounded canonical conics and cohomology of their smooth $K$-equivalent models.

* [Small-ray null-face budget](work/small-ray-null-face-budget.md): the very ample Chern estimate becomes $\rho\le2c+t-b$, exposing the independent small-ray contribution explicitly.
* [Small-ray Perron–Frobenius incidence](work/small-ray-pf-incidence.md): distinct obstructed matrix blocks require linearly independent small rays; block size remains uncontrolled.
* [Small-ray surface incidence](work/small-ray-surface-incidence.md): two incident exceptional primes force normality and bound their intersection-curve multiplicity, without bounding the number of primes.
* [Small-ray star reduction](work/small-ray-star-reduction.md): with at least one smooth incident prime, one actual flop converts the star to disjoint type-II primes and their contraction lowers rank by the number of primes.
* [Small model rank](work/small-model-rank.md): terminalization restores the Picard rank lost at a small target; the stronger very-good-model hypotheses cannot be omitted.
* [Chern-null Hessian transport](work/chern-null-hessian-transport.md): actual divisor-trivial contractions and small smoothings cannot increase Hessian nullity; divisorial loss consumes radical directions.
* [Nodal quintic Hodge monotonicity](work/nodal-quintic-hodge-monotonicity.md): every projectively small-resolvable nodal quintic satisfies $N>5k/2$, $k\le44$, and Hodge sum strictly below $102$.
* [Anticanonical degree-six cover](work/anticanonical-degree-six-cover.md): a smooth Fano fourfold has complete anticanonical map of degree six; fiber length still restricts its whole one-relation node configurations.
* [Birational deformation transport](work/birational-deformation-transport.md): countable dominating graph families carry flop-model and first-small-successor deformation classes to one very general representative.
* [Schoen flop small transition](work/schoen-flop-small-transition.md): arbitrary flops before the first smoothing give exactly $131$ Hodge pairs for the entire initial class, with sharp first-step sum $85$.
* [Del Pezzo section flop](work/del-pezzo-section-flop.md): an actual flop and small Weierstrass transition reach $(2,272)$, beyond the previously classified closure without inserted flops.
* [Plane Weierstrass terminality](work/weierstrass-plane-terminal.md): the entire reached $(2,272)$ deformation class has no projective small contraction or projective flop.
* [Mixed-sign matrix bound](work/mixed-sign-matrix-bound.md): all split symmetric and alternating expected-codimension Calabi–Yau rank loci have degree at most $740$, with no sign or matrix-size restriction.
* [Rank-one ample extension degree](work/rank-one-ample-extension-degree.md): automatic ambient $\mathbf Q$-factoriality gives normal volume at most $1024$ and sharp normal divisibility at most ten in the nonconical branch.
* [Excess-two pseudoindex](work/ample-bundle-excess-two-pseudoindex.md): polarization and ray length retain the distinction between index, pseudoindex, and minimum free length.
* [Maximal fiber section](work/ample-bundle-maximal-fiber-section.md): a maximal-dimensional second-contraction fiber forces primitive minimal-curve degree one.
* [Excess-two linear divisor](work/ample-bundle-excess-two-linear-divisor.md): a polarized four-space in the exceptional fiber forces relative hyperplane degree.
* [Excess-two linear-locus descent](work/excess-two-linear-locus-descent.md): fiberwise linear geometry supplies the descent needed in the higher-degree contraction branch.
* [Excess-two minimal small fiber](work/excess-two-small-contraction-minimal-fiber-exclusion.md): the minimal-dimensional small-fiber case is excluded under the stated higher-degree hypotheses.
* [Excess-two small contraction exclusion](work/excess-two-small-contraction-exclusion.md): joining lines exclude every small second contraction in the higher-degree branch.
* [Excess-two section-zero residual](work/ample-bundle-excess-two-section-zero-residual.md): the remaining presentation has primitive curve degree two, generic splitting $(2,2,1,\ldots,1)$, and a section with a nonempty codimension-at-least-two zero scheme.
* [Excess-two hyperplane smooth fiber](work/ample-bundle-excess-two-hyperplane-smooth-fiber.md): a nowhere-zero section is impossible; any smooth general exceptional fiber must have dimension $n-1$ and meet the section-zero locus in dimension at least three.
* [Normalized Kupka closed form](work/kupka-normalized-closed-form.md): strong–weak period comparison forces irrational ruled weak normalization at elliptic monodromy orders three, four, and six.
* [Zero-residue weak pencil](work/zero-residue-weak-pencil.md): the algebraic weak surface carries a genus-one pencil and has positive restricted normal class.
* [Order-two Riccati holonomy](work/order-two-riccati-holonomy.md): the divergent analytic branch has virtually cyclic holonomy.
* [Isotrivial holonomy boundary](work/isotrivial-holonomy-boundary.md): the smooth embedded relatively minimal rational strong-surface case imposes $b\ge2$.

* [Arbitrary-rank ample-bundle bound](work/ample-bundle-arbitrary-rank-bound.md): algebraic boundedness for the entire specified presentation class; the degree-two residual is closed.
* [Singular exceptional-fiber exclusion](work/excess-two-singular-fiber-exclusion.md): negative-twist sections and an integral spinor obstruction exclude the remaining fiber.
* [Zero-locus fiber bound](work/excess-two-zero-locus-fiber-bound.md): tautological intersection excludes the largest fiber and forces normality in the next dimension.
* [Divisorial fiber polarization](work/excess-two-divisorial-fiber-polarization.md): relative adjunction identifies the projective-space and quadric polarization.
* [Quadric negative section](work/excess-two-quadric-negative-section.md): exact filtering of the smooth-quadric nef-bundle classification.
* [Section-zero singularity](work/ample-bundle-section-zero-singularity.md): the former residual zero scheme has no smooth connected component.
* [Jumping-curve local model](work/jumping-curve-local-nonreduced-model.md): simple curve-wise zeros do not imply a reduced ambient zero scheme.
* [Effective prime and numerical dimension two](work/effective-prime-numerical-dimension-two.md): directed flops give the Euler sign in every positive-restriction invariant-prime branch.
* [Weak ruled nef shift](work/weak-ruled-nef-shift.md): an explicit shift supplies the Euler-sign mechanism on a smooth ruled surface.
* [Bott descent](work/isotrivial-bott-descent.md): the normal connection descends to the pencil base under the stated embedded-surface hypothesis.
* [Canonical projective extension](work/canonical-projective-extension.md): the divergent order-two structure extends to a neighborhood under explicit boundary hypotheses.
* [Integral holonomy character](work/isotrivial-integral-character.md): the complement topology permits nonzero characters at every distinguished multiplicity.
* [Discrete symplectic suspension](work/kupka-discrete-symplectic-suspension.md): a zero-residue local example separates discrete symmetry from an analytic symmetry flow.
* [Normal star reduction](work/normal-star-reduction.md): the actual small-ray reduction permits entirely singular incident type-III primes.
* [Du Val star flop](work/du-val-star-flop.md): plt preservation keeps transformed surfaces normal and Du Val.
* [Canonical null restriction](work/canonical-null-restriction.md): Chern localization transfers restriction and Hessian rank to smaller canonical models.
* [Canonical centre avoidance](work/canonical-centre-avoidance.md): small flops avoiding marked singular points lift and commute with divisorial contraction.
* [Star numerical obstruction](work/small-star-numerical-obstruction.md): cubic, Chern, Riemann–Roch, and Lorentz identities permit arbitrarily large formal stars.
* [Filtered cone smoothing](work/filtered-cone-smoothing.md): a smooth affine filtered model is equivalent to a smooth anticanonical Fano extension.
* [Positive cone weight obstruction](work/cone-positive-weight-obstruction.md): positive-weight vanishing controls smoothability; high powers of a fixed polarization are eventually conically rigid.
* [Rectangular split classification](work/rectangular-split-classification.md): signed ordinary matrices reduce to five complete-intersection types and three higher-Picard formats.
* [Nonsplit Pfaffian bound](work/nonsplit-pfaffian-cohomology-bound.md): every smooth strict Calabi–Yau threefold in projective six-space has Hodge sum at most 188.
* [Higher-corank Steiner obstruction](work/steiner-higher-corank-obstruction.md): the stated corank-five family contains only the zero-parameter Grassmannian section.
* [Nodal double-octic monotonicity](work/nodal-double-octic-hodge-monotonicity.md): every projectively small-resolvable nodal double octic satisfies N > 4k and k ≤ 37.
* [Nodal quadric–quartic monotonicity](work/nodal-quadric-quartic-hodge-monotonicity.md): the specified ambient-node class satisfies N > 2k and k ≤ 35.
* [Schoen block product bridge](work/schoen-block-product-bridge.md): every nearby first successor has genus-one fibrations and a further route to a product family.
* [Genus-one small transition](work/genus-one-small-transition.md): precise descent criterion and an actual transition destroying genus-one fiberedness.
* [Block cubic fibration obstruction](work/block-cubic-fibration-obstruction.md): two classes with Hodge pair (3,56) have different square-zero divisor behavior.

* [Negative-weight extension integration](work/negative-weight-extension-integration.md): cohomological vanishing integrates a weight-minus-one class to an actual canonical Gorenstein Fano extension.
* [Normal-bundle Chern obstruction](work/projective-normal-bundle-chern-obstruction.md): Tonoli's degree-thirteen class has no bundle-zero-locus presentation in any smooth complete-intersection ambient.
* [Pfaffian Fano realization](work/pfaffian-fano-fourfold-realization.md): each smooth standard degree-thirteen Pfaffian representative extends to a smooth Fano fourfold.
* [Equivariant Fano extension](work/equivariant-fano-extension.md): a free quintic quotient has a canonical Fano extension but no smooth ample-bundle presentation, even in rank one.
* [Formal normal-bundle realization](work/normal-bundle-formal-realization.md): explicit obstruction vanishings construct a formal defining bundle and section; algebraization remains separate.
* [Formal root obstruction](work/formal-root-algebraization-obstruction.md): an ample Calabi–Yau embedding can fail effective Lefschetz despite formal line-bundle extension.
* [First-neighborhood obstruction](work/ample-normal-first-neighborhood-obstruction.md): the Atiyah-conormal class gives a necessary normal-bundle extension condition.
* [Serre construction ampleness gap](work/serre-construction-ampleness-gap.md): codimension two in a smooth Fano fivefold supplies a defining bundle, whose ampleness need not follow.
* [Canonical ribbon support](work/canonical-ribbon-fano-support.md): smooth rank-one support of a strict Calabi–Yau ribbon smoothing is Fano, giving seventeen double-cover families.
* [Canonical small-flop lifting](work/canonical-small-flop-lifting.md): arbitrary canonical small flops lift to finite smooth flops while retaining the reduced Picard number.
* [Canonical star reduction](work/canonical-star-reduction.md): the actual one-flop star reduction extends to canonical models without the smooth-surface degree classification.
* [Nef-null support dichotomy](work/null-support-mmp-dichotomy.md): an actual directed program contracts every selected null prime or produces a fibered smooth birational model.
* [Chern-null star selection](work/chern-null-star-selection.md): degree-eight and degree-nine primes are automatically null; numerical dimension one handles every incident prime.
* [Degree-four restriction obstruction](work/degree-four-critical-restriction.md): the remaining positive restriction becomes an explicit square map on sections of a thickened del Pezzo surface.
* [Marked degree-nine flop](work/marked-degree-nine-small-contraction.md): a noncompact toric example changes an exceptional plane to a ruled surface with curve image.
* [Ruled Bott normality](work/ruled-bott-normality.md): the residue class removes blowups and conductor from zero-restriction separatrix closures.
* [Separatrix residue chain](work/ruled-separatrix-residue-chain.md): successive projective algebraizations produce distinct primes with residues j/(j+1).
* [Compact Kupka Euler sign](work/compact-kupka-euler-sign.md): an everywhere-Kupka compact saddle-node forces the effective-prime criterion and nonnegative Euler characteristic.
* [Schoen Serre model](work/schoen-two-block-serre-model.md): an actual family identifies the two-block successor with a complete intersection in a blown-up projective product.
* [Complete intersection to double octic](work/ci-double-octic-transition.md): explicit seven-node and eighty-eight-node transitions reach Hodge pair (1,149).
* [Schoen double-octic path](work/schoen-double-octic-path.md): the enlarged forward closure leaves the birational genus-one-fibered class.
* [Relative elliptic lattice obstruction](work/elliptic-relative-lattice-obstruction.md): the two (3,56) models cannot be birational over their displayed projective-plane fibrations.
* [Nonsplit determinant jet bound](work/nonsplit-determinant-jet-bound.md): fixed-degree determinants bound all symmetric and ordinary square expected-rank presentations.
* [Pfaffian Fano host](work/pfaffian-fano-host-bound.md): an intrinsic larger Fano host bounds higher odd-corank alternating loci under an exact singularity condition.
* [Normal-star smoothing criterion](work/normal-star-smoothing-criterion.md): the canonical target smooths exactly when no degree-nine prime occurs; a rigid projective star is realized.
* [Twelve-node circuit](work/rigid-quotient-node-circuit.md): an actual rank-eleven projective circuit gives Hodge-sum loss ten; the full configuration has loss fifteen.

* [Fano quotient bound](work/fano-quotient-bound.md): Actual finite Fano quotients give a uniform Hodge bound and algebraic boundedness when the fundamental group is finite.
* [Chern-null surface positivity](work/chern-null-surface-positivity.md): Directed canonical flops force DB² ≥ 0 on every D²-null prime and restrict the actual null-prime span.
* [Movable Chern class](work/chern-null-movable-chern.md): On a smooth model, a Chern-null nef class pairs nonnegatively with the Chern degree of every prime on which it is nontrivial.
* [Canonical reflexive Euler obstruction](work/canonical-reflexive-euler.md): The prime-free numerical-dimension-two model is a good model; quotient singularities force coarse Euler characteristic zero in the nonsemiample case.
* [Nef-reduction surface trigger](work/nef-reduction-surface-trigger.md): A square-null prime with nonuniruled normalization forces numerical-dimension-two semiampleness.
* [cDV singular incidence](work/cdv-singular-incidence.md): A small exceptional curve meets at most three singular points over a cDV target; this does not bound ADE rank.
* [Rational ADE projectivity obstruction](work/rational-ade-curve-projectivity-obstruction.md): An actual rank-one quintic quotient with a rational ADE curve has no projective small target; it is outside the nef-nonbig residual.
* [Chern-null face semiampleness](work/chern-null-nef-effectivity-on-abelian-model.md): A big Chern-null nef class makes every rational class in that Chern-null nef face semiample, excluding divisor-trivial quotient stars.
* [Rigid quotient direction bound](work/rigid-quotient-direction-bound.md): At most 2,457 elliptic-derived curves are contracted for any polarization on the original quotient; isogeny pullbacks introduce noncrepant blowups.
* [Eighteen-node circuit](work/rigid-quotient-eighteen-node-circuit.md): An actual projective rank-seventeen circuit smooths to (19,1), with Hodge-sum loss sixteen.
* [Coordinate circuit enumeration](work/coordinate-curve-circuit.py): Exact arithmetic enumerates 603 circuits and certifies eighteen as the largest exposed circuit in the fixed configuration.
* [Normalized Kupka vector field](work/normalized-kupka-vector-field.md): The volume form forces genus at most one; the rational residual has exactly two units of normalized boundary vanishing.
* [Kupka eigenline boundary](work/kupka-eigenline-boundary.md): An exact eigenline formula retains ramification, eigenline collision, and weak-jet corrections at at most two points.
* [Rational separatrix algebraization](work/rational-snc-separatrix-algebraization.md): A specified semidefinite rational curve chain algebraizes the strong separatrix; forcing that configuration remains open.
* [Jet-bundle obstruction cutoff](work/jet-bundle-obstruction-cutoff.md): Uniform cotangent vanishing makes the extension test finite and removes sufficiently negative tangent weights.
* [Conormal syzygy criterion](work/primitive-conormal-syzygy-criterion.md): A finite conormal Betti-tail condition supplies extension obstruction vanishing; a primitive degree-twenty-one example satisfies it.
* [Pfaffian host Cartier intersection](work/pfaffian-host-cartier-intersection.md): Singular Lefschetz forces every effective Cartier divisor on the host to meet the threefold; non-Cartier defects remain.
* [Pfaffian host Mori obstruction](work/pfaffian-host-mori-obstruction.md): The normal corank-five host has no fiber-type canonical-modification escape; birational contractions remain uncontrolled.
* [Reached complete-intersection closure](work/two-block-complete-intersection-closure.md): All forward branches from the reached (3,56) class have exactly six Hodge pairs and sum at most 274.
* [Double-octic complete-intersection closure](work/ci-double-octic-flop-closure.md): Two marked chambers give one abstract model; its entire forward closure consists of the (2,62) and (1,149) classes.
* [Terminal double cover of a blowup](work/double-cover-blowup-terminal.md): The reached (2,132) double-cover deformation class has no projective flop or small transition.
* [Complete-intersection deformation](work/del-pezzo-complete-intersection-deformation.md): The relevant del Pezzo product equation families are locally complete in their Calabi–Yau deformation spaces.
* [Two-block Schoen host](work/schoen-two-block-host.md): Every two-block first successor has a representative from 676 weak Fano host family types, up to at most 65 initial flops.

* [Negative tangent extension obstruction](work/primitive-negative-tangent-extension-obstruction.md): vanishing at weight minus one excludes every canonical Fano extension with normal H^m; the degree-sixteen example is completed in the following batch.

* [Rationally connected quotient](work/rationally-connected-quotient-bound.md): Actual finite uniruled quotients have bounded Hodge sum; the finite-fundamental-group rank-one subclass has bounded primitive degree and Chern pairing.
* [Birational quotient regularization](work/birational-quotient-regularization.md): A finite birational group regularizes on a terminal small model, extending the uniruled-quotient Hodge bound.
* [Finite-cover intersection bound](work/finite-cover-intersection-bound.md): Bounded-degree covers of bounded pairs have finitely many intersection Betti vectors; smooth small resolutions inherit the bound.
* [Tonoli negative tangent vanishing](work/tonoli-degree-sixteen-negative-tangent-vanishing.md): An exact finite-field certificate and characteristic-zero lift give Hodge pair (1,31) and vanishing of the weight-minus-one tangent space.
* [Degree-sixteen simple connectedness](work/degree-sixteen-simply-connectedness.md): The Tonoli members are simply connected with primitive Picard generator and admit no canonical Gorenstein Fano fourfold extension.
* [Negative tangent section bound](work/negative-tangent-section-bound.md): A jet-section estimate forces a weight-minus-one tangent class when the Hodge number exceeds the stated degree-dependent threshold.
* [Negative-weight semiregularity gap](work/negative-weight-semiregularity-gap.md): The punctured-cone de Rham contraction kills the full negative obstruction space, so the usual BTT injectivity argument does not apply.
* [Diagonal positivity obstruction](work/diagonal-positivity-obstruction.md): Nefness on the blown-up diagonal supplies low-twist vanishing; its failure gives a precise curve or cotangent-quotient obstruction.
* [Chern-null flop budget](work/chern-null-flop-budget.md): A detecting prime supplies a weighted flop budget; a smooth prime detects only disjoint ordinary flops, bounded by half its Chern pairing.
* [Canonical augmented irregularity](work/canonical-augmented-irregularity.md): Positive augmented irregularity makes every rational nef divisor semiample, excluding that branch of the canonical residual.
* [Graded one-form connection](work/graded-one-form-connection.md): A numerical-dimension-one nonsemiample nef line bundle has at most one twisted one-form across all positive weights.
* [Quotient-curve Euler defect](work/quotient-curve-euler-defect.md): The exact inertia-cover correction retains unbounded local Euler defects despite a bound on the number of branch points.
* [Movable-curve nonattainment](work/movable-chern-nonattainment.md): A compact example outside the Calabi–Yau setting shows that a rational exposed limiting curve ray need not contain an actual covering family.
* [Simple foliation Euler sign](work/simple-foliation-euler-sign.md): Everywhere simple singularities force nonnegative Euler characteristic in the residual foliation case.
* [Strong boundary kernel](work/strong-boundary-kernel.md): Under the stated full-boundary hypotheses, a nonalgebraized strong separatrix has a positive kernel cycle of arithmetic genus one.
* [Kupka weak-jet balance](work/kupka-weak-jet-balance.md): Exact conductor and conormal corrections constrain the rational fat persistent curve while retaining the unresolved weak-jet sign.
* [Fifty-three-node circuit](work/schoen-fifty-three-node-circuit.md): An actual rank-fifty-two projective circuit smooths (83,2) to (31,3), with Hodge-sum loss fifty-one.
* [Semistable fiber-product loss](work/semistable-fiber-product-cumulative-loss.md): The stated semistable elliptic fiber products have Picard rank at most eighty-four and cumulative positive nodal loss at most eighty-two.
* [Flag tangent closure](work/flag-tangent-schoen-closure.md): The reached triple-trilinear (3,48) branch has exactly two forward deformation classes, despite infinitely many marked chambers.
* [Serre universal cover host](work/serre-universal-cover-host.md): Every canonical two-block model has a degree-at-most-seven projection to a weak Fano threefold with explicit branch cycle.
* [Higher-rank Serre obstruction](work/schoen-higher-rank-serre-obstruction.md): Smooth single incidences in the specified higher-rank Serre family deform to rank two and cannot realize three- or four-block successors.
* [Pfaffian host contraction threshold](work/pfaffian-host-contraction-threshold.md): The normal corank-five host has only the stated low-dimensional contraction centers and threshold between seven and eight.
* [Pfaffian host local polar criterion](work/pfaffian-host-local-polar-criterion.md): Three independent bounded-degree ambient equations at one point suffice for explicit host and threefold degree bounds.
* [Nonsquare determinantal obstruction](work/nonsquare-determinantal-chern-obstruction.md): Residual-rank-one presentations impose Chern divisibility; a particular bicubic embedding admits no ordinary expected-rank presentation.
* [Tonoli computation certificate](work/tonoli-degree-sixteen/README.md): Reproducible Macaulay2 input, full-section-module presentation, exact negative normal-section rank, and lifting checks.

* [Pfaffian host degree bound](work/pfaffian-host-chern-degree-bound.md): Chern identities bound the two remaining host degrees by 24 and 43, completing boundedness for arbitrary nonsplit symmetric and alternating expected-rank presentations.
* [Nonsquare host Chern gap](work/nonsquare-host-chern-gap.md): Fixed residual ranks differing by one or two give bounded presentation classes; the residual ranks and larger differences remain uncontrolled.
* [Purely nonsymplectic quotient residual](work/pure-nonsymplectic-quotient-residual.md): A nonuniruled quotient with faithful volume character has one of eight orders and eight necessary terminal baskets; invariant cohomology remains unbounded by this argument.
* [Exact quotient-basket enumeration](work/pure-quotient-basket.py): Rational arithmetic enumerates eleven charge solutions and filters them to the eight necessary cyclic baskets.
* [Volume-character quotient bound](work/volume-character-quotient-bound.md): Equivariant resolution of the symplectic kernel bounds the character order by twelve in every nonuniruled finite regular quotient and gives global index dividing 120.
* [Small-transition cumulative loss](work/cdv-small-transition-loss.md): Every actual small smoothing increases the complex-moduli number; total positive Hodge-sum loss along any forward chain is at most initial Picard rank minus two.
* [cDV root and Milnor bound](work/cdv-root-milnor-bound.md): An actual local deformation proves the Milnor number is at least the square of the number of exceptional components; only nodes and ordinary-triple suspensions contribute positive local loss.
* [Negative-direction integration criterion](work/negative-direction-dimension-criterion.md): More weight-minus-one and weight-minus-two directions than low-weight obstructions force a canonical Fano extension with normal bundle H or 2H.
* [Negative-weight section count](work/negative-weight-section-count.md): A restriction count gives an explicit large-degree Hodge inequality, retaining the primitive Chern pairing and twisted cotangent sections.
* [Canonical-surface negative tangent bound](work/canonical-surface-negative-tangent-bound.md): For a primitive very ample Picard generator, nonzero weight-minus-m tangent cohomology forces c2H at least (m−1)H³ for m equal to two, three, or four.
* [Canonical Hessian radical vanishing](work/canonical-radical-vanishing.md): On the specified prime-free cohomologically 1-ample residual, the entire radical cubic vanishes; a simply connected smooth crepant source also gives Chern vanishing.
* [Canonical radical Euler cone](work/canonical-radical-euler-cone.md): Under weaker hypotheses, Riemann–Roch and 1-ampleness constrain effective support and factor the nonzero radical cubic as a linear form times a semidefinite quadratic form.
* [Du Val null-flop budget](work/du-val-null-flop-budget.md): A normal Du Val detecting prime gives a weighted bound by half its Chern pairing, with weight n+1 for a curve meeting an A_n endpoint.
* [Ordinary-flop witness obstruction](work/ordinary-flop-smooth-witness.md): An exact smooth-witness criterion and a compact ordinary flop show that a negative normal prime need not exist; the example is outside the full Chern-null residual.
* [Canonical boundary movable class](work/canonical-boundary-movable-class.md): Absence of nef-trivial prime divisors makes the mixed curve class DH interior movable on the stated numerical-dimension-two residual.
* [Canonical boundary tangent stability](work/canonical-boundary-tangent-stability.md): Augmented irregularity zero gives stability of all symmetric tangent and cotangent powers for that interior movable class.
* [Null rational ruling conductor](work/null-rational-ruling-conductor.md): An actual one-parameter null rational ruling must sweep a nonnormal prime with conductor degree two.
* [Graded differential cohomology](work/graded-differential-cohomology.md): Positive twisted two-forms have total dimension at most two; equality removes the point defect, but exact cohomological cancellations still allow a negative Euler sign.
* [Graded two-form splitting](work/graded-two-form-splitting.md): Equality in the two-form bound splits the foliation tangent sheaf and forces rational generic Kupka normalization with normalized divisor 2p.
* [Immersed boundary Euler sign](work/immersed-boundary-euler-sign.md): A globally immersed smooth invariant-prime normalization with the stated full semidefinite rational boundary forces nonnegative Euler characteristic.
* [Weighted-star algebraization](work/weighted-star-separatrix-algebraization.md): A cyclic cover proves algebraization or nef dimension at most two for the specified genus-one stars, including affine D4, without weighted normal-bundle torsion.
* [Weighted D4 Picard obstruction](work/weighted-d4-nef-picard-obstruction.md): A projective nef example retains an additive Picard obstruction, preventing an automatic weighted normal-bundle torsion claim.
* [Multilinear Schoen closure](work/multilinear-schoen-closure.md): The actually reached (5,45) class has exactly three forward deformation classes, including (4,68) and (3,115), with nonprimitive contractions included.
* [Mixed tangent–split closure](work/mixed-tangent-split-closure.md): The actually reached (3,51) class has seven Hodge pairs and seven to nine deformation classes, reaching the weighted sextic (1,103).
* [Three-block flag host](work/schoen-three-block-flag-host.md): An actual 54-node incidence contraction has explicit lattice invariants; selected Schoen identifications are excluded and general reachability remains open.

No unrestricted proof or counterexample has been established. Owner resumed the goal after the twenty-fifth natural batch; the twenty-sixth batch is recorded below.

* [Birational volume character](work/birational-volume-character-bound.md): terminal Riemann–Roch extends the nine permitted character orders to every finite birational action with nonuniruled quotient; the other orders enter the completed Hodge-bounded quotient class.
* [Nonsquare adjacent rank bound](work/nonsquare-adjacent-rank-bound.md): residual rank gaps one and two force smaller rank at most eight, completing boundedness of both entire nonsplit presentation classes.
* [Nonsquare rank-gap constraint](work/nonsquare-rank-gap-constraint.md): all positive gaps satisfy $a<100(b-a)^2$; growing smaller rank forces Chern ratios $c_2H/H^3\to2$ and $e/H^3\to-8/3$.
* [Tensor normal rank reduction](work/tensor-normal-rank-reduction.md): Euclidean bundle reduction loses the ambient normal presentation; an actual tensor countermodel and a rational-curve criterion locate the missing input.
* [Split foliation Euler sign](work/split-foliation-euler-sign.md): a nef tautological incidence curve gives the Euler sign for canonical split foliations; the full two-form equality residual has $e\ge2$.
* [Weighted obstruction criterion](work/weighted-obstruction-duality-model.md): $v_2>b_4$ integrates an extension with normal $2H$, so primitive rank-one degree above $128$ forces $v_2\le b_4$; abstract duality and potential conditions give no stronger existence test.
* [Hyperplane obstruction restriction](work/hyperplane-obstruction-restriction-gap.md): marking the canonical hyperplane retains every negative obstruction group; multiplication surjections alone do not remove higher equations.
* [Canonical surface variation](work/canonical-surface-maximal-variation.md): an unconditional determinant section bound and Cayley–Bacharach limit are separated from stronger estimates requiring explicit restriction vanishings.
* [Ordinary-triple global obstruction](work/ordinary-triple-global-obstruction.md): factorial fiber products, specified free six-cusp quotients, and factorized double covers exclude three proposed isolated positive-loss constructions.
* [Radical line cohomology](work/radical-line-cohomology-obstruction.md): twisted symmetric tensor sections vanish in the canonical radical residual, but a specified smooth example shows why downstream numerical and stability properties alone do not force middle cohomology to vanish.
* [Conductor deformation line](work/conductor-gluing-deformation-line.md): the Cartier Calabi–Yau normal identity closes clean ruled gluing cases; singular fibers admit a projective infinite-gluing model satisfying the first-order identity.
* [Serre chain product reduction](work/serre-chain-product-reduction.md): the natural two-incidence chain with uncoupled end sections is an anticanonical blown-up del Pezzo product and cannot realize the intended three/four-block successor.
* [Schoen flag-host exclusion](work/schoen-flag-host-exclusion.md): CICY 6013 is excluded as every first small successor of the Schoen class, including arbitrary prior deformation and flops.
* [CICY 6013 integral Picard lattice](work/cicy6013-integral-picard.md): integral weak Lefschetz saturates the marked Picard lattice used by the flag-host exclusion.
* [Three-block exact invariant](work/schoen-three-block-invariant.py): standalone exact enumeration of all thirty-one candidate blocks and the mod-five cubic/Chern certificate.
* [Nodal quintic-host branch](work/nodal-quintic-host-small-branch.md): an actual $(3,46)$ Schoen successor has new 83-node and 57-node walls, and its double-cover branch has exactly three deformation classes.
* [Radical twist acyclicity](work/radical-twist-acyclicity.md): effective square-null divisors are rigid with finite independent prime support; fixed radical offsets have asymptotic scalar and reflexive one-form acyclicity, and the exceptional support cycle annihilates the radical.

* [Actual null-curve constraint](work/actual-null-curve-constraints.md): Actual D-null curves annihilate the Hessian radical and have arithmetic genus at most one; closed limiting Mori faces are not thereby controlled.
* [Terminal nonnodal budget](work/cdv-terminal-nonnodal-budget.md): A terminal Hodge bound controls all nonnodal exceptional components and Milnor numbers; any remaining unbounded starting rank must come from cumulative nodal span.
* [Foliation Chern equality](work/foliation-chern-equality-splitting.md): In the stated simply connected nonabundant residual, zero tangent second-Chern pairing, splitting, and nef dual are equivalent; equality gives positive Euler characteristic.
* [Incidence kernel isotropy](work/incidence-kernel-isotropy.md): Canonical locally free foliation tangent sheaves give nonnegative Euler characteristic without a nef-dual or splitting hypothesis; the nonfree punctual correction remains.
* [Negative bracket multiplication kernel](work/negative-bracket-multiplication-kernel.md): The actual primary obstruction sends the weight-two multiplication kernel into the weight-four kernel, yielding a scoped extension criterion and restriction vanishing.
* [Primitive nonsquare flat factor](work/nonsquare-primitive-flat-factor-bound.md): Under the primitive Picard-rank-one and embedding assumptions, residual ranks satisfy b<100a(a+1) for a≥3; the formerly residual a=2 branch is closed by the two Segre notes below.
* [Ordinary host component](work/ordinary-host-component-reduction.md): A unique maximal-minor host component and intrinsic Fitting locus reduce presentation boundedness to a bounded-degree host problem; the higher-gap Chern term remains uncontrolled.
* [Primitive elementary-transform restriction](work/primitive-elementary-transform-restriction.md): A stable elementary transform proves tangent restriction vanishing on every primitive hyperplane under the stated Chern inequality and gives low-charge section and Hodge estimates.
* [Pure quotient deformation character](work/pure-quotient-deformation-character.md): For a regular purely nonsymplectic nonuniruled quotient, h21≤12u+ρ in terms of the invariant deformation dimension u; no uniform bound on u follows.
* [Quintic del Pezzo small closure](work/quintic-del-pezzo-ci-small-closure.md): The reached (2,47) complete-intersection class has exactly two forward deformation classes, with double V5 of Hodge pair (1,101) as its only successor.
* [Stable-bundle section phase](work/stable-bundle-section-phase.md): The reached (3,46) section phase has the return five-node wall and the Weierstrass wall leading to (2,272); its entire rank-three chamber graph remains open.
* [Stable quartic-cover closure](work/stable-quartic-cover-closure.md): The reached (2,66) genus-one complete intersection is terminal, and the reached quartic-cover branch has exactly three deformation classes; two later partial-contraction phases remain open.
* [Toric prism candidate](work/toric-prism-ordinary-triple-candidate.md): Historical proposal for (95,3)→(93,4), now completed by the transition proof and coherent fan certificate below.
* [Prism lattice enumeration](work/prism-ordinary-triple-polytope.sage): The retained Sage calculation enumerates the candidate polytope and polar; it does not certify the global transition.
* [Uniform radical acyclicity](work/uniform-radical-acyclicity-lead.md): A complete polynomial null-twist module argument gives linear cohomology thresholds on the fixed canonical residual; the constants do not bound radical dimension.

* [Nonsquare Segre equality obstruction](work/nonsquare-segre-equality-obstruction.md): Conormal first-cohomology vanishing excludes the positive third-Chern branch of the primitive residual-rank-two presentation.
* [Nonsquare zero Segre exclusion](work/nonsquare-zero-segre-exclusion.md): A rank-two generated quotient and line-family classification exclude the other large-rank branch, giving b≤599 and degree≤7211 in the stated primitive presentation class.
* [Toric ordinary-triple transition](work/toric-prism-ordinary-triple-transition.md): An actual projective one-point transition (95,3)→(93,4) makes the coefficient two in the node-free weighted Hodge monotonicity sharp.
* [Toric coherent fan](work/toric-prism-coherent-fan.md): An exact projective partial fan and small resolution complete the compact ordinary-triple construction.
* [Fan computation](work/prism-ordinary-triple-fan.sage) and [exact fan certificate](work/prism-ordinary-triple-fan-certificate.json): Rational support heights, maximal cones, and smoothness indices for the 119-ray construction.
* [Rank-one incoming small bound](work/rank-one-incoming-small-bound.md): A finite set of primitive degree/Chern pairs at rank-one smoothing endpoints bounds Hodge pairs of all immediate projective small-resolution predecessors.
* [Stable quartic one-curve phase](work/stable-quartic-one-curve-phase.md): The single-curve flop has an exact nef cone and only a nonsmoothable return small wall.
* [Stable quartic section phase](work/stable-quartic-section-phase.md): The two-curve flop has an exact section-phase nef cone and reaches a new (2,47) class distinct from the earlier complete intersection; that endpoint's closure remains open.
* [Null-prime wall elimination](work/null-prime-wall-elimination.md): A nef correction removes all square-null primes, preserves Hessian rank, and bounds the total downstairs-null twisted one- and two-form sections by two each and three together.
* [Closed divisor null face](work/closed-divisor-null-face.md): The pseudoeffective divisor null face is the sum of its movable part and finite prime cone and lies in the nef-ray-plus-radical space; the closed curve face remains uncontrolled.
* [Reflexive incidence correction](work/reflexive-incidence-euler-correction.md): The exact Euler formula retains a determinant pullback defect; a canonical pinch point disproves the proposed local removal of that defect.
* [Reflexive projectivization Segre formula](work/reflexive-projectivization-segre.md): The integral local-complete-intersection projectivization gives the positive embedded-length Chern correction, without an Euler sign.
* [Serre instability null divisor](work/serre-instability-null-divisor.md): An unstable persistent-curve Serre target forces an effective null divisor containing the curve; absence of such primes forces semistability of that target.
* [Foliation destabilizer budget](work/foliation-boundary-hn-budget.md): The exact curve and punctual budgets exclude the unstable nonfree case at very ample tangent second-Chern pairing one.
* [Hyperplane splitting locus](work/hyperplane-splitting-locus.md): Primitive hyperplanes have a finite smooth weight-two splitting locus and no higher-weight multiplication kernel in the stated range.
* [Primitive universal extension obstruction](work/primitive-universal-extension-obstruction.md): Nonzero weight-minus-one deformation space forces c>3d/8, and dimension at least two forces c>7d/12, under the primitive very ample and cotangent-stability hypotheses.
* [Weight-two Chern threshold](work/weight-two-extension-chern-threshold.md): c≤4d/3 forces weight-minus-two vanishing; for h0(H)≥6, dimension at least two forces c>3d/2.
* [Canonical curve stable extension](work/canonical-curve-conormal-stable-extension.md): Stable conormal-shaped bundles exist on every stated curve, so that curve-bundle structure alone cannot obstruct the ambient threefold.
* [Near-Castelnuovo exclusion](work/near-castelnuovo-canonical-curve-exclusion.md): Three near-extremal canonical-curve degrees are impossible; the large-rank c≥2d branch narrows to 0≤c−2d≤28 without an absolute degree bound.

The twenty-seventh batch adds the following results and obstruction records; all remain pending separate review.

* [Boundary semistability normalization](work/boundary-semistability-ray-normalization.md): A uniform boundary semistability interval gives exponent-independent defect bounds at fixed polarized numerical data.
* [Bounded birational Calabi–Yau model](work/bounded-birational-cy-model.md): Birationally bounded strict Calabi–Yau collections admit bounded polarized smooth flop representatives for use in the relative replacement argument.
* [Canonical determinant multiplicity](work/canonical-determinant-defect-multiplicity.md): A sharp canonical local example makes curve-multiplicity weights necessary in determinant-defect bounds, without a compact realization claim.
* [Canonical Picard and Atiyah deformation](work/canonical-picard-atiyah-deformation.md): At the stated canonical endpoint, Picard classes exhaust reflexive first cohomology and locally trivial deformations are unobstructed of dimension $\rho$; radical rank remains unbounded.
* [Clean vertex spinor defect](work/clean-vertex-spinor-defect.md): A finite reduced rank-six vertex intersection gives exact reflexive spinor Chern and Euler formulas, without global generation of the reflexive hulls.
* [Determinant defect Ext length](work/determinant-defect-ext-length.md): Multiplicity-weighted Ext control and the existing global Euler bound give $D\le(c-1)(c^2+c+2)$ and $\lambda+D\le c(c^2+c+2)$ throughout the residual at fixed very ample Chern pairing $c$.
* [Determinant defect surface charge](work/determinant-defect-surface-charge.md): A smooth containing surface with nonnegative reflexive-restriction second Chern class supplies a conditional determinant-defect bound.
* [Elliptic null-curve separation](work/elliptic-null-curve-separation.md): Actual null curves in the canonical residual are disjoint smooth elliptic curves, each lying entirely in the smooth or singular locus; the closed curve face remains uncontrolled.
* [Equivariant node period](work/equivariant-node-period-bound.md): Actions lifting to the small resolution and fiberwise smoothing impose node-orbit divisibility and cyclotomic deformation-gain bounds, without bounding node counts.
* [Semistable foliation defect](work/foliation-semistable-defect-bound.md): Four polarized numerical inputs bound the nonfree defect in the boundary-semistable foliation residual, including divisorial zeros, independently of the global Euler bound.
* [Globally generated normal extension](work/globally-generated-normal-extension.md): An actual globally generated ambient extension of the twisted normal bundle forces $N\le7$ and degree at most sixteen; an ambient virtual class alone does not suffice.
* [Higher-rank incoming small bound](work/higher-rank-incoming-small-bound.md): Bounded generic ample volume bounds immediate predecessors' Hodge numbers in algebraic projective smoothings of arbitrary Picard rank; the backward-transition companion supplies iteration.
* [Mixed cDV node-period obstruction](work/mixed-cdv-node-period-obstruction.md): Namikawa's projected-node criterion classifies gain-one small transitions but does not bound projected circuit sizes.
* [Movable specialization](work/movable-specialization-nef.md): An actually movable specialization of a generic ample class is nef and big on the stated terminal Gorenstein target; movability and ampleness are not automatic.
* [Integral nodal monodromy](work/nodal-integral-monodromy-bound.md): A normalized integral monodromy determinant bounds actual nodal counts, retaining torsion and conditional chain bounds; the determinant has no uniform bound here.
* [Nodal polarization transport failure](work/nodal-polarization-transport-failure.md): A four-node Schoen smoothing has a chosen very ample class specializing nonnef despite another compatible polarization with the same Hilbert polynomial.
* [Null-twisted foliation pattern](work/null-twisted-foliation-patterns.md): The remaining form dimensions constrain one-form twists and isolate a partial-connection obstruction for proportional two-form twists.
* [Primitive low-rank quadric](work/primitive-low-rank-quadric-bound.md): A vertex-free containing quadric of rank five or six gives $c\le d+48$, hence $d\le48$ when $c\ge2d$; vertex intersection remains the obstruction.
* [Primitive surface obstruction space](work/primitive-surface-obstruction-space.md): Stable cotangent restriction gives an exact trace-free obstruction-space identity; neither a uniform Chern-ratio bound nor actual obstruction follows.
* [Radical face relative interior](work/radical-face-relative-interior.md): In the canonical residual, radical dimension equals the closed divisor null-face dimension minus one; no nef neighborhood or rank bound follows.
* [Rank-one normal Segre endpoint](work/rank-one-normal-segre-endpoint.md): Under the stated connectivity and integral Chern-ratio assumptions, normal Segre equality forces the quintic; five potentially Hodge-growing rank-one branches remain.
* [Rank-six vertex persistence](work/rank-six-quadric-vertex-persistence.md): Clean isolated vertex intersections persist in constant-rank quadric families, with an actual Calabi–Yau example obstructing generic vertex avoidance.
* [Reflexive cotangent duality](work/reflexive-cotangent-duality-defect.md): The stated canonical endpoint has maximal Cohen–Macaulay reflexive differentials, two-sided twist acyclicity, and isolated-singularity rigidity, without a radical bound.
* [Semistable reflexive third-Chern budget](work/semistable-reflexive-c3-budget.md): Rank-two semistable reflexive sheaves satisfying the numerical null conditions have an explicit third-Chern bound depending on fixed polarized data.
* [Tensor normal Harder–Narasimhan bound](work/tensor-normal-harder-narasimhan-bound.md): In the primitive tensor-normal setting, one factor is semistable and the other has at most four filtration quotients; conormal vanishing survives every admissible Euclidean reduction.
* [Relative generic model replacement](work/relative-generic-model-replacement.md): Relative minimal-model replacement changes the generic flop model while preserving the central birational class and canonical Gorenstein property.
* [Backward small-transition bound](work/backward-small-transition-bound.md): All smooth vertices of actual algebraic-curve terminal-cDV small-transition chains ending in a bounded family's birational saturation are birationally bounded; flops are allowed, independent deformation jumps are excluded.

## Twenty-eighth batch

The following results and obstruction records remain pending separate review.

* [ADE singular-curve local triviality](work/ade-singular-curve-local-triviality.md): Singular elliptic curves in the canonical residual have constant Du Val product germs and admit a projective crepant partial resolution preserving Euler characteristic; isolated rigid singularities remain.
* [Analytic smoothing replacement](work/analytic-smoothing-polarization-algebraization.md): An algebraic curve replacement preserves the exact canonical Gorenstein central variety and the generic smooth birational model's polarization polynomial, without algebraizing the original analytic germ.
* [Canonical conormal spectral constraint](work/canonical-conormal-spectral-constraint.md): Stable restricted cotangent fields have constrained rank and nilpotent filtration, and their cubic characteristic map lies in a proper spectral locus; no uniform Chern bound or negative tangent class is forced.
* [Clean-vertex canonical section bound](work/clean-vertex-canonical-section-bound.md): The two resolved spinor bundles have exactly four sections, and the projection image contains only finitely many maximal planes of each chirality; reflexive hulls retain point defects.
* [Clean-vertex primitive degree bound](work/clean-vertex-primitive-degree-bound.md): A primitive very ample rank-one threefold with $c_2H\ge2H^3$ and one clean finite rank-six quadric vertex intersection has degree at most $1\,327\,152$; existence of such a quadric remains open.
* [Clean-vertex spinor section bound](work/clean-vertex-spinor-section-bound.md): Complementary point defects bound the extra spinor-hull sections and give moving projection degree at most $48$ when $c_2H\ge2H^3$, without assuming global generation of the hulls.
* [Deformation-class nef volume](work/deformation-class-nef-volume.md): Every member of an entire smooth deformation class admits a nef and big divisor with the same cube and Chern pairing as one initial ample divisor, giving birational boundedness of that class.
* [Deformation-saturated backward bound](work/deformation-saturated-backward-bound.md): The full backward small-transition closure of a bounded endpoint collection is birationally bounded, allowing arbitrary deformation and flop bridges and projective analytic smoothings; this includes endpoints in the full fibered saturation.
* [Divisorial backward depth](work/divisorial-backward-depth.md): An all-component Euler formula gives positive Hodge gain for the stated normal type-III branches and extends finite backward iteration; neutral elliptic scrolls are absorbed by deformation, while the rational degree-seven case remains.
* [Elliptic null-curve persistence](work/elliptic-null-curve-deformation-persistence.md): Every isolated smooth-locus elliptic null curve persists over the full locally trivial deformation germ after finite flat base change; persistence alone does not force torsion restriction or abundance.
* [Elliptic restriction Atiyah map](work/elliptic-restriction-atiyah-map.md): Explicit restriction and obstruction maps give a conditional torsion-specialization criterion for persistent null elliptic curves; the required map conditions and nefness at torsion parameters remain unresolved.
* [Elliptic-scroll smoothing neutrality](work/elliptic-scroll-smoothing-neutrality.md): Every smoothing of the stated ordinary double elliptic curve contraction is deformation equivalent to its resolution; the normal rational smooth-scroll case of degree eight is unsmoothable.
* [Foliation null-face destabilizer](work/foliation-null-face-destabilizer.md): A numerical-dimension-one divisor null face is the nef ray plus its null-prime cone; absence of null primes forces foliation destabilizers onto the normal ray, without settling the nonfree Euler sign.
* [Lorentz radical nef face](work/lorentz-radical-nef-face.md): The canonical residual's entire divisor null face is a rational Lorentz cone, including its irrational boundary; boundary classes have numerical dimension one, without an absolute radical-rank bound.
* [Movable-volume saturation](work/movable-volume-saturation.md): The movable-volume spectrum and all positive-power section sequences are invariant under arbitrary deformation and flop chains; one uniform starting volume bound makes the entire saturation birationally bounded.
* [Movable zero-cube nefness](work/movable-zero-cube-nefness.md): Rational nonbig closed movable classes of cube zero are nef on the stated canonical models; the residual divisor null face is nef and every closed null curve class annihilates its radical.
* [Nodal monodromy matroid factor](work/nodal-monodromy-matroid-factor.md): The normalized integral determinant factors over matroid components and is at least $gr+1$ for a connected vanishing-cycle matroid; equality in the earlier node-count bound is classified without uniformly bounding the determinant.
* [Nonsquare growing rank bound](work/nonsquare-growing-rank-bound.md): Primitive linearly normal simply connected nonsquare expected-rank loci with smaller residual rank at least three satisfy $a<10^8$ and $b<100a(a+1)$, giving bounded embedded families in that subclass.
* [Nonsquare residual gap bound](work/nonsquare-residual-gap-bound.md): Primitive simply connected ordinary expected-rank loci satisfy $a\le4(t-1)$ for residual rank gap $t\ge3$; each fixed gap gives bounded ranks and, with linear normality, bounded embedded families.
* [Quadric-cone local classification](work/quadric-cone-local-classification.md): A smooth-source contraction of a quadric cone with normal bundle $\mathcal O_Q(-2)$ has the stated quartic hypersurface quotient germ, supplying the analytic model for the singular degree-eight type-II case.
* [Quadric-cone quotient smoothing](work/quadric-cone-quotient-smoothing.md): Every deformation of that quotient lifts to the double cover; its unique smoothing component has rational Milnor Betti numbers $b_2=0$, $b_3=2$, so every corresponding type-II smoothing has gain one.
* [Rank-one determinant Noether–Lefschetz gap](work/rank-one-determinant-noether-lefschetz-gap.md): Every remaining rank-one determinant-surface family lies in the Noether–Lefschetz locus, and its canonical projection subfamily cannot dominate the full surface system; no degree bound follows.
* [Rational boundary ray of the Lorentz face](work/rational-boundary-rays-of-lorentz-face.md): Radical dimension at least four gives a rational nef boundary ray by Meyer's theorem, hence a noneffective Chern-null Cartier class of numerical dimension one; abundance and a radical-rank bound remain open.
* [Real hyperplane one-ampleness](work/real-hyperplane-one-ampleness.md): A nef real class whose square is positive on every prime surface restricts amply to a very general hyperplane and is cohomologically one-ample, including irrational classes.
* [Type-II smoothing depth](work/type-ii-smoothing-depth.md): Every primitive type-II smoothing has nonnegative complex-moduli gain, with strict gain in the stated branches and an exact homological criterion for the remaining possible zero-gain cases.

## Twenty-ninth batch

The following results and obstruction records remain pending separate review.

### Rank-one presentation

* [Ambient extension obstruction](work/rank-one-ambient-extension-obstruction.md): A local-to-global Ext class exactly obstructs a section-bundle extension for the fixed cokernel; the natural incidence bundle is nonample, and identity stabilization can destroy Cayley anticanonical nefness.
* [Ramification cohomology gap](work/rank-one-ramification-cohomology-gap.md): The retained relative-cotangent vanishings follow from Picard rank one, while cusp and conductor positivity give no degree bound in the five remaining branches.
* [Section algebra lifting gap](work/rank-one-section-algebra-lifting-gap.md): The full section ring has an exact free Gorenstein description over four projection parameters; both residual Hilbert vectors have unbounded Artinian realizations, but their trivial projective lifts are nowhere smooth.

### Quadric vertex

* [Curvilinear spinor identity](work/curvilinear-vertex-spinor-identity.md): Finite curvilinear rank-six vertex schemes satisfy length-sensitive spinor identities and $0<d-\operatorname{length}(Z)\le48$ when $c_2H\ge2d$; multiplicities remain uncontrolled by this calculation.
* [Curvilinear divisor index](work/curvilinear-vertex-divisor-index.md): A Cartier multiple of an image plane bounds each vertex multiplicity by its local index times ramification degree; canonical intersections of two quadrics admit the uniform multiple sixty.
* [Normal curvilinear projection bound](work/curvilinear-normal-image-degree-bound.md): A finite curvilinear rank-six vertex scheme with normal projected image gives $d\le2{,}870{,}526{,}000$ when $c_2H\ge2d$; global canonicality of the image is not assumed.
* [Ordinary rank-five vertex bound](work/rank-five-ordinary-vertex-bound.md): Finite vertex intersections locally defined by $(z,x^2,xy,y^2)$ give $d\le92$ and at most twenty-two support points when $c_2H\ge2d$.

### Divisorial transition

* [Degree-seven type-III obstruction](work/degree-seven-type-iii-obstruction.md): A normal primitive rational type-III contraction of degree seven has deformation germ $\operatorname{Def}(X)\times\operatorname{Specan}\mathbf C[u]/(u^2)$, excluding every smoothing component.
* [One-fibre conic local model](work/rational-conic-one-fibre-local-model.md): The unique degenerate conic fibre gives the exact germ $xy-tz^2=0$, its deformation sheaf, and the tangent direct images used in the degree-seven argument.
* [Conic quadratic obstruction](work/rational-conic-quadratic-obstruction.md): Every nonzero torsion deformation direction has a nonvanishing quadratic principal-part obstruction that locally trivial gluing cannot cancel.
* [Type-II local Picard extension](work/type-ii-zero-gain-picard-extension.md): The local divisor-extension defect equals $b_2(E)-1-b_2(F)$; zero gain forces extension after a multiple, without automatically lifting a chosen small modification.
* [Nonnormal degree-seven component](work/nonnormal-degree-seven-component.md): A zero-gain component must have specified integral Milnor homology and meet the resolution-deformation locus properly; its existence or exclusion remains open.
* [Singular normal type-II candidate](work/singular-normal-type-ii-zero-gain.md): The degree-six and degree-seven zero-gain candidates have an exact topological list; the degree-seven local model retains an abstract deformation direction missed by embedded deformations.

### Small transition

* [Nodal matroid geometric factorization](work/nodal-matroid-geometric-factorization.md): Every matroid block is realized by an actual projective nodal transition in any block order, preserving its normalized determinant and the endpoint's deformation class; connected circuit size remains unbounded by the argument.
* [Integral Picard transport](work/integral-picard-small-smoothing.md): An actual projective small smoothing preserves the full integral Picard group, cube, and Chern pairing without an index loss; a compact Schoen example still has a volume jump.
* [Rational nef transport](work/rational-nef-smoothing-transport.md): Positivity repair preserves the rational cube and Chern pairing, while a Cartier multiple $m$ gives $\mu_{\mathrm{mov}}(X)\le m^3\mu_{\mathrm{mov}}(Z)$; no uniform index bound is supplied.
* [Positivity repair index](work/small-smoothing-positivity-index.md): A noncompact relative Francia-flop model gives degree $1/2$ on a proper curve after positivity repair, showing that integral transport alone does not ensure an integral repaired class.

### Lorentz face

* [Closed Mori projection](work/closed-mori-lorentz-projection.md): The closed Mori and movable-curve cones project onto the full Lorentz cone, and the entire closed $D$-null face annihilates its radical space.
* [Semipositive lift rank bound](work/semipositive-lift-lorentz-rank.md): A simultaneous linear lift of the whole face to smooth semipositive forms forces radical dimension at most three; constructing that lift remains open.
* [Isolated rigidity and Euler characteristic](work/isolated-rigidity-hodge-euler.md): Endpoint rigidity and ADE product charts give $e(Y)=0$ and $b_3(Y)=2\rho(Y)+2$ without quotient classification; the Euler change on the crepant source remains unresolved.

## Thirtieth batch

The following results and obstruction records remain pending separate review. The unrestricted Hodge-bound problem remains unresolved.

### Rank-one presentation

* [Apolar block lifting obstruction](work/rank-one-apolar-block-lifting-obstruction.md): A quartic-generator syzygy constraint excludes integral graded lifts by four regular linear parameters for both explicit growing block families; other algebras with the same Hilbert vectors and all five rank-one branches remain open.

### Quadric vertex

* [Nonnormal curvilinear projection bound](work/curvilinear-nonnormal-image-boundedness.md): The primitive very ample rank-one class with $c_2H\ge2H^3$ and a finite curvilinear rank-six vertex intersection has bounded degree without normality of the projection image; the resolution constant is not numerically evaluated.

### Divisorial transition

* [Degree-seven type-II miniversal deformation](work/degree-seven-type-ii-miniversal.md): Every singular normal degree-seven primitive projective type-II smoothing has complex-moduli gain one; the full miniversal base $\mathbf C\{u,v,w\}/(uv,v^2)$ has one reduced smoothing component.
* [Miniversal computation](work/degree-seven-miniversal.m2) and [exact certificate](work/degree-seven-miniversal-certificate.txt): The characteristic-zero calculation records the complete tangent and obstruction spaces, polynomial deformation identity, and reduced embedded family.
* [Nonnormal type-III conductor](work/nonnormal-type-iii-conductor.md): Exact conductor and all-component Euler formulas give positive gain when the normalization-cover genus exceeds the base genus and deformation equivalence in the étale elliptic case; rational nonnormal degree-seven smoothability remains open.

### Smoothing transport

* [Crepant smoothing index](work/crepant-index-smoothing-transport.md): The actual integral Weil class in positivity repair has an explicit Cartier-index bound in the source Picard rank, giving a movable-volume comparison; arbitrary rational ample classes with fixed cube and Chern pairing can have unbounded index.

### Lorentz face

* [Finite current compatibility](work/finite-current-compatibility-rank.md): Compatible positive currents for a specified finite boundary set, or uniqueness of one interior positive current, force radical rank at most three; neither sufficient hypothesis is established at the endpoint.
* [Projective crepant rigidity](work/projective-crepant-rigidity-euler.md): Isolated rigid canonical Gorenstein threefold germs with smooth projective crepant resolutions have $e(F)-1=2r$, where $r$ counts exceptional surface components; the stated canonical endpoint consequently has nonnegative source Euler characteristic.

## Thirty-first batch

The following deductions remain pending separate review. The unrestricted Hodge-bound proposition remains unresolved.

### Transition and transport

* [Transition-defect repair index](work/transition-defect-repair-index.md): The actual extraction count is at most the Picard loss; loss one gives Cartier multiple two and backward movable-volume factor eight, while loss zero is absorbed by deformation/flop saturation.
* [Nodal coloop and flop obstruction](work/nodal-coloop-flop-obstruction.md): Deleting precisely the nodal coloops gives the maximal smoothable partial contraction over a fixed small target; an actual fifty-one-node example has \(2^{51}\) relative flop models without a nontrivial smoothable relative contraction.

### Divisorial transition

* [Degree-six type-II miniversal deformation](work/degree-six-type-ii-miniversal.md): All five singular normal degree-six exceptional surfaces have exactly two reduced smoothing components, with complex-moduli gains one and two.
* [Degree-six computation](work/degree-six-miniversal.m2) and [exact certificate](work/degree-six-miniversal-certificate.txt): Five full tangent/obstruction computations and polynomial lifts certify the two-component bases, without a weight truncation.
* [Rational nonnormal type-III obstruction](work/rational-nonnormal-type-iii-obstruction.md): The full formal base \(\mathbf C[[A,B,p,q]]/(A^2,B^2,pA+qB)\) retains a singular curve on every reduced deformation, excluding every projective smoothing of this degree-seven case.

### Primitive embedding

* [Nonzero-Jacobian vertex spinor bound](work/nonzero-jacobian-vertex-spinor-bound.md): Planar-product ideals give exact complementary spinor defects, moving degree at most forty-eight, and mixed multiplicity at most twenty-two; the total vertex contribution and original degree remain unbounded by these estimates.
* [Minimal-degree host exclusion](work/rank-one-minimal-degree-host-exclusion.md): Every standard graded lift in the two remaining primitive Picard-one Hilbert-vector classes is defined by quadrics and cubics; explicit new Artinian families meet this condition at unbounded embedding dimension, with smooth lifts still unknown.

### Null current

* [Algebraic kernel closure](work/algebraic-kernel-closure-and-current-rigidity.md): A real divisor class on an abelian threefold has complex null-kernel closure, giving a nonrigidity-to-fibration criterion; a transcendental Lorentz model shows the limitation of positivity alone.

## Thirty-second batch

The following deductions and constructions remain pending separate review. The unrestricted Hodge-bound proposition remains unresolved.

### Divisorial transition

* [Nonnormal degree-seven type-II miniversal deformation](work/nonnormal-seven-type-ii-miniversal.md): Both nonnormal surface types have a unique reduced smoothing component and gain one, completing strict positivity for every actual primitive type-II smoothing.
* [Nonnormal miniversal computation](work/nonnormal-seven-miniversal.m2) and [exact certificate](work/nonnormal-seven-miniversal-certificate.txt): Full cone tangent modules, isolated tangent and obstruction calculations, polynomial relation identities, and reduced-base certificates support the arbitrary-germ argument.

### Small transition and movable cone

* [Prepared-repair Hodge counterexample](work/prepared-repair-hodge-counterexample.md): A compact three-node transition gains one complex modulus while a specified ample polarization forces two crepant repair divisors; the repaired class itself remains Cartier.
* [Global Chern selection](work/chern-movable-escape.md): A concave Chern function selects a Picard-one birational target under compactness of the big movable cone; independent nodes, nonnegative exceptional Chern pairing, or a zero-volume limit remain as alternatives.

### Primitive embedding

* [Galois projection vertex bound](work/galois-projection-complete-intersection-vertex-bound.md): A normal projection image and global Galois action bound degree for finite complete-intersection suspension vertices; a local double-cover example shows why arbitrary finite maps do not suffice.
* [Smoothable Stanley–Reisner lift](work/rank-one-smoothable-stanley-reisner-lift.md): Both residual Hilbert-vector rows have unbounded reduced primitive projective lifts with embedded smoothable Artinian reductions, without unbounded smooth threefolds.
* [Stanley–Reisner computation](work/stanley-reisner-smoothable-reduction.py) and [exact certificate](work/stanley-reisner-smoothable-reduction-certificate.txt): Thirty-six finite stages and their rational point smoothings are checked, with the unbounded claim proved separately by stellar subdivision.
* [Actual octagon-join smoothing](work/stanley-reisner-quotient-smoothing.md): The exact seed smooths to a free involution quotient with Hodge pair (1,33), but its degree-sixty-four polarization is twice a primitive class.

### Canonical null divisor

* [Null-form Koszul and isolated defect](work/null-form-koszul-isolated-defect.md): Any occupied twisted one-form or two-form branch excludes isolated endpoint singularities and has zero smooth-source Euler characteristic; the positive-defect residual is form-free.
* [Directional Chern–Weil and harmonic obstruction](work/directional-chern-weil-and-harmonic-obstruction.md): Directional curvature has an exact projection formula, while square-zero semipositive harmonic forms are parallel and hence impossible on the simply connected source.

## Thirty-third batch

The following deductions remain pending separate review. The unrestricted Hodge-bound proposition remains unresolved.

### Divisorial transition and movable cone

* [Uniform intersecting curve contraction](work/uniform-an-common-contraction.md): Every smoothing of a uniform split \(A_n\) curve contraction is classified by its genus; genus one is deformation-neutral and higher genus has gain at least \(n^2\).
* [Strict exceptional Chern selection](work/strict-chern-exceptional-prime.md): A positive local Chern-ratio maximum selects \(c_2E>0\); a point-exceptional prime reaches cube at most five through intersection-one flops, while a compact nonprimitive example obstructs automatic global smoothing.

### Smoothing transport

* [Exact hyperconifold polarization index](work/prepared-hyperconifold-polarization-index.md): A specified ample class in the compact Hodge-gain-one transition has exact numerical repair index three, detected by a proper curve and preserved after finite preparation.

### Primitive embedding

* [Nongalois projection correspondence](work/nongalois-projection-correspondence-vertex-bound.md): Two-sided negativity removes the Galois hypothesis from the normal-image complete-intersection vertex degree bound.
* [Reducible smoothing class group](work/reducible-smoothing-class-group.md): The exact vertical lattice forces every smoothing total space of the primitive reducible fibers to be non-\(\mathbf Q\)-factorial, while its remaining class-group quotient measures generic Picard rank and polarization index.
* [First-stellar smoothing obstruction](work/stellar-unprojection-smoothing-obstruction.md): The center-preserving nodal unprojection bridge and a concrete degree-sixty-eight toric lift are obstructed, without excluding another smoothing component of the same Stanley–Reisner fiber.

### Canonical null divisor

* [Elliptic zero twist](work/elliptic-zero-twist-torsion.md): A smooth elliptic zero forces torsion of the restricted twist; on a smooth endpoint with zero radical, only \((n_1,n_2)=(0,0),(0,1)\) remain.
* [Minimal current and essential set](work/minimal-current-and-essential-set-obstruction.md): Minimal singularities preserve continuum-sized current ambiguity; a rational null class with two smooth semipositive representatives must have a Zariski-dense essential set at the noneffective endpoint.

## Thirty-fourth batch

The following deductions remain pending separate review. The unrestricted Hodge-bound proposition remains unresolved.

### Primitive embedding

* [Normal-image product envelope](work/normal-target-product-vertex-envelope-bound.md): A negative-definite plane matrix gives an explicit degree bound for every finite positive-Jacobian product vertex with normal image.
* [Nonnormal projection bound](work/nonnormal-projection-vertex-bound.md): Stratified normalization and surface resolution remove normality, completing the entire finite positive-Jacobian rank-six degree branch under the stated primitive polarization and Chern inequality.
* [Intrinsic stellar obstruction](work/stellar-intrinsic-obstruction-bound.md): Primary quadratic obstructions and an exact graph matching prove h21≤73 for every smooth Calabi–Yau smoothing of the first cross-edge subdivision.

### Transition and movable class

* [Compact crossed Schoen contraction](work/crossed-schoen-contraction.md): All crossing directions globalize in an actual compact family; every smoothing has Hodge pair (19,19), with a nodal positive-cost step and a neutral elliptic remainder.
* [Degree-five global pencil obstruction](work/degree-five-global-pencil-obstruction.md): Five conic-pencil classes and nodal unit vectors give a global smoothability criterion; a blocked pencil produces an actual birational curve-contraction factor.
* [Optimized compact movable volume](work/compact-repair-movable-volume-two.md): An exact compatible fan projection gives a smooth Calabi–Yau model mapping with degree two to P³, so the compact index-three example nevertheless has an integral movable class of volume two.

### Canonical null divisor

* [Dense regular leaf](work/regular-null-foliation-dense-leaf.md): Every leaf in the remaining occupied smooth zero-radical branch is Zariski dense; actual null elliptic curves have an exact transverse normal splitting.
* [Levi level period and holonomy](work/levi-level-period-and-flat-holonomy.md): Under two smooth semipositive representatives, trivial side cohomology or finite compatible side holonomy forces semiampleness; a noneffective endpoint therefore has dense level leaves and infinite side holonomy.
