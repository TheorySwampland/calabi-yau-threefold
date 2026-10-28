# The first wall of the adjoint pencil

Date: 2026-10-28. Starting state: 609cf17. Status: new numerical wall dichotomy, base-freeness at the integral boundary, and a produced smooth curve contraction with its exact centre obstruction; pending separate mathematical review. The companion note constructs the small crepant flop operation. Neither note claims that every wall can be crossed to a globally admissible endpoint.

## Setup and result

Let $(T,L)$ attain the birational adjoint minimum, with $T$ smooth projective and birational to a smooth strict Calabi–Yau threefold. Put

$$
K=K_T^\Omega\ge0,\qquad A=L-K_T,\qquad
a=A^3,\qquad \nu=L^3.
$$

Both $A$ and $L$ are integral nef and big. Use the actual connected pencil of [adjoint-low-degree-family.md](adjoint-low-degree-family.md), with moving prime class $S$ and

$$
d=A^2S\le35,\qquad AS^2=0.
$$

For the statements below assume $a>d^2+3d$; the uniform condition $a>1330$ suffices. The inherited subtraction theorem gives

$$
M=A-S,\qquad N=K_T+M=L-S
$$

big, with $\operatorname{vol}(N)<\nu$, and $\tau_{\rm nef}(A;S)\le1$.

The new boundary conclusions are:

* If $0<t\le1$ and $A-tS$ is nef, then $b=-S^3$ is a nonnegative integer and

    $$
    \boxed{bt(a-dt)\le d^2.}
    \tag{1}
    $$

    If the pencil has a base locus, then $b\ge1$ and

    $$
    \boxed{t\le\frac{d^2}{b(a-d)}.}
    \tag{2}
    $$

    Thus a based pencil can reach a positive rational wall $t=p/q$ only with $q\ge(a-d)/d^2$.

* If $M=A-S$ is nef, the complete pencil is basepoint free on $T$. Since the pair attains the minimum, $N$ is not nef. Its first negative extremal contraction is necessarily a smooth curve blowdown

    $$
    f:T=\operatorname{Bl}_C T_1\longrightarrow T_1.
    $$

    There are actual integral classes with

    $$
    \boxed{M=f^*M_1,\qquad
    N=f^*(K_{T_1}+M_1)+E,}
    \tag{3}
    $$

    where $M_1$ is nef and big and the complete adjoint section ring is preserved.

* The new centre is not unspecified. If $S=f^*S_1-sE$, then

    $$
    \boxed{s\ge1,\quad M_1C=0,\quad
    n:=\deg N_{C/T_1}<0,\quad
    S_1C=\frac{sn}{2}<0,\quad K_{T_1}C\ge0.}
    \tag{4}
    $$

    In particular, the pushed original adjoint $A_1=M_1+S_1$ is negative on $C$. The produced curve blowdown preserves a nef integral candidate $M_1$ and a smaller big adjoint volume, but does not preserve the original admissible pair by pushforward.

The last qualification is essential. The operation in (3) gives an admissible smaller pair if its adjoint is globally nef at that stage, or after a subsequent justified repair. That endpoint is not automatic.

## A quantized distinction between a based and a free pencil

Suppose $P_t=A-tS$ is nef for some $0<t\le1$. Two general members of the pencil intersect in an effective one-cycle. Hence

$$
P_tS^2=-tS^3\ge0,
$$

so $b=-S^3\ge0$. The relevant intersections are

$$
P_t^3=a-3dt+bt^3,\qquad
P_t^2S=d-bt^2,\qquad
P_tS^2=bt.
$$

The divisor $P_t$ is big, since its cube is positive in the stated range. Applying the Hodge-index inequality with nef-big $P_t$ gives

$$
(d-bt^2)^2\ge(a-3dt+bt^3)bt.
$$

Cancellation yields (1). If $b\ge1$, then $a-dt\ge a-d$, proving (2).

