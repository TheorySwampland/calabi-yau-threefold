# Rational negative-curve effective lifting

Date: 2026-10-25. Status: new geometric lifting and correction criteria, pending separate mathematical review. Rational curves on a very general moving section lift as actual prime sections unless the moving morphism contracts them. A separate Zariski-decomposition criterion gives effective section lifting when its integral correction descends and its fractional boundary is klt. Base-resolution terms and individual contracted fibers remain explicit.

## Effective prime section

Let $W$ be a smooth complex projective nonuniruled threefold. Let $M$ be globally generated and define a generically finite morphism $\phi:W\to Y\subset\mathbf P^N$. For a very general smooth $T\in|M|$, every smooth rational curve $C\subset T$ has one of the following forms:

* $C=E|_T$ scheme-theoretically for an effective uniruled prime divisor $E\subset W$ with $\dim\phi(E)=2$.
* $\phi(C)$ is a point.

This asserts effectivity of $E$, not only extension of the class of $C$.

To prove it, consider the relative Hilbert scheme of curves in the projective family of members of $|M|$. Its components are countable. Exclude the proper closed images of all components not dominating $|M|$. A component carrying a smooth rational curve on a remaining $T$ therefore dominates the parameter space. Smooth rational curves form an open subset of that component.

Let $E$ be the closure of their evaluation image in $W$. This image cannot be all of $W$: a covering algebraic family of rational curves would make $W$ uniruled. It cannot be a curve, because that one fixed curve would be contained in general members of the free system. Thus $E$ is an irreducible uniruled surface.

