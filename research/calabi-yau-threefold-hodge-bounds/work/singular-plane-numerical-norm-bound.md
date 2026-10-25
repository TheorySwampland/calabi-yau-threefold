# Singular plane section and negative norm mass

Date: 2026-10-25. Status: new extension of the direct norm-intersection argument, pending separate mathematical review. The finite-intersection hypothesis on a plane and the target singular locus can be removed. The replacement is negative definiteness of the actual Mumford matrix of its general line sections. A source-null criterion makes this matrix negative definite even with arbitrary target singular curves and arbitrary null-base structure. Mixed horizontal branches and positive-degree vertical fibres remain explicit exceptions.

## Numerical criterion

Let

$$
T=(2,A)\subset Q^4\subset\mathbf P^5,
\qquad 2\le A\le24,
$$

be normal and integral. Retain the signed norm relation and bounded remainder of [the plane graph theorem](plane-intersection-graph-norm-bound.md):

$$
e\Gamma_+\sim e(4-A)h+e\Gamma_-,\qquad
e\Gamma_- = \sum_{i=1}^N n_i\Pi_i+E,
\qquad h^2E\le C,
\tag{1}
$$

where $1\le e\le12$, the divisors $e\Gamma_\pm$ are integral and have disjoint supports, the $n_i$ are positive integers, and $E$ contains none of the distinct planes $\Pi_i$. Assume $N$ is bounded. No condition is imposed on $\Pi_i\cap\operatorname{Sing}T$.

Choose a general hyperplane section $S\subset T$ and put $C_i=\Pi_i\cap S$. The surface $S$ is normal and each $C_i$ is an integral line. Define

$$
M_{ij}=C_i\cdot_{\mathrm{num}}C_j
\tag{2}
$$

using Mumford intersection on the normal surface. If $M$ is negative definite, then

$$
\boxed{n\le(C+24)(-M)^{-1}\mathbf1.}
\tag{3}
$$

For fixed bounds on $A,N,C$, the right side is uniformly bounded. In particular, (3) is a uniform coefficient theorem allowing non-klt singular curves contained in the marked planes and allowing every plane to be non-$\mathbf Q$-Cartier.

The smooth-near-plane graph theorem is the special case

$$
M=G-(A-1)I.
$$

In the singular case it is the actual numerical matrix (2), rather than that combinatorial expression, which must be negative definite.

## Restriction of the norm relation

