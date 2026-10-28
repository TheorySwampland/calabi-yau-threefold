# Selector projection and extraction support

Date: 2026-10-28. Status: new general geometric bridge, with proof below, pending separate mathematical review. The inherited results are used in their recorded scope. No case calculation, independent audit, base-reduction hypothesis, or canonical-target replacement is introduced.

The full extraction-support criterion closes a geometric subcase of the old projection problem: for a bounded-degree map defined by a section-atomic system, it is enough that every extracted surface lie in a linear subspace of codimension at least two. The entire extraction divisor then has Iitaka dimension zero on a smooth target, including the new divisors introduced when resolving a nonnormal or non-klt target. Neither a coefficient bound for the old negative plane mass nor vanishing of the conjugate intersection error is needed.

This is a general theorem, but it does not close the remaining unrestricted selector problem. The old high-Chern source branch with degree at most twelve was subsequently volume bounded by another route. In the currently relevant growing-deficit branch, the available spinor degree bound grows with that deficit. The full weighted section ring supplies an actual rational target with extraction dimension zero, but its degree is exactly four times the unknown selector volume.

## Actual projection and extraction divisor

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $H$ be an integral divisor, and let

$$
W\subset H^0(X,H),\qquad a=\dim W,
$$

define a dominant generically finite rational map

$$
\phi_W:X\dashrightarrow T\subset\mathbf P(W^*),
\qquad \dim T=3,
\qquad e=[\mathbf C(X):\mathbf C(T)].
\tag{1}
$$

The target is the actual reduced coordinate image. Write

$$
\nu:N=T^\nu\longrightarrow T,
\qquad p:Z\longrightarrow N
\tag{2}
$$

for its normalization and the finite normalization in $\mathbf C(X)$. Define the reduced Weil divisor

$$
B=\sum_{\substack{P\subset N\text{ prime}:\\
\text{some prime of }Z\text{ above }P\text{ is exceptional over }X}}P.
\tag{3}
$$

Every exceptional sheet is included, even over a target prime with a zero or positive norm coefficient. No assertion that $K_N$ or $B$ is separately $\mathbf Q$-Cartier is made.

When the coordinate system has no fixed divisor, take its normalized graph

$$
\pi_0:Y_0=\operatorname{Nor}(\operatorname{Bl}_{I_W}X)\longrightarrow X,
\qquad f_0:Y_0\longrightarrow T.
\tag{4}
$$

The support $\nu(B)$ is exactly the reduced union of the two-dimensional images of the $\pi_0$-exceptional prime divisors. Indeed, $f_0$ factors through $Z$, and $Y_0\to Z$ is proper birational. A prime on $Z$ has a strict transform on $Y_0$, unchanged at its generic valuation; it is exceptional over $X$ precisely when that strict transform is. Every such prime on the normalized coordinate blowup has positive coordinate-ideal order, so it is a component of the actual coordinate divisor. Conversely, a $\pi_0$-exceptional prime with surface image is not contracted by the birational map to $Z$ and supplies a component of (3).

Additional divisors introduced after resolving $Y_0$ have image of dimension at most one on $Y_0$, and therefore at most one on $T$. They do not add a surface to $\nu(B)$. They can become divisorial after changing the target; the next argument retains those target-resolution divisors separately.

## Whole-support rigidity on a singular target

**Lemma.** Suppose every rational function with poles supported on $B$ is constant; equivalently,

$$
H^0\bigl(N,\mathcal O_N(mB)\bigr)=\mathbf C
\qquad(m\ge0),
\tag{5}
$$

where the sheaf is the reflexive divisorial sheaf. For any smooth projective resolution $\rho:S\to N$, let $E_S$ be the full extraction-image divisor of the normalization of $S$ in $\mathbf C(X)$. Then

$$
\boxed{H^0(S,mE_S)=\mathbf C\quad(m\ge0),
\qquad \kappa(S,E_S)=0.}
\tag{6}
$$

**Proof.** Put

$$
F_S=\widetilde B+\operatorname{Exc}(\rho)_{\mathrm{red}}.
$$

