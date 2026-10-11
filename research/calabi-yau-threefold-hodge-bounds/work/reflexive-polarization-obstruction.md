# Reflexive polarization through a nodal smoothing

Date: 2026-10-12. Status: proved local obstruction. It rules out transporting the prescribed polarization by a flat family of rank-one reflexive sheaves; it supplies no bound on contraction rank or circuit size.

## Statement

Let $f:X\to Z$ be a projective small resolution of a nodal threefold, and let $H$ be a line bundle with positive degree on at least one exceptional curve. In particular, $H$ may be very ample. Then

\[
F=f_*\mathcal O_X(H)
\]

cannot be the central fiber of a coherent sheaf, flat over a one-parameter smoothing of $Z$, whose fibers are rank-one reflexive sheaves. The assertion remains true after any finite ramified base change.

The Calabi–Yau condition and a bound on $c_2(X)\cdot H$ are unnecessary for this obstruction.

## Noninvertibility on the target

The sheaf $F$ is rank-one reflexive. Indeed, over the complement $U$ of the nodes it is a line bundle, and sections extend across the exceptional curves on the smooth resolution because those curves have codimension two. Thus $F=j_*(F|_U)$ for $j:U\hookrightarrow Z$.

For a node $p$ with exceptional curve $C\simeq\mathbf P^1$, the analytic local class group is $\mathbf Z$. Once the small resolution is chosen, its identification with $\mathbf Z$ is given by the degree of the corresponding line bundle on $C$. Thus $F$ has nonzero local class when $H\cdot C>0$.

Noninvertibility also follows without a class-group calculation. If $F$ were invertible near $p$, then $f^*F$ and $\mathcal O_X(H)$ would agree away from $C$. Line bundles on a smooth variety that agree outside a subset of codimension two agree everywhere. This would force $H\cdot C=0$, a contradiction.

## Factorial total space

After analytic coordinate changes, the completed local ring of any one-parameter smoothing at $p$ is

\[
A_m=\mathbf C[[x,y,z,w,t]]/(xy-zw-t^m),\qquad m\ge1.
\tag{1}
\]

Here a nonzero local smoothing parameter is a unit times $t^m$; the unit can be absorbed by an analytic change of variables. A ramified base change merely changes the positive integer $m$.

For $m=1$ this ring is regular. For $m\ge2$ it is a four-dimensional hypersurface with an isolated singularity. It is therefore regular, hence factorial, in codimension at most three. The Samuel–Grothendieck theorem makes $A_m$ factorial. A primary modern proof is [Windisch, *On local divisor class groups of complete intersections*, Corollary 3.4](https://arxiv.org/pdf/2303.05270); the underlying parafactoriality theorem is also stated there as Fact 1.1.

## Flatness contradiction

Suppose a sheaf family as in the statement exists, and let $M$ denote its local module over (1). Flatness over $\mathbf C[[t]]$ makes $t$ a nonzerodivisor on $M$. Its generic fiber is torsion-free, so $M$ is torsion-free: any torsion element would vanish after inverting $t$, hence be killed by a power of $t$.

Reflexivity of the fibers supplies Serre's $S_2$ condition. At a point of the central fiber, the depth formula for the nonzerodivisor $t$ gives

\[
\operatorname{depth}M
=\operatorname{depth}(M/tM)+1.
\tag{2}
\]

Applying this after localization shows that $M$ is $S_2$ along the central fiber. Away from that fiber, the same property holds by hypothesis. Since $A_m$ is normal, a torsion-free $S_2$ module is reflexive. See [Stacks, the depth formula](https://stacks.math.columbia.edu/tag/090R) and [the reflexivity criterion](https://stacks.math.columbia.edu/tag/0AVB).

But a rank-one reflexive module over a factorial local ring is free. Consequently $M/tM$ is free of rank one, making $F$ invertible at $p$. This contradicts the positive exceptional degree. The argument applies to every $m$, proving the base-change assertion.

## Consequence for the Chern budget

A very ample class on $X$ has positive degree on every exceptional curve. Replacing its failed Cartier descent by the reflexive pushforward $F$ therefore does not produce a polarization that can be followed through a nodal smoothing within flat rank-one reflexive families.

Cartier classes pulled back from $Z$ do extend in the strict Calabi–Yau setting, as used in [the integral small-transition argument](integral-small-transition.md), but their exceptional degrees are zero. This local obstruction provides no comparison between their Chern pairings and the prescribed $c_2(X)\cdot H$.

The statement concerns rank-one reflexive fibers. It makes no claim about arbitrary higher-rank sheaves, derived objects, or families that leave the reflexive category. No geometric bound on the relation support in [the circuit reduction](small-face-circuit.md) has been obtained here.
