# Small-support divisor contraction and rounding

Date: 2026-10-23. Status: new deduction from the accepted minimum-volume, divisor-program, and primitive-contraction input, pending separate mathematical review. Every prime of degree below the minimum selector's volume is nonbig and individually contractible. For a big divisor on two such primes, rounding its positive part excludes point extraction once the minimum volume exceeds 180; the only remaining extraction is a smooth ruled surface, with an exact base-degree cost. This does not settle simultaneous contraction of three primes or the original Hodge bound.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth birational model. Let $L$ be an integral nef representative of its minimum positive integral movable volume, and put $V=L^3$. Let

$$
B=\sum_{i=1}^k b_iE_i>0,\qquad b_i\in\mathbf Z_{>0},
\qquad e=L^2B<V.
\tag{1}
$$

The divisor $L$ need not be ample or globally generated for the statements below.

* Every prime $E_i$ is nonbig, $N_\sigma(E_i)=E_i$, and $h^0(X,nE_i)=1$ for every $n\ge1$. Its support contracts crepantly after smooth flops.
* If $B$ is nonbig, its entire support contracts simultaneously after smooth flops. If $B$ is big, a divisor program contracts at most $k-1$ primes, and its positive part has an integralizing multiplier controlled by $k$, independently of $\rho(X)$.
* If $k=2$ and $B$ is big, there is exactly one exceptional prime on the final smooth crepant source. Its pullback denominator is two or three. Point extraction forces $V\le180$.
* Therefore, if $k=2$, $B$ is big, and $V>180$, the exceptional prime is a smooth $\mathbf P^1$-bundle $E\to C$. Writing $P$ for the final nef positive part and $u$ for the degree of its restriction on the base, one has

    $$
    \boxed{1=\frac{P^3}{6}+\frac{c_2(X')P}{12}-\frac u4,
    \qquad V\le48+12u-4c_2(X')P\le48+12u.}
    \tag{2}
    $$

In particular $u\ge(V-48)/12$. On a representative with no positive-genus conic root on any flop model, the base of this surviving ruled extraction is $C\simeq\mathbf P^1$.

These conclusions apply to the effective determinant lift of [chern-poor-determinant-restriction.md](chern-poor-determinant-restriction.md). In its very ample selector branch $c_2L<2V$, the total prime multiplicity is at most three. A single support prime is therefore always contractible; a big two-prime support must encounter the ruled alternative (2). The same rounding theorem applies whenever the final program has exactly one exceptional prime, including a three-prime input. Thus a big three-prime determinant either has that ruled extraction or retains exactly two exceptional primes and the bounded denominator described below.

## A low-degree prime cannot be big

The minimum gives

$$
L^2M\ge V
\quad\text{for every nonzero integral closed movable class }M,
\tag{3}
$$

by [minimum-volume-birationality.md](minimum-volume-birationality.md#a-mixed-intersection-bound-from-the-actual-minimum). Nefness of $L$ and (1) give $L^2E_i<V$.

Suppose some multiple of a prime $E$ with $L^2E<V$ had two independent sections. Choose an effective member $E_n\ne nE$ and write

$$
E_n=aE+R,\qquad E\not\subset\operatorname{Supp}R.
$$

Then $a<n$: otherwise the nonzero effective divisor $E_n-nE$ would be linearly trivial. Thus $R\sim(n-a)E$ and the two members $R,(n-a)E$ have no common prime component. A positive multiple of $E$ is movable, so the integral numerical class $E$ belongs to the closed movable cone. Equation (3) gives a contradiction.

Consequently $h^0(nE)=1$ for all $n\ge1$ and $E$ is nonbig. This is the elementary prime argument already used in [nonbig-support-terminal-reduction.md](nonbig-support-terminal-reduction.md#the-actual-cone-at-the-endpoint), now applied before reaching a canonical endpoint.

For completeness, $N_\sigma(E)=aE$ with $0\le a\le1$, because $E$ is effective and has only this prime support. If $a<1$, the positive part $(1-a)E$ is nonzero and closed movable, again putting $E$ in that cone. Hence $a=1$. The accepted nonbig-divisor program contracts this prime after smooth flops. It contracts the entire support in exactly the same way whenever $B$ itself is nonbig.

It does not follow that a sum of individually nonbig primes is nonbig. That distinction is retained in the next argument.

## Denominator controlled by support

Run the [finite canonical divisor program](canonical-boundary-rationality.md) for the effective integral divisor $B$. Its final diagram has

$$
X\dashrightarrow X'\xrightarrow{g}Y,
\qquad
P=g^*D,
\tag{4}
$$

where $X\dashrightarrow X'$ is a sequence of smooth flops, $Y$ is $\mathbf Q$-factorial Gorenstein canonical, and $D$ is the integral nef Weil pushforward of $B$. The strict transform of $P$ on $X$ is $P_\sigma(B)$.

Every divisorial step contracts a prime in the transform of $\operatorname{Supp}B$: a curve covered by a negative extremal divisor cannot be outside the support of the effective divisor directing that step. A contracted prime never reappears under the subsequent small modifications. The number $s$ of such steps equals the number of exceptional prime divisors of $g$.

If $B$ is big, the final divisor $D$ is nonzero and big. At least one original support prime therefore survives, so

$$
s\le k-1.
\tag{5}
$$

Moreover $s\ne0$, because otherwise $B$ would become nef after smooth flops, contradicting (3) and (1).

The index input in [canonical-boundary-rationality.md](canonical-boundary-rationality.md#one-common-cartier-multiplier) depends on the actual number of crepant exceptional primes, rather than necessarily on the full source rank. Applied only on the final model, it gives one multiplier

$$
1\le q\le C_{k-1},
\qquad C_s=6^{2^s}3^{2^s-1}\quad(s\ge1),
\qquad qP\text{ integral and nef}.
\tag{6}
$$

No least common multiple over all intermediate models is needed for this final positive part. The smooth trace of $qP$ back on $X$ is integral and closed movable. Therefore

$$
\boxed{L^2P_\sigma(B)\ge\frac Vq,
\qquad \operatorname{vol}(B)=P^3\ge\frac V{q^3}.}
\tag{7}
$$

For $k\le3$ this yields $q\le C_2=34992$. It is a support-dependent quantization, not a volume upper bound. Clearing the denominator may produce a class of larger volume than the original selector.

The equality $h^0(X,B)=1$ will also be used. If $B$ had two sections, its nonzero integral moving part $M$ would satisfy $L^2M\ge V$, while $L^2M\le L^2B<V$. Normality and pushforward identify the degree-one section spaces along the actual divisor program as well as their sufficiently divisible section rings; hence $h^0(Y,D)=1$.

## Two primes force one primitive extraction

Suppose $k=2$ and $B$ is big. Then $s=1$, so $g$ in (4) has relative Picard rank one and one exceptional prime $E$. Every contracted curve lies in $E$: the negativity lemma gives one such curve with negative $E$-degree, and all contracted curves have the same numerical ray. Thus $g$ is a primitive divisorial contraction, with no separate small exceptional locus.

Write

$$
P=\widetilde D+aE,
\qquad \widetilde D\text{ integral Cartier on }X'.
\tag{8}
$$

If $a$ were integral, $P$ would be integral and its movable trace would contradict (1) and (3). The single-exceptional restriction calculation in [transition-defect-repair-index.md](transition-defect-repair-index.md#picard-loss-one) applies here without any smoothing hypothesis. It gives exactly the following possible fractional cases.

| Image of $E$ | Surface $E$ | Denominator of $a$ |
| --- | --- | --- |
| Point | $\mathbf P^2$ | $3$ |
| Point | Smooth quadric or quadric cone | $2$ |
| Curve | Smooth $\mathbf P^1$-bundle | $2$ |

To recall the numerical reason, a type-II exceptional surface has $1\le E^3\le9$, and $P|_E\equiv0$ gives $a^2E^3\in\mathbf Z$. A denominator $q$ consequently satisfies $q^2\mid E^3$. Surface Riemann–Roch excludes denominator two at degree four; the $(-1)$-curve excludes it on $\mathbb F_1$. In type III the full conic fibre has $E$-degree $-2$, so $2a\in\mathbf Z$; any reducible or double fibre has a reduced line of $E$-degree $-1$, forcing integrality. The remaining conic bundle is smooth.

The smoothing exclusions in the cited note are not imported: the plane is allowed at this stage, and the ruled base can have any genus. The next step excludes the point cases directly by the selector volume.

## Round the positive part once

Let

$$
A=\lceil P\rceil=P+\delta E,
\qquad \delta=\lceil a\rceil-a\in(0,1).
\tag{9}
$$

This is an integral Cartier divisor on the smooth $X'$. Normality gives

$$
H^0(X',A)=H^0(Y,D)=\mathbf C.
\tag{10}
$$

Indeed an effective Weil divisor $D+\operatorname{div}(f)$ downstairs has effective rational pullback; rounding up commutes with adding the integral principal divisor upstairs. Conversely, an effective divisor upstairs pushes forward to an effective divisor downstairs. This proves (10) directly, without assuming generation of the section ring in degree one.

In the three fractional cases above, $(X',\delta E)$ is klt. This is immediate for smooth $E$. At the vertex of a quadric cone, one ordinary point blowup resolves the pair: the strict transform is smooth, meets the exceptional plane transversely, and its discrepancy is $2-2\delta>0$. This verifies the same klt conclusion directly. Since

$$
A-(K_{X'}+\delta E)=P
$$

is nef and big, Kawamata–Viehweg vanishing gives $H^i(X',A)=0$ for $i>0$. A precise version allowing a nef-big difference is [Fujino, *Introduction to the log minimal model program for log canonical pairs*, version 6.01, Corollary 2.49, p. 55](https://www.math.kyoto-u.ac.jp/~fujino/MMP21-s.pdf#page=56). Thus

$$
\boxed{1=\chi(X',A)=\frac{A^3}{6}+\frac{c_2(X')A}{12}.}
\tag{11}
$$

The raw rounding correction, rather than only the denominator, now controls the point cases.

## Point extraction gives bounded minimum volume

When $g(E)$ is a point, $P^2E=PE^2=0$. Equation (11) becomes

$$
1=\frac{P^3}{6}+\frac{c_2(X')P}{12}
 +\frac{\delta^3E^3}{6}+\frac{\delta c_2(X')E}{12}.
\tag{12}
$$

For $E=\mathbf P^2$, one has $(E^3,c_2E)=(9,-6)$ and $\delta\in\{1/3,2/3\}$. The last two terms are respectively $-1/9$ and $1/9$. Since $P$ is nef, $c_2(X')P\ge0$, so

$$
P^3\le\frac{20}{3},
\qquad V\le\operatorname{vol}(3P)=27P^3\le180.
\tag{13}
$$

For a smooth quadric or quadric cone, $(E^3,c_2E)=(8,-4)$ and $\delta=1/2$. The correction in (12) is zero, giving

$$
P^3\le6,
\qquad V\le\operatorname{vol}(2P)=8P^3\le48.
\tag{14}
$$

These bounds use the intrinsic minimum and so survive the flops needed to expose $E$. No nefness of the transported original $L$ on $X'$ is assumed.

## The ruled correction is a base degree

The remaining fractional case has $\delta=1/2$ and a smooth ruled surface $p:E\to C$, with $g=g(C)$. The nef pullback restricts as $P|_E=p^*M$ for a rational divisor class $M$ of degree $u\ge0$. Adjunction and the ruled-surface formulas give

$$
P^2E=0,\qquad PE^2=-2u,
\qquad E^3=8(1-g),\qquad c_2(X')E=4(g-1).
\tag{15}
$$

Substitution in (11) cancels the genus terms:

$$
1=\frac{P^3}{6}+\frac{c_2(X')P}{12}-\frac u4.
\tag{16}
$$

Since $2P$ is integral nef and big, $V\le8P^3$. Combining this with (16) and $c_2(X')P\ge0$ proves (2). In particular, $u=0$ gives the already bounded threshold $V\le48$. An unbounded-volume survivor must pay unbounded positive degree on the contracted base curve.

On the root-free representatives of [generic-root-free-representative.md](generic-root-free-representative.md), positive-genus ruled extraction is absent on every flop model, so $C\simeq\mathbf P^1$. Formula (16) still has the same unbounded parameter $u$; rationality of the base does not remove it.

In the specific Chern-poor determinant application, $b_1+b_2\le3$. Label the contracted prime $E$ and the surviving prime $F$. In the ruled branch the surviving coefficient must be odd, because $2a=b_F(F\cdot\text{fibre})$ is an odd integer. Hence $b_F=1$, $b_E\in\{1,2\}$, and

$$
P=F+\frac d2E,
\qquad d\in\{1,3\},\qquad d<2b_E,
\qquad 2P=2F+dE.
\tag{17}
$$

These are finite coefficient patterns. They do not bound the degree $u$ or the volume of this integral movable class.

## Remaining issue

The previous alternative of a big rigid support prime is now excluded: every small prime is nonbig and all its multiples remain fixed. What can still be big is a sum of several such primes. For two-prime support the fractional point branches are absolutely bounded, leaving the precise ruled term (16). For three-prime support, the final denominator is uniformly bounded by (6), but rounding a boundary with two exceptional components introduces intersection and singularity questions not settled here.

A nonbig determinant can be contracted, but that operation reaches a canonical model and need not admit a Hodge-monotone smoothing. Nor does it preserve the original very ample selector across arbitrary flops. The new contraction and rounding results therefore narrow the determinant mechanism without supplying the missing global vanishing, an absolute minimum-volume bound, or an unbounded-Hodge sequence.

## Current follow-up

The [ruled normality obstruction](ruled-rounding-normality-obstruction.md) makes the rational-base coefficient-three alternative nonnormal: $q(F)=p_a(F\cap E)=2u+4$. In the coefficient-one alternative, all-multiple rigidity gives $F^3\le-1$, $c_2P\ge12$ and $V\le12u$. Neither bounds $u$ absolutely. The [sequential Weil-pullback theorem](sequential-weil-pullback-fixed-support.md) removes the two-exceptional rounding-vanishing obstacle on a suitable smooth crepant source. For reduced three-prime support its integral transform is precisely the surviving prime $F$, with no higher line-bundle cohomology, $\chi(\mathcal O_F)=1$ and $F^3\le9$. The remaining problem is the explicit exceptional cubic and Chern correction, rather than an unproved klt condition on a rounded boundary.
