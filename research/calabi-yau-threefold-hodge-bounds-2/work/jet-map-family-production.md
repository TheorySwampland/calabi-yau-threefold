# A high jet map family with unavoidable extraction

Date: 2026-10-28. Status: actual family construction and a structural obstruction, with derivation below, pending separate mathematical review. The family varies points and sections of a fixed smooth Calabi–Yau source. Every member has big intrinsic extraction support and a noncanonical normal-closure normalization over the original source. Thus making these high-jet systems into finite maps on their point blowups does not produce the favorable map required by the current boundedness route.

This conclusion applies to a specific nonempty family constructed below. It does not exclude the original six-section high-jet maps with their extra base and nonfinite geometry, nor another rational subfield of the same source.

## A finite map from an extracting smooth source

Let $X$ be a smooth strict projective Calabi–Yau threefold. Suppose

$$
W\xrightarrow{a}X,
\qquad h:W\longrightarrow S
\tag{1}
$$

are morphisms, where $W$ is smooth projective, $a$ is birational and has at least one exceptional prime divisor, and $h$ is finite and surjective. Suppose $S$ is smooth projective with $\rho(S)=1$.

Put $F=\mathbf C(X)=\mathbf C(W)$ and $K=\mathbf C(S)$. Then

$$
\boxed{\kappa_{\rm exc}(X/K)=3.}
\tag{2}
$$

If $S$ is rationally connected, the normal closure $L/K$ is of general type, and

$$
\boxed{\operatorname{Norm}_L(X)\text{ is not canonical}.}
\tag{3}
$$

The extension $F/K$ is necessarily non-Galois. No minimality assumption on its degree is used.

### Proof

