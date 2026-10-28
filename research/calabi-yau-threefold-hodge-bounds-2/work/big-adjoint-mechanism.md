# An intrinsic completed-adjoint model

Date: 2026-10-28. Status: new specialized deduction with a complete argument below, pending separate mathematical review. In the intrinsic big extraction branch, a finite, explicitly described extraction produces a completed-adjoint section ring that is unchanged on every higher target. Its canonical model and its minimum volume are intrinsic to the field inclusion. This removes a second target-model optimization problem; it does not give a uniform Hodge bound.

## Result

Let $X$ be a smooth projective Calabi–Yau threefold, put $L=\mathbf C(X)$, and fix a subfield $K\subset L$ of finite degree $e\ge2$. Rational connectedness of a model of $K$ is not needed for the construction. Start with a smooth projective model $S$ satisfying the [source divisor saturation condition](extraction-production.md#source-divisor-saturation): every prime divisor of $X$ has a divisorial centre on $S$. Resolve the norm boundary and extraction support; saturation persists.

Let $E$ be the actual reduced extraction support on $S$, let $\Gamma$ be the canonical norm sub-boundary, and assume $\operatorname{Supp}\Gamma\cup E$ is simple normal crossing. Set

$$
\delta=\frac1{2e},\qquad
B_S=\Gamma^++\delta E,\qquad
D_S=K_S+B_S\sim_{\mathbf Q}\Gamma^-+\delta E.
\tag{1}
$$

Assume $\kappa_{\rm exc}(X/K)=3$. Thus $D_S$ is big by the [extraction-support theorem](extraction-support-bound.md).

**Theorem.** There is a projective birational morphism $\pi:T\to S$, with $T$ normal and $\mathbf Q$-factorial, having the following properties.

* The morphism extracts a finite list of monomial valuations over strata of $\operatorname{Supp}\Gamma^+$. For each extracted valuation, let $w_1,\ldots,w_c$ be its primitive positive integral weights, where $c=2$ or $3$, and put

    $$
    W=\sum_iw_i,\qquad
    V=\sum_{D_i\subset E}w_i.
    $$

    Then

    $$
    \boxed{V\ge2,\qquad 2W+V\le2e-2,\qquad W\le e-2.}
    \tag{2}
    $$

* Define the actual norm boundary and extraction support on $T$, and put $B_T=\Gamma_T^++\delta E_T$. The pair $(T,B_T)$ is $1/e$-lc. For every higher normal $\mathbf Q$-factorial model $\rho:U\to T$, with the same completion convention,

    $$
    \boxed{K_U+B_U=\rho^*(K_T+B_T)+F_U,
    \qquad F_U\ge0\text{ is }\rho\text{-exceptional}.}
    \tag{3}
    $$

* Every smooth log resolution of $T$ realizes the minimum of $\operatorname{vol}(K_{S'}+B_{S'})$ over all smooth log-smooth projective target models $S'$ of $K$. All higher completed-adjoint section rings agree, after a common Veronese. Their log canonical model is independent of the initial saturated target.

If $s_c$ is the number of irreducible codimension-$c$ strata of $\operatorname{Supp}\Gamma^+$ on the starting target, the number of extracted valuations is at most

$$
\boxed{s_2\binom{e-2}{2}+s_3\binom{e-2}{3}.}
\tag{4}
$$

The binomial coefficient is zero when its lower argument exceeds its upper argument. In particular, **for $e\le3$ the starting saturated log-smooth completion already has the intrinsic minimum ring and volume**. No volume-reducing extraction is possible.

The construction is a concrete instance of the finite-extraction preparation used for boundary b-divisors. The specialized content here is the norm-discrepancy formula, the weighted estimate (2), and the resulting intrinsic completion attached to $X/K$.

## A sharper discrepancy bound after saturation

For a prime target divisor $Q$, the norm formula is

$$
\gamma_Q=1-\frac1e\sum_{F\mid Q}f_FA_X(F).
\tag{5}
$$

If $Q\not\subset E$, all extensions are represented on $X$, and $A_X(F)=1$. If $Q\subset E$, at least one extension is exceptional over smooth $X$, and hence has integer log discrepancy at least two. Therefore

$$
Q\not\subset E:\quad 0\le\gamma_Q\le1-\frac1e,
\qquad
Q\subset E:\quad \gamma_Q\le1-\frac2e.
\tag{6}
$$

For $e\ge2$, the coefficients $b_Q$ of $B_S$ consequently satisfy

$$
Q\not\subset E:\quad b_Q\le1-\frac1e,
\qquad
Q\subset E:\quad b_Q\le1-\frac3{2e}.
\tag{7}
$$

For the second inequality, use $b_Q=\gamma_Q+\delta$ when $\gamma_Q>0$, and $b_Q=\delta\le1-3\delta$ otherwise. Since the pair is log smooth, it is $1/e$-lc.

This sharpening uses the actual extraction support. On a resolution of an unsaturated target, adding every exceptional divisor can include fully represented valuations, and the stronger estimate need not hold for that enlarged support.

## The coefficient prescribed at an exceptional valuation

Let $v$ be a divisorial valuation exceptional over $S$. Source saturation implies that **every** extension of $v$ to $L$ is exceptional over $X$. Thus $v$ belongs to the extraction support on every target on which it appears as a prime.

Write

$$
a(v)=A_{S,\Gamma}(v).
$$

Crepant compatibility of the norm boundary gives $\gamma_v=1-a(v)$. The completion prescribes the coefficient

$$
b(v)=\max\{1-a(v),0\}+\delta
\tag{8}
$$

at that prime. Define its completion discrepancy by

$$
\begin{aligned}
d_S(v)
&=A_{S,B_S}(v)-(1-b(v))\\
&=A_{S,B_S}(v)-\min\{a(v),1\}+\delta\\
&=\max\{a(v)-1,0\}-v(\Gamma^-)-\delta v(E)+\delta.
\end{aligned}
\tag{9}
$$

For any model $\pi:T\to S$ extracting specified primes, this is exactly the coefficient formula

$$
K_T+B_T=\pi^*(K_S+B_S)+
\sum_{v\text{ extracted}}d_S(v)E_v.
\tag{10}
$$

The valuations that can introduce a negative exceptional correction form

$$
\mathcal V_-:=\{v\text{ exceptional over }S:d_S(v)<0\}.
\tag{11}
$$

An extraction with a negative correction need not strictly decrease volume: the correction can be absorbed by an existing fixed part. The construction extracts all candidates in (11), so no test of strict volume decrease or order-dependent optimization is needed.

## The finite weighted list

If $v\in\mathcal V_-$, then $b(v)\ge\delta$ and (9) imply

$$
A_{S,B_S}(v)<1-b(v)\le1-\delta<1.
\tag{12}
$$

The monomial-retraction argument used in [extraction-production.md](extraction-production.md#finite-list-from-a-log-smooth-norm-boundary) applies to the log-smooth pair $(S,B_S)$. For completeness, if $w_i=v(D_i)$ along the boundary components containing the centre, then

$$
A_{S,B_S}(v)=q+\sum_iw_i(1-b_i),
\qquad q\in\mathbf Z_{\ge0},
\tag{13}
$$

and $q=0$ precisely for a monomial valuation. A nonmonomial valuation has $q\ge1$, contradicting (12). A centre outside the boundary has discrepancy at least two. Thus $v$ is monomial at a codimension-two or codimension-three boundary stratum.

No component with $\gamma_i\le0$ can occur at this stratum. Such a component belongs to $E$ and has $b_i=\delta$; its contribution to (13) is at least $1-\delta$, while another component contributes positively. This contradicts (12). The stratum therefore belongs to $\operatorname{Supp}\Gamma^+$, and $v(\Gamma^-)=0$.

Put $W=\sum_iw_i$ and $V=\sum_{D_i\subset E}w_i$. Formula (9) now becomes

$$
d_S(v)=\max\{a(v)-1,0\}+\delta(1-V).
\tag{14}
$$

Its negativity requires $V\ge2$. The norm estimate (6) gives

$$
a(v)=\sum_iw_i(1-\gamma_i)
\ge\frac{W+V}{e}.
\tag{15}
$$

Consequently

$$
A_{S,B_S}(v)=a(v)-\delta V
\ge\frac{2W+V}{2e}.
\tag{16}
$$

Combining (12) and (16) gives the strict inequality $2W+V<2e-1$. Integrality yields (2). A stratum and its primitive weight vector determine one valuation. There are at most $\binom{e-2}{c}$ positive integral ordered $c$-tuples with sum at most $e-2$, before imposing primitivity or the stronger constraints. This proves finiteness and (4).

The estimate involves the actual stratum counts. It supplies no uniform bound on $s_2$ or $s_3$ across Calabi–Yau sources.

## Extraction and stability

Extract precisely the finite set $\mathcal V_-$ on a projective $\mathbf Q$-factorial toroidal model $\pi:T\to S$. This can be done by successively inserting the corresponding rational rays into the cone complex of the simple-normal-crossing pair. A star subdivision is projective, preserves simpliciality, and adds only its chosen ray; hence the resulting model is $\mathbf Q$-factorial and introduces no other exceptional prime. These are the standard toroidal facts recorded in [Chan et al., *The minimal model program for b-log canonical divisors and applications*, §4.3, preceding Lemma 4.10](https://web.maths.unsw.edu.au/~danielch/paper/brauermmp.pdf), published in *Mathematische Zeitschrift* 303 (2023), Article 87.

Set

$$
C_T:=\sum_{v\in\mathcal V_-}d_S(v)E_v\le0.
$$

Equation (10) gives

$$
K_T+B_T=\pi^*D_S+C_T.
\tag{17}
$$

Every component of $C_T$ is $\mathbf Q$-Cartier. For every divisorial valuation $w$ over $T$, effectivity of $-C_T$ gives $w(C_T)\le0$. Therefore

$$
A_{T,B_T}(w)
=A_{S,B_S}(w)-w(C_T)
\ge A_{S,B_S}(w)\ge\frac1e.
\tag{18}
$$

The actual completion $B_T$ is effective by definition, and $(T,B_T)$ is $1/e$-lc. This discrepancy comparison also explains why extracting only the prescribed negative corrections is useful.

Now let $w$ be exceptional over $T$. It is exceptional over $S$ and does not belong to $\mathcal V_-$, because every member of that list has become a prime on $T$. The prescribed coefficient $b(w)$ depends only on the valuation and the source $X$, not on the target model. Hence

$$
\begin{aligned}
d_T(w)
&=A_{T,B_T}(w)-(1-b(w))\\
&=d_S(w)-w(C_T)\ge0.
\end{aligned}
\tag{19}
$$

This proves (3) for every higher $\mathbf Q$-factorial model. In particular, if $U$ is a smooth log resolution of $T$, adding the effective exceptional divisor in (3) changes neither the section ring, after clearing denominators, nor the volume. The prime-divisor proof is elementary: sections on $U$ push down to sections on $T$, while the pullback of an effective $\mathbf Q$-Cartier divisor on $T$ remains effective and may be augmented by $F_U$.

A smooth resolution may itself have negative completion corrections over some still higher model. Those corrections are then absorbed by the exceptional fixed part already introduced during resolution. The uniform effective-correction statement (3) is asserted on the $\mathbf Q$-factorial model $T$; equality of section rings is what persists on all its smooth resolutions.

## The intrinsic ring and minimum volume

For a birational morphism $f:U\to S'$ between smooth targets, the norm boundary and extraction support retain their coefficients at all strict transforms. Thus

$$
f_*(K_U+B_U)=K_{S'}+B_{S'}
\tag{20}
$$

when canonical divisors are chosen from a common rational top form. The prime-divisor test for sections gives

$$
H^0\bigl(U,m(K_U+B_U)\bigr)
\subseteq
H^0\bigl(S',m(K_{S'}+B_{S'})\bigr)
\tag{21}
$$

for divisible $m$, and consequently

$$
\operatorname{vol}(K_U+B_U)
\le\operatorname{vol}(K_{S'}+B_{S'}).
\tag{22}
$$

Take a smooth common resolution $U$ of $T$ and any other smooth log-smooth target $S'$. By (3), its volume is the volume on $T$; by (22), that volume is no greater than the volume on $S'$. Hence

$$
\boxed{v_{\rm comp}(X/K):=
\min_{S'}\operatorname{vol}(K_{S'}+\Gamma_{S'}^++\delta E_{S'})
=\operatorname{vol}(K_T+B_T)>0.}
\tag{23}
$$

A smooth resolution $U$ of $T$ is still source saturated, so $\kappa(U,E_U)=\kappa_{\rm exc}(X/K)=3$. Its completed adjoint is big, and (3) shows that the minimum in (23) is positive. The same common-resolution argument, using equality of section rings over either prepared target, proves that the stabilized ring is intrinsic, up to the natural common Veronese convention. This is stronger than merely attaining a volume minimum.

Apply the supplied *Minimal models and Mori fibre spaces for generalized log canonical Q-pairs*, 2026-09-24, source commit `1581d4c`, [Corollary `cor:ordinary`](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex), to the effective rational klt pair $(T,B_T)$. Apply the supplied *Log abundance in characteristic zero*, same date and source commit, [Theorem `thm:main`](../input/openai/log-abundance/sections/introduction.tex), to its nef endpoint. The big adjoint then has a log canonical model, the Proj of the intrinsic ring. These supplied results are used directly in their stated scope.

## A low-degree consequence

When $e\le3$, the inequality $W\le e-2$ is incompatible with a positive weight vector at a stratum of codimension at least two. Thus $\mathcal V_-$ is empty and $T=S$.

At degree four, the only possible negative correction has $c=2$, weights $(1,1)$, and both stratum components in $E$. Their positive norm coefficients must both equal $1/2$. Indeed, $V=W=2$ follows from (2), and (14) requires

$$
1\le a(v)<1+\frac18.
$$

Its denominator divides four, so $a(v)=1$ and the two coefficients sum to one. Each is at most $1/2$ by (6), proving the claim. The correction is $d_S(v)=-1/8$.

Moreover, a component with $e=4$ and $\gamma_Q=1/2$ has $\sum f_FA_X(F)=2$. Since it belongs to $E$, it has a single extension with $f=1$, $A_X=2$, and $r=4$. Every sheet above it is exceptional over $X$. This identifies the first possible lowering locus entirely in terms of the cover, rather than a free choice of target blowup.

## What the preparation leaves

Every component of $E$ is uniruled: an exceptional divisor over smooth $X$ is birational to the projective-bundle exceptional divisor at the step where it first appears in a sequence of smooth blowups, and its finite image on the target is uniruled. Strict transforms and surviving divisorial images under the target MMP retain this property.

On a smooth model over $T$, the divisor $F_U$ in (3) is asymptotically fixed. After clearing denominators, every section has the compulsory vanishing supplied by $F_U$, so

$$
F_U\le N_\sigma(K_U+B_U).
\tag{24}
$$

Thus further resolution supplies no new positive part of the completed adjoint. The remaining positive part is already encoded by the intrinsic canonical model.

Write $N_T=\Gamma_T^-+\delta E_T$. Its strict pushforward to a good minimal model is an effective representative of the nef and big adjoint. It is nonzero; otherwise that adjoint would be rationally linearly trivial. At least one extraction component therefore survives the program, and the surviving effective representative remains supported on uniruled surfaces. Uniruledness alone does not give a sign for the intersections of the adjoint with curves in those surfaces, because the normal divisor and intersections with the rest of the boundary both enter adjunction.

Finally, every operation above preserves the function field $K$ and the degree $[L:K]$. Choosing the original map with minimum possible degree cannot penalize any of these target modifications. A degree-minimality argument must produce a different subfield, or use geometry of the represented sheets on $X$; it cannot obtain an additional inequality merely from this completed-adjoint MMP.

The constructive conclusion is that both the intrinsic extraction dimension and the completed-adjoint positive part can be placed on definite models after finite valuation lists. The remaining big branch is the geometry of the surviving uniruled extraction support on that intrinsic model, together with its represented sheets on $X$. The [source-boundary description](big-extraction-geometry.md) provides the complementary source-side formulation. Neither preparation proves that the remaining class is bounded or that the value three is impossible.
