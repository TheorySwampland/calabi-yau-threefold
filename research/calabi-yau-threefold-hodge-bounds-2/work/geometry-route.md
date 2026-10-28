# Geometric production and canonical contribution

Date: 2026-10-28. Batch baseline: `7d1d1c3`. **The unrestricted uniform Hodge-bound proposition remains unresolved, and the goal is active.** This batch produces a bounded ordinary-branch sector, actual conditional changes of finite and nodal models, and sharper geometric obstructions to adjoint and Picard reduction. No projective Calabi–Yau counterexample has been constructed. New deductions await separate mathematical review.

[ENTRY.md](../ENTRY.md) and [the adopted input](../input/README.md) govern the work. The preceding [adjoint synthesis](adjoint-route.md) records the attained minimum, the actual bounded-Cartier endpoint, and the earlier field and deformation gates. Those results and their hypotheses remain in force. This note collects only the subsequent geometry batch, with the proof in each linked mathematical note.

## A bounded ordinary-branch cubic sector

[Mixed ordinary branch points](mixed-ordinary-branch.md) closes the ordinary isolated-point sector of the non-Galois cubic rationally connected field construction. Let $K\subset F=\mathbf C(X)$ have degree three and a rationally connected projective model, let $L/K$ be its $S_3$ normal closure, and write
$$
q:Z=\operatorname{Norm}_L(X)\to X,\qquad
q_*\mathcal O_Z=\mathcal O_X\oplus N^{-1},\qquad B\in|2N|.
$$
Assume $N$ is ample and every singularity of the reduced branch divisor $B$ is an ordinary isolated point.

Then every multiplicity is at most five. The proof permits any finite mixture of low multiplicities two through five and excludes each higher multiplicity. It uses an auxiliary all-point blowup for the smooth branch-surface nefness calculation, while the actual partial-cover model blows up only the high points. This keeps the retained low-point cover singularities canonical without importing spurious negative exceptional directions.

The conclusion is stronger than exclusion of a local configuration. The **original** normalization $Z$ is canonical and $K_Z=q^*N$ is ample. Thus it is the canonical model of $L$, its full $S_3$ action is regular, and
$$
X=Z/\operatorname{Gal}(L/F)\longrightarrow Z/S_3
$$
is an actual finite degree-three morphism to a rationally connected target. The established norm-pair boundedness theorem therefore gives a uniform source-Hodge bound and bounds the canonical volume of $L$.

This result uses the actual cubic RC field together with ampleness and the ordinary isolated-point hypothesis. Nonordinary tangent cones, positive-dimensional branch singularity, and nonample $N$ remain outside it.

## Contracted adjoint excess produces a finite canonical endpoint

[The new RC branch theorem](rc-branch-production.md) starts with the original jet system $U\subseteq A\subseteq H^0(X,H)$ and its actual rationally connected field $R\subset F=\mathbf C(X)$, with $2\le d=[F:R]\le4$. Principalizing a general original pencil inside the actual $A$-image gives a smooth target $Q$, a common resolution $W$, and effective divisors $C$ on $Q$ and $Z$ on $W$ satisfying
$$
\boxed{K_W^\Omega=q^*C+Z,\qquad h^0(Q,mC)=1\quad(m\ge0).}
$$
The divisor $C$ is the fixed divisor of that actual target pencil. It is not an arbitrarily chosen boundary.

The new sufficient condition is the global divisorial equality
$$
\boxed{q_*Z=0.}
$$
It permits nonzero resolution excess mapping to curves or points of $Q$; it is stronger than checking only a generic pencil fibre. On the finite Stein model $p:V=\operatorname{Norm}_F(Q)\to Q$, this condition gives canonical singularities and the actual Cartier identity $K_V^\Omega=p^*C$.

The averaged branch divisor $\Delta$ then satisfies
$$
A_{Q,\Delta}(w)=\frac1d\sum_i f_iA_V(v_i)\ge\frac1d,\qquad
K_Q+\Delta\sim_{\mathbf Q}C,\qquad \kappa(C)=0.
$$
Thus $(Q,\Delta)$ is an effective $1/d$-lc, hence klt, pair. The accepted ordinary log MMP and abundance inputs produce a good model $Q_0$, extract no target primes, and contract all of $C$.

