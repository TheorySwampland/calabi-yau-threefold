# A contracted source prime closes the birational field branch

Date: 2026-10-28. Starting state: f2a94a1. Status: new birational boundary identity and direct boundedness consequence for an actual divisor-contracting subsystem, with complete proofs below; pending separate mathematical review. The application closes the three-generator total-parameter-degree-five-through-seven sector. Parameter degree three or four is not closed by this argument.

## The contracted-source-prime theorem

Retain the source scope of [the fixed quadratic-generator theorem](second-conductor-repair.md#a-fixed-quadratic-generator-count): $X$ is a smooth strict projective Calabi–Yau threefold of Picard number one, $H$ is its ample free actual minimum, and

$$
V=H^3\ge730,\qquad
0\le c=c_2(X)H\le2V,\qquad
r=h^0(X,H)=\frac{2V+c}{12}.
\tag{1}
$$

Fix the primitive quadratic generator count $g$ and an integer $k$. The full ring is the actual Cohen–Macaulay Gorenstein ring generated in weights one and two from that theorem.

**Theorem.** Suppose an actual unscaled subsystem $U\subset H^0(X,H)$ has codimension at most $k$, a three-dimensional image, and

$$
1\le[F:K_U]\le6,\qquad F=\mathbf C(X).
\tag{2}
$$

Assume its rational map contracts at least one genuine source prime divisor to a curve or point. Then the source Hodge numbers are uniformly bounded in terms of $(k,g)$.

The divisor may be nonnormal. No bound for its coefficient relative to $H$, line-bundle pencil on its normalization, or control of a fractional-pencil conductor correction is needed.

The proper field branch is already handled by [second-conductor-repair.md](second-conductor-repair.md#the-bounded-codimension-proper-field-theorem). The new point is that the birational branch cannot contract a source prime once the section space is large. The proof uses the entire target extraction support, not a selected subset of its components.

## The two complete birational boundary supports have the same pole ring

Let $X$ and $Y$ be normal projective varieties with identified function field $F$, and let $X\dashrightarrow Y$ be the corresponding birational map. Define

$$
B_X=\sum_{\substack{D\subset X\ {\rm prime}:\\
\operatorname{ord}_D\ {\rm not\ represented\ on}\ Y}}D,
\qquad
B_Y=\sum_{\substack{P\subset Y\ {\rm prime}:\\
\operatorname{ord}_P\ {\rm not\ represented\ on}\ X}}P.
\tag{3}
$$

These are finite reduced divisors: on a common normal graph, their primes are among the exceptional divisors of its two proper birational morphisms. They are the full supports on both sides.

**Lemma.** As subalgebras of $F$,

$$
\boxed{
\bigcup_{n\ge0}H^0(X,\mathcal O_X(nB_X))
=
\bigcup_{n\ge0}H^0(Y,\mathcal O_Y(nB_Y)).
}
\tag{4}
$$

In particular, using reflexive divisorial sheaves if necessary,

$$
\boxed{\kappa_X(B_X)=\kappa_Y(B_Y).}
\tag{5}
$$

No rational Cartier hypothesis on either boundary is required.

**Proof.** A rational function belongs to the left side exactly when it has nonnegative order at every source prime outside $B_X$. These valuations are precisely the prime-divisor valuations represented on both models. The same condition describes the right side. Any remaining finite pole orders on the appropriate reduced boundary are absorbed by choosing a sufficiently large $n$. This proves (4).

Because each boundary is effective, its section spaces contain the constants, and the transcendence degree of the fraction field of the union in (4) is its Iitaka dimension. Equality of the rings proves (5), with $\kappa(0)=0$. $\square$

Thus rigidity of the whole extracted support on $Y$ forces rigidity of the whole contracted support on $X$. In particular, every effective divisor supported on source-contracted primes then has only constant rational sections in all positive multiples.

There is also a direct big-divisor version. Suppose an effective big Cartier divisor $\Delta$ on $X$ is supported on source-contracted primes. On a common resolution

$$
X\xleftarrow{\ p\ }\Gamma\xrightarrow{\ q\ }Y,
$$

the divisor $q_*p^*\Delta$ is effective and supported on $B_Y$: the strict transforms of the source components are contracted by $q$, and every surviving component is exceptional over $X$. Pushing principal-divisor inequalities gives

$$
H^0(X,\mathcal O_X(n\Delta))
\subseteq
H^0\!\left(Y,\mathcal O_Y(nq_*p^*\Delta)\right).
\tag{6}
$$

Hence $\kappa_Y(B_Y)=\dim X$. Formula (6) gives the same conclusion as (5) without requiring the contracted support itself to be Cartier.

## Picard number one rules out a rigid contracted prime

Now specialize to the source in (1) and to the birational case of (2). Let $Y$ be the normalization of the actual coordinate image. Since its field is $F$, its full extraction-image support is exactly the divisor $B_Y$ of (3).

The [bounded-conormal and extraction theorem](second-conductor-repair.md#every-extraction-surface-lies-in-one-bounded-span), with its [fixed-$g$ extension](second-conductor-repair.md#a-fixed-quadratic-generator-count), supplies a constant $C_{\rm con}(k,g)\ge1$ such that

$$
r\ge C_{\rm con}(k,g)+k+2
\quad\Longrightarrow\quad
H^0(Y,\mathcal O_Y(nB_Y))=\mathbf C
\quad(n\ge0).
\tag{7}
$$

All Rees valuations and all nilpotent or embedded base structure are retained in this input. Its proof uses the actual common linear span of every extracted surface and minimum-selector atomicity.

Suppose a source prime $D$ is contracted. Since $X$ is smooth, $D$ is Cartier. Since $\rho(X)=1$ and $D H^2>0$, its numerical class is a positive multiple of the ample class $H$; thus $D$ is ample. Consequently $B_X\ne0$ is big and has Iitaka dimension three.

Equations (5) and (7) would give simultaneously

$$
\kappa_X(B_X)=3,\qquad
\kappa_Y(B_Y)=0,
$$

a contradiction. Therefore a birational subsystem satisfying the large-section condition in (7) contracts no source prime at all.

Equivalently, an actual birational source-prime contraction forces

$$
\boxed{
r\le C_{\rm con}(k,g)+k+1,\qquad
V\le6\bigl(C_{\rm con}(k,g)+k+1\bigr).
}
\tag{8}
$$

The same conclusion can be seen directly from one prime. Choose a nonconstant rational section of some $nD$. On $Y$, every represented source prime differs from the contracted $D$, so that section can have poles only on $B_Y$. This contradicts (7). Its validity is unaffected by singularities or nonnormality of $D$.

## The resulting source bound

The retained second-Veronese theorem makes $2H$ very ample for every fixed $g$. Its [Picard-one Chern consequence](nonstandard-selector-production.md#a-direct-picard-one-hodge-consequence) gives

$$
c>0\Longrightarrow h^{2,1}(X)\le6c,\qquad
c=0\Longrightarrow h^{2,1}(X)\le1.
$$

Since $c=12r-2V\le12r$, (8) gives, in the birational branch,

$$
\boxed{
s(X)\le72\bigl(C_{\rm con}(k,g)+k+1\bigr)+1.
}
\tag{9}
$$

The $c=0$ case is included because its Hodge sum is at most two.

Combining (9) with the already established uniform bound for proper degree-two-through-six fields proves the theorem. Its all-output constant depends on $(k,g)$ and is not evaluated here. This is a bound for the actual divisor-contracting sector; a general birational subsystem which contracts no source prime is not covered.

## Application to the produced three-generator subsystem

[Theorem B of conductor-parameter-production.md](conductor-parameter-production.md#source-and-principal-result) constructs an actual subsystem when the total reduced surface-parameter degree satisfies

$$
5\le b_{\rm tot}\le7,\qquad g=3.
$$

Its codimension is at most $36$, and it contracts at least one actual source prime to a curve. Outside the inherited Hodge-sum-$42$ alternative, the map is generically finite of degree at most six for $V>1638$.

In the ample Picard-one source scope, the present theorem applies with

$$
(k,g)=(36,3).
$$

The proper branch is uniformly bounded by the prior proper-field theorem. The birational branch satisfies

$$
\boxed{
r\le C_{\rm con}(36,3)+37,\qquad
s(X)\le72\bigl(C_{\rm con}(36,3)+37\bigr)+1.
}
\tag{10}
$$

For $V\le1638$, the retained $c\le2V$ and Picard-one Chern inequality already give $s(X)\le19657$. Thus the entire produced total-degree-five-through-seven sector is uniformly Hodge bounded, including its nonnormal source primes.

This application imposes no additional condition $c<\frac47V+24$ and does not require the contracted prime to be numerically $H$ or $2H$. Those conditions belonged to the separate normal-prime pencil argument.

Combined with the preceding exclusions of parameter lines and conics in the high-volume residual, the remaining three-generator surface defect, if present in an unbounded residual source, has exactly one surface-producing parameter curve, of degree three or four. The actual bounded-codimension divisor contraction has not been produced in those two cases. Lower-dimensional defects and growing quadratic-generator count also remain.

The pole-ring identity does not manufacture a contracted source prime, nor does it exclude every birational second or third conductor map. Its new consequence depends on the genuine divisor contraction supplied by the parameter construction. The unrestricted Hodge-bound proposition remains unresolved.
