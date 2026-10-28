# Polarized smoothing and the persistent nodal obstruction

Date: 2026-10-28. Status: exact global smoothing criterion applied to the small ample model, with polarization and Chern-transfer arguments below, pending separate mathematical review. The result supplies actual global polarized Gorenstein smoothings in a specified sector. It does not assume that every isolated cDV singularity can be smoothed simultaneously on a projective Calabi–Yau model.

## Setup and result

Let

$$
f:X\longrightarrow Y,
\qquad H=f^*A,
\qquad V=H^3,
\qquad c=c_2(X)H,
\tag{1}
$$

where $X$ is a smooth strict projective Calabi–Yau threefold, $f$ is projective, small and crepant, $Y$ has isolated terminal Gorenstein singularities, and $A$ is ample Cartier. These are the models produced in [nef-model-hodge-transfer.md](nef-model-hodge-transfer.md) for the large-volume residual minimum. No extra factoriality assumption is made on $Y$.

Let $I$ be its original ordinary double points and let $N\subset H_2(X,\mathbf C)$ be the span of all exceptional curve components over its nonordinary singular points. For $i\in I$, write $C_i\simeq\mathbf P^1$ for the exceptional curve and $\bar c_i$ for its class modulo $N$.

**Polarized smoothing theorem.** There is a projective polarized Gorenstein smoothing of $(Y,A)$ if and only if

$$
\boxed{\sum_{i\in I}a_i\bar c_i=0
\quad\text{for coefficients }a_i\in\mathbf C^*
\text{ at every node}.}
\tag{2}
$$

The empty relation is allowed. In particular, the theorem produces an actual smoothing whenever $Y$ has no ordinary double points. It also applies to a primitive small contraction except for a single rational curve contracted to a single ordinary double point.

For a smooth fibre $Y_t$ with extended ample line bundle $A_t$,

$$
\boxed{A_t^3=V,\qquad c_2(Y_t)A_t=c.}
\tag{3}
$$

If $\mu_p$ is the Milnor number of a singular point and $n_p$ is the number of irreducible curves in its reduced small-resolution fibre, put

$$
\Delta=\sum_{p\in\operatorname{Sing}Y}(\mu_p+n_p).
$$

Then

$$
\boxed{e(X)=e(Y_t)+\Delta.}
\tag{4}
$$

Consequently the smooth very-ample Euler inequality transfers to the original nef polarization in this sector. In particular,

$$
\boxed{e(X)+36c\ge\Delta\quad\text{if }V>1,}
\tag{5}
$$

and $e(X)+48c\ge\Delta$ holds without that volume restriction. The constants use uniform very-ampleness on the smooth fibre; no very-ampleness assertion for $H$ on $X$ is made.

There is a different, persistent obstruction when $Y$ is nodal and fails (2). Every sufficiently small deformation of the smooth source carrying the class $H$ retains the exceptional $(-1,-1)$ curves and their homology relations. Its corresponding small contraction therefore remains nodal and nonsmoothable. A deformation of this fixed polarized source does not automatically bypass the obstruction.

## The global production theorem

