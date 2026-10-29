# A point-fibre obstruction to primitivity

Date: 2026-10-28. Status: a geometric nonprimitivity criterion for an actual projective contraction, with the argument below; pending separate mathematical review. It does not bound the complete rational exceptional inventory or the Hodge numbers of every primitive endpoint.

An actual projective flop configuration can certify that a proposed primitive endpoint is not primitive. Suppose attached ordinary flop curves can all be absorbed into a smooth del Pezzo divisor over one fixed point, leaving that divisor as the entire exceptional fibre. On a primitive Calabi–Yau threefold the resulting del Pezzo degree must be at least five. In particular, at most four such curves can be absorbed into a plane and at most three into a degree-eight del Pezzo surface.

This is a constraint on a common projective target and its global smoothing. It is not a bound for arbitrary independent node curves, and local Atiyah floppability does not supply its projective hypotheses.

## Actual absorption configuration

Let $X$ be a smooth strict projective Calabi–Yau threefold which is primitive in Gross's sense: it has no birational contraction admitting a smoothing to a different smooth deformation class. In particular, the hypotheses below may be tested on any smooth flop model of a birationally primitive endpoint.

Suppose an actual projective crepant birational contraction

$$
h:X\longrightarrow Z
\tag{1}
$$

to a normal projective Gorenstein canonical Calabi–Yau threefold is an isomorphism away from a single point $p\in Z$, and has entire exceptional locus

$$
E\cup C_1\cup\cdots\cup C_N=h^{-1}(p)_{\mathrm{red}}.
\tag{2}
$$

Assume:

* $E$ is a smooth del Pezzo surface, of degree $d_0=K_E^2\le9$;
* the $C_i$ are pairwise disjoint $(-1,-1)$-curves, each outside $E$ and meeting it transversely at exactly one point;
* projective flops over the fixed target $Z$ of all these curves are actually available;
* the resulting surface $S=\operatorname{Bl}_{p_1,\ldots,p_N}E$ is del Pezzo, where $p_i=E\cap C_i$.

The last condition is a condition on the actual attachment positions. It is not automatic from the number of curves. The entire-exceptional-locus condition in (2) excludes additional singular fibres or unaccounted exceptional primes.

**Theorem.** Under these hypotheses,

$$
\boxed{N\le d_0-5.}
\tag{3}
$$

If $X^+$ is the resulting smooth projective flop model and $S\subset X^+$ is the transformed divisor, then

$$
\boxed{c_2(X^+)S\le2.}
\tag{4}
$$

Thus (3) gives $N\le4$ for $E\simeq\mathbf P^2$, and $N\le3$ for $E\simeq\mathbb F_1$ or $\mathbf P^1\times\mathbf P^1$. If $d_0\le4$, even the case $N=0$ is excluded by primitivity.

## The flop produces one del Pezzo fibre

Blow up one of the supplied curves $C_i$. The exceptional divisor is $\mathbf P^1\times\mathbf P^1$. Since $E$ meets $C_i$ transversely once, its strict transform is the blowup of $E$ at $p_i$ and meets the exceptional quadric in a fibre of the first projection. The other blowdown, defining the flop, maps that fibre isomorphically to the flopped curve. Thus the transformed surface is $\operatorname{Bl}_{p_i}E$ and contains the flopped curve as its new exceptional $(-1)$-curve.

The curves are disjoint, so the supplied relative flops give

$$
h^+:X^+\longrightarrow Z,
\qquad
\operatorname{Exc}(h^+)=S,
\qquad
S\simeq\operatorname{Bl}_{p_1,\ldots,p_N}E.
\tag{5}
$$

All the former attached curves now lie inside $S$; no additional exceptional component appears away from the original fibre. The target is still the same $Z$, not a new analytically glued space. Projectivity is part of the hypothesis on the relative flops.

Adjunction on the smooth Calabi–Yau model gives $S|_S=K_S$. In particular,

$$
S^3=K_S^2=d_0-N=:d.
\tag{6}
$$

By the position hypothesis, $-K_S$ is ample. The line bundle $-S$ is therefore $h^+$-ample: its restriction is ample on the only positive-dimensional fibre, and nilpotent fibre structure does not change ampleness. This is a genuine contraction of one del Pezzo divisor to an isolated point; its relative Picard rank is not assumed to be one.

## Low degree supplies the forbidden global smoothing

For $d\le4$, the resulting point germ is an isolated complete intersection. Here is the relation to the actual contraction rather than just to a model cone. Let

$$
I_m=(h^+_*\mathcal O_{X^+}(-mS))_p.
$$

Relative vanishing, applied to the exact sequences for successive powers of $\mathcal O(-S)$, identifies the associated graded algebra with

$$
\operatorname{gr}_I\mathcal O_{Z,p}
\simeq\bigoplus_{m\ge0}H^0(S,-mK_S).
\tag{7}
$$

