# Smooth crossing of a small crepant adjoint wall

Date: 2026-10-28. Starting state: `609cf17`. Status: an actual projective wall contraction and a finite smooth relative flop operation, with the global endpoint gate stated explicitly; pending separate mathematical review. This note does not assert that every first wall is small or that crossing the first wall reaches the integral endpoint.

## Result

Retain the attained adjoint-minimum setting and the actual pencil from [adjoint-pencil-production.md](adjoint-pencil-production.md):

$$
T\text{ smooth projective and birational to a strict Calabi–Yau threefold},
\qquad K=K_T^\Omega\ge0,
$$

$$
L=A+K,\qquad L,A\text{ integral nef and big},\qquad
a=A^3>1225,\quad d=A^2S\le35,\quad AS^2=0.
$$

Put

$$
M=A-S,\qquad N=K_T+M=L-S.
$$

The inherited subtraction theorem proves that both are big and

$$
\operatorname{vol}(N)<L^3.
\tag{1}
$$

Suppose $0<\tau\le1$ is rational, $P=A-\tau S$ is nef and big, and every $P$-null integral curve is $K_T$-trivial.

**Wall theorem.** There is an actual projective birational contraction $f:T\to Z$ whose contracted curves are exactly the $P$-null curves. It is numerically crepant. If this contraction is small, then a finite sequence of projective flops over $Z$ produces a **smooth** projective $T^+$ such that the strict transforms

$$
M^+\quad\text{and}\quad N^+=K_{T^+}+M^+
$$

are integral Cartier and nef over $Z$. Their complete section rings, and hence their global volumes, equal those on $T$.

This is a relative wall repair. It supplies no automatic global nefness of $M^+$ or $N^+$.

**Endpoint corollary.** Suppose the integral candidate $M$ can continue through projective small $K$-trivial $M$-negative contractions whenever its transform is not globally nef. Then this process is finite and reaches a smooth model $T_r$ with $M_r$ globally nef and big. If in addition

$$
M_rC=0\quad\Longrightarrow\quad K_{T_r}C\ge0,
\tag{2}
$$

the inherited smooth adjoint-reduction lemma produces a smooth projective $T_*$ and integral nef-big divisors

$$
L_*=K_{T_*}+M_*,\qquad L_*-K_{T_*}=M_*,
$$

with

$$
\boxed{L_*^3=\operatorname{vol}_T(L-S)<L^3.}
\tag{3}
$$

Thus these hypotheses give an actual admissible competitor and contradict attainment of the minimum. At a true minimum, the missing step cannot be an infinite sequence of smooth flops directed by this same big integral candidate. A divisorial or noncrepant wall, failure of global nefness after local repair, or a canonical-negative null curve at the endpoint must still intervene.

## Producing the projective wall contraction

Choose $q>0$ with $Q=qP$ integral Cartier. The cone theorem on the smooth threefold expresses the canonical-negative part of the curve cone using rational curves $C$ with

$$
0<-K_TC\le6.
$$

Every such curve has $QC>0$ by the assumed null-curve condition, so integrality gives $QC\ge1$. Therefore $K_T+7Q$ is nef: it is positive on those negative rays and nonnegative on the canonical-nonnegative part of the cone. The divisor

$$
D=K_T+8Q=(K_T+7Q)+Q
\tag{4}
$$

is nef and big, because $K_T\ge0$ and $Q$ is big. Moreover,

$$
DC=0\quad\Longleftrightarrow\quad QC=0
\tag{5}
$$

for integral curves: the forward implication follows from the two nef summands in (4), while the reverse implication uses $K_TC=0$ on $Q$-null curves.

The base-point-free theorem applies to $D$ because $D-K_T=8Q$ is nef and big. Its connected semiample contraction is the required $f:T\to Z$. It is birational since $D$ is big, and (5) proves both the curve description and $K_T\equiv_f0$.

This argument supplies the needed projective contraction through an adjoint multiple. It does not silently infer global semiampleness of $P$ from the condition on its null curves, nor a uniform inequality of the form $cP-K_T$ nef.

For a contracted curve, the numerical relation at the wall is

$$
AC=\tau SC,\qquad
MC=(\tau-1)SC,\qquad NC=MC,
\tag{6}
$$

and $SC\ge0$ because $A$ is nef. The curves with $SC>0$ are the active curves when $\tau<1$. Curves with $AC=SC=0$ are not made negative by the subtraction.

