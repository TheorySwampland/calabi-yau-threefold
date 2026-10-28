# Absorbing the source-branch zero boundary

Date: 2026-10-28. Starting state: `609cf17`. Status: a new canonical-divisor comparison which removes one whole class of unmarked zero components, together with a sharp obstruction for the remaining class; proofs below are pending separate mathematical review. No model with universally effective $\Lambda$ is produced.

## Result

Consider the actual non-Galois cubic canonical field

$$
R\subset F=\mathbf C(X),\qquad [F:R]=3,
$$

with rationally connected $R$, and retain the residual boundary $\Lambda$ of [excess-boundary-production.md](excess-boundary-production.md). Suppose that an effective model $\Lambda\ge0$ has been obtained. Run its ordinary good log MMP as in that note, producing

$$
(Q_0,\Lambda_0),
\qquad K_{Q_0}+\Lambda_0\sim_{\mathbf Q}0.
\tag{1}
$$

No complete branch-marking hypothesis is imposed here.

Let $L/R$ be the normal closure, with group $S_3$, and let $Y\to Q_0$ be the finite normalization in $L$. At a zero-coefficient transposition prime, there are exactly two possible source-discrepancy orientations:

$$
\begin{array}{c|c|c}
\text{orientation}&(A_{\mathrm{unram}},A_{\mathrm{ram}})&
\text{orders of the three conjugate forms upstairs}\\ \hline
\mathrm A&(1,2)&(1,1,1)\\
\mathrm B&(2,1)&(3,0,0).
\end{array}
\tag{2}
$$

Orientation A carries a branch divisor of $L/F$ on the original $X$. Orientation B does not carry such a source branch divisor, but it remains part of the full target branch support. Let $E_A,E_B$ be the reduced divisors of $Y$ above the two respective target supports. Then

$$
K_Y\sim_{\mathbf Q}E_A+E_B+T,
\qquad T\ge0,
\tag{3}
$$

where $T$ is supported over the positively marked primes of $\Lambda_0$.

**Theorem.** The actual conjugate source volume forms produce the divisor inequality

$$
\boxed{4(E_B+T)-K_Y\sim_{\mathbf Q}\text{an effective divisor}.}
\tag{4}
$$

Thus the entire orientation-A contribution is absorbed on the finite normal model. No contraction, additional boundary coefficient, or change of field is needed for this comparison. The already effective boundary $\Lambda_0$ is unchanged.

If the orientation-B support is absent, (4) and the bounded positively marked target pair give a uniform Hodge bound for the original source. More generally the same conclusion follows if the orientation-B target support can be included in a bounded marked family. With a bounded ample divisor $J$ containing the required target support, the comparison gives

$$
\boxed{\frac{\operatorname{vol}(L)}{[L:F]}\le192J^3.}
\tag{5}
$$

This improves the preceding complete-marking criterion: the ruled zero components carrying actual source branch need not be marked or contracted. The reverse zero orientation B remains uncontrolled.

There is also a sharp limitation of the known forms. At any orientation-B target prime, no homogeneous polynomial of canonical degree $m$ in the three conjugate forms can vanish to order greater than $m$ along every prime above it. Thus the same three-form algebra cannot absorb $E_B$ by an inequality of the form used for $E_A$.

## Input and the retained-divisor observation

The automatic sub-pair bound, $\Lambda$-coefficient formula, and effective-pair program are those of [excess-boundary-production.md](excess-boundary-production.md). The existing cubic trace representation and valuation restrictions are [cubic-resolvent-geometry.md](cubic-resolvent-geometry.md). They are used here to compare actual canonical divisors; they are not re-audited.

The program starts with

$$
K_Q+\Lambda\sim_{\mathbf Q}C,
\qquad C\ge0,\qquad\kappa(C)=0.
$$

It contracts every component of $C$ at its good endpoint. In fact its divisorial contractions can contract only components of $C$. At each step, the strict transform of $C$ is effective and represents the adjoint. A curve outside its support has nonnegative intersection with that divisor. If an extremal divisorial contraction removed a prime not in $C$, a general curve of its contracted covering family would be outside $C$, contradicting negativity. Flips do not remove divisors.

A valuation of an actual source branch prime satisfies $u(C)=0$, because $q^*C$ is exceptional over $X$. Therefore, if that valuation has already been made divisorial on the chosen effective model, its target divisor survives the divisorial steps. This observation does not assert that arbitrary resolution preserves effectivity: the log-smooth branch preparation from the previous note can introduce negative crepant coefficients.

The comparison (4) does not require a new source-divisor extraction or a simultaneous smooth model. It is made directly on the endpoint's finite normal closure, so it also avoids the unsupported passage from a small finite-pullback volume to a potentially larger movable source trace.

## The endpoint branch calculation

At the endpoint the pencil divisor has been contracted, so $\Lambda_0$ is the actual canonical norm boundary. For a target divisorial valuation, its coefficient is

$$
\lambda=1-\frac13\sum_i f_i A_X(v_i).
\tag{6}
$$

