# The full-system bound and source alignment

Date: 2026-10-28. Status: new source-degree bound and exact field-compatibility obstruction, with proofs below, pending separate mathematical review. In the high-volume residual class, the whole contracted-prime budget forces the contracted support to be empty in every Picard rank. Thus the specified one-fewer-point jet field has intrinsic extraction dimension three. More generally, removing represented source primes can only increase extraction support; contracting all primes omitted by a map cannot regularize that map on a new projective target of the same field.

## The full source system bounds every positive-degree prime

Let $X$ be a smooth projective threefold and let $H$ be an integral nef-big divisor satisfying section atomicity:

$$
h^0(X,H-D)\le1
\qquad\text{for every nonzero effective integral divisor }D.
\tag{1}
$$

Put $r=h^0(X,H)$.

**Proposition.** Every prime divisor $D\subset X$ with $H^2D>0$ satisfies

$$
\boxed{H^2D\ge r-3.}
\tag{2}
$$

No normality, rational-singularity, or movability hypothesis on $D$ is needed. This uses the complete source system $|H|$, not the much smaller jet subsystem.

### The surface estimate

For an integral nef-big line bundle $A$ on a smooth projective surface $S$,

$$
\boxed{h^0(S,A)\le A^2+2.}
\tag{3}
$$

If there are at most one section the assertion is immediate. Otherwise resolve the full base ideal, writing $A'=M+F$ with $A'$ the nef pullback, $M$ generated and $F\ge0$. The section spaces of $A$ and $M$ agree.

If $M$ has a two-dimensional image, that image is nondegenerate in $\mathbf P^{h^0(A)-1}$, so its degree is at least $h^0(A)-2$. The actual map degree is positive and

$$
h^0(A)-2\le M^2\le(A')^2=A^2.
$$

The second inequality follows from $(A'-M)(A'+M)\ge0$ because $F$ is effective and $A'+M$ is nef.

If the image is a curve, its connected Stein factorization gives $M=g^*L$, with $L$ a positive-degree line bundle on a smooth curve. Let $b=\deg L$ and let $G$ be a general integral fibre. The integer $A'G$ is positive: if it were zero, the Hodge index theorem with $(A')^2>0$ and $G^2=0$ would make the nonzero effective fibre numerically trivial. Hence