Every component of $E_S$ which is not $\rho$-exceptional is the strict transform of a prime on $N$. Its extension valuations in $\mathbf C(X)$ are unchanged, so that prime belongs to $B$. Thus

$$
E_S\le F_S.
\tag{7}
$$

The inequalities at strict transforms of prime divisors of $N$ give inclusions of rational-function spaces

$$
H^0(S,mE_S)
\subseteq H^0(S,mF_S)
\subseteq H^0\bigl(N,\mathcal O_N(mB)\bigr)=\mathbf C.
\tag{8}
$$

The constant section exists because all divisors are effective. This proves (6). There is no pullback of the possibly non-$\mathbf Q$-Cartier divisor $B$ in this argument. $\square$

A direct geometric sufficient condition for (5) is

$$
\boxed{\text{no prime divisor on }X\text{ has its rational-map image contained in }B\subset N.}
\tag{9}
$$

To prove this, let $u$ be a section in (5), viewed as a rational function on $N$. Normality makes it regular on $N\setminus B$. Properness of $N$ defines the rational map at the generic point of every prime divisor of smooth $X$. By (9), each such point maps outside $B$, so the pullback of $u$ has no divisorial pole on $X$. Normality and projectivity of $X$ make that pullback constant; dominance makes $u$ constant.

Condition (9) includes source divisors whose image is a curve or a point. Checking only that every sheet above the generic point of each component of $B$ is exceptional would omit those source divisors. Similarly, the lemma requires rigidity for the entire support together. Individual rigidity of its components is not substituted for (5).

## Atomicity gives the geometric condition

Assume the section-atomic property

$$
\boxed{h^0(X,H-D)\le1
\quad\text{for every nonzero effective divisor }D.}
\tag{10}
$$

