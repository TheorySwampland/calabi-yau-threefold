# Fixed-prime alternative for a bounded-Chern volume selector

Date: 2026-10-23. Scope corrected: 2026-10-27. Status: geometric refinement of the bounded-Chern selection problem, pending separate mathematical review. The cover supplies an attained minimum volume among integral movable classes of intrinsic Chern degree at most thirty-six, and removing a nonzero fixed part produces an actual negative-Chern prime. A sole fixed prime with either specified triple $(E^3,c_2E,\chi(\mathcal O_E))=(7,-2,1)$ or $(8,-4,1)$ is excluded without primitive exposure. The exhaustive four-triple list and the resulting two reduced-prime exchanges require the endpoint hypothesis of the corrected negative-prime theorem. Vertically nonnormal endpoints outside that hypothesis remain an additional branch. No theorem identifies this constrained selector with the unrestricted movable-volume minimum.

## The selector supplied by the actual cover

Use the strict cover $X^{\dagger}$ and carried divisor $H^{\dagger}$ from [even-scroll-cover-reduction.md](even-scroll-cover-reduction.md). They satisfy

$$
H^{\dagger}\text{ nef and big},\qquad
0\le c_2(X^{\dagger})H^{\dagger}\le36,
$$

and the ample-model morphism of $H^{\dagger}$ is small. Work in the branch where $X^{\dagger}$ has no fibred smooth birational model. Then every nonzero integral movable class occurring below has a big smooth nef endpoint.

For an integral big movable class $D$, let $\kappa(D)$ be its intrinsic Chern value on a nef endpoint, as in [minimal-chern-section-reduction.md](minimal-chern-section-reduction.md). Consider the nonempty set

$$
\mathcal P_{36}
=\{D:\ D\text{ integral, big and movable},\quad 0\le\kappa(D)\le36\}.
\tag{1}
$$

Choose a class of minimum volume in this set, and realize it by an integral nef-big divisor $L$ on a smooth flop model $W$. Write

$$
v=L^3,\qquad m=c_2(W)L=\kappa(L)\le36.
\tag{2}
$$

The choice exists because positive integral movable volumes are positive integers and $H^{\dagger}$ supplies an element of (1). It is a constrained volume minimum, not necessarily the unrestricted minimum of the cover. The positive-Chern minimum, when the positive residual sector is used, is also at most thirty-six; this does not identify the two selectors.

If $h^0(L)\le2$, Riemann–Roch immediately gives $v\le12$, providing a bounded-volume substitute. Assume henceforth that $h^0(L)\ge2$ and that the complete system has nonzero fixed part,

$$
|L|=|M|+N.
\tag{3}
$$

The moving part $M$ is nonzero and integral. The nonfibred hypothesis makes it big.

## What fixed-part removal actually costs

