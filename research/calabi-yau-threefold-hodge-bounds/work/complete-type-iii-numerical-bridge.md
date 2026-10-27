# A complete numerical bridge for type III

Date: 2026-10-27. Status: deduction from the full vertical conductor calculation and the horizontal gluing theorem, pending separate mathematical review. This note combines those inputs without a further classification or independent audit. It restores the universal prime Chern floor and fixed-source linear cube growth. It retains a new possible negative numerical endpoint instead of reinstating the old exhaustive smooth-centre description.

## Result

Let $f:X\to Y$ be a primitive crepant type-III contraction from a smooth projective Calabi–Yau threefold, with exceptional prime $E$ and reduced integral centre $B$. Put $c_E=c_2(X)E$ and $g=g(\widetilde B)$, where $\widetilde B$ is the centre normalization. Then

$$
\boxed{c_E\ge-4,\qquad E^3\le8.}
\tag{1}
$$

More precisely, the two generic transverse types give

$$
\begin{array}{c|c|c}
\text{Generic type}&\text{Chern floor}&\text{negative-cube estimate}\\\hline
A_1&c_E\ge4(g-1)+\delta&-E^3\le\frac{13}{2}c_E+18(1-g)\\
A_2&c_E\ge-2&-E^3\le2c_E,
\end{array}
\qquad \delta=p_a(B)-g.
\tag{2}
$$

In the $A_1$ row, $B$ may be singular and $E$ may be vertically nonnormal. In the $A_2$ row, the horizontal gluing theorem proves that $B$ is smooth and that $E$ has the stated node and pinch singularities. These conclusions do not assert normality for every type-III divisor.

For every prime divisor $F$ on every smooth projective Calabi–Yau threefold $V$, the accepted terminating effective-divisor program and (1) give

$$
\boxed{c_2(V)F\ge-6.}
\tag{3}
$$

Thus the support and repair floor used in the pseudoeffective and canonical divisor programs is automatic on every smooth source. The numerical step bounds are restored, while the independent boundary rationality proof remains an alternative source of qualitative existence and nonvanishing.

## Exhaustion by the two generic types

