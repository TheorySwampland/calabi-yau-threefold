# General Hodge bound and the remaining selection problem

Date: 2026-10-28. Status: **the unrestricted proposition remains unresolved**. The current general reduction uses the intrinsic extraction support of a finite subfield, or the Kodaira dimension of its normal closure. The initial norm-sign and log-smoothness restrictions have been removed. A second route controls which nodal relations a simultaneous coalescence can absorb. The new derivations await separate mathematical review. No counterexample to the specified proposition has been constructed.

## Target and authority

The target is a single integer $B$ such that

$$
h^{1,1}(X)+h^{2,1}(X)\le B
$$

for every smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. No polarization, degree, fibration, or fundamental-group bound is an input.

[ENTRY.md](../ENTRY.md) was read in full. The supplied papers are used directly under the authority and exact hypotheses specified in [input/README.md](../input/README.md). The prior unit and research-cache attempt retain their recorded evidence status; they are read-only inputs, and their old pauses and route restrictions do not govern this unit.

The old unit already used the identical numerical-semiampleness input. Consequently, actual semiampleness of rational nef divisors and the sufficiency of bounded minimum movable volume are inherited reductions, not new resolutions of the question.

## Nonbig extraction support

[extraction-support-bound.md](../work/extraction-support-bound.md) strengthens the first batch's [norm-boundary criterion](../work/volume-reduction.md). For a dominant rational map $X\dashrightarrow S$ of finite degree $e$, normalize the smooth projective target in $\mathbf C(X)$ and let $E_S$ be the reduced union of images of all normalization primes whose centres on $X$ have codimension at least two. Mixed sheets and images with zero or positive norm coefficients are included.

The new theorem gives two alternatives.

* If $\kappa(S,E_S)$ is one or two, $X$ has a smooth fibred flop model. No degree bound or rational connectedness of $S$ is needed.
* For fixed $M$, if $e\le M$, $S$ is rationally connected, and $E_S$ is nonbig, the integral movable-volume minimum and both Hodge numbers are uniformly bounded in terms of $M$.

There is no initial normal-crossing assumption. After resolving the target, take $F$ to be the strict transform of $E_S$ plus every target-exceptional divisor. Then $\kappa(F)=\kappa(E_S)$. For the signed norm boundary $\Gamma$, set

$$
B=\Gamma^++\frac{F}{2e},\qquad
N=\Gamma^-+\frac{F}{2e}.
$$

The pair is uniformly $1/(2M)$-lc, $K+B\sim_{\mathbf Q}N$, and $N$ has exactly the support $F$. The supplied MMP and abundance contract all of $F$ in Iitaka dimension zero. Existing boundedness of rationally connected log Calabi–Yau targets and equality of transferred section rings then give bounded integral movable volume. In positive nonmaximal Iitaka dimension, every omitted normalization prime becomes vertical over the semiample base. Horizontal prime inequalities force section functions to be constant on the proper generic fibre, producing a fibred smooth flop model.

Thus neither the size of the extraction support nor the sign of its norm coefficient needs a separate bound. Producing a suitable bounded-degree map remains an unresolved requirement.

## A finite target-selection procedure

[extraction-production.md](../work/extraction-production.md) makes the target-model issue intrinsic. For a fixed subfield $K\subset\mathbf C(X)$, extract on the target the restricted valuations of the finitely many source divisors that it contracts. The resulting smooth target $S_*$ has every source prime represented divisorially and attains

