# Residual source geometry

Date: 2026-10-28. Batch baseline: `609cf17` (preceding research checkpoint `e4b61cc`). **The unrestricted Hodge-bound proposition remains unresolved, and the goal is active.** This batch closes the singular two-generator surface defect and the proper smooth line-conductor branch, produces a partial jet-field change and a common Cartier quotient, and removes the direct-zero cubic contribution from the canonical-volume budget. [ENTRY.md](../ENTRY.md) and [input authority](../input/README.md) govern the work. The preceding [production synthesis](production-geometry-route.md) retains its completed operations and exact remaining gates. New deductions await separate mathematical review; no old proof audit is added.

## The two-generator divisorial defect is removed in the residual small-model sector

[The singular-conductor theorem](singular-conductor-production.md) closes the previously open cone vertex. Retain the actual free minimum with $V\ge730$, $0\le c_2(X)H\le2V$, two primitive quadratic generators, and an isolated terminal Gorenstein ample model $Y$, as supplied in the established high-volume small-model range. Picard rank is arbitrary.

If a surface component of the normalization defect were the rational normal cone $S(0,t)$, atomicity would give
$$
t\ge r-3\ge119.
$$
The whole actual linear module presentation, including its possible extra ambient coordinate, now identifies the completed defect module at the vertex as
$$
\mathscr R=\mathbf C[[z_0,z_1]]^{\mu_t},\qquad
\widehat Q\simeq M_1,\qquad
\operatorname{Ann}(Q)=\mathcal I_{S(0,t)}.
$$
This is an equality of the actual module and conductor ideal, not only their projectivizations or reflexive hulls.

The full inverse-conductor algebra is therefore Cohen–Macaulay with trace splitting
$$
B\simeq\mathscr R\oplus M_1.
$$
Its two-dimensional trace-free fibre is square-zero by associativity, so the algebra has a unique point above the cone vertex. The three products of its two module generators remove at most three of the $t+1$ invariant cotangent directions. Hence
$$
\boxed{t\le\operatorname{edim}B
\le\operatorname{edim}\mathcal O_{Y,y}\le4,}
$$
contradicting $t\ge119$. The argument does not assume that the inverse conductor is Cartier, Gorenstein, reduced or normal.

Together with the previous **actual smooth-scroll genus-one fibration**, this exhausts the two divisorial scroll types. Outside the inherited fibred bounded class,
$$
\boxed{g=2\quad\Longrightarrow\quad
\text{the complete first image is normal in codimension one}}
$$
under the stated small-model hypotheses.

Curve, point and affine-vertex defects remain, as does generator count at least three. Codimension-one normality does not supply $S_2$, full normality or normal generation, and this theorem alone is not an absolute Hodge bound.

## Every proper smooth line-conductor output is bounded

[The conductor-field theorem](conductor-field-production.md) closes the proper-field branch of the earlier actual projection. Its scope remains a smooth strict source $X$, $\rho(X)=1$, the ample free actual minimum with $V\ge730$, one primitive quadratic generator with line conductor, and a **smooth elliptic full inverse conductor** $D$.

For its intrinsic degree-at-most-four projection, every proper output $e>1$ is uniruled. The proof first turns a hypothetical nonuniruled output into an actual étale normal-closure cover of $X$ and a regular finite quotient, using the original polarized section divisors. It retains the quotient's possible nontrivial canonical character. The actual hyperplane-surface inequalities then exclude every proper nonuniruled degree.

In the finite-fundamental-group remainder, the inherited factorization theorem makes the uniruled target RC. The previously proved **full** extraction-image support still has $\kappa_{\rm exc}=0$, including target-resolution contributions, so the degree-four support theorem bounds the source Hodge sum. Infinite fundamental group is already in the inherited Hodge-sum-$42$ class.

Thus only the **birational output $e=1$** remains in this exact source sector. No properness is forced. The result does not extend the construction to a nonample selector, singular or nonreduced inverse conductor, or higher Picard rank.

## Deleting actual jet points changes the quartic presentation