All source log discrepancies are positive integers. If inertia is trivial, effectivity forces every geometric sheet to have log discrepancy one. Such a prime contributes neither branch nor a zero-boundary canonical term.

For transposition inertia, the cubic cycle type is $(2,1)$, both residue degrees are one, and

$$
\lambda=1-\frac{A_u+A_r}{3}.
$$

The positive case is $(A_u,A_r)=(1,1)$, with $\lambda=1/3$. The zero case has $A_u+A_r=3$, giving exactly (2).

For three-cycle inertia, the unique cubic source valuation has discrepancy $A$ and $\lambda=1-A/3$. The existing trace theorem excludes $3\mid A$. Since $\lambda\ge0$, only $A=1$ and $A=2$ occur, both with positive coefficient. There is therefore no zero-coefficient three-cycle branch prime.

Let $\Theta_0$ be the full Galois branch boundary, with coefficients $1-1/e$. It has the same support as the averaged cubic branch boundary. Codimension-one ramification and (1) give

$$
K_Y\sim_{\mathbf Q}p^*(\Theta_0-\Lambda_0).
\tag{7}
$$

Over a zero transposition prime, the difference downstairs is $1/2$ and the full ramification index is two. Its contribution upstairs is therefore the reduced inverse image. Splitting these primes by (2) proves (3). On the remaining, positively marked support the difference is nonnegative and less than one. In particular

$$
0\le T\le p^*(\operatorname{Supp}\Lambda_0)_{\mathrm{red}}.
\tag{8}
$$

Equation (7) is a statement about canonical divisor classes using compatible target forms. It is not a claim that the chosen source form descends to $R$.

For a rational target form $\eta$, its pullback to the intermediate field still has the form $u\Omega_X$ with $u\in F^*$, not necessarily $u\in R^*$. The principal Hurwitz term is retained through its norm in (6)–(7); no uniform ramification is inferred from a pulled-back canonical line bundle.

## A comparison section which removes orientation A

Let $\Omega_1,\Omega_2,\Omega_3$ be the conjugate pullbacks of the fixed source volume form. On a smooth common model they are holomorphic top forms, and

$$
\Omega_1+\Omega_2+\Omega_3=0.
\tag{9}
$$

They span the standard two-dimensional representation. In particular no two coincide. The alternating product

$$
\boxed{\Xi=(\Omega_1-\Omega_2)(\Omega_2-\Omega_3)(\Omega_3-\Omega_1)}
\tag{10}
$$

is a nonzero holomorphic section of the third tensor power of the canonical bundle on that common model. It defines a regular reflexive $3$-canonical section in codimension one on $Y$.

At a prime of $E_A$, all three forms have order one. Choose the inertia generator which fixes $\Omega_1$ and exchanges $\Omega_2,\Omega_3$. In a tame local coordinate $x$ it sends $x$ to $-x$, while the local top-form generator also changes sign. The leading terms of order one of $\Omega_2$ and $\Omega_3$ are therefore equal. Their difference has order at least two. The other two differences have order at least one. Hence

$$
\boxed{\operatorname{div}_Y\Xi\ge4E_A.}
\tag{11}
$$

Because $\Xi$ has canonical degree three, $3K_Y-4E_A$ is rationally linearly equivalent to an effective divisor. Substituting (3) gives

$$
4(E_B+T)-K_Y
\sim_{\mathbf Q}3K_Y-4E_A
\sim_{\mathbf Q}\operatorname{div}\Xi-4E_A\ge0,
$$

which proves (4).

This does not assert that $E_A$ is a fixed part of the entire canonical ring. Other canonical representations can have different vanishing along it. The single comparison section (10) proves the required divisor domination without such a fixed-part assertion.

## The bounded-support consequence

Suppose first that $E_B=0$ and $\Lambda_0>0$. The effective pair remains uniformly $1/3$-lc, with positive coefficients bounded below by $1/3$. The established log-Calabi–Yau boundedness theorem gives a bounded marked target model, isomorphic in codimension one, containing the strict transform of $\operatorname{Supp}\Lambda_0$.

Choose an ample Cartier divisor $J$ from that bounded presentation with $J-(\operatorname{Supp}\Lambda_0)_{\mathrm{red}}$ effective. The finite Galois normalizations have corresponding prime divisors across the codimension-one identification, so (4) and (8) transport and give

$$
K_Y\le_{\mathbf Q\text{-lin}}4p^*J.
$$

The notation means that the difference is rationally linearly equivalent to an effective divisor. Sections on a smooth model of $L$ inject into reflexive pluricanonical sections on the normal model. Therefore

$$
\operatorname{vol}(L)\le(4p^*J)^3
=4^3\cdot6J^3.
$$

