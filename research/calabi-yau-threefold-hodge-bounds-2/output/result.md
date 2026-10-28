# General Hodge bound and the remaining selection problem

Date: 2026-10-28. Status: **the unrestricted proposition remains unresolved**. This unit has a new conditional boundedness criterion for rational maps, a restriction on nodal coalescence, and a direct polarization-dependent estimate for the Hodge sum. The new derivations await separate mathematical review. No counterexample to the specified proposition has been constructed.

## Target and authority

The target is a single integer $B$ such that

$$
h^{1,1}(X)+h^{2,1}(X)\le B
$$

for every smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. No polarization, degree, fibration, or fundamental-group bound is an input.

[ENTRY.md](../ENTRY.md) was read in full. The supplied papers are used directly under the authority and exact hypotheses specified in [input/README.md](../input/README.md). The prior unit and research-cache attempt retain their recorded evidence status; they are read-only inputs, and their old pauses and route restrictions do not govern this unit.

The old unit already used the identical numerical-semiampleness input. Consequently, actual semiampleness of rational nef divisors and the sufficiency of bounded minimum movable volume are inherited reductions, not new resolutions of the question.

## A rational map with a nonbig negative norm boundary

The main new criterion is proved in [volume-reduction.md](../work/volume-reduction.md). Fix a positive integer $M$. Suppose $X$ has a dominant rational map of degree $e\le M$ to a smooth projective rationally connected threefold $S$. Normalize $S$ in $\mathbf C(X)$, obtaining $p:Z\to S$, and use a nowhere-zero three-form on $X$ to define the signed norm boundary

$$
\Gamma=\frac1e p_*\bigl(R_p-\operatorname{div}_Z\Omega_X\bigr)
=\Gamma^+-\Gamma^-.
$$

Assume on this actual target model that:

* $\operatorname{Supp}\Gamma$ has simple normal crossings.
* The effective divisor $\Gamma^-$ is not big, equivalently $\kappa(S,\Gamma^-)\le2$, with $\kappa(S,0)=0$.
* Every prime divisor of $Z$ whose centre on $X$ has codimension at least two maps into $\operatorname{Supp}\Gamma^-$.

Then these threefolds have uniformly bounded Hodge numbers, with a bound depending only on $M$. The negative coefficients, their number, and the degree of the initial target are unrestricted.

The norm identity gives $K_S+\Gamma^+\sim_{\mathbf Q}\Gamma^-$ and a uniform discrepancy lower bound. Run the supplied MMP for the effective boundary $\Gamma^+$ and apply log abundance.

If $\kappa(\Gamma^-)=0$, the negative part is entirely contracted. The resulting log Calabi–Yau target belongs to an existing bounded class up to isomorphism in codimension one. All prime divisors of its finite normalization are represented on $X$, so a bounded polarization transfers with equality of section rings and yields bounded integral movable volume.

If $\kappa(\Gamma^-)\in\{1,2\}$, the semiample adjoint defines a lower-dimensional base. Any normalization prime missing from $X$ is vertical over this base. The inequalities at the horizontal prime divisors force every section of the transferred movable divisor to be constant on the proper generic fibre. Its Iitaka dimension is therefore the dimension of the base, even though vertical poles can prevent equality of the complete section rings. A movable-divisor MMP and the supplied semiampleness theorem then produce a smooth fibred flop model. The established boundedness of fibred Calabi–Yau threefolds applies.

This criterion still requires a geometric production theorem. There is no proof that every target $X$ has a bounded-degree map with this negative-part and extraction behaviour. Extracted divisors over zero or positive norm coefficients are expressly excluded by the hypothesis; coefficient averaging can otherwise hide them.

## A restriction on coalescing nodal circuits

[cone-topology.md](../work/cone-topology.md) gives a new consequence of the inherited local estimate $\mu\ge n^2$ for an isolated cDV singularity admitting a smooth small resolution.

Suppose a smooth proper family of resolved threefolds carries small contractions in which $N$ nearby ordinary nodes, with exceptional-class rank $R$, coalesce into $s$ isolated cDV clusters. Require disjoint controlled Milnor neighbourhoods, topologically trivial smooth resolved neighbourhoods, and no entering or escaping singularities. Then

$$
\boxed{s\ge\left\lceil\frac{R^2}{2N-R}\right\rceil.}
$$

If the node classes form a circuit, meaning that their only relation has full support, and $R\ge3$, every central cluster must remain a single ordinary node. A nonnodal cluster would create a relation supported on a proper subset, or would contain the whole circuit and violate the displayed inequality.

Thus controlled coalescence cannot convert a high-rank circuit into nonnodal local complexity while retaining a smooth simultaneous small resolution. Other changes of contraction, singular resolved fibres, new singularities, and divisorial transitions remain outside this obstruction.

The stronger nonnodal transition budget $r-r_0\le2g$ was already proved in the old unit, where $r$ is the Picard loss, $g$ the gain in $h^{2,1}$, and $r_0$ the node-curve rank. It is credited and reused. The old bounded-algebraic-endpoint theorem already handles arbitrary node ranks for its allowed backward transition closure; the unrestricted missing step there is reaching such an endpoint.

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

The highest-value continuation is to determine whether a bounded-degree rational-map construction can force a nonbig negative norm part and place all extracted-prime images in its support, or provide a different bounded alternative when either condition fails. The horizontal-prime argument supplies a fibration as soon as those conditions hold with positive Iitaka dimension.

A second route is direct control of the primitive integral volume or middle cohomology in the remaining nonfibred class, including Picard number one. On the transition route, a universal bounded-endpoint theorem is still missing, and the circuit result rules out only one particular coalescence shortcut.

The [continuation record](../work/continuation.md) identifies the completed files and the precise remaining tasks. The original research goal remains active.