[The partial-deletion theorem](elliptic-excess-production.md), with [its point-count companion](jet-adjoint-excess-control.md), makes an actual change to the source section space. From the current one-fewer-point construction it deletes **twenty** prescribed points, retains the full base ideal and multiplier ideal, and chooses a new general pencil. The companion deletes twenty-one points from the older reserve-$186$ count; those counts are not interchangeable.

The resulting geometric generic source surface satisfies
$$
\boxed{0<v<29V^{3/4},\qquad v<8p_g-16.}
$$
Its complete canonical degree is at most seven, and at most three if its geometric image is nonruled. Monotonicity of the actual adjoint spaces gives
$$
\boxed{R_{\rm old}\subseteq R_{\rm new}\subseteq F,\qquad
d_{\rm new}\mid d_{\rm old}.}
$$

For an old quartic field, the new degree is one, two, or four. The quadratic outcome has $V<256^4$ by the adjusted actual packing inequality and is bounded. If degree four remains, the field is unchanged and acquires a newly produced pencil with ruled geometric generic canonical image. For an old cubic field, the field is unchanged or becomes $F$; its nonruled fixed-divisor obstruction may persist. The companion also forces index drops from eight or nine to divisors at most four or three.

This operation does not force properness or a uniformly bounded target. A retained field keeps its old RC property, but a general field enlargement is not asserted to preserve it. The full-system proposal supplies no further proper sector: for the actual residual minimum, $|H|$ is already birational and the full adjoint field is $F$. The new result is the finite partial deletion and its actual inclusion of fields, with the full adjoint loss retained.

## A common frame gives an actual Cartier quotient

[The common-quotient theorem](common-quotient-production.md) applies in the inherited **standard graded**, Picard-one Noether-frame sector with finite ordinary fundamental group. On the universal étale cover $Y$, let $\Pi$ be the original deck group and $\Gamma_P$ the finite polarized volume-preserving stabilizer of the same four-frame $P$.

An invariant quartic socle selector now generates exactly the common field, not merely an intermediate field containing it:
$$
K_P=\mathbf C(Y)^{\Gamma_P}.
$$
Its model is the actual finite quasi-étale map
$$
q_P:X=Y/\Pi\longrightarrow T_P=Y/\Gamma_P,
$$
where $T_P$ is canonical Cartier-$K=0$, has Cartier Picard rank one and a smooth projective crepant model, and carries an ample Cartier $A_P$ with
$$
\boxed{q_P^*A_P\simeq H,\qquad A_P^3=V/[\Gamma_P:\Pi].}
$$
This preserves the original polarization on a common model in the **new field**. It does not identify that model with an unrelated Wilson endpoint.

There is a new degree-independent transfer. For any actual finite quasi-étale map from a smooth strict source with finite ordinary fundamental group to such a canonical target, a bound for the actual target Cartier cube $w=A^3$ bounds
$$
\boxed{\deg(q)\,|\pi_1(X)|=|\pi_1(T_{\rm reg})|.}
$$
Polarized target boundedness gives finitely many relevant topological types; finite source fundamental group then makes these orders uniformly bounded. Pulling back the bounded target class yields bounded source volume and Hodge numbers, without an input degree bound.

For the actual normalized quartic ring, its **degree-one** normalization correction
$$
g_P=h^0(T_P,A_P)-4
$$
satisfies
$$
\boxed{g_P+1\le w\le6(g_P+4).}
$$
Bounded $g_P$, including $g_P=0$ with $w\le24$, therefore suffices. This $g_P$ is distinct from the source's primitive quadratic generator count.

Same-frame quotient chains collapse to the one common finite map. A bounded minimum on a separately chosen crepant target does not bound the inherited cube $w$, and selector-changing chains are not automatically covered. Properness is still exactly the additional symmetry condition $\Gamma_P>\Pi$; neither that condition nor bounded $g_P$ is universally produced.

## The source-visible zero boundary is absorbed on the finite model

