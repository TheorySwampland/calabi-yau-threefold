# Uniform Mori chamber bound for a rigid boundary

Date: 2026-10-23. Status: new deduction from the Choi–Li–Zhou family theorem cited below, which is a new external input and has not been independently reviewed in this research task. Conditional on that input, the normal canonical Fano target sector of the generically lci rank-six projection branch is uniformly Hodge bounded. Combining this with the existing nonuniruled theorem covers every normal canonical target in that branch. No bound for the original selector volume or for the full Calabi–Yau class is asserted.

## Result

Retain the free birational minimum-selector, high-Chern and generic-lci hypotheses of the [mixed linkage budget](minimum-selector-mixed-linkage-budget.md). Suppose additionally that the three-dimensional coordinate image is normal and canonical and has the form

$$
T=Q^4\cap\{F_A=0\}\subset\mathbf P^5,
\qquad A\in\{2,3\}.
\tag{1}
$$

Put $h=\mathcal O_T(1)$. Thus $T$ is Gorenstein Fano, with $-K_T=(4-A)h$, $h^3=2A$, and

$$
-K_Th^2\le8.
\tag{2}
$$

Let $e\le12$ be the projection degree and let $\Gamma=\Gamma^+-\Gamma^-$ be its canonical norm boundary, as in the [negative-mass branch theorem](norm-negative-mass-branch-bound.md). Then there is a constant $J_0$, independent of $X$, the relation and $T$, such that

$$
\boxed{h^2\Gamma^-\le J_0.}
\tag{3}
$$

Consequently the sources $X$ in this sector have uniformly bounded $h^{1,1}(X)+h^{2,1}(X)$. The bound is existential. The proof does not require uniform Cox-generator degrees.

The argument is a general bounded-family principle: on finitely many Mori chamber models, a uniformly bounded effective offset cannot cancel arbitrarily large fixed coefficients of a rigid effective boundary cone.

The [fixed-target Cox-ring companion](fixed-target-cox-rigid-boundary-bound.md) gives an independent argument for an individual target. The present note supplies the uniformity across the target family through Mori chambers.

## New family input

