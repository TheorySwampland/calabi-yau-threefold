# A short path for a negative-Chern fixed prime

Date: 2026-10-22. Scope corrected: 2026-10-27. Status: numerical deduction from the [complete Type III bridge](complete-type-iii-numerical-bridge.md), pending separate mathematical review. The universal prime floor restores the short path. The numerical list includes an additional possible vertical endpoint of cube $-5$; its realization is not asserted. The restriction and fixed-part calculations for an already exposed primitive type-II prime remain unchanged. No absolute movable Chern selector is supplied.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold and $E$ a prime divisor with $c_2(X)E<0$. The [complete negative-endpoint calculation](complete-type-iii-numerical-bridge.md#negative-endpoint-and-the-remaining-numerical-possibility) restricts its numerical triple to

$$
\boxed{
(E^3,c_2(X)E,\chi(\mathcal O_E))
\in\{(9,-6,1),(8,-4,1),(7,-2,1),(1,-2,0),(-5,-2,-1)\}.}
\tag{1}
$$

An actual $E$-negative program reaches a primitive divisorial contraction after at most two smooth flops. Its endpoint is a degree-seven, degree-eight or degree-nine type-II surface, a type-III surface of cube seven or eight with rational normalization, or the additional vertical numerical case $(-5,-2,-1)$. The latter has no preceding negative flop and is not asserted to occur. The case $(1,-2,0)$ reaches a plane in one flop with cubic correction eight and Chern decrease four; its normalization is rational, while $h^1(\mathcal O_E)=1$, so $E$ is nonnormal.

Now work in the nonfibred residual with $\rho>36$, and let $L$ be an integral nef big divisor realizing the global positive integral movable Chern minimum $m=\kappa(L)$, as in [minimal-chern-section-reduction.md](minimal-chern-section-reduction.md). For any negative-Chern prime $E$, that short program can preserve nefness of $L$ and its Chern minimum throughout, with just one possible exception:

$$
(E\eta,L\eta,N,K)=(-2,1,1,1).
\tag{2}
$$

Here $\Delta c=2N\eta$ and $\Delta F=-K\eta^3$ are the smooth flop coefficients. The exceptional step starts from the nonnormal $(1,-2,0)$ case and ends with a plane. Every other small step can be chosen $L$-trivial.

On a model where $L$ is still a minimizer and $E$ is primitive type II, write $d=E^3$ and $L|_E\equiv q(-K_E)$. Then

| $d$ | Possible $q$ | Possible $L^2E$ |
| ---: | --- | --- |
| $7$ | $0$ | $0$ |
| $8$ | $0,\frac12$ | $0,2$ |
| $9$ | $0,\frac13,\frac23$ | $0,1,4$ |

Finally suppose that the **entire fixed divisor** of $|L|$ is $rE$, with $r\ge1$, $h^0(L)\ge2$, and $E$ already primitive type II with negative Chern degree. The following conclusions use this actual type-II geometry and the closed-movable program for the moving part; they require no floor for arbitrary Type III primes.

* Degrees seven and eight are impossible, for every multiplicity $r$.
* If $r=1$, the only remaining possibility is a plane with $L|_E\equiv0$. Removing it and performing one negative flop with a single weighted intersection two produces an actual nef big divisor $M'$ with

    $$
    \boxed{(M')^3=L^3-1,\qquad c_2(X')M'=m+2,
    \qquad h^0(X',M')=h^0(X,L).}
    \tag{3}
    $$

Thus this remaining one-plane case gives an explicit integral exchange of volume for Chern degree. It does not lower $m$ and is not by itself a uniform selector.

## The negative-prime program

Run the terminating effective $(K_X+\epsilon E)$ program for sufficiently small positive rational $\epsilon$. Before $E$ is contracted, every step is a smooth flop; a different exceptional prime cannot be swept by $E$-negative curves. The program cannot end with $E$ nef because its Chern evaluation stays negative. The [universal floor](complete-type-iii-numerical-bridge.md#the-universal-prime-floor) supplies the terminal bound $c_2(X_*)E_*\ge-6$. The smooth flop formula makes earlier values at least the terminal value, so Chern parity writes the initial value as

$$
c_2(X)E=-2k,\qquad k\in\{1,2,3\}.
$$

The floor holds on every smooth model; its Type III input is supplied by the separate vertical and horizontal conductor calculations.

For each negative flop, expand the nonnegative integral multiplicities in the smooth formula as repetition, and put $a_i=d(-E\eta)>0$ for the resulting positive integers. The total Chern and cube changes are

$$
S:=\sum_i a_i=\frac{c_2(X)E-c_2(X_*)E_*}{2}\le3-k\le2,
\qquad
E_*^3-E^3=\sum_i a_i^3.
\tag{4}
$$

Each actual small step contributes at least one to $S$, giving the bound of two flops.

Negative Chern degree forces one of the following endpoint cases.

* Type II has $\chi(\mathcal O_{E_*})=1$ and $c_2E_*=12-2E_*^3$, so $E_*^3\in\{7,8,9\}$.
* Normal type III has base genus zero and zero or one blowup in its crepant ruled-surface resolution, so $E_*^3\in\{8,7\}$ and $\chi(\mathcal O_{E_*})=1$.
* The horizontal generic-$A_2$ type-III case has both base genera zero. Its formulas $E_*^3=7-3g'-4g$ and $c_2E_*=6g'-4g-2$ give $E_*^3=7$ and $\chi(\mathcal O_{E_*})=1$.
* The remaining vertical generic-$A_1$ numerical possibility has $g=0$, $\delta=2$ and $\Delta+4M=13$, giving $(E_*^3,c_2E_*,\chi(\mathcal O_{E_*}))=(-5,-2,-1)$.

The Type III alternatives and the vanishing-conductor argument in the normal cases are derived in [the complete numerical bridge](complete-type-iii-numerical-bridge.md#negative-endpoint-and-the-remaining-numerical-possibility). If the last alternative is reached, the initial and terminal Chern degrees are both $-2$, so $S=0$: there is no preceding negative flop. For every other endpoint, $\chi(\mathcal O_{E_*})=1$, and the following historical calculation applies.

Riemann–Roch for the prime gives

$$
\chi(\mathcal O_{E_*})-\chi(\mathcal O_E)
=\frac{\sum_i(a_i^3-a_i)}6.
\tag{5}
$$

For these Euler-characteristic-one endpoints, $S\le2$ makes the right side zero unless the list consists of one integer two, when it is one. In the first case $\chi(\mathcal O_E)=1$ and $E^3=6+k$. In the second case $k=1$, $E_*^3=9$, and $E^3=1$. Together with the no-flop vertical alternative, this proves (1).

For the exceptional case, $E$ is birational to the final plane, so its normalization is rational. Negative Chern degree prevents $E$ from moving, hence $h^0(X,\mathcal O_X(E))=1$. The divisor sequence and $H^1(X,\mathcal O_X)=0$ give $h^0(E,\mathcal O_E(E))=0$. Adjunction and duality on the integral Gorenstein surface give $h^2(\mathcal O_E)=0$. Its Euler characteristic zero therefore means $h^1(\mathcal O_E)=1$. A normal rational surface has $h^1(\mathcal O_E)=0$, so this case is necessarily nonnormal.

## Transporting the actual minimizer

For every negative-Chern prime on a nef minimizing model,

$$
\boxed{L+E\notin\overline{\operatorname{Mov}}^1(X).}
\tag{6}
$$

Otherwise its nonzero integral movable class would satisfy

$$
\kappa(L+E)\le c_2(X)(L+E)<m,
$$

contradicting minimality. In particular, $L+E$ is nonnef. It is big, so choose a negative extremal step for it. Because $L$ is nef, this step is $E$-negative; if it is divisorial, its exceptional prime is $E$.

If the step is small, its oriented primitive curve functional satisfies

$$
0\le L\eta<-E\eta.
\tag{7}
$$

Both evaluations are integers. If $L\eta>0$, then $-E\eta\ge2$, while the total budget (4) is at most two. Consequently this is the only small step, $-E\eta=2$, $N=1$, $K=1$, and $L\eta=1$. The initial prime has Chern degree $-2$ and cube one, and its transform has Chern degree $-6$ and is the primitive exceptional plane. This is exactly (2).

Otherwise the small step is $L$-trivial. Its transform of $L$ stays nef and big, with the same cube, Chern value, complete section space and minimizing property. The transform of $E$ still has negative Chern degree, so repeat (6)–(7). The total budget terminates this process after at most two small steps. Fixed prime multiplicities in the complete linear system are preserved by the small markings.

In the exceptional case (2), the transformed class $L'$ remains big movable but is nonnef, with

$$
(L')^3=L^3-1,\qquad c_2(X')L'=m+2,
\qquad \kappa(L')=m.
\tag{8}
$$

Its volume is still $L^3$. Thus the positive Chern change in (8) must not be mistaken for a new nef minimizing class.

If the endpoint is type II and its exceptional surface is neither $\mathbf P^2$ nor $\mathbb F_1$, the accepted [primitive transition theorem](primitive-transition.md#compatible-smoothing-of-a-singular-high-degree-divisor) supplies a projective smoothing branch whose Hodge sum does not decrease. This gives an actual transition after the short flop path. Planes, the degree-eight Hirzebruch exception, and every type-III endpoint, including the possible cube-$-5$ case, remain outside that conclusion. No unsupported smoothability assertion is made for the latter cases.

## Restriction at a primitive type-II endpoint

Assume $E$ is primitive type II on a model where $L$ is still nef and minimizing. All curve classes in $E$ have one-dimensional ambient numerical image, so

$$
L|_E\equiv q(-K_E),\qquad q\in\mathbf Q_{\ge0}.
$$

If $q\ge1$, then $L+E$ has nef restriction $(q-1)(-K_E)$ on $E$. On every curve outside $E$, both nefness of $L$ and effectivity of $E$ give nonnegative intersection. Hence $L+E$ would be nef, contrary to (6). Therefore $q<1$.

The Cartier intersections give

$$
qd=-LE^2\in\mathbf Z,
\qquad q^2d=L^2E\in\mathbf Z,
\qquad d=E^3\in\{7,8,9\}.
\tag{9}
$$

Writing $a=qd$, one has $0\le a<d$ and $d\mid a^2$. This yields exactly the restriction table in the result. In degree eight, the value $q=1/2$ cannot occur on $\mathbb F_1$, since its $(-1)$-curve has anticanonical degree one and $L$ is Cartier.

There is a comparable null-curve conclusion for a primitive rational type-III endpoint with the explicit semismooth double-cover conic description. In the notation of [nonnormal-type-iii-budget.md](nonnormal-type-iii-budget.md#rational-correction), its normalization is $\mathbb F_3$ with negative section $B$, ruling $F$, and

$$
\nu^*L\equiv dB+(3d+2u)F,
\qquad d=L\nu_*F\ge0,\qquad u=LC_0\ge0.
$$

The same calculation there gives

$$
\nu^*(L+E)\equiv(d-1)B+(3d+2u-5)F.
$$

If both integers $d,u$ were positive, this would be nef on $\mathbb F_3$, hence $L+E$ would be nef on $X$, contradicting (6). Thus

$$
\boxed{d=0\quad\text{or}\quad u=0.}
\tag{10}
$$

An actual ruling component or conductor curve is therefore $L$-null. This does not assert that it defines a separate small contraction or a fibration.

## A strict decrement of movable volume

We use one elementary consequence of the accepted actual nef fan. If $L$ is rational nef and big, $M$ is rational big movable, and $N=L-M$ is a nonzero effective divisor, then

$$
\operatorname{vol}(M)<L^3.
\tag{11}
$$

Indeed, the segment from $L$ to $M$ lies in the rational polyhedral cone generated by the two classes. The finite actual nef cover in [chern-envelope-rational-fan.md](chern-envelope-rational-fan.md) supplies one model on which $L$ and $L-tN$ are both nef for some sufficiently small positive rational $t$. Their difference is still a nonzero effective divisor. If their cubes were equal, volume monotonicity would make the volume constant on the whole nef segment between them, contradicting the strict equality criterion for nef-volume concavity unless they were proportional. Equal cubes would then make them numerically equal, impossible for a nonzero effective difference. Hence $\operatorname{vol}(L-tN)<L^3$, and monotonicity gives (11). The nef-volume equality criterion is the one already used in [strict-chern-exceptional-prime.md](strict-chern-exceptional-prime.md#strict-selection).

## A fixed part supported on one type-II prime

Suppose $|L|=|M|+rE$, where $r\ge1$, $h^0(L)\ge2$, and $E$ is primitive type II with $d\in\{7,8,9\}$. Then $M$ is a nonzero integral movable divisor and is big in the residual case. Put

$$
V=L^3,\qquad W=\operatorname{vol}(M),\qquad k=d-6.
$$

The equal section counts, the nef endpoint formula for $M$, and (11) give

$$
\kappa(M)=m+2(V-W)>m,
\qquad V-W\in\mathbf Z_{>0}.
\tag{12}
$$

Run a strictly $M$-negative program. Expand its weighted intersection data into positive integers $b_i$, and write $S=\sum b_i$ and $A=\sum b_i^3$. Since $c_2(X)M=m+2kr$, one has

$$
S=kr-(V-W),\qquad 0\le S\le kr-1,
\qquad A\le S^3.
\tag{13}
$$

Using (9), direct expansion of $M=L-rE$ gives

$$
M^3=V-d(3rq^2+3r^2q+r^3).
$$

Since $W=M^3+A$, equations (12)–(13) imply

$$
d(3rq^2+3r^2q+r^3)-kr
=A-S
\le(kr-1)^3-(kr-1).
\tag{14}
$$

Discarding the nonnegative terms containing $q$ yields the necessary inequality

$$
(d-k^3)r^3+3k^2r^2-3kr\le0.
\tag{15}
$$

For $d=7$, $k=1$, its left side is $6r^3+3r^2-3r>0$. For $d=8$, $k=2$, it is $12r^2-6r>0$. This excludes both degrees for every $r\ge1$.

For $d=9$ and $r=1$, (13) gives $S\le2$. The restriction table and (14) exclude $q=1/3$ and $q=2/3$, since they would require $A-S>6$. Thus $q=0$, and (14) is the exact equation $A-S=6$. Its only positive-integer list with $S\le2$ is one entry $b_1=2$. Consequently $S=2$, $A=8$, and $V-W=1$. This proves (3), including the fact that precisely one actual negative flop occurs. The description is in terms of the weighted smooth-flop correction and does not assert a particular analytic normal bundle for its original exceptional curve.

## Remaining negative-prime issue

A negative fixed prime selected by Chern minimization lies within two flops of a primitive endpoint having one of the stated numerical triples. Except for the explicit nonnormal cube-one step, the $L+E$-directed flops can preserve the minimizing nef class. The new vertical numerical alternative has no preceding negative flop. Independently, the already primitive degree-seven and degree-eight type-II cases cannot alone support the complete fixed divisor, and a single fixed plane gives the exact exchange (3).

Several negative primes in the fixed part, higher plane multiplicity, type-III endpoints and the nonnormal cube-one exception are not excluded. The conductor bounds leave the additional vertical triple $(-5,-2,-1)$ numerically possible. The short path controls the selected prime, not the number of other primes or the Chern degree contributed by the moving part.

For the [bounded-Chern volume-selector refinement](bounded-chern-volume-selector-fixed-prime.md), the additional condition $\chi(\mathcal O_E)=1$ excludes both exceptional nonnormal numerical triples in (1), so the required degree-seven, degree-eight and plane data are restored. Multiple supports, higher multiplicities, the other numerical triples, and identification with the unrestricted volume minimum remain outside that refinement.