If $b=0$, both $AS^2$ and $P_tS^2$ vanish. Each base curve occurs with positive multiplicity in the intersection of two members. Nefness therefore makes both $A$ and $P_t$ have degree zero on every such curve, and hence $S$ has degree zero there. A curve outside the base locus is avoided by some member and has nonnegative $S$-degree. Thus $S$ is nef.

Since $A$ is big, write $A\equiv\epsilon H+G$ with $H$ ample, $\epsilon>0$, and $G\ge0$. Nefness of $S$ gives

$$
0=AS^2\ge\epsilon HS^2\ge0.
$$

Therefore $HS^2=0$. The effective intersection cycle of two distinct members is empty. On the smooth threefold a nonempty intersection of two Cartier divisors without a common component has a curve component, so no isolated base points remain either. The complete pencil is basepoint free.

This proves that a genuinely based pencil in the presence of any positive nef subtraction must have $b\ge1$. For rational $t=p/q$ in lowest terms, $p\ge1$ and (2) imply the stated denominator bound. No rationality of an arbitrary first wall is assumed.

## At the integral boundary the pencil is a morphism

Suppose now that $M=A-S$ is nef. Effectivity of $S^2$ gives $MS^2=-S^3\ge0$, while movability of $S$ and bigness of $M$ give $M^2S>0$. Thus

$$
M^3=a-3d-S^3\ge a-3d>d^2,
\qquad 0<M^2S=d+S^3\le d.
$$

The Hodge-index inequality with $M$ gives

$$
0\le MS^2\le\frac{(M^2S)^2}{M^3}<1.
$$

This is an integral intersection, so $MS^2=0$ and $S^3=0$. The preceding argument then proves

$$
\boxed{|S|\text{ is free and gives }g:T\to\mathbf P^1.}
\tag{5}
$$

This conclusion uses the two actual nef classes $A$ and $A-S$. It does not assert that the pencil was free before this additional nefness was known.

## The first adjoint-negative contraction is a smooth curve blowdown

At the attained minimum, $N=L-S$ cannot be nef: if it were, $(T,N)$ would be admissible with adjoint $M$ and cube $\operatorname{vol}(N)<\nu$.

Choose an $N$-negative extremal ray. Since $M$ is nef, it is $K_T$-negative. Its contraction is birational because $T$ is nonuniruled. For a curve on this ray,

$$
SC=LC-NC>0.
\tag{6}
$$

Thus the ray is horizontal for the actual morphism (5).