[The effective-boundary theorem](effective-boundary-production.md) starts after an actual effective $\Lambda\ge0$ model has been obtained for the non-Galois cubic field and its good log MMP has contracted $C$. Complete branch marking is no longer required at this stage.

The zero-coefficient transposition primes have two distinct orientations:
$$
\begin{array}{c|c|c}
& (A_{\rm unram},A_{\rm ram}) & \text{conjugate-form orders}\\ \hline
\mathrm A&(1,2)&(1,1,1)\\
\mathrm B&(2,1)&(3,0,0).
\end{array}
$$
Type A carries a branch prime of the normal closure over the original $X$; type B is reverse-oriented extraction and need not carry such source branch. There is no zero-coefficient three-cycle branch in the effective endpoint, by the existing cubic trace restriction.

On the finite normal closure $Y$, write
$$
K_Y\sim_{\mathbf Q}E_A+E_B+T,
$$
where $T\ge0$ lies over positively marked support. The actual cubic canonical section
$$
\Xi=(\Omega_1-\Omega_2)(\Omega_2-\Omega_3)(\Omega_3-\Omega_1)
$$
vanishes to order at least four along every prime of $E_A$. Since its canonical degree is three,
$$
\boxed{4(E_B+T)-K_Y\sim_{\mathbf Q}\text{an effective divisor}.}
$$
This absorbs **all type-A zero contribution directly on the finite model**, with no contraction, new marking or field change.

If type B is absent or its target support is separately bounded in the marked family, the comparison gives a normalized normal-closure volume bound and hence source Hodge boundedness; with the stated bounded support divisor $J$, the bound is $192J^3$. Effectivity of $\Lambda$ remains an unproduced prerequisite.

The same known-form algebra has an exact limitation at type B: a degree-$m$ homogeneous polynomial in the three conjugate forms has order at most $m$ at some prime above each type-B component. It cannot supply the strict excess vanishing that absorbed type A. This does not exclude other pluricanonical generators.

The intrinsic ratio
$$
j=\Xi^2/(\Omega_1\Omega_2\Omega_3)^2\in R
$$
has pole divisor $3D_B+D_{+,2}$. It locates the reverse zero support but does not bound its degree or preserve effectivity under resolution. A source-support inequality cannot erase this issue: a pole invisible in codimension one on $X$ can become divisorial at the type-B extracted valuation.

## A separated direct-zero support admits an actual target program

[The ruled-branch theorem](ruled-branch-production.md) constructs a complementary operation. On the original double-cover source, split the branch into $B_0+B_+$ by residual coefficient zero or $1/3$. The actual anti-invariant section gives
$$
\boxed{B_+\sim B_0+2A,\qquad N\sim B_+-A,\qquad A\ge0.}
$$
Its canonical ratio has full pole divisor $B_+$ and a pencil without fixed primes. Therefore
$$
\kappa(B)=\kappa(B_+),\qquad
\frac{\operatorname{vol}(L)}{[L:F]}\le\operatorname{vol}_X(B_+).
$$
If $B_+$ is nonbig, this produces a fibred smooth Calabi–Yau flop model and the inherited Hodge bound. Its remaining big volume is not controlled.

On the prepared normal-crossing target with $\Lambda\ge0$, let $T_A$ be the union of residual type-A $(1,1,1)$ branch components. The theorem proves
$$
T_A\cap(B_{\rm full}-T_A)=\varnothing,\qquad \kappa(T_A)\le1.
$$
Without effectivity, a mixed crossing of the stated nonnegative transposition types gives an actual unbranched prime with negative $\Lambda$-coefficient.

Under the additional **same-model incidence condition**
$$
T_A\cap\operatorname{Supp}C=\varnothing,
$$
there is an actual field-preserving projective program. If $\kappa(T_A)=0$, it contracts all of $T_A$, leaving only possible reverse type-B branch unmarked. If $\kappa(T_A)=1$, it produces a rational pencil with all branch vertical; the normal closure has Kodaira dimension one and the source is in the bounded fibred class.

