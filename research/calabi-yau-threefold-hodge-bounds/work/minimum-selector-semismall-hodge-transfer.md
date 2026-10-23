# Semismall Hodge transfer for a minimum selector

Date: 2026-10-23. Status: deduction from the semismall decomposition theorem and the established minimum-selector curve budget, pending separate mathematical review. The exceptional contribution to the cohomology of the actual full-ring model is computed by finite covers of its singular curves. After a generic period choice, every component cover is rational: the third intersection-Hodge numbers agree, and the smooth Hodge sum exceeds the target intersection-Hodge sum by the number of exceptional primes, at most five. For a fixed special source with four $A_1$ curves, the unconditional correction is at most twenty. The exact decomposition uses the actual full-ring morphism and its Cartier polarization.

## Setting and statement

Use the setting of [minimum-selector-exceptional-curve-rank.md](minimum-selector-exceptional-curve-rank.md). Thus $X$ is a smooth strict projective Calabi–Yau threefold, $H$ is an actual integral nef minimum movable-volume selector, and

$$
f:X\longrightarrow Y,\qquad H\simeq f^*A
\tag{1}
$$

is its full-ring model with $A$ ample Cartier. Put $V=H^3$, $c=c_2(X)H$, and $r=h^0(X,H)$. Assume $V\ge730$ and $0\le c\le2V+24$. The cited note proves that all fibres of $f$ have dimension at most one, that no exceptional prime maps to a point, and that the one-dimensional singular locus has components $\Gamma_i$ with total transverse ADE rank at most five.

Choose a dense smooth open subset $U_i\subset\Gamma_i$ over which the geometric exceptional curves of a fibre form a locally constant family. If the transverse rank is $N_i$, their permutation monodromy determines a finite étale cover

$$
p_i^\circ:C_i^\circ\longrightarrow U_i
\tag{2}
$$

of degree $N_i$. This cover is allowed to be disconnected. Let $C_i$ be the disjoint union of the smooth projective completions of its connected components; equivalently, normalize $\Gamma_i$ in the finite product of function fields defined by (2). Write

$$
e_i=\#\pi_0(C_i),\qquad
g(C_i)=\sum_{B\in\pi_0(C_i)}g(B),\qquad
e=\sum_i e_i,\qquad G=\sum_i g(C_i).
\tag{3}
$$

Then, as rational pure Hodge structures, there is a decomposition

$$
\boxed{
H^k(X,\mathbf Q)\simeq
IH^k(Y,\mathbf Q)\oplus
\bigoplus_i H^{k-2}(C_i,\mathbf Q)(-1).
}
\tag{4}
$$

Here $IH$ denotes middle-perversity intersection cohomology, and $(-1)$ raises both Hodge indices by one. The formula uses the full permutation cover, including its connected components, rather than a cover trivializing the entire monodromy group.

Define $ih^{p,q}(Y)$ using the pure Hodge structure on $IH^{p+q}(Y,\mathbf Q)$. Equation (4) gives the exact identities

$$
\boxed{
h^{1,1}(X)=ih^{1,1}(Y)+e,\qquad
h^{2,1}(X)=ih^{2,1}(Y)+G.
}
\tag{5}
$$

The number $e$ is precisely the number of exceptional prime divisors of $f$, so $e\le5$. For a special source, no bound on $G$ is asserted for every allowed ADE configuration. The generic-source corollary below gives $G\le e\le5$.

## Semismallness and support

A proper map from a threefold is semismall when the locus with fibre dimension $d$ has codimension at least $2d$. The only positive fibre dimension of $f$ is one. Since $f$ is birational onto a normal variety, its nontrivial fibre locus has codimension at least two. Hence $f$ is semismall.

For a stratum $S$ of a semismall map, a summand supported on its closure can occur only when

$$
2\dim f^{-1}(s)=3-\dim S
\qquad(s\in S).
\tag{6}
$$

Thus the relevant supports here are $Y$ itself and the closures of the one-dimensional strata with one-dimensional fibres. A point with a one-dimensional fibre satisfies $2<3$ and is not relevant. In particular, special fibres over the singular curves, intersections or singular points of those curves, and isolated small exceptional fibres introduce no additional point-supported summand.

With the convention that $IC_Y$ restricts to $\mathbf Q[3]$ on the smooth locus, the semismall decomposition therefore reads

$$
Rf_*\mathbf Q_X[3]\simeq
IC_Y\oplus\bigoplus_i IC_{\Gamma_i}(\mathcal P_i),
\tag{7}
$$

