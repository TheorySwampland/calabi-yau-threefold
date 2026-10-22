# A section-preserving volume replacement

Date: 2026-10-22. Status: new deductions from the accepted integral movable realization, strict movable-volume decrement and nef endpoint Riemann–Roch identity. Unchanged inputs are used without a new audit. The replacement removes the entire fixed-divisor branch for a bounded-volume selection strategy, while explicitly allowing the Chern degree to increase. It does not prove that the remaining selected volume is uniformly bounded.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold and $L$ an integral nef big divisor with $r=h^0(X,L)\ge2$. Write its complete linear system as

$$
|L|=|M|+N,
\tag{1}
$$

where $N$ is the full effective fixed divisor and $|M|$ has no fixed divisor. There is a finite sequence of smooth projective flops to a model $X'$ on which the transform $M'$ is nef. It has the following properties.

* The integral class $M'$ is nonzero and its complete system has no fixed divisor.
* Its complete section space has dimension $r$, and its complete rational map has the same image and generic degree as the map of $|L|$, under the birational marking and the natural projective identification of section spaces.
* If $M'$ is nonbig, it supplies a proper fibration under accepted semiampleness.
* If $M'$ is big, then

    $$
    W:=(M')^3\le V:=L^3,
    \qquad W<V\text{ whenever }N\ne0,
    \tag{2}
    $$

    and its intrinsic Chern value satisfies the exact identity

    $$
    \boxed{\kappa(M)=c_2(X')M'
    =c_2(X)L+2(V-W).}
    \tag{3}
    $$

One removal of the full fixed part suffices. No repeated removal is needed: smooth flops preserve the absence of fixed prime divisors in the complete system.

In particular, any hypothesis producing a uniformly bounded positive integral movable volume may impose, without loss of the desired Hodge bound, that its selected divisor is nef on a smooth model and has no fixed divisor, apart from the already bounded one-section branch. This bypasses arbitrary multiple fixed supports as well as the particular negative-prime configurations analyzed previously. It does **not** preserve Chern minimality or lower the Chern degree.

## The actual replacement

Since $r\ge2$, the moving part $M$ is a nonzero integral movable divisor. Multiplication by the fixed section of $N$ identifies

$$
H^0(X,M)\simeq H^0(X,L).
\tag{4}
$$

The two complete rational maps are the same: the fixed section cancels from every ratio of sections. The accepted [smooth movable realization theorem](small-wall-nef-trace-production.md) gives a finite $M$-negative program with an integral nef endpoint $M'$ on a smooth model $X'$.

A smooth flop is an isomorphism in codimension one. Its strict transform identifies complete section spaces and prime valuations, so $|M'|$ still has no fixed divisor. These identifications also preserve the ratios defining the complete map. Thus neither the image nor its generic degree changes during the replacement.

If $M'$ is nonbig, accepted semiampleness gives a morphism of dimension one or two. If it is big, its volume is the positive integer $W$. Volume monotonicity gives $W\le V$. For nonzero $N$, the strict-decrement lemma in [negative-chern-prime-short-path.md](negative-chern-prime-short-path.md#a-strict-decrement-of-movable-volume) applies to the nef big $L$ and the big movable $M=L-N$, proving $W<V$.

Both $L$ and $M'$ are nef and big. Nef-big vanishing and Riemann–Roch, together with (4), give

$$
12r=2V+c_2(X)L=2W+c_2(X')M'.
\tag{5}
$$

This proves (3). In particular, the Chern increase is positive whenever a nonzero fixed part was removed in the big case. The decreasing quantity is volume at fixed complete section count, not the pair consisting first of Chern degree and then of volume.

The replacement changes the divisor from $L$ to $M$ as well as changing its nef model. It does not assert that flopping the original divisor $L$ removes its fixed part.

## The exact charge of a fixed divisor

There is a stronger fixed-part consequence than the prime-selection statement alone. Suppose $N\ne0$ and the moving part is big. In a strictly $M$-negative program, expand the smooth-flop multiplicities as a list of positive integer weighted intersections, and let their sum be $S\in\mathbf Z_{\ge0}$. The Chern formula gives

$$
c_2(X)M-\kappa(M)=2S.
$$

Since $c_2(X)M=c_2(X)L-c_2(X)N$, equation (3) gives

$$
\boxed{
c_2(X)N=-2\bigl((V-W)+S\bigr)\le-2.}
\tag{6}
$$

Thus the **total** fixed divisor has strictly negative Chern pairing whenever the moving part is big. This needs no global Chern-minimality assumption. In particular, it contains a negative-Chern prime, whose degree belongs to $\{-6,-4,-2\}$ by the accepted prime floor and parity.

If $N=\sum a_iE_i$ and $s(N)=\sum a_i$, the prime floor also yields

$$
\boxed{(V-W)+S\le3s(N).}
\tag{7}
$$

The mass $s(N)$ is not uniformly bounded here. Equation (7) is an exact accounting constraint on an actual replacement, not an absolute bound for its volume or Chern degree. If the moving part is nonbig, the fibration conclusion applies instead; equations (3) and (6) have only been asserted in the big case where nef-big vanishing is available.

## A minimum-volume selector

Now suppose no smooth flop model of $X$ admits a proper fibration. Every nonzero rational closed movable class then has a big nef endpoint. For integral classes its volume is a positive integer. Therefore

$$
v_X=\min\{\operatorname{vol}(D):
0\ne D\in\overline{\operatorname{Mov}}^1(X)\cap N^1(X)_{\mathbf Z}\}
\tag{8}
$$

exists and is attained. Choose a smooth nef representative $L$ with $L^3=v_X$.

If $h^0(L)=1$, Riemann–Roch and Chern nonnegativity give $v_X\le6$. In the nonfibred residual with $\rho>36$, the accepted exclusion of a big Chern-null nef trace makes $c_2L$ a positive even integer, sharpening the bound to $v_X\le5$.

If $h^0(L)\ge2$, (2) excludes every nonzero fixed divisor: its removal would produce a nonzero integral movable class of smaller positive volume. Hence

$$
\boxed{v_X>6\quad\Longrightarrow\quad |L|\text{ has no fixed divisor}.}
\tag{9}
$$

This assertion has no Picard-rank restriction; the threshold improves to five when $c_2L>0$, including the stated high-rank residual. All fixed-support configurations are excluded from this selected complete system, not merely the single-supported cases.

The selected class is also an atom of the actual integral movable semigroup. Suppose $L=A+B$ numerically, with nonzero integral closed movable classes $A,B$. Each has a big nef endpoint and a nonzero section by nef-big Riemann–Roch, so $B$ has an effective representative on the original marked model. The strict-decrement lemma gives

$$
\operatorname{vol}(A)<L^3=v_X,
$$

contradicting (8). In particular, $L$ is primitive. This retains the useful additive indecomposability of a Chern minimizer while using a quantity that directly serves the bounded-volume route.

No upper bound for $v_X$ is obtained merely from its definition or its atom property. The minimum is attained within the actual birational class; no formal lattice construction is substituted for the threefold.

## Consequence for the complete map

Continue with no fibred smooth model, without a Picard-rank restriction. If the fixed-divisor-free complete system of the minimum-volume $L$ is composed with a pencil, the standard resolution and Stein-factor argument gives

$$
L\sim aF,\qquad a\ge1,
$$

where $F$ is the nonzero integral movable class of a connected general fibre and the base is $\mathbf P^1$. Its volume is $v_X/a^3$. Minimality in (8) forces $a=1$, so completeness gives $h^0(L)=2$. Riemann–Roch gives $v_X\le12$, improved to eleven when $c_2L>0$, by the pencil calculation of [minimal-chern-section-reduction.md](minimal-chern-section-reduction.md), with volume minimality replacing Chern minimality.

The [nef-big complete-map theorem](nef-big-pencil-map-bound.md) applies to the resulting nef divisor without any Chern-minimality hypothesis. Allowing $c_2L=0$ replaces its Riemann–Roch estimate by $v_X\le6r$, where $r=h^0(L)$, and gives the following rank-independent versions.

* Surface image with a smooth general member gives a fibred smooth model or $v_X\le54$. Indeed, $r\le9$ gives this bound directly; for $r\ge10$, $(r-2)^2>6r$ still makes the canonical pencil free and $6r/(r-2)<8$ still bounds its positive even fibre degree by six, so $v_X>49$ gives a fibration.
* A generically finite complete map of degree at least seven gives $v_X\le126$. The inequalities $\delta(r-3)\le v_X\le6r$ give $r\le3\delta/(\delta-6)\le21$.

When $c_2L>0$, the sharper bounds remain $53$ and $119$. The [canonical-section follow-up](canonical-section-pencil-descent.md) enlarges the surface-image branch to a normal general member with Du Val singularities. Its proof allows $c_2L=0$ by using $v_X\le6r$: the case $r\le14$ gives $v_X\le84$, while $r\ge15$ forces the free canonical pencil on the crepant resolution to descend and gives a fibration whenever $v_X>49$. The sharper positive-Chern bound is $83$.

Consequently, if $v_X>126$, the selected complete system has no fixed divisor, has at least twenty-two sections, and its surface-image branch must have general member outside that normal canonical class. The remaining generically finite maps have degree at most six. For degrees four, five or six, their normal image is rationally connected: with $r\ge22$, the inequalities $\deg Z\le6r/\delta<2(r-3)$ meet the rational-hyperplane-surface criterion in the same follow-up. Degrees one, two and three are not treated by that criterion. The first volume threshold improves to $119$ in the positive-Chern case.

Absence of fixed divisors does not mean absence of base curves. The replacement preserves a **rational map**; it does not make that map a morphism. Any bounded-cover theorem requiring a proper generically finite morphism to a normal rationally connected target still needs those additional hypotheses.

The negative-prime analysis remains relevant when one insists on controlling the original intrinsic Chern minimum. For the sufficient positive integral volume target, however, fixed components are no longer an independent obstruction: the remaining problem can be posed entirely for the complete map of an actual nef, primitive, fixed-divisor-free minimum-volume class.

## Follow-up

The [bounded-degree morphism theorem](bounded-degree-rationally-connected-map.md) now closes the globally generated complete-map branches of degrees four, five and six after the rational-connectedness reduction above. It requires a proper morphism from the Calabi–Yau source, so the remaining base-curve branch is unchanged.

## Further consequence

The stronger [minimum-volume birationality theorem](minimum-volume-birationality.md) now proves that the selected system is birational whenever $v_X\ge730$, at arbitrary Picard rank outside the fibred smooth-birational class. Thus all remaining nonbirational selected branches have bounded volume. This leaves base loci and the singularities of the degree-one image.