The exceptional-adic and fibre-ideal topologies are cofinal, so this computes the corresponding complete filtration of the completed local ring. The anticanonical rings of smooth del Pezzo surfaces of degrees one through four are complete intersections: their generator weights and relation degrees are respectively

$$
(1,1,2,3;6),\quad
(1,1,1,2;4),\quad
(1,1,1,1;3),\quad
(1,1,1,1,1;2,2).
$$

Lifting these generators and their regular-sequence relations in the complete filtration shows that $\widehat{\mathcal O}_{Z,p}$ is a complete intersection. The low-degree local description and its smoothing consequence are treated in [Gross, *Deforming Calabi–Yau threefolds*, §3.3 and Theorem 3.8](https://arxiv.org/pdf/alg-geom/9506022). Crucially, [Gross, *Primitive Calabi–Yau threefolds*, §1 immediately before Theorem 1.9](https://arxiv.org/pdf/alg-geom/9512002#page=17) explicitly records the consequence for a divisor-to-point contraction **not necessarily primitive** with cube at most four.

There are no other singular points on $Z$, by (2). Its singularity is not an ordinary double point: an ordinary double point is terminal and cannot admit the discrepancy-zero exceptional divisor $S$ on a crepant resolution. Gross's global smoothing result therefore supplies an actual smoothing $Z\rightsquigarrow W$. The central vanishings of $H^1(\mathcal O)$ and $H^2(\mathcal O)$ extend an ample line bundle to this smoothing; after shrinking, it is projective and its smooth fibres are strict Calabi–Yau threefolds.

The new smooth fibre is not in the deformation class of $X$. Let $a>0$ be the rank of the classes of curves contracted by $h^+$ in $H_2(X^+,\mathbf Q)$. Collapsing the del Pezzo fibre, whose first cohomology vanishes, gives

$$
b_2(Z)=b_2(X^+)-a.
$$

The Milnor fibre of an isolated three-dimensional complete intersection has reduced cohomology only in degree three, so its smoothing has

$$
b_2(W)=b_2(Z)<b_2(X^+)=b_2(X).
\tag{8}
$$

Thus the same target in the original contraction (1) admits a smoothing to a different smooth deformation class, contrary to primitivity. This proves $d\ge5$ and hence (3). In particular, the proof already needs only primitivity of the original $X$; birational primitivity permits applying it on every source flop model.

Finally, adjunction and the Noether formula on the smooth del Pezzo surface give

$$
c_2(X^+)S=c_2(S)-K_S^2=12-2d\le2,
$$

proving (4). This is the Chern pairing on the actual final model. It is not a sign transported unchanged through the flops.

## Why a local flop does not normalize the whole inventory

A natural attempted shortcut would replace every point-contracted $\mathbb F_1$ by a plane using its negative section. That shortcut fails already for a primitive point contraction on a fixed projective model.

Suppose $E\simeq\mathbb F_1$ is the exceptional surface of a primitive point contraction. Let $s$ be its negative section and $f$ a ruling fibre. Adjunction gives

$$
E\cdot s=-1,\qquad E\cdot f=-2.
$$

The normal sequence of $s$ splits as $N_{s/X}\simeq\mathcal O(-1)\oplus\mathcal O(-1)$. Nevertheless, relative Picard rank one forces

$$
\boxed{[f]=2[s]\quad\text{in }N_1(X).}
\tag{9}
$$

Every nef supporting divisor which vanishes on $s$ consequently vanishes on $f$ and on all curves of $E$. Its contraction collapses the whole surface. There is no projective small contraction of $s$ alone on this model. Local Atiyah surgery is therefore not a construction of the projective flops required in (5).

This does not exclude changing other geometry first. It identifies the precise failure of the direct local-to-projective replacement, so that such a replacement cannot be used to bound the rational inventory without a new global supporting class or contraction.

## Primitive geometry still not controlled globally

The existing maximal partial-transition theorem also implies that every small contraction from a primitive smooth source consists of independent ordinary-node curves. Otherwise its actual smoothable part would lower the Picard number. That is inherited input, not a new node-rank estimate here.

The new theorem gives a finite attachment budget for a specified common-point absorption configuration. It supplies a nonprimitivity certificate whenever that configuration produces degree at most four, or equivalently final Chern pairing greater than two. It does not produce a common point target for arbitrary retained nodes, prove that all required flops are projective, or preserve del Pezzo positivity for arbitrary attachment positions. A larger fibre with several exceptional divisors is outside the sole-divisor smoothing argument.

The remaining primitive endpoint may therefore still have an uncontrolled rational exceptional inventory, independent node curves, or Picard number one. No bounded presentation, universal fibration, or absolute Hodge bound follows from this attachment theorem alone.