$$
h^0(A)=h^0(L)\le b+1
\le b(A'G)+1=A'M+1\le A^2+1.
$$

This proves (3) in both cases.

### Restriction to the actual prime

Resolve the normalization of $D$, obtaining $\nu:S\to D$. The pullback $A=\nu^*(H|_D)$ is integral and nef, with $A^2=H^2D>0$, hence big. Restriction, normalization, and pullback give

$$
r-1\le h^0(D,H|_D)\le h^0(S,A)\le H^2D+2.
$$

The first inequality is (1), and the middle inequality is valid even for nonnormal $D$. This proves (2).

## The whole contracted support vanishes in the large-volume remainder

Now let $X$ be a smooth strict projective Calabi–Yau threefold outside the fibred smooth-flop bounded sector, and let $H$ be its actual nef minimum movable-volume selector. Write

$$
V=H^3,
\qquad c=c_2(X)H,
\qquad r=\frac{2V+c}{12}.
$$

Use the precise actual one-fewer-point full jet system of [contracted-source-prime.md](contracted-source-prime.md#the-actual-system). Thus

$$
V\ge73^{12},\quad m=\lfloor V^{1/4}\rfloor,\quad
N'=\left\lfloor\frac{V-36}{m(m+1)(m+2)}\right\rfloor-1.
\tag{4}
$$

In its three-dimensional-image branch, a finite linear projection gives a generically finite map $\phi:X\dashrightarrow\mathbf P^3$. The companion theorem supplies the actual Jacobian-weighted contracted source divisor

$$
R_{\rm ctr}=\sum_D a_DD,
\qquad a_D=r_DA_{\mathbf P^3}(v_D)-1\ge1,
$$

and proves

$$
H^2R_{\rm ctr}<23V^{3/4}.
\tag{5}
$$

Its proof includes all residual base loci and nonnormal source primes. The point count in (4), rather than the unchanged reserve-36 count, is essential to that established estimate.

**Theorem.** Outside the inherited Hodge-sum-at-most-$42$ alternative, the map in (4) contracts no genuine source prime, in every Picard rank.

**Proof.** The established [small ample-model theorem](nef-model-hodge-transfer.md#result) says that the ample contraction of $H$ is small once $V\ge168^4$ in this residual class. Thus $H^2D>0$ for every prime divisor: the image of a prime under that contraction is again a surface, of positive degree for the descended ample Cartier class.

If $R_{\rm ctr}\ne0$, choose a component $D$. Since $H$ is nef and $a_D\ge1$, Proposition (2) gives

$$
H^2R_{\rm ctr}\ge H^2D\ge r-3
\ge\frac V6-3.
\tag{6}
$$

For $V\ge139^4$, one has $V/6-3>23V^{3/4}$. Both this threshold and $168^4$ are below the threshold in (4). Equations (5) and (6) contradict each other. Hence $R_{\rm ctr}=0$. $\square$

The moving degree is below $5V^{3/4}<V$, so the finite normalization of $\mathbf P^3$ retains an extracted prime by [the section-ring transfer argument](normal-selector-feedback.md#the-target-repair-requirement). Its reduced extraction image $E_{\mathbf P^3}$ is therefore nonzero and big. Absence of contracted source primes makes the target source-saturated. The intrinsic support theorem now yields

$$
\boxed{\kappa_{\rm exc}(X/\mathbf C(\mathbf P^3))=3}
\tag{7}
$$

on every smooth birational target of this same lower field.

Thus the sector in which this specified actual jet map contracts a genuine source prime is uniformly Hodge bounded: it either lies in the already bounded alternatives or has minimum volume below $73^{12}$. The new conclusion extends the earlier Picard-one exclusion to arbitrary Picard rank. It does not bound the remaining sources with (7).

## Exact change of extraction support under source contraction

There is a second issue even when a contracted support is present at smaller volume or for another map. Fix a finite inclusion $K\subset F=\mathbf C(X)$. Let $Y$ be a normal projective birational model of $X$ such that every prime on $Y$ is represented by a prime on $X$. In other words, $X\dashrightarrow Y$ extracts no prime. Let $\mathcal C$ be the finite set of source primes removed by this map.

For each smooth projective target model $S$ of $K$, the finite normalization $Z_S$ in $F$ is independent of whether the source is called $X$ or $Y$. Define $E_X(S)$ and $E_Y(S)$ by the respective sets of represented prime valuations. Then the exact reduced-support formula is

$$
\boxed{
E_Y(S)=E_X(S)\cup
\left\{B\subset S:\text{ an extension of }\operatorname{ord}_B
\text{ is a prime in }\mathcal C\right\}.
}
\tag{8}
$$

Indeed, a prime of $Z_S$ ceases to be represented precisely when it was a prime of $X$ belonging to $\mathcal C$. All formerly exceptional primes remain exceptional. Therefore

$$
\boxed{\kappa_{\rm exc}(Y/K)\ge\kappa_{\rm exc}(X/K).}
\tag{9}
$$

For a normal projective source, the intrinsic minimum is defined using smooth target models exactly as before. The target-saturation proof uses only the represented valuation set and the prime-divisor test for rational sections; source smoothness is not needed for this comparison.

Call a restricted target valuation fully represented over $X$ when all of its extensions to $F$ are prime divisors on $X$. Such a valuation remains fully represented over $Y$ if and only if **every** prime in that extension block remains on $Y$. Removing just one of those primes destroys that target-repair valuation.

Conversely, if the restricted valuation of every removed source prime already had an exceptional extension over $X$, then each new term in (8) was already present in $E_X(S)$. Hence

$$
E_Y(S)=E_X(S)\qquad\text{for every smooth target }S.
\tag{10}
$$

This is an exact compatibility test for an individual established source-prime contraction. It does not assert simultaneous contractibility of several primes. Strict growth of support in (8) also does not by itself imply strict growth of Iitaka dimension.

For a crepant contraction, the canonical discrepancies remain unchanged. Consequently its canonical norm sub-boundary remains unchanged as a valuation formula even when (8) enlarges the full extraction support. The loss of a represented sheet is therefore invisible to norm coefficients alone.

## Why wholesale source contraction cannot align the same field

Suppose an actual map $X\dashrightarrow\mathbf P^3$ has nonzero extraction support and let $\mathcal R$ be all its genuine contracted source primes. Assume a normal projective nonextracting source model $Y$ removes every member of $\mathcal R$, perhaps together with other source primes.

Every remaining prime of $Y$ then has a divisorial centre on $\mathbf P^3$. That target is source-saturated for $Y$. Equation (8) retains its original nonzero extraction support, and every nonzero effective divisor on $\mathbf P^3$ is big. Thus

$$
\kappa_{\rm exc}(Y/K)=3.
\tag{11}
$$

Such $Y$ admits no generically finite **morphism** to any normal projective model $S_0$ of the same lower field $K$. To prove this, suppose one exists and factor it as

$$
Y\longrightarrow Z_0\longrightarrow S_0,
$$

with the second map finite and $Z_0$ normal. The first is birational, so every prime on $Z_0$ is represented on $Y$. On a smooth resolution $S'\to S_0$, every possible extraction-image component is consequently exceptional over $S_0$. A rational function with poles only on that exceptional support descends to a regular function on the normal projective $S_0$, and is constant. Its support therefore has Iitaka dimension zero, contradicting (11).

This obstruction assumes neither smoothness of $Y$ nor a Cartier index. It applies even if a simultaneous projective crepant contraction of the full support could be constructed. Such a contraction removes the source valuations needed for target repair; it cannot turn the selected field inclusion into a morphism by changing its projective target alone.

## The Cartier correction has no automatic volume gain

For clarity, consider an actual projective birational morphism $f:X_1\to Y$ and an integral nef-big Cartier divisor $H_1$ on the smooth source. Suppose $B=f_*H_1$ is $\mathbf Q$-Cartier. The exceptional divisor

$$
E=f^*B-H_1
$$

is effective: its negative is exceptional and $f$-nef, so the negativity lemma applies. Hence

$$
\operatorname{vol}_Y(B)=\operatorname{vol}_{X_1}(f^*B)
\ge\operatorname{vol}_{X_1}(H_1).
\tag{12}
$$

If $rB$ is an actual Cartier multiple, its pullback is integral but has volume at least $r^3\operatorname{vol}(H_1)$. Thus pushforward and Cartier correction of this particular nef source class do not create a smaller selector. This statement does not concern a genuinely different lower field or a separately constructed rounded integral class on a different crepant source; those require their own comparison.

## Outcome

The whole-support budget now has a stronger consequence than individual rigidity: combined with the complete-system surface estimate and the established small ample model, it excludes every contracted source prime in the high-volume residual jet construction, at arbitrary Picard rank. There is therefore no nonempty support there for a simultaneous source-contraction strategy to use.

For other maps, formulas (8)–(11) give the exact sheet-compatibility obstruction and identify the contractions that preserve every extraction support. They do not construct a simultaneous contraction, control an unspecified index, or produce a smaller integral source class. A new lower field, a different actual divisor, or a direct Hodge bound remains necessary for the unrestricted problem.
