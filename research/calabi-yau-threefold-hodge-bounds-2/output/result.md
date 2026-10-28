# A finite endpoint and the remaining canonical contribution

Date: 2026-10-28. **The unrestricted Hodge-bound proposition remains unresolved, and the goal is active.** The new batch proves uniform boundedness in the ample ordinary-branch cubic sector, constructs a finite canonical endpoint when the actual adjoint excess is contracted, and produces a nodal quotient with an exact source-Hodge comparison. It also closes the Enriques target-production gap and identifies more precise obstacles at the adjoint minimum and crepant resolution. No projective Calabi–Yau counterexample has been constructed. New deductions await separate mathematical review.

Owner's earlier quota pause was completed and explicitly superseded by the renewed exploration instruction. This geometry batch follows `7d1d1c3`.

## Target and authority

The target is an absolute constant $B$ such that
$$
h^{1,1}(X)+h^{2,1}(X)\le B
$$
for every smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$.

[ENTRY.md](../ENTRY.md) and [input authority](../input/README.md) govern the work. [geometry-route.md](../work/geometry-route.md) contains the detailed current synthesis; [continuation.md](../work/continuation.md) records the resume boundary. The preceding [adjoint synthesis](../work/adjoint-route.md) preserves the earlier minimum, field, and deformation results. The optional external October rank premise remains separate from the three adopted inputs.

## A bounded ordinary-branch cubic sector

[The mixed ordinary-point theorem](../work/mixed-ordinary-branch.md) treats a non-Galois cubic rationally connected field $K\subset\mathbf C(X)$. Let its $S_3$ normal closure give the original source double cover
$$
q:Z\to X,\qquad q_*\mathcal O_Z=\mathcal O_X\oplus N^{-1},\qquad B\in|2N|.
$$
If $N$ is ample and every singularity of the reduced branch $B$ is an ordinary isolated point, then every multiplicity is at most five. Arbitrarily many low points and arbitrary mixtures of multiplicities two through five are allowed.

The surviving original normalization $Z$ is canonical, and $K_Z=q^*N$ is ample. Consequently it is the canonical model of the normal-closure field, the full $S_3$ action is regular, and the original $X$ has an **actual finite degree-three morphism** to $Z/S_3$, a rationally connected target. The established norm-pair theorem gives a uniform source-Hodge bound and a bound for the normal-closure canonical volume.

Nonordinary tangent cones, positive-dimensional branch singularities, and nonample half-branch bundles remain outside this theorem.

## Contracted adjoint excess gives an actual finite canonical endpoint

[The new branch construction](../work/rc-branch-production.md) uses the actual original jet-adjoint field $R\subset F=\mathbf C(X)$, assumed rationally connected with $2\le[F:R]\le4$. Principalizing a general original pencil inside its actual section image produces a smooth target $Q$, a common source resolution $q:W\to Q$, and effective divisors with
$$
K_W^\Omega=q^*C+Z,\qquad h^0(Q,mC)=1\quad(m\ge0).
$$

The theorem proves boundedness under the concrete global condition
$$
\boxed{q_*Z=0.}
$$
On the finite Stein source $V=\operatorname{Norm}_F(Q)$, this makes $V$ canonical and $K_V^\Omega=p^*C$. Its effective averaged branch pair is $1/d$-lc and satisfies $K_Q+\Delta\sim_{\mathbf Q}C$, with $\kappa(C)=0$. An ordinary good log MMP contracts all of $C$ and extracts no target primes.

Normalization over the resulting target gives a finite degree-$d$ model
$$
V_0\longrightarrow Q_0
$$
with $V_0$ canonical, Cartier $K_{V_0}^\Omega=0$, and **every prime of $V_0$ represented on the original smooth $X$**. These are precisely the source-model conditions required by the existing finite canonical RC boundedness argument. Both its nonzero-boundary and zero-boundary cases are covered.

The condition allows nonzero excess contracted to curves or points of $Q$; it is not $Z=0$, and checking a generic pencil fibre alone is insufficient. No theorem makes the remainder $q_*Z$ vanish universally or bounds its discrepancy-weighted horizontal degree.

No uniform-ramification or normal-closure Kodaira-dimension claim follows from the pulled-back canonical divisor: the rational multiplier in Hurwitz can have different orders on different sheets. The new averaged-boundary argument is the valid construction.