Let $w=\operatorname{vol}(M)$. The [strict movable-volume decrement](negative-chern-prime-short-path.md#a-strict-decrement-of-movable-volume) gives

$$
\Delta=v-w\in\mathbf Z_{>0}.
$$

The complete section spaces of $L$ and $M$ agree. Computing the latter on a smooth nef endpoint and applying Calabi–Yau Riemann–Roch therefore gives

$$
\boxed{\kappa(M)=m+2\Delta.}
\tag{4}
$$

By the constrained minimality of $v$, the new class must leave (1). Thus

$$
\boxed{\kappa(M)\ge38,\qquad
\Delta\ge\frac{38-m}{2}.}
\tag{5}
$$

Moreover $\kappa(M)\le c_2(W)M$, so

$$
c_2(W)N=m-c_2(W)M\le m-38<0.
\tag{6}
$$

Some actual prime in the fixed support consequently has negative Chern degree, without a prime-floor hypothesis. For such a prime $E$, assume when invoking the classification that the chosen $E$-negative program has a primitive endpoint of type II, normal type III, or the full smooth-centre semismooth double-cover conic type of the [corrected negative-prime theorem](negative-chern-prime-short-path.md#result). Under this **endpoint hypothesis**, that theorem restricts its triple to

$$
(E^3,c_2E,\chi(\mathcal O_E))
\in\{(9,-6,1),(8,-4,1),(7,-2,1),(1,-2,0)\}.
\tag{7}
$$

Generic transverse type $A_1$ or $A_2$ alone does not establish this endpoint hypothesis. Without it, the negative prime still exists, but (7) need not be an exhaustive list by the recorded proof. Equation (4) is the precise cost of fixed-part removal independently of that classification. It does not provide an upper bound for that cost when the volume decrement is uncontrolled.

## Anticanonical effectivity without primitive exposure

**Lemma.** A negative-Chern prime with $\chi(\mathcal O_E)=1$ has an effective anticanonical line bundle. Consequently, for every nef $L$ on the same smooth threefold,

$$
LE^2=K_E\cdot L|_E\le0.
\tag{8}
$$

The prime may be singular or nonnormal, and no primitive contraction is assumed.

**Proof.** Such a prime has no movable multiple. Since an effective member $aE$ is supported on a single prime, any second section of $\mathcal O_W(aE)$ would produce a nonzero movable multiple of $E$ after removing the fixed part. Hence

$$
h^0(W,\mathcal O_W(aE))=1\qquad(a\ge1).
$$

The divisor sequence and $H^1(W,\mathcal O_W)=0$ give $h^0(E,\omega_E)=0$. Since $E$ is an integral Gorenstein surface and $\chi(\mathcal O_E)=1$, it follows that $h^1(E,\mathcal O_E)=0$. Adjunction and duality then give $H^1(W,\mathcal O_W(E))=0$.

Now apply the sequence

$$
0\longrightarrow\mathcal O_W(E)
\longrightarrow\mathcal O_W(2E)
\longrightarrow\omega_E^{\otimes2}\longrightarrow0.
$$

The first two section spaces both have dimension one, and the just-computed first cohomology vanishes. Thus $h^0(E,\omega_E^{\otimes2})=0$. Surface duality and Riemann–Roch imply

$$
h^2(E,\omega_E^{-1})=0,\qquad
\chi(E,\omega_E^{-1})=1+E^3>0.
$$

Therefore $h^0(E,\omega_E^{-1})>0$. Its intersection with the nef restriction $L|_E$ is nonnegative, proving (8). $\square$

## One fixed prime with a specified triple

Assume that the whole fixed part is $N=aE$, with $a\ge1$, and that the actual numerical triple of $E$ is $(7,-2,1)$ or $(8,-4,1)$. No exhaustive classification of other negative primes is needed for this section. Put

$$
d=E^3\in\{7,8\},\qquad k=d-6\in\{1,2\},
\qquad c_2(W)E=-2k.
$$

Run the accepted $M$-negative flop program to a nef endpoint. Expand its weighted intersection data into positive integers $b_i$, and set

$$
S=\sum_i b_i,\qquad B=\sum_i b_i^3.
$$

The exact Chern and cubic flop formulas, together with (4), give

$$
S=ka-\Delta,\qquad 0\le S\le ka-1,
\qquad w=(L-aE)^3+B.
\tag{9}
$$

Expanding the final identity yields

$$
B-S=3aL^2E-3a^2LE^2+da^3-ka
\ge da^3-ka,
\tag{10}
$$

using nefness, effectivity of $E$, and (8). On the other hand,

$$
B-S\le S^3-S\le(ka-1)^3-(ka-1).
$$

Thus

$$
(d-k^3)a^3+3k^2a^2-3ka\le0.
\tag{11}
$$

For $(d,k)=(7,1)$ the left side is $6a^3+3a^2-3a>0$; for $(d,k)=(8,2)$ it is $12a^2-6a>0$. This contradiction proves the exclusion for every multiplicity.

The calculation extends the earlier single type-II fixed-prime argument: anticanonical effectivity supplies the missing sign before any primitive exposure. It also excludes any unexposed prime with either displayed numerical triple, including the rational type-III cases in the specified endpoint class. The exclusion itself needs only a nef-big $L$, a nonzero big moving part, and this single fixed support with its stated triple; it does not require Chern minimality. Cube seven or eight alone is not a substitute for the Euler-characteristic and Chern data.

## The two reduced one-prime exchanges

Suppose now that $N=E$ is reduced and that $E$ satisfies the endpoint hypothesis used for (7). A nonnegative-Chern prime would keep $M$ inside the cap by the envelope inequality, contradicting constrained minimality. The two specified cube-seven/eight triples have just been excluded. Under the endpoint hypothesis, the two remaining possibilities in (7) have explicit outcomes.

If $E^3=9$ and $c_2E=-6$, the accepted negative-prime program has no preliminary flop, so $E$ is the primitive exceptional plane. In (9), $k=3$ and $a=1$, hence $S\le2$. Equation (10) becomes

$$
B-S=3L^2E-3LE^2+6\le6.
$$

Both additional terms on the right of the equality are nonnegative, so $L^2E=LE^2=0$. The only positive-integer flop list with $S\le2$ and $B-S=6$ consists of one entry $b_1=2$. Thus $S=2$, $B=8$, and $\Delta=1$.

If instead $(E^3,c_2E,\chi(\mathcal O_E))=(1,-2,0)$, the Chern identity gives $S=1-\Delta$. Therefore $\Delta=1$ and $S=0$: no $M$-negative flop occurs, and $M$ is already nef on this model. The cubic identity gives $L^2E=LE^2$; no anticanonical effectivity is asserted for this irregular nonnormal surface.

In both cases,

$$
\boxed{
\operatorname{vol}(M)=v-1,\qquad
\kappa(M)=m+2.
}
\tag{12}
$$

Since $M$ must exit the cap, $m=36$ and $\kappa(M)=38$. The plane case uses the one weighted-intersection-two flop just described; the cube-one case needs no flop of $M$.

Hence, if $m\le34$, the constrained selector cannot have a reduced one-prime fixed divisor satisfying the endpoint hypothesis. Within that covered class, the unresolved one-prime case requires higher multiplicity on a plane or on the nonnormal cube-one prime. An uncovered negative-prime endpoint is an additional possibility; multiple fixed supports remain separately possible.

## The actual geometric gap in retaining the cap

The original cover's carried divisor has a small ample model, so its squared intersection is positive on every prime on that original nef model. This property does not automatically hold on the nef model of $L$. The path making $L$ nef can cross a flop on which the carried divisor has positive degree. Its strict transform then becomes nonnef; the ordinary mixed cubic and Chern formulas change its displayed intersections by terms involving that positive curve degree. Intrinsic $\kappa(H^{\dagger})\le36$ survives, but it is no longer represented by the same linear Chern functional on that chamber.

Thus intersecting the negative fixed support of $L$ against the original small polarization requires a common nef-model argument, or quantitative control of those actual intervening flop degrees. The bounded Chern value alone does not supply either. Even a common model would still require control of several negative fixed primes and their multiplicities.

The constrained selector has no demonstrated relation to the unrestricted minimum when its complete system has no fixed divisor. A smaller-volume movable class need not occur as a subtractable moving part of $|L|$. Reaching the actual minimum while retaining a fixed Chern cap therefore requires an additional geometric comparison between the two classes, beyond the fixed-part operation analyzed here.

The independent conclusions are the attained cap-constrained selector, the exact cost (4), the existence of a negative fixed prime, and the exclusion of a sole fixed support with either specified cube-seven/eight triple. Under the endpoint hypothesis, the two reduced one-prime exchanges (12) exhaust that covered branch. These results do not provide a uniform-cost iteration to the unrestricted minimum or an absolute volume bound, and the uncovered vertical-nonnormal branch cannot be omitted.

The later [bounded-Chern section-atomic selector](bounded-chern-section-atomic-selector.md) supplies a different sufficient reduction. Pseudoeffective Chern nonnegativity on the original carried model permits an effective-subtraction atom to retain the cap through its own negative flops, without requiring a common nef model. More strongly, the actual cover's invariant section exclusion and its one-dimensional anti-invariant space make its original polarization atomic outside the fibred and movable-volume-at-most-twelve branches. This does not identify either selector with the unrestricted minimum; it supplies section atomicity together with the carried Chern bound, small ample model and birational first map while retaining possible base curves.
