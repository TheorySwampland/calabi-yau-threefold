# Sequential Weil pullback of a small fixed support

Date: 2026-10-23. Scope corrected: 2026-10-27. Status: application of a published cohomology-preserving Weil pullback, pending separate mathematical review. Sequential rounding and the vanishing for the surviving strict prime remain valid: the initial divisor is effective and big, so its finite program has an independent big-boundary proof. Only the additional bound $F^3\le9$ requires a prime Chern floor after [the Type III source correction](pseudoeffective-chern-flop-bound.md#the-prime-divisor-chern-floor). The exceptional cubic and Chern correction remains unbounded.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth birational model, and let $L$ be an integral nef representative of its minimum positive integral movable volume $V=L^3$. Suppose

$$
B=\sum_{i=1}^k b_iE_i>0,\qquad
b_i\in\mathbf Z_{>0},\qquad L^2B<V,
\tag{1}
$$

and suppose $B$ is big. Run a terminating $(K_X+\epsilon B)$ program with scaling for sufficiently small positive rational $\epsilon$, as justified below, with final integral nef big Weil divisor $D$ on the $\mathbf Q$-factorial Gorenstein canonical threefold $Y$. Its smooth crepant source is birational to $X$. This uses effectivity and bigness of $B$, so it does not require the Chern-based quantitative termination argument in [canonical-boundary-rationality.md](canonical-boundary-rationality.md). The latter's qualitative existence theorem has also been restored independently in [big-divisor boundary rationality](big-divisor-boundary-rationality.md).

There is a smooth projective crepant source

$$
g:Z\longrightarrow Y
\tag{2}
$$

and an integral effective divisor $A$ on $Z$ such that, with $P=g^*D$,

$$
\boxed{
Rg_*\mathcal O_Z(A)=\mathcal O_Y(D),\qquad
h^0(Z,A)=1,\qquad H^i(Z,A)=0\quad(i>0),\qquad
C:=P-A\ge0.
}
\tag{3}
$$

The divisor $C$ is exceptional. The source $Z$ is obtained from $X$ by smooth flops. No simple normal crossing or klt hypothesis on the fractional part of the total pullback is needed.

If $\sum b_i\le3$ and the program contracts two primes, write the reduced support on $Z$ as

$$
B_Z=F+E_1+E_2,
\tag{4}
$$

where $F$ is the surviving prime. Then one can take $A=F$, and

$$
\boxed{
H^1(F,\mathcal O_F)=H^2(F,\mathcal O_F)=0,
\quad \chi(F,\mathcal O_F)=1.
}
\tag{5}
$$

Here $F$ need not be normal. The same cohomology conclusion holds for any reduced support with exactly one surviving prime, regardless of the number of contracted primes, provided all exceptional positive-part coefficients are strictly below one as in the argument below. If in addition $c_2(Z)F\ge-6$, then $F^3\le9$. The recorded proof no longer supplies that extra floor for an arbitrary vertically nonnormal Type III branch.

## Finite big-boundary program

Since $X$ is smooth and $B\ge0$, the pair $(X,\epsilon B)$ is klt for sufficiently small positive rational $\epsilon$. Its boundary and log canonical divisor are big. [Birkar–Cascini–Hacon–McKernan, Theorem 1.2 and Corollary 1.4.2](https://arxiv.org/html/math/0610203v2), give a log terminal model and a terminating program with scaling. Every step is $B$-negative and is crepant for the underlying trivial canonical class. The canonical-small-flop lifting argument supplies a smooth crepant source after each small step; a divisorial step uses composition of the preceding source. Thus the final $Y$ has exactly the canonical and source properties used here, without a Chern-floor argument. The section-ring identities and the repair identity of [the canonical divisor-program note](canonical-boundary-rationality.md#the-repair-identity) apply to this actual finite program independently of its conditional quantitative termination bound.

## Sequential rounding preserves cohomology

The primary input is [Jiang–Liu, *A canonical Fano threefold has Fano index $\le66$*, arXiv:2508.16364v2, Definition 4.3 and Lemma 4.4](https://arxiv.org/html/2508.16364v2#S4.SS1). For a sequential terminalization, their Weil pullback rounds down after each extraction and preserves cohomology. The lemma assumes canonical varieties and a rational-Cartier Weil divisor; it does not assume Fano geometry. Remark 4.8 retains the resulting cubic and Chern correction rather than bounding it.

Choose a $\mathbf Q$-factorial sequential crepant terminalization

$$
Y=Y_0\xleftarrow{g_1}Y_1
\xleftarrow{g_2}\cdots
\xleftarrow{g_s}Y_s=Z.
\tag{6}
$$

A non-small step extracts one prime $T_i$ with $-T_i$ relatively nef. Small steps are permitted. Every discrepancy-zero prime over $Y$ appears on any crepant terminal source: otherwise it would still have discrepancy zero over a terminal variety. Consequently the exceptional prime set in (6) is exactly that of the known smooth crepant source. The two sources are projective $\mathbf Q$-factorial terminal minimal models over $Y$ and are connected by flops over $Y$. The smooth threefold flop preservation already used in [bounded-birational-cy-model.md](bounded-birational-cy-model.md) makes $Z$ smooth. It is therefore a smooth strict Calabi–Yau birational to $X$.

Set $A_0=D$ and recursively set

$$
A_i=\lfloor g_i^*A_{i-1}\rfloor.
\tag{7}
$$

For a divisorial step, write $g_i^*A_{i-1}=A_i+\theta_iT_i$, where $0\le\theta_i<1$. Thus $A_i$ is $g_i$-nef because $-T_i$ is. It is relatively big since $g_i$ is birational, and $K_{Y_i}$ is relatively trivial. Relative Kawamata–Viehweg for rational-Cartier integral Weil divisors gives

$$
R^jg_{i*}\mathcal O_{Y_i}(A_i)=0\quad(j>0).
\tag{8}
$$

Pushforward identifies $g_{i*}\mathcal O_{Y_i}(A_i)$ with $\mathcal O_{Y_{i-1}}(A_{i-1})$: a downstairs effective divisor pulls back effectively, and rounding down commutes with adding an integral principal divisor. At a small step no fractional exceptional coefficient occurs; the same relative argument applies. Composition proves the derived pushforward statement in (3), with $A=A_s$.

Because $D$ is effective, every $A_i$ is effective. Inductively,

$$
g^*D-A
=\sum_i\theta_i\,(g_{i+1}\circ\cdots\circ g_s)^*T_i
\ge0.
\tag{9}
$$

This is an exceptional rational divisor. A coefficient in the final sum can exceed one: sequential rounding is generally different from rounding the total pullback once.

The minimum-volume restriction gives $h^0(X,B)=1$. Normality and the actual divisor program identify this section space with $H^0(Y,D)$. Downstairs Kawamata–Viehweg gives $H^i(Y,\mathcal O_Y(D))=0$ for $i>0$, since $Y$ is klt, $K_Y\sim0$, and $D$ is nef and big. The rational-Cartier Weil version is [Fujino, *Introduction to the log minimal model program for log canonical pairs*, version 6.01, Corollary 2.49](https://www.math.kyoto-u.ac.jp/~fujino/MMP21-s.pdf#page=56). Equations (8) and (9) prove all of (3).

## Reduced support leaves just the surviving prime

Assume the support is as in (4). The positive-part identity from the divisor program is

$$
P=P_\sigma(B_Z)=F+a_1E_1+a_2E_2,
\qquad 0\le a_1,a_2<1.
\tag{10}
$$

The lower inequalities follow from effectivity of the rational pullback of $D$. For the strict upper inequalities, every prime actually contracted by the $B$-negative program has positive coefficient in $N_\sigma(B)$. This follows from the positive repair at its contracting step and the negative-part identity in [canonical-boundary-rationality.md](canonical-boundary-rationality.md#the-repair-identity). Smooth flops preserve these labelled coefficients. Since the coefficient of each prime in $B_Z$ is one, its coefficient in $P$ is strictly below one.

For each intermediate source in (6), put $P_i=(Y_i\to Y)^*D$. It is the pushforward of $P$, so each exceptional coefficient visible there is still in $[0,1)$. Induction in (7) gives

$$
0\le A_i\le P_i.
\tag{11}
$$

Indeed pullback preserves an effective difference between rational-Cartier divisors, and taking the floor preserves the coefficientwise inequality with an integral divisor on the left. At the final smooth source, the integral effective $A$ has coefficient one on $F$ and coefficient at most $a_i<1$ on each $E_i$. It has no other support. Therefore

$$
\boxed{A=F.}
\tag{12}
$$

This proof does not require an extraction order compatible with the original divisor program. It also proves the stated extension to any reduced support with one surviving prime.

Apply Serre duality on $Z$ to (3). The line bundle $\mathcal O_Z(-F)$ has cohomology dimensions $(0,0,0,1)$. The sequence

$$
0\longrightarrow\mathcal O_Z(-F)
\longrightarrow\mathcal O_Z
\longrightarrow\mathcal O_F\longrightarrow0
\tag{13}
$$

then gives $h^0(\mathcal O_F)=1$ and $H^1(\mathcal O_F)=H^2(\mathcal O_F)=0$. For the last equality, the map $H^3(Z,-F)\to H^3(Z,\mathcal O_Z)$ is dual to the isomorphism $H^0(Z,\mathcal O_Z)\to H^0(Z,F)$ defined by the unique section.

Riemann–Roch and (3) give

$$
1=\frac{F^3}{6}+\frac{c_2(Z)F}{12}.
\tag{14}
$$

If $c_2(Z)F\ge-6$ is independently known, equation (14) gives $F^3\le9$. The [corrected prime Chern-floor note](pseudoeffective-chern-flop-bound.md#the-prime-divisor-chern-floor) supplies sufficient endpoint conditions for that inequality, but does not prove it for every prime. The cohomology in (5) was already proved before this extra numerical input. Even when available, the cube bound concerns the strict prime rather than the nef positive part.

## Exact exceptional correction

For the general sequential pullback, write $A=P-C$ as in (3). Since $C$ is exceptional, the projection formula gives $P^2C=0$. Smooth Calabi–Yau Riemann–Roch becomes

$$
\boxed{
1=\frac{P^3}{6}+\frac{c_2(Z)P}{12}
+\frac{PC^2}{2}-\frac{C^3}{6}-\frac{c_2(Z)C}{12}.
}
\tag{15}
$$

Moreover $PC^2\le0$. For an ample rational class downstairs, its general surface section cuts the exceptional divisors in an exceptional curve configuration with negative definite intersection form; the assertion for the nef $D$ follows by approximation. Components contracted to points contribute zero to this mixed pairing.

In the reduced three-prime branch, $C=a_1E_1+a_2E_2$ with the coefficients in (10), so (15) exposes a correction supported on exactly two primes without a rounding-vanishing assumption. The common Cartier multiplier remains $q\le34992$, as in [small-support-divisor-rounding.md](small-support-divisor-rounding.md#denominator-controlled-by-support). Since $qP$ is integral nef and big,

$$
V\le q^3P^3.
\tag{16}
$$

The sign $PC^2\le0$ means its contribution in (15) can offset a large $P^3$. The cubic $C^3$ and Chern pairing $c_2(Z)C$ also retain intersection and singular-fibre data. Neither bounded support, bounded denominator, nor (5) bounds these terms uniformly. Thus the former klt-rounding obstacle is removed by using the correct integral transform; the remaining problem is the explicit exceptional correction in (15).

## Scope

This is a general crepant pullback argument and contains no isolated Calabi–Yau example calculation. It applies to the lifted determinant branch under the hypotheses of [chern-poor-determinant-restriction.md](chern-poor-determinant-restriction.md); that application still assumes a very ample minimum selector. It does not address a nonlifting determinant or the sectionless cotangent-line alternative. No vanishing is asserted for $\lceil g^*D\rceil$ on an arbitrary smooth crepant source, and no normality or rationality of the surviving prime is inferred from its arithmetic cohomology.
