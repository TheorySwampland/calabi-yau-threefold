# Vertical curve correction in the mixed envelope

Date: 2026-10-23. Status: new deduction, pending separate mathematical review. Stein factorization and numerical pullback remove the finiteness-near-plane requirement from the envelope's effectivity argument. Contracted curves require no extra divisor marking for that step. In the mixed-base setting, only at most eleven contracted curves can have positive selector degree, and their line images can affect at most twenty-two geometric target planes. The negative-definiteness issue for those planes remains separate.

## Setting and conclusion

Use the setting and accepted bounds of [the mixed linkage budget](minimum-selector-mixed-linkage-budget.md). Thus $H$ is a free birational minimum-volume nef selector on the smooth strict Calabi–Yau threefold $X$, and a general rank-six relation has three-dimensional coordinate image and a generically lci curve base. On a smooth resolution write

$$
\pi:Y\longrightarrow X,
\qquad f:Y\longrightarrow T\subset Q^4,
\qquad L=\pi^*H-D.
\tag{1}
$$

The divisor $D$ is effective, $L$ is free and big, and the accepted numerical bounds are

$$
V=L^3\le48,
\qquad s=H[\text{base curve}]\le11,
\qquad b_C=L^2D_C\le44-4s,
\qquad\mu_{\mathrm{np}}\le91169.
\tag{2}
$$

Here $D_C$ is the part centered on curves in $X$. Take a general target hyperplane and a smooth resolution $S$ of its inverse-image surface. Let $\Sigma$ be the normalization of the corresponding target surface, and write

$$
g:S\longrightarrow\Sigma,
\qquad \mathcal H=(\pi^*H)|_S,
\qquad \mathcal L=L|_S=g^*A,
\qquad\mathcal D=D|_S=\mathcal H-\mathcal L,
\tag{3}
$$

with pullbacks understood on $S$. The line bundle $A$ is the target hyperplane class. The map $g$ is proper and generically finite, but need not be finite near the marked plane curves.

The new conclusions are:

* A divisor envelope which dominates the coefficients of $\mathcal D$ on every noncontracted branch automatically dominates it on all contracted curves as well, after numerical pullback.
* A maximizing noncontracted branch still has coefficient zero in the envelope difference. The usual branch-intersection inequality therefore holds without a finite neighborhood.
* The contracted curves of positive $\mathcal H$-degree consume the budget $\mathcal H\mathcal D=s$. There are at most $s$ such components, and their images can be recorded with at most $s$ reduced point markings on $\Sigma$.
* At most $2s$ geometric target planes meet these positive-degree nonfinite points for a general hyperplane slice. All other vertical corrections above marked plane curves belong to the negative-definite $\mathcal H$-null lattice.

No bound for all point-centered plane coefficients follows from these statements alone. They separate the coefficient-envelope issue, which is resolved here, from the remaining matrix issue.

## Relative numerical domination

We first give a general surface lemma. Let $g:S\to\Sigma$ be a proper generically finite morphism from a smooth projective surface to a normal projective surface. Write its Stein factorization as

$$
S\xrightarrow{p}Z\xrightarrow{h}\Sigma,
\tag{4}
$$

where $Z$ is normal, $p$ is birational and $h$ is finite. Let $\mathcal D$ be a Cartier divisor satisfying

$$
\mathcal D E\ge0
\quad\text{for every }p\text{-exceptional curve }E.
\tag{5}
$$

Then Mumford numerical pullback gives

$$
\boxed{\mathcal D^+:=p^*_{\mathrm{num}}p_*\mathcal D\ge\mathcal D.}
\tag{6}
$$

Indeed, $\mathcal D^+-\mathcal D$ is supported on the exceptional curves. Let $M$ be their intersection matrix and write that difference as $\sum_i x_iE_i$. Numerical pullback is orthogonal to every exceptional curve, so

$$
Mx=-\bigl(\mathcal D E_i\bigr)_i.
\tag{7}
$$

The matrix $M$ is negative definite and has nonnegative off-diagonal entries. Therefore $-M^{-1}$ is entrywise nonnegative. Equation (5) gives $x\ge0$, proving (6). The same argument can be made on a common resolution if the source surface is initially normal.

In (3), every $p$-exceptional curve is contracted by $g$. Thus $\mathcal L E=0$, and nefness of $\mathcal H$ gives

$$
\mathcal D E=\mathcal H E\ge0.
\tag{8}
$$

Consequently the lemma applies to the actual fixed coordinate divisor. Its exceptional coefficients can be arbitrarily complicated; they are handled by the sign in (7), without listing their self-intersections or chain lengths.

## Envelope effectivity without finiteness

