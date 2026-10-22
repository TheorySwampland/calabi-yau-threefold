# Accepted minimal models and the movable boundary

Date: 2026-10-22. Status: new deduction from the accepted input, pending independent review. The three supplied papers are used under the authority specified in [input/README.md](../input/README.md), without independently auditing their proofs. No universal Hodge bound or transition reachability theorem is established here.

Continuation update: [Chern-controlled flop descent](small-wall-nef-trace-production.md) now extends the smooth rational cone equality below to every rational point of the closed movable cone. The finite-nef-certificate gap described in the original argument is therefore closed on smooth threefolds. [Maximal nonbig support](nonbig-support-terminal-reduction.md) also gives an optimal canonical endpoint for the ordinary-boundary reduction.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold in the input class. A rational Cartier divisor $D$ is a **nef trace** if there is a projective birational morphism $p:U\to X$ and a nef rational Cartier divisor $P$ on $U$ with $p_*P=D$. The higher model may be replaced by a smooth projective resolution, pulling back $P$.

**Nef-trace theorem.** Every nef trace has a finite sequence of smooth projective Calabi–Yau flops

$$
X\dashrightarrow X'
$$

on whose endpoint its strict transform $D'$ is semiample. Initial effectivity of $D$ is unnecessary. In particular, its rational section ring is finitely generated, and a positive multiple of $D$ has a nonempty complete system without a fixed prime component.

Consequently, if $D$ is numerically nonzero and not big, $X'$ admits a fibration over a curve or surface. Thus $X$ belongs to the birationally bounded fibered saturation of [deformation-saturated-backward-bound.md](deformation-saturated-backward-bound.md).

This strengthens the direct nef-divisor consequence of [accepted-semiampleness-branch-closure.md](accepted-semiampleness-branch-closure.md): a nef certificate may live on any projective higher model, even when its trace on $X$ is not nef. The relevant nonbigness is that of the **trace $D$**, not merely of the upper divisor $P$.

## Accepted input and quantifier

All three versions are the copies from `openai/math` commit `1581d4cbdd69a0faf34b2089614fe2a814316a6a` recorded in the input manifest.

| Input | Conclusion used | Quantifier retained |
| --- | --- | --- |
| *Minimal models and Mori fibre spaces for generalized log canonical Q-pairs*, 2026-09-24, Theorem 1.1 and Section 3.3; equivalently the precise specialized statement in [numerical semiampleness, preliminaries](../input/openai/numerical-semiampleness/sections/preliminaries.tex), `input:models` | A pseudo-effective projective generalized klt rational pair with a rational nef b-divisor has a terminating choice of MMP with a nef endpoint | The nef b-divisor is fixed; the conclusion is existence of a terminating choice, without a bound on its length or a claim about arbitrary flop sequences |
| *Numerical Semiampleness of Nef Adjoint Divisors*, 2026-10-03, [Corollary 1.2](../input/openai/numerical-semiampleness/sections/introduction.tex), `cor:cy` | Every nef rational Cartier divisor on a projective klt numerically Calabi–Yau pair is numerically semiample | The divisor to which this corollary is applied is nef on the actual endpoint |
| *Log abundance in characteristic zero*, 2026-09-24, [Theorem 1.1](../input/openai/log-abundance/sections/introduction.tex), `thm:main` | A nef rational lc adjoint is semiample | This supplies ordinary boundary semiampleness; it does not alone assert abundance for nonzero generalized nef data |

On a smooth projective variety with $H^1(\mathcal O)=0$, a numerically trivial rational line-bundle class is rational-linearly trivial. Indeed, the numerically trivial subgroup of the Picard group modulo $\operatorname{Pic}^0$ is finite, and $\operatorname{Pic}^0=0$. Hence numerical semiampleness on any smooth Calabi–Yau flop model upgrades to actual semiampleness after clearing a further denominator. Simple connectedness is not needed.

## Proof of the nef-trace theorem

### Generalized klt preparation

Use the fixed nef b-divisor determined by $P$. On a common smooth model carrying it, with the support below resolved, write

$$
K_U+B_U+tP=p^*(K_X+tD).
$$

Thus

$$
B_U=-K_{U/X}+t(p^*D-P).
$$