Disjointness from $C$ is stronger than not being a component of $C$, and is not universally supplied. Nor does birational ruledness by itself give a source contraction: the exact adjunction formula retains later conductor and resolution terms on the ruling. Type-A absorption avoids these contraction hypotheses for the volume comparison; type-B support and general effectivity remain the central boundary gaps.

## The first integral adjoint wall is now geometrically identified

[The first-wall theorem](adjoint-wall-production.md) retains an attained adjoint minimum and its actual moving-surface pencil. Write
$$
a=A^3,\qquad d=A^2S\le35,\qquad M=A-S,\qquad N=L-S,
$$
and assume $a>d^2+3d$, for which $a>1330$ suffices.

If $A-tS$ is nef for $0<t\le1$, then $b=-S^3$ is a nonnegative integer and
$$
\boxed{bt(a-dt)\le d^2.}
$$
A pencil with a base locus has $b\ge1$, so its positive nef subtraction is at most $d^2/[b(a-d)]$. A rational wall consequently has a large denominator; rationality of every first wall is not assumed.

If the **integral** candidate $M=A-S$ is nef, the pencil is automatically basepoint free on $T$. The first $N$-negative extremal contraction is then an actual smooth curve blowdown
$$
f:T=\operatorname{Bl}_C T_1\to T_1,\qquad
M=f^*M_1,\qquad N=f^*(K_{T_1}+M_1)+E.
$$
The integral $M_1$ remains nef-big and the smaller adjoint section volume is preserved. The centre satisfies
$$
\boxed{M_1C=0,\quad n=\deg N_{C/T_1}<0,\quad
S_1C=sn/2<0,\quad K_{T_1}C\ge0.}
$$
Thus the pushed original adjoint is negative exactly on the new centre. This is a produced first operation, not yet a globally admissible smaller pair.

[The crepant-wall companion](adjoint-crepant-wall.md) also constructs an actual projective contraction for a rational nef-big wall whose null curves are all $K$-trivial. If that contraction is small, a fixed big candidate directs finitely many **smooth projective** relative flops. Integral divisors and their complete section rings are preserved. Relative nefness is the output; global nefness, smallness of later walls and the final canonical-null condition remain genuine continuation requirements.

## Generated point endpoints admit an integral repair

[The positive-charge repair](positive-charge-repair.md) strengthens the earlier E3/E4/E5 construction by removing generation of twice the target adjoint. For the stated disjoint point fibres, let $M_0$ be generated nef-big Cartier on the actual target, let $N_0=K_Y+M_0$ be nef, and put
$$
P=f^*M_0-\sum E_i,\qquad D=K_T+P.
$$
If $P$ is nef with positive cube and the $M_0$-map has finite fibre at each repaired point, then $D$ is an **integral nef-big** divisor and
$$
\boxed{P^3=M_0^3-2s_{34}-4s_5,\qquad
D^3=N_0^3-\frac{s_5}{2}.}
$$
No index-clearing multiplication or generation of $2N_0$ is used.

A concrete source-generated sector supplies these hypotheses: when the connected map of the generated $M=f^*M_0$ is exactly the indicated single-point contraction, eight sections give the positive cube budget, or six for E3/E4 alone. The nef target adjoint remains required. For several points, generation of the **actual** $I_Q(M_0)$ supplies simultaneous nefness and finite fibres; it is equivalent to the scheme-theoretic inverse image of the span of the marked images being exactly $Q$. A point count by itself does not supply that condition.

The repaired cube strictly improves any old objective larger than $\operatorname{vol}(K_T+M)$; an E5 contribution also improves equality. This is an actual integral operation once its geometric endpoint is available, not a proof that every $M=A-S$ reaches it.

The first-wall centre gives a specific compatibility obstruction. If a later exceptional point surface meets the produced $M_1$-null curve without contracting it, the descended $M_0$ has a null curve through the repaired point. Its generated map then has a positive-dimensional fibre there, so the finite-fibre hypothesis fails. The local singularity type alone cannot justify the repair.

## The birational conductor map has exact jets and a conditional repair

