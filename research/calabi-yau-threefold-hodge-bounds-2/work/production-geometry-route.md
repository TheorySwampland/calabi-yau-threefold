# Production on an actual model

Date: 2026-10-28. Batch baseline: `54d18002e5380ae9095ef8c9e8b8866ae6fce63d`. **The unrestricted Hodge-bound proposition remains unresolved, and the goal is active.** This batch produces actual conductor reductions, extends the bounded nonordinary cubic sector, and replaces the impossible cubic zero-excess condition by a marked-boundary criterion allowing nonzero excess. The preceding [geometry synthesis](geometry-route.md) retains the established finite endpoint, nodal quotient, Enriques target, and adjoint reductions. New deductions await separate mathematical review.

[ENTRY.md](../ENTRY.md) and [input authority](../input/README.md) continue to govern the work. The historical quota pause was completed and superseded by Owner's renewed instruction. The current result and continuation records summarize this frozen production batch.

## A smooth scroll conductor produces a genuine genus-one fibration

[The conductor-model theorem](conductor-model-production.md) treats the actual free minimum selector with two primitive quadratic generators and a divisorial normalization defect supported on a rational normal scroll $Z=S(d_1,d_2)$. Atomicity gives
$$
r-3\le t:=\deg Z\le r-2.
$$
When the scroll is smooth, the full conductor is cyclic along it. This identifies the **actual full inverse conductor scheme**, including possible multiplicity or reducibility, as a finite flat double cover of $Z$, with dualizing bundle pulled back from $(t-3)$ times its ruling.

If $H$ is ample, this scheme is already an effective Cartier divisor on the smooth source. If the ample-model map is small with isolated terminal Gorenstein singularities, an intrinsic projective Rees modification first makes it Cartier. Actual $H$-trivial smooth flops then give a smooth Calabi–Yau model with an integral effective nef divisor $D^+$ satisfying
$$
\boxed{(D^+)^3=0,\qquad
(D^+)^2H^+=2(t-3)>0,\qquad
(H^+)^2D^+=2t<V.}
$$
Log abundance makes $D^+$ semiample and produces a genus-one fibration onto a normal projective surface. This places the source in the inherited fibred bounded class and excludes this smooth-scroll surface defect from the remaining nonfibred sector. The isolated terminal small-model hypothesis is available in the established range $7c<2V-24$.

The cone support is excluded when $H$ is ample, or when all inverse-vertex points are regular on the ample model: the finite conductor algebra's canonical-module generator count forces $t=3$, incompatible with the actual large-$r$ range. A cone vertex meeting a singular point of the small ample model remains open because the required Gorenstein surface scheme has not been produced there. Higher generator count and curve or point defects also remain.

## The intrinsic conductor projection has a bounded RC sector

[The actual projection](projection-source-production.md) and [its extraction-support argument](integral-lift-production.md) use a smooth Picard-one source, an ample free actual minimum $H$ in the stated residual range, one primitive quadratic generator with line conductor, and a **smooth elliptic full inverse conductor** $D$. On
$$
W=\operatorname{Bl}_D X,\qquad M=\pi^*H-E,
$$
the complete conductor system is free and gives an actual map of degree
$$
\boxed{1\le e\le4,\qquad M^3=V-6.}
$$
Its Stein birational morphism is small. The degree bound comes from the actual normalization module: after localization eliminates the quadratic generator, the generic fibre is cut out by quadrics in two variables.

The exceptional surface maps finitely onto a surface $S$ spanning $\mathbf P^3$, with $\deg(E\to S)\deg S=4$. Section atomicity excludes **every other prime** of $W$ whose image is contained anywhere in $S$. This controls both extra sheets and source primes mapped into curves or points of $S$.

On the normal lower target, the extraction-image support is a single prime $B$. A rational function with poles only on $B$ pulls back to one with poles only on $E$, and is therefore constant on the original projective $X$. After any smooth target resolution, the same argument includes **all** its exceptional divisors. Consequently the complete extraction-image support satisfies
$$
\boxed{\kappa_{\rm exc}=0.}
$$
If the actual projected field is rationally connected, the inherited nonbig-extraction theorem with degree parameter four gives a uniform integral movable-volume and source-Hodge bound.

