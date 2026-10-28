# General Hodge bound and the remaining selection problem

Date: 2026-10-28. Status: **the unrestricted proposition remains unresolved**. The current results identify extraction and normal-closure obstructions as divisors on the smooth Calabi–Yau source, give an exact fibration criterion, and distinguish sufficient selected-cover bounds from a false bound for arbitrary closures. The new derivations await separate mathematical review. No counterexample to the stated Hodge-bound proposition has been constructed.

## Target and authority

The target is a single integer $B$ such that

$$
h^{1,1}(X)+h^{2,1}(X)\le B
$$

for every smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. No polarization, degree, fibration, or fundamental-group bound is an input.

[ENTRY.md](../ENTRY.md) and [input/README.md](../input/README.md) govern the research. The three supplied papers are adopted directly under their original hypotheses; their accepted conclusions are not independently audited here. The prior unit and research-cache attempt retain their recorded evidence status. Actual semiampleness of rational nef divisors and the sufficiency of bounded minimum integral movable volume are inherited reductions, not new resolutions of the problem.

## Intrinsic extraction on the smooth source

Put $F=\mathbf C(X)$ and choose a finite subfield $K\subset F$, of degree $e=[F:K]$. On a smooth projective model $S$ of $K$, let $E_S$ be the reduced union of images of normalization primes whose centres on $X$ have codimension at least two. Every exceptional sheet is included, even over a target divisor with zero or positive canonical norm coefficient.

[Finite target saturation](../work/extraction-production.md) represents every source prime divisorially on one smooth target $S_*$. It attains

