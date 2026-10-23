# A divisorial base criterion for a bounded-degree rational map

Date: 2026-10-23. Status: new deduction, pending independent mathematical review. This extends [the bounded-degree morphism theorem](bounded-degree-rationally-connected-map.md) to a precisely specified class of rational maps. It also separates the norm boundary's effectiveness from its discrepancy estimate and identifies the obstruction when the normalized finite source extracts divisors over the smooth source.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold, and let

$$
f:X\dashrightarrow Y
$$

be a dominant generically finite rational map to a normal projective threefold, of degree $\delta$. Resolve it as

$$
W\xrightarrow{a}X,\qquad h:W\longrightarrow Y,
$$

and let $p:Z\to Y$ be the normalization of $Y$ in $\mathbb C(X)$. The morphism $h$ factors through a birational morphism $W\to Z$.

**Proposition.** The following conditions are equivalent.

1. Every $a$-exceptional prime divisor maps by $h$ into a subset of dimension at most one.
2. Every prime divisor of $Z$ has a divisorial centre on $X$; equivalently, $Z$ extracts no prime divisor over $X$.
3. A nowhere-zero volume form on $X$ has zero divisor on $Z$.
4. After a finite sequence of smooth projective flops $X\dashrightarrow X^+$, the rational map $f$ becomes a proper generically finite morphism $X^+\to Y$ of the same degree.

Condition 1 is independent of the chosen resolution. If $A$ is any ample Cartier divisor on $Y$ and $H=h^*A$, it is also equivalent to the numerical condition

$$
\boxed{H^2\cdot E=0\quad\text{for every }a\text{-exceptional prime }E.}
\tag{1}
$$

**Boundedness consequence.** Fix $M\ge1$. If $\delta\le M$, $Y$ is rationally connected, and these equivalent conditions hold, then $X$ has a nonzero integral big movable divisor of volume at most the constant $V(M)$ from the morphism theorem. This class and its smooth-deformation-and-smooth-Calabi–Yau-birational saturation are birationally and Hodge bounded. If $Y$ is merely uniruled, the Hodge conclusion still holds by the established infinite-fundamental-group and uniruled-target reductions.

The proposition permits an actual base locus on $X$. Its condition concerns the images of exceptional divisors on a resolution, rather than just the codimension of the base locus.

## The norm sub-pair for an arbitrary rational map

First keep $f$ arbitrary, without the proposition's condition. Fix a nowhere-zero top form $\Omega_X$, viewed as a rational top form on every model of $\mathbb C(X)$. On $Z$ it defines the Weil canonical divisor

$$
K_Z^{\Omega}:=\operatorname{div}_Z\Omega_X
=\sum_{F\subset Z}\bigl(A_X(F)-1\bigr)F.
\tag{2}
$$

Here $A_X(F)$ is the log discrepancy of the divisorial valuation $F$ over the smooth variety $X$. It is a positive integer, equals one precisely when its centre is a divisor on $X$, and is at least two for an exceptional divisor over $X$. Thus (2) is effective and is supported exactly on the extracted primes of $Z$. No $\mathbb Q$-Cartier assertion for $K_Z^{\Omega}$ is required.

Let $R_p$ be the finite ramification divisor, with coefficient $e_F-1$ at $F$. Define the rational Weil divisor

$$
\Gamma=\frac1\delta p_*\bigl(R_p-K_Z^{\Omega}\bigr).
\tag{3}
$$

Choose a rational top form $\omega$ on $Y$, write $K_Y=\operatorname{div}\omega$, and put $p^*\omega=u\Omega_X$. The codimension-one ramification and norm formulas give

$$
\boxed{\delta(K_Y+\Gamma)=\operatorname{div}_Y\operatorname{Nm}(u).}
\tag{4}
$$

