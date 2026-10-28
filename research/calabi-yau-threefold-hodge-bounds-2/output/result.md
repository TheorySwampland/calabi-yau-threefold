# New bounded sector and the remaining general selection

Date: 2026-10-28. Status: **the unrestricted Hodge-bound proposition remains unresolved**. The current continuation proves new bounded sectors, constructs new source fields and divisors, and closes the rank-four infinite-automorphism case. The new deductions await separate mathematical review. No counterexample to the stated proposition has been constructed.

## Target and authority

The target is one integer $B$ such that

$$
h^{1,1}(X)+h^{2,1}(X)\le B
$$

for every smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. No polarization, degree, fibration, or fundamental-group bound is an input.

[ENTRY.md](../ENTRY.md) and [input/README.md](../input/README.md) govern the research. The three supplied papers are adopted under their original hypotheses without independent audit. Earlier research retains its recorded evidence status. Actual semiampleness and the sufficiency of bounded minimum integral movable volume are inherited reductions.

## Core support reduction

Put $F=\mathbf C(X)$, choose a finite subfield $K\subset F$ of degree $e$ with a rationally connected model, and let $L/K$ be its normal closure. Let $D_{\mathrm{mix}}$ be the reduced union of source prime divisors whose restricted $K$-valuation also has an extension exceptional over $X$. Let $B_L$ be the reduced divisorial branch support of the finite normalization of $X$ in $L$.

The [intrinsic extraction theorem](../work/big-extraction-geometry.md), [normal-closure comparison](../work/non-general-type-normal-closure.md), and [branch theorem](../work/orbifold-tensor-descent.md) give

$$
\boxed{
\kappa_{\mathrm{exc}}(X/K)=\kappa(X,D_{\mathrm{mix}})
\le\kappa(L)=\kappa(X,B_L).
}
$$

[Finite target saturation](../work/extraction-production.md) attains the minimum extraction dimension, so changing a smooth target model cannot repair intrinsic bigness for a fixed field. The inequality above is one-sided: general type of the closure does not force big extraction support.

For $e\le M$, nonbig $D_{\mathrm{mix}}$ gives uniformly bounded integral movable volume and Hodge numbers by [the full-support criterion](../work/extraction-support-bound.md), with no initial SNC or norm-sign condition. Extraction dimension one or two produces a fibred smooth flop model without a degree bound. Likewise $\kappa(L)=1$ or $2$ produces such a model for any finite Galois extension of $F$, without a lower RC quotient.

## Canonical normalization controls the general-type branch

[The canonical-normalization theorem](../work/cubic-residual-bound.md) removes the non-general-type restriction in a new sector. Fix $M$. If $e\le M$ and

$$
Z=\operatorname{Norm}_L(X)\longrightarrow X
$$

has canonical singularities, then $X$ is birationally and Hodge bounded in terms of $M$, and $\operatorname{vol}(L)\le W(M)$. In the general-type case the closure's geometric genus, and that of every intermediate field, is also bounded. The hypothesis concerns the normalization of the **original smooth source**, not the automatically existing canonical model of $L$.

The mechanism produces a finite source model. For $H_G=\operatorname{Gal}(L/F)$ and branch boundary $\Delta$ of $Z\to X$, canonicality identifies the smooth closure's canonical ring with that of $Z$, and

$$
H^0(Z,mK_Z)^{H_G}=H^0(X,m\Delta),
\qquad
Y_{\mathrm{can}}/H_G=\operatorname{Proj}R(X,\Delta)=T
$$

for divisible $m$. The supplied pair MMP makes $X\dashrightarrow T$ nonextracting, hence $T$ is canonical with Cartier $K_T=0$. Its finite degree-$e$ map to the RC quotient gives a uniformly controlled effective norm pair. Target boundedness and section-ring transfer then bound source and closure volumes.

For a non-Galois cubic map, $Z\to X$ is a Gorenstein double cover with reduced branch $B$. Its canonical condition is exactly

$$
\boxed{(X,\tfrac12B)\text{ is klt}.}
$$

