# Norm negative mass and the complete branch support

Date: 2026-10-23. Status: new boundedness criterion, pending independent mathematical review. A degree bound for the negative part of the canonical norm boundary, together with a bound for the reduced images of source-exceptional divisors, bounds the complete branch support of a generically finite rational map from a Calabi–Yau threefold. The target may be uniruled. Effectiveness of the norm boundary therefore gives a full Hodge bound in the generically lci rank-six branch. The proof uses the new compactification and birational Hodge-injection theorems and avoids the unresolved volume inequality for the movable trace.

## Result

Fix $N,D,e_0,M$ and a nonnegative real number $J_0$. Let $X$ be a smooth strict complex projective Calabi–Yau threefold and
$$
\phi:X\dashrightarrow T\subset\mathbf P^N
\tag{1}
$$
a dominant generically finite rational map, with $T$ integral of dimension three, $d=\deg T\le D$, and $e=[\mathbf C(X):\mathbf C(T)]\le e_0$.

Write $\nu:Y\to T$ for the normalization and $p:Z\to Y$ for the normalization in $\mathbf C(X)$. Fix a nowhere-zero volume form $\Omega_X$. Its divisor on $Z$ is the effective Weil divisor
$$
K_Z^\Omega=\sum_F\bigl(A_X(F)-1\bigr)F,
\qquad
\Gamma=\frac1e p_*(R_p-K_Z^\Omega),
\tag{2}
$$
where $A_X(F)$ is the log discrepancy over smooth $X$ and $R_p$ is the finite ramification divisor.

Assume that a reduced surface union $B\subset T$ of degree at most $M$ contains the image of every prime of $Z$ exceptional over $X$. Put $h=\nu^*\mathcal O_T(1)$ and assume
$$
\boxed{J:=h^2\Gamma^-\le J_0.}
\tag{3}
$$
The positive/negative decomposition is coefficientwise. Degrees are intersections of Weil divisors with the square of the ample Cartier divisor $h$; $K_Y$ need not separately be $\mathbf Q$-Cartier.

Then the reduced branch support over $T_{\rm sm}$ is contained in a reduced surface union $B'$ with
$$
\boxed{\deg B'\le M+e(2d+2+J)
\le M+e_0(2D+2+J_0).}
\tag{4}
$$
The finite normalization cover is étale over $T_{\rm sm}\setminus B'$. Consequently
$$
\boxed{h^{1,1}(X)+h^{2,1}(X)\le C(N,D,e_0,M,J_0).}
\tag{5}
$$
The constant is existential. Effectiveness $\Gamma\ge0$ gives $J_0=0$. No uniruledness or rational-connectedness hypothesis is imposed.

## The norm detects branch away from exceptional images