[The birational-conductor theorem](birational-conductor-production.md) treats only the **degree-one** outcome of the earlier smooth Picard-one line-conductor projection. On $W=\operatorname{Bl}_D X$, $M=\pi^*H-E$ is free and $A=M-K_W=\pi^*H-2E$.

Every diagonal jet is attained:
$$
H^0(X,nH)\twoheadrightarrow
H^0\bigl((\mathcal O_X/\mathcal I_D^n)(nH)\bigr),\qquad
h^0=n^2(n+1),
$$
and $H^i(W,nM)=0$ for $i>0$. The small Stein target therefore has **rational singularities**, and the full $M$-ring is Cohen–Macaulay with the stated Hilbert numerator. Rational singularities do not make its function field rational or RC; that field is still $\mathbf C(X)$.

The diagonal statement does not prove fixed-twist second-jet generation. A nontrivial smooth small modification preserving $M$ cannot make the pair admissible.

There is a precise conditional positive operation. If the actual complete $|A|$-base ideal is a reduced union of disjoint smooth $M$-null curves, blowing them up and keeping $L=b^*M$ yields both integral nef-big conditions, with
$$
\boxed{L^3=V-6,\qquad
(L-K)^3=V-24+2\sum_i(\kappa_i-1),\quad
\kappa_i\in\{1,2\},\quad\sum_i\kappa_i\le8.}
$$
The base-ideal hypothesis is not produced. The resulting admissible pair is not asserted to attain $\mu_{\rm adj}$, and its additive volume decrease gives no absolute bound.

## The primitive midpoint separates a bounded case from a divisorial repair

[The primitive-adjoint theorem](primitive-adjoint-production.md) considers the simultaneous point-blowup pair
$$
L=\pi^*H-\sum(r_i-2)E_i,\qquad
A=\pi^*H-\sum r_iE_i,\qquad \omega=A^3.
$$
Its integral midpoint
$$
B=(A+L)/2
$$
is nef-big, has smaller cube when points are present, and has a uniformly generated system $|1920B|$. Its contraction nevertheless preserves every original canonical plane and is an isomorphism near them.

With $J=\sum r_i^2$, the exact alternative is
$$
\boxed{J\le\omega\Longrightarrow L^3<7\omega;\qquad
J>\omega\Longrightarrow B-K_T\text{ is not pseudoeffective}.}
$$
The first branch bounds $L^3<5096$ when $\omega\le728$. In the second, neither small modifications nor higher extractions retaining the midpoint trace can repair its second nef condition. Any successful smooth repair must discard at least one original canonical plane; its own generated contraction does not do that.

In the primitive Picard-one point sector, nef indecomposability of $A$ is automatic even without minimizing the objective. The previous indecomposability theorem therefore supplies no further restriction there. The new midpoint is an actual generated smaller nef class, but it is not an admissible pair in the surviving branch.

## Point-supported overlap cannot consume the original gap

[The overlapping-refinement theorem](overlapping-centre-production.md) applies to **every** smooth projective birational morphism $f:Y\to T_1$ over the first packed model that is an isomorphism away from the original exceptional planes. If $f_*L=L_1$ and the final $L$ and $L-K_Y$ are nef-big, then
$$
\boxed{L^3>\delta_Y\ge\delta_1>3V^{3/4}.}
$$
It permits arbitrary intersecting and infinitely-near centres, without intermediate nefness, disjointness or positive incremental weights.

The exact chain identity charges possible gap decrease against the **fixed initial** canonical divisor, while the relative canonical contribution is effective. Positive current canonical degree created by an earlier blowup does not itself cancel the original gap.

Thus no dominating refinement supported over the original points, with unchanged trace, can solve the gap problem. A genuine remaining operation must use a curve crossing the original planes, change the divisor trace, or leave the class of models dominating $T_1$. No such admissible construction is supplied by this obstruction.

## An interacting ruled configuration has a produced projective flop