$$
\kappa_{\mathrm{exc}}(X/K)
=\min_{S'}\kappa(S',E_{S'})
=\kappa(S_*,E_{S_*}),
$$

and every higher target preserves this value. Thus changing the target model cannot remove intrinsic bigness for a fixed subfield.

[The source-boundary theorem](../work/big-extraction-geometry.md) defines $D_{\mathrm{mix}}\subset X$ as the reduced union of source prime divisors whose restricted $K$-valuation also has an extension exceptional over $X$. It proves

$$
\boxed{\kappa_{\mathrm{exc}}(X/K)=\kappa(X,D_{\mathrm{mix}}).}
$$

The proof identifies the ring of regular functions on $X\setminus D_{\mathrm{mix}}$ with the integral closure of the corresponding ring on $S_*\setminus E_{S_*}$. Every component of $D_{\mathrm{mix}}$ maps with degree at most $e-1$ to an uniruled surface; the source component need not itself be uniruled. Purely exceptional target support contributes no source component.

The [full extraction-support criterion](../work/extraction-support-bound.md) now has an intrinsic source formulation.

* If $\kappa(X,D_{\mathrm{mix}})$ is one or two, $X$ has a fibred smooth flop model. No bound on $e$ or rational connectedness of $K$ is needed.
* For fixed $M$, if $e\le M$, $K$ has a rationally connected model, and $D_{\mathrm{mix}}$ is nonbig, the minimum integral movable volume and both Hodge numbers are uniformly bounded in terms of $M$.

No initial normal-crossing condition or norm-sign assumption is required. A weighted covering-curve intersection criterion gives a geometric sufficient condition for nonbigness of $D_{\mathrm{mix}}$, but those inequalities are not known universally.

## Galois branch support

Let $L/F$ be any finite Galois extension, and let $B_L\subset X$ be the reduced divisorial branch support of the finite normalization of $X$ in $L$. [The branch-support theorem](../work/orbifold-tensor-descent.md) proves

$$
\boxed{\kappa(L)=\kappa(X,B_L).}
$$

Here $\kappa(L)$ means the Kodaira dimension of a smooth projective model, and $\kappa(X,0)=0$. The assertion allows singular branch divisors and noncanonical finite normalizations. If $B_L\ne0$, $d=[L:F]$, and $t=\operatorname{lct}(X,B_L)$, it also proves

$$
\boxed{
d(t/2)^3\operatorname{vol}_X(B_L)
\le\operatorname{vol}(L)
\le d\operatorname{vol}_X(B_L).
}
$$

The positive threshold $t$ belongs to the chosen branch divisor; no uniform lower bound is asserted.

When $L/K$ is the normal closure of $F/K$, the earlier [normal-closure comparison](../work/non-general-type-normal-closure.md) combines with the two source identities to give

$$
\boxed{
\kappa(X,D_{\mathrm{mix}})
\le\kappa(L)
=\kappa(X,B_L).
}
$$

The inequality is one-sided. Big extraction forces a general-type closure, but a general-type closure need not have big extraction support.

If $\kappa(L)=1$ or $2$, the same earlier theorem gives a fibred smooth flop model of $X$ for any finite Galois extension $L/F$, without a degree bound or lower rationally connected quotient. If $\kappa(L)=0$, a bounded-degree rationally connected subfield gives bounded source Hodge numbers and integral movable volume. The remaining closure branch is exactly big $B_L$.

## Selected canonical volume and its limitation

[The normalized-volume theorem](../work/normal-closure-volume.md) gives a sufficient criterion in the general-type branch. If one can choose for every source a finite Galois general-type extension $L/F$ with

$$
\boxed{\frac{\operatorname{vol}(L)}{[L:F]}\le V}
$$

for one uniform $V$, then the sources are birationally bounded and hence Hodge bounded. This implication needs neither a bound on $[L:F]$ nor a further rationally connected quotient. It follows from bounded birational plurilogcanonical systems for smooth global quotients and the inherited bounded-birational-model theorem for strict Calabi–Yau threefolds.

For this source class, existence of such selected covers is equivalent to birational boundedness; degree-two covers suffice in the converse. This is a stronger target than the original Hodge-number bound. No equivalence with Hodge boundedness is claimed.

The same note proves that degree alone cannot control every closure. There is one fixed smooth strict projective Calabi–Yau threefold $X$ and rational subfields $K_m\subset F$ with

$$
[F:K_m]=4,\qquad
\operatorname{Gal}(L_m/K_m)=D_8,\qquad
[L_m:F]=2,
\qquad
\operatorname{vol}(L_m)\longrightarrow\infty,
$$

where $D_8$ has order eight and $L_m$ is the normal closure. The construction varies rational maps from the fixed source and bounds the actual smooth canonical volume from below; it does not use the uncorrected ramification cube of a singular normalization.

Thus fixed degree, bounded Galois group, and fixed source Hodge numbers do not bound arbitrary closure volumes. The fixed source already has a degree-two map to the rational threefold $(\mathbf P^1)^3$ and is fibred. The counterfamily therefore leaves open selecting minimum-degree or otherwise optimized maps, particularly in the nonfibred residual class; it does not prove that degree minimization succeeds. It is not a counterexample to the original proposition.

## Exact trace of a rational fibration

[The section-field theorem](../work/horizontal-surface-production.md) treats an actual rational map $X\dashrightarrow T$ with $1\le t=\dim T\le2$. Take a smooth graph resolution $a:W\to X$, its connected Stein fibration $g:W\to T$, and a very ample Cartier divisor $H$ on the base. Let

$$
D=a_*g^*H,\qquad Y=W_\eta,
$$

and let $R\subset Y$ be the reduced restriction of all horizontal $a$-exceptional primes. The integral divisor $D$ is movable, and its section field satisfies

$$
\boxed{
I(D)=\operatorname{Frac}\bigcup_{m\ge0}H^0(Y,mR),
\qquad
\kappa(X,D)=t+\kappa(Y).
}
$$

The equality uses all source divisorial inequalities on a genuine graph resolution and needs no finite-generation assumption on the pole algebra. If $t+\kappa(Y)<3$, the supplied MMP and abundance produce a fibred smooth flop model, hence a uniformly Hodge-bounded source.

For a curve base, generic surface Kodaira dimension zero or one yields respectively a surface or genus-one fibration after flops; generic surface general type makes $D$ big. For a surface base, a genus-one generic curve gives the bounded fibred sector, whereas genus at least two makes $D$ big. A weighted valence condition on the actual generic-surface canonical support produces the nongeneral-type branch in a geometric subcase. Neither that condition nor a suitable rational fibration has been produced for every source.

## Supporting mechanism

The [completed route synthesis](../work/team-route.md) records precise hypotheses, provenance, and limits of the supporting deductions.

* Atomic projections with bounded degree and sufficiently small linear spans of extraction surfaces have rigid whole extraction support. The actual weighted parameter map has extraction dimension zero but degree exactly $4H^3$, so its degree condition remains circular.
* Favorable Galois rational maps specialize from geometric generic to special fibres in smooth strict Calabi–Yau families with finite fundamental group. Controlled map deformations preserve extraction dimension; arbitrary source deformations are not covered.
* An actual hyperelliptic rational curve fibration produces a degree-two Galois rationally connected map and a uniform Hodge bound independent of genus. An arbitrary low-gonality covering family still needs a descent argument.
* Bounded logarithmic complexity of suitable compact smoothing families, together with terminal Hodge bounds, bounds entire small cDV transition chains. Uniform completion and endpoint reachability are additional unresolved inputs.
* Exceptional-divisor cancellation reduces direct Hodge transfer to invariant intersection cohomology and specified source-contracted divisors. It supplies no uniform bound for those data.

The first batch's [explicit polarization estimate](../work/global-boundedness.md), [nef reduction](../work/nef-reduction.md), and [nodal circuit obstruction](../work/circuit-relation-budget.md) remain valid in their stated scope. The local Milnor estimate, stronger nonnodal transition budget, and bounded-algebraic-endpoint theorem are inherited results rather than new discoveries.

## Remaining general step

The central task is still to produce uniformly controlled geometric data for every source.

1. Select a rationally connected subfield of uniformly bounded degree with nonbig intrinsic source boundary $D_{\mathrm{mix}}$, or prove a different boundedness alternative for its big branch.
2. Select a general-type Galois cover with uniformly bounded normalized canonical volume, or directly bound primitive integral movable volume or middle cohomology. Minimum-degree or otherwise optimized maps remain possible directions; a bound for every closure of a bounded-degree map is false.
3. Produce suitable nongeneral-type rational fibrations or bounded-complexity compact transition completions and bounded endpoints.

The nonfibred Picard-one class remains part of the unresolved problem. Its classical obstruction excludes a universal forward-transition route to only fibred endpoints; an enlarged endpoint class must contain primitive sources. Semiampleness of a given ample class and rigidity of a selector on a fixed source do not supply the missing uniform selection. The [continuation record](../work/continuation.md) preserves the current research target and workspace boundary.