The difference $p^*D-P$ is exceptional; in fact it is effective by the negativity lemma, since $P-p^*D$ is nef over $X$. At $t=0$ all log discrepancies are positive because $X$ is smooth. The support on this fixed log resolution is finite, so a sufficiently small rational $t>0$ keeps every coefficient of $B_U$ strictly below one. The generalized pair $(X,0+t\mathbf P)$ is therefore generalized klt.

### Movability of every trace

Every trace of this fixed nef b-divisor on a projective $\mathbf Q$-factorial model belongs to its closed movable divisor cone. To see this, dominate the model by a smooth projective variety on which the b-divisor is nef, and choose an ample divisor $A$ there. For every positive rational $\epsilon$, the divisor $P+\epsilon A$ is ample; a divisible multiple is basepoint-free. Its pushforward system has no fixed prime on the lower model, because a birational morphism is an isomorphism at the generic point of each lower prime. Taking $\epsilon\to0$ proves closed movability of the trace. It also proves pseudo-effectivity.

The accepted generalized-MMP theorem now supplies a terminating program for

$$
K_X+tD=tD.
$$

At every intermediate model the generalized nef data are still the same b-divisor, so their trace is again in the closed movable cone. There can be no divisorial negative contraction. If a prime $E$ were contracted, curves in its extremal ray would sweep $E$. Every movable effective divisor has nonnegative degree on a general such curve: choose a member that does not contain $E$. The inequality persists under limits, contradicting the negative degree of the trace on the contracted ray.

The pseudo-effective alternative precludes a Mori fiber endpoint. Equivalently, a negative fiber-type ray would also be swept by curves through points outside the support of an effective approximation and is incompatible with pseudo-effectivity. The program therefore consists entirely of small transformations.

### Smooth flop endpoint

