# A conditional Chern bound for pseudoeffective directed flops

Date: 2026-10-22. Scope corrected: 2026-10-27. Status: conditional deduction, pending independent review. This extends [small-wall-nef-trace-production.md](small-wall-nef-trace-production.md) from closed movable divisors to rational pseudoeffective divisors satisfying the prime Chern-floor condition below. It bounds the strictly negative smooth flop steps; it does not assert nef termination after divisorial contraction to a singular model.

The scope correction is necessary because [Brown–Wemyss, Proposition 9.14 and Remark 9.17](https://arxiv.org/html/2610.31073v1#S9.SS4) give a smooth crepant divisor-to-curve contraction with singular centre. The previous exhaustive use of the smooth-centre conic classification is therefore unavailable. The example is local and does not disprove the compact threefold inequality $c_2E\ge-6$; that inequality is not established in the remaining vertical nonnormal case by this note.

The extension in [canonical-boundary-rationality.md](canonical-boundary-rationality.md) uses the same floor for every prime involved in an exceptional repair. Its transport argument remains meaningful under that hypothesis, but this note no longer supplies the unrestricted floor needed to declare the arbitrary-pseudoeffective case closed.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold and $D$ a rational pseudoeffective divisor. Write its divisorial Zariski decomposition as

$$
D=P_\sigma(D)+\sum_{j=1}^{r}a_jE_j,
\qquad a_j>0,
\qquad s_\sigma(D)=\sum_{j=1}^{r}a_j,
\tag{1}
$$

where $P_\sigma(D)$ is real closed movable and the negative part has finite prime support. Choose a positive integer $q$ such that $qD$ is Cartier. Consider a sequence of strictly $D$-negative primitive projective flops between smooth models $X_i$, directed throughout by the strict transform of $D$. Assume that every strict transform $E_{j,i}$ of a prime in this fixed negative support satisfies

$$
c_2(X_i)E_{j,i}\ge-6.
\tag{F}
$$

Then the number of strictly negative steps has the bound

$$
\boxed{
\left\lfloor
\frac{q\,c_2(X)D+6q\,s_\sigma(D)}{2}
\right\rfloor.}
\tag{2}
$$

The coefficients $a_j$ need not be rational. No effective representative or nef trace of $D$ is assumed. Arbitrary $D$-trivial smooth flops may be inserted, provided (F) holds on all models reached, without changing the bound on the number of strictly negative steps. The number of trivial steps is not bounded. If $N_\sigma(D)=0$, condition (F) is empty and the closed-movable theorem is unchanged.

The proof gives the uniform lower floor, on every smooth flop model $X_i$,

$$
\boxed{c_2(X_i)D_i\ge-6s_\sigma(D),}
\tag{3}
$$

where $D_i$ is the strict transform. The historical argument used the stronger universal assertion

$$
\boxed{c_2(V)E\ge-6
\quad\text{for every prime divisor }E
\text{ on every smooth projective Calabi–Yau threefold }V.}
\tag{4}
$$

Assertion (4) is an unproved hypothesis outside the endpoint cases below, not a theorem established here. Condition (F), which only concerns the primes and models actually used, suffices for (2)–(3).

For a nonnef rational pseudoeffective $D$, big perturbation always supplies an actual negative extremal contraction. It may be divisorial; if it is, its exceptional prime is a component of $N_\sigma(D)$. Under (F), a process that continues with strictly negative smooth flops whenever those are chosen reaches, within (2), either a nef class or a negative divisorial direction supported on the fixed negative part. This is the precise additional endpoint alternative absent from the closed-movable theorem.

## The prime-divisor Chern floor

For a prime divisor $E$, choose a small rational $\delta>0$ so that $(V,\delta E)$ is klt, and run the accepted terminating ordinary MMP. Since $K_V\sim0$ and $E$ is effective, the adjoint is pseudoeffective. A negative divisorial contraction can remove only $E$: a curve sweeping any different exceptional prime has nonnegative intersection with the effective divisor $E$. Thus, before $E$ contracts, all steps are $E$-negative flops between smooth Calabi–Yau threefolds.

The smooth flop formula decreases the Chern pairing in this direction. Consequently the initial $c_2(V)E$ is at least its value immediately before a divisorial contraction, or at the nef endpoint if there is no such contraction. At a nef endpoint the value is nonnegative by Miyaoka's nef Chern inequality.

For a divisorial endpoint on a smooth source, the following explicitly specified cases give the indicated bounds. They are not asserted to exhaust all type-III endpoints.

| Contraction | Formula and hypothesis | Lower bound |
| --- | --- | ---: |
| Type II, exceptional divisor mapped to a point | $\chi(\mathcal O_E)=1$, $d=E^3\le9$, hence $c_2E=12-2d$ | $-6$ |
| Type III with normal exceptional divisor | Its crepant surface resolution is ruled of genus $g$ with $\delta\ge0$ blowups, so $E^3=8(1-g)-\delta$ and $c_2E=4(g-1)+2\delta$ | $-4$ |
| Type III with the semismooth nonnormal conic model of [the geometric setup](nonnormal-type-iii-budget.md#geometric-setup) | $c_2E=6g'-4g-2$, with its smooth ruled normalization, conductor section and connected double cover of smooth curves of genera $g',g$ | $-2$ |

The type-II identity and its validity for singular and nonnormal exceptional surfaces are recorded in [Wilson, *Boundedness questions for Calabi–Yau threefolds*, version 8, Section 2, equations (2)–(3)](https://arxiv.org/html/1706.01268v8#S2). The normal conic-bundle identity and crepant-resolution setting are recorded in [smooth-cubic-type-iii-finiteness.md](smooth-cubic-type-iii-finiteness.md#geometric-input). The last row is the calculation in [Uehara, Proposition 2.4](https://arxiv.org/pdf/math/0312498#page=11), retained only under the full geometric description in [nonnormal-type-iii-budget.md](nonnormal-type-iii-budget.md#geometric-setup). Generic transverse type alone does not supply that description.

For clarity, the nonnormal lower bound holds for every base genus. If $g=0$, then $g'\ge0$ gives $c_2E\ge-2$. If $g\ge1$, Hurwitz gives $g'\ge2g-1$, hence

$$
c_2E\ge8g-8\ge0.
$$

Taking the weakest bound proves $c_2(V)E\ge-6$ for every prime whose terminating directed program reaches a nef endpoint or one of these three specified divisorial endpoints. Positive-genus conic cases are included. A vertically nonnormal type-III endpoint outside the displayed model is the missing case; neither its exclusion nor the required numerical floor is proved here. Requiring such an endpoint description for each $E_{j,i}$ is a sufficient geometric hypothesis for (F).

## Fixed negative part under a small map

For a small birational map $\phi:V\dashrightarrow V'$ between smooth projective varieties, strict transform identifies prime divisors and effective complete section spaces. For a rational pseudoeffective $L$, this implies

$$
\sigma_{E'}(L')=\sigma_E(L),
\qquad
N_\sigma(L')=\phi_*N_\sigma(L),
\qquad
P_\sigma(L')=\phi_*P_\sigma(L).
\tag{5}
$$

Here primes on $V$ and $V'$ correspond, and the assertion concerns strict transform, not pullback from a singular contraction target.

One can verify (5) directly from the asymptotic definition. For big rational divisors, the asymptotic order along a prime is computed from orders in complete section spaces, so it is preserved by the small map. For the boundary, choose an ample rational divisor $A$ on $V$. Its strict transform $A'$ is big on $V'$, though it need not be ample. The definition of $\sigma$ may use any big perturbation direction: if $B$ is big and $H$ is ample, choose $M$ with $MH-B$ ample; homogeneity and subadditivity give

$$
\sigma_E(L+\epsilon MH)
\le\sigma_E(L+\epsilon B)
\le\sigma_E(L)+\epsilon\sigma_E(B).
\tag{6}
$$

Letting $\epsilon\downarrow0$ identifies the middle limit with $\sigma_E(L)$. Apply this with $B=A'$ after using equality of the section spaces of $L+\epsilon A$ and $L'+\epsilon A'$ for positive rational $\epsilon$. This proves (5), including the possibly irrational coefficients in (1).

The standard finite-support, numerical-invariance and positive-part properties used here are stated in [Lehmann, *Comparing numerical dimensions*, version 5, Definition 3.1 and Proposition 3.3](https://arxiv.org/pdf/1103.0440#page=9), and are already adopted in [closed-divisor-null-face.md](closed-divisor-null-face.md#divisorial-zariski-decomposition).

## Uniform floor and integral descent

On any smooth flop model, (5) gives

$$
D_i=P_i+\sum_ja_jE_{j,i},
\qquad P_i\in\overline{\operatorname{Mov}}^1(X_i),
\tag{7}
$$

with precisely the original coefficients $a_j$. The nonnegative Chern pairing on the real closed movable cone, proved in [small-wall-nef-trace-production.md](small-wall-nef-trace-production.md#nonnegative-chern-pairing-on-the-closed-movable-cone), and the assumed support floor (F) yield

$$
c_2(X_i)D_i
=c_2(X_i)P_i+\sum_ja_jc_2(X_i)E_{j,i}
\ge-6\sum_ja_j.
$$

This proves (3), with one fixed real lower bound for every model in the sequence.

For a primitive smooth flop in the positive primitive integral ray class $\eta_i$, the [smooth flop formula](small-wall-nef-trace-production.md#smooth-flop-formula) gives

$$
c_2(X_{i+1})(qD_{i+1})-c_2(X_i)(qD_i)
=2(qD_i\eta_i)\sum_{d>0}n_{i,d}d,
\tag{8}
$$

where the $n_{i,d}$ are nonnegative integers and at least one is nonzero. Since $qD_i$ remains Cartier on every smooth model, a strictly negative step has $qD_i\eta_i\le-1$; it lowers the integral Chern pairing by at least two. A trivial step changes it by zero.

After $m$ strictly negative steps, (3) and (8) give

$$
-6q\,s_\sigma(D)
\le c_2(X_m)(qD_m)
\le q\,c_2(X)D-2m,
$$

which is exactly (2). No rationality or explicit calculation of the $a_j$ is needed to obtain finiteness. The bound need not be effectively computable without further information about those coefficients.

## What a nonnef endpoint supplies

If the current rational pseudoeffective transform $D_i$ is not nef, choose a curve $C$ with $D_iC<0$ and a small positive rational $\epsilon$ such that

$$
B=D_i+\epsilon H,
\qquad BC<0,
$$

for an ample rational $H$. The class $B$ is big. A small klt effective representative of its class has a minimal-model program whose first step contracts an extremal ray with $BR<0$, hence $D_iR<0$. Pseudoeffectivity rules out the fiber-type alternative.

If this contraction is small, it supplies another strictly $D_i$-negative smooth flop, counted by (2). If it is divisorial with exceptional prime $F$, take a general curve in the negative ray sweeping $F$. Closed movability gives $P_iR\ge0$, and each $E_{j,i}\ne F$ has nonnegative intersection with that general curve. Negativity of $D_iR$ therefore forces

$$
F=E_{j,i}\quad\text{for some }j.
\tag{9}
$$

The only obstruction to continuing by smooth negative flops is thus a genuine divisorial direction in the fixed negative support. When $N_\sigma(D)=0$, this is impossible and the earlier rational closed-movable nef-termination theorem is recovered.

The follow-up [negative-chern-prime-short-path.md](negative-chern-prime-short-path.md) makes the negative-prime case explicit under its floor and endpoint-classification hypotheses. Its four-tuple list and exceptional nonnormal cube-one path are not exhaustive for an unclassified vertical nonnormal endpoint. The same note's calculation for an entire fixed divisor supported on one specified primitive type-II prime of degree seven or eight is independent of this type-III omission; it does not exclude multiple supports or the remaining type-III and plane cases.

## Scope of the fixed-divisor transport argument

The bound concerns strict transforms of **one fixed divisor** on smooth models. It does not automatically bound the pullbacks of changing divisors in a canonical small-flop program downstairs.

Indeed, let $h:Z\to Y$ and $h^+:Z^+\to Y^+$ be smooth crepant resolutions lifting a canonical flop $Y\dashrightarrow Y^+$. For a rational divisor $D_Y$ and its strict transform $D_{Y^+}$, the two classes

$$
\widetilde{h^*D_Y}
\quad\text{and}\quad
(h^+)^*D_{Y^+}
$$

need not coincide. Their difference can be supported on the old crepant exceptional primes. Consequently their negative-part coefficients need not agree, and a fixed Cartier denominator for the first class need not clear the second class. In addition, the existing lifting construction directs its smooth flops by the trace of an ample divisor from the prescribed target; it does not prove that those flops are negative or trivial for the pullback of an arbitrary downstairs negative divisor.

The precise existing [Chern transport theorem](canonical-small-flop-lifting.md#chern-null-divisor-transport) assumes that the divisor is trivial on the lower flop, which supplies descent from the common contraction target. A strictly negative lower divisor does not satisfy that hypothesis. The argument in [canonical-boundary-rationality.md](canonical-boundary-rationality.md#repair-decreases-the-corrected-chern-quantity) accounts for the effective repair separately and directs the smooth lift by the repaired divisor. Its numerical monotonicity additionally needs the prime floor for every repair component; this note supplies that floor only in the stated endpoint scope. The two changing pullbacks are not identified.
