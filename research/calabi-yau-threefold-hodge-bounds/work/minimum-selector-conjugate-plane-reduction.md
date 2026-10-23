# Conjugate plane coefficient reduction for a minimum selector

Date: 2026-10-23. Status: new global deduction. A common Galois model converts universal contraction of coordinate-base divisors into equality of their conjugates. This makes the normalized base coefficient constant over every target prime and bounds the coefficient of a mixed plane by the curve-centered charge. The hypothesis holds when every exceptional coordinate image spans at most a projective $3$-space. The general remaining obstruction is a conjugate exceptional divisor becoming a genuine source divisor over a nonplane image spanning a projective $4$- or $5$-space.

## Setting and conclusion

Retain the setting of the [mixed-base linkage budget](minimum-selector-mixed-linkage-budget.md). In particular, $X$ is a smooth projective Calabi–Yau threefold, $H$ is a free birational minimum movable-volume selector, and the six-dimensional coordinate system gives a generically finite map to $T\subset Q^4\subset\mathbf P^5$. On a resolution, write

$$
\pi:Y\longrightarrow X,
\qquad f:Y\longrightarrow T,
\qquad L=\pi^*H-D,
\qquad D=\sum_iq_iF_i.
\tag{1}
$$

The effective divisor $D$ principalizes the coordinate ideal. Write $e=[\mathbf C(X):\mathbf C(T)]$ and $d=H^3$. The accepted estimates are

$$
L^3\le48,
\qquad e\le12,
\qquad b_C=L^2D_C\le44,
\qquad \mu_{\mathrm{np}}\le91\,169,
\tag{2}
$$

where $D_C$ consists of the components centered on curves of $X$.

Normalize $T$, and let $P$ be a prime divisor of its normalization above a plane in $T$. For every prime $F_i$ dominating $P$, let $\rho_i$ be its generic ramification index. A prime $P$ is called mixed here when it has both point-centered and curve-centered inverse divisors on the normalized coordinate blow-up.

**Conditional coefficient theorem.** Suppose every prime component of the coordinate divisor $D$ has image in $\mathbf P^5$ whose linear span has dimension at most three. Then

$$
\boxed{\frac{q_i}{\rho_i}=\frac{q_j}{\rho_j}
\quad\text{for all }F_i,F_j\text{ above the same }P.}
\tag{3}
$$

Consequently every mixed plane prime has

$$
\boxed{\lambda_P:=\max_{i\mapsto P}\frac{q_i}{\rho_i}
\le b_C\le44.}
\tag{4}
$$

The support hypothesis includes plane images, line images, and nonplane surfaces contained in a projective $3$-space. It is a sufficient hypothesis, not a consequence of the bounds (2). The proof below also gives a more intrinsic sufficient condition: every conjugate coordinate divisor is contracted in codimension at least two by every conjugate map to $X$.

## Common Galois model

Put

$$
K=\mathbf C(T),\qquad F=\mathbf C(X),
$$

and choose a finite Galois closure $\widehat K/K$ of $F/K$, with group $G$. Let

$$
n=[\widehat K:F].
$$

There is a smooth projective $G$-equivariant common resolution $Z$ of the normalization of $T$ in $\widehat K$ and of all the finitely many conjugate rational maps to $X$. For each conjugate embedding, indexed by $\sigma$, write

$$
\pi_\sigma:Z\longrightarrow X,
\qquad A_\sigma=\pi_\sigma^*H.
$$

These morphisms have generic degree $n$. They all induce the same coordinate morphism $\widehat f:Z\to T$, so there is a common free divisor

$$
\widehat L=\widehat f^*\mathcal O_T(1)
$$

and an effective coordinate divisor $D_\sigma$ for each conjugate such that

$$
A_\sigma\sim\widehat L+D_\sigma,
\qquad A_\sigma\text{ nef and big},
\qquad A_\sigma^3=nd.
\tag{5}
$$

The divisors $D_\sigma$ are $G$-conjugate. Further resolution divisors cause no difficulty: their coordinate images lie inside the images of the original base-divisor support.

## Source divisor exclusion

The minimum-selector input is

$$
E>0\text{ effective on }X
\quad\Longrightarrow\quad h^0(X,H-E)\le1.
\tag{6}
$$