The exact criterion (2), including the topology of the quotient by $N$, is proved from primary sources in [small-model-smoothing-criterion.md](small-model-smoothing-criterion.md). Its input is [Namikawa, *Stratified local moduli of Calabi–Yau threefolds*, Theorem 2.5](https://archive.mpim-bonn.mpg.de/id/eprint/3412/1/preprint_1995_6.pdf). Resolve only the original nodes to obtain a partial resolution $Z$; then

$$
H_2(Z,\mathbf C)=H_2(X,\mathbf C)/N.
$$

Namikawa's theorem gives the necessary and sufficient relation in this group. The partial resolution need not be projective; the smoothing and its polarization concern the original projective $Y$.

[Friedman–Laza, *Deformations of singular Fano and Calabi–Yau varieties*, arXiv:2203.04823v7, Theorem 0.8 and Corollary 5.10](https://arxiv.org/html/2203.04823v7#S5), also supplies a global deformation smoothing every original nonordinary singularity while remaining locally trivial at the original nodes. Thus nonordinary points can be removed globally, not just locally. Their terminal necessity discussion in Remark 5.11 agrees with Namikawa's criterion.

The relation must have no zero coefficient. Equivalently, each $\bar c_i$ must belong to the span of the remaining node classes. A nonzero kernel with a forced zero coordinate is insufficient. A node class outside that span is called a coloop in the companion note.

The criterion does not follow from projectivity of the small resolution. Indeed, a nontrivial projective small resolution has a non-$\mathbf Q$-factorial target, so the automatic smoothing theorem for $\mathbf Q$-factorial targets is not a shortcut here. The companion note records that distinction and the exact primitive-contraction exception.

## Polarization and relative canonical class

Rational singularities and the crepant resolution give

$$
H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0,
\qquad\omega_Y\simeq\mathcal O_Y.
\tag{6}
$$

Suppose first that a global analytic smoothing $\mathcal Y\to\Delta$ has been supplied by the cited theorem. The obstruction to extending a line bundle through a square-zero deformation lies in $H^2(Y,\mathcal O_Y)$, while the ambiguity of an extension lies in $H^1(Y,\mathcal O_Y)$. This follows directly from the units exact sequence; see [Stacks Project, Picard groups of thickenings](https://stacks.math.columbia.edu/tag/0C6Q). Thus the forgetful deformation map for the pair $(Y,A)$ is formally étale at the given polarization. The relative Picard space yields an actual extension $\mathcal A$ after shrinking the disk, unique up to a line bundle from the base.

Ampleness is open in a proper family. Hence $\mathcal A$ is relatively ample after another shrinking. A sufficiently large fixed power has vanishing higher cohomology and gives a relative projective embedding. This produces an actual polarized projective analytic family, whose fibres are projective varieties. If an algebraic curve base is desired, use the local moduli of polarized varieties, or the corresponding Hilbert scheme with the line bundle retained: the nonempty smoothing locus contains an algebraic curve through the central point after an étale base change. The argument does not replace $A$ by an unidentified rational class.

The central singularities are hypersurface singularities. Their flat deformations remain local complete intersections near the central fibre, so the relative dualizing sheaf is invertible. In particular the smoothing is Gorenstein, and hence $\mathbf Q$-Gorenstein with index one.

The relative canonical bundle is actually trivial after shrinking. Upper semicontinuity preserves the two vanishings in (6). Connected fibres have $h^0(\mathcal O)=1$, and the constant Euler characteristic $\chi(\mathcal O)=0$ then gives $h^3(\mathcal O)=1$. Relative duality makes the space of relative canonical sections a line bundle on the disk. Its evaluation map is an isomorphism over the central fibre because $\omega_Y\simeq\mathcal O_Y$; properness and openness make it an isomorphism nearby. A line bundle on the small disk is trivial. Thus

$$
\omega_{\mathcal Y/\Delta}\simeq\mathcal O_{\mathcal Y},
\qquad H^1(Y_t,\mathcal O)=H^2(Y_t,\mathcal O)=0.
\tag{7}
$$

The smooth fibres are strict projective Calabi–Yau threefolds. There is no additional polarization obstruction beyond the actual global smoothing criterion (2).

## Exact Chern transfer

Projection formula and $Rf_*\mathcal O_X=\mathcal O_Y$ identify

$$
\chi(Y,mA)=\chi(X,mH)
=\frac{V}{6}m^3+\frac{c}{12}m
\quad(m\in\mathbf Z).
\tag{8}
$$

Flatness of the polarized family preserves this Hilbert polynomial. Riemann–Roch on its smooth Calabi–Yau fibre gives

$$
\chi(Y_t,mA_t)
=\frac{A_t^3}{6}m^3+\frac{c_2(Y_t)A_t}{12}m.
$$

Comparing coefficients proves (3). In particular the number $c$ is the original source pairing, not a newly chosen Chern invariant on the smoothing. This also agrees with the existing identity $c=\widehat c_2(Y)A$ for the isolated small model.

For (4), a reduced small-resolution fibre is a rational tree with Euler characteristic $1+n_p$, while the local Milnor fibre has Euler characteristic $1-\mu_p$. Replacing the same singular neighbourhoods gives their difference $\mu_p+n_p$. The local formula, including its intrinsic virtual-Chern version that does not require smoothing, is treated in [small-resolution-euler-charge.md](small-resolution-euler-charge.md). It is used here only after an actual global smoothing has been produced.

The small-map decomposition theorem still gives $H^k(X,\mathbf Q)\simeq IH^k(Y,\mathbf Q)$. It does **not** identify these groups with $H^k(Y_t,\mathbf Q)$. In particular (4) says

$$
e_{IH}(Y)=e(Y_t)+\Delta.
\tag{9}
$$

## The transferred Euler inequality

Let $q$ be a positive integer for which $qA_t$ is very ample. [Kanazawa, *Chern bounds and tangent geometry of polarized Calabi–Yau threefolds*, arXiv:2609.17513v2, Theorem 5.3](https://arxiv.org/html/2609.17513v2#S5.SS2), applied to the actual smooth fibre, gives

$$
e(Y_t)+6q\,c_2(Y_t)A_t\ge0.
$$

Using (3) and (4),

$$
\boxed{e(X)+6q c\ge\Delta.}
\tag{10}
$$

Uniform choices of $q$ are available on the smooth fibre. [Gallego–Purnaprajna, *Very Ampleness and Higher Syzygies for Algebraic Surfaces and Calabi–Yau Threefolds*, Part 2, Corollary 2.8](https://arxiv.org/pdf/alg-geom/9703036v3), implies that $8A_t$ is very ample for any ample $A_t$, and $6A_t$ is very ample when $A_t^3>1$. These are the $p=0$ cases of the stated normal-generation bounds. They prove (5) and its unrestricted counterpart. The latter result is used only for a smooth fibre; no terminal factoriality hypothesis has been silently applied to the central $Y$.

If $A$ is already very ample on $Y$, relative very ampleness is open, so $A_t$ itself is very ample and (10) sharpens to $e(X)+6c\ge\Delta$. This is a separate hypothesis, not a consequence of ampleness.

For the high-volume residual models, $V>1$ is automatic. Therefore the smoothing route gives

$$
h^{2,1}(X)
\le h^{1,1}(X)+18c-\frac\Delta2.
\tag{11}
$$

The positive local correction helps this inequality. It does not bound the Picard number or the Hodge sum absolutely.

## The precise Hodge correction

Let $k$ be the dimension of the span in $H_2(X,\mathbf Q)$ of all exceptional curves. Collapsing the rational trees gives $b_2(Y)=b_2(X)-k$. The Milnor fibres of isolated three-dimensional hypersurface singularities are two-connected; comparison with the link and the common exterior gives $b_2(Y_t)=b_2(Y)$. Since both smooth varieties are strict Calabi–Yau,

$$
\begin{aligned}
h^{1,1}(X)&=h^{1,1}(Y_t)+k,\\
h^{2,1}(X)&=h^{2,1}(Y_t)+k-\frac\Delta2,\\
h^{1,1}(X)+h^{2,1}(X)
&=h^{1,1}(Y_t)+h^{2,1}(Y_t)+2k-\frac\Delta2.
\end{aligned}
\tag{12}
$$

For a nodal transition with $n$ nodes, $\Delta=2n$, recovering the usual correction $2k-n$ for the Hodge sum. Thus a bound for the smooth fibre's Hodge sum is not by itself an identical bound for the resolution's sum. The exceptional rank still has to be controlled, or its contribution dominated by another estimate.

## Persistence under deformation of the resolved source

Assume now that $Y$ is nodal. Its exceptional curves are disjoint and

$$
N_{C_i/X}\simeq\mathcal O_{\mathbf P^1}(-1)^{\oplus2},
\qquad
H^0(C_i,N_{C_i/X})=H^1(C_i,N_{C_i/X})=0.
\tag{13}
$$

Let $\mathcal X\to B$ be any sufficiently small smooth deformation of $X$. The relative Hilbert space of each $C_i$ is étale over $B$ at that curve: the relative tangent and obstruction groups are the two groups in (13). Hence, after shrinking or taking an étale neighbourhood, every $C_i$ extends uniquely to a family of curves $C_{i,b}\subset X_b$. This is the application of [Kodaira, *On Stability of Compact Submanifolds of Complex Manifolds*, Amer. J. Math. 85 (1963), 79–94](https://doi.org/10.2307/2373187). The curves remain disjoint rational curves with normal bundle $\mathcal O(-1)^{\oplus2}$.

The class $H$ extends to a line bundle $\mathcal H$ because $H^2(X,\mathcal O_X)=0$. Fix a sufficiently divisible $m$ such that $mH$ is generated. Kawamata–Viehweg vanishing gives $H^j(X,mH)=0$ for $j>0$. Cohomology and base change extend its sections, and surjectivity of evaluation is open in the proper family. Thus $mH_b$ remains generated after shrinking. Its cube is positive and constant, so $H_b$ is nef and big. The full relative section ring defines the corresponding ample contractions.

Intersection numbers are constant:

$$
H_b\cdot C_{i,b}=H\cdot C_i=0.
$$

Consequently these curves are still contracted. Away from their neighbourhoods the original contraction is an isomorphism, a property that persists after shrinking. Locally, contraction of the retained $(-1,-1)$ curve is the ordinary double point. Hence the nearby ample models have the same nodal configuration; this construction does not supply a smoothing direction of their target nodes.

Ehresmann transport identifies the classes $[C_{i,b}]$ with the original $[C_i]$. The kernel of their relation map is therefore constant. If the original nodal model fails (2), the nearby contractions of this polarized source fail it as well:

$$
\boxed{\text{a nodal obstruction cannot be removed by a small deformation of }(X,H).}
\tag{14}
$$

This is a local statement in the deformation space of the fixed resolved polarized source. It does not exclude a change of contraction, a different divisor class, a non-small transition, or a path through a different singular boundary. It also does not contradict smoothing $Y$ when (2) holds: the smoothing direction of $Y$ then does not lift to a simultaneous small resolution with the same curves.

## The remaining obstruction

For a fixed small ample model, (2) is an exact test using finitely many actual curve classes. A nonsmoothable model has at least one node class independent of the others modulo the nonordinary span. Such independent node classes are linearly independent of one another, so their number is at most the relative exceptional rank and hence at most $h^{1,1}(X)-1$. This is not a uniform bound; the same unresolved Picard number appears.

The established progress has three parts: actual polarized smoothings are produced when the exact relation holds; Chern data transfer without a correction and Euler/IH data with the explicit positive correction; and the purely nodal obstruction persists under the most direct source deformation. A universal conclusion would still require controlling the essential nodal configuration, changing the ample contraction in a justified way, or obtaining the needed singular Euler inequality without smoothing. The latter local-jet route is separate from this note.

No absolute Hodge bound is proved here.