Properness and rational connectedness are not forced. The birational case $e=1$ and proper non-RC fields remain. Smoothness of $D$, amplitude and minimum atomicity, and Picard number one are retained. The cube $V-6$ is not itself a crepant minimum decrease: $K_W+M=\pi^*H$. The boundedness result uses the actual finite degree and full support calculation instead.

## A finite even branch cluster reaches the bounded cubic sector

[The one-blowup theorem](nonordinary-branch-surface.md) extends the preceding ample ordinary-branch result. For the actual non-Galois cubic RC normal closure, assume its half-branch bundle $N$ is ample, its branch singularities are isolated, and blowing up each singular point once makes the strict branch surface smooth. Tangent curves may be singular or reducible, and need not meet the exceptional plane transversely. Then all multiplicities are at most five, the **original** normalization is canonical, and the original source has a finite cubic RC quotient. This gives the inherited uniform source-Hodge and normal-closure-volume bounds.

[The finite-cluster theorem](nonordinary-branch-production.md) removes a depth bound for a further class. It treats any actual finite sequence in which:

* Each high centre has even multiplicity at least six and a reduced projectivized tangent curve.
* Each centre lies on at most one earlier exceptional prime.
* The final remaining singularities have multiplicities two through five and smooth strict branch transforms after one additional point blowup each.

The number and depth of the high blowups are unrestricted. An actual configuration with even one high step is impossible. With no high step, the original normalization is canonical and the same bounded finite cubic sector applies.

The new plane-curve estimate proves nefness on the modified **earlier** exceptional surfaces as well as the final one. Thus the surviving final prime can be used in the global contact argument without assuming the corrected adjoint is nef.

Odd high centres, repeated tangent components, and centres on exceptional intersections remain outside the cluster theorem. A two-step local odd-centre example makes the corrected adjoint negative on a ruling, so evenness cannot be dropped by that argument. This local example is not a projective cubic-cover or Hodge counterexample. Positive-dimensional branch singularity and nonample $N$ remain separate cases.

## A marked boundary accommodates necessary cubic excess

[The excess-boundary theorem](excess-boundary-production.md) replaces vanishing excess by a condition that permits the fixed divisor forced in the actual cubic nonruled sector. In the same authored degree-two-through-four RC pencil setup, put
$$
K_W^\Omega=q^*C+Z,\qquad
\zeta=\frac1d q_*Z,\qquad
\boxed{\Lambda=\Delta-\zeta,}
$$
where $\Delta$ is the ordinary averaged branch divisor.

The sub-pair automatically has
$$
A_{Q,\Lambda}(u)\ge1/d,\qquad
K_Q+\Lambda\sim_{\mathbf Q}C,\qquad \kappa(C)=0,
$$
even when $\Lambda$ has negative coefficients. At a target prime,
$$
\lambda_D=1-\frac1d\sum_i f_i(z_i+1),\qquad
z_i=A_X(v_i)-1-r_i\operatorname{mult}_D C\ge0.
$$
Positive coefficients are at least $1/d$.

The new boundedness criterion requires **both** of the following on the same actual target:

* $\Lambda\ge0$.
* Every full divisorial branch prime outside $C$ has strictly positive $\Lambda$-coefficient.

An ordinary good log MMP then contracts $C$. The surviving effective log Calabi–Yau boundary marks the **full** branch support. Bounded marked-pair geometry bounds the normal-closure canonical volume divided by its degree over $F$; the inherited general-type and nongeneral-type cover theorems give a uniform source-Hodge bound. Nonzero $q_*Z$ is allowed. This construction does not assert that the surviving finite source normalization is canonical or $K$-trivial.

The cubic source-branch preparation is actual. Resolve the full branch support together with $\operatorname{Supp}\Lambda$ to simple normal crossings on a smooth target. Every original source prime branched in the $S_3$ normal closure is then represented by a target prime; no such source branch remains hidden over a curve or point. The finite list of potential hidden valuations would meet a cubic-inertia component, but commuting local normal-crossing inertia cannot contain the required transposition.