This is the [divisor section exclusion](free-minimum-reduced-vertex-bound.md#divisor-section-exclusion), and it applies at arbitrary Picard rank.

Let $B$ be a prime divisor on $Z$ whose coordinate image has linear span of dimension at most three. Then

$$
\boxed{\dim\pi_\tau(B)\le1\quad\text{for every }\tau.}
\tag{7}
$$

Indeed, suppose $\pi_\tau(B)$ were a prime divisor $E\subset X$. The coordinate base on $X$ has no divisorial component, so the coordinate map is defined at the generic point of $E$. At least two independent linear forms on $\mathbf P^5$ vanish on the image of $B$, and hence on the coordinate image of $E$. Their corresponding independent sections of $H$ both vanish along $E$. Dividing by its defining section gives two independent sections of $H-E$, contradicting (6).

Under the support hypothesis of the theorem, this applies to every component of every $D_\sigma$. The projection formula therefore gives

$$
\boxed{A_\tau^2D_\sigma=0\quad\text{for all }\sigma,\tau.}
\tag{8}
$$

Only the dimension of the image under $\pi_\tau$ matters here. A divisor may map to a curve rather than a point, and its coordinate image may have dimension one.

## Equality of conjugate coordinate divisors

Combining (5) and (8),

$$
A_\tau^2A_\sigma
=A_\tau^2\widehat L
=A_\tau^2(A_\tau-D_\tau)
=nd.
\tag{9}
$$

Both cubes also equal $nd$. Thus equality holds in the Khovanskii–Teissier mixed-intersection inequality for the nef big classes $A_\tau,A_\sigma$. Its equality characterization makes the two classes proportional; their equal cubes fix the proportionality factor to one. Hence

$$
A_\tau\equiv A_\sigma,
\qquad D_\tau-D_\sigma\equiv0.
\tag{10}
$$

The equality characterization used here is [Boucksom–Favre–Jonsson, *Differentiability of volumes of divisors and a problem of Teissier*, Theorem D](https://arxiv.org/abs/math/0608260).

Factor $\pi_\tau$ through its Stein factorization

$$
Z\xrightarrow{r_\tau}X_\tau\longrightarrow X,
$$

where $X_\tau$ is normal, the second map is finite, and $r_\tau$ is birational. By (7), every component of $D_\tau-D_\sigma$ is exceptional for $r_\tau$. The divisor is numerically trivial over $X_\tau$ by (10). The negativity lemma, applied to both signs, therefore gives

$$
\boxed{D_\tau=D_\sigma.}
\tag{11}
$$

This is the usual consequence that an exceptional numerically trivial Cartier divisor of a proper birational morphism is zero; see the negativity lemma in [Kollár, *Minimal models and their singularities*](https://web.math.princeton.edu/~kollar/FromMyHomePage/modbook-final.pdf). The Stein factorization is necessary because $\pi_\tau$ itself generally has degree $n>1$.

Since the effective divisors in (11) are conjugate under $G$, their common value is $G$-invariant.

## Coefficient over a target prime

Fix a prime $P$ on the normalization of $T$. At its generic point the proper generically finite maps in question are finite. Let $B$ be a prime on the Galois model above an original inverse divisor $F_i$ over $P$. If $r_{B/i}$ is the ramification index from $B$ to $F_i$, then

$$
\operatorname{coeff}_B(D_\sigma)=r_{B/i}q_i,
\qquad \widehat\rho_B=r_{B/i}\rho_i,
\tag{12}
$$

where $\widehat\rho_B$ is the ramification index over $P$. Therefore

$$
\frac{\operatorname{coeff}_B(D_\sigma)}{\widehat\rho_B}
=\frac{q_i}{\rho_i}.
\tag{13}
$$

The Galois group is transitive on the primes over $P$. Their ramification indices $\widehat\rho_B$ agree, and the coefficients of the common divisor agree by its $G$-invariance. This proves (3).

If $P$ is mixed, choose a curve-centered branch $F_i$. Since it dominates a target plane, its positive integral moving degree satisfies $L^2F_i\ge1$. Thus

$$
q_i\le q_iL^2F_i\le b_C,
\qquad \lambda_P=q_i/\rho_i\le b_C,
\tag{14}
$$

proving (4). This controls the point-centered branches above the same prime even if their coefficients differ before division by ramification index.

## Exact remaining obstruction

Without the span hypothesis, the proof still works whenever every $D_\sigma$ is contracted in codimension at least two by every $\pi_\tau$. Consequently, a failure of the coefficient conclusion forces some component $B\subset D_\sigma$ and some conjugate map $\pi_\tau$ with

$$
\dim\pi_\tau(B)=2.
\tag{15}
$$

Its coordinate image is then a surface, and (6) implies

$$
\boxed{\dim\langle\widehat f(B)\rangle\ge4.}
\tag{16}
$$

Thus the obstruction cannot be produced solely by plane images, line images, or nonplane surfaces contained in a projective $3$-space. It requires a nonplane image spanning a projective $4$- or $5$-space, together with a conjugate branch which is a genuine divisor on $X$.

All such coordinate images belong to the bounded nonplane charge in (2). However, the corresponding mixed intersections are not presently bounded by that charge. If $D_{\sigma,\tau}^{\mathrm{div}}$ denotes the part of $D_\sigma$ whose components dominate divisors under $\pi_\tau$, the exact failure of (9) is

$$
A_\tau^2A_\sigma-nd
=A_\tau^2D_{\sigma,\tau}^{\mathrm{div}}\ge0.
\tag{17}
$$

The available moving-degree bound controls $\widehat L^2D_{\sigma,\tau}^{\mathrm{div}}$, whereas (17) involves $A_\tau^2$. Replacing one by the other without an additional argument would erase the remaining issue.

The deduction supplies bounded coefficients for mixed plane primes under the stated support hypothesis. Once the separate surface-slicing hypotheses are established, those primes can be moved to the bounded boundary in the plane-envelope matrix. This note does not establish finiteness near line-image points of the slice or an unconditional bound for the original volume $d$.

## Subsequent reduction

The [unramified normal-closure theorem](minimum-selector-unramified-normal-closure.md) removes the image-span hypothesis when the normal closure is unramified over $X$: the conjugate error (17) then vanishes. A surviving error requires a nongalois extension of degree at least three with divisorially ramified normal closure.

For the Hodge-bound objective, the [exceptional discrepancy budget](minimum-selector-exceptional-discrepancy-budget.md) and [negative-mass branch theorem](norm-negative-mass-branch-bound.md) provide another route through bounded branch support. The [fixed-target Cox bound](fixed-target-cox-rigid-boundary-bound.md) and its [uniform Mori chamber extension](uniform-mori-chamber-rigid-boundary-bound.md), with the latter's explicit Choi–Li–Zhou v7 input, close all normal canonical targets under the stated rank-six source hypotheses. The remaining target cases are uniruled nonnormal targets and uniruled normal non-klt targets. This continuation does not supply an unconditional estimate for (17) or the original selector volume.
