# Nonbig extraction for the actual conductor projection

Date: 2026-10-28. Starting state: `54d1800`. Status: new bounded source sector from the actual conductor projection, with the extraction-support proof below; pending separate mathematical review. The projection is constructed on the original source. Rational connectedness and properness of its target field are not forced, and the birational and non-RC cases remain open.

The [line-conductor persistence theorem](quadratic-field-selector.md) prevents standardization by a smooth polarized deformation through this source. The [preparation companion](projection-source-production.md) instead constructs a specific map from the existing conductor ideal and proves that its degree is at most four. Here its entire extraction-image support is shown to have Iitaka dimension zero, including the divisors introduced by resolving the target. Consequently its rationally connected target branch satisfies the inherited uniform Hodge-bound criterion.

## Actual source and prepared map

Retain precisely the source scope of [projection-source-production.md](projection-source-production.md#source-and-result):

* $X$ is a smooth strict projective Calabi–Yau threefold of Picard number one.
* $H$ is the ample free actual minimum in the stated nonfibred sector, with $V=H^3\ge730$ and $0\le c_2(X)H\le2V$.
* Its full section ring has one primitive quadratic generator and the line-conductor presentation.
* The full inverse conductor $D\subset X$ is a smooth elliptic curve.

Put $r=h^0(X,H)$ and

$$
U=H^0(X,\mathcal I_D(H)),\qquad \dim U=r-2,
$$

$$
\pi:W=\operatorname{Bl}_D X\to X,
\qquad E=\operatorname{Exc}(\pi),
\qquad M=\pi^*H-E.
\tag{1}
$$

The companion proves that $M$ is free, that $M^3=V-6>0$, and that its morphism

$$
\varphi:W\longrightarrow T'\subset\mathbf P^{r-3}
$$

has field degree

$$
\boxed{1\le e=[\mathbf C(X):\mathbf C(T')]\le4.}
\tag{2}
$$

It contracts no prime divisor. The proof of (2) uses the full degree-at-most-three module presentation of the actual normalization ring: after fixing the $U$-ratios and eliminating the quadratic generator, the generic fibre is cut out by quadrics in two affine variables. No abstract Artinian algebra or independently chosen multiplication table enters the construction.

The exceptional surface maps finitely onto a surface

$$
S=\varphi(E)\subset\Sigma\simeq\mathbf P^3\subset\mathbf P^{r-3},
\qquad \deg(E\to S)\deg S=4.
\tag{3}
$$

The following stronger part of the companion will be used: **$E$ is the only prime of $W$ whose image is contained anywhere in $S$.** Indeed, the $r-6\ge2$ hyperplanes containing $\Sigma$ would otherwise give two independent sections of $H$ vanishing on the corresponding prime of $X$, contrary to minimum-selector section atomicity. This excludes both a second divisor dominating $S$ and a divisor mapping into a curve or point of $S$.

## The support on the normal lower target

Write

$$
F=\mathbf C(X),\qquad K=\mathbf C(T'),
\qquad Y=\operatorname{Norm}_K(T'),
\qquad Z=\operatorname{Norm}_F(T').
$$

The map factors as

$$
W\xrightarrow{g}Z\xrightarrow{q}Y\longrightarrow T'.
\tag{4}
$$

Here $g$ is a proper small birational morphism, $q$ is finite of degree $e$, and the last map is finite birational. Let $B\subset Y$ be the prime divisor which is the image of $E$. It is a divisor because (3) is finite on $E$. No normality of $T'$ along $S$ is assumed; $B\to S$ may have a residue-field extension.

**Proposition.** The reduced image on $Y$ of the primes of $Z$ exceptional over the original $X$ is exactly $B$. Moreover

$$
\boxed{H^0(Y,\mathcal O_Y(nB))=\mathbf C\quad(n\ge0).}
\tag{5}
$$

The sheaves in (5) are the reflexive divisorial sheaves; $B$ need not be Cartier or $\mathbf Q$-Cartier.

**Proof.** Every prime divisor of $Z$ is represented by its strict transform on $W$. The only prime of the smooth blowup $W$ exceptional over $X$ is $E$. Since $E$ is not contracted by (4), the corresponding prime of $Z$ exists and maps to $B$. This proves the support statement.

Let $f\in\mathbf C(Y)$ have poles supported only on $B$. Normality makes $f$ regular on $Y\setminus B$, including in codimension at least two there. Its pullback to $W$ can consequently have divisorial poles only on primes mapping into $B$.

Every such prime maps into $S$ in the raw image. By the last assertion of the preparation, $E$ is the only one. Hence the pullback has no divisorial pole except possibly on $E$. Viewed as a rational function on $X$, it has no pole at any prime of $X$. Normality and projectivity of $X$ make it constant. This proves (5), independently of any bound on its pole order along $E$. $\square$

The full-support assertion is essential. Nonbigness of $E$ on the blowup alone would not control its target image if additional genuine source divisors lay over that image. Atomicity has excluded precisely those extra sheets and contracted source primes here.

## Every target-resolution contribution is retained

Take any smooth projective resolution

$$
\tau:T\longrightarrow Y
$$

and let

$$
\Delta_T=\widetilde B\cup\operatorname{Exc}(\tau)_{\mathrm{red}},
\tag{6}
$$

where $\widetilde B$ is the strict transform. All exceptional divisors are included, even when their centres do not lie in $B$.

**Proposition.** One has

$$
\boxed{H^0(T,\mathcal O_T(n\Delta_T))=\mathbf C\quad(n\ge0).}
\tag{7}
$$

Let $Z_T$ be the normalization of $T$ in $F$, and let $E_T$ be the reduced union of the images in $T$ of primes of $Z_T$ exceptional over $X$. Then

$$
\boxed{E_T\subseteq\Delta_T,\qquad \kappa(T,E_T)=0.}
\tag{8}
$$

**Proof.** A rational function with poles supported in (6) has, after pushing its prime-divisor inequalities down to $Y$, no codimension-one pole outside $B$. Normality extends it over the codimension-two centres outside $B$, so it is regular on $Y\setminus B$. The preceding proposition makes it constant. This proves (7) without pulling back a possibly non-$\mathbf Q$-Cartier divisor $B$.

For (8), take a prime of $T$ outside (6). It is the strict transform of a prime of $Y$ different from $B$, and the target modification is an isomorphism at its generic point. Its extension valuations in $F$ are therefore the same primes as on $Z$ over that target prime. None is exceptional over $X$, by the first proposition. Thus every extracted image is contained in (6).

The section spaces for $E_T$ are subspaces of those in (7) and contain the constants. They are exactly one-dimensional, proving $\kappa(T,E_T)=0$. $\square$

This is a statement about the complete extraction-image support on a smooth target model. It does not discard exceptional divisors created during target resolution or replace the support by a branch-divisor approximation.

## A uniform Hodge bound in the RC branch

**Theorem.** Within the actual source scope above, suppose the projected field $K$ has a rationally connected smooth projective model. Then the source has an integral big movable divisor of uniformly bounded volume, and its Hodge numbers are uniformly bounded.

**Proof.** The chosen resolution $T$ is rationally connected by birational invariance. Equations (2) and (8) provide the two hypotheses of the inherited [nonbig extraction-support theorem](extraction-support-bound.md#result), with its uniform degree parameter equal to four. That theorem gives

$$
\boxed{\mu_{\rm mov}(X)\le V(4),}
\tag{9}
$$

where $V(4)$ is independent of the original $V,r,D,S$, and of the chosen target resolution. Its movable-volume boundedness consequence gives the asserted uniform Hodge bound. $\square$

This is a bounded sector produced by an actual operation on the source section ring. The inverse conductor is not treated as an abstract double cover whose involution automatically extends to $X$. Nor is the reduced cube $M^3=V-6$ itself used as a minimum-volume descent: $K_W=E$ and

$$
K_W+M=\pi^*H.
$$

The adjoint therefore recovers the original class on this noncrepant blowup. The new bound instead uses the independently established degree-four field estimate and the complete support calculation (8).

## Remaining case

The map can be birational; then its target is birational to the Calabi–Yau source and cannot satisfy the RC hypothesis. A proper non-RC field also remains possible. This note produces neither rational connectedness nor a canonical crepant endpoint in that remaining branch, and it supplies no general Hodge-transfer estimate for it.

Smoothness of $D$ is retained. A singular or nonreduced inverse conductor can introduce further exceptional valuations on resolving its blowup and is outside (1)–(8). The general higher-generator defect and the nonample source model are also outside this result. No smoothing of a formal flag target or standardization of the persistent line-conductor ring has been asserted.