At these visible source-branch primes the $\Lambda$-coefficient is $1/3$ or zero. In the zero case the companion source valuation is an ordinary curve blowup, and the source branch prime is birationally ruled. Negative coefficients never lie beneath an actual source branch prime.

The preparation supplies neither effectivity nor complete marking. A crepant target resolution can lose effectivity, and visible zero-coefficient branch components remain unmarked and unbounded in number or degree. Replacing $\Lambda$ by its positive part changes the adjoint to $C+\Lambda^-$, whose Kodaira dimension is uncontrolled. Those operations cannot be combined with the conditional boundedness theorem without producing its same-model hypotheses.

The common-pencil identification in the cubic fixed-divisor calculation is essential: $Z|_S$ is precisely its actual canonical fixed part and $C|_T$ its image hyperplane class. Since that calculation gives $h_*(Z|_S)\ne0$, the actual cubic nonruled $p_g=q=0$ sector with $p_g(S)\ge30$ has **nonzero horizontal $q_*Z$**. The old zero-excess implication remains correct but is empty there. The effective fully marked boundary is the present replacement; its two extra hypotheses remain unproduced.

## A projective orbifold equality gives an absolute bound

[The projective charge theorem](global-hodge-charge.md), with the full group and Hodge calculation in [orbifold-flat-hodge-charge.md](orbifold-flat-hodge-charge.md), applies to an actual projective crepant resolution $F:X\to Z$ with $X$ smooth strict Calabi–Yau and $Z$ canonical Gorenstein. For an ample Cartier $B$ on $Z$, set
$$
\Delta_B=c_2(X)F^*B-
\sum_C\left(n_C+1-\frac1{|G_C|}\right)(B\cdot C)
=\widehat c_2(Z)B\ge0,
$$
where $C$ runs over the singular curves, with generic transverse ADE rank $n_C$ and local group $G_C$.

The new theorem proves the absolute bounds
$$
\boxed{\Delta_B=0
\Longrightarrow
\operatorname{def}_{\rm Cl}(Z)=0,\quad
R(F)\le185{,}794{,}496,\quad
h^{1,1}(X)+h^{2,1}(X)\le185{,}794{,}514.}
$$
It needs neither a bound for $\rho(Z)$ nor an external middle-Hodge premise.

Projective uniformization identifies the equality target as an abelian-threefold quotient. Removing translations gives a faithful finite subgroup of $\operatorname{GL}_6(\mathbf Z)$, of order at most
$$
M_6=2^{10}3^4\cdot5\cdot7=2{,}903{,}040.
$$
For each remaining element, its fixed locus has at most $64$ points or at most $16$ elliptic components. The proved global cohomological McKay comparison bounds the actual source Hodge sum by $18+64(M_6-1)$, and bounds the entire discrepancy-zero divisor inventory. This controls point-centred primes that the surface Chern formula itself cannot count.

The equality is intrinsic to the endpoint: vanishing at one ample class makes the orbifold Chern functional vanish. It can hold while $c_2(X)F^*B>0$, because singular-curve charge can exhaust that resolution pairing. Thus nonvanishing of the resolution Chern functional during Wilson's construction does not exclude this bounded sector.

The original minimum polarization generally does not descend to $Z$. Its asymptotic ratio $c_2(X)H/H^3\to0$ supplies no equality $\Delta_B=0$. The positive-orbifold-Chern endpoint case remains open; the theorem does not produce a contraction reaching the equality case.

## The final quartic quotient now controls the source

[The quartic endpoint comparison](quotient-endpoint-production.md) closes the preceding intermediate-quotient gap for a group of total order four. Retain the actual nodal Cartier-$K=0$ target $W$, its projective smooth small source resolution, and a regular faithful volume-preserving $G=C_4$ or $V_4$. A normal involution $J$ must fix every node antipodally; its smooth fixed curves are allowed.