The bounded hypersurface replacement in [the plane graph theorem](plane-intersection-graph-norm-bound.md#bounded-hypersurface-replacement) applies without a condition on the singular locus. It produces an effective integral Weil divisor $D$ with

$$
D\sim kh+\sum_i n_i\Pi_i,
\qquad 0\le k\le C+24,
\qquad \Pi_i\not\subset\operatorname{Supp}D.
\tag{4}
$$

A general $S$ is normal: Bertini applies away from $\operatorname{Sing}T$, its intersection with that singular locus is finite, and the complete-intersection surface is Cohen–Macaulay. Intersect the prime cycles in (4) with $S$. A rational function expressing (4) restricts to a rational function on $S$. All generic points of the resulting curves lie in the smooth locus of $T$, so its valuations give the restricted linear equivalence of Weil divisors

$$
D_S\sim kh_S+\sum_i n_iC_i.
\tag{5}
$$

Here $D_S$ is effective and contains none of the $C_i$. This cycle argument does not identify a restricted reflexive sheaf with a line bundle, and does not require a Cartier multiple of any $\Pi_i$.

For completeness, on a resolution $r:\widetilde S\to S$ with exceptional curves $E_\alpha$ and exceptional intersection matrix $R$, write

$$
r^*_{\mathrm{num}}C_i
=\widetilde C_i+\sum_\alpha z_{i\alpha}E_\alpha,
\qquad
Rz_i=-\bigl(\widetilde C_iE_\alpha\bigr)_\alpha.
\tag{6}
$$

The matrix $R$ is negative definite with nonnegative off-diagonal entries, so $-R^{-1}$ is entrywise nonnegative. Thus numerical pullback preserves effectivity. For two effective curves with no common component,

$$
C\cdot_{\mathrm{num}}C'
=\widetilde C\widetilde C'
-v_C^{\mathsf T}R^{-1}v_{C'}\ge0.
\tag{7}
$$

Apply (7) to $D_S$ and $C_i$ in (5). Since $h_SC_i=1$,

$$
0\le D_S\cdot_{\mathrm{num}}C_i
=k+\sum_j M_{ij}n_j.
\tag{8}
$$

The off-diagonal entries of $M$ are nonnegative. Hence negative definiteness makes $-M$ a positive-definite matrix with nonpositive off-diagonal entries, whose inverse is entrywise nonnegative. Multiplying $(-M)n\le k\mathbf1$ proves (3).

## Uniformity through singularity variation

The [finite matrix lemma](nonnormal-projection-vertex-bound.md#finite-matrix-lemma) applies to the normal complete-intersection surfaces $S\subset\mathbf P^4$ of degree at most $48$, marked with at most $N$ reduced lines. Their Mumford matrices take only finitely many rational values. The lemma permits arbitrary normal surface singularities; its proof spreads a resolution over finitely many strata and recovers (2) from the exceptional intersection matrix. Rational singularities and a uniform local Cartier index are unnecessary.

Consequently the matrices $(-M)^{-1}$ occurring in the negative-definite sector form a finite set. Formula (3) gives a uniform, though not explicitly evaluated, constant. No semicontinuity assertion for a matrix inverse at a degenerating singularity is used.

One elementary entry bound survives the singular case:

$$
0\le M_{ij}\le1\qquad(i\ne j).
\tag{9}
$$

Indeed, choose a hyperplane containing $\Pi_j$ but not $\Pi_i$. Its intersection with $S$ is an effective Cartier divisor containing $C_j$ and not $C_i$. Subtract $C_j$ and apply (7); its total intersection with $C_i$ is one. No lower bound $M_{ii}\ge1-A$ is asserted for noncanonical surface singularities.

## Source-null sufficient condition

Use the actual-relation source hypotheses of [the null-curve charge theorem](null-curve-nonplane-charge-bound.md): $H=f^*A_Z$ is the free birational minimum selector on the smooth Calabi–Yau source, $f:X\to Z$ is its crepant ample model, the rank-six coordinate image is three-dimensional, positive-degree base curves are generically lci, and $\gamma=0$. Null base curves may be arbitrary.

On a smooth resolution of the normalized coordinate graph over $Z$, write

$$
\pi:Y\to Z,\qquad g:Y\to T,
\qquad L=g^*h=\pi^*A_Z-D.
\tag{10}
$$

For a marked plane $\Pi_i$, impose the following two conditions:

* Every graph divisor dominating $\Pi_i$ has point centre on $Z$.
* No graph divisor with positive-dimensional centre on $Z$ has a line image contained in $\Pi_i$.

Then the numerical matrix of any collection of such planes is negative definite.

To prove this, take a general member of $|L|$, resolve it, and obtain a smooth surface $V$ with maps

$$
\pi_V:V\to Z,\qquad g_V:V\to S,
\qquad \mathcal H=\pi_V^*A_Z.
$$

Every component dominating $C_i$ in the full numerical pullback $g_{V,\mathrm{num}}^*C_i$ comes from a graph divisor dominating $\Pi_i$, so it is contracted by $\pi_V$ by the first condition. Consider the remaining components, which are contracted by $g_V$. A component with positive $\mathcal H$-degree can occur over a general point of $C_i$ only from a graph divisor whose one-dimensional coordinate image is contained in $\Pi_i$. A fixed point image, or an intersection point of that image with $\Pi_i$ when the image is not contained in $\Pi_i$, is avoided by the general target hyperplane.

A graph divisor not exceptional over $Z$ cannot have coordinate image contained in $\Pi_i$: its source prime would carry the three independent linear equations of $\Pi_i$, contradicting minimum-selector divisor-section exclusion. A graph divisor with point centre has finite coordinate map on its source fibre. A remaining graph divisor has curve centre on $Z$; the positive-degree generic-lci hypothesis makes its generic coordinate fibre a line, and a one-dimensional coordinate image must be that line. The second condition excludes precisely this possibility. Curves introduced only by resolving the surface have zero $\mathcal H$-degree. It follows that

$$
\operatorname{Supp}g_{V,\mathrm{num}}^*C_i
\text{ consists of curves contracted by }\pi_V.
\tag{11}
$$

The image surface of $\pi_V$ need not be normal. Factor through its normalization and then take Stein factorization. The resulting normal surface carries the finite pullback of the ample class $A_Z$, and the curves in (11) are exceptional for the birational map from $V$. Their intersection matrix is negative definite.

Numerical pullback under the generically finite map $g_V$ is defined by Stein factorization and surface numerical pullback; its functoriality is the one used in [the vertical-curve correction](mixed-envelope-vertical-curve-elimination.md#relative-numerical-domination). If $e=\deg g_V$, then

$$
\biggl(\sum_i u_i g_{V,\mathrm{num}}^*C_i\biggr)^2
=e\,u^{\mathsf T}Mu.
\tag{12}
$$

For $u\ne0$, the divisor on the left is nonzero: its noncontracted components above the distinct generic points of the $C_i$ cannot cancel. By (11), it belongs to the exceptional negative lattice. Equation (12) proves $M<0$.

This argument accommodates a singular curve of $T$ on every marked plane. It also accommodates arbitrarily complicated null curves on $X$, because a null curve has point image on $Z$.

## Bounded exceptional subset

The preceding two conditions fail on a bounded collection of geometric planes. The count from [the vertical-curve analysis](mixed-envelope-vertical-curve-elimination.md#the-null-lattice-and-affected-plane) extends over $Z$ without a hypothesis on null curves upstairs.

A plane with a curve-centred horizontal inverse divisor consumes at least one unit of the curve charge

$$
b_C\le44-4s.
\tag{13}
$$

For vertical divisors whose line images lie in some marked plane, their slice curves are components of $D|_V$. The generic-lci Segre computation on the smooth generic points of the curve centres gives

$$
\mathcal H(D|_V)=s,
\tag{14}
$$

because $(\pi^*A_Z)^2D=0$ and $\pi^*A_ZD^2=-s$. Point-centred components, including those above null curves of $X$, contribute zero to these mixed intersections. Thus at most $s$ such vertical components have positive $\mathcal H$-degree. A line in $Q^4$ lies in exactly two maximal planes. The union $\mathcal B$ of the two exceptional plane types therefore satisfies

$$
\boxed{|\mathcal B|\le b_C+2s\le44-2s\le44.}
\tag{15}
$$

Only vertical curves over the marked plane union are counted in (14). There is no assertion here that every coordinate-contracted source divisor has line image; for a source divisor whose image lies in a marked plane, divisor-section exclusion already supplies the needed contradiction.

Let $G$ be the negatively marked planes outside $\mathcal B$ and $B$ those in $\mathcal B$. Partition the numerical matrix accordingly. Then $M_{GG}$ is negative definite and (8) gives

$$
\boxed{
n_G\le(-M_{GG})^{-1}
\bigl((C+24)\mathbf1+M_{GB}n_B\bigr).
}
\tag{16}
$$

All matrices in (16) range through finite sets. Hence a bound on the negative norm coefficients on at most forty-four exceptional planes bounds every remaining plane coefficient. If no negatively marked plane belongs to $\mathcal B$, (3) closes the entire negative-plane mass directly.

## Hodge consequence and remaining gap

In the source setting above, take $C=546838$ and $N\le27648$ from [the Gorenstein discrepancy budget](gorenstein-rees-discrepancy-bound.md). If the actual Mumford matrix is negative definite, including in the source-null sufficient case, (3) bounds

$$
\deg B_{\mathrm{total}}\le757956+\sum_i n_i.
$$

The accepted tame-cover compactification and birational Hodge injection therefore give a uniform bound on both source Hodge numbers. This extends the plane graph closure to singular curves on marked planes.

The criterion does not show that every actual matrix is negative definite. In particular, point-centred horizontal branches alone do not suffice: a positive-degree vertical line fibre can enter the full numerical pullback of a plane curve. Nor does a bound on the number of exceptional planes in (15) bound their coefficients. The remaining task is coefficient control on the planes in $\mathcal B$, or a geometric exclusion of the nonnegative directions of their coupled matrix.

## Spectral continuation

The [positive-spectrum theorem](plane-positive-spectrum-volume-bound.md) bounds the original selector volume when a selected Mumford matrix has a positive eigenvalue and its numerical pullbacks have no positive-degree vertical correction. Horizontal curve-centred branches remain allowed. Its bound is $H^3\le es^2/\lambda_{\max}(M)$, uniformly over the bounded marked-surface family.

For a zero eigenvalue, the [kernel-pencil theorem](plane-kernel-rational-pencil-bound.md) gives $H^3\le588$ on a normal $(2,3)$ target when the marked planes meet its singular locus finitely and have no positive-degree vertical correction. Its target Riemann–Roch step requires a Cartier kernel divisor; this note's numerical pullback alone does not supply that condition at a singular point. The theorem also treats the eight-plane three-regular kernel on a $(2,4)$ target, with bound $84$. Arbitrary null curves and isolated source defects remain allowed through the reflexive source-pencil argument.

The [first-jet reduction](vertical-plane-first-jet-defect.md) locates vertical line images over smooth reduced positive base curves at a nonempty finite conormal-evaluation defect of length at most twenty-four. It does not bound the higher point-supported structure there, and its local calculation rules out using that length alone as a bound for the vertical correction.

The [whole-line Cartier theorem](vertical-plane-cartier-line-bound.md) subsequently controls vertical coefficients by the target normal bundle along the entire image line, retaining arbitrary source point defects and generically nonreduced lci base curves. The independent [pushforward theorem](plane-kernel-pushforward-volume-bound.md) cancels all unbounded point-plane coefficients against a nef Cartier pencil class orthogonal to their images, so a complete cubic Cartier kernel block is volume-bounded even with arbitrary vertical corrections. The Cartier qualification cannot be replaced by the finite matrix statement: [an explicit normal cubic target](cubic-noncartier-kernel-obstruction.md) has two rigid planes and the matrix $\frac12\left(\begin{smallmatrix}-1&1\\1&-1\end{smallmatrix}\right)$, but its kernel is not $\mathbf Q$-Cartier and has no pencil in any reflexive power. That last target is not claimed to arise from an actual Calabi–Yau source.

The [elliptic-height norm theorem](elliptic-plane-height-norm-bound.md) bounds the signed negative coefficients in that two-plane $\widetilde E_7$ configuration when the kernel has positive height on the exceptional elliptic surface. It uses the actual bounded-remainder norm relation and global degree growth, rather than Cartier descent. The fixed recorded target satisfies the height condition; a family conclusion retains the theorem's bounded resolved-data and finite-intersection-type hypotheses.

The [several-kernel extension](multiple-plane-height-norm-bound.md) treats any negative-semidefinite marked matrix. It decomposes the coefficient vector into bounded offsets and one nonnegative scalar per connected zero block. A positive intersection-height witness on an exceptional surface for each zero block bounds all those scalars simultaneously. Distinct blocks have disjoint generic exceptional configurations, preventing cancellation; an effective-divisor height estimate works for arbitrary fibred exceptional surfaces. If only some blocks have witnesses, their total scalar is at most a constant times one plus the square root of the remaining mass. The theorem does not prove positivity for every kernel.

For the cubic two-plane $\widetilde E_7$ sector, [trace exclusion](cubic-elliptic-trace-exclusion.md) proves that the exceptional elliptic surface is always rational. Height zero therefore yields a Cartier pencil after a multiple of order at most six. That pencil gives a source volume bound when it is orthogonal to every point-centred plane image, including when the pair is a complete zero block of the full point-plane matrix. Height-zero traces in other configurations and uncontrolled positive-spectrum vertical corrections remain open.

The latter gaps concern this norm route. The independent [canonical moving-volume theorem](canonical-moving-volume-bound.md) now bounds every actual minimum selector with $c_2(X)H\ge2H^3-8$, including the full high-Chern source setting of this note. No plane-matrix case remains an active obstruction in that source branch.