Consequently $K_Y+\Gamma$ is $\mathbb Q$-Cartier and $\mathbb Q$-linearly trivial, with index dividing $\delta$. This calculation uses the pushforward mechanism in [Fujino–Gongyo, proof of Lemma 1.1, §2](https://www.math.kyoto-u.ac.jp/~fujino/subadjunction5.pdf#page=3). Their effective-boundary lemma is not being applied to the possibly negative boundary (3).

There is still an automatic discrepancy bound. Let $E$ be a divisorial valuation over $Y$, and normalize a model containing $E$ in $\mathbb C(X)$. Write $F_i$ for its extensions, with ramification indices $e_i$ and residue degrees $f_i$. If $k_E=\operatorname{ord}_E\omega$, then

$$
v_{F_i}(u)=e_i(k_E+1)-A_X(F_i).
$$

Taking the norm in (4), using $\sum_i e_if_i=\delta$, yields

$$
\boxed{
A_{Y,\Gamma}(E)
=\frac1\delta\sum_i f_iA_X(F_i)
\ge\frac1\delta.
}
\tag{5}
$$

Thus every such rational map gives a uniformly $1/M$-lc **sub-pair** when $\delta\le M$. The formula uses discrepancies over the original smooth $X$, not discrepancies of $Z$ with its possibly nontrivial or non-$\mathbb Q$-Cartier canonical divisor. Effectiveness is a separate issue; (5) alone does not supply an effective log-Calabi–Yau pair or the target boundedness theorem.

## Exact effectiveness criterion

For a prime divisor $B\subset Y$, the coefficient of (3) is

$$
\boxed{
\gamma_B
=1-\frac1\delta\sum_{F\mid B}f_FA_X(F).
}
\tag{6}
$$

In particular,

$$
\Gamma\ge0
\quad\Longleftrightarrow\quad
\sum_{F\mid B}f_FA_X(F)\le\delta
\quad\text{for every prime }B\subset Y.
\tag{7}
$$

A stronger sufficient condition is

$$
e_F\ge A_X(F)\quad\text{for every prime }F\subset Z,
\tag{8}
$$

equivalently $R_p-K_Z^{\Omega}\ge0$ before pushforward. At a prime that is already divisorial on $X$, this inequality is automatic. The nontrivial condition in (8) concerns the ramification indices of the extracted primes.

When (7) holds, every nonzero coefficient belongs to

$$
\left\{\frac1\delta,\ldots,\frac{\delta-1}{\delta}\right\}.
$$

If $Y$ is rationally connected and $\delta\le M$, (4)–(7) therefore imply boundedness of the target pairs modulo flops by the same published input used in [the morphism theorem](bounded-degree-rationally-connected-map.md#bounded-target-in-codimension-one). This is a valid conclusion even when $Z$ extracts divisors. It is a bound on the target pair, not yet a bound on the source movable volume.

Effectiveness bounds each extracted log discrepancy by

$$
A_X(F)\le\frac{\delta}{f_F}\le M.
\tag{9}
$$

It does not force $A_X(F)=1$. Even the local valuation pattern $e_F=2$, $f_F=1$, $A_X(F)=2$ gives $\gamma_B=0$ with an extracted divisor. Geometrically this pattern occurs in the following conditional local mechanism: a stabilizer acting by $(-1,-1,1)$ along a smooth curve fixes the exceptional divisor of its blowup generically, with ramification index two; blowing up the curve has log discrepancy two. This is a local explanation of the cancellation, not a newly asserted global Calabi–Yau example.

In general a branch divisor can be invisible in the norm boundary:

$$
\gamma_B=0,
\qquad p_*R_p\text{ has a positive coefficient at }B.
\tag{10}
$$

Its ramification contribution has been cancelled by $p_*K_Z^{\Omega}$. Therefore a bounded family of pairs $(Y',\Gamma')$ does not by itself bound the actual branch support of the transported finite cover. Neither (7) nor (9) removes this distinction.

## The trace obstruction

Suppose (7) holds and replace $(Y,\Gamma)$ by a bounded model $(Y',\Gamma')$ isomorphic in codimension one. Normalize $Y'$ in $\mathbb C(X)$ to obtain $Z'$. Finite morphisms preserve codimension, so $Z$ and $Z'$ have the same prime divisors; in particular, extraction over $X$ persists.

For an ample globally generated Cartier divisor $A'$ on $Z'$, choose a common resolution

$$
W\xrightarrow{a}X,\qquad W\xrightarrow{q}Z',
$$

and set $D=a_*q^*A'$. The imported system has no fixed prime on $X$, so $D$ is integral, big, and movable. There is always an inclusion

$$
R(Z',A')\hookrightarrow R(X,D),
\qquad
\operatorname{vol}_X(D)\ge (A')^3.
\tag{11}
$$

Indeed effective Cartier divisors on $Z'$ pull back effectively and push forward effectively to $X$. In the opposite direction, a section on $X$ need not satisfy the valuation inequalities at primes of $Z'$ exceptional over $X$. These are exactly the inequalities absent from the source's divisor test.

One can express the same issue as

$$
a^*D=q^*A'+E,\qquad E\ge0\text{ and }a\text{-exceptional}.
\tag{12}
$$

The effectivity follows from the negativity lemma, since $-E=q^*A'-a^*D$ is $a$-nef. A bound for $(A')^3$ in (11) has the wrong direction for the desired upper bound on $\operatorname{vol}_X(D)$. The bound (9) concerns the canonical discrepancy and does not establish the missing section inequalities or control the divisor $E$ in (12).

Thus effectiveness plus (5) closes the log-pair step but leaves two source issues: branch components cancelled in (10), and extracted prime inequalities missing in (11). No source boundedness conclusion from effectiveness alone is made here.

## Proof of the divisorial base criterion

A prime on $W$ dominating a divisor on $Y$ also dominates a prime on $Z$, because $Z\to Y$ is finite. Conversely every prime on $Z$ has its strict transform on $W$. Therefore conditions 1 and 2 are equivalent. Equation (2), and smoothness of $X$, make condition 2 equivalent to condition 3. This proves independence from the chosen resolution as well.

For an $a$-exceptional prime $E$, projection formula gives

$$
H^2E=A^2h_*E.
$$

If $h(E)$ is a divisor, $h_*E$ is a positive multiple of that divisor and the right-hand side is positive. If its dimension is at most one, the cycle pushforward is zero. This proves equivalence with (1).

Assume these conditions. Then $K_Z^{\Omega}=0$ is a Cartier Weil divisor. On any resolution over $Z$, the orders of the compatible volume form are $A_X(F)-1\ge0$. Hence $Z$ is Gorenstein canonical, and the birational correspondence $X\dashrightarrow Z$ is crepant.

Choose a sufficiently ample Cartier divisor $A_Z$ on $Z$, and take its integral movable trace $D$ on $X$. Every prime on $Z$ corresponds to a prime on $X$, so the exact divisor test for sections gives

$$
\boxed{R(X,D)=R(Z,A_Z).}
\tag{13}
$$

The forward inequality at each prime of $Z$ comes from the corresponding prime on $X$. For the reverse inclusion, a regular section on $Z$ pulls back effectively to a common resolution and pushes forward effectively to $X$. Extra primes on $X$ impose no further restriction. This is the section-ring argument used in the morphism theorem, now justified by condition 2 rather than by an original birational morphism $X\to Z$.

Run the program directed by a small effective klt multiple of $D$. Movability excludes a negative divisorial contraction, and bigness excludes a fibre-type outcome. Every step is a $K$-trivial flop. The threefold smoothness and directed termination inputs are [Kollár, *Flops*, Theorem 2.4 and Theorem 3.5](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf#page=3), in the same form used in [canonical-small-flop-lifting.md](canonical-small-flop-lifting.md#a-directed-relative-program). They give a smooth projective model $X^+$ on which the transform $D^+$ is nef and big.

Basepoint-freeness and (13) identify its ample model with $Z$, giving a projective birational morphism

$$
b^+:X^+\longrightarrow Z.
$$

Composing with $p$ proves condition 4. A final divisorial exceptional locus of $b^+$ is allowed: the negative steps of the directed program are small, but the final nef divisor may contract divisors crepantly.

Conversely, if condition 4 holds, its Stein finite source is the same normalization $Z$. Every prime of $Z$ is the image of a prime of $X^+$ under the birational Stein morphism. Smooth flops identify the prime divisors of $X^+$ and $X$, so condition 2 follows. This completes the equivalence.

## Boundedness and scope

When $Y$ is rationally connected and $\delta\le M$, apply the accepted morphism theorem to $X^+\to Y$. It produces an integral big movable divisor of volume at most $V(M)$ on $X^+$. Its strict transform on $X$ has the same section ring and volume, proving the stated bound on $X$. The accepted movable-volume saturation theorem supplies the deformation-and-birational closure.

For an uniruled target, the established rational-image reduction makes it rationally connected when $\pi_1(X)$ is finite. When $\pi_1(X)$ is infinite, the independent bound $h^{1,1}(X)+h^{2,1}(X)\le22$ applies. This gives precisely the uniruled-target Hodge conclusion stated above; no additional movable-volume assertion for that entire infinite-fundamental-group class is required.

The condition is stronger than having base curves or isolated base points. Either kind of base locus can produce an exceptional divisor with two-dimensional image, violating (1). The result does not cover all bounded-degree rational maps or all bounded-irrationality classes. The exact remaining obstruction in the norm method is now narrower: the log-discrepancy lower bound survives universally, while effectiveness and source-divisor extraction require separate geometric control.

## Current follow-up

The [cubic exceptional-image contraction](cubic-rational-map-exceptional-contraction.md) allows a class with extracted divisors by changing the target. An actual normalized-source morphism $Z\to X$, effective norm boundary and saturated extraction produce a finite degree-three morphism from the original $X$ to a contracted normal rationally connected target. The fibre-cycle proof retains zero-coefficient branch divisors. Mixed exceptional/nonexceptional sheets and general existence of $Z\to X$ remain outside the result.

## Further geometric refinement

The [mixed cubic ruled-sheet theorem](mixed-cubic-ruled-sheet-contraction.md) handles an additional extraction pattern. With an actual $Z\to X$ and effective cubic norm boundary, pairwise disjoint smooth ruled source sheets over positive-genus curves admit a simultaneous crepant contraction. The two sheet rulings align, and fibre cycles on the contracted source remove every prime extracted over the original $X$. The criterion above then applies after changing the target. Birational ruledness alone, rational ruling bases and intersecting or nonnormal source sheets are not covered.

## Subsequent bounded-support route

The [negative-mass branch theorem](norm-negative-mass-branch-bound.md) treats an additional bounded-data setting: bounded target degree, bounded covering degree, bounded reduced exceptional-image support and bounded negative norm mass. Retaining the exceptional-image support captures branch components hidden by cancellation in the norm boundary, and tame-cover compactification followed by birational Hodge injection gives a Hodge bound without the source section-ring replacement discussed above. The divisorial base criterion remains valid as stated; this is a different sufficient condition.

In the free high-Chern generically lci rank-six projection branch, the [discrepancy budget](minimum-selector-exceptional-discrepancy-budget.md), [fixed-target Cox bound](fixed-target-cox-rigid-boundary-bound.md) and [uniform Mori chamber bound](uniform-mori-chamber-rigid-boundary-bound.md) establish that sufficient control for every normal canonical target, with the uniform argument explicitly using Choi–Li–Zhou v7. The target cases still open there are uniruled nonnormal or uniruled normal non-klt targets. The [unramified normal-closure reduction](minimum-selector-unramified-normal-closure.md) supplies a separate restriction on the possible conjugate error. None of these statements covers arbitrary bounded-degree rational maps without the additional hypotheses.