Normalizing $Q_0$ in $F$ now gives an **actual finite degree-$d$ model**
$$
V_0\longrightarrow Q_0
$$
with $V_0$ canonical, Cartier $K_{V_0}^\Omega=0$, and every prime of $V_0$ represented on the original smooth $X$. Its averaged branch pair is $1/d$-lc and has $d(K_{Q_0}+\Delta_0)\sim0$. The existing finite canonical RC endpoint theorem bounds the source birationally and in Hodge numbers, including its zero-boundary case.

The unresolved divisor is precisely
$$
\mathcal E-C=\frac1d q_*Z,
$$
where $\mathcal E$ is discrepancy-weighted extraction. Mixed represented/extracted sheets can occur only in this remainder, but it can also have pure-extraction support. Its vanishing, a bound for its horizontal degree, or a suitable contraction is not universally produced.

The argument does **not** infer uniform ramification or Kodaira dimension zero of the normal closure from $K_V^\Omega=p^*C$. Hurwitz retains the principal term $\operatorname{div}_V(u)$, with $u\in F^*$ potentially outside $R^*$, whose sheetwise orders can differ. The averaged discrepancy calculation supplies the valid replacement.

## A nodal quotient with an exact Hodge comparison

[The nodal quotient construction](nodal-quotient-production.md) starts with a projective nodal Cartier-$K$-trivial model $W$ admitting a projective smooth small crepant resolution $X^+$ in the original source's flop class. Let a finite group $G$ act faithfully and preserve its volume form. Assume a normal subgroup $J\simeq C_2$ fixes every node and acts as $-\operatorname{id}$ on its four-dimensional tangent space.

Smooth fixed curves are now allowed, and the residual group $G/J$ is arbitrary. If $P$ is the node set and $C\subset W_{\rm reg}$ the fixed curve locus, then
$$
Y=\operatorname{Bl}_{P\sqcup C}W,\qquad U=Y/J
$$
are actual projective models, and $U$ is smooth strict Calabi–Yau. The residual action is regular on $U$; its distinguished McKay component gives a smooth projective crepant model of $W/G$. The central involution also lifts to the **given** small resolution $X^+$, even when the full group has no invariant small-resolution chamber.

Put $k=\#P+\#\{\text{components of }C\}$, $\gamma=\sum g(C_i)$, and $b_-=\dim H^{1,1}(X^+)^{-J}$. The exact comparison is
$$
h^{1,1}(X)+h^{2,1}(X)
=2b_-+2h^{2,1}(U)+k-3\gamma.
$$
Every anti-invariant divisor class is Cartier on $W$, so
$$
b_-\le\rho(W)-1,\qquad
\boxed{h^{1,1}(X)+h^{2,1}(X)
\le2(\rho(W)-1)+h^{1,1}(U)+2h^{2,1}(U).}
$$
Here $\rho(W)$ is the **Cartier** Picard rank. Rank one removes the correction even if $X^+$ has larger Picard rank.

With the stated actual nef-big Cartier polarization $H_W$, cube $V$, and section space without fixed primes generating $\mathbf C(W)^G$, integral rounding produces movable volume at most $V/2$ on $U$ and at most $V/|G|$ on the final smooth quotient model. The latter section system is birational; bigness suffices on $U$.

The comparison is with the intermediate $U$. Neither a universal occurrence of this group action and polarization nor a universal transfer from the final $G/J$ quotient back to $U$ is proved. A bounded-Cartier endpoint from a different construction cannot be substituted for this same $W$ without producing all its hypotheses.

## The small adjoint cube still needs attained minimality

Retain the attained invariant
$$
\mu_{\rm adj}(X)=\min L^3,\qquad
T\text{ smooth projective birational to }X,\qquad
L,\ A=L-K_T\text{ integral nef-big}.
$$
The earlier theorem gives a dimension-only birational system $|6144L|$, so bounding this minimum would bound the source Hodge sum. At a minimizer its alternatives are $A^3<729$, covering curves with $AC\le2$, or moving prime surfaces with $A^2S\le35$.