Since $K_X\sim0$, each small step is a flop of the underlying boundary-free threefold. Compatible canonical divisors remain zero, and the maps are crepant. Terminal threefold flops preserve analytic singularity type by Kollár, *Flops*, Theorem 2.4; the exact application and source are recorded in [canonical-small-flop-lifting.md](canonical-small-flop-lifting.md#the-movable-trace). Thus every model is smooth, and the endpoint $X'$ is another strict projective Calabi–Yau threefold. The generalized MMP supplies a nef trace $D'$ there.

Apply accepted numerical semiampleness to the ordinary klt pair $(X',0)$ and the nef divisor $D'$. Since $H^1(X',\mathcal O_{X'})=0$, the preceding Picard argument makes $D'$ itself semiample. Flops identify prime divisors and their function fields, so for every sufficiently divisible $m$,

$$
H^0(X,mD)=H^0(X',mD').
$$

In particular, the section ring of $D$ is finitely generated, and a basepoint-free multiple of $D'$ transforms to a complete system on $X$ without a fixed prime. Bigness and nonbigness are also preserved by this equality of sections.

If $D$ is numerically nonzero and not big, its nef transform is numerically nonzero and satisfies $(D')^3=0$. Its semiample morphism has image dimension one or two; Stein factorization gives the required fibration. This proves the theorem.

## Exact rational cone equality

The theorem identifies three sets of rational numerical divisor classes on $X$:

$$
\boxed{
\begin{aligned}
&\{[p_*P]:p:U\to X\text{ projective birational},\ P\text{ rational nef}\}\\
={}&\bigcup_{X\dashrightarrow X'\text{ a finite smooth flop sequence}}
\operatorname{Nef}(X')_{\mathbf Q}\\
={}&\{[D]:\text{some positive Cartier multiple of }D
\text{ has a nonempty complete system with no fixed prime}\}.
\end{aligned}}
\tag{1}
$$

The nef cones in the middle line are transported to $N^1(X)_{\mathbf Q}$ by strict transform. The first-to-second and second-to-third inclusions follow from the theorem. Conversely, a nef divisor on a flop model pulls back to a nef divisor on a common resolution, whose trace is its strict transform on $X$. For the third-to-first inclusion, resolve the base ideal of a complete movable system: its moving part upstairs is basepoint-free, and its fixed exceptional part pushes forward to zero. Dividing by the chosen multiple gives the required rational nef trace.

For numerical classes, the $H^1(\mathcal O_X)=0$ observation makes the choice of rational line-bundle representative harmless after taking a multiple. These are rational cones, not asserted to be closed. The first set is closed under addition by pulling two nef certificates to one common resolution and adding them.

The generalized-MMP argument above alone does not identify (1) with all rational points of the closed movable cone. The subsequent [smooth threefold Chern argument](small-wall-nef-trace-production.md) supplies the missing step: the integral Chern pairing decreases at every strictly negative flop and is nonnegative on the closed movable cone. Thus (1) now equals all rational closed movable classes on the smooth target. This does not assert the same saturation on arbitrary singular canonical models.

## Residual geometric criterion

The following statements are equivalent for $X$:

* Some smooth projective Calabi–Yau model birational to $X$ admits a fibration over a curve or surface.
* A rational nonzero nonbig class in (1) exists.
* A projective higher model has a rational nef divisor whose trace on $X$ is numerically nonzero and not big.

The forward implication takes the pullback of an ample divisor on the base and then a common resolution. The reverse implication is the nef-trace theorem. Hence, outside the birational fibered class, every nonzero rational nef trace is big.

The trace condition excludes an otherwise misleading shortcut. Resolving an arbitrary rational pencil may produce a basepoint-free nonbig divisor upstairs, while its trace downstairs is big: the trace recovers the divisor class of the pencil, whose **complete** section ring can have three-dimensional growth. Such a pencil is not a certificate of a fibration on a smooth Calabi–Yau flop model. In particular, changing to an arbitrary resolution is not free in the fibered boundedness theorem.

The same criterion may be used at any smooth deformation or flop vertex. Combining it with [deformation-saturated-backward-bound.md](deformation-saturated-backward-bound.md) bounds the Hodge numbers of all allowed small-transition ancestors of any such vertex, uniformly over this endpoint collection. Its previously proved depth bound remains unchanged; no new transition or smoothing existence is being assumed.

## Ordinary nonbig boundary

There is a second useful reduction that uses ordinary log abundance rather than the nef-trace hypothesis. Let $E=\sum_{i=1}^p a_iE_i$ be a nonzero effective rational divisor on $X$, with all $a_i>0$, and assume $E$ is not big. A sufficiently small multiple is a klt boundary. Run a terminating $(K_X+\epsilon E)$-MMP.

Each step is either a crepant divisorial contraction or a boundary-directed flop of the underlying canonical Calabi–Yau models. A negative divisorial contraction removes exactly one component of the surviving boundary: its contracted curves sweep the exceptional prime and must lie in the support of that boundary. Compatible smooth projective crepant resolutions persist, by composition at a divisorial step and [canonical-small-flop-lifting.md](canonical-small-flop-lifting.md) at a small step. The terminal boundary $E_Y$ is nef and semiample by accepted log abundance. Its section ring is that of $E$ up to the chosen rational scaling, so it is not big.

If $E_Y\ne0$, its semiample image has dimension one or two; pulling the morphism back to the available smooth crepant resolution gives a fibered smooth Calabi–Yau model. Otherwise every original boundary component was contracted. There are exactly $p$ divisorial steps, and

$$
\rho(Y)=\rho(X)-p\ge1.
\tag{2}
$$

Thus, in a birational class without a fibered smooth Calabi–Yau model, every effective nonbig rational divisor has Iitaka dimension zero and all its components are simultaneously removable by a finite crepant program. Its components are numerically independent and their number is at most $\rho(X)-1$; numerical independence follows by recording the one-dimensional kernel at each divisorial step and transporting through flops. This removes the nef-null-support assumption of [null-support-mmp-dichotomy.md](null-support-mmp-dichotomy.md) for the contraction-versus-fibration conclusion. It does not preserve the extra Hessian or Chern data of that note, and it supplies no uniform bound on $\rho(X)$.

## Transition reachability still missing

Applied to $(X,0)$, the canonical MMP stops immediately because $K_X\sim0$. Adding an effective boundary or a nef trace remains in the pseudo-effective branch. The accepted MMP and abundance results supply neither a smoothing of a crepant contraction nor a bound on the geometry of all possible minimal endpoints. The finite choice of program for each pair has the quantifier

$$
\forall(X,B,\mathbf M)\ \exists\text{ a finite program},
$$

not an absolute bound for its length, endpoint polarization, Picard number or third Betti number.

The bridge here is (1) and its nonbig-trace fibration criterion, now strengthened by smooth closed-movable saturation. A universal proof still needs to produce a nonzero rational nonbig movable class when needed, select an integral movable class of nonpositive original cube and uniformly bounded Chern degree as in the follow-up, or establish actual transition reachability into a bounded endpoint collection. These global selection and boundedness quantifiers remain unresolved.