Since $[L:F]=2$, this is (5). For general-type $L$, [the normalized-cover-volume theorem](normal-closure-volume.md#bounded-normalized-volume-does-bound-the-intermediate-source) gives the source Hodge bound. Otherwise [the nongeneral-type normal-closure theorem](non-general-type-normal-closure.md) applies.

If both $E_B=0$ and $\Lambda_0=0$, then $T=0$ and (4) makes $-K_Y$ rationally effective. The source volume form gives nonzero pluricanonical sections on a smooth model, while (4) bounds their growth by a constant. Thus $\kappa(L)=0$, and the latter inherited theorem applies directly.

More generally, the same proof works when the target support of $E_B$ is supplied as an additional bounded marked divisor. One then chooses $J$ containing that support as well as $\operatorname{Supp}\Lambda_0$. The original marked-pair theorem does not supply this additional bound: those primes have coefficient zero in $\Lambda_0$.

No canonical-singularity assumption on the finite normal closure is used for the volume upper bound. The injection into its reflexive canonical sections is sufficient, and has the correct direction.

## Why the reverse orientation survives every polynomial in the known forms

Fix a target prime of orientation B. The full inertia and decomposition group are both the transposition subgroup; there are three primes of the Galois normalization above it. At these primes the conjugate form orders are the three permutations

$$
(3,0,0),\qquad(0,3,0),\qquad(0,0,3).
\tag{12}
$$

Consider a nonzero homogeneous polynomial $P_m$ of degree $m$ in the known forms, subject to the single linear relation (9). It is a binary form of degree $m$ on their projective pencil. Let its vanishing orders at the three distinct points

$$
[0:1:-1],\quad[1:0:-1],\quad[1:-1:0]
$$

be $k_1,k_2,k_3$. Then

$$
k_1+k_2+k_3\le m.
$$

At the first prime in (12), $\Omega_2$ is a local unit multiple of a top-form generator and $\Omega_1/\Omega_2$ has order exactly three. Thus the order of $P_m(\Omega_1,\Omega_2,\Omega_3)$ is exactly $3k_1$; the other two primes give $3k_2,3k_3$. It follows that

$$
\boxed{\min_i\operatorname{ord}_{E_{B,i}}P_m\le m.}
\tag{13}
$$

Consequently no polynomial in the three known conjugate forms has vanishing greater than its canonical degree along all of $E_B$, even over one such target prime. The strict improvement in (11) cannot be reproduced for this orientation by changing the polynomial or taking higher powers inside the same standard-form algebra.

This is a precise limitation of the available canonical pencil, not a statement about all pluricanonical sections of $L$. Additional sign-representation forms or other generators have not been controlled and are not excluded by (13).

## An intrinsic pencil locates the remaining support

Put $\Pi=\Omega_1\Omega_2\Omega_3$. Both $\Xi^2$ and $\Pi^2$ are invariant $6$-canonical tensors, so their ratio

$$
\boxed{j=\Xi^2/\Pi^2\in R}
\tag{14}
$$

is an actual rational function on the unchanged target field. Let $D_B$ be the reduced orientation-B target support, and let $D_{+,2}$ be the reduced positively marked transposition support.

At orientation B, $\operatorname{ord}\Pi=3$ and $\operatorname{ord}\Xi=0$ upstairs, so $j$ has pole order three downstairs. At a positive transposition prime the form orders are $(1,0,0)$, giving pole order one downstairs. At orientation A, (11) gives positive order. At a three-cycle prime the leading terms are distinct eigenvectors of the cyclic action, so $\Xi$ and $\Pi$ have the same order. At an unbranched prime effectivity of $\Lambda_0$ forces all three form orders to be zero, so the ratio has no pole. Therefore

$$
\boxed{\operatorname{div}_{\infty}(j)=3D_B+D_{+,2}.}
\tag{15}
$$

The positively marked part is controlled by the log pair; the remaining pole divisor $D_B$ is not. Resolving this rational pencil can introduce horizontal extraction and negative crepant boundary coefficients. Equation (15) therefore does not by itself turn $D_B$ into a bounded or contractible divisor on the same effective model.

## The source-support comparison does not fill the remaining gap

The alternating standard form $\Omega_2-\Omega_3$ also gives a section on the double-cover model over the original $X$. It can absorb the source branch corresponding to orientation A into a zero divisor, leaving poles only on the positive source branch. This is compatible with (11).

But a rational section with poles only on that positive source support can still have a pole at the exceptional source valuation above an orientation-B target divisor. That valuation becomes a genuine divisor on the finite model, although its centre on $X$ has codimension two. Therefore source support control does not give an injection into sections of a bounded target divisor. The term $E_B$ retained in (4) records this failure exactly.

No conclusion that either orientation is fixed or exceptional for the full canonical model follows merely from the orders of the three known forms. In particular (12) allows individual canonical forms to be nonzero along primes of $E_B$.

## Remaining production problem

The new comparison removes every orientation-A zero contribution from the canonical-volume estimate on the existing finite model and preserves the field and the effective log pair. It supplies a boundedness sector whenever only the reverse orientation remains absent or separately controlled.

What remains unproduced is an effective $\Lambda$ model in general and a bound, contraction, or valid additional marking for $D_B$. The standard-form algebra cannot supply the same absorption for it, by (13). The rational pencil (15) locates it but does not control its pole degree or preserve effectivity under resolution.

Thus this batch gives a substantive removal of one complete class of zero-boundary obstructions and a precise new failure for the other. It does not force complete marking, supply a uniform branch upper bound, or settle the unrestricted Hodge-bound proposition.
