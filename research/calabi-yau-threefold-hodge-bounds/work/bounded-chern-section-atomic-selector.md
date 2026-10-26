# A bounded-Chern section-atomic selector

Date: 2026-10-25. Scope update: 2026-10-27. Status: geometric reduction, pending separate mathematical review. The actual even-scroll cover's original polarization is section-atomic outside the accepted fibred and bounded-volume branches: every failure produces a movable pencil of volume at most twelve on a nef endpoint. This retains its involution, small ample model, birational first map, and Chern pairing at most thirty-six, independently of the Type III source correction. Separately, assumed pseudoeffective Chern nonnegativity gives a general cap-preserving atomic selector after at most eighteen flops; the old $V>8751$ derivation of that assumption requires the corrected negative-prime endpoint coverage. That selector is small above volume 138 and birational above volume 2197. Neither argument requires an unrestricted minimum on the cover.

## The actual cover is atomic outside a bounded branch

Let $U=X^{\dagger}$ and $L=H^{\dagger}$ be the [actual even-scroll cover](even-scroll-cover-reduction.md), throughout its existing range $V\ge730$. The [birational-polarization theorem](even-cover-birational-polarization.md) gives

$$
H^0(U,L)=H^0(X,H)\oplus\mathbf C z,
\tag{A1}
$$

where the first summand is invariant and $z$ is anti-invariant. Then

$$
\boxed{h^0(U,L-S)\le2\quad\text{for every prime }S\subset U.}
\tag{A2}
$$

Indeed, let $F\subset X$ be the strict transform of the prime $\nu(S)\subset Z$. An invariant section vanishing along $S$ comes from a section of $H$ vanishing along $F$: this is checked at the generic point of the prime, where the finite cover is étale and the original divisorial contraction is an isomorphism. Thus the intersection of $H^0(U,L-S)$ with the invariant summand injects into $H^0(X,H-F)$, which has dimension at most one by the original source's minimum-selector section exclusion. Projection to the one-dimensional anti-invariant summand in (A1) has image of dimension at most one as well. This proves (A2), even when $S$ itself is not invariant.

If $|L|$ is not atomic, some nonzero effective divisor is common to two independent sections. Choose a prime component $S$ of it. Equation (A2) forces $h^0(L-S)=2$. Remove the full fixed divisor of $|L-S|$ and denote its nonzero integral moving part by $M$. Then $h^0(M)=2$.

Take a smooth nef endpoint $M'$ of this movable class. If it is nonbig, accepted semiampleness gives a fibred smooth birational model. If it is big, nef-big vanishing and Calabi–Yau Riemann–Roch give