[The small-cube study](adjoint-small-volume.md) proves a geometric bound for an actual curve blowup of a smooth Calabi–Yau model $X_0$. If the centre is a smooth complete intersection of positive multiples $dH_0,eH_0$, the trace is $tH_0$, and both adjoint classes are nef-big, then
$$
L^3\le(A^3)^3.
$$
The split normal bundle supplies the essential nef inequality $t\ge(b+1)\max(d,e)$. More strongly, simultaneous blowups of pairwise disjoint such curves, with optional disjoint points, cannot attain $\mu_{\rm adj}$ when at least one curve occurs: the original admissible $H_0$ has strictly smaller cube.

For arbitrary admissible pairs,
$$
h^0(T,A)\le A^3+3.
$$
Thus a hypothetical large minimum with $A^3\le728$ must obtain its additional sections from the effective canonical divisor scheme $K_T^\Omega$. No uniformly bounded replacement for that section contribution has been produced.

The necessity of minimality is demonstrated on actual models: the existing cube-one point packing gives admissible pairs with $A^3=8$ and $L^3\to\infty$, with arbitrarily delayed generically finite systems $|nA|$. Their underlying Calabi–Yau source can be fixed, and they are explicitly not minima. They refute neither boundedness of $\mu_{\rm adj}$ nor the Hodge proposition.

## A low-adjoint-degree surface produces a rational pencil

[The moving-surface theorem](adjoint-low-degree-family.md) applies to any admissible pair above. Set
$$
a=A^3,\qquad d=A^2S\le35,\qquad
\theta=\frac{K_TA^2}{A^3}\ge0.
$$
If a positive-dimensional family of integral prime divisors has class $S$ and $a>d^2$, then the complete system $|S|$ is a connected rational pencil. Every base curve has $A$-degree zero.

On its smooth graph, the actual generic surface $Y$ has
$$
A_Y^2=d,\qquad A_YK_Y=k:=AK_TS.
$$
All base-resolution contributions to the second equality vanish by their $A$-null image; they are not omitted. When $Y$ is of general type,
$$
\boxed{\operatorname{vol}(K_Y)
\le\frac{k^2}{d}\le d(1+2\theta)^2\le35(1+2\theta)^2.}
$$
A fixed bound for $\theta$ therefore gives a uniformly Hodge-bounded source sector through the existing rational-pencil theorem. If $k^2<d$, the generic surface is not of general type and the section-field theorem gives a genuine fibration on a smooth Calabi–Yau flop model.

For the moving-surface alternative at a minimum, $A^3>1225$ suffices. Its residual sequence must therefore have bounded $A^3\le1225$ or an unbounded normalized canonical contribution $\theta$. The separate covering-curve branch remains. If $|A|$ is generically finite there, degree $AC\le2$ forces degree two onto covering lines, but supplies no bound for the total map degree or the family order.

## A positive-canonical centre faces a geometric gap floor

[The curve-centre study](positive-canonical-centre.md) treats a single operation after the actual first packing of very general points. With $m=\lfloor V^{1/4}\rfloor$ and $N$ the prescribed number of points, the packed pair is
$$
L=\bar H-(m-2)\sum_iE_i,\qquad A=\bar H-m\sum_iE_i.
$$
For the blowup of a smooth curve $C$ with $K_TC>0$, write
$$
L_b=\pi^*L-bF,\qquad A_b=\pi^*A-(b+1)F,\qquad b\ge1.
$$
Admissibility requires both **global** nef conditions and $A_b^3>0$. If $q=AC$, the remaining canonical gap satisfies
$$
\boxed{L_b^3-A_b^3
\ge N(12m-16)+\left(3-\frac2{b+1}\right)q>0.}
$$
A single curve operation therefore cannot erase the gap; the retained lower scale is $V^{1/2}$.

When the original image $C_0\subset X$ is smooth, the actual incidence argument gives the stronger bound
$$
\delta_b\ge\delta_0-24m^{7/3},
\qquad
\delta_b>2V^{3/4}\quad(m\ge64).
$$
The very-general tuple works simultaneously for every such smooth image, including special points of its Hilbert component.

Same-polarization scheme-theoretic complete intersections fail the adjoint nef test outright. A centre on a smooth $S_0\in|pH|$ also fails whenever $C_0^2\ge0$; this excludes curves moving on that fixed surface, including the stated planar singular images.