Every prime divisor $D\subset X$ has a strict transform on $W$, whose image under the finite map $h$ is a prime divisor of $S$. Thus the rational map $X\dashrightarrow S$ is already source-saturated in the sense of [extraction-production.md](extraction-production.md#source-divisor-saturation).

An $a$-exceptional prime $E$ also has a divisorial image $B=h(E)$ on $S$. Hence the reduced extraction support $E_S$ is nonzero. Every nonzero effective divisor on a smooth Picard-one projective variety is big. The source-saturation theorem therefore gives (2), and proves that no smooth birational target model of the same field can make its extraction support nonbig.

There is a direct source interpretation. Since $B$ is ample, the effective divisor $h^*B$ is ample on $W$. Its pushforward

$$
P=a_*h^*B
\tag{4}
$$

is big on $X$. Every prime in its support is a represented source sheet above the same target valuation as the exceptional sheet $E$. Thus

$$
\operatorname{Supp}P\subseteq D_{\rm mix},
$$

and the full mixed-sheet divisor is big. This agrees with the intrinsic identity $\kappa_{\rm exc}=\kappa(D_{\rm mix})$ from [big-extraction-geometry.md](big-extraction-geometry.md#the-source-boundary-theorem).

The comparison with the normal closure gives $\kappa(L)\ge\kappa_{\rm exc}=3$. If its normalization over the original $X$ were canonical, the general-type construction in [cubic-residual-bound.md](cubic-residual-bound.md#canonical-rings-and-the-quotient-by-the-source-stabilizer) would give a projective nonextracting canonical $K$-trivial model of $F$ finite over a model of $K$. Resolving the latter would leave only exceptional extraction support, of Iitaka dimension zero. This contradicts (2). The cited construction is the general bounded-degree theorem despite that note's historical cubic filename; this contradiction uses its nonextracting model argument and needs no numerical degree bound.

Finally, a Galois subfield has no mixture of represented and exceptional sheets: its birational group preserves the prime divisors of the smooth Calabi–Yau source. The same source-boundary theorem gives $\kappa_{\rm exc}=0$ in that case. This contradicts (2) and proves the last assertion. $\square$

The hypotheses concern the original source $X$. The finite cover has smooth source $W$, but $K_W$ has its exceptional zero divisor. Smoothness of $W$ does not erase that divisor when the normal closure is normalized back over $X$.

## Producing a nonempty sublinear degree family

Now let $H$ be an **ample** representative of the minimum positive integral movable volume in the nonfibred class, and put $V=H^3$. This includes the ample Picard-one residual branch. Assume $V\ge20^4$ and use the actual point configuration supplied by [minimum-degree-production.md](minimum-degree-production.md#producing-the-nef-comparison-class):

$$
m=\lfloor V^{1/4}\rfloor\ge20,
\qquad D_m=m(m+1)(m+2),
\qquad N=\left\lfloor\frac{V-36}{D_m}\right\rfloor.
\tag{5}
$$

For $N$ very general distinct points, the proved Seshadri estimate gives

$$
\epsilon(H;p_1,\ldots,p_N)\ge m-2.
\tag{6}
$$

That estimate uses the inherited minimum-selector covering-curve theorem and the stated Ein–Küchle–Lazarsfeld and Küchle inputs. It is used here in its established scope, not rederived from a jet count.

Blow up the points and set

$$
a:W=\operatorname{Bl}_{p_1,\ldots,p_N}X\longrightarrow X,
\qquad k=m-5,
\qquad D=a^*H-k\sum_iE_i.
\tag{7}
$$

The three-order reserve is deliberate. Since $K_W=2\sum E_i$,

$$
D-K_W=a^*H-(m-3)\sum_iE_i.
\tag{8}
$$

Both coefficients $m-5$ and $m-3$ are strictly below (6). Since $H$ is ample, both $D$ and $D-K_W$ are ample. This is the point at which the present construction uses ampleness rather than only nefness of the original selector.

### A uniform very ample multiple

The effective basepoint-free theorem gives $B=1536D$ globally generated, using dimension three and $D-K_W$ ample. The precise version and constant are [Fujino, Theorem 1.1 and Remark 1.2](https://www.math.kyoto-u.ac.jp/~fujino/effective6.pdf), already used in [global-boundedness.md](global-boundedness.md#normal-generation-after-a-fixed-multiple).

For $j=1,2,3$, the divisor $jB-K_W$ is ample, so Kodaira vanishing makes $\mathcal O_W$ $4$-regular with respect to the ample generated $B$. The multiplication argument in the linked note applies without requiring $K_W=0$: the fourth Veronese of its section ring is generated in degree one. Consequently

$$
\boxed{A=6144D\text{ is very ample and normally generated}.}
\tag{9}
$$

Write $q=6144$. Four general sections of $A$ have no common zero and give

$$
h:W\longrightarrow\mathbf P^3.
$$

The map is finite: a positive-dimensional fibre would contain a curve on which the ample pullback $A=h^*\mathcal O(1)$ has degree zero. Its degree is exactly

$$
\boxed{e=A^3=q^3\bigl(V-Nk^3\bigr).}
\tag{10}
$$

### The degree remains sublinear

Put $x=V^{1/4}$. From $N\ge(V-36)/D_m-1$,

$$
\frac{V-Nk^3}{x^3}
\le
x\frac{D_m-k^3}{D_m}
+
\frac{k^3}{x^3}\left(1+\frac{36}{D_m}\right).
$$

Here

$$
D_m-(m-5)^3=18m^2-73m+125\le18m^2,
\quad x<m+1,
\quad k<x.
$$

Therefore

$$
\begin{aligned}
\frac{V-Nk^3}{x^3}
&\le\frac{18m}{m+2}+1+\frac{36}{D_m}\\
&=19-\frac{36}{m+2}+\frac{36}{D_m}<19.
\end{aligned}
$$

Combining this with (10) yields the actual degree estimate

$$
\boxed{e<19\cdot6144^3 V^{3/4}.}
\tag{11}
$$

The constant is intentionally coarse. The earlier six-section construction has the sharper $10V^{3/4}$ bound. The extra feature supplied here is a finite morphism from a smooth point blowup, permitting complete control of what this attempted regularization does to extraction.

## Varying the points and sections

The construction forms an actual nonempty parameter family. Start with the smooth configuration space of $N$ ordered distinct points of $X$ and its relative point blowup. The conditions that $D$ and $D-K_W$ be ample are open. They hold at the very general configurations from (6), so they hold on a nonempty open set of configurations.

Over that open set, the same uniform multiple (9) is very ample on every fibre. Higher cohomology vanishes because $A-K_W$ is ample, so the spaces of sections form a vector bundle after the usual shrinking. The locus of ordered quadruples of sections with no common zero is open and nonempty. On it, the evaluation maps give the actual finite morphisms $h$ above. The cube in (10) is constant as the points and sections vary.

No assertion that arbitrary branch sections lift is involved: the parameters are points on $X$ and actual global sections on their blowups. Nor is a simultaneous smoothing of an extracting intermediate normalization being assumed. Every blown-up source is already smooth, but it is not the original $K$-trivial source.

For every member of this open family, (1) has $S=\mathbf P^3$ and a nonempty exceptional divisor. Hence the structural theorem applies to **every** member:

$$
\boxed{\kappa_{\rm exc}=3,\qquad
\kappa(L)=3,\qquad
\operatorname{Norm}_L(X)\text{ noncanonical}.}
\tag{12}
$$

The favorable canonical-normalization locus is therefore empty inside this actual finite-projection family, even though its degree is sublinear in the selected volume and its points and sections vary freely in a nonempty open set.

## The represented divisor forced by each selected point

Let $E_i\simeq\mathbf P^2$ be one exceptional plane and let $B_i=h(E_i)\subset\mathbf P^3$ be its surface image. Since $h$ is finite, $B_i$ is a divisor. Its pullback contains the exceptional sheet $E_i$. The effective source divisor

$$
P_i=a_*h^*B_i
\tag{13}
$$

has support contained in the intrinsic mixed-sheet divisor. Indeed, each surviving prime above $B_i$ shares its restricted valuation with the exceptional extension $E_i$.

Writing $d_i=\deg B_i>0$, the actual polarization gives

$$
\boxed{P_i\sim qd_iH.}
\tag{14}
$$

The exceptional terms disappear under pushforward. Thus $P_i$ is big, and even numerically ample, on the original source. Purely exceptional sheets cannot account for this pullback: its pushforward has a positive ample class. Formula (14) supplies the source-geometric reason for (12), not just the Picard-one observation on the target.

## Generic branch certificate

For a general finite projection, its codimension-one branch is simple. The companion [jet-projection-branch-defect.md](jet-projection-branch-defect.md) derives the corresponding explicit defect over the selected points. If $D_{\rm br}$ is the reduced target branch, $d=\deg D_{\rm br}$, and $R_h$ is the ramification divisor, then

$$
d=R_hA^2=4e+2N(qk)^2.
\tag{15}
$$

The branch divisor of the normal closure over $W$ is the represented residual divisor $h^*D_{\rm br}-2R_h$. On the original $X$, its reduced pushforward has multiplicity

$$
\boxed{\operatorname{mult}_{p_i}B_X=qk(d-8)+4.}
\tag{16}
$$

The companion note also derives

$$
e(e-5)\ge2N(qk)^2,
$$

by adjunction and the plane genus bound for a smooth complete-intersection curve in $|A|$. Hence every admissible very ample point-blowup setup with $N,q,k\ge1$ has $e\ge6$, and (16) is at least $22$. The ordinary point blowup has log discrepancy three over $X$, giving

$$
A_{X,B_X/2}(E_i)
=3-\frac{qk(d-8)+4}{2}\le-8.
\tag{17}
$$

The upper cover is unramified along $E_i$ on $W$, so the finite-cover discrepancy formula has ramification factor one at this valuation. Consequently the normalization over the original $X$ is **not log canonical** on this nonempty open family of projections. This is stronger than noncanonicity and is an explicit certificate for the generic maps; the intrinsic conclusion (12) held for every finite projection and did not require a simple-branch hypothesis.

## The unresolved alternative

The preceding family does not exhaust the high-jet maps in [minimum-degree-production.md](minimum-degree-production.md). Those maps use a six-dimensional subsystem of the original $H$ and allow further base curves and nonfinite geometry on its graph. Their rational map from $X$ need not be source-saturated on $\mathbf P^3$. Thus the argument here does not assert that their intrinsic extraction support is always big.

What it excludes is a specific attempted improvement: taking a uniformly free ample multiple on the point blowup and then choosing a general finite projection cannot repair extraction or canonical normalization over the original source. The multiple has supplied a genuine sublinear-degree map family, but it also makes every selected exceptional plane visible as a target divisor and forces the big source divisor (14).

A favorable map-family construction must therefore preserve useful nonfinite geometry, create or exploit a different source divisor contraction, change the lower field outside this finite-projection family, or use another source operation. No such operation is produced by the point-and-section variation above. The ordinary-rational-curve repair in [zero-irregularity-cubic-centre.md](zero-irregularity-cubic-centre.md) remains a distinct supplied configuration; high-jet point centres do not satisfy its negative-curve jet argument.

The original uniform Hodge-bound proposition remains unresolved. The new progress is an actual family and a proof that its most straightforward regularized projections cannot be the required favorable family.