The previous construction produces a smooth intermediate $U$. Resolving the residual involution quotient now gives a final smooth strict Calabi–Yau $Z$ with the exact controlled inequality
$$
\boxed{s(X)\le4s(Z)+2(r-r_G)\le4s(Z)+2(r-1),}
$$
where
$$
s(T)=h^{1,1}(T)+h^{2,1}(T),\qquad
r=\rho_{\rm Cartier}(W),\qquad
r_G=\dim\operatorname{Pic}(W)_{\mathbf Q}^{G}.
$$
The correction remains on the Cartier space of the original nodal endpoint. It does not become a source Picard rank, node count, or class-group defect. If the **same** $W$ has $r\le13$, its contribution is at most $24$.

The proof compares the exceptional-divisor permutation representation and the local node-class representation together on the common blowup. This controls the anti-invariant classes on $U$ before applying the second involution Hodge identity. It does not require a full-group action on the chosen small resolution.

An actual Galois quartic field supplied by the earlier Picard-one trace–socle construction has a regular volume-preserving action on the original smooth source. Taking $W=X$ gives both
$$
\boxed{\mu_{\rm mov}(Z)\le\lfloor V/4\rfloor,\qquad s(X)\le4s(Z).}
$$
The field still requires the established hidden-symmetry hypothesis; degree four alone does not produce it.

No common Wilson/group endpoint is constructed. Averaging a nef contraction divisor contracts the intersection of its orbit's null faces and need not retain the desired rank decrease. Nodality, the antipodal action, and the actual Cartier polarization for the volume decrease remain separate requirements. Larger residual groups and repeated field production remain outside the new comparison.

## Zero canonical charge restores an integral Calabi–Yau minimum

[The adjoint-model theorem](adjoint-model-production.md) gives a new bounded sector at an attained $\mu_{\rm adj}$-minimizer. If
$$
\boxed{K_T^\Omega L^2=0,}
$$
the $L$-ample model contracts the full canonical divisor and has canonical Cartier $K=0$. A directed smooth-flop construction from the original Calabi–Yau source then produces an integral nef-big Cartier class $P$ on a smooth model with
$$
\boxed{P^3=L^3=\mu_{\rm adj}(X)=\mu_{\rm mov}(X).}
$$
Integrality follows from the common pullback of the original integral $L$; no Cartier-index multiplication is used.

The actual Calabi–Yau minimum inequalities now apply on that produced smooth model. Outside the already bounded fibred class, they force $L^3\le729$. Thus this is a uniformly bounded sector, not an application of source atomicity to a nonminimal model.

For positive canonical charge, the note chooses a minimizing pair maximizing $A^3$, then minimizing Picard rank. This removes every admissible zero-cost smooth blowdown. It identifies the remaining degree-zero curve failures by normal bundles $(-1,-2)$ and $(-2,-2)$, with explicit singular endpoints.

There are also genuine integral repairs across a single double-point or index-two point contraction: $L_{\rm new}=K_T+M-E$ has smaller objective under the stated descended-generation, finite-fibre and cube hypotheses. Those hypotheses are not produced for every canonical-negative $M$-null curve. Simultaneous exceptional support still needs its own nef test.

## Integer rounding descends from a divisible trace

[The canonical-section construction](canonical-section-production.md) treats a simultaneous blowup of disjoint smooth curves and points on a smooth Calabi–Yau model. It first makes the integral source trace nef through the required actual ordinary flops. Dividing a numerically divisible trace, rounding its vanishing orders, and contracting precisely the low-weight centres then produces an **integral smooth pair with both nef-big conditions verified**.