Singular space-curve images and negative curves on varying surfaces remain possible candidates. No qualifying centre in that residual class is produced. The result concerns one operation on the specified packed pair and cannot be iterated without controlling the changed exceptional surfaces and canonical coefficients.

## The Enriques target has both a bounded model and a bounded rational field

[The zero-plurigenus target theorem](zero-plurigenus-target.md) treats the actual canonical-field tower
$$
\mathbf C(t)\subset R\subset F=\mathbf C(X),\qquad [F:R]\le4,
$$
where $R$ is rationally connected and its geometric generic surface is nonruled with $p_g=q=0$.

For Kodaira dimension zero, it constructs a projective terminal model $Y\to\mathbf P^1$ retaining $t$, with
$$
K_Y\sim_{\mathbf Q}-\lambda G,\qquad 0<\lambda\le2.
$$
Eight general fibres give an effective boundary
$$
B=\frac{\lambda}{8}\sum_{i=1}^8G_i,\qquad
(Y,B)\text{ is }\tfrac12\text{-klt},\qquad K_Y+B\sim_{\mathbf Q}0.
$$
The existing fixed-discrepancy theorem makes these target fields birationally bounded. This provides a universal bounded projective image of $R$, without an explicit degree constant or a bound for the height of $t$ on that image.

Independently, [Enriques descent](enriques-target-descent.md) produces a nef-big generated line bundle over the actual field $\mathbf C(t)$, of square at most $168$. It gives
$$
\boxed{\mathbf C(t,u,v)\subset R,\qquad
[R:\mathbf C(t,u,v)]\le168,\qquad
[F:\mathbf C(t,u,v)]\le672.}
$$
This explicit rational field preserves the original pencil parameter. Its proof includes the finite Galois action on the Enriques lattice, equivariant nef reduction, and the Picard descent obstruction; a geometric polarization is not assumed to descend.

The outputs are distinct: boundedness of the target as a birational threefold does not bound the graph of $t$, while a bounded generic-surface map does not bound its total-model height. Neither controls source extraction or the branch of $F/R$.

For Kodaira dimension one, the construction produces only the actual rational Iitaka-base field $\mathbf C(t,u)\subset R$; $R/\mathbf C(t,u)$ is a genus-one function field, not a finite extension. The torsor, multiple-fibre multiplicities, and variation in $t$ remain uncontrolled. The zero-dimensional canonical-fibre log-pair construction does not extend to that retained relative minimal model.

## Bounded rational degree requires a choice of model

[The degree-to-bound bridge](bounded-rational-degree.md) applies to any actual map $X\dashrightarrow\mathbf P^3$ of degree $d\le D$. On a smooth graph $g:W\to\mathbf P^3$, the generated divisor $M=g^*\mathcal O(1)$ satisfies $M^3=d$, while the effective exceptional canonical divisor remains.

There are fixed integers $r,s>0$, depending only on dimension, for which $|rK_W+sM|$ is birational. Thus one of the following additional constructions would suffice for a uniform source-Hodge bound:

* Choose a graph with bounded $\operatorname{vol}(rK_W+sM)$.
* Choose a graph with a bounded integer $a$ for which $aM-K_W$ is pseudo-effective.
* Produce a finite klt $K$-numerically-trivial normalization over $\mathbf P^3$. Having every prime of that normalization represented on the original smooth source is a concrete sufficient condition.

These are exact sufficient conditions, not consequences of $d\le D$ alone. They apply to $D=29700$ in the earlier general-type canonical-image sector and to the new explicit Enriques bound $D=672$.

The new construction shows why **arbitrary chosen maps** cannot satisfy the second condition uniformly. Postcomposing a fixed map on a fixed Calabi–Yau source by triangular Cremona transformations preserves its rational subfield and field degree $e$, but multiplies its weighted branch degree by $n$. On every smooth graph of the resulting map,
$$
M_n^3=e,\qquad K_{W_n}M_n^2=n\beta_0-4e,\qquad \beta_0\ge4e.
$$
Consequently $aM_n-K_{W_n}$ pseudo-effective forces $a\ge4(n-1)$. A better original map remains available. This is an obstruction to using an arbitrary map; it is not a counterexample to existential boundedness from rational degree.