Let $\Delta$ be an effective Weil $\mathbf Q$-divisor on $\Sigma$. Suppose that its finite pullback to $Z$ dominates the pushed-forward coordinate divisor:

$$
h^*_{\mathrm{num}}\Delta\ge p_*\mathcal D.
\tag{9}
$$

For the usual envelope, this is exactly the maximum-ratio condition on the noncontracted branches: the coefficient of each target marking is at least the coordinate coefficient divided by the corresponding divisorial ramification index. Since $h$ is finite, these conditions account for every prime in $p_*\mathcal D$.

Numerical pullback is effective and functorial, as used in [the finite-center numerical pullback argument](finite-center-numerical-envelope-bound.md#numerical-pullback). Equations (6) and (9) give

$$
\begin{aligned}
g^*_{\mathrm{num}}\Delta-\mathcal D
&=p^*_{\mathrm{num}}
\bigl(h^*_{\mathrm{num}}\Delta-p_*\mathcal D\bigr)
+\bigl(p^*_{\mathrm{num}}p_*\mathcal D-\mathcal D\bigr)\\
&\ge0.
\end{aligned}
\tag{10}
$$

This proves envelope effectivity on every contracted curve as well as on every divisorial branch. A curve-centered divisor with line image can therefore produce a nonfinite point on a marked plane curve without invalidating (10). No coefficient for that line, and no new divisor marking on the target surface, is required.

The numerical pullback in (10) is essential. Deleting the contracted part of $\mathcal D$ without the correction in (6) would not justify the inequality.

## Maximizing branch inequality

Let $C_s$ be a marked normalized plane curve on $\Sigma$, let $\Gamma$ be a noncontracted branch above it, and write

$$
g_*\Gamma=\gamma C_s,
\qquad \delta_s=AC_s>0.
$$

Suppose $\Gamma$ attains the chosen maximum ratio, so its coefficient in $g^*_{\mathrm{num}}\Delta-\mathcal D$ is zero. Numerical pullback has the usual valuation coefficient at the generic point of $\Gamma$, independently of any contracted curves meeting it. Since the difference is effective by (10),

$$
0\le
\bigl(g^*_{\mathrm{num}}\Delta-\mathcal D\bigr)\Gamma
=\gamma\bigl(\Delta C_s+\delta_s\bigr)-\mathcal H\Gamma.
\tag{11}
$$

Write $A_{su}=C_sC_u$ for the plane-curve matrix and $B_{sj}=C_sB_j$ for the mixed matrix with the nonplane markings. If $\lambda,\zeta$ are their envelope coefficients, (11) becomes

$$
\boxed{(A\lambda+B\zeta)_s+\delta_s
\ge\frac{\mathcal H\Gamma}{\gamma}\ge0.}
\tag{12}
$$

For a point-centered branch the rightmost quotient is zero, recovering the original inequality exactly. The possible nonfinite points of $g$ on $C_s$ cause no additional term. Whenever the relevant matrix block is negative definite, its usual inverse-matrix estimate consequently remains available.

## Positive-degree contracted curve budget

The generic-lci hypothesis identifies the codimension-two Segre cycle of the coordinate ideal with its fundamental base-curve cycle. Thus

$$
(\pi^*H)^2D=0,
\qquad \pi^*H\,D^2=-s.
$$

Restricting to the general member of $|L|$ gives

$$
\mathcal H^2=d,
\qquad\mathcal H\mathcal L=d-s,
\qquad
\boxed{\mathcal H\mathcal D=s\le11.}
\tag{13}
$$

One can also read the last equality as $\pi^*H\,LD=s$. Point-centered divisors contribute zero to it. This is a mixed intersection budget, different from the charge $L^2D_C$ in (2).

For clarity, choose the surface first on the normalized coordinate graph and then resolve it. On that graph, every divisor centered at a point of $X$ maps finitely onto a surface: the ordinary graph embeds each point fibre in the coordinate projective space, and normalization is finite. A divisor contracted by the coordinate map therefore has a curve center in $X$. A nonexceptional source divisor cannot map to a curve, since at least four independent coordinate sections would vanish on its source image, contradicting $h^0(H-E)\le1$ for an effective prime $E$.

At a generic base-curve point the ideal has two regular-sequence generators. Each reduced geometric exceptional fibre therefore maps onto a line in $\mathbf P^5$. If an exceptional divisor has a one-dimensional coordinate image, that image is this same line. Thus all divisorial nonfinite loci relevant to a general slice have line images. Smaller exceptional loci with fixed point image are avoided by a general hyperplane.

Every contracted curve of positive $\mathcal H$-degree on the slice consequently comes from such a curve-centered graph divisor and is a component of $\mathcal D$. Curves introduced by resolving the normal slice map to points of that slice and hence have $\mathcal H$-degree zero. Write the positive-degree contracted components as $E_i$, with coefficients $q_i$ in $\mathcal D$. Equation (13) and nefness give

$$
\boxed{\sum_i q_i\,\mathcal H E_i\le s.}
\tag{14}
$$

All positive degrees and coefficients are integers. Therefore there are at most $s$ such components, each has coefficient at most $s$, and there are at most $s$ distinct images $g(E_i)$ on $\Sigma$. These points can be recorded as at most eleven reduced point markings. The estimate does not bound the number or complexity of the degree-zero contracted curves.

## The null lattice and affected plane

The free divisor $\mathcal H$ defines a birational morphism to the normalization of its image, because the complete morphism of $H$ is birational and the general surface meets its isomorphism locus. The descended hyperplane divisor is ample. Consequently the curves of zero $\mathcal H$-degree form the exceptional locus of this surface morphism, and their intersection matrix is negative definite.

In particular, arbitrarily many degree-zero contracted curves can be retained in the source-null exceptional lattice. Their presence is compatible with the old proof of negative definiteness; only positive-degree curves can spoil that support argument.

Let $\ell$ be a line image of a curve-centered graph divisor contributing a positive-degree contracted curve. A general target hyperplane meets $\ell$ in one point. That point lies on a marked geometric plane section only if $\ell$ is contained in the corresponding plane: intersections with planes not containing $\ell$ form a finite set which the general hyperplane avoids.

A line in the smooth quadric fourfold lies in exactly two maximal planes, one of each chirality. Indeed, quotienting its isotropic two-dimensional vector space out of its orthogonal complement leaves a nondegenerate quadratic space of dimension two, which has exactly two isotropic lines. Equation (14) therefore gives

$$
\boxed{\text{at most }2s\le22\text{ geometric target planes are affected by positive-degree vertical fibres}.}
\tag{15}
$$

This count concerns geometric planes. Their normalized prime components are the same bounded-degree markings already handled by the finite matrix-family construction; no bound of twenty-two on the number of those normalized components is asserted.

There is a useful combined count. A geometric target plane with a positive-degree horizontal curve-centered branch contributes at least one to $b_C$. Thus the union of planes with such horizontal branches and planes affected by (15) has size at most

$$
\boxed{b_C+2s\le44-2s\le44.}
\tag{16}
$$

For any collection of normalized plane curves outside this union, every component of their full numerical pullbacks is $\mathcal H$-null. The noncontracted branches are null by exclusion of the horizontal case, and the contracted branches are null by exclusion of (15). These pullbacks are linearly independent, since generically finite pushforward multiplies the distinct target curves by the degree. Their Gram matrix is the projection degree times the target intersection matrix. The null exceptional lattice therefore makes this matrix block negative definite, without any finite-neighborhood hypothesis.

## Scope of the elimination

The Stein correction proves that nonfinite points need no extra charge term in the coefficient envelope. It also absorbs arbitrary contracted chains into numerical pullback, while the mixed intersection (13) confines the positive-degree obstruction to a bounded number of components and point positions.

It does not prove that the full target plane matrix is negative definite. A positive-degree contracted curve can enter the numerical pullback of a marked plane curve and is not exceptional for the source morphism defined by $\mathcal H$. Contracting it on the Stein intermediate surface does not remove this issue: the resulting numerical correction can change the plane-curve intersections. Equations (15)–(16) identify the bounded geometric plane subset where this can happen, but do not bound its point-centered envelope coefficients.

Thus the remaining mixed-plane problem is a matrix or coefficient argument for that subset and its coupling to the negative block. The effectivity and maximizing-branch steps of the envelope no longer require finiteness near marked plane curves. No original-volume or unrestricted Hodge bound is concluded here.

## Subsequent Hodge reduction

The unresolved full-matrix statement above remains a limitation of this envelope proof. The [exceptional discrepancy budget](minimum-selector-exceptional-discrepancy-budget.md), combined with the [negative-mass branch theorem](norm-negative-mass-branch-bound.md), instead reduces the Hodge problem to negative norm mass on point-centered plane images. The [fixed-target Cox argument](fixed-target-cox-rigid-boundary-bound.md) and [uniform Mori chamber argument](uniform-mori-chamber-rigid-boundary-bound.md) bound that mass for normal canonical targets, using the latter note's stated Choi–Li–Zhou v7 family input. Together with the nonuniruled-target result, this closes all normal canonical targets in the free high-Chern generically lci rank-six branch without proving the full plane matrix negative definite.

The target cases still requiring additional control are uniruled nonnormal targets and uniruled normal non-klt targets. Independently, the [unramified normal-closure reduction](minimum-selector-unramified-normal-closure.md) excludes an unramified normal closure from the surviving conjugate-error case.