Thus the general-type cubic branch with $\operatorname{lct}(X,B)>1/2$ is bounded, including its previously uncontrolled sign multiplicity. The remaining non-klt half-branch valuations have centres of codimension at least two on smooth $X$. Whether an optimized or minimum-degree map admits an actual degree-reducing operation at such a singularity is an unproved research direction.

## Weighted residue bounds the remaining selector

[The weighted residue theorem](../work/low-chern-extraction-selection.md) applies to the actual integral nef-big minimum movable-volume selector $H$ in a nonfibred smooth flop class. Put

$$
V=H^3\ge730,\qquad c=c_2(X)H,\qquad
\delta=\frac{2V-c}{4},\qquad
w=\dim\frac{R_4}{R_1R_3+R_2R_2},\qquad
\Delta=\delta-2w,
$$

where $R$ is the full section ring. It proves

$$
\boxed{
3V-\frac{4w^2}{V}\le164\Delta+1624,\qquad
\Delta\ge3,\qquad 11V\le656\Delta+6536.
}
$$

On the actual canonical surface resolution $\Sigma$, let $Z_L,N$ be the fixed and moving parts of the full weighted adjoint system and $m_i$ its successive point-base multiplicities. Define the nonnegative integer corrections and residual quantity

$$
a_L=K_\Sigma Z_L,\qquad
\gamma_L=\frac{NZ_L+\sum_i m_i(m_i-1)}2,\qquad
\lambda=\Delta-a_L-\gamma_L.
$$

Then

$$
\boxed{\lambda\ge-10,\qquad V\le160\max\{\lambda,0\}+1624.}
$$

An upper bound on $\Delta$ or $\lambda$ therefore suffices without separately bounding the old deficit $\delta$. This reaches sectors left open by the previous bounded-$\delta$ theorem. The argument uses the original threefold minimum, with no freeness, coordinate-lci, chosen relation, map-degree, or projected-target assumption.

The remaining unbounded-volume case must have both $\Delta$ and $\lambda$ growing at least linearly with $V$. These estimates do not replace the conditional spinor degree allowance $e\le12+\delta$ by an allowance in $\Delta$ or $\lambda$.

## A bounded model from a rational pencil

[The generic-surface theorem](../work/generic-fibre-support-production.md) constructs an explicit birational model from an actual rational pencil. On its smooth connected graph $g:W\to\mathbf P^1$, suppose the proper generic surface has canonical volume $v>0$. For $L_{\mathrm{rel}}=K_{W/\mathbf P^1}$,

$$
\boxed{
|5L_{\mathrm{rel}}|\text{ is birational},\qquad
\operatorname{vol}(L_{\mathrm{rel}})\le6v,\qquad
\deg Z\le750v,\qquad N\le105v+30,
}
$$

where $Z\subset\mathbf P^N$ is the image. The proof uses pluricanonical global generation, the unique source pluricanonical section, and the complete fifth canonical system on the generic surface.

Consequently a uniformly bounded intrinsic generic-surface volume gives birational and Hodge boundedness, with arbitrary pencil base scheme and extraction support. Nongeneral-type generic surfaces already give the fibred sector by [the exact graph section-field theorem](../work/horizontal-surface-production.md). Producing a suitable pencil with uniformly bounded canonical volume remains open.

## Actual field replacement and a movable parity residue

[Canonical-orbit descent](../work/canonical-orbit-field-descent.md) changes the embedded lower field. In the projectively faithful orbit construction, put $C=\mathbf C(T_{\mathrm{orb}})$, $A=C^G$, and $B=C^{H_G}$; then $L=KC$ and $F=KB$. A map of the generic fibre $K/A$, defined over $A$, of degree $d$ onto a geometrically uniruled image $K_0$ gives

$$
\boxed{R=K_0B\subset F,\qquad [F:R]=d.}
$$

For finite $\pi_1(X)$ the new target is RC, so $d<e$ is a genuine degree decrease. The complementary infinite-fundamental-group class was already bounded. A new bounded source sector needs no original RC map: a rational general-type surface fibration whose complete canonical or base-defined pluricanonical map has degree two onto a geometrically uniruled image. It produces a global birational involution and invokes the inherited quotient bound. The hyperelliptic curve application is inherited.