## The residual crepant charge is concentrated in a Tate contribution

For the actual projective crepant Wilson endpoint $F:X\to Z$ with Cartier $\rho(Z)\le13$, [the new Hodge accounting](wilson-contraction-charge.md) refines the previous identity
$$
h^{1,1}(X)=\rho(Z)+t(F)+\operatorname{def}_{\rm Cl}(Z).
$$
For each curve-centred exceptional prime, let $C_i$ be its smooth Stein base. This retains finite permutation monodromy of the generic ADE components. The decomposition theorem gives
$$
H^3(X)\simeq IH^3(Z)\oplus\bigoplus_i H^1(C_i)(-1)\oplus P,
$$
where $P$ is supported over finitely many points. In particular,
$$
h^{2,1}(X)=ih^{2,1}(Z)+\sum_i g(C_i)+\epsilon,\qquad
\epsilon=h^{2,1}(P)\ge0.
$$
Positive-genus Stein bases therefore have a middle-Hodge cost. The remaining Picard charge is
$$
R(F)=\operatorname{def}_{\rm Cl}(Z)+t_{\rm pt}+t_0,
$$
where $t_{\rm pt}$ counts point-centred exceptional primes and $t_0$ the curve-centred primes with rational Stein base. More precisely,
$$
h^{1,1}(X)\le13+R(F)+h^{2,1}(X)-ih^{2,1}(Z)-\epsilon.
$$
The discrepancy-zero prime inventory is intrinsic to the fixed target; changing its smooth crepant resolution cannot remove it.

An actual **noncompact** $K$-trivial quotient family has Cartier rank one, zero class-group defect, exactly two isolated singular points, crepant charge $r-1$, and $H^3=0$. It proves that these local data and middle cohomology alone do not bound the point charge. No projective $K$-trivial compactification is produced; this is not a projective Calabi–Yau or Hodge counterexample. For the projective problem, a global bound for $R(F)$ is still needed.

## A different projective target can activate node relations

[The new node construction](node-circuit-production.md) retains the earlier maximality statement over a fixed target but treats an actual further small contraction.

Start with a pure-coloop nodal target $Y$, with $b$ independent exceptional node curves on its smooth Calabi–Yau resolution. If a further projective morphism $Y\to Z$ has small composite and meets $b_j$ old nodes over each of $s$ new singular points, the maximal partial transition over $Z$ removes these old curves and has Hodge gain
$$
G\ge\sum_{j=1}^s\frac{b_j(b_j+1)}2
\ge\sum_j b_j.
$$
Producing the contraction with that incidence condition is still required.

There is a different actual mechanism away from the old nodes. Given an **existing projective complete $N$-node circuit**, $N\ge3$, the theorem constructs an intermediate projective target with $N-2$ independent coloop nodes. A further relative-rank-one contraction removes two disjoint smooth-locus curves and is an isomorphism near every old node. The changed target nevertheless smooths with Picard drop $N-1$ and middle-Hodge gain one.

This construction is conditional on an actual circuit and does not manufacture arbitrarily large projective circuits. It also does not preserve the original minimum polarization as an ample pullback on the intermediate target. Thus it identifies the target-change mechanism without asserting a global rank bound or a counterexample.

## Integral detection and effectiveness are separate requirements

[The integral divisor note](node-divisor-production.md) identifies the exact image lattice
$$
\Lambda=\{(D\cdot C_j)_j:D\in\operatorname{Pic}(X)\}\subset\mathbf Z^n
$$
for the actual small contraction. Its saturation defect is
$$
\boxed{\Lambda^{\rm sat}/\Lambda
\simeq\ker\!\left[\operatorname{Br}'(Y)\to\operatorname{Br}'(X)\right].}
$$
For a coloop, the order of its standard coordinate in this finite group is precisely the minimal positive degree of an integral isolating divisor. Changing node rulings only changes coordinate signs and does not remove that obstruction.

Even degree-one detectors need not have effective representatives in the useful minimum-polarization degree range. Arbitrarily positive twists can produce sections, but their degree already makes the atomicity condition uninformative. No uniform first effective twist is obtained.