## A nodal quotient now has a source-Hodge comparison

[The nodal construction](../work/nodal-quotient-production.md) starts with a nodal Cartier-$K$-trivial model $W$ admitting a projective smooth small resolution in the source's flop class. A finite volume-preserving group $G$ must contain a normal involution $J$ fixing every node with tangent action $-\operatorname{id}$.

The involution may have fixed curves in $W_{\rm reg}$. Blowing up those curves and all nodes, then quotienting by $J$, produces a smooth strict Calabi–Yau $U$. The arbitrary residual group $G/J$ acts regularly on $U$; its McKay resolution gives a smooth projective crepant model of $W/G$. Full-group lifting to the original small resolution is unnecessary.

The exact Hodge calculation gives
$$
\boxed{
h^{1,1}(X)+h^{2,1}(X)
\le2(\rho(W)-1)+h^{1,1}(U)+2h^{2,1}(U).
}
$$
Here $\rho(W)$ is the Cartier Picard rank. Rank one removes the correction, even when the smooth source has larger Picard rank.

With the specified actual Cartier polarization and section space, integral movable volume decreases to at most $V/2$ on $U$ and $V/|G|$ on the final quotient model. The action and polarization are not universally produced, and the Hodge comparison is with the intermediate $U$, not automatically with the final residual quotient.

## The Enriques target gap is closed in its stated sector

[The zero-plurigenus target theorem](../work/zero-plurigenus-target.md) treats the actual canonical-image field
$$
\mathbf C(t)\subset R\subset F,\qquad [F:R]\le4,
$$
where $R$ is rationally connected and its geometric generic surface is nonruled with $p_g=q=0$.

When that surface has Kodaira dimension zero, an actual terminal model $Y\to\mathbf P^1$ satisfies
$$
K_Y\sim_{\mathbf Q}-\lambda G,\qquad 0<\lambda\le2.
$$
Eight general fibres give an effective $1/2$-klt log Calabi–Yau boundary. The existing fixed-discrepancy theorem makes these target fields birationally bounded.

Independently, [the Enriques descent theorem](../work/enriques-target-descent.md) produces a generated nef-big line bundle over the original field $\mathbf C(t)$, of square at most $168$. Hence
$$
\boxed{\mathbf C(t,u,v)\subset R,\qquad
[F:\mathbf C(t,u,v)]\le672.}
$$
This actual finite field inclusion preserves $t$. The birationally bounded target model and the explicit rational degree are separate outputs; neither controls source extraction or branch data.

The properly elliptic sector only yields the rational Iitaka-base field $\mathbf C(t,u)$ and a genus-one function field over it. Its torsor, multiple fibres, and variation remain uncontrolled.

## A bounded rational degree still requires a suitable model

[The degree-to-bound theorem](../work/bounded-rational-degree.md) applies to a degree-$d\le D$ map to $\mathbf P^3$. On its smooth graph, $M=g^*\mathcal O(1)$ has $M^3=d$. A fixed system $|rK_W+sM|$, with dimension-only $r,s$, is birational.

A uniform bound for this fixed adjoint volume would therefore suffice. So would a bounded integer $a$ with $aM-K_W$ pseudo-effective, or a finite klt $K$-numerically-trivial normalization over $\mathbf P^3$. The existing general-type canonical-image bound $D=29700$ and new Enriques bound $D=672$ do not supply those extra conditions.

There is an actual obstruction to imposing a uniform threshold on arbitrary chosen maps: triangular Cremona reparametrization preserves a fixed source, rational subfield, and field degree, but forces $a\ge4(n-1)$ on every graph of the $n$-th map. This does not refute an existential theorem choosing a better map.

## The attained adjoint minimum isolates the remaining canonical growth

Retain
$$
\mu_{\rm adj}(X)=\min L^3,\qquad
T\text{ smooth projective birational to }X,\qquad
L,\ A=L-K_T\text{ integral nef-big}.
$$
The previous dimension-only system $|6144L|$ is generated and birational. A uniform bound for this minimum would bound the source Hodge sum. Its alternatives are $A^3<729$, covering curves $AC\le2$, or moving surfaces $A^2S\le35$.