If the trace is $t$ times an integral class, the new objective satisfies
$$
(L')^3\le\frac{(2t-1)^2}{t^3}L^3\le\frac{25}{27}L^3
\qquad(t\ge3).
$$
For a point-only presentation, every $t\ge2$ gives the stronger factor
$$
(L')^3\le\frac{3t-1}{2t^3}L^3\le\frac5{16}L^3.
$$
Thus a minimum in the point-only class has primitive trace, and no disjoint curve-and-point minimum has trace divisible by at least three. A twice-divisible survivor requires a genus-at-least-two curve of odd adjoint weight at least thirteen satisfying the note's additional narrow numerical condition; that condition is necessary, not an existence assertion.

The same smooth contraction of low-weight canonical support proves a genuine indecomposability statement at a minimum in this class:
$$
A\ne P+Q
$$
for integral nef-big $P$ and integral nonzero nef $Q$. This property is obtained from an actual admissible smaller pair, rather than transferred from the original selector.

For a primitive point trace, the exact canonical section surplus remains
$$
h^0(L)-h^0(A)=\sum_j r_j^2-h^1(A).
$$
Neither the square-weight sum nor the upper-jet superabundance is uniformly bounded. Overlapping or successive non-disjoint blowups can break the older exceptional-surface nef tests and lie outside this rounding construction.

## The adjoint pencil produces a big subtraction and a smooth reduction

[The adjoint-pencil construction](adjoint-pencil-production.md) retains the actual connected moving-surface pencil on an admissible smooth pair $(T,L)$, with
$$
A=L-K_T,\qquad a=A^3,\qquad d=A^2S\le35,\qquad AS^2=0.
$$
Its exact base-resolution calculation gives
$$
\boxed{\operatorname{vol}(A-tS)\ge a-3td\qquad(t\ge0).}
$$
Thus $M=A-S$ is big when $a>3d$, in particular in the large-$a$ pencil branch $a>1225$.

There is a new actual smooth operation. If $M$ is nef-big and every $M$-null curve has nonnegative canonical degree, a finite sequence of contractions of exceptional planes to smooth points yields an admissible pair $(T_*,L_*)$ with
$$
L_*-K_{T_*}=M_*\text{ nef-big},\qquad
\boxed{L_*^3=\operatorname{vol}(L-S)<L^3.}
$$
The model stays smooth and the divisor stays integral; no singular-model or Cartier-index allowance is inserted.

At an attained adjoint minimum this implies the threshold separation
$$
\boxed{\tau_{\rm nef}(A;S)\le1,\qquad
\tau_{\rm big}(A;S)\ge\frac a{3d}.}
$$
Indeed, nefness of $A-tS$ for any $t>1$ would make $A-S$ a nef-big convex combination whose null curves have $AC=SC=0$, hence $K_TC=LC\ge0$. The smooth reduction would contradict minimality.

When $A-S$ is nef **and big**, a minimizing pair must therefore have an $(A-S)$-null curve with $K_TC<0$. Such a curve satisfies $AC=SC>0$, lies in the effective canonical support, and is not one of the $A$-null pencil base curves. Crossing this specific null-locus obstruction or repairing nonnefness is the remaining model-production step.

The twisted direct-image calculation supplies no bound for the canonical ratio $\theta=K_TA^2/A^3$: its available splitting inequality cancels the generic-fibre canonical pairing exactly. This is a limitation of that inference, not a realization claim for arbitrary bundle data. The new theorem also leaves the degree-two covering-curve branch open.

## A bounded weighted branch degree suffices for map selection

[The rational-map selection theorem](rational-map-selection.md) fixes an embedded rational field $K\subset F=\mathbf C(X)$ of degree $e$. Among its identifications with $\mathbf C(\mathbf P^3)$, the weighted divisorial branch degree has an attained integral minimum
$$
\beta_{\min}(F/K)\ge4e.
$$
For a chosen presentation and smooth graph, $M=g^*\mathcal O(1)$ satisfies
$$
K_WM^2=\beta-4e.
$$
Equality $\beta=4e$ is precisely the existence of a nonextracting finite canonical $K$-trivial normalization for that presentation.

The new sufficient condition is weaker than equality. Normal finite covers of $\mathbf P^3$ with bounded degree and bounded reduced branch degree occur in finitely many finite-type families. The proof stratifies branch hypersurfaces, parameterizes their finite étale complement covers, and retains the needed normal-fibre strata after normalization. Since reduced branch degree is at most $\beta$, bounded $e$ and $\beta_{\min}$ give birational and Hodge boundedness **even if extracted divisors remain**.

A standard cubic Cremona transformation at four noncoplanar points gives an actual same-field improvement. If $m_i$ are the weighted branch multiplicities there and $b(v_i)$ the ramification weights of their ordinary blowup valuations, then
$$
\boxed{\beta'=3\beta-\sum_i m_i+\sum_i b(v_i).}
$$
Thus $\sum_i(m_i-b(v_i))>2\beta$ strictly lowers the invariant. Iteration terminates, and a minimizing presentation satisfies the reverse inequality for every such quadruple. No theorem forces a decreasing quadruple or bounds the resulting local or global minimum. The existing field-degree bounds therefore still need one suitable bounded-branch presentation.

## The elliptic torsor is controlled by an actual image degree

[The elliptic target theorem](elliptic-target-production.md) retains the actual degree-three or degree-four complete canonical-image field over $k=\mathbf C(t)$, with a properly elliptic geometric generic target. Let $L$ be the actual descended image polarization on a smooth target surface $T$, $G$ its Iitaka fibre, and
$$
p=p_g(S)\ge30,\qquad \delta=L^2,\qquad a=L\cdot G.
$$
For the generic genus-one curve over $\mathbf C(t,u)$,
$$
\boxed{\operatorname{per}(E)\mid\operatorname{ind}(E)\mid a,}
$$
and every geometric multiple-fibre order divides the same $a$. The actual line bundle supplies a rational field preserving both $t$ and $u$, of source degree $da$.

The sectional-genus estimate gives
$$
a\le(9p+225)/2\quad(d=4),\qquad
a\le18p+258\quad(d=3).
$$
For the quartic image excess $\eta=\delta-(2p-4)$, this sharpens to
$$
a\le18\eta,\qquad [F:\mathbf C(t,u,z)]\le72\eta,\qquad
\#\{\text{multiple fibres}\}\le2+2\eta.
$$
These bounds control the **arithmetic** torsor and not just geometric fibre multiplicities. They remain dependent on $p$ or $\eta$; no absolute target model or Hodge bound follows, and the total variation in $t$ is still uncontrolled.

### The cubic fixed divisor forces nonzero global excess

[The canonical-cover companion](elliptic-canonical-cover-constraint.md) keeps the actual cubic fixed part $K_S=h^*L+Z_S$. Finite duality produces effective target divisors $B,P$ and a line bundle $M$ with
$$
\boxed{h_*Z_S=2B+P,\qquad P\ge B\ge0,\qquad
2M\sim L+K_T-P,\qquad h^0(M)=0.}
$$
In the properly elliptic sector,
$$
P\cdot G\ge L\cdot G
\quad\text{or}\quad
(L-P)^2\le K_T^2-8.
$$
Thus $P\ne0$. Its clean-part argument also proves $P\ne0$ for the actual general-type $p_g=q=0$ cubic target with $p\ge30$.

On a common generic pencil graph, the earlier global construction $K_W^\Omega=q^*C+Z$ has $C|_T=L$ and $Z|_S=Z_S$. Therefore
$$
\boxed{h_*Z_S\ne0\quad\Longrightarrow\quad
q_*Z\text{ has a nonzero horizontal component}.}
$$
The old zero-excess conditional theorem remains correct, but its condition is empty in this current cubic **nonruled** sector. It should not be treated as a universally enforceable gate there. A useful replacement must permit this necessary nonzero excess. The surface divisor can be exceptional over a raw image, so the conclusion is stated on the aligned actual smooth target; no unrecorded model replacement is made.

## Primitive point divisors admit a simultaneous Chern correction

[The projective resolution-charge theorem](projective-resolution-charge.md) works on the original smooth source. Let $E_i$ be prime divisors each admitting a primitive crepant contraction to a point, with $c_2(X)E_i<0$ and $H^2E_i>0$. The theorem allows singular and nonnormal exceptional surfaces.

These divisors are pairwise disjoint. Write
$$
d_i=E_i^3\ge7,\qquad H|_{E_i}\equiv-a_iK_{E_i},\qquad
w_i=2(d_i-6)a_i\in2\mathbf Z_{>0}.
$$
The actual rational divisor
$$
D=H+\sum_i a_iE_i
$$
is nef-big and has
$$
D^3=V+\sum_i d_i a_i^3,\qquad
c_2(X)D=c-\sum_iw_i\ge0.
$$
If $H$ has the selected small ample model, a divisible multiple of $D$ contracts precisely these exceptional primes; additional contracted curves are allowed. The original polarization is not assumed to descend through an unrelated endpoint.

The zero-pairing outcome is already a bounded birational $c_2$-contraction sector. Outside it, the remaining pairing is a positive even integer. Section atomicity further gives
$$
\boxed{n\le\left\lfloor
\frac{c-2}{\max\{2,\sqrt{1+8(r-2)/7}-1\}}
\right\rfloor,\qquad r=h^0(X,H).}
$$
With the residual feedback $c=O(V^{3/4})$, this is $n=O(V^{1/4})$, not an absolute count. Primes that become primitive only after other contractions, nonnegative-Chern point divisors, rational-base curve divisors, and class-group defect remain outside this count.

## Singular centres must exceed the smooth-or-nodal disjoint regime

[The singular-centre theorem](singular-centre-production.md) retains the actual first point packing. For a smooth centre on the packed model with normalized source image, the derivative ramification has exact degree
$$
\tau=s-r,
$$
where $s$ is its total old-plane intersection multiplicity and $r$ its number of normalization branches over the packed points. This is a ramification correction, not a conductor or delta invariant.

A hypothetical **one-step** gap reduction to $o(V^{3/4})$ must have multiplicity at least four at $N-o(N)$ of the original $N$ points, weights tending to infinity, and asymptotically saturated old-plane square bounds. Singularities at only a few packed points cannot achieve that reduction.

There is also a genuinely uniform finite-family result. Any finite family of pairwise disjoint smooth centres **on the packed model**, whose source images have immersing normalization and at most two branches at each original point, satisfies
$$
\boxed{\liminf_{V\to\infty}
\frac{\delta_{\rm fin}}{V^{3/4}}\ge\frac{101}{64}.}
$$
This includes varying numbers and weights of centres and the equivalent successive blowups of those disjoint transforms. The assertion is asymptotic; the note gives its explicit finite-$V$ error bound. It uses both the total adjoint-volume loss and the old-plane square budget, together with the actual minimum-selector curve-degree floor.

No admissible family with uncontrolled higher multiplicities or overlapping later centres is produced or excluded. Those remain the possible ways to evade the proved incidence and additive budgets.

## Node-polarization transport requires a new class

[The node-polarization attempt](node-polarization-production.md) proves a concrete obstruction to carrying an old polarization through a target change. Let a line bundle $L$ on a small node resolution have degree $d$ on its exceptional curve. If its rank-one reflexive pushforward extends flatly across a node smoothing with rank-one torsion-free general fibre, then
$$
\boxed{d=0.}
$$
The boundary first Chern class is $d\in H^2(\text{node link},\mathbf Z)$, whereas the Milnor fibre has $H^2=0$. Passing to the general sheaf's reflexive hull cannot change that boundary class. Finite base change does not remove the obstruction. The same determinant obstruction applies to the stated higher-rank families.

Consequently, when a further target change contracts and smooths a node curve of **positive degree for the old minimum**, passing from line bundles to rank-one reflexive sheaves does not transport that minimum. A replacement class annihilating the new smoothed curve is necessary. Vanishing of its degree alone does not produce a global deformation or an upper bound for its polarization cost.

The tested tilting theorem supplies degree-one detectors only over a complete local base. Its affine construction begins with an existing ample line bundle and preserves that bundle's determinant degrees. It gives neither smaller global detector degrees nor a bounded twist. Moreover, the finite Brauer kernel controlling the global degree lattice vanishes in the function field, so function-field period–index bounds do not control it.

This is a failed production repair with an explicit obstruction. It creates no controlled replacement polarization, projective target, or circuit-rank bound. The actual global support and its numerical cost remain to be produced.

## A nodal metric limit does not charge each core by fixed Chern energy

[The metric obstruction](minimal-polarization-metric.md) retains the actual minimum and the six-dimensional scaling. For unit-volume normalization $\alpha=V^{-1/3}H$,
$$
E_2(g_\alpha)=C_{\rm CW}\,\frac{c_2(X)H}{V^{1/3}},
$$
whereas $E_3=\int|\operatorname{Rm}|^3$ is scale invariant. The known sublinear $c_2(X)H/V$ estimate does not supply a uniform $E_2$ or $E_3$ bound.

More concretely, if the actual nef minimum lies on a nodal small-contraction wall, **every** ample approach to that wall has $E_3\to\infty$, while its $E_2$ approaches the finite Chern pairing. This requires no global smoothing of the nodal target. A conifold annulus has $E_2$ of order $R^2$ but $E_3$ of order $\log(R/\varepsilon)$; a shrinking smoothing core can carry nontrivial topology with $E_2\to0$.

A fixed-minimum quintic family additionally has bounded diameter and metric noncollapse while a nonzero calibrated vanishing sphere shrinks and $E_3$ diverges. Its volume and Hodge numbers are fixed; it is not a high-volume or unbounded-Hodge sequence.

The available noncollapsed singular-set estimate controls a two-dimensional measure and sums of squared radii in real dimension six. It does not count isolated nodes without a positive radius lower bound. The theorem identifies an actual failure of a fixed-Chern-energy cost per core; it produces no integral selector, fibration, or source-Hodge surgery.

## Current mathematical manifest

| Route | Frozen mathematical note |
| --- | --- |
| Two-generator conductor | [conductor-model-production.md](conductor-model-production.md) |
| Actual line-conductor projection | [projection-source-production.md](projection-source-production.md), [integral-lift-production.md](integral-lift-production.md) |
| Nonordinary cubic branch | [nonordinary-branch-production.md](nonordinary-branch-production.md), [nonordinary-branch-surface.md](nonordinary-branch-surface.md) |
| Effective marked boundary | [excess-boundary-production.md](excess-boundary-production.md) |
| Projective orbifold equality | [global-hodge-charge.md](global-hodge-charge.md), [orbifold-flat-hodge-charge.md](orbifold-flat-hodge-charge.md) |
| Final quartic quotient | [quotient-endpoint-production.md](quotient-endpoint-production.md) |
| Integral adjoint model | [adjoint-model-production.md](adjoint-model-production.md), [canonical-section-production.md](canonical-section-production.md), [adjoint-pencil-production.md](adjoint-pencil-production.md) |
| Singular curve centre | [singular-centre-production.md](singular-centre-production.md) |
| Rational map selection | [rational-map-selection.md](rational-map-selection.md) |
| Elliptic target | [elliptic-target-production.md](elliptic-target-production.md), [elliptic-canonical-cover-constraint.md](elliptic-canonical-cover-constraint.md) |
| Projective point charge | [projective-resolution-charge.md](projective-resolution-charge.md) |
| Transport and metric limitation | [node-polarization-production.md](node-polarization-production.md), [minimal-polarization-metric.md](minimal-polarization-metric.md) |

These nineteen mathematical notes and the three synthesis paths form the twenty-two-path production batch after `54d1800`. Earlier mathematical notes remain frozen.

## Remaining general construction

The new source operations settle their stated conductor and branch sectors. The endpoint equalities give genuine absolute bounded sectors, and the quartic comparison closes a previously missing Hodge transfer. The remaining general tasks require further actual geometry:

* Produce an effective fully marked residual boundary, or control its negative and visible zero-coefficient branch support while retaining the cover.
* Treat the singular cone vertex and higher or lower-dimensional normalization defects, or make the line-conductor projection reach a useful target in its birational or non-RC cases.
* Control positive canonical charge at a primitive or overlapping adjoint minimum, repair the identified nef threshold or null locus, or bound its canonical contribution directly.
* Bound the positive-orbifold-Chern residual charge and the exceptional classes outside the primitive negative-Chern point-divisor count.
* Bound a selected $\beta_{\min}$, the actual elliptic image excess or forced fixed divisor, and the remaining total torsor variation.
* Extend the nonordinary branch construction past its even, reduced-tangent and separated-centre conditions, or produce the needed finite symmetry on an actual useful quotient model.

The proposed universal Hodge bound is still unproved. The optional external October middle-Hodge premise remains unadopted, and no result in this batch depends on it. The completed equality-sector bound does not address every positive-pairing endpoint, and none of the local or fixed-source limitations constructs an unbounded-Hodge projective family.