There is also an actual minimum-volume constraint. If the appropriate projective node flops exist and the transforms of both $H+D$ and $H-D$ are globally nef-big on those specified models, then
$$
\sum_i|D\cdot C_i|\le c_2(X)H,\qquad
\sum_i|D\cdot C_i|^3\ge-6HD^2.
$$
An $H^2$-orthogonal integral unit detector supported at at most five nodes cannot satisfy both competitor hypotheses. These inequalities obstruct a proposed pair of competitors; they do not produce either one.

## What the batch changes

The ordinary isolated-point cubic sector is now uniformly Hodge bounded under its ample half-branch hypothesis. Contracted adjoint excess supplies another complete conditional route to such boundedness, through an actual nonextracting finite canonical source. The nodal construction produces a smooth quotient and a direct source-Hodge comparison under its stated action and Cartier-polarization hypotheses. The Enriques canonical-image sector now has both a bounded birational target model and an explicit bounded-degree rational field.

The remaining general issue is production and control of the hypotheses in these results. No conclusion promotes a bounded target to a bounded source without accounting for extracted primes, treats a small adjoint cube as a minimum-volume bound, or replaces projective crepant charge by its local model. The earlier proper Noether-field symmetry requirement and graded-deformation restrictions remain as recorded in [adjoint-route.md](adjoint-route.md). Shifted $\beta_{1,3}$ still counts total-degree-four ideal relations, separately from algebra-generator degree.

The optional external October top-form rank premise remains unadopted and conditional. Even its proposed middle-Hodge bound would leave $R(F)$, coloop and circuit rank, and the stated Cartier correction to control. No result in this batch depends on it.

## Frozen mathematical manifest

| Route | New mathematical note |
| --- | --- |
| Small adjoint cube | [adjoint-small-volume.md](adjoint-small-volume.md) |
| Moving adjoint surface | [adjoint-low-degree-family.md](adjoint-low-degree-family.md) |
| Positive canonical centre | [positive-canonical-centre.md](positive-canonical-centre.md) |
| Ordinary cubic branch | [mixed-ordinary-branch.md](mixed-ordinary-branch.md) |
| Contracted adjoint excess | [rc-branch-production.md](rc-branch-production.md) |
| Nodal quotient | [nodal-quotient-production.md](nodal-quotient-production.md) |
| Crepant resolution charge | [wilson-contraction-charge.md](wilson-contraction-charge.md) |
| Node target change | [node-circuit-production.md](node-circuit-production.md) |
| Integral node divisor | [node-divisor-production.md](node-divisor-production.md) |
| Zero-plurigenus target | [zero-plurigenus-target.md](zero-plurigenus-target.md) |
| Enriques descent | [enriques-target-descent.md](enriques-target-descent.md) |
| Bounded rational degree | [bounded-rational-degree.md](bounded-rational-degree.md) |

These twelve mathematical notes, this synthesis, [result.md](../output/result.md), and [continuation.md](continuation.md) form the fifteen-path geometry batch after `7d1d1c3`. No earlier mathematical note belongs to this manifest.

## Next general step

The highest-value continuation is an actual construction addressing one of the remaining gates:

* Make the global adjoint-excess remainder $q_*Z$ vanish, bound its discrepancy-weighted horizontal degree, or contract it with a controlled effective pair.
* Control the canonical contribution at the attained adjoint minimum: the small-cube section surplus, the moving-surface ratio $\theta$, or the degree-two covering-curve branch.
* Produce an admissible operation beyond the one-step curve obstructions, retaining both global nef conditions.
* Control the projective residual charge $R(F)$, or produce a target change with a genuine bound for circuit rank and effective divisor cost.
* Select a bounded-degree rational map with bounded fixed-adjoint volume or a nonextracting finite endpoint; in the properly elliptic target sector, first control the actual genus-one torsor and multiple fibres.
* Produce the nodal involution, a compatible Cartier polarization, and a bound for the intermediate quotient on the same actual endpoint.

These are open constructions. The noncompact quotient family and the fixed-source Cremona sequence isolate limitations of particular data; neither determines the unrestricted projective Hodge proposition.