$$
2(M')^3+c_2M'=12h^0(M')=24,
\qquad c_2M'\ge0.
\tag{A3}
$$

Consequently $\operatorname{vol}(M)=(M')^3\le12$, placing $U$ in the accepted bounded-volume Hodge class. Therefore

$$
\boxed{
\text{outside the fibred and volume-at-most-twelve branches,}
\quad h^0(U,L-G)\le1\text{ for every }G>0.
}
\tag{A4}
$$

This deduction does not require pseudoeffective Chern nonnegativity, the threshold $V>8751$, or preservation of the carried nef class through the pencil's flop program. In the residual branch it changes neither $U$ nor $L$. In particular the existing involution, exactly one anti-invariant section, birational first complete map, small full-ring model, and Chern pairing in $\{4,8,\ldots,36\}$ are all retained. Atomicity strengthens its prime-degree floor to $L^2S\ge h^0(U,L)-3=r-2$.

## A general cap-preserving selector

Retain the [actual even-scroll cover](even-scroll-cover-reduction.md)

$$
U=X^{\dagger},\qquad L=H^{\dagger},\qquad
L^3=2V,\qquad m=c_2(U)L\le36.
\tag{1}
$$

Its full-ring ample model is small, $e(U)\equiv2\pmod4$, and every prime has $L^2$-degree at least $r-3$. For this general construction, assume pseudoeffective Chern nonnegativity:

$$
c_2(U)D\ge0\qquad
\bigl(D\in\overline{\operatorname{Eff}}^{\,1}(U)\bigr).
\tag{2}
$$

The [corrected negative-prime degree theorem](small-polarization-negative-prime-degree-bound.md) supplies (2) when $V>8751$ and its endpoint condition covers every negative-Chern prime on this carried model. Under the same covering condition, $m=4,8$ already give (2) throughout $V\ge730$. The threshold alone does not exclude an arbitrary uncovered vertically nonnormal endpoint. The construction below applies whenever (2) is independently available; the leading eigenspace proof of (A4) does not require it.

More generally, the effective-subtraction construction below only needs a smooth strict Calabi–Yau threefold with no fibred smooth birational model, an integral nef-big $L$ with small ample model and $h^0(L)\ge2$, Chern degree at most thirty-six, and (2). In that setting its volume conclusion reads $v\le L^3$. The Euler-characteristic hypothesis is used later only to exclude a zero Chern pairing on a small endpoint.

If $U$ has a fibred smooth birational model, its accepted boundedness and the Hodge transfer to $X$ apply. Otherwise there is a smooth flop model $W$ and an integral nef-big divisor $A$ satisfying

$$
\boxed{
\begin{gathered}
v:=A^3\le2V,\qquad
0\le c:=c_2(W)A\le m\le36,\qquad h^0(W,A)\ge2,\\
h^0(W,A-G)\le1
\quad\text{for every nonzero effective divisor }G.
\end{gathered}}
\tag{3}
$$

The model $W$ is reached from $U$ by at most eighteen strictly negative flops for the selected class. Put $s=h^0(W,A)=(2v+c)/12$. Then

$$
\boxed{
v>\frac72c+12\ \Longrightarrow\
\text{the full-ring ample model of }A\text{ is small},
}
\tag{4}
$$

and

$$
\boxed{v\ge2198\ \Longrightarrow\ |A|\text{ is birational}.}
\tag{5}
$$

Consequently, after removing the accepted fibred and bounded-volume branches, the even-scroll branch admits a smooth strict Calabi–Yau representative with a section-atomic, birational nef-big polarization of Chern degree in $\{2,4,\ldots,36\}$ and a small ample model. Its volume is still not bounded.

## Persistence under null flops

Let $U'$ be obtained from $U$ by a finite sequence of $L$-null flops, and write $L'$ for its transform. The full section ring is unchanged, and $L'$ is nef with the same small ample model. The smooth flop formulas give

$$
(L')^3=L^3,\qquad
c_2(U')L'=m,\qquad
(L')^2E'=L^2E
\tag{6}
$$

for every corresponding prime pair $E,E'$. The Euler characteristic is unchanged as well. Thus the inherited degree floor and the hypotheses of the negative-prime theorem persist. Under (2)'s stated numerical hypotheses,

$$
\boxed{c_2(U')\ge0
\text{ on }\overline{\operatorname{Eff}}^{\,1}(U').}
\tag{7}
$$

The Chern functionals on $U$ and $U'$ need not be equal on the entire divisor lattice. Equation (7) is proved separately on each model by the same degree theorem.

There is a useful fixed-part consequence on each of these models. In the nonfibred branch, every integral nef-big divisor $B$ with $h^0(B)\ge2$ has no fixed divisor. Indeed, suppose $|B|=|M|+N$ with $N>0$. The nonzero moving part $M$ is big. The [strict movable-volume decrement](negative-chern-prime-short-path.md#a-strict-decrement-of-movable-volume) gives $\Delta=B^3-\operatorname{vol}(M)>0$, while preservation of sections and Riemann–Roch give

$$
\kappa(M)=c_2B+2\Delta>c_2B.
\tag{8}
$$

But Chern decrease to a nef endpoint and (7) give

$$
\kappa(M)\le c_2M=c_2B-c_2N\le c_2B,
\tag{9}
$$

a contradiction. This statement does not require $B$ itself to have bounded Chern degree.

## Selection by effective subtraction

The selection in (3) does not need its final nef model to be reached only by $L$-null flops.

On the original $U$, consider integral line bundles $D$ satisfying

$$
h^0(U,D)\ge2,\qquad
L-D\text{ has an effective representative}.
\tag{10}
$$

The set is nonempty because it contains $L$. Smallness of the ample model of $L$ implies $L^2G>0$ for every nonzero effective divisor $G$. In particular, the integers $L^2D$ in (10) are positive. Choose $D$ minimizing this integer.

For any nonzero effective $G$, if $h^0(D-G)\ge2$, then $D-G$ also satisfies (10), since

$$
L-(D-G)=(L-D)+G
$$

is effective. Its $L^2$-degree is strictly smaller, contradicting the choice. Therefore

$$
\boxed{h^0(U,D-G)\le1\quad(G>0).}
\tag{11}
$$

This is precisely [section atomicity](section-atomicity-deformation-transport.md#the-section-condition): every pencil in the complete system has no common divisorial component. It also implies that $|D|$ has no fixed divisor, because $h^0(D)\ge2$.

The class $D$ is nonzero and movable. In the present nonfibred smooth-birational class, its nef endpoint is big. Since $L-D$ is effective, (2) gives

$$
0\le c_2(U)D\le c_2(U)L=m.
\tag{12}
$$

The [Chern-bounded nef-trace theorem](small-wall-nef-trace-production.md#integral-descent-and-the-finite-certificate) now makes $D$ nef by at most $\lfloor m/2\rfloor\le18$ strictly $D$-negative smooth projective flops. Write $A$ for its endpoint on $W$. Chern pairing decreases along this program, so $0\le c_2(W)A\le m$.

Flops preserve sections and the correspondence of all prime divisors. Thus (11) holds for $A$ and every effective divisor on $W$, including those not encountered by the program. Finally, effectivity of $L-D$ and monotonicity of volume give

$$
v=\operatorname{vol}(D)\le\operatorname{vol}(L)=2V.
\tag{13}
$$

This proves (3). In particular, no nonnegativity assertion for the entire pseudoeffective cone of the final $W$ was needed. The cap was retained on the initial effective subtraction and then decreased along the actual negative flops.

## Small ample model

The [positive-prime restriction argument](minimum-selector-positive-prime-degree.md#restriction-to-an-arbitrary-prime) uses only section atomicity, nefness, and Riemann–Roch once (11) is available. Therefore

$$
A^2G>0\quad\Longrightarrow\quad A^2G\ge s-3.
\tag{14}
$$

For $s\ge3$, the same restriction argument excludes a prime mapping to a point under the full-ring ample model $f:W\to Z$, with $A=f^*B$ and $B$ ample Cartier. Every prime mapping to a curve $\Gamma$ gives

$$
B\Gamma\ge s-2.
\tag{15}
$$

If there is an exceptional prime over a curve, the [orbifold Chern localization formula](minimum-selector-exceptional-curve-rank.md#localization-in-the-required-generality) supplies charge at least $3/2$. Hence

$$
c\ge\frac32(s-2)
=\frac v4+\frac c8-3,
\qquad
v\le\frac72c+12.
\tag{16}
$$

When $v>138$, one has $s\ge3$ and the inequality in (16) is impossible because $c\le36$. No exceptional prime remains, proving (4). The full-ring model is then terminal Gorenstein with only isolated cDV singularities.

In this small-model range, $c=0$ is also impossible. The [small-contraction zero-Chern lemma](even-cover-positive-chern.md#small-contraction-lemma) would give $e(W)=0$, whereas smooth flops preserve $e(W)=e(U)\equiv2\pmod4$. Riemann–Roch gives evenness of $c$, but the selected $A$ need not be involution invariant, so divisibility by four is not asserted.

## Covering-curve bound from atomicity

Here is the modification needed to obtain birationality without an actual volume minimum. Let $(W,A)$ satisfy (3) in a nonfibred smooth-birational class, and put

$$
\delta=s-3=\frac v6+\frac c{12}-3.
\tag{17}
$$

Assume $\delta>0$. If an algebraic family of integral curves covers $W$ and its general member has $A$-degree $e$, then

$$
\boxed{
v^{1/3}\le
\max\left\{3e,\ 2e+\frac v\delta\right\}.
}
\tag{18}
$$

Use the accepted good normalization family and section-multiplicity propagation from [the minimum-volume birationality proof](minimum-volume-birationality.md#covering-curves-and-the-quotient-obstruction). The quotient obstruction is unchanged: a positive-dimensional rational quotient constant on a general covering curve would give a nonzero movable divisor of degree zero on that curve. Such a divisor is big in the nonfibred branch, which is impossible on a general covering curve.

In the quasi-finite evaluation case, three-link propagation gives normalized section multiplicity at most $3e$. A horizontal exceptional divisor mapping to a point gives the stronger bound $2e$. These steps use no minimum-volume inequality.

In the remaining case, a horizontal exceptional divisor maps to a curve. The accepted construction produces a moving family of prime surfaces $S_b$ through general points. If $u$ is the order at a general starting point of a section of $kA$, two-link propagation gives multiplicity at least

$$
a_0=u-2ke
$$

along $S_b$, when this is positive. The integral class of $S_b$ is movable and hence big. Therefore $A^2S_b>0$, and atomicity supplies $A^2S_b\ge\delta$ by (14). Effectivity and nefness give

$$
0\le kv-a_0A^2S_b\le kv-a_0\delta,
\qquad
u\le k\left(2e+\frac v\delta\right).
\tag{19}
$$

This replaces exactly the use of $A^2S_b\ge v$ in the actual-minimum argument. The asymptotic jet count gives normalized multiplicity at least $v^{1/3}$, proving (18).

For $v\ge126$, nonnegativity of $c$ yields $\delta\ge v/7$. Thus a covering family with $e\le3$ would force

$$
v^{1/3}\le\max\{9,6+7\}=13,
\qquad
v\le2197.
\tag{20}
$$

Consequently no such family exists when $v\ge2198$.

## Separation of points

Assume $v\ge2198$. The bounded-Chow construction in [the common-open-set argument](minimum-volume-birationality.md#a-common-open-set-avoiding-small-curves), using a big decomposition of $A$ and (20), gives a nonempty Zariski open set through whose points every integral curve has $A$-degree at least four. One open set works for every pair of its points.

By (4), the full ample model is small, so every prime has positive $A^2$-degree. Equations (14) and (17) give

$$
A^2G\ge\delta\ge v/8
$$

for every prime $G$; the last inequality already holds for $v\ge72$.

Apply [Fujita, Theorem 2.7 and conditions NA1–NA2](https://arxiv.org/pdf/alg-geom/9411001#page=5), with adjoint difference equal to $A$ and parameters

$$
d_1=4,\qquad d_2=v/8,\qquad d_3=v.
\tag{21}
$$

These are exactly the parameters of the [even-cover point-separation calculation](even-cover-birational-polarization.md#point-separation), with its symbol $V$ replaced by $v/2$. Its two strict numerical conditions become

$$
91v>27648,\qquad 37v>13824.
\tag{22}
$$

Both hold throughout $v\ge2198$. The complete system $|A|$ therefore separates every two distinct points of the common open set, proving (5).

## Bounded branch and remaining scope

If the constructed $v\le2197$, the integral big movable volume bound gives the accepted [birational and Hodge-bounded saturation](movable-volume-saturation.md#result). If the original source has $V\le8751$, its own integral minimum volume already gives such a bounded branch. The separately bounded fibred branch is also preserved through the [Hodge transfer](even-scroll-cover-reduction.md#euler-parity-and-hodge-transfer).

Under its explicit assumption (2), the general construction gives an actual smooth representative and a polarization satisfying all of (3)–(5), with $v\ge2198$ and $2\le c\le36$, outside its bounded branches. For the actual even-scroll cover, the independent (A4) is stronger: it retains the original $L$ and all its equivariant data throughout $V\ge730$, outside the fibred and volume-at-most-twelve branches. Its birationality and smallness already hold by the original cover theorems, so this special conclusion needs neither (2) nor $v\ge2198$. In either construction, atomicity excludes every nonzero rank-at-most-four quadratic relation by the factorization argument in [section atomicity and deformation transport](section-atomicity-deformation-transport.md#low-rank-relation-transport).

No claim identifies $v$ with the unrestricted movable-volume minimum. The complete system can still have a base curve, and a small ample model can still have isolated singularities. The reduction supplies bounded Chern degree, section atomicity, a birational first map, and a small full-ring model simultaneously; it does not yet bound the remaining volume or Hodge numbers.

For the actual even cover, [near-high-Chern quadratic freeness](near-high-chern-quadratic-freeness.md) now proves that $|2L|$ is free for every allowed carried Chern pairing, without assuming finite base for $|L|$. Its degree-one base is finite on the ample model when $c_2(U)L\ge24$, finite on the smooth cover when $c_2(U)L\ge28$, and empty for pairings 32 and 36. The possible positive-dimensional base on the ample model is consequently confined to pairings $4,8,12,16,20$. Atomicity also drives the independent [eigenquadric exclusion of a normal anti-divisor](atomic-eigenquadric-lifting.md); neither result supplies the remaining unrestricted Hodge bound.