[The cubic field swap](../work/optimized-cover-selection.md) gives another construction when the generic canonical $j$-surface of a non-Galois cubic RC map has a non-Galois degree-three projection to $\mathbf P^2$ over $\mathbf C(j)$. The swap supplies a rational cubic target; canonical forms exclude a shared quadratic resolvent. The common closure has group $S_3\times S_3$, and its third quadratic cover has $p_g\ge2$.

The canonical ratios produce an actual source divisor

$$
\boxed{D=((t_1t_2)^2)_\infty,\qquad
0<D\le B_1\mathbin\triangle B_2,\qquad
D\text{ integral, reduced, movable},\quad\kappa(D)\ge1.}
$$

Nonbig $D$ gives a fibred smooth flop model; uniformly bounded big volume of $D$ gives the movable-volume bound. The relative projection and control of the residual volume are still inputs. The third cover need not be a cubic normal closure, so its improved auxiliary volume is not automatically a contradiction to a degree-three optimum.

## The rank-four dynamic sector is closed

[The geometric escape theorem](../work/cubic-field-geometric-escape.md) proves

$$
\boxed{\rho(X)\le4,\quad |\operatorname{Aut}(X)|=\infty
\quad\Longrightarrow\quad h^{1,1}(X)+h^{2,1}(X)\le B_0.}
$$

The new case is the previously residual cyclic cubic-field action at rank four. Orbit-sum section growth produces an effective negative-$c_2$ prime divisor. Surface Hodge index and a direct nef correction then produce a rational nef big $c_2$-null divisor, placing the source in the classified contraction sector. The earlier rank-four norm-form derivation remains an input; its residual-status conclusion is superseded. Finite automorphism groups and higher-rank dynamic sectors remain open.

## Supporting mechanism and limit

The [production synthesis](../work/production-route.md) records the remaining completed results and exact scope. These include normalizer-inertia degree reduction, local Galois-map propagation, nonnegative Kulikov boundary charge, and a cubic transcendental conductor formula. Their missing global production or uniform conductor inputs are explicit.

Two proposed shortcuts are decisively excluded. Embedded deformations of a fixed selector's pencil base remain in its Grassmannian Hilbert component and retain general-type generic surfaces. Isotrivial polarized $\mathbf Q$-Gorenstein degenerations cannot produce a different normal klt $K$-trivial endpoint. A strict-CY finite-incidence counterexample also shows that unique hyperelliptic pairings need not descend; full trace coordinates retain dimension, but their image can be birational to the source.

The [selected-cover criterion](../work/normal-closure-volume.md) bounds source birational type from a uniform bound on $\operatorname{vol}(L)/[L:F]$ for a selected general-type Galois cover. When auxiliary covers are freely chosen, this is equivalent to birational boundedness, a stronger condition than the Hodge target. Degree alone cannot bound all rational-map closures: the fixed-source degree-four counterfamily has unbounded closure volume while that same source has a favorable degree-two map. The new bounds for globally finite smooth maps and canonical source normalizations retain their additional hypotheses.

## Remaining general step

1. Produce a uniformly bounded-degree RC subfield with favorable extraction or normalization, or force a useful relative field replacement. Neither map existence nor its degree is controlled universally.
2. Control the noncanonical closure normalization, especially the cubic non-klt half-branch valuations, or construct an actual degree reduction at such a singularity of an optimized map. Control of the movable parity residue is another remaining alternative.
3. Bound the remaining selector residue $\lambda$, select bounded generic-surface canonical volume, or obtain a direct middle-cohomology bound.
4. Reach the remaining finite-automorphism sources, especially nonfibred Picard number one. A forward transition route to only fibred endpoints is already excluded there; an enlarged endpoint class must include primitive sources.

Uniform compact-completion complexity and endpoint production also remain unproved. The [continuation record](../work/continuation.md) preserves the current handoff and provenance.