where $\mathcal P_i$ is the rank-$N_i$ permutation local system on the geometric irreducible exceptional curves. As a variation of Hodge structure its fibre is $\mathbf Q(-1)^{N_i}$. The sheaf in (7) is understood without a Tate twist when only rational constructible sheaves are being considered.

The exact support statement and permutation description are supplied by [de Cataldo–Migliorini, *The Hard Lefschetz Theorem and the topology of semismall maps*, Theorem 3.4.1, Remark 3.2.2 and Lemma 3.2.3](https://arxiv.org/pdf/math/0006187#page=18). The Hodge compatibility used here is the support decomposition of [de Cataldo–Migliorini, *The Hodge theory of algebraic maps*, Ann. Sci. Éc. Norm. Sup. 38 (2005), Theorem 2.2.1 and Theorem 2.2.3(a), p. 702](https://www.numdam.org/item/10.1016/j.ansens.2005.07.001.pdf#page=10). In the semismall case there are no other perverse degrees to split. These results justify an equality of Hodge numbers, beyond an equality of Betti numbers.

## From the local system to the component cover

The finite map $p_i:C_i\to\Gamma_i$ extending (2) is small: all its fibres are zero-dimensional. Since $C_i$ is smooth,

$$
Rp_{i*}\mathbf Q_{C_i}[1]
\simeq IC_{\Gamma_i}\bigl((p_i^\circ)_*\mathbf Q_{C_i^\circ}\bigr).
\tag{8}
$$

The local system in (8) is the permutation representation on the fibre of (2). It is canonically self-dual by the pairing for which the component basis is orthonormal; thus choosing top cohomology instead of the dual top homology does not change the local system. The exceptional curves give it Hodge type $(1,1)$, supplying the twist $(-1)$ in (4).

Taking hypercohomology of (7) in degree $k-3$, and using (8), gives

$$
\mathbb H^{k-3}\!\left(\Gamma_i,IC_{\Gamma_i}(\mathcal P_i)\right)
\simeq H^{k-2}(C_i,\mathbf Q)(-1),
\tag{9}
$$

which proves (4). This also explains why the smooth completion, rather than the punctured cover $C_i^\circ$, occurs: the intermediate extension absorbs the local monodromy at the missing points. It creates no separate point term.

Connected components of $C_i^\circ$ are monodromy orbits of geometric exceptional curves. Their closures in $X$ are exactly the exceptional prime divisors dominating $\Gamma_i$. Distinct orbits have distinct irreducible closures, and every exceptional prime occurs this way because point-centred exceptional divisors are absent. Therefore $e$ in (3) counts all exceptional primes. This argument allows nonnormal exceptional divisors.

For another algebraic realization of Hodge compatibility, the semismall projectors are induced by algebraic correspondences in [de Cataldo–Migliorini, *The Chow motive of semismall resolutions*, Theorem 2.4.1](https://arxiv.org/pdf/math/0204067#page=7). The component-cover description identifies the curve part of those projectors; it does not require a global quotient structure on $Y$.

## Four transverse $A_1$ curves

Suppose the singular curve locus has four irreducible components. The established curve-rank budget forces each transverse type to be $A_1$ and gives

$$
\sum_{i=1}^4g(\Gamma_i^\nu)\le16.
\tag{10}
$$

There is one geometric exceptional curve over each general point of $\Gamma_i$. Its component permutation action is trivial. Hence $C_i=\Gamma_i^\nu$, regardless of singularities or intersections of the centres, and $e=4$. Equations (4) and (5) become

$$
\begin{aligned}
H^2(X,\mathbf Q)&\simeq IH^2(Y,\mathbf Q)\oplus\mathbf Q(-1)^4,\\
H^3(X,\mathbf Q)&\simeq IH^3(Y,\mathbf Q)\oplus
\bigoplus_{i=1}^4H^1(\Gamma_i^\nu,\mathbf Q)(-1),\\
h^{1,1}(X)&=ih^{1,1}(Y)+4,\\
h^{2,1}(X)&=ih^{2,1}(Y)+\sum_{i=1}^4g(\Gamma_i^\nu).
\end{aligned}
\tag{11}
$$

In particular,

$$
\boxed{
4\le
\bigl(h^{1,1}(X)+h^{2,1}(X)\bigr)
-\bigl(ih^{1,1}(Y)+ih^{2,1}(Y)\bigr)
\le20.
}
\tag{12}
$$

The corresponding third-Betti-number correction is at most thirty-two. These bounds need no upper bound on the number of special points, on the arithmetic genera of singular centres, or on the number of irreducible components of their special fibres.

The [four-$A_1$ centre-defect budget](four-a1-centre-defect-budget.md) strengthens (10), without any genericity assumption, to

$$
\sum_{i=1}^4\bigl(g(\Gamma_i^\nu)+\delta_i+b_i\bigr)\le16.
\tag{10a}
$$

Here $\delta_i$ is the intrinsic normalization defect of $\Gamma_i$ and $b_i$ is the length of the first-system base scheme restricted to that component. Thus the right side of (12) can be sharpened to $20-\sum_i(\delta_i+b_i)$. This improvement concerns the original centre and does not require deforming the source.

More generally, if diagram monodromy is trivial along every component, then $C_i$ is the disjoint union of $N_i$ copies of $\Gamma_i^\nu$, and

$$
e=\sum_iN_i,\qquad G=\sum_iN_i g(\Gamma_i^\nu).
\tag{13}
$$

For nontrivial monodromy, replacing the component cover in (4) by copies of the centre is not justified. If $B\subset C_i$ is a connected component of degree $d$ over $\Gamma_i^\nu$, Riemann–Hurwitz gives

$$
2g(B)-2=d\bigl(2g(\Gamma_i^\nu)-2\bigr)+\deg R_B.
\tag{14}
$$

Bounding $d\le N_i\le5$ and the genus of the centre alone would not bound $g(B)$ without information on the ramification divisor $R_B$. This note imposes no unproved unramifiedness or normality condition on the component cover.

## Generic-source corollary

The accepted conclusion in [exceptional-surface.md](exceptional-surface.md#literature-input) is that every nonmovable prime divisor $E$ on a sufficiently general smooth source has

$$
q(\widetilde E)\le1
\tag{15}
$$

for a smooth projective resolution $\widetilde E$ of its normalization. This is the modest irregularity bound established there from Wilson's description of persistent nonmovable surfaces and the type-II classification. No claim that every such surface has irregularity zero is needed.

Choose a smooth representative sufficiently general for this property and for the other generic conditions used in the reduction, and then choose a fresh integral big movable divisor attaining the actual minimum positive volume. Move it to an integral nef divisor $H$ on a smooth projective flop model. Property (15) survives this step: strict transform preserves all section spaces of positive multiples of a prime divisor, hence its nonmovability, while resolution irregularity is a birational invariant of the prime surface. The resulting smooth source is again denoted by $X$.

Smooth deformation and smooth Calabi–Yau flops preserve the original Hodge numbers. The minimum movable volume is also unchanged by the established [movable-volume saturation theorem](movable-volume-saturation.md). A transported original polarization need not be identified with the newly selected $H$. If its minimum volume is less than $730$, the bounded-volume branch applies separately by [the uniform birational bound](movable-volume-saturation.md#uniform-birational-bound) and [bounded smooth Calabi–Yau representatives](bounded-birational-cy-model.md). The corollary here concerns the remaining case $V\ge730$, with the same ceiling $0\le c\le2V+24$ and the nonfibred hypotheses of the curve-rank reduction. If a selected representative has a fibred smooth birational model, it belongs instead to the already separated fibred branch.

Every $f$-exceptional prime $E$ is nonmovable. Indeed, for each integer $m\ge0$,

$$
f_*\mathcal O_X(mE)=\mathcal O_Y.
\tag{16}
$$

To check (16), regard a local section as a rational function via the birational map. Its only allowed poles upstairs lie on $E$. On $Y$ it is regular outside the codimension-two centre $f(E)$, so normality extends it across that centre. The opposite inclusion is immediate. Consequently $h^0(X,\mathcal O_X(mE))=1$ and $|mE|$ has only its fixed member for every $m>0$. Equation (15) therefore applies to every exceptional prime.

Let $C_E$ be the connected component of a cover $C_i$ corresponding to $E$. Resolve the normalization of $E$ and factor its map to $\Gamma_i$ through its Stein base. Over $U_i$, normalization separates the geometric exceptional components, including components that meet inside a nonnormal prime surface. The finite Stein factor therefore has exactly the component cover (2) associated with the monodromy orbit of $E$. Its smooth projective completion is $C_E$. The remaining morphism

$$
\widetilde E\longrightarrow C_E
\tag{17}
$$

has geometrically integral generic fibre $\mathbf P^1$. Thus $\widetilde E$ is birational to a ruled surface over $C_E$, and

$$
g(C_E)=q(\widetilde E)\le1.
\tag{18}
$$

The use of the normalization in this argument is essential for a nonnormal exceptional prime. It identifies the actual component-cover genus, rather than merely the normalization genus of its image curve, and imposes no unramifiedness requirement on $C_E\to\Gamma_i^\nu$.

Summing (18) over exceptional primes gives

$$
\boxed{G\le e\le5.}
\tag{19}
$$

Combining with (5), for every one of the fourteen allowed nonempty generic ADE configurations, and also for the empty configuration, one obtains

$$
\boxed{
0\le
\bigl(h^{1,1}(X)+h^{2,1}(X)\bigr)
-\bigl(ih^{1,1}(Y)+ih^{2,1}(Y)\bigr)
=e+G\le2e\le10.
}
\tag{20}
$$

More precisely, $h^{1,1}(X)-ih^{1,1}(Y)=e$ and $h^{2,1}(X)-ih^{2,1}(Y)=G\le e$. In the four-$A_1$ case this generic-source argument improves the correction to $4\le e+G\le8$. The bound of twenty and its centre-defect refinement remain applicable without genericity. The next argument strengthens the generic conclusion without requiring the classification input (15).

## Generic period sharpens the correction to five

The [generic-period argument](generic-period-orthogonality-and-semismall-genus.md) makes a further compatible choice in a full smooth deformation chart. Local Torelli and a countable period-hyperplane exclusion give

$$
H^3(X,\mathbf Q)\cap
\bigl(H^{2,1}(X)\oplus H^{1,2}(X)\bigr)=0.
\tag{21}
$$

This condition persists through smooth flops because their common small target identifies the rational third-cohomology Hodge structures. Thus one can choose the generic source first and then select and make nef an actual minimum divisor, as above.

Every nonzero summand $H^1(C_E,\mathbf Q)(-1)$ in (4) would violate (21). Hence every connected component cover is rational and $G=0$. The final high-volume transfer is

$$
\boxed{
h^{2,1}(X)=ih^{2,1}(Y),\qquad
h^{1,1}(X)=ih^{1,1}(Y)+e,\qquad
0\le e\le5.
}
\tag{22}
$$

In particular the four-$A_1$ correction is exactly four on the selected generic source. The same argument and Riemann–Hurwitz make every centre normalization rational and bound the total ramification degree of all component covers by $2(N-e)\le4$, where $N\le5$ is the total transverse ADE rank. The [period note](generic-period-orthogonality-and-semismall-genus.md#the-component-monodromy-ramification-budget) gives the diagram-orbit calculation. This controls component monodromy, while allowing special fibres with trivial component monodromy.

## What is transferred

Equation (4) keeps the selected morphism, the descended Cartier line bundle, and its actual minimum selector intact. It removes the exceptional curve contribution at the level of pure Hodge structures. The generic-source corollary first chooses a Hodge-equivalent representative and a fresh minimum selector, then applies the same exact decomposition. Neither argument constructs a smooth variety realizing $IH(Y)$ or claims that all exceptional divisors disappear.

The absence of point-supported summands does not mean that isolated small fibres or special-point singularities have no effect on global topology. Their contribution can already be contained in $IH^*(Y)$; for a small resolution with no exceptional divisors, the entire identity is simply $H^*(X)\simeq IH^*(Y)$. No bound on $IH^2(Y)$ or $IH^3(Y)$ follows from the support calculation.

For a representative satisfying the generic period condition in the high-volume branch, an absolute bound for $ih^{1,1}(Y)+ih^{2,1}(Y)$ would therefore transfer to the original smooth Hodge sum with an additive loss of at most five. For a fixed special source the general formula still contains the component-cover genus term; its four-$A_1$ case has the unconditional correction at most twenty, sharpened by (10a). The earlier irregularity argument provides the intermediate bound of ten under its weaker generic condition. The remaining generic-source obstruction is the target intersection cohomology, including the small and special-point geometry already contained in it.

An actual geometric reduction is now supplied by [the finite minimum-selector type-III program](finite-minimum-type-iii-smoothing.md). Each admissible normal rational primitive contraction with $E^3\le6$, followed by a sufficiently general projective smoothing, preserves the carried actual minimum and decreases the exceptional-prime count without decreasing the smooth Hodge sum. Consequently at most five such successful steps occur. Degree-seven, degree-eight, and nonnormal residue remain; the endpoint is small only if every exceptional prime is removed. This program does not identify $IH(Y)$ with the Hodge structure of a smooth deformation.