At a general centre point, a transverse crepant surface resolution is the minimal resolution of a Du Val surface. Its exceptional curves belong to the one exceptional prime $E$, so monodromy acts transitively on the vertices of its connected ADE diagram. The only such diagrams are $A_1$ and $A_2$: every larger connected ADE diagram has vertices of different valency. This is the generic argument recorded in [the conductor-charge note](ce6-singular-centre-conductor-charge.md#a-tangential-conductor-forbids-a-second-primitive-ray).

The $A_1$ case is normal along its general fibre, so its nonnormal locus is vertical. The $A_2$ case has two general geometric fibre components exchanged by monodromy and a horizontal double curve. The following two numerical inputs therefore cover every primitive type-III endpoint in this setting.

## Vertical numerical input

The [full-fibre conductor theorem](vertical-type-iii-full-fibre-conductor.md#result) gives a normal conic surface over $\widetilde B$, a full-fibre conductor of integral degree $M\ge0$, and a nonnegative integral conic charge $\Delta$. Set $x=\Delta+4M$. Its exact identities are

$$
E^3=8(1-g)-x,\qquad
c_E=4(g-1)+2x-12\delta,\qquad
\chi(\mathcal O_E)=1-g-\delta.
\tag{4}
$$

The [irreducible cubic-fibre calculation](irreducible-cubic-fibre-conductor.md) and [reducible cubic-fibre calculation](reducible-cubic-fibre-conductor.md#the-general-vertical-margin) prove

$$
x\ge\frac{13}{2}\delta.
\tag{5}
$$

Every singular centre point has local delta invariant two. The irreducible-support branch has $(\Delta_b,M_b,\delta_b)=(1,4,2)$; the three-source branch has $(3,3,2)$; the two-plus-one branch has $\delta_b=2$, $M_b\ge3$ and $\Delta_b\ge1$. Thus $\delta$ is even, and these statements include nonreduced scheme fibres and nonreduced conductors.

Substitution of (5) in (4) gives the first row of (2). Explicitly,

$$
E^3+\frac{13}{2}c_E
=18g-18+12x-78\delta\ge18g-18.
\tag{6}
$$

Also $E^3\le8$ follows directly from $g,x\ge0$. No smoothness assertion about the $A_1$ centre enters this calculation.

## Horizontal numerical input

The [horizontal gluing theorem](horizontal-type-iii-conductor-gluing.md#result) proves the vanishing of the vertical conductor and the smoothness of $B$. The normalization is a smooth ruled surface over a connected double cover $B'\to B$. With $g'=g(B')$, its actual node and pinch gluing gives

$$
E^3=7-4g-3g',\qquad
c_E=6g'-4g-2.
\tag{7}
$$

Riemann–Hurwitz and $g'\ge0$ give $c_E\ge-2$, $E^3\le7$, and $E^3+2c_E\ge0$. This proves the second row of (2). The cited proof retains its simple-contraction-algebra classification input; it does not assume that a contraction algebra uniquely determines the ambient geometry.

## The universal prime floor

For an effective prime $F\subset V$, run the accepted terminating ordinary $(V,\epsilon F)$ program for sufficiently small positive rational $\epsilon$. Before $F$ contracts, every step is an $F$-negative smooth flop: a family of $F$-negative curves cannot sweep a different exceptional prime. Pseudoeffectivity excludes a fibre-type endpoint.

The smooth flop formula decreases the Chern pairing along this program. If the transform becomes nef, its Chern pairing is nonnegative. At a type-II endpoint the established formula $c_2F_*=12-2F_*^3$ and $F_*^3\le9$ give the floor $-6$. At a type-III endpoint, (1) gives the stronger floor $-4$. Hence the initial value is at least $-6$, proving (3).

This completes the endpoint argument of [the pseudoeffective Chern-bound note](pseudoeffective-chern-flop-bound.md#the-prime-divisor-chern-floor). It applies on each smooth flop model separately, including the primes in exceptional repairs. No common smooth-centre description is substituted for the two conductor calculations.

## Fixed-source cube growth

Fix an integral ample divisor $H$ on $X$. Compactness of the pseudoeffective slice $H^2D=1$ gives a finite constant $C_0\ge0$ such that

$$
|c_2(X)D|\le C_0H^2D
\qquad(D\text{ pseudoeffective}).
$$

For a type-III prime, $H^2E$ is a positive integer. The vertical row of (2), $g\ge0$, and the horizontal row therefore give the common estimate

$$
\boxed{(-E^3)_+\le
\left(\frac{13}{2}C_0+18\right)H^2E.}
\tag{8}
$$

This is condition (G) in [the positive-sign finiteness reduction](type-iii-positive-sign-finiteness.md), now for every primitive type-III divisor on this fixed polarized source. The constant depends on $(X,H)$; it is not an absolute bound over all Calabi–Yau threefolds.

## Negative endpoint and the remaining numerical possibility

Suppose first that a vertical type-III endpoint has $c_E<0$. Its floor in (2) forces $g=0$ and $\delta<4$. Since $\delta$ is even, either $\delta=0$ or $\delta=2$.

If $\delta=0$, equation (4) gives $c_E=-4+2x<0$, so $x=0$ or $1$. Thus $M=0$, the normalization conductor vanishes, and $E$ is normal. The two numerical triples are $(E^3,c_E,\chi(\mathcal O_E))=(8,-4,1)$ and $(7,-2,1)$.

If $\delta=2$, equations (4)–(5) force $x=13$. The only local branch that can attain this charge is the two-plus-one branch, with one singular centre point, $M=3$ and $\Delta=1$. It gives the additional possible triple

$$
\boxed{(E^3,c_E,\chi(\mathcal O_E))=(-5,-2,-1).}
\tag{9}
$$

No realization of (9) is asserted. The conductor bounds do not exclude it. Its normalization is rational, while its centre has arithmetic genus two. In particular, the new bounds do not establish $-E^3\le2c_E$ throughout the vertical class.

For a horizontal type-III endpoint, negative Chern degree forces $g=g'=0$, giving $(7,-2,1)$. Together with the type-II formula, these exhaust the negative endpoint triples permitted by the recorded numerical inputs. A type-III endpoint with $c_E=-4$ necessarily belongs to the normal $(8,-4,1)$ case; this recovers the equality classification needed by the prime-rank and discriminant arguments without an unrestricted normality assumption.

For an arbitrary negative-Chern prime, parity and (3) give $c_2F\in\{-6,-4,-2\}$. In its directed program the total weighted positive flop cost is

$$
S=\frac{c_2F-c_2F_*}{2}\le2.
\tag{10}
$$

Thus there are at most two strictly negative smooth flop steps. For the endpoints of Euler characteristic one, the existing cubic and Riemann–Roch calculation gives the four historical possibilities. For endpoint (9), both initial and final Chern values must be $-2$, so $S=0$. Consequently the unrestricted numerical list is

$$
\boxed{(F^3,c_2F,\chi(\mathcal O_F))
\in\{(9,-6,1),(8,-4,1),(7,-2,1),(1,-2,0),(-5,-2,-1)\}.}
\tag{11}
$$

These are necessary numerical alternatives. They do not assert existence, smoothability, or a common geometric model for all five cases. The [short-path note](negative-chern-prime-short-path.md) retains the separate type-II transition hypotheses. The [prime-rank note](nonmovable-prime-intersection-rank.md#cube-bound) records the corresponding correction to the cube lower bound at Chern degree $-2$.

## Dependency scope

The universal floor restores the numerical pseudoeffective-flop budget, the canonical repair budget, the three possible negative Chern degrees, the divisibility split, and the Chern-direction mixed margin. The stronger type-III floor and its $-4$ equality case also restore the prime-rank and discriminant conclusions. The independent big-divisor boundary proof remains valid and does not acquire a new dependency on these conductor results.

The old four-tuple negative-prime list and the old cube lower bound at Chern degree $-2$ require the correction above. Normality, smoothing, and compatibility of a transition remain subject to their separate hypotheses. Neither (3) nor (8) produces an absolute movable selector or a uniform Hodge bound.