If $\tau=1$, the integral $M=P$ is already globally nef and every null curve is canonical-trivial. The existing smooth adjoint-reduction lemma immediately gives (3), so the crepant-wall branch at an attained minimum has $\tau<1$.

## The finite smooth flop operation

Assume now that $f$ is small. Since $M$ is big, choose once and for all an effective rational divisor $G\sim_{\mathbf Q}M$. For sufficiently small rational $\epsilon>0$, the pair $(T,\epsilon G)$ is klt. Run its relative program over $Z$. On every relative curve,

$$
(K_T+\epsilon G)C=\epsilon MC,
$$

because $K_T\equiv_f0$. Thus this program is directed by $M$.

Every relative contraction is small: a prime divisor contracted at a step would also be contracted by the composite map to $Z$, whereas the original $f$ is small and all earlier steps are small modifications. A fiber-type outcome is impossible for a model birational over $Z$. Each negative contraction is therefore $K$-trivial and small.

These are genuine crepant contractions, not merely numerical labels. For a birational contraction, relative bigness is automatic at the generic fiber. Relative base-point-freeness applied to its numerically trivial canonical divisor makes a multiple of that divisor descend. Smallness then identifies it with the pullback of the target canonical divisor; the target is terminal because the source is terminal and the contraction is small.

[Kollár, *Flops*, Theorem 2.4](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf#page=3) supplies the flop and states that the two sides have the same analytic singularities. Starting from smooth $T$, every resulting model is consequently smooth. The projective relative program keeps each model projective over the projective $Z$.

All steps are directed by the strict transform of the fixed effective rational divisor $G$. [Kollár, Theorem 3.5](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf#page=6) proves termination of such a sequence. The final $M^+$ is nef over $Z$. Crepancy gives $K_{T^+}\equiv_Z0$, so $N^+$ is nef over $Z$ as well. This proves the wall theorem.

## Integrality, volume, and the global endpoint

A flop is an isomorphism in codimension one. Strict transforms therefore preserve integral Weil divisors, and smoothness makes them Cartier. In particular both $M_i$ and $N_i=K_{T_i}+M_i$ remain integral Cartier at every step.

The prime-divisor tests on the normal models identify all sections of every positive multiple of these divisors. Consequently

$$
R(T,M)=R(T_i,M_i),\qquad
R(T,N)=R(T_i,N_i).
\tag{7}
$$

This is preservation of section volumes. The raw cubic intersection of a divisor that is not nef need not be preserved by a flop, and is not used as the objective during the program.

The same fixed-divisor termination theorem applies if later small crepant contractions continue the global $M$-directed program. Under the continuation hypothesis in the endpoint corollary, termination can occur only when $M_r$ is globally nef. Bigness follows from (7). If $N_r$ is already nef, it immediately supplies (3). Otherwise condition (2) is exactly the hypothesis of [the smooth adjoint-reduction lemma](adjoint-pencil-production.md#smooth-adjoint-reduction-of-a-nef-candidate). Its finite smooth point blowdowns keep the adjoint section ring unchanged and produce the admissible pair in (3).

Thus the endpoint proof retains both nef conditions and the integral divisor lattice. Merely obtaining relative nefness after the first wall is not substituted for either condition.

## The remaining smallness and continuation gate

The numerical condition $K_TC=0$ does not imply that $f$ is small. Crepant contractions from smooth threefolds can contract divisors, including ruled divisors contracted to curves. If curves in such an active divisor have $SC>0$, equation (6) makes $M$ negative on a family covering that divisor. Every effective rational representative of $M$ then contains that prime, so this is a divisorial fixed-part obstruction to a flop-only route.

Conversely, if some positive multiple of $M$ has no fixed prime, an $M$-negative contraction cannot be divisorial: its negative covering curves would force precisely such a fixed prime. This is a valid sufficient smallness condition. It has not been proved for $M=A-S$; the movability of the pencil $S$ is not the movability of its subtraction from $A$.

Later negative walls may also be canonical-positive or canonical-negative, or the final nef $M_r$ may have a canonical-negative null curve. The first wall's crepancy says nothing automatic about these later curves. The companion wall-production analysis owns the numerical pencil constraint and the noncrepant cases. The present result removes smoothness, Cartier index, and infinite-flop concerns **once** the small crepant route is actually available; it does not supply that route universally.