The point contractions in [Mori's smooth-threefold classification, Theorem 3.3](https://annals.math.princeton.edu/1982/116-1/p04) cannot occur here. All curves in their exceptional surface belong to the contracted extremal ray. Positivity in (6) would make $S$ ample on that surface, so $S^2E>0$. But (5) gives $S^2\equiv0$. Smooth threefold contractions in this nonuniruled setting are therefore forced into the remaining case: blowdown of an exceptional ruled divisor to a smooth curve, with smooth target.

Let $\ell$ be a ruling fibre. Then $K_T\ell=-1$. Integrality, nefness of $M$, and negativity of $N$ give $M\ell=0$. The blowup Picard formula yields $M=f^*M_1$ with $M_1$ integral Cartier. Nefness descends through the surjection, and $M_1^3=M^3>0$, so $M_1$ is nef and big.

The canonical blowup formula proves (3). The added $E$ is effective and exceptional, so every multiple has the same section space as its downstairs adjoint. In particular,

$$
\operatorname{vol}(K_{T_1}+M_1)
=\operatorname{vol}(L-S)<\nu.
\tag{7}
$$

This is an actual smooth model operation with an integral candidate, not a fractional wall polarization.

## The exact new centre

Write $s=S\ell\ge1$ and $S=f^*S_1-sE$. Pushing the original pencil gives a moving prime-divisor family in $|S_1|$. Projection gives

$$
M_1^2S_1=M^2S=d,\qquad M_1^3=M^3>d^2.
$$

The low-degree family theorem, applied with the nef-big class $M_1$, makes the complete $|S_1|$ a connected pencil and gives $M_1S_1^2=0$. It therefore has exactly the two pushed sections. The curve $C$ is in its base locus, since every pullback member contains $sE$. Consequently $M_1C=0$.

Let $p:E\to C$, and use $\xi=c_1(\mathcal O_E(1))=-E|_E$, with

$$
\xi^2=-n,\qquad n=\deg N_{C/T_1}.
$$

The restriction

$$
S|_E=p^*(S_1|_C)+s\xi
$$

is generated and has square zero by (5). Hence

$$
2s(S_1C)-s^2n=0,
$$

which gives $S_1C=sn/2$.

To prove $n<0$, choose an ample divisor $H_1$ and an effective divisor $D_0\sim hM_1-H_1$ for sufficiently large $h$. Since $M_1C=0$,

$$
D_0C=-H_1C<0.
$$

Thus $D_0$ contains $C$, with multiplicity $r\ge1$. Its strict transform has effective restriction to $E$ in the class $p^*(D_0|_C)+r\xi$. Intersection with nef $S|_E$ gives

$$
0\le s\left(D_0C-\frac{rn}{2}\right).
$$

Therefore $n<0$, and $S_1C<0$.

If $g(C)\ge1$, adjunction immediately gives $K_{T_1}C=2g(C)-2-n>0$. If $C\simeq\mathbf P^1$, the nef isotropic class $S|_E$ has positive degree on the original ruling. On a Hirzebruch surface this is possible only when the ruled surface is $\mathbf P^1\times\mathbf P^1$. Thus the normal bundle splits with equal degrees, $n$ is even, and $n\le-2$. Again $K_{T_1}C=-2-n\ge0$, proving (4).

For every other target curve, the strict-transform test shows that $A_1=M_1+S_1$ has nonnegative degree, because $A=f^*A_1-sE$ is nef. Its failure is therefore exactly the new centre:

$$
\boxed{A_1C=sn/2<0.}
\tag{8}
$$

The centre is $M_1$-null and canonically nonnegative, so it is not itself a new negative curve for $K_{T_1}+M_1$. Other negative rays can still occur after the contraction. The pencil downstairs has acquired a base curve, so point-contraction exclusions based on (5) cannot be repeated without further work.

## Small crepant walls admit a finite smooth crossing

The companion [small crepant wall theorem](adjoint-crepant-wall.md) supplies a different actual operation. If a rational nef-big wall $P=A-\tau S$ has only $K_T$-trivial null curves, an adjoint multiple constructs its projective contraction. If that contraction is small, a fixed effective rational representative of the big integral candidate $M=A-S$ directs a finite sequence of projective smooth flops.

Both $M$ and $N=K_T+M$ stay integral Cartier and retain their complete section rings. They become nef relative to the wall contraction. Under the explicit continuation hypothesis that small crepant negative contractions remain available until $M$ is globally nef, termination removes an infinite-flop obstruction. The smooth adjoint reduction then gives an admissible smaller pair when the final $M$-null curves have nonnegative canonical degree.

Smallness and the global endpoint are substantive conditions. A crepant divisorial wall can force a fixed prime in $M$, and a local relative flop does not establish global nefness. These conditions have not been produced for every remaining first wall.

## Remaining production gap

The based-pencil branch has a quantitative, increasingly small first wall, with a large denominator when that wall is rational. In the integral-nef branch the pencil becomes a morphism, and the first adjoint-negative wall is now realized by a smooth curve contraction with the exact centre data (4) and (8). Small crepant walls also have a finite smooth relative repair.

The smooth curve operation does not automatically finish the adjoint program, and its pushed original adjoint is explicitly non-nef on the new centre. The [singular-point repair theorem](adjoint-model-production.md#integral-repairs-across-a-single-singular-point) addresses later point contractions under its additional generation and finite-fibre hypotheses; those hypotheses are not supplied here. The disjoint-centre primitive-trace results likewise retain their stated model restrictions.

No uniform canonical-ratio bound, universal crossing to an admissible endpoint, or unrestricted Hodge bound follows yet. The remaining problem is the integral repair of the specified centre and subsequent walls, rather than merely observing that $A-S$ fails nefness.