$$
\boxed{\kappa_{\rm exc}(X/K)
=\min_{S'}\kappa(S',E_{S'})
=\kappa(S_*,E_{S_*}).}
$$

The minimum ranges over all smooth projective models of the same field $K$. Every higher target preserves this value. Consequently big extraction support on a saturated target cannot be repaired by any birational change of the target; changing the subfield remains a possible operation.

A smaller finite extraction list suffices for the minimum. Only target valuations whose every extension is represented on $X$ can improve it. On a log-smooth norm model these are among monomial valuations over positive-boundary strata with primitive weights summing to at most $e$. If $s_2,s_3$ count its codimension-two and codimension-three strata, there are at most $s_2\binom e2+s_3\binom e3$ candidates. This count depends on the actual boundary; it is not a uniform bound on all sources.

The map-production problem is therefore to find a rationally connected subfield of uniformly bounded degree with $\kappa_{\rm exc}<3$. It no longer includes an open-ended search over smooth models of a fixed subfield.

## Normal closure and the remaining general-type branch

[non-general-type-normal-closure.md](../work/non-general-type-normal-closure.md) gives a second criterion. Let $L$ be the normal closure of $\mathbf C(X)/K$. A smooth projective model of $L$ has nonnegative Kodaira dimension because it carries the pulled-back source volume form.

* If $\kappa(L)$ is one or two, $X$ has a fibred smooth flop model. More generally this holds for any finite Galois extension $L/\mathbf C(X)$ with either of those Kodaira dimensions.
* If $\kappa(L)=0$, the degree $[\mathbf C(X):K]$ is bounded, and $K$ has a rationally connected model, the source Hodge numbers and integral movable-volume minimum are uniformly bounded.

The normal closure may be divisorially ramified over the original source. The proof constructs a regular finite-group good model using the supplied ordinary pair MMP on its quotient. On this model the source volume form vanishes only vertically over the canonical base; a horizontal valuation satisfies

$$
\operatorname{ord}\Omega=rA_X(v)-1=0,
$$

so it is unramified and represented on $X$. This supplies the fibration in positive nonmaximal Kodaira dimension. At Kodaira dimension zero the form has zero divisor everywhere, and the bounded rationally connected quotient yields an integral movable divisor on $X$.

On a source-saturated target, the product of all conjugate volume forms dominates a positive multiple of the full pullback of $E_{S_*}$. Hence

$$
\boxed{\kappa_{\rm exc}(X/K)\le\kappa(L).}
$$

The intrinsic big-extraction branch therefore has general-type normal closure. The converse is not asserted. No uniform bound for the canonical volume of that general-type closure has been obtained, and no suitable bounded-degree subfield has been constructed for every $X$.

## A restriction on coalescing nodal circuits

[cone-topology.md](../work/cone-topology.md) gives a new consequence of the inherited local estimate $\mu\ge n^2$ for an isolated cDV singularity admitting a smooth small resolution.

Suppose a smooth proper family of resolved threefolds carries small contractions in which $N$ nearby ordinary nodes, with exceptional-class rank $R$, coalesce into $s$ isolated cDV clusters. Require disjoint controlled Milnor neighbourhoods, topologically trivial smooth resolved neighbourhoods, and no entering or escaping singularities. Then

$$
\boxed{s\ge\left\lceil\frac{R^2}{2N-R}\right\rceil.}
$$

If the node classes form a circuit, meaning that their only relation has full support, and $R\ge3$, every central cluster must remain a single ordinary node. A nonnodal cluster would create a relation supported on a proper subset, or would contain the whole circuit and violate the displayed inequality.

Thus controlled coalescence cannot convert a high-rank circuit into nonnodal local complexity while retaining a smooth simultaneous small resolution. Other changes of contraction, singular resolved fibres, new singularities, and divisorial transitions remain outside this obstruction.

The stronger nonnodal transition budget $r-r_0\le2g$ was already proved in the old unit, where $r$ is the Picard loss, $g$ the gain in $h^{2,1}$, and $r_0$ the node-curve rank. It is credited and reused. The old bounded-algebraic-endpoint theorem already handles arbitrary node ranks for its allowed backward transition closure; the unrestricted missing step there is reaching such an endpoint.

[circuit-relation-budget.md](../work/circuit-relation-budget.md) now identifies the exact conversion of relations:

$$
0\longrightarrow\bigoplus_iK_i\longrightarrow K
\longrightarrow K_{\rm cent}\longrightarrow0.
$$

For nodal smoothing gain $q=\dim K$, put $F(q)=q+\lfloor(1+\sqrt{1+8q})/2\rfloor$. Every absorbed local relation is generated by relations supported on at most $F(q)$ nodes; the quotient by all such short-support relations survives centrally. Enlarging a rank-$R\ge3$ circuit and moving every original node into nonnodal clusters requires at least $\lceil(R+1)/2\rceil$ additional independent relations. Adding independent nodes does not suffice. This constrains the proposed production mechanism without proving universal relation generation or bounded endpoint reachability.

## A direct estimate from an integral polarization

[global-boundedness.md](../work/global-boundedness.md) proves that a normally generated very ample divisor $A$ of degree $d=A^3$ satisfies

$$
h^{1,1}(X)\le9d+30,
\qquad
h^{2,1}(X)\le\binom{d+7}{5}(25d+15).
$$

The argument combines Riemann–Roch, a smooth hyperplane section, regularity of the ideal sheaf, and the normal sequence. It needs no separate Chern-number bound. A fixed multiple $6144H$ of any ample Cartier divisor $H$ is very ample and normally generated by the stated effective base-point-free and regularity arguments, giving the explicit sufficient estimate

$$
h^{1,1}(X)+h^{2,1}(X)
\le\Psi(6144^3H^3),
\qquad
\Psi(d)=9d+30+\binom{d+7}{5}(25d+15).
$$

The degree remains an input. No uniform upper bound for a selected integral ample or movable volume has been obtained. Rescaling a rational class to small volume does not supply that missing integral bound.

## Nef and automorphism reduction

[nef-reduction.md](../work/nef-reduction.md) consolidates the bounded rational-nef and $c_2$-null sectors, with provenance distinguished from the current deductions. It also shows how an infinite-order automorphism of spectral radius one produces an integral nef class with zero cube, and how an infinite automorphism group in Picard number at most three gives a rational point in the nef $c_2$-null face. These classes lie in the already bounded fibred or classified birational $c_2$-contraction sector.

Outside those sectors, any remaining nef $c_2$-null face is cube-zero, contains no nonzero effective real class, and has irrational linear span. A real cube-zero class furnished by a high-Picard theorem is not automatically rational. The Picard-one case has no nonzero nonbig nef class at all and remains a central part of the problem.

## Next general step

The highest-value continuation is to construct a rationally connected subfield of uniformly bounded degree with nonbig intrinsic extraction support, or control the remaining big-support/general-type-normal-closure case. Current parallel work studies canonical-form representations, cubic resolvents, divisor geometry, specialization of maps, direct Hodge transfer, and the bridge to earlier minimum-selector projections.

A second route is direct control of the primitive integral volume or middle cohomology in the remaining nonfibred class, including Picard number one. On the transition route, a universal bounded-endpoint theorem is still missing, and the circuit result rules out only one particular coalescence shortcut.

The [continuation record](../work/continuation.md) identifies the completed files, research-team organization, and remaining tasks. The original research goal remains active.