[The small-cube theorem](../work/adjoint-small-volume.md) proves $L^3\le(A^3)^3$ for the stated single smooth complete-intersection curve blowup. Simultaneous disjoint centres of that type, with optional disjoint points, cannot attain the minimum when any curve occurs. In general $h^0(A)\le A^3+3$, so a hypothetical large minimum with small $A^3$ must obtain many sections from the effective canonical divisor scheme.

Actual admissible pairs with $A^3=8$ and $L^3\to\infty$ show why attained minimality matters. They have a fixed underlying Calabi–Yau source and are not minima.

[The moving-surface theorem](../work/adjoint-low-degree-family.md) produces a connected rational pencil whenever
$$
d=A^2S\le35,\qquad A^3>d^2.
$$
Its actual generic surface satisfies
$$
\operatorname{vol}(K_Y)
\le35(1+2\theta)^2,\qquad
\theta=\frac{K_TA^2}{A^3}.
$$
All base-resolution corrections are accounted for. A bounded $\theta$ gives a uniformly Hodge-bounded sector; no uniform bound for $\theta$ is proved. At a minimum, $A^3>1225$ suffices for this pencil reduction. The low-degree covering-curve alternative remains open.

[The positive-canonical centre theorem](../work/positive-canonical-centre.md) further shows that one admissible curve blowup after the first point packing retains a positive canonical gap of order at least $V^{1/2}$. A smooth original curve image retains the stronger $V^{3/4}$ scale. Same-polarization complete intersections and curves of nonnegative square on a fixed smooth source surface fail the actual adjoint nef test. The residual singular-image centres and successive operations remain unproduced.

## The remaining Picard charge has a precise form

At the actual Wilson endpoint $F:X\to Z$, Cartier $\rho(Z)\le13$ and
$$
h^{1,1}(X)=\rho(Z)+t(F)+\operatorname{def}_{\rm Cl}(Z).
$$
[The new Hodge decomposition](../work/wilson-contraction-charge.md) shows that every curve-centred exceptional prime with positive-genus Stein base contributes that genus to $h^{2,1}(X)$. The residual charge is therefore
$$
\boxed{R(F)=\operatorname{def}_{\rm Cl}(Z)+t_{\rm pt}+t_0,}
$$
where $t_0$ counts rational Stein bases. Neither changing the crepant resolution of a fixed target nor a bound for middle Hodge number removes this residual contribution.

A noncompact $K$-trivial family has Cartier rank one, two singular points, zero class-group defect and middle cohomology, but arbitrarily large point-centred crepant charge. This demonstrates the need for global projective input; it is not a projective Calabi–Yau counterexample.

## Node activation and its divisor cost

[The node-circuit theorem](../work/node-circuit-production.md) produces an actual transition when a further small contraction meets retained node points; its middle-Hodge gain is at least the number met, with a quadratic lower bound when several meet one new singularity.

A different mechanism occurs in every existing complete projective $N$-node circuit: an intermediate target has $N-2$ independent persistent nodes, while contracting two disjoint curves away from them changes the target and permits a smoothing with gain one. This does not construct circuits of arbitrary size, and the intermediate ample polarization is not automatically the source minimum.

[The integral detector theorem](../work/node-divisor-production.md) identifies the obstruction to degree-one node detectors with the finite Brauer kernel
$$
\Lambda^{\rm sat}/\Lambda
\simeq\ker[\operatorname{Br}'(Y)\to\operatorname{Br}'(X)].
$$
Node flops do not remove it. Even when it vanishes, effectivity in a useful degree range is separate; sufficiently positive twists give no atomicity constraint. The new minimum-volume flop inequalities also exclude certain pairs of proposed globally nef-big unit detectors. No uniform circuit rank, coloop count, or effective twist is produced.

## Remaining general step

The central open constructions are control of the actual excess $q_*Z$, canonical contribution at the adjoint minimum, a suitable model of a bounded-degree rational map, and the projective residual charge $R(F)$. The properly elliptic torsor and universal production of the nodal action remain additional branches.

The earlier proper-field symmetry and graded-deformation restrictions remain in [adjoint-route.md](../work/adjoint-route.md). The external [October top-form rank consequence](../work/conditional-top-form-hodge-bound.md) is still conditional on an unadopted premise and controls only $h^{2,1}$; no current result depends on it.

The absolute Hodge-sum bound is not proved. The active exploration continues from these produced models and explicit remaining quantities.