Choose a rational top form $\omega$ on $Y$ and write $p^*\omega=u\Omega_X$. Codimension-one ramification and the norm identity give
$$
e(K_Y+\Gamma)=\operatorname{div}_Y\operatorname{Nm}(u).
\tag{6}
$$
This is the calculation in [the rational-map sub-pair theorem](rational-map-divisorial-base-criterion.md#the-norm-sub-pair-for-an-arbitrary-rational-map), using the pushforward mechanism of [Fujino–Gongyo, proof of Lemma 1.1, §2](https://www.math.kyoto-u.ac.jp/~fujino/subadjunction5.pdf#page=3). Their effective-boundary theorem is not being invoked for a negative boundary.

For a prime $P\subset Y$, let its inverse primes $F_i$ have ramification indices $r_i$ and residue degrees $f_i$. Then
$$
\sum_i r_if_i=e,\qquad
\gamma_P=1-\frac1e\sum_i f_iA_X(F_i).
\tag{7}
$$
Smoothness of $X$ gives $A_X(F_i)=1$ for a prime whose centre on $X$ is divisorial, and integral $A_X(F_i)\ge2$ for an exceptional prime. This also proves effectivity of $K_Z^\Omega$, without asserting that $Z$ is $\mathbf Q$-Gorenstein.

If the image of $P$ is outside $B$, none of the $F_i$ is exceptional over $X$, and
$$
\gamma_P=1-\frac1e\sum_i f_i\ge0.
\tag{8}
$$
If at least one inverse prime is ramified, then some $r_i>1$, so
$$
\boxed{\gamma_P\ge1/e.}
\tag{9}
$$
Thus every negative coefficient of $\Gamma$ lies over $B$. A branch component over $B$ can have zero or negative norm coefficient, because extraction cancels its ramification contribution. The proof retains all of $B$ rather than trying to detect those components through $\Gamma^+$.

## Canonical degree of the normalized target

Two sufficiently general members of $|h|$ cut a smooth connected curve
$$
C=H_1\cap H_2\subset Y_{\rm sm}.
\tag{10}
$$
The line bundle $h$ is ample and generated and defines a finite birational map to $T$. Bertini gives integral successive sections; the singular locus of normal $Y$ has dimension at most one and is avoided by two general hyperplanes. The curve can also be chosen to meet the finitely many relevant Weil divisors in their smooth codimension-one loci. A divisorial singular locus of the original nonnormal $T$ does not affect this argument on $Y$.

Adjunction in the smooth neighborhood of $C$ gives
$$
2g(C)-2=(K_Y+2h)h^2,
\qquad
\boxed{-K_Yh^2=2d+2-2g(C)\le2d+2.}
\tag{11}
$$
No upper bound for the sectional genus or canonical-singularity hypothesis is needed. Intersecting (6) with $h^2$ now yields
$$
h^2\Gamma^+
=-K_Yh^2+h^2\Gamma^-
\le2d+2+J.
\tag{12}
$$

## Complete branch support and compactification

Let $S\subset T$ be the reduced union of closures of divisorial branch components in $T_{\rm sm}\setminus B$. Normalization is an isomorphism over $T_{\rm sm}$. Therefore (9) and (12) give
$$
\deg S
\le e\sum_{P\text{ contributing to }S}\gamma_P h^2P
\le e\,h^2\Gamma^+
\le e(2d+2+J).
\tag{13}
$$
Set $B'=B\cup S$ with its reduced structure. This proves (4). The finite normalization cover has normal source and is unramified at every codimension-one point over the smooth open set $T_{\rm sm}\setminus B'$. It is finite étale there by [Zariski–Nagata purity, Stacks Tag 0BMB](https://stacks.math.columbia.edu/tag/0BMB).

The pairs $(T,B'\cup\operatorname{Sing}T)$ form a bounded family: the reduced projective supports have bounded degree in fixed projective space, and adjoining the fibrewise singular locus preserves boundedness after stratification. The [tame-cover compactification theorem](bounded-tame-cover-compactification.md) gives a smooth projective model $W$ of $\mathbf C(X)$ with uniformly bounded Betti numbers. The [birational low-degree Hodge injection](birational-calabi-yau-low-degree-hodge-injection.md) gives
$$
b_2(X)\le b_2(W),\qquad b_3(X)\le b_3(W).
\tag{14}
$$
This proves (5). No equality of section rings between $X$ and the finite source is required.

## Effective boundary in the rank-six branch

Apply the theorem in the setting of [the mixed-linkage branch-support theorem](minimum-selector-nonuniruled-branch-support.md), retaining its free birational minimum, high-Chern and generic-lci hypotheses. Its plane-finiteness and nonplane-charge bounds hold for uniruled targets too, and give
$$
N=5,\qquad d\le48,\qquad e\le12,\qquad M=118817.
\tag{15}
$$
If $\Gamma$ is effective, (4) yields
$$
\boxed{\deg B'\le118817+12(2\cdot48+2)=119993.}
\tag{16}
$$
Thus this sector is uniformly Hodge bounded, including uniruled and nonnormal targets. This closes both source qualifications left in the earlier effectiveness discussion: branch components cancelled by extraction are included in $B$, and the movable-trace volume inequality is replaced by (14).

When $T$ is normal and uniruled there is a sharper constant. It is a normal complete intersection of degrees $(2,A)$ in $\mathbf P^5$, so
$$
K_T=(A-4)\mathcal O_T(1),\qquad d=2A,\qquad 2Ae\le48.
\tag{17}
$$
Effectiveness and (6) force $A\le4$. If $A=4$, then $\Gamma=0$. The norm discrepancy formula gives $A_{T,0}(E)\ge1/e$ for every valuation, so $T$ is klt; Gorensteinness makes its discrepancies integral and hence makes it canonical. Its trivial canonical class then makes a smooth resolution nonuniruled, a contradiction. Thus $A=2$ or $A=3$, and
$$
\deg S\le e(-K_Th^2)=2Ae(4-A)\le96,
\qquad
\boxed{\deg B'\le118913.}
\tag{18}
$$
These explicit constants bound projective branch support. The resulting Hodge bound remains existential, and no upper bound for the original selector cube is asserted.

## Remaining negative plane contribution

In general, negative norm coefficients occur only over coordinate-exceptional images. The present theorem reduces this branch to the degree of $\Gamma^-$. A discrepancy estimate for the nonplane Rees divisors can bound their contribution independently of the selector cube. What can remain is the negative norm mass over the finite plane union.

Finiteness of that union does not bound its coefficients. Nor does the lower discrepancy estimate for the sub-pair imply that $\Gamma$ is effective. No unconditional upper bound for (3), or for the remaining uniruled projection branch, is proved here.

## Canonical-target continuation

The [exceptional-discrepancy budget](minimum-selector-exceptional-discrepancy-budget.md) bounds all curve-centred and point-nonplane negative contributions. The [uniform Mori chamber theorem](uniform-mori-chamber-rigid-boundary-bound.md) then controls the remaining plane coefficients for normal canonical Fano targets using the stated Choi–Li–Zhou family input. Combined with the existing nonuniruled theorem, this closes every normal canonical target under the rank-six source hypotheses above. The following continuation further narrows the omitted target sector and enlarges the allowed source base schemes.

## Null-base and singular-target continuation

The [Gorenstein Rees discrepancy extension](gorenstein-rees-discrepancy-bound.md) transfers the branch argument to an actual genuine rank-six relation with three-dimensional image when positive-degree base curves are generically lci and the generic evaluation excess is $\gamma=0$, allowing arbitrary null-base structure. Retain the free birational minimum-selector and high-Chern hypotheses. On the crepant ample model, the reduced exceptional surface support has degree at most $209942$, the safe canonical charge is at most $546838$, and

$$
\deg B_{\mathrm{total}}\le757956+eJ_{\mathrm{pp}},
$$

where point-centered plane images are classified by their centers on that ample model. The constants (15)–(18) remain the earlier, narrower generic-lci estimates. The [completed theta witness transport](null-serre-curve-numerical-descent.md#witness-transport) supplies positive-degree generic lci, $\gamma=0$ and $s_\Delta\le2$ on a general relation in every reached whole component when the endpoint construction has three-dimensional image. This witness assertion is at $j=6$ under that construction's hypotheses; it is not an existence statement in every high-Chern row.

The [intrinsic quadric reduction](general-quadric-canonical-reduction.md) proves that every normal $(2,2)$ target is canonical, while a noncanonical normal $(2,3)$ target has a non-klt curve. Independently, the [normal $\mathbf Q$-factorial target theorem](minimum-selector-q-factorial-target-bound.md) excludes all planes and gives $J_{\mathrm{pp}}=0$, without a klt hypothesis. These target conclusions apply with the enlarged null-base hypotheses just stated. The remaining normal target sector is therefore uniruled, non-klt and non-$\mathbf Q$-factorial with an actual point-plane image; in the Fano range only a $(2,3)$ target with a non-klt curve remains. Normal noncanonical targets with $A\ge4$ are not excluded by the intrinsic reduction.

For a nonnormal target, the [normalization conductor budget](minimum-selector-normalization-conductor-budget.md) gives conductor degree at most $1058$ and rigidity of the normalized plane cone. This supplies a bounded offset in the norm relation but does not bound $J_{\mathrm{pp}}$. No unconditional closure of that uniruled nonnormal sector is asserted.

## Plane-graph continuation

The [plane intersection graph criterion](plane-intersection-graph-norm-bound.md) bounds the remaining negative coefficients on a normal target when each negatively marked plane meets the target singular locus only in finitely many points and the line-intersection adjacency matrix has spectral radius less than $A-1$. It uses a bounded hypersurface replacement of the nonplane remainder and the exact surface matrix $G-(A-1)I$. No target klt or Cox-generation hypothesis is needed. Singular curves on the marked planes and the spectral boundary remain outside this criterion.