[The residual-resolution theorem](residual-resolution-production.md) treats $k\ge3$ actual primitive curve-contraction divisors $E_i\simeq\mathbb F_1$ sharing one negative section $C$. The geometry forces their pairwise scheme-theoretic intersection to be exactly $C$. It then proves that $C$ spans a projectively contractible small extremal ray with normal bundle $\mathcal O(-1)^{\oplus2}$.

The actual projective flop turns the $E_i$ into disjoint planes. For the original nef-big $H$, write
$$
h=HC,\qquad H|_{E_i}\equiv\alpha_i\ell_i-hC,\qquad \alpha_i\ge h+1.
$$
The simultaneous corrected divisor
$$
D'=H'+\sum_i\frac{\alpha_i}{3}E_i'
$$
is nef-big and has
$$
c_2(X')D'=c+2h-2\sum_i\alpha_i\ge0,\qquad
(D')^3=V-h^3+\frac13\sum_i\alpha_i^3>V.
$$
This is a produced contraction and Chern correction, **not** a smaller-volume competitor.

The zero-pairing outcome is already bounded. Otherwise atomicity gives $k=O(c/\sqrt V)=O(V^{1/4})$, and the correction adds over disjoint such configurations. No theorem forces arbitrary rational-base divisors into this common-section configuration; one or two surfaces, other ruled types, nonnegative-Chern point charge and class-group defect remain.

## Smooth deformation cannot create a cheaper numerical polarization

[The spectrum theorem](transition-cone-specialization.md) proves that the set of integral nef-big pairs $(D^3,c_2D)$ is invariant under smooth projective deformation, and that the union over smooth projective flop models has the same invariance. The Chern pairing is evaluated on the nef model. Individual transported classes and raw movable pairings need not remain unchanged.

[The polarization-production consequence](transition-polarization-production.md) is stronger in the atomic low-Chern minimum sector $7c<2V-24$: an ample minimum with the same pair $(V,c)$ appearing after smooth deformation and flops already exists on a smooth flop model of the original endpoint. The proof uses an actual relative nef model and the impossibility of a nontrivial small contraction disappearing inside a smooth source family.

Thus deforming an already smooth partial-transition endpoint cannot create a new cheaper minimum, or repair that low-Chern ampleness failure. These results do **not** compare the source and endpoint across their singular transition. An actual class construction or a controlled singular transition is still required.

## Fixed-field descent need not reach zero extraction

[The branch-degree test](branch-degree-production.md) constructs a strict **fixed smooth quintic** with an actual rational subfield satisfying
$$
[F:K]=13377,\qquad \beta_{\min}(F/K)=53606>4[F:K]=53508.
$$
Its globally minimizing normalization still extracts a point. The normalized branch pair is terminal, so neither positive extraction nor strictness forces a decreasing maximal singularity. A specified negative trace-boundary prime remains divisorial under every Cremona reparametrization of this fixed field.

The same source has a finite degree-five projection with branch degree twenty. Its rational subfield is **incomparable** with $K$, so this improvement changes the embedded subfield; it is not a reparametrization or an intermediate-field descent. The construction uses the known quintic polarization and supplies no such operation for every residual source.

A separate abelian family shows that bounded rational degree and $K\sim0$ alone cannot bound optimized branch degree even when subfields may change. Those varieties are nonstrict and have constant Hodge numbers. Neither construction is an unbounded-Hodge counterexample or disproves a uniform selected-$\beta_{\min}$ bound in the strict residual class. They rule out the stronger proposed universal steps of forcing $\beta_{\min}=4e$, finding a maximal singularity, or removing every negative trace prime by fixed-field Cremona transformations.

## A controlled endpoint pairing bounds the orbifold denominator

[The positive-orbifold theorem](orbifold-positive-charge.md) gives a quantitative statement on an actual projective crepant endpoint. For ample Cartier $B$ on $Z$, put $C=c_2(X)F^*B$. If $C>0$, the singular-curve data satisfy
$$
C\in2\mathbf Z_{>0},\qquad
\sum_\alpha r_\alpha(B\cdot C_\alpha)\le C-1.
$$
The integer $N_Z=\operatorname{lcm}|G_\alpha|$ clears $\widehat c_2(Z)$ on the **whole Cartier lattice**, and
$$
\boxed{N_Z\le240\,g(2C-2),\qquad
\widehat c_2(Z)B>0
\Longrightarrow
\widehat c_2(Z)B\ge\frac1{240\,g(2C-2)},}
$$
where $g$ is Landau's partition-lcm function.

Thus a separately bounded $C$ and an absolute orbifold pairing below that threshold force the already bounded zero-pairing sector. This is a numerical consequence for controlled endpoint data; it supplies no polarization attaining those estimates.

The original minimum ratio $c_2H/V\to0$ provides neither an endpoint-polarization comparison nor an absolute small pairing. Point-only singular endpoints already have denominator one, while their class-group and point-divisor charge can remain uncontrolled. The theorem therefore does not bound the full positive-pairing residual $R(F)$, and it produces no effective divisor from the Chern functional.

## Frozen mathematical manifest

| Route | Mathematical note |
| --- | --- |
| Singular two-generator conductor | [singular-conductor-production.md](singular-conductor-production.md) |
| Proper and birational line-conductor field | [conductor-field-production.md](conductor-field-production.md), [birational-conductor-production.md](birational-conductor-production.md) |
| Actual jet deletion | [elliptic-excess-production.md](elliptic-excess-production.md), [jet-adjoint-excess-control.md](jet-adjoint-excess-control.md) |
| Common frame quotient | [common-quotient-production.md](common-quotient-production.md) |
| Zero-boundary source and target | [effective-boundary-production.md](effective-boundary-production.md), [ruled-branch-production.md](ruled-branch-production.md) |
| Adjoint wall and repair | [adjoint-wall-production.md](adjoint-wall-production.md), [adjoint-crepant-wall.md](adjoint-crepant-wall.md), [positive-charge-repair.md](positive-charge-repair.md) |
| Primitive midpoint and overlap | [primitive-adjoint-production.md](primitive-adjoint-production.md), [overlapping-centre-production.md](overlapping-centre-production.md) |
| Projective resolution charge | [residual-resolution-production.md](residual-resolution-production.md), [orbifold-positive-charge.md](orbifold-positive-charge.md) |
| Deformation and polarization | [transition-polarization-production.md](transition-polarization-production.md), [transition-cone-specialization.md](transition-cone-specialization.md) |
| Fixed-field selection test | [branch-degree-production.md](branch-degree-production.md) |

These eighteen mathematical paths, this route, [result.md](../output/result.md), and [continuation.md](continuation.md) form the twenty-one-path batch after `609cf17`. No previous mathematical note is changed.

## Remaining production

The new conductor results remove the singular two-generator surface case and close every proper output of the exact smooth Picard-one line-conductor projection. The partial jet operation and common quotient are actual field constructions, while their remaining properness and bounded-inherited-volume conditions remain explicit.

The principal unresolved constructions are:

* Produce an effective residual $\Lambda$ model, then control reverse type-B support or its valid marking. Type-A canonical absorption is completed and need not be repeated.
* Resolve the birational $e=1$ line-conductor case through an actual base-ideal repair or a new field operation; extend beyond its smooth ample Picard-one scope only with the missing geometry supplied.
* Control curve, point and affine-vertex normalization defects, and generator count at least three. Codimension-one normality does not settle these.
* Retain a useful proper field under a jet-space change, bound the common quotient's inherited Cartier cube or $g_P$, or construct a genuinely better rational subfield.
* Remove original canonical planes or cross the precise later adjoint walls while preserving both global nef-big conditions. Generation, a relative flop and a smaller single cube are not a completed admissible descent.
* Control the positive-orbifold-Chern residual inventory outside the produced shared-section configuration, with an actual endpoint-polarization comparison.

Smooth deformation cannot supply a cheaper numerical minimum, and fixed-field Cremona descent need not remove extraction. These statements restrict particular strategies; they do not prove the general Hodge proposition false. The optional external October middle-Hodge premise remains unadopted and unused. The unrestricted proposition is still unresolved and the research goal remains active.