If $\dim\phi(E)=2$, resolve the normalization $\widetilde E\to E$. The pullback of $M$ to $\widetilde E$ is free, nef and big. Surface Kawamata–Viehweg vanishing gives $H^1(\widetilde E,-M)=0$, so its general member is connected. Bertini makes it smooth, hence integral. The needed vanishing is [Esnault–Viehweg, Corollary 5.12(c)](https://page.mi.fu-berlin.de/esnault/books/esvibuch.pdf#page=53).

Its image is the generically reduced irreducible intersection $T\cap E$. Since $T$ and $E$ are Cartier divisors in smooth $W$, their proper intersection is Cohen–Macaulay. Generic reducedness therefore makes the whole intersection reduced. As it contains $C$, it equals $C$ scheme-theoretically.

If $\dim\phi(E)=1$, every component of a general $T\cap E$ maps to a point. If $\dim\phi(E)=0$, a general $T$ avoids $E$. This proves the assertion.

## Actual base correction

Apply the theorem to the [actual moving resolution](all-chern-canonical-section-normality.md)

$$
\pi:W\to X,\qquad \pi^*H=M+F,
\qquad F\ge0\text{ exceptional}.
\tag{1}
$$

The threefold $W$ is nonuniruled because it is birational to a smooth Calabi–Yau threefold. If the prime $E$ above is not $\pi$-exceptional, its pushforward $E_X$ is an actual effective prime on $X$, and

$$
\pi^*E_X=E+\sum_j m_jF_j,\qquad m_j\in\mathbf Z_{\ge0}.
\tag{2}
$$

Restriction to $T$, with $\rho:T\to S$ the induced resolution, gives

$$
\rho^*(E_X|_S)=C+\sum_jm_jF_j|_T.
\tag{3}
$$

Thus $C$ has an effective ambient lift after retaining exactly the base-resolution contribution in (3). A $\pi$-exceptional $E$ instead records a base-curve or point contribution and has no nonzero divisor pushforward.

The other alternative is different: if $E$ maps to a curve under $\phi$, then $E|_T$ is a sum of fibers over the points cut out by a hyperplane on its Stein curve. The sum lifts effectively. Individual fibers, or unequal coefficients on them, need not lift. These are precisely among the contracted-curve generators retained in the [moving Noether–Lefschetz theorem](birational-moving-noether-lefschetz.md).

In particular, a non-$\pi$-exceptional prime with $M^2E=0$ satisfies

$$
(\pi^*H)^2E=F(\pi^*H+M)E.
\tag{4}
$$

Its lost moving degree is carried by the base correction; equation (4) does not discard that correction.

## Minimum degree of a lifted rational curve

Write $r=h^0(W,M)=h^0(X,H)$. Suppose $C=E|_T$ is rational, $\dim\phi(E)=2$, and $E$ is not $\pi$-exceptional. The actual minimum's atomicity gives

$$
h^0(W,M-E)\le h^0(X,H-E_X)\le1.
$$

The first inequality follows by multiplying a section by the fixed section of $F$ and pushing down. On the integral projective $E$, the section cutting out $C$ gives

$$
0\to\mathcal O_E\to\mathcal O_E(M)\to\mathcal O_C(M)\to0.
$$

If $e=MC=M^2E$, then $h^0(E,M)\le e+2$, since $C\simeq\mathbf P^1$. Restriction from $W$ now yields

$$
\boxed{MC\ge r-3.}
\tag{5}
$$

In the free-selector case $W=X$, $T=S$ is smooth and $K_S=H|_S$, so

$$
\boxed{K_SC\ge r-3,\qquad C^2=-K_SC-2.}
\tag{6}
$$

If also the full-ring model is small, every prime has $H^2E>0$. The contracted-prime alternative is absent, and every smooth rational curve on very general $S$ is an actual effective prime section. This specialization does not assert that $|H|$ is free in the general source.

## Zariski correction budget

Let $T$ now be a smooth resolution of an actual Du Val section $S$, and put $P=\rho^*K_S$, with $P^2=V$. Let $Q$ be an integral nef divisor with at least two sections and

$$
f=PQ<V/2,\qquad a=Q^2\ge0.
$$

The divisor $R=P-Q$ is big: $R^2=V-2f+a>0$ and $PR=V-f>0$. Write its surface Zariski decomposition as

$$
R=A+N,\qquad A\text{ nef and big},\quad N\ge0,
\quad A C=0\text{ for each component }C\subset N.
\tag{7}
$$

Put $n=PN$ and $x=-N^2$. Then

$$
\begin{gathered}
n,x\ge0,\qquad QN=n+x,\\
A^2=V-2f+a+x,\qquad PA=V-f-n,\\
QA=f-a-n-x\ge0,\\
(f+n)^2\ge2Vn+V(a+x).
\end{gathered}
\tag{8}
$$

These follow from $AN=0$, nefness and Hodge index. In particular,

$$
0\le n\le V-f-\sqrt{V(V-2f+a)}<V-f,
\qquad n+x\le f-a.
\tag{9}
$$

Both summands in $P=A+(Q+N)$ are nef. On a component of $N$, $(Q+N)C=PC\ge0$; on every other curve both $Q$ and $N$ have nonnegative intersection. Moreover

$$
(Q+N)^2=a+2n+x.
\tag{10}
$$

Thus a nonzero negative part converts a square-zero nef pencil into a rational nef-big summand. Rational coefficients, their denominators and their descent are still part of the problem.

On a smooth minimal canonical surface, an elementary integral transfer has a particularly precise obstruction. If $(K-Q)C<0$ for an integral curve $C$, then $C^2<0$ and adding $C$ preserves $Q$-nefness away from $C$, while adjunction gives

$$
(Q+C)C=QC-KC+2p_a(C)-2.
\tag{11}
$$

This is nonnegative unless $C\simeq\mathbf P^1$ and $QC=KC+1$, when it equals $-1$. The effective-prime theorem handles these rational obstructions on the actual moving resolution. Equation (11) alone does not ensure that repeated transfers preserve bigness of the other summand.

## Fractional-boundary section lifting

Here retain the actual nef-big minimum $H$ and assume its full-ring contraction $h:X\to Y$ has fibers of dimension at most one. This is the established source situation after excluding primes contracted to points. Suppose the nef series above is a literal ambient restriction,

$$
\mathcal O_T(Q)\simeq\rho^*(B|_S),\qquad B\in\operatorname{Pic}(X).
$$

Assume also that the integral negative part has an ambient lift

$$
\mathcal O_T(\lfloor N\rfloor)\simeq\rho^*(E_X|_S),
\qquad E_X\in\operatorname{Pic}(X),
\tag{12}
$$

and that $(T,\{N\})$ is klt. For example, the last condition holds if the support of $\{N\}$ is a simple normal crossing divisor. Condition (12) includes the full pullback; replacing it by equality modulo exceptional curves is insufficient.

**Criterion.** These hypotheses are incompatible with $f<V/2$ and $h^0(T,Q)\ge2$.

Indeed, put $D=H-B-E_X$. Its pullback to $T$ is $A+\{N\}$. For each $j\ge0$, Kawamata–Viehweg vanishing for the klt boundary $\{N\}$ gives

$$
H^1\bigl(T,K_T+\rho^*(D|_S)+jP\bigr)=0,
\tag{13}
$$

because subtracting $K_T+\{N\}$ leaves the nef-big divisor $A+jP$. Grauert–Riemenschneider vanishing for $\rho$, with projection formula and $\rho_*\omega_T=\omega_S$, identifies (13) with

$$
H^1\bigl(S,(D+(j+1)H)|_S\bigr)=0.
\tag{14}
$$

Successive divisor sequences inject $H^2(X,D)$ into $H^2(X,D+kH)$. The far end vanishes: relative Serre vanishing over $Y$ and the fiber-dimension bound give $R^2h_*\mathcal O_X(D)=0$. Hence $H^2(X,D)=0$.

Serre duality now gives $H^1(X,B+E_X-H)=0$. Therefore all sections of $Q+\lfloor N\rfloor$ lift to $B+E_X$. There are at least two, while (9) gives

$$
0<H^2(B+E_X)=P(Q+\lfloor N\rfloor)
\le f+n<V.
\tag{15}
$$

Removing its fixed divisor produces a nonzero integral movable class of mixed degree below $V$, contradicting the [minimum mixed-intersection inequality](minimum-selector-linear-pencil-transfer.md#the-mixed-degree-of-every-movable-divisor). This proves the criterion.

In the free-selector small-model specialization, every smooth rational component of $N$ is an effective ambient prime section by (6). Thus, if all components of $N$ are smooth rational curves, (12) holds with an effective $E_X$. A klt fractional part then gives the contradiction above, provided $Q$ itself is a literal ambient restriction. In that specialization the moving Noether–Lefschetz theorem supplies the latter restriction for very general $S$, since no contracted curve occurs on that section.

For the general nonfree source, equations (3) and (12) explain the remaining distinction. Effective prime lifting does not cancel base valuations, and an orbit-sum of contracted fibers does not permit arbitrary individual corrections. The new criteria isolate these contributions and the possible non-klt fractional boundary; they do not establish an unrestricted Chern-ratio or Hodge bound.