For the actual minimum positive integral movable-volume selector in a nonfibred smooth flop class, this is the inherited [divisor-section exclusion](../../calabi-yau-threefold-hodge-bounds/work/free-minimum-reduced-vertex-bound.md#divisor-section-exclusion). The argument below only uses (10), so it also applies to another polarization whenever that property is independently available.

Since $a\ge4$, (10) first shows that $W$ has no fixed prime divisor. Next, no prime divisor $D\subset X$ can have coordinate image contained in a linear subspace of codimension at least two in $\mathbf P(W^*)$. Two independent linear forms vanishing on that image give two independent sections of $H-D$, contradicting (10). This exclusion applies to every dimension of the coordinate image of $D$.

Consequently,

$$
\boxed{
\dim\langle\nu(P)\rangle\le a-3\quad\text{for every component }P\subset B
\quad\Longrightarrow\quad (9).
}
\tag{11}
$$

Here the spans are taken in $\mathbf P(W^*)=\mathbf P^{a-1}$. Apply (8) to obtain $\kappa(S,E_S)=0$ on every smooth target resolution.

**Theorem.** Fix $M\ge1$. Suppose (1), (10), and (11) hold, $e\le M$, and $T$ is uniruled. Then the Hodge sum of $X$ is bounded by a constant depending only on $M$. If the target field has a rationally connected model, $X$ has an integral big movable divisor of volume at most the constant $V(M)$ of [the full extraction-support theorem](extraction-support-bound.md). When $H$ is the actual minimum selector, this gives

$$
\boxed{H^3\le V(M).}
\tag{12}
$$

The theorem imposes no generic-lci, reduced-base, complete-base reduction, target normality, target canonical-singularity, or norm-sign hypothesis. Its hypotheses must still include the actual degree bound $e\le M$.

**Proof.** Normalizing and resolving preserve the target function field, uniruledness, and $e$. Equations (8) and (11) give the full support hypothesis of the extraction theorem on the resulting smooth target. For a rationally connected target, that theorem gives the movable-volume conclusion and its Hodge bound. The minimum property gives (12).

For an uniruled target, the inherited [rational-image reduction](../../calabi-yau-threefold-hodge-bounds/work/rational-map-divisorial-base-criterion.md#boundedness-and-scope) makes its smooth model rationally connected when $\pi_1(X)$ is finite. This uses the Kollár–Larsen theorem on the finite simply connected cover of $X$; it does not change the field degree in (1), because the cover is used only to establish rational connectedness of the original target. The infinite-fundamental-group source class already has Hodge sum at most $22$. Taking the larger bound proves the stated uniruled-target conclusion. $\square$

The same implication holds with (5) or (9) in place of the linear-span condition (11). Thus the linear condition is a concrete way to prove the whole-support hypothesis, not a characterization of it.

## Low-rank geometric consequence

For a genuine rank-six relation, the actual target is

$$
T\subset Q^4\subset\mathbf P^5.
$$

The theorem applies when every extraction-surface image spans at most a $\mathbf P^3$. This includes all-plane extraction support and allows nonplane surfaces in a $\mathbf P^3$. The target may be nonnormal; its normalization can have split primes over one geometric surface. All are retained in (3) and (8).

Only the two-dimensional images of coordinate-exceptional divisors enter this span test. A coordinate-exceptional divisor with curve image need not satisfy a span restriction. New divisorial images created by resolving the target are already included in $\operatorname{Exc}(\rho)$ in (7). This is weaker than the earlier [conjugate-plane coefficient hypothesis](../../calabi-yau-threefold-hodge-bounds/work/minimum-selector-conjugate-plane-reduction.md), which put the span restriction on every component of the coordinate divisor and sought equality of its Galois conjugates.

The new proof obtains the Hodge conclusion directly. It does not claim that the old conjugate intersection error vanishes or that the original coordinate map becomes a morphism. Arbitrary multiplicities, unbounded plane coefficients, mixed point-centered and curve-centered sheets, and singular curves on target planes are harmless once the full surface support satisfies (11).

For an eight-coordinate map, the same criterion is a span bound of $\mathbf P^5$ for every extraction surface. The [rank-eight halfspinor reduction](../../calabi-yau-threefold-hodge-bounds/work/rank-eight-halfspinor-reduction.md) does not supply a uniform degree bound or this support condition in general. Smooth six-quadric embeddings and their already established boundedness are a separate branch.

For a genuine rank-five map with three-dimensional image, the target is a smooth $Q^3\subset\mathbf P^4$. The span threshold would be $\mathbf P^2$. A surface with such a span would be a plane, which the smooth $Q^3$ does not contain. In that case the linear-span criterion simply requires absence of extraction surfaces; it does not remove the arbitrary rank-five base problem by itself.

## Normal closure gives another sufficient test

Put $F=\mathbf C(X)$ and $K=\mathbf C(T)$, and let $L/K$ be the normal closure of $F/K$. The new [normal-closure theorem](non-general-type-normal-closure.md) gives

$$
\begin{cases}
\kappa(L)=1\text{ or }2
&\Longrightarrow X\text{ has a fibred smooth Calabi–Yau flop model},\\
\kappa(L)=0,\ e\le M,\ K\text{ rationally connected}
&\Longrightarrow X\text{ is uniformly Hodge bounded in terms of }M.
\end{cases}
\tag{13}
$$

The first implication needs no degree bound and no uniruledness assumption on $T$. In particular it applies to an actual low-Chern or weighted-source projection even when its degree is not controlled. A source already in the nonfibred residual class therefore has

$$
\boxed{\kappa(L)\in\{0,3\}.}
\tag{14}
$$

The old [unramified-normal-closure theorem](../../calabi-yau-threefold-hodge-bounds/work/minimum-selector-unramified-normal-closure.md) required the normalization of $X$ in $L$ to be unramified in codimension one. Equation (13) permits divisorial ramification. Thus, for a bounded-degree uniruled projection, a surviving obstruction now requires a general-type normal closure, rather than merely a ramified one. The possible degree-zero-Kodaira branch of a ramified closure is covered as well.

This extension concerns the final boundedness conclusion; it does not extend the old equality of conjugate coordinate divisors. The source volume forms can have positive orders coming from ramification over genuine source divisors.

The comparison with [intrinsic extraction dimension](extraction-production.md) is one-sided:

$$
\kappa_{\mathrm{exc}}(X/K)\le\kappa(L).
\tag{15}
$$

Our atomicity argument proves $\kappa_{\mathrm{exc}}(X/K)=0$ directly. It does not prove $\kappa(L)=0$. A map satisfying the support criterion may still have a general-type normal closure; that possibility is not an obstruction to applying the extraction theorem.

## Exact scope of the inherited degree budget

Write

$$
V=H^3,\qquad c=c_2(X)H,\qquad
\delta=\max\left\{0,\frac{2V-c}{4}\right\}.
\tag{16}
$$

For the old free birational minimum selector in the high-Chern range $c\ge2V$, a general genuine rank-six relation with three-dimensional image and generically lci curve base has, on its actual graph,

$$
L_W^3=2\alpha e\le48,
\qquad T\in|\mathcal O_{Q^4}(\alpha)|,
\qquad \alpha\ge2,
\qquad e\le12.
\tag{17}
$$

These are the [mixed-linkage bounds](../../calabi-yau-threefold-hodge-bounds/work/minimum-selector-mixed-linkage-budget.md). The [Gorenstein-center extension](../../calabi-yau-threefold-hodge-bounds/work/gorenstein-rees-discrepancy-bound.md) retains them with arbitrary null-base structure when the positive-degree base curves are generically lci and the full-evaluation excess is zero. Neither extension supplies those source hypotheses for every relation.

Combining (17) with the theorem above closes all uniruled target types in that source setting whenever the extraction surfaces span at most $\mathbf P^3$. In particular it does not need the canonical or $\mathbf Q$-factorial target hypotheses from earlier negative-mass arguments. Combining (17) with (13) covers every non-general-type normal closure, including ramified ones.

There is an essential chronological qualification. The later [parameterized canonical moving-volume theorem](../../calabi-yau-threefold-hodge-bounds/work/parameterized-canonical-moving-volume-bound.md) already proves

$$
\boxed{V\le F(\delta)\le81(\delta+12)^2,}
\tag{18}
$$

including $V\le6927$ when $c\ge2V$ and $V\le10112$ when $c\ge2V-8$. It permits nonfree selectors and arbitrary complete-base dimension. Thus (17) is a clean application of the new mechanism across the old bad target types, but not a newly closed unbounded source sector in the latest inherited status.

For the actually remaining growing-deficit regime, the [low-Chern spinor identity](../../calabi-yau-threefold-hodge-bounds/work/lower-chern-rank-six-deficit-budget.md#exact-deficit-identity), under its separate free-selector and generic-base hypotheses, is

$$
L_W^3+\overline z_E+\overline z_F+4s+4\zeta+6b
=48+4\delta+6\gamma,
\qquad L_W^3=2\alpha e,
\tag{19}
$$

where all displayed correction terms are nonnegative and $\gamma$ is the actual full-evaluation excess. When its separately required vanishing $\gamma=0$ holds, (19) gives only

$$
\boxed{e\le12+\delta.}
\tag{20}
$$

By (18), an unbounded-volume sequence must have $\delta\to\infty$. Substituting (20) into a bound depending on $e$ therefore gives no absolute bound. It is not legitimate to carry $e\le12$ from (17) into this low-Chern source.

Actual rank-six production does not fill this gap. The weighted-ring result can produce a genuine rank-six relation when

$$
c+6w>V+48+3w_r,
\qquad
w_r=s_2(r-3)+s_2(r-2)+s_2(r-1)-5,
\tag{21}
$$

with $r=h^0(H)$ and primitive quartic count $w$. It does not supply freeness, generic lci structure, $\gamma=0$, a bounded $e$, or (11). A two-dimensional coordinate image is already in the inherited [surface-image Hodge bound](../../calabi-yau-threefold-hodge-bounds/work/minimum-selector-surface-projection-bound.md), with arbitrary base scheme. The unresolved application here is a three-dimensional image with all the additional quantities in (19) retained.

Likewise, the [complete-base selection obstruction](../../calabi-yau-threefold-hodge-bounds/work/rank-six-complete-base-selection-obstruction.md) must not be reversed: in its high-volume high-Chern scope, every rank-five or rank-six relation has coordinate ideal with integral closure different from the complete base ideal. Neither the new support theorem nor weighted generation establishes equality of those ideals. The present atomicity argument works with the actual extra coordinate base.

## What the full weighted ring supplies

The companion [weighted projection calculation](weighted-normalization-projection.md) keeps the actual source geometry

$$
X\longrightarrow Y=\operatorname{Proj}R,
\qquad R=\bigoplus_{m\ge0}H^0(X,mH),
\qquad H=f^*A,
\tag{22}
$$

where $Y$ is the canonical Gorenstein cDV full-ring model and $A$ is ample Cartier. Its actual regular parameters of weights $(1,1,2,2)$ give a finite map

$$
Y\longrightarrow\mathbf P(1,1,2,2),
\qquad
\boxed{e=4V,\qquad\kappa_{\mathrm{exc}}=0.}
\tag{23}
$$

The degree is the rank $4V$ of $R$ over that parameter polynomial algebra. Every prime on $Y$ is represented on $X$ under the actual birational morphism (22). After resolving the weighted target, new extraction images lie only in its exceptional divisor, which has Iitaka dimension zero. Four general sections of the free $2A$ instead give a finite map to $\mathbf P^3$ of degree $8V$ and extraction support zero on $\mathbf P^3$ itself.

Thus full weighted-ring control really produces the nonbig-support condition. Its degree estimate is circular for the proposed uniform-volume application. The finite birational normalization through the cubic subalgebra $\mathbf C[R_1,R_2,R_3]$ does not improve this: that model has function field $\mathbf C(X)$, hence a target birational to the Calabi–Yau source rather than a rationally connected target.

The three models in question must be distinguished:

| Model | Actual relation to $X$ | Consequence available here |
| --- | --- | --- |
| Full weighted $Y=\operatorname{Proj}R$ | Crepant birational morphism | Canonical Gorenstein cDV geometry; no rationally connected target by itself. |
| Weighted parameter target | Finite image of $Y$ | Rational target and extraction dimension zero; degree $4V$. |
| Six-coordinate target $T$ | Rational subsystem image, resolved by its own graph | Actual extraction divisor (3); its degree and singularities require the separate projection argument. |

In particular, the full model's cDV theorem gives no canonical-singularity assertion for $T$ or its normalization. The latest full-cone vanishing $T_R^1(-m)=0$ for $m\ge4$ gives no nonzero negative tangent, controlled coordinate subsystem, or non-general-type normal closure. These facts are established in the cited weighted calculation without discarding the primitive quartic generators or their Francia contribution.

## Remaining geometric obstruction

For a fixed bounded-degree map to an uniruled target, the new tests give genuine alternatives:

* Nonbig intrinsic extraction support gives a uniform Hodge bound, regardless of the canonical norm signs.
* A normal closure of Kodaira dimension one or two gives a fibred smooth flop model, even without the degree bound.
* A normal closure of Kodaira dimension zero gives the bounded-degree Hodge conclusion.
* Whole extraction-surface support avoided by every source prime, in particular support satisfying the atomic span criterion, has extraction dimension zero even on an arbitrarily singular coordinate target.

Consequently a source escaping these bounds through a degree-at-most-$M$ uniruled projection must have intrinsic extraction dimension three and a general-type normal closure. For an atomic rank-six system, it must also have a genuine source prime whose coordinate image is contained in an extracted surface and spans at least $\mathbf P^4$. To see the source-prime assertion, if every source prime avoided the full divisor $B$, (8) would force extraction dimension zero. Atomicity then gives the span lower bound for the offending image. The image may be a surface or a curve; a check only at the generic points of the extracted surfaces is insufficient.

The bounded reduced support and bounded nonplane charge in the older spinor work do not exclude this configuration. They do not bound the Iitaka dimension of the whole support after the uncontrolled part is added. The new argument therefore removes the old need to control plane coefficients in the stated support subcase, but does not turn individual plane rigidity or a support-degree bound into a general nonbigness theorem.

For the unrestricted problem, the missing input remains an actual rationally connected subfield of uniformly bounded degree with nonbig intrinsic extraction support, or another uniform treatment of the growing-degree/general-type-closure regime. The full weighted parameter map settles the support half with degree proportional to $V$; the old low-Chern spinor map has potentially smaller degree but currently only the deficit-dependent bound (20). Neither supplies the required absolute quantifier.