Use Choi–Li–Zhou, [*Variation of cones of divisors in a family of varieties — Fano type case*, arXiv:2504.04109v7, dated 11 October 2026](https://arxiv.org/html/2504.04109v7). The required statements are:

* Theorem 1.2(i): a projective family with a dense set of klt weak Fano fibres is relatively of Fano type after shrinking.
* Theorem 1.4: after a dominant generically finite base change and shrinking, there is a fibrewise small $\mathbf Q$-factorialization, with the stated identifications of numerical divisor spaces.
* Theorem 1.6: relative MMPs restrict to fibre MMPs, and fibre MMPs arise relatively.
* Proposition 5.8: the effective Mori chambers, including their exceptional prime divisors, are identified under restriction.

Their Proposition 5.1 gives finitely many relative birational contractions. Apply these statements on each irreducible base component and then use Noetherian induction on the omitted closed subsets. This produces finitely many families after generically finite covers. These are additional family results, not consequences merely of finite generation of each individual Cox ring.

The canonical Fano fibres in (1) satisfy Theorem 1.2(i). Their small $\mathbf Q$-factorializations are canonical weak Fano: if $\tau:Y\to T$ is such a map, then

$$
K_Y=\tau^*K_T.
\tag{4}
$$

Thus the same family input applies after this replacement. In particular no terminal or $\mathbf Q$-factorial hypothesis on the original $T$ is imposed.

## Finite marked family

The complete intersections (1) belong to a fixed projective parameter family. Restrict to the normal canonical members under consideration and perform the finite stratification above. Write one resulting family as

$$
\tau:\mathcal Y\longrightarrow\mathcal T\longrightarrow S,
\tag{5}
$$

where every $\tau_s:Y_s\to T_s$ is small and $\mathbf Q$-factorial and the total space $\mathcal Y$ is $\mathbf Q$-factorial. Let $H=\tau^*h$ denote the pulled-back relative hyperplane line bundle.

The [exceptional-discrepancy note](minimum-selector-exceptional-discrepancy-budget.md#rigidity-of-the-plane-cone-on-a-normal-target) supplies two properties of the relevant fibres: there are finitely many contained planes, and every effective integral combination of them has exactly one section. The established uniform plane count is at most $27648$.

The relative Hilbert scheme of contained planes is proper with finite fibres on this locus. After further finite stratification and generically finite covers, its reduced geometric points can be labelled. Taking their relative strict transforms gives finitely many marked prime divisors

$$
B_1,\ldots,B_r\subset\mathcal Y,
\qquad H_s^2B_{i,s}=1.
\tag{6}
$$

Shrink and flatten so that these restrictions are prime and include every plane on each relevant fibre. Nilpotents in the plane Hilbert scheme do not affect this support marking. The cover labels its distinct geometric points; it does not require the original Hilbert scheme to be reduced.

All numerical classes in (6) are now fixed under the family identifications. Smallness preserves reflexive divisorial sections, so the rigidity statement becomes

$$
h^0\!\left(Y_s,\mathcal O_{Y_s}\!\left(\sum_i m_iB_{i,s}\right)\right)=1
\quad(m_i\in\mathbf Z_{\ge0}).
\tag{7}
$$

For these $\mathbf Q$-factorial Fano-type fibres, $\operatorname{Pic}(Y_s)_{\mathbf Q}=N^1(Y_s)_{\mathbf Q}$. Thus numerical equality of rational divisor classes is rational linear equivalence; no varying $\operatorname{Pic}^0$ term enters the rigidity or fixed-part argument.

Define the marked plane cone

$$
\mathcal P=\sum_i\mathbf R_{\ge0}[B_i]\subset N^1(\mathcal Y/S).
\tag{8}
$$

## Uniform linear negative part

Work on one of the finitely many marked families. Choose the finitely many full-dimensional closed effective Mori chambers, using $\mathbf Q$-factorial birational MMP models for their targets. For a corresponding relative birational contraction

$$
g:\mathcal Y\dashrightarrow\mathcal Z/S,
\tag{9}
$$

take a common resolution $p:\mathcal W\to\mathcal Y$, $q:\mathcal W\to\mathcal Z$. The trace pullback is $g^*=p_*q^*$. The chamber decomposition has the form

$$
\mathcal C_g=g^*\operatorname{Nef}(\mathcal Z/S)
+\sum_{j=1}^{k_g}\mathbf R_{\ge0}[E_{g,j}],
\tag{10}
$$

where $E_{g,j}$ are the $g$-exceptional primes. Its Zariski decomposition is given by the rational linear maps

$$
P_g(D)=g^*g_*D,
\qquad
N_g(D)=D-P_g(D)
=\sum_j n_{g,j}(D)E_{g,j}
\quad(D\in\mathcal C_g).
\tag{11}
$$

Here $N_g$ is understood as a divisor in the span of the labelled exceptional primes, not merely as its numerical class. The usual independence of exceptional divisor classes makes its coefficients well defined. The formula on a chamber boundary is the restriction of the full-dimensional chamber formula. Non-$\mathbf Q$-factorial final ample models are unnecessary for defining (11).

These linear maps are uniform in the family. Indeed, the maps in (9) are finitely many actual relative maps. Resolve their graphs and stratify so that each graph resolution restricts to a common resolution on every fibre. Pushforward and trace pullback then commute with restriction on divisor classes. The relative exceptional primes remain prime on fibres, and the family theorem accounts for every fibre exceptional prime. Thus (10) and (11) restrict with the same coefficient matrices. Further finite stratification fixes which exceptional primes coincide with the marked planes in (6).

This also proves uniformity of the degree functional

$$
\ell(D)=H_s^2D.
\tag{12}
$$

For a finite collection of relative divisor classes, clear their Cartier indices and use constancy of intersection numbers in a flat projective family. Consequently the same rational linear functional (12) applies to every fibre. This construction concerns the given hyperplane polarization; it does not replace it by an uncontrolled ample divisor on $Y_s$.

For an effective divisor $G$ of class $D\in\mathcal C_g$, its coefficients dominate those of the divisorial fixed part:

$$
G\ge N_g(D).
\tag{13}
$$

For rational classes this follows by taking sufficiently divisible multiples of the Mori chamber Zariski decomposition. In particular it applies to the rational norm divisors used below. The fixed-part maps extend linearly and continuously to the closed chambers.

## Compact effective offset

The effective cone of $Y_s$ is rational polyhedral and is generated by finitely many nonzero effective divisor classes. For every prime divisor $E\subset Y_s$, smallness of $\tau_s$ gives a prime surface image on $T_s$, and therefore

$$
H_s^2E=h_s^2(\tau_s)_*E>0.
\tag{14}
$$

In particular there is no $H_s^2$-null effective ray. After choosing effective generators of the fixed cone, (14) makes $\ell$ strictly positive on the cone minus its vertex. Hence, for every fixed $U\ge0$, the set

$$
K_U=\{D\in\operatorname{Eff}(Y_s):\ell(D)\le U\}
\tag{15}
$$

is compact in the fixed numerical divisor space. The same compact set works throughout the marked family. Taking the maximum over the finitely many families gives uniform estimates. This is the step for which smallness, rather than an arbitrary resolution of $T$, matters.

## Rigidity and recession

Equation (7) implies that every rational effective plane combination has zero movable part and is its own divisorial fixed part. Therefore, on any chamber meeting $\mathcal P$,

$$
P_g(p)=0,
\qquad N_g(p)=p
\quad(p\in\mathcal C_g\cap\mathcal P).
\tag{16}
$$

For real $p$, approximate within the rational polyhedral intersection $\mathcal C_g\cap\mathcal P$ by rational classes and use linearity. On the right of (16), retain the actual marked divisor coefficients. Rigidity ensures the divisor identity, not only numerical equivalence.

Fix $U$. Consider rational effective divisors $G$, effective offsets $D$ with $[D]\in K_U$, and nonnegative rational plane combinations

$$
n=\sum_i b_iB_{i,s},
\qquad G\sim_{\mathbf Q}D+n,
\qquad\operatorname{Supp}G\cap\operatorname{Supp}n
\text{ contains no common prime divisor}.
\tag{17}
$$

Then the mass $\ell(n)=\sum_i b_i$ is uniformly bounded.

Suppose otherwise. Pass to one marked family, one closed chamber $\mathcal C_g$ containing $[D_k+n_k]$, and a subsequence such that

$$
t_k=\sum_i b_{k,i}\longrightarrow\infty,
\qquad
\frac{b_{k,i}}{t_k}\longrightarrow\lambda_i,
\qquad
\lambda_i\ge0,\quad\sum_i\lambda_i=1.
\tag{18}
$$

Compactness of the offsets gives $[D_k]/t_k\to0$. Thus

$$
\frac{[D_k+n_k]}{t_k}\longrightarrow
p=\sum_i\lambda_i[B_i]\in\mathcal C_g\cap\mathcal P,
\qquad\ell(p)=1.
\tag{19}
$$

Apply the fixed linear map $N_g$. By (16),

$$
\frac{N_g([D_k+n_k])}{t_k}
\longrightarrow N_g(p)=\sum_i\lambda_iB_i.
\tag{20}
$$

Choose $i$ with $\lambda_i>0$. For large $k$, both $b_{k,i}>0$ and the coefficient of $B_{i,s_k}$ in $N_g([D_k+n_k])$ are positive. Equation (13) forces $G_k$ to contain this plane. This contradicts the disjointness in (17), proving the uniform bound. In particular, the argument does not infer a coefficient bound merely from a finite support.

There is also a finite linear-programming formulation. For each chamber $\mathcal C_g$ and subset $I\subset\{1,\ldots,r\}$, impose the rational linear conditions

$$
D\in K_U,\qquad b_i\ge0\ (i\in I),\qquad b_i=0\ (i\notin I),
\qquad D+\sum_i b_i[B_i]\in\mathcal C_g,
\tag{21}
$$

and require the coefficient of $B_i$ in $N_g(D+\sum_jb_j[B_j])$ to vanish for every $i\in I$. Every instance of (17) belongs to this polyhedron for its active plane subset. A recession direction has zero offset component because $K_U$ is compact. Its remaining component is a nonnegative plane combination $p\in\mathcal C_g$, so (16) makes its fixed coefficient at each active plane equal to that plane coefficient of $p$. The imposed zero conditions force the recession direction to vanish. Each nonempty polyhedron is therefore bounded. There are finitely many chambers, active subsets and marked families, so the maxima of $\sum_i b_i$ give a single finite constant. No effective computation of those chamber data is claimed.

## Application to the norm boundary

Decompose the negative norm part into its plane and nonplane parts:

$$
\Gamma^-=n+R,
\qquad n\text{ supported on planes},
\qquad R\text{ supported on nonplanes}.
\tag{22}
$$

The [exceptional discrepancy budget](minimum-selector-exceptional-discrepancy-budget.md#global-canonical-charge) gives

$$
h^2R\le\frac{273463}{e}.
\tag{23}
$$

The norm identity $K_T+\Gamma\sim_{\mathbf Q}0$ gives, on the small model,

$$
\Gamma^+\sim_{\mathbf Q}(-K_Y+R)+n.
\tag{24}
$$

Here and below use strict transforms for the boundary divisors. The class $D=[-K_Y+R]$ is effective, and (2), (23) give

$$
\ell(D)\le8+\frac{273463}{e}\le273471.
\tag{25}
$$

By definition of the coefficientwise positive and negative parts, $\Gamma^+$ and $n$ have no common prime. Apply (17) with $U=273471$ to obtain a uniform bound for $\ell(n)$. Adding (23) proves (3).

Finally, the reduced coordinate-exceptional surface union has degree at most $118817$, and the projection degree is at most twelve. The [negative-mass branch theorem](norm-negative-mass-branch-bound.md#result), followed by its tame-cover compactification and birational Hodge injection, gives the asserted full Hodge bound. One may use the uniform support estimate

$$
\deg B_{\mathrm{total}}\le393456+12\sup\ell(n),
\tag{26}
$$

without attempting to compute the existential chamber constant.

## Scope

**Normal canonical target corollary.** Retain the stated rank-six source hypotheses, but allow any normal canonical coordinate target $T\in|\mathcal O_{Q^4}(A)|$. Then the sources are uniformly Hodge bounded, conditional on the new Choi–Li–Zhou input for the Fano case.

Indeed, the nondegenerate coordinate image has $A\ge2$. The cases $A=2,3$ are proved above. If $A\ge4$, choose a smooth resolution $\rho:\widehat T\to T$. Gorenstein adjunction and canonicalness give

$$
K_{\widehat T}\sim\rho^*((A-4)h)+E,
\qquad E\ge0.
\tag{27}
$$

Thus $K_{\widehat T}$ is pseudoeffective and $\widehat T$ is nonuniruled by the accepted BDPP criterion. The [nonuniruled branch-support theorem](minimum-selector-nonuniruled-branch-support.md) supplies the full Hodge bound in this case. Its target-degree and projection-degree bounds remain the existing uniform bounds, so combining the two sectors gives one uniform Hodge constant.

The later [intrinsic quadric reduction](general-quadric-canonical-reduction.md) proves canonicalness from normality when $A=2$ and shows that a noncanonical normal $(2,3)$ target has a non-klt curve. Canonicalness is still an additional assumption in the other normal cases of this corollary. For these normal complete intersections, Gorensteinness makes klt equivalent to canonical because discrepancies are integral. The independent [normal $\mathbf Q$-factorial target theorem](minimum-selector-q-factorial-target-bound.md) closes that sector by excluding all planes, without requiring a Fano-type or Cox-ring assertion for non-klt targets.

Within this sector the coefficient bound uses the new Choi–Li–Zhou family input, the accepted plane-cone rigidity and nonplane discrepancy budget, and the compactness argument above. It does not establish a global selector-volume bound or solve the original Hodge-boundedness problem.

## Null-base and remaining-target continuation

The [Gorenstein Rees discrepancy extension](gorenstein-rees-discrepancy-bound.md) carries this chamber argument to actual genuine rank-six relations with three-dimensional image, generically lci positive-degree base curves and $\gamma=0$, allowing arbitrary null-base structure on a free birational minimum selector in the high-Chern range. The negative nonplane degree is then at most $546838/e$. Replace the compact offset in (25) by

$$
\ell(D)\le8+\frac{546838}{e}\le546846.
$$

The reduced exceptional surface support has degree at most $209942$, and the branch-support replacement is $757956+eJ_{\mathrm{pp}}$. The same finite-chamber argument bounds the plane part uniformly, so the normal canonical target conclusion persists with these larger constants. The [completed theta witness transport](null-serre-curve-numerical-descent.md#witness-transport) supplies the required positive-degree generic-lci and $\gamma=0$ conditions, together with $s_\Delta\le2$, on general relations in the whole components reached by the stated $j=6$ endpoint construction when its coordinate image is three-dimensional. No theta-witness existence in every high-Chern row is inferred.

After the intrinsic and $\mathbf Q$-factorial target reductions cited above, the remaining normal sector is uniruled, non-klt and non-$\mathbf Q$-factorial with an actual point-plane image. In the Fano range this requires a $(2,3)$ target with a non-klt curve; normal noncanonical targets with $A\ge4$ remain outside the present theorem. For the nonnormal sector, the [normalization conductor budget](minimum-selector-normalization-conductor-budget.md) bounds the conductor degree by $1058$ and gives a bounded offset in the normalized norm relation. It does not furnish the finite chamber or fixed-part control needed to bound the remaining plane coefficients there.
