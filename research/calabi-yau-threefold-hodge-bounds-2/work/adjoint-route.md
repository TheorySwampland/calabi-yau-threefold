# Adjoint production and the remaining resolution charge

Date: 2026-10-28. Baseline: 610b294. The research goal is active under Owner's renewed instruction; the historical quota pause is not reinstated. This record integrates the nineteen frozen mathematical notes of the current batch. Separately assigned next-batch work is excluded. The unrestricted Hodge-bound proposition remains unresolved, and new deductions await separate mathematical review.

## A valid birational adjoint minimum

[adjoint-minimum-production.md](adjoint-minimum-production.md) defines the attained birational invariant
$$
\mu_{\rm adj}(X)=\min\{L^3:T\text{ smooth projective birational to }X,\quad
L\text{ and }A=L-K_T\text{ integral nef-big}\}.
$$
Both nef-big conditions are essential. On the actual model, the source volume form gives $K_T\ge0$ with volume zero, not $K_T=0$.

The complete system $|6144L|$ is generated and birational, with image degree $6144^3L^3$. Thus bounded $\mu_{\rm adj}$ would bound a birational model and give the established source-Hodge consequence. The proof uses effective base-point-freeness, relative vanishing, and regularity on the actual image; it does not treat an arbitrary small nef cube as a uniformly generated selector.

[The new section budget](adjoint-covering-curve.md) proves
$$
36h^0(T,L)\ge3L^2A+LA^2+A^3>L^3,\qquad
0\le K_TL^2\le\tfrac23L^3.
$$
It uses the exceptional canonical divisor, $K_Tc_2(T)=0$, Broustet–Höring positivity, and algebraic Morse inequalities. The old smooth-CY coefficient $h^0\ge L^3/6$ is false on actual admissible blowup families.

At an actual minimizer, the exact point-extraction argument forces
$$
\boxed{A^3<729\quad\text{or covering curves with }AC\le2
\quad\text{or moving prime surfaces with }A^2S\le35.}
$$
These are degrees for $A=L-K_T$. The term $K_TC$ in $LC$ is uncontrolled. Neither source section atomicity nor its growing covering-curve floor transfers to this adjoint minimum.

## Extraction lowers the objective but grows the canonical gap

