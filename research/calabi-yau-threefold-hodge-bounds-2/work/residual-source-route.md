# Residual source geometry and Hodge production

Date: 2026-10-28. Batch baseline: 8620a6a. **The unrestricted Hodge-bound proposition remains unresolved and the goal is active.** This batch closes the retained three-generator nonnormal surface sector, bounds every supplied noncanonical quasi-étale target sector with finite source fundamental group, and adds direct source cohomology and primitive-endpoint comparisons. It also introduces an attained polarized-adjoint minimum whose residual geometry differs from the earlier admissible-pair problem. Every new deduction remains pending separate mathematical review.

The target is an absolute bound for $s(X)=h^{1,1}(X)+h^{2,1}(X)$ on all smooth strict projective Calabi–Yau threefolds. A bound for a movable or adjoint volume is one sufficient route; it does not replace the Hodge target. No unbounded-Hodge source family has been constructed.

[ENTRY.md](../ENTRY.md) and the [input authority](../input/README.md) govern the work. The supplied three papers retain their accepted status. The preceding [source-production synthesis](source-production-route.md) and [global-repair synthesis](global-repair-route.md) keep their established results and scopes. This record supersedes their lists of unresolved gates only where a new construction below closes one. In particular, the remaining three-generator surface case and the supplied quasi-étale noncanonical target are no longer open gates.

## The nonnormal three-generator surface sector is closed