For an admissible blowup of $N$ points with coefficient $m$,
$$
L'=\pi^*L-m\sum E_i,\qquad
A'=L'-K_{T'}=\pi^*A-(m+2)\sum E_i.
$$
Writing $\nu=L^3$ and $\delta=L^3-A^3$, the exact updates are
$$
\nu'=\nu-Nm^3,\qquad
\delta'=\delta+N(6m^2+12m+8).
$$
Admissibility also gives exact jet independence by vanishing.

The initial construction from the original minimum of volume $V$ gives $\mu_{\rm adj}<13V^{3/4}$ in its stated range, but creates $\delta>3V^{3/4}$. Subsequent admissible point extractions and curve extractions of nonpositive canonical degree do not reduce this gap, so their final objective remains above that scale. A gap-reducing curve operation requires the explicit positive-canonical-degree inequality in the note; no such operation is universally produced. Canonical subtraction needs the additional condition $L-2K_T$ nef-big. This is a limitation of the listed operations, not a proof that the global adjoint minimum is unbounded.

## An actual adjacent birational canonical core

[birational-canonical-core.md](birational-canonical-core.md) uses the same original minimum and one-fewer-point configuration, lowers the imposed order to $\ell=m-5$, and for $m\ge216$ proves birationality by the actual pair-separation vanishing argument. Its canonical adjoint field is the whole source field. The generic surface has $q=0$, ordinary marked jets, canonical volume below $25V^{3/4}$, and trace exactly $H$.

Thus the birational case is concretely realized by an adjacent system. It is not a repetition of the generated 1536-multiple construction and is not a smaller source class.

[birational-adjoint-image.md](birational-adjoint-image.md) retains the full boundary on a smooth model of the image: $L\sim S_T+D$ with $0\le D\le K_T$. Its degree and canonical intersection satisfy the recorded exact identities, with the original one-fewer-point canonical intersection below $864V^{3/4}$. The whole extracted canonical support has Iitaka dimension zero. Its fixed part need not be nef, and the data do not supply a contraction, fibration, or volume decrease.

## Cartier rank can be lowered while the source charge remains

[picard-theorem-bridge.md](picard-theorem-bridge.md) applies the published Heath–Brown–Wilson theorem to obtain an actual further contraction $Y\to Z$ with Cartier $\rho(Z)\le13$ when the second-Chern functional is nonzero. For the composite crepant resolution $F:X\to Z$,
$$
\boxed{h^{1,1}(X)=\rho(Z)+t(F)+\operatorname{def}_{\rm Cl}(Z).}
$$
Here $t(F)$ counts exceptional prime divisors and $\operatorname{def}_{\rm Cl}$ is the rational rank of $\operatorname{Cl}(Z)/\operatorname{Pic}(Z)$. Neither charge is bounded. If the further contraction is small, the Cartier-rank decrease is exactly replaced by increased class-group defect, while second intersection cohomology is unchanged.

The original ample class on $Y$ cannot descend through a nontrivial further contraction. Its selected volume and Chern pairing therefore cannot be inserted unchanged into an inequality on $Z$.

[cartier-picard-hodge.md](cartier-picard-hodge.md) and [hyperplane-cartier-monodromy.md](hyperplane-cartier-monodromy.md) give the complementary deformation statement. An actual full smoothing preserves the Cartier Picard rank of $Y$; nearby projective deformations extend its central Cartier classes and do not reduce their rank. Hyperplane fixed cohomology has rank $\rho(X)$, including non-Cartier contributions. Nodal hyperplane monodromy is the identity on all degree-two cohomology. Surface roots cannot simply be lifted to effective source divisors; the missing section-lifting group is retained explicitly.

## A maximal partial smoothing is produced

[coloop-partial-transition.md](coloop-partial-transition.md) resolves exactly the node classes that are coloops modulo the nonordinary-fibre span, using a projective partial contraction, and smooths the remaining target. If $b$ is their number and $r$ the full exceptional homology-span rank, the resulting smooth Calabi–Yau $W$ satisfies
$$
\rho(W)=\rho_{\rm Cartier}(Y)+b,\qquad
h^{2,1}(W)=h^{2,1}(X)+g,\qquad
g=\tfrac12\sum(\mu+n)-r.
$$
The Picard decrease $r-b$ is maximal among the stated smoothable partial contractions over the fixed $Y$.

[picard-transition-budget.md](picard-transition-budget.md) proves $g\ge q_N+\lceil a/2\rceil$, where $a$ is the nonordinary-span rank and $q_N$ is the nodal relation nullity. It also gives $e_{\rm vir}(Y)=e(W)-2b$. Long circuit rank, the coloop count, and Cartier $\rho(Y)$ remain uncontrolled. Assuming a separate middle-Hodge bound would not by itself control these remaining quantities.

## Proper Noether fields are an exact finite-symmetry condition

[proper-noether-field.md](proper-noether-field.md) works with the actual smooth standard Picard-one source of finite fundamental group. On its universal étale cover, the finite group of polarization- and volume-preserving automorphisms describes the fields of actual socle-compatible frames. A selected linear field is proper exactly when its frame stabilizer strictly exceeds the deck group of the original cover.

A four-frame with that hidden symmetry always supplies a proper invariant selector of degree FOUR, with nonzero top Artinian class. Degree two suffices only when the invariant middle Artinian piece is nonzero. The construction does not force hidden symmetry. If the frame stabilizer is only the original deck group, every canonical finite selector over that frame returns the source field. A simply connected source with trivial polarization- and volume-preserving automorphism group blocks all such proper outputs. Divisibility of the source degree gives additional exact restrictions, not universal production.

[normal-noether-image.md](normal-noether-image.md) and [normal-image-frame-rigidity.md](normal-image-frame-rigidity.md) identify a second obstruction. A finite flat normal-quintic presentation from a smooth source is étale, hence has degree one and source volume five. Nontrivial normal intermediate models must therefore be nonflat.

The normal-presentation incidence has dimension at most 101; this is not an absolute bound for the source deformation space. For a fixed polarized source only finitely many eligible five-spaces occur. In the actual fixed-frame section pencil, the generic raw image is birational, while its central flat limit is the characteristic-polynomial multiple of the normal quintic, generally nonreduced. Pointwise normalization is not the flat central fibre, so normality openness does not manufacture a favorable endpoint.

## A bounded target model does not bound its branch

[rc-canonical-surface.md](rc-canonical-surface.md) treats the actual RC canonical field whose geometric generic image is a general-type surface with $p_g=q=0$. Its minimal canonical square $k$ lies in $\{1,\ldots,9\}$. Relative pluricanonical generation and vanishing of global plurigenera produce an actual birational target model with
$$
N\le1000,\qquad\deg T\le825k\le7425,
$$
and a rational subfield of source degree at most 29700.

The actual image polarization is not replaced by its canonical class. For the reduced divisorial branch $B$ on a resolved generic target surface, the canonical intersection obeys
$$
B\cdot K_{\min}\ge\frac d{d-1}
\left(\sqrt{k(2p_g-4)}-k\right).
$$
An upper bound for this branch degree would bound the geometric genus, but no such upper bound or finite original-source realization is proved. Ruled and Kodaira-dimension-zero generic-image sectors are outside this particular model construction.

## The ample ordinary non-klt point configuration is excluded

[branch-ray-field-change.md](branch-ray-field-change.md) closes the precisely specified remaining ordinary-point configuration. A non-Galois cubic RC map cannot have ample half-branch bundle with branch singularities consisting of a nonempty finite set of ordinary non-klt points of multiplicity at least six and smooth tangent plane curves.

The new surface argument forces the corrected adjoint to be nef and big. This contradicts the preceding $S_3$ contact exclusion under the ample half-branch hypothesis. The formerly conditional negative-ray alternative was not erroneous; its antecedent is now empty in this exact class.

Configurations with additional lower-multiplicity ordinary singular points are NOT included. Nonordinary points, positive-dimensional singularities, and other failures of the explicit hypotheses remain. No field change or first MMP step is claimed in the excluded configuration.

## A singular finite endpoint can be repaired in a stated cyclic case

[equivariant-crepant-endpoint.md](equivariant-crepant-endpoint.md) gives the invariant-chamber criterion for a group-equivariant smooth small resolution, including the exact nodal global Weil-class test. Invariant volume alone does not force such a chamber: an order-four node action can exchange rulings.

[singular-finite-endpoint.md](singular-finite-endpoint.md) nevertheless produces a smooth crepant quotient in a concrete global case. Let a volume-preserving $C_4$ act on a nodal Cartier-$K$-trivial model with a projective smooth small source resolution. Require the central $C_2$ to fix every node with tangent action $-\mathrm{Id}$ and to act freely on the regular locus. Blow up the nodes and divide by that central subgroup; ramification cancels the discrepancy-one exceptional quadrics, giving a smooth $K$-trivial intermediate model. The residual $C_2$ quotient then has a projective smooth crepant resolution by the three-dimensional McKay theorem.

With the stated actual polarization and invariant section space, rounding gives a new-field integral movable volume at most $V/4$, and at most $V/2$ at the intermediate stage. No automatic occurrence or universal source-Hodge transfer is asserted. The separate bounded-actual-target intersection-Hodge criterion retains actual projective boundedness, not merely birational boundedness of a target field.

## Quadratic defects and flag endpoints have actual deformation restrictions

[quadratic-field-selector.md](quadratic-field-selector.md) concerns the actual single-quadratic-generator LINE-conductor case with ample free $H$. The inverse-conductor curve has $p_*N_{D/X}\simeq\mathcal O_{\mathbf P^1}(-1)^{\oplus4}$ and continues uniquely in small polarized source deformations. The quadratic multiplication defect remains one locally. Every irreducible smooth ample-polarized family through this source has no quadratically normal fibre. The note does not assert that all remote fibres still have the same conductor structure; vertex, point, higher-generator, and singular-ample-model cases remain outside this persistence theorem.

[linear-defect-source.md](linear-defect-source.md) controls the two-generator case. The actual inverse image of the reduced conductor has a surface-cycle degree at most $2r-4<V$. Its prime components admit the stated individual crepant contractions; Picard number one excludes this surface cycle. The thick conductor is not identified with the cycle, and no whole-conductor bound or compatible finite map is inferred.

[flag-smoothing-production.md](flag-smoothing-production.md) records actual limitations of the proposed projective flag operations. The specified unprojection pencil retains a projective-space component, and its marked low-degree centre cannot persist inside the asserted integral smoothing. For the constructed large polygon edge, second-order equations impose the stated quadratic obstruction. Affine polygon cones are nevertheless smoothable for every size. A smoothing extending to the specified projective completion requires size at most nine, which does not exclude every deformation of the full flag threefold. No first-order weight argument is promoted to an all-orders compactification theorem.

## Active boundary

The external October top-form rank premise remains separate and conditional under the existing [conditional record](conditional-top-form-hodge-bound.md). None of the current adjoint, Picard, branch, or graded results depends on it.

The unresolved source quantities are the adjoint minimum and its canonical gap, the exceptional-prime/class-group charge at a bounded-Cartier-rank endpoint, actual branch and finite-model data, hidden frame symmetry, and an admissible integral graded lift. The research goal remains active. Separately assigned next-batch files are not part of this checkpoint.