Retain the precise Picard-one residual source of [conductor-parameter-production.md](conductor-parameter-production.md#the-remaining-inverse-prime-is-primitive): an ample free actual minimum $H$, $V=H^3\ge730$, $r=h^0(X,H)\ge122$, $c_2(X)H<V+24$, three primitive quadratic generators, and one parameter curve of degree three or four. The full inverse surface cycle is one reduced integral prime $D\equiv H$, generically of degree two over its image. The preceding argument already excluded normality of $D$.

The [fractional-pencil theorem](nonnormal-ruling-descent.md) now works on that original nonnormal divisor. For any nonconstant $t\in\mathbf C(D)$, use the actual restriction space
$$
W=\operatorname{im}\bigl[H^0(X,H)\longrightarrow H^0(D,H|_D)\bigr].
$$
If
$$
\dim(W+tW)\le r+\beta_0,
$$
then, with $T=\mathcal O_X(H-D)$,
$$
\boxed{r\le2\beta_0+3+4h^1(X,T).}
$$
The generated fractional sheaf $\mathcal O_D+t\mathcal O_D$ gives a stable rank-two reflexive sheaf on $X$. The multiplication budget supplies its sections, while the determinant–Grassmann dimension inequality limits their number. This keeps every conductor correction inside the actual fractional sheaf; it does not assume that the pencil extends to a morphism or that the sheaf is invertible along the conductor.

For finite $\pi_1(X)$, the numerically trivial $T$ has $h^1(X,T)=0$. The true degree-three module budget in the retained surface sector gives $\beta_0=8$, hence
$$
\boxed{r\le19,}
$$
contrary to $r\ge122$. Infinite-fundamental-group sources are already in the inherited Hodge-sum-$42$ alternative. Thus the whole stated degree-three/four surface remainder is closed. More generally, the supplied actual budget $\dim(W+tW)\le r+4g-4$ on an integral primitive inverse prime gives $r\le8g-5$ in the finite-fundamental-group case. This is conditional on the true restriction space, prime and parameter; they have not been produced for every higher-generator defect.

An independent [rank-jump construction](nonnormal-incidence-production.md) produces a new source field in the same sector. If a general complete ruling avoided the actual locus where the normalization module needs at least two generators, the original full inverse scheme would be finite flat over its smooth surface neighbourhood. Duality would give $\mathcal Q|_{\mathbf P^1}\simeq\mathcal O_{\mathbf P^1}(-3)$, contradicting generation of $\mathcal Q(2)$. The forced rank jump then supplies either an actual common vertex or an actual ambient line meeting the general rulings. Projection from this centre is an unscaled source subsystem of codimension at most two which contracts the genuine prime $D$ to a curve. Its degree satisfies
$$
\boxed{e(r-5)\le V,\qquad1\le e\le6.}
$$
The established contracted-prime theorem applies with $(k,g)=(2,3)$, including its birational output. This proof also closes the nonnormal sector, through an actual field operation rather than a morphism to the smooth incidence bundle.

The [conductor-square construction](conductor-square-production.md) remains a separate structural result in this now closed sector. The true linear presentation forces
$$
\mathfrak c_X^{**}=\mathcal O_X(-D).
$$
A finite $S_2$-ification $C^+\to C$ inside the same normalization makes the entire source conductor exactly this ideal and gives a finite generically double map $D\to Z^+$ to an integral Cohen–Macaulay surface. It preserves the source polarization and $R_1$. It does not assert that $Z^+$ is normal, that the double map is flat, that the old linear presentation survives the intermediate change, or that the ruling lifts. None of those additional assertions is needed for the two completed exclusions.

The lower-dimensional normalization defect, higher-dimensional parameter locus and growing generator count remain separate. The result is not a statement that all three-generator source formats or all Picard-one sources have been bounded.

## A supplied noncanonical quasi-étale target bounds the whole covering degree

The [strengthened target theorem](quasietale-target-production.md) starts with an actual finite surjective quasi-étale morphism
$$
h:X\longrightarrow S
$$
from a smooth strict projective Calabi–Yau threefold with finite ordinary $\pi_1(X)$ to a normal noncanonical target. The source Picard number is arbitrary. No descended polarization, minimizing-pullback equality, section codimension or covering-degree bound is required.

Jiang's published boundedness modulo flops gives a bounded projective model $S_b$ isomorphic to $S$ in codimension one, with an actual very ample Cartier class $B$ satisfying $B^3\le M_J$. The regular-locus fundamental group is unchanged by this codimension-one isomorphism. Topological triviality of the bounded family together with its singular subset gives finitely many regular-locus groups. The finite étale restriction of $h$ then gives
$$
\boxed{e\,|\pi_1(X)|=|\pi_1(S_{\rm reg})|\le N_J,\qquad e=\deg h,}
$$
where $M_J,N_J$ are absolute existential constants. The whole finite degree is bounded before any source polarization is selected.

Normalize $S_b$ in $\mathbf C(X)$. The resulting $X_b\to S_b$ is finite quasi-étale, and $X_b$ is canonical Gorenstein with $K_{X_b}\sim0$ and isomorphic to $X$ in codimension one. The actual ample class pulled back from $B$ has cube at most $N_JM_J$. Its strict transform on $X$ has the same complete section ring, so is integral movable-big with the same volume. Therefore
$$
\boxed{\mu_{\rm mov}(X)\le N_JM_J.}
$$
The accepted movable-volume transfer gives birational and Hodge boundedness. Actual boundedness of the original varieties is asserted only when an ample Cartier divisor on the original source attains the minimum.

The canonical index cover also lies inside the source field. If $\ell$ is the exact torsion order of $K_S$, the actual volume-form identity constructs
$$
X\longrightarrow T\longrightarrow S,\qquad
\deg(T/S)=\ell\mid e,\qquad \ell\le N_J,
$$
with both maps finite quasi-étale and $T$ canonical Gorenstein. This does not require $h$ to be Galois.

This closes the supplied quasi-étale noncanonical uniruled image left outside the preceding ramified Fano argument. The old explicit ramified section bounds keep their own scope and constants. The infinite-fundamental-group Hodge alternative remains separate; no covering-degree or movable-volume bound for it is supplied here. Producing the finite target is still essential. A rational map with uncontrolled extraction or an unproduced common frame is not a replacement for the finite morphism.

## An arbitrary admissible model preserves the source in its Hodge carrier

The [general carrier theorem](hodge-carrier-production.md) allows any smooth projective model $T$ birational to $X$, without a morphism $T\to X$. Let $K_T^\Omega\ge0$ be its canonical divisor from the source volume form, and suppose $L$ and $L-K_T^\Omega$ are integral nef-big. Write $\nu=L^3$. Retain the actual trace $H$ on $X$ and its small ample presentation
$$
f:X\longrightarrow Y_H,\qquad H=f^*H_Y.
$$
The smallness of this specified trace remains a hypothesis.

For the ample contraction $g:T\to Z$ of the generated multiple $qL$, $q=1536$, no prime represented on $X$ is contracted by $X\dashrightarrow Z$. The key morphism is defined on $T\setminus\operatorname{Supp}K_T^\Omega$ by the full trace system. Every complete $L$-null curve meeting this open lies wholly inside it and is contracted by that morphism. A contracted source prime would consequently contradict smallness of $f$.

Let $\mathcal A_Z$ be the divisors represented on $Z$ but not on $X$, and let
$$
P_2(\mathcal A_Z)=\mathbf Q(-1)^{|\mathcal A_Z|},
\qquad
P_3(\mathcal A_Z)=\bigoplus_{E\in\mathcal A_Z}H^1(\widetilde E,\mathbf Q)(-1).
$$
The accepted cancellation theorem gives noncanonical split injections
$$
\boxed{H^k(X,\mathbf Q)\oplus P_k(\mathcal A_Z)\hookrightarrow IH^k(Z,\mathbf Q),
\qquad k=2,3.}
$$
No source-prime correction is lost. This is a statement about the actual carrier's intersection cohomology, not an asserted ordinary-cohomology pullback for an unresolved rational map.

For a general smooth $S\in|qL|$, put
$$
r_L=\#\operatorname{Supp}K_T^\Omega
-\#\{E\subset T:g(E)\text{ is a point}\}\ge0.
$$
The exact restriction kernel gives
$$
\operatorname{im}[H^2(T)\to H^2(S)]
\simeq H^2(X)\oplus\mathbf Q(-1)^{r_L}
$$
and hence
$$
\boxed{h^{1,1}(X)+r_L\le2\,417\,113\,856\,\nu+46\,080.}
$$
This Picard bound covers arbitrary overlap and infinitely near modifications satisfying the final positivity and small-trace hypotheses. The theorem alone does not bound $IH^3(Z)$ or compare $c_2(X)H$ to $\nu$.

## Unequal nodal weights give both a gap and a full Hodge estimate

The [weighted-overlap theorem](weighted-overlap-production.md) retains the actual point packing and then blows up strict transforms of smooth curves in any order. Every curve meets an old exceptional plane; their union has ordinary pairwise nodes and no triple point; the retained normalization-branch condition holds at the packed points. Positive extraction weights may differ. Only the final two integral nef-big divisors are required.

At a node, final nefness forces the earlier adjoint weight $u$ to satisfy $u\ge v$, where $v$ is the later weight. The two final strict exceptional surfaces retain charges $v^2$ and $2uv-v^2$. Their nef inequalities pay the full unequal-weight correction. Uniformly in the graph, order, weight and ramification,
$$
\boxed{\liminf_{V\to\infty}
\frac{L_Y^3-(L_Y-K_Y)^3}{V^{3/4}}\ge\frac14.}
$$
The same gap conclusion extends to components avoiding the old planes when they admit a rooted attachment forest with weights nonincreasing away from crossing roots. Arbitrary rational attachment maxima are not covered.

In the main all-crossing sector every curve-exceptional prime has positive $L_Y^2$-degree. Thus only old rational point planes may be contracted by the carrier. The [Hodge companion](hodge-carrier-production.md#the-actual-unequal-weight-nodal-overlap) keeps every curve genus:
$$
\boxed{IH^3(Z,\mathbf Q)\simeq H^3(X,\mathbf Q)
\oplus\bigoplus_iH^1(C_i,\mathbf Q)(-1).}
$$
The node correction in the Chern calculation is also paid by the two actual nef surface restrictions, giving
$$
\boxed{c_2(X)H\le c_2(T)L\le12\nu+36.}
$$
With the retained small terminal Gorenstein ample presentation of the trace, the source Euler–Chern inequality and the preceding Picard bound give
$$
\boxed{s(X)\le4\,834\,228\,288\,\nu+93\,888-2r_L.}
$$
This is direct Hodge control by the supplied objective. It does not require a bound for the original minimum volume or a small carrier. The attachment-forest gap extension does not automatically inherit this full-Hodge conclusion: the Chern comparison uses the all-crossing condition. Nonnodal intersections, triple points, later changes to the local node curves and arbitrary infinitely near centres remain outside this calculation.

## The same canonical degeneration gives a direct endpoint comparison

The preceding primitive-endpoint construction supplies one actual canonical degeneration, after source flops, to a smooth birationally primitive $B$. Its minimum-volume comparison $\mu(X)\le C_3\mu(B)$ remains valid with the universal factor used once.

The new [central intersection-Hodge theorem](rational-inventory-production.md) gives an additional direct comparison. For an actual projective family with reduced normal irreducible Gorenstein canonical central fibre $Y$, smooth strict general fibre $B$, and smooth strict projective crepant source $X\to Y$, it proves
$$
\boxed{IH^3(Y,\mathbf Q)\hookrightarrow
\operatorname{Gr}_3^WH^3_{\rm lim}(B,\mathbf Q),
\qquad ih^{2,1}(Y)\le h^{2,1}(B).}
$$
The injection is a noncanonical injection of pure Hodge structures into the indicated weight piece. It is not a claimed Hodge-structure injection into an arbitrarily chosen smooth fibre.

The proof chooses the distinguished component birational to $Y$ in an actual semistable model. Its boundary double surfaces are exceptional over $Y$. The orthogonal complement of the exceptional-support kernel in its middle cohomology has zero restriction to every such surface and meets no incoming Gysin boundary. It survives the complete weight-three row, including the triple-intersection summand. Thus the new comparison is not an application of general frontier-Hodge invariance.

Cartier specialization also gives $\rho(Y)\le h^{1,1}(B)$. If $\delta=\operatorname{def}_{\rm Cl}(Y)$ and the sum ranges over all exceptional primes of $X\to Y$, the exact inventory gives
$$
\boxed{
s(X)\le s(B)+\delta+\sum_E\bigl(1+q_{\rm geom}(E)\bigr).
}
$$
The same central $Y$ must be used throughout. It is not automatically a separately chosen Wilson endpoint. Rational exceptional primes contribute no middle-Hodge cost but still contribute one degree-two class each; nonrational primes retain their actual geometric irregularity. Neither $\delta$, the rational prime count, the irregularity sum nor the primitive endpoint is uniformly controlled.

The [primitive absorption theorem](primitive-geometry-production.md) adds one geometric inventory constraint. Suppose a primitive source has an actual projective contraction whose entire exceptional fibre over its sole point is a smooth del Pezzo $E$ together with $N$ disjoint transverse attached $(-1,-1)$-curves. Assume all required projective flops over that same target exist and their transformed surface is del Pezzo. Then
$$
\boxed{N\le K_E^2-5,\qquad c_2(X^+)E^+\le2.}
$$
This allows at most four attachments to a plane and three to degree eight. A lower final del Pezzo degree would produce a global smoothing with strictly smaller $b_2$, contrary to primitivity.

The common target, complete fibre, projective flops and del Pezzo position conditions are retained. An $\mathbb F_1$ negative section in a primitive point contraction has class relation $[f]=2[s]$, so its local $(-1,-1)$ normal bundle does not by itself produce a projective flop of that section. No bound for an arbitrary rational inventory or for all primitive Picard-one endpoints follows.

## A small birational adjoint image produces a different admissible class

The [small-image construction](point-relocation-production.md) starts with any smooth model $T$ birational to $X$ and integral nef-big $L,A=L-K_T$, with $A^3\le B$. If the complete system $|A|$ is birational, its actual image has degree at most $B$ and bounded ambient dimension. Finite stratification and resolution provide a bounded collection of smooth birational representatives $Y$ with relative very ample class $P$.

The actual new divisor
$$
\boxed{Q=K_Y+6P,\qquad Q-K_Y=6P}
$$
has both required nef-big properties, by the cone theorem and effectivity of the transported canonical divisor. Its cube is bounded by an existential $C(B)$ over the bounded smooth family. Therefore this sector has $\mu_{\rm adj}(X)\le C(B)$ and uniformly bounded source Hodge numbers. The construction changes the class and smooth model; it does not assert that the old midpoint becomes admissible.

In the actual distinct-point source-minimum presentation, put $\omega=A^3$ and $a=h^0(T,A)$. Outside the Hodge-$42$ alternative,
$$
\boxed{a\ge6,\qquad a>\omega/2+3}
$$
force the complete image to be three-dimensional and birational, by $e(a-3)\le\omega$. Thus the small branch $\omega\le728$ has a concrete sufficient section criterion. Its source codimension is at least $V/6-B-3$, consistent with the required growing section loss. Too few sections, a lower-dimensional first image or a proper field remain outside this theorem.

The note also supplies a local obstruction which does not assume dominance of old ordinary weights. For an actual smooth modification $f:Z\to\mathbf P^3$ over finitely many points, with $h=f^*\mathcal O(1)$, exceptional $D$, $rh-D-K_f$ nef and $-D$ relatively nef,
$$
\boxed{(r-2)h-D\text{ is nef},\qquad D^3\le(r-2)^3.}
$$
An actual globally glued replacement carrying these local certificates cannot reduce the old objective. The existence of those local certificates for every point replacement is not asserted.

## An attained polarized-adjoint minimum changes the endpoint problem

The [new adjoint invariant](adjoint-endpoint-generation.md) is
$$
\boxed{\beta(X)=
\min_{\substack{T\ {\rm smooth\ projective,\ birational\ to}\ X\\
M\ {\rm integral\ nef\text{-}big}}}
\operatorname{vol}_T(K_T+M).}
$$
Birkar's generalized-pair volume DCC gives attainment, using zero boundary and one nef Cartier term of coefficient one. The adjoint is big but need not be nef or generated. Birkar–Zhang gives a universal birational multiple of it. Consequently an upper bound for $\beta$ yields bounded-degree birational source images and hence the accepted Hodge transfer. The precise comparison is
$$
\boxed{1\le\beta(X)\le\mu_{\rm adj}(X).}
$$
No equality or reverse linear bound is claimed. A descent of $\beta$ is not necessarily a new admissible pair for $\mu_{\rm adj}$.

Among actual minimizers choose one minimizing $a=M^3$. Blowing up a point with $M'=\pi^*M-E$ preserves the complete adjoint section ring:
$$
K_{T'}+M'=\pi^*(K_T+M)+E.
$$
When $a>1$, nefness would contradict the secondary minimum, so $\epsilon(M;x)<1$ at every point. The Ein–Küchle–Lazarsfeld argument gives
$$
\boxed{a<27\quad\text{or}\quad
\text{a moving prime-surface family with }1\le M^2S\le3.}
$$
For $a\ge27$ the latter is an actual complete connected pencil with $h^0(T,S)=2$ and $MS^2=0$; it is not asserted free. Any decomposition $M\equiv P+Q$ with $P$ integral nef-big and $Q$ integral nef nonzero would strictly lower the adjoint volume. Thus a usable nef subtraction is excluded at this minimum without constructing a globally nef adjoint endpoint.

The exact first-system conclusion is
$$
\boxed{\dim\phi_{|M|}(T)\le2}
$$
at a normalized minimizer, allowing an empty system. If it were generically finite, resolving its whole base would yield a generated normalized minimizer. Its Seshadri constant is at least one at a general finite-fibre point, so the point operation would force cube one and rationality, contrary to the Calabi–Yau function field. No strict cube loss from every nonempty base ideal is assumed.

The remaining possibilities are a bounded nef cube with uncontrolled canonical adjoint volume, or the low-degree moving pencil with a genuine failure of nefness after subtraction. Small $a$ alone has not supplied a bound for $\beta$. The fixed-codimension obstruction remains relevant because $\beta\le\mu_{\rm adj}$.

## A bounded whole base produces a compatible canonical model

The [full-base construction](conductor-finite-model-production.md) starts with an actual unscaled source subsystem and its whole base scheme $B$, of dimension at most one. On a smooth principalization write
$$
Q=\pi^*H-Z,\qquad Q\text{ generated by the original subsystem}.
$$
The exact moving cube is
$$
\boxed{Q^3=V-3\deg(H|_B\cap s_1(B,X))-\deg s_0(B,X).}
$$
Since $c_1(X)=0$ and $\dim B\le1$, the Segre class is the intrinsic Chern–Fulton class. Thus
$$
\delta=V-Q^3
$$
is determined by the whole polarized scheme $(B,2H|_B)$ and is bounded in the supplied finite-type family. Nilpotents and embedded points remain in this calculation; a reduced-support degree or an embedded-point length is not substituted for the Segre correction.

On the actual normalized blowup, write the whole exceptional Cartier divisor as $Z_\Gamma=\sum_i b_iE_i$. Two nonnegative nef charges split $\delta$, and relative ampleness pays every Rees prime:
$$
\boxed{\sum_i b_i\le\delta.}
$$
For a Rees valuation with source centre of codimension $c$, the leading ratios of actual ideal generators and their differential wedge give
$$
\boxed{A_X(E_i)\le c\,b_i.}
$$
This is a Rees-divisor statement, not a bound for every later extracted valuation of the same ideal order.

When $V>\Delta\ge\delta$, the actual Stein image is a finite normal model $Y'\to Y\subset\mathbf P(U^*)$ of the source field, with ample generated Cartier $A$ and effective integral canonical Weil divisor satisfying
$$
\boxed{A^3=V-\delta,\qquad A^2K_{Y'}^\Omega\le3\delta.}
$$
The visible canonical divisor has coefficient sum at most $3\delta$. The normal finite model itself is not asserted $\mathbf Q$-Gorenstein or canonical.

Its actual canonical modification $\kappa:Y^{\rm can}\to Y'$ retains $P=\kappa^*A$ and gives
$$
\boxed{P^3=q=V-\delta,\qquad
0\le P^2K_{Y^{\rm can}}^\Omega\le3\delta.}
$$
The cone theorem makes $K+6P$ nef; relative ampleness makes the integral Weil $\mathbf Q$-Cartier divisor $N=K+7P$ ample. Its cube satisfies
$$
\boxed{N^3\le\frac{(7q+3\delta)^3}{q^2}.}
$$
Birkar's theorem supplies a universal birational multiple of this actual $N$, without a common Cartier index. The modification need not be finite. Its new $P$-null exceptional part, Cartier index and middle intersection cohomology are not bounded by the visible charge.

This applies to the complete actual conductor base without a reduced or irreducible small-fibre hypothesis. More generally, the fixed-$(k,g)$ whole-base presentation supplies $\Delta(k,g)$. At
$$
V>\max\{\Delta(k,g),42(k+3)\},
$$
the actual subsystem has a three-dimensional image and degree at most six. The retained theorem bounds its proper output or any output contracting a genuine source prime. A birational output preserving all source primes remains. Its produced canonical model still has polarization volume $V-\delta$; no absolute volume bound or global adjoint-minimum descent has been obtained.

## Growing canonical order cannot repair the positive-width all-line ladder

The [marked-width theorem](section-loss-production.md) goes beyond the preceding fixed-codimension obstruction. Retain the actual all-line conductor model with positive total width $w\ge1$, its generated polarization $M$ of cube $V-6$, and its original marked elliptic ruled exceptional surface $E$. The compact intersection data are
$$
M^2E=4,\qquad MKE=-2,\qquad K^2E=-w.
$$
The theorem allows every smooth projective dominating refinement, followed by any smooth crepant small modification carrying the same polarization. It does not bound the number or complexity of the new centres.

For a final nef class $nM_Y-sK_Y$, the strict marked surface first gives an integral relative-canonical charge. If $s>2n$, that charge must vanish. Transverse surface calculations then show that the exceptional curve centres cannot improve the canonical square tested against the effective total pullback of $E$. Therefore
$$
\boxed{\frac{s}{n}\le
\max\left\{2,\frac{2(1+\sqrt{1+w})}{w}\right\}
\le2+2\sqrt2.}
$$
The strict transform and total pullback of the marked surface have distinct roles. No threefold strong factorization or transport of an old cube formula is used.

Suppose both actual final classes
$$
L=nM_Y-jK_Y,\qquad A=L-K_Y=nM_Y-(j+1)K_Y
$$
are integral nef-big, where $n\ge1,j\ge0$. The order bound and $(j+1)L=nM_Y+jA$ give the independent objective floor
$$
\boxed{L^3\ge\frac{V-6}{56+40\sqrt2}.}
$$
For $V^{1/4}\ge1600$ this is strictly larger than the already constructed point objective $8V^{3/4}+32V^{5/8}$. Thus arbitrary growth in canonical order, section loss or refinement depth cannot make this retained-polarization ladder reach the global adjoint minimum.

The unscaled ladder has $j\le3$ and, on every covered refinement, $L^3\ge(V-6)/64$. The stronger $L^3\ge V-96$ is retained only on the original intrinsic model or its stated crepant small models, where the full cube identity remains valid. It is not transported to arbitrary noncrepant refinements.

A different polarization or section ring, independent exceptional weights, a non-dominating replacement deleting old primes, the zero-width sector and other fibre types remain outside the exclusion. Proper-field selectors from the existing fixed-order systems remain useful. The result produces no new admissible pair or universal Hodge bound; it shows which geometry a successful minimum construction must change.

## A polar divisor and normal jets remove new cubic cycles

The [weighted cubic-cycle theorem](cubic-cycle-production.md) keeps the actual prepared non-Galois cubic field, the entire external negative target divisor $N_{\rm out}=\sum_i n_iD_i$, and every complete effective source trace $T_i=\pi_*q^*D_i$. Higher-target-centre source primes are included. For the actual source orbit function
$$
u=\frac{(\Omega_2-\Omega_3)^2}{\Omega_1^2},
\qquad P_\infty=(u)_\infty,\qquad P_1=(u-1)_0,
$$
the polar divisor is reduced, $P_1\sim P_\infty$, and
$$
\boxed{3\sum_i n_iT_i\le P_1.}
$$
For a selected ordinary smooth curve-blowup valuation, a first normal jet supplies $\mu_i>0$ with
$$
\mu_i\operatorname{mult}_{C_i}G+G\cdot C_i\ge0
$$
for every effective Cartier $G$. Replace that row of the source-incidence matrix by
$$
M_{ij}=v_i(T_j)+\frac{T_j\cdot C_i}{\mu_i};
$$
leave the old valuation row at other vertices. All entries are nonnegative and every actual pole vector satisfies $p\le Mp$. A sink strongly connected block with spectral radius less than one has no poles. Iterating this removal gives exact section-ring equality, and the ordinary effective-pair MMP contracts every removed negative divisor. Removal of all vertices produces the actual effective $1/3$-lc norm endpoint with $3(K+\Gamma)\sim0$.

This weighted operation can remove cycles without a projective source flop. Positive intersections with traces not containing a centre remain in the matrix and may add edges. Merely producing the effective endpoint does not independently remove reverse zero orientation B.

Two actual moving-polar criteria give both the effective endpoint and absence of reverse B, and therefore the inherited uniform source Hodge and normal-closure volume bounds:

* Every exceptional source valuation satisfies $v(P_\infty)<3(A_X(v)-1)$. In particular, $(X,2P_\infty/3)$ klt suffices.
* The pair $(X,2P_\infty/3)$ is lc, and every generic multiplicity-three polar curve is smooth with $P_\infty\cdot C<0$.

In the second case the only non-strict valuation rows are ordinary blowups of multiplicity-three curves, with coefficient $1/3$. The normal-jet correction makes all those rows strict, even for intersecting curves of arbitrary genus. The criteria concern the moving polar divisor; no corresponding klt assumption on every cancelled component of the full quadratic branch is inserted.

A remaining sink block with spectral radius at least one is an unresolved pole inequality, not evidence that nonconstant sections or a big adjoint exist. General singular critical curves, nonnegative polar degree and failure of the polar discrepancy bounds remain outside these new sectors.

## Finite tangent collision gives a residue bound and an actual source contraction

The [contact-degeneration theorem](contact-degeneration-production.md) retains the actual non-Galois cubic field, its quadratic normal closure over the source, the actual half-branch class $N$, and the cubic-contact identity
$$
b-s^2=d_D^3h,\qquad s|_D\ne0,\qquad h|_D\ne0.
$$
A formal contact equation is not substituted for those actual source data.

If $N$ is ample and a smooth projective curve has constant odd ordinary branch multiplicity with a finite étale direction cover over the entire curve, it cannot lie in such a contact prime. This global exclusion allows a reducible total branch and a singular or nonnormal contact prime. It extends beyond the already excluded everywhere ordinary quadruple case.

For a smooth projective curve with generically ordinary quadruple contact, finite tangent collisions and singularities of the contact prime at isolated points are allowed. The actual minimal elliptic residue surface $P\to C$ satisfies
$$
\boxed{\chi(\mathcal O_P)+2g(C)-2\le0,\qquad
g(C)\le1,\qquad\deg\Delta_{\min}\le24.}
$$
This assertion does not need ampleness of $N$. It controls the minimal residue, not all singularities of the full normal-closure threefold.

In the additional scope where $N$ is ample, $D$ is smooth along all of $C$, and $\operatorname{div}(s|_D)$ is locally exactly $2C$ near every point of $C$, the actual $D$ is normal and $C$ is ample Cartier on it. For the raw quartic normal discriminant $\Delta$, $\delta=\deg\Delta$, there is an effective Cartier $\Sigma$ with
$$
\boxed{N|_D\simeq\mathcal O_D(2C),\qquad
C^2=g(C)-1+\frac{\delta}{24}>0,\qquad
\delta\in24\mathbf Z_{>0},}
$$
$$
\boxed{3K_D\sim3C-\Sigma,\qquad
C\Sigma=\delta/4,\qquad N\Sigma=\delta/2.}
$$
The raw and minimal discriminants are related exactly by
$$
\Delta=\Delta_{\min}+12Z_{\rm nm},
$$
where $Z_{\rm nm}$ is the explicit nonminimal Weierstrass scaling divisor. No bound for $Z_{\rm nm}$ is proved. In the elliptic-base case $\Delta_{\min}=0$.

That same clean scope now produces an actual projective crepant contraction of $D$:

* For rational $C$, $D$ is a Gorenstein surface of minimal degree and $D^3\in\{8,9\}$. The actual supporting class is $N+D$ on a scroll or quadric cone, or $3N+2aD$ on a plane with $C=aH$, $a\in\{1,2\}$.
* For elliptic $C$, either $K_D\sim-C$ and $N+2D$ contracts $D$ to a point, or $D$ is a smooth elliptic ruled surface and $N+D$ contracts its ruling.

The supporting divisors are nef-big on the actual source, positive away from $D$. No source flop is assumed. The contractions do not by themselves bound the canonical endpoint or prove that the complete source invariant decreases. No uniform bound for $D^3=C^2$ in the elliptic point case is proved here.

As a direct consequence, this clean-contact scope cannot occur on a Picard-one source: every produced nontrivial contraction has a nonzero nef-big supporting class vanishing on a curve, whereas every such class is ample at Picard number one. This consequence uses the actual supporting classes just constructed, without a further normal-closure hypothesis.

For higher odd generic multiplicity $m\ge7$, a finite direction curve and an incoming generically smooth actual contact prime give
$$
\boxed{g(C)\le\frac56\delta_m,\qquad
\delta_m\in2(m-1)\mathbf Z_{>0},\qquad\delta_m\ge12.}
$$
For a finite collection, the corresponding represented source divisor Gysin contributions in $H^3$ have total rank at most $(5/3)\sum_i\delta_{m_i}$. This charges the genera to actual collision multiplicity; it does not bound the sum or identify these images with all source $H^3$.

Outside the clean quadruple scope, the first normal-jet failures retain the divisor inequality $3Z_s+6Z_d\le\Delta$. The raw nonminimal collision and higher contact data remain. Full source-incidence traces also include represented primes above higher target centres; the generic contact companions cannot replace that complete inventory. Nonample half-branch classes and source-invariant transfer across the new contractions remain distinct gates.

## The actual quartic discriminant closes a supplied weak-del-Pezzo sector

The [discriminant-algebra theorem](quartic-discriminant-production.md) starts with the actual complete generic canonical quartic image and retains the intrinsic condition $P_0=0$. This makes the finite source canonical Gorenstein. The note then proves that its actual normal target $T_0$ is rationally factorial and $1/4$-lc. On the actual discriminant cover of degree at most two, both rank-one reflexive eigenmodules are acyclic; the connected-cover cohomology is obtained from the original finite algebra rather than assumed.

If $U,V$ are the corresponding root divisors, the actual normal algebra gives, for a negative prime curve,
$$
\boxed{U\cdot C,\ V\cdot C\ge C^2/2.}
$$
This retains nonnef roots. No numerical replacement of the actual multiplication algebra is used.

The new bounded sector additionally assumes that the actual geometric $T_0$ is canonical weak del Pezzo: it has Du Val singularities and $-K_{T_0}$ is nef-big. That geometry survives the quasi-étale discriminant cover. The finite cone and ADE correction data, the root acyclicity and the preceding negative-curve bound give an existential universal $C$ such that either an actual cross coefficient vanishes or
$$
\boxed{2p-\delta\le C\sqrt{p+1},\qquad
p=h^0(T_0,L_0),\quad\delta=L_0^2.}
$$
The proof shifts the roots by a bounded ample numerical class before using nef-cone asymptotics; it does not declare either root nef.

In the retained jet source, the actual surplus is
$$
2p-\delta>40m^2,\qquad p<\frac{29}{4}m^3+2.
$$
The square-root upper bound therefore bounds $m$ uniformly. If a coefficient vanishes, the quadratic intermediate descends to the original field and the accepted packing estimate gives $V<256^4$. Thus all actual sources in this supplied canonical weak-del-Pezzo $P_0=0$ sector are uniformly Hodge bounded.

No numerical value of $C$ or final Hodge constant is computed. The $1/4$-lc conclusion alone does not produce Du Val singularities or a nef-big anticanonical class. Positive $P_0$, general negative-curve geometry and production of an actual suitable target or vanishing coefficient remain.

## Ordinary point planes can be removed from the genuine quartic transfer

The [point-plane construction](transfer-threshold-production.md) and its [geometric companion](quartic-threshold-ray.md) retain the actual quartic normal closure, the smooth common $G$-cover mapping to all four conjugate sources, and the complete moving part $M$ of the universal $m_3$-canonical system. They do not identify the four pulled-back forms with the whole canonical section space.

Every plane $P\simeq\mathbf P^2$ with normal bundle $\mathcal O(-1)$ and positive current $M$-degree is exceptional over all four sources. Indeed its smooth blowdown leaves a positive canonical base order; every source form then has order at least three on $P$. A valuation represented on one of the smooth sources would have order at most two, because quartic sheet-stabilizer inertia has order at most three. Thus each source map is constant on $P$.

The planes in a $G$-orbit are disjoint and admit an actual projective simultaneous smooth blowdown. All four source maps descend. Repeating this operation terminates and gives $Z^{\rm pt}$ with the complete moving part $M^{\rm pt}$ integral, nef, big and birational, with finite base locus. It need not remain generated. If $b_P$ is the positive line degree at a removed plane, then
$$
\boxed{(M^{\rm pt})^3=M^3+\sum_Pb_P^3
\le m_3^3\operatorname{vol}(\mathscr L).}
$$
The cube can increase, but the complete canonical system pays the whole increase. There is no multiplicative cost for the number of stages.

For the source stabilizer $H$, $h=|H|\le6$, the line bundle $hM^{\rm pt}$ descends to a nef-big Cartier class on $Z^{\rm pt}/H$. Orbit products still give a birational subsystem with finite base locus. Its pushforward is the same integral movable source class $D_X$ previously constructed. The actual finite relative MMP therefore gives
$$
\boxed{\mu(X)\le\operatorname{vol}_X(D_X)
\le(\tau_{\rm pt}^{-1}+hm_3)^3
\frac{\operatorname{vol}(\mathscr L)}h.}
$$
The new $\tau_{\rm pt}$ excludes initial positive-denominator rays with the specified compatible point-plane lifts. It is not asserted to be at least the old $\tau$ for arbitrary choices of programs, and no uniform lower bound is proved.

The companion retains the remaining curve cost. At a smooth rational quotient curve away from the branch divisor, with a normalization component of its full inverse curve of degree $\delta\le h$, genus $g$, full conductor degree $c$, and fixed-divisor intersection $f$, the exact relation is
$$
\frac{\delta n}{h}
=m_3(-\delta k+2g-2+2\delta+c)-f,
\qquad k=-K_WC,\quad n=DC,\quad\tau_C=k/n.
$$
In this scope,
$$
\boxed{2g+c+\frac{(-f)_+}{m_3}
\ge\frac1{hm_3\tau_C}-h+2.}
$$
A rational lift with zero conductor and $f\ge0$ gives $\tau_C\ge1/(4m_3)$, but étaleness alone can leave negative $f$. Singular quotient rays and later stages lacking these smooth-cover data remain separate.

There is also a supplied curve-blowdown criterion: disjoint equivariant smooth centres, all source maps constant on the blowdown fibres, and nonnegative normal degrees preserve nefness and the same canonical-volume budget. Those conditions are not universally produced. The unresolved transfer now lies in the remaining curve, ramification, conductor, canonical fixed-part and singular or non-plane configurations.

## Remaining source construction

1. Control the attained $\beta$ through its canonical-volume contribution or its degree-at-most-three moving pencil. The normalized first system is already proved to have image dimension at most two; unscaled generation is not a universal missing lemma.
2. Bound the produced primitive endpoint and its genuine exceptional/class-group inventory, or control source middle Hodge numbers on an arbitrary small-trace admissible carrier. The new central comparison and source-prime preservation remove particular losses, not those remaining quantities.
3. Treat normalization defects supported in dimension at most one, larger parameter loci and growing quadratic-generator count. The three-generator surface sector is closed without the previously requested ruling morphism.
4. Produce a source class or model change outside the retained positive-width all-line canonical ladder. Arbitrary dominating principalization, larger canonical order and greater section loss inside that ladder are already excluded. A genuinely changed polarization, ring, independent exceptional weighting or non-dominating replacement remains possible.
5. Control nonminimal collision and jet data in the cubic source, and transfer the complete source invariant through the actual clean-contact contractions. The minimal elliptic-residue bound and generic companions do not pay all full-trace primes above higher target centres.
6. Control the quartic intrinsic fixed part, obtain coefficient or actual target geometry outside the supplied weak-del-Pezzo class, or bound the remaining transfer ray after point-plane elimination. A uniform lower bound for $\tau_{\rm pt}$ has not been proved.
7. Produce a useful actual finite target or common frame. The supplied noncanonical quasi-étale target with finite source fundamental group is now bounded without any descended minimum; its existence remains an independent requirement.

These are research choices rather than an additional list of obligations for every continuation. The retained high-volume source estimate
$$
s(X)<36\,243\,581\,184\,\mu(X)^{3/4}
$$
and its one-factor primitive-endpoint consequence remain parameter-dependent. No endpoint Hodge bound is silently substituted for an endpoint minimum-volume bound.

The optional October middle-Hodge premise remains unadopted and unused. The new crepant-degeneration comparison has its own semistable proof and does not adopt that premise. The unrestricted Hodge-bound proposition remains unresolved, and no actual unbounded-Hodge source family has been produced. The current pending weekly-quota instruction and live monitoring state are recorded in [continuation.md](continuation.md).

## Frozen mathematical manifest

| Route | New mathematical path |
| --- | --- |
| Nonnormal surface closure | [nonnormal-ruling-descent.md](nonnormal-ruling-descent.md), [nonnormal-incidence-production.md](nonnormal-incidence-production.md) |
| Reduced conductor square | [conductor-square-production.md](conductor-square-production.md) |
| Noncanonical quasi-étale target | [quasietale-target-production.md](quasietale-target-production.md) |
| General carrier and unequal overlap | [hodge-carrier-production.md](hodge-carrier-production.md), [weighted-overlap-production.md](weighted-overlap-production.md) |
| Primitive geometry and central Hodge comparison | [primitive-geometry-production.md](primitive-geometry-production.md), [rational-inventory-production.md](rational-inventory-production.md) |
| Changed admissible class | [point-relocation-production.md](point-relocation-production.md) |
| Polarized-adjoint minimum | [adjoint-endpoint-generation.md](adjoint-endpoint-generation.md) |
| Whole-base canonical model | [conductor-finite-model-production.md](conductor-finite-model-production.md) |
| Growing-order obstruction | [section-loss-production.md](section-loss-production.md) |
| Cubic cycle and contact | [cubic-cycle-production.md](cubic-cycle-production.md), [contact-degeneration-production.md](contact-degeneration-production.md) |
| Quartic discriminant | [quartic-discriminant-production.md](quartic-discriminant-production.md) |
| Quartic transfer operation | [transfer-threshold-production.md](transfer-threshold-production.md), [quartic-threshold-ray.md](quartic-threshold-ray.md) |

These are seventeen new mathematical paths. Together with this route, [result.md](../output/result.md), and [continuation.md](continuation.md), the current scoped batch has twenty paths. No old mathematical file is modified in this batch. The preceding authorized backslash correction was already committed at the baseline and is not a new editing authorization.

Root owns the scoped commit and synchronization, preserves concurrent repository work, and arranges one aggregate link, format and manifest pass. Synthesis makes no commit. That structural pass does not certify any mathematical deduction; the new proofs remain pending separate review.
