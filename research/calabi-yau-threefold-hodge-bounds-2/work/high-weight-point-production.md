# Ordinary valuations in a point-supported replacement

Date: 2026-10-28. Assigned baseline: f2a94a1. Status: new geometric persistence, ordinary-order constraints, and a canonical-gap bound for arbitrary smooth projective point-supported replacements; pending separate mathematical review. The gap proof was supplied by the crossing-centre branch and completed here at the source-curve multiplicity step. No new upper bound for the high-weight adjoint minimum or the source Hodge sum is proved.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $H$ be integral nef-big, and let $T$ be the blowup of distinct points $p_i$. Retain an actual pair

$$
L=\pi^*H-\sum_i(r_i-2)E_i,
\qquad
A=L-K_T^\Omega=\pi^*H-\sum_i r_iE_i,
\qquad r_i\ge2,
\tag{1}
$$

with both classes nef-big. Put $V=H^3$, $\omega=A^3$ and $\nu=L^3$. The motivating branch has $\nu=\mu_{\rm adj}(X)$, small $\omega$, and high maximum weight. No minimum assumption is needed for the results below.

There are two geometric statements.

* Every normal projective variety containing the prescribed open subset $X\setminus P$, for a finite set $P$, admits a birational morphism to $X$ extending that identification.
* If this variety is smooth and its morphism is nontrivial over $p\in P$, it necessarily represents the ordinary point-blowup valuation $E_p$. Consequently, a smooth local replacement cannot discard the ordinary plane while retaining a different nontrivial modification over the same point.

There is also a quantitative consequence. Let $Y\to X$ be any smooth projective birational morphism supported over finitely many points. Suppose $L_Y$ and $A_Y=L_Y-K_Y$ are integral nef-big and the source trace of $L_Y$ is $H$. Let $S$ index the old points $p_i$ over which this morphism remains nontrivial, and let $b_i\ge0$ be the ordinary exceptional weights of $L_Y$ there. Then

$$
\boxed{
\sum_{i\in S}\bigl[b_i-(r_i-2)\bigr]r_i^2
\le\omega+\sum_{i\notin S}r_i^3.
}
\tag{2}
$$

This allows arbitrary further exceptional valuations, new source points, and no assumed morphism $Y\to T$. It therefore goes beyond a refinement already known to dominate the original point blowup.

The final model also satisfies

$$
L_Y^3-A_Y^3\ge\sum_{p\in P_Y}\bigl((b_p+2)^3-b_p^3\bigr),
$$

where $P_Y$ is its actual finite nontrivial point support and $b_p$ its ordinary $L_Y$-weights. Comparing this with the old gap requires the additional conditions that every old point is retained and every ordinary weight is at least its old value. Valuation persistence alone does not imply either weight dominance or retention of the whole point set.

## A punctured-source compactification maps back to the source

Let $P\subset X$ be finite, put $U=X\setminus P$, and suppose $j:U\hookrightarrow Y$ identifies $U$ with a dense open subset of a normal projective variety $Y$. Take the reduced closure of the graph of the induced birational map in $Y\times X$:

$$
\Gamma\subset Y\times X.
$$

On $\Gamma\cap(Y\times U)$, the morphisms $\operatorname{pr}_Y$ and $j\circ\operatorname{pr}_X$ agree on the dense original graph. They agree everywhere there by separatedness. Thus a graph point with its $X$-coordinate in $U$ is exactly the prescribed graph point in $j(U)\times U$.

It follows that a fibre of $\Gamma\to Y$ over $Y\setminus j(U)$ is supported in the finite set $P$. Over $j(U)$ the rational map is already regular and its graph fibre is a point. Therefore $\Gamma\to Y$ is proper with finite fibres, hence finite by [Stacks Project, Lemma 37.44.1](https://stacks.math.columbia.edu/tag/02LS). It is birational and $Y$ is normal, so it is an isomorphism by [Lemma 29.55.8](https://stacks.math.columbia.edu/tag/0AB1).

Consequently the second graph projection gives an actual projective birational morphism

$$
\boxed{f:Y\longrightarrow X,\qquad f^{-1}(U)=j(U).}
\tag{3}
$$

This conclusion requires the specified open-subset identification. It is not asserted for a birational map that also changes a curve or divisor of the source.

## Persistence of the ordinary point valuation

Now let $f:Y\to X$ be a projective birational morphism between smooth threefolds that is an isomorphism away from finitely many points. Fix $p$ over which $f$ is not an isomorphism, and let $v_p$ be the valuation of the exceptional plane of $\operatorname{Bl}_pX$.

Write

$$
K_{Y/X}=\sum_j a_jD_j.
$$

Every prime $D_j$ lies over one of the source points, and

$$
a_j\ge2.
\tag{4}
$$

One can see this directly in local parameters $x_1,x_2,x_3$ at that point. At a prime exceptional divisor, every $x_i$ has positive integral order. The pulled-back volume form has order at least $\sum_i\operatorname{ord}_{D_j}(x_i)-1\ge2$. This is the coefficient in the relative canonical divisor.

The whole nontrivial fibre over $p$ lies in the support of $K_{Y/X}$. Indeed an invertible Jacobian would make $f$ étale there and give an isolated point of the fibre. Connectedness of fibres of a proper birational map to a normal variety would then make that the entire fibre; proper quasi-finiteness would make $f$ an isomorphism near $p$, contrary to the choice of $p$.

Suppose $v_p$ were not represented by a prime of $Y$. Its centre on the smooth $Y$ would have codimension at least two, so its discrepancy over $Y$ satisfies $a_Y(v_p)\ge1$. Its centre lies in the preceding canonical support; hence (4) gives $v_p(K_{Y/X})\ge2$. Discrepancy compatibility would imply

$$
2=a_X(v_p)
=a_Y(v_p)+v_p(K_{Y/X})\ge3,
$$

a contradiction. Thus

$$
\boxed{
f\text{ nontrivial over }p
\quad\Longrightarrow\quad
v_p\text{ is a prime divisor on }Y.
}
\tag{5}
$$

Its coefficient in $K_{Y/X}$ is exactly two. Combining (3) and (5) proves persistence for every smooth projective local compactification of the punctured source, without first assuming a morphism to the old point blowup.

The argument proves representation of the valuation. It does not assert that $Y$ factors morphically through $\operatorname{Bl}_pX$.

## The ordinary-order budget for a final admissible pair

Return to (1) and a final admissible $Y$ as in the result. Since $L_Y$ is relatively nef and has source trace $H$, the negativity lemma gives

$$
L_Y=f^*H-B_Y,\qquad B_Y\ge0
\tag{6}
$$

with $B_Y$ exceptional. For each $i\in S$, (5) supplies the ordinary prime $E_i$ on $Y$; let $b_i$ be its coefficient in $B_Y$. It is a nonnegative integer. Its coefficient in the exceptional part of $f^*H-A_Y$ is $b_i+2$.

Let $T_S=\operatorname{Bl}_{\{p_i:i\in S\}}X$. Every prime of $T_S$ is represented on $Y$: source primes survive under the morphism to $X$, and its ordinary exceptional planes survive by (5). Hence the induced birational map $g:Y\dashrightarrow T_S$ extracts no prime of $T_S$. Pushing forward the final adjoint gives

$$
g_*A_Y\equiv\pi_S^*H-\sum_{i\in S}(b_i+2)E_i.
\tag{7}
$$

This trace is pseudoeffective. To justify this even when $g$ is not a morphism, take a common resolution. Pullback preserves pseudoeffectivity, as does the subsequent birational pushforward; no divisor exceptional over $Y$ maps to a prime of $T_S$, precisely because all those primes were retained.

Dropping old point centres preserves nefness of

$$
A_S=\pi_S^*H-\sum_{i\in S}r_iE_i.
$$

Intersect (7) with $A_S^2$. Pseudoeffectivity and nefness give

$$
0\le(g_*A_Y)A_S^2
=V-\sum_{i\in S}(b_i+2)r_i^2.
\tag{8}
$$

Using $V=\omega+\sum_i r_i^3$ yields exactly (2).

In particular, if every old point is retained, then

$$
\boxed{
\sum_i\bigl[b_i-(r_i-2)\bigr]r_i^2\le\omega.
}
\tag{9}
$$

If all ordinary weights are kept at least as large as before, a point with $r_i^2>\omega$ cannot have its ordinary weight increased by even one. An increase there requires a compensating decrease or complete deletion elsewhere. Extra local exceptional valuations do not bypass this necessary condition.

## A single high-weight midpoint cannot be repaired locally

Take one old point, with weight $M\ge3$, and suppose

$$
\omega=V-M^3>0,\qquad M^2>\omega.
$$

The previously constructed smaller midpoint is

$$
B=\pi^*H-(M-1)E.
$$

Consider any smooth projective $Y$ containing the same $X\setminus\{p\}$ and an admissible pair of source trace $H$. If $Y\to X$ is nontrivial over $p$, its ordinary weight $b$ must satisfy, by (9),

$$
\bigl[b-(M-2)\bigr]M^2\le\omega.
$$

Thus $b\ge M-1$ is impossible. This excludes every repair retaining the midpoint's ordinary weight, even if arbitrary other local valuations are introduced and no morphism $Y\to T$ was supplied.

If instead the ordinary valuation disappears, (5) makes $Y\to X$ an isomorphism over $p$, hence everywhere. The source-trace class then has cube $V$, strictly larger than $V-(M-2)^3=\nu$. Consequently

$$
\boxed{\text{the smaller midpoint has no admissible smooth repair supported only at the same point}.}
\tag{10}
$$

This does not exclude a final class with a smaller ordinary weight and additional conditions at higher valuations. The budget (9) records the permitted ordinary orders, not the whole local ideal or its volume.

## The canonical gap on an arbitrary point model

Let $f:Y\to X$ be any smooth projective birational morphism that is an isomorphism outside a finite set, and let

$$
L_Y\text{ and }A_Y=L_Y-K_Y^\Omega
\quad\text{be integral nef-big of common source trace }H.
$$

Let $P_Y$ be exactly the points where $f$ is nontrivial. By (5), every ordinary valuation $E_p$, $p\in P_Y$, is represented on $Y$. Let $b_p\ge0$ be its coefficient in $f^*H-L_Y$.

**Gap theorem.** With no assumed morphism to a simultaneous ordinary point blowup,

$$
\boxed{
\delta_Y:=L_Y^3-A_Y^3
\ge\sum_{p\in P_Y}\bigl((b_p+2)^3-b_p^3\bigr).
}
\tag{11}
$$

To prove it, write $M_p$ for the divisorial part of the pulled-back maximal ideal:

$$
\mathfrak m_p\mathcal O_Y
=\mathcal O_Y(-M_p)\mathfrak b_p,
\qquad \operatorname{codim}\operatorname{Supp}(\mathcal O_Y/\mathfrak b_p)\ge2.
\tag{12}
$$

For an exceptional prime $D$ over $p$, put $m_D=\operatorname{ord}_D\mathfrak m_p\ge1$. The local coordinate calculation used for (4) gives

$$
a_X(D)\ge3m_D-1\ge2m_D.
$$

All canonical support is point-centred, so

$$
\boxed{K_Y^\Omega\ge2\sum_{p\in P_Y}M_p.}
\tag{13}
$$

For $0\le t<1$ rational, set

$$
D_t=(1-t)L_Y+tA_Y=L_Y-tK_Y^\Omega.
$$

It is nef-big and has source trace $H$. It has a generated integral multiple. Indeed, for sufficiently large rational $a$,

$$
aD_t-K_Y
=\bigl(a(1-t)-1\bigr)L_Y+(at+1)A_Y
$$

is nef-big. After clearing denominators, the ordinary base-point-free theorem applies; equivalently one can use [Fujino, Theorem 1.1](https://www.math.kyoto-u.ac.jp/~fujino/effective-final.pdf#page=1). No uniform multiple as $t\to1$ is asserted.

Choose a sufficiently divisible $k$ with $|kD_t|$ generated, and choose two general members. Their complete-intersection curve $C\subset Y$ is smooth, has no exceptional curve component, and avoids the residual loci in (12). For the avoidance, each such locus has dimension at most one, so its image under the generated morphism is missed by two general hyperplanes. The same dimension argument ensures that $C$ meets exceptional surfaces only in finitely many points.

Push the two sections to the source. Their divisors in $|kH|$ have no common prime. Their source intersection $C_0$ is therefore a one-dimensional local complete intersection. It is smooth away from $P_Y$ because there it agrees with $C$. Being Cohen–Macaulay and generically reduced, it is reduced everywhere: a nilpotent supported only at finitely many points would contradict depth one. There is no embedded point component. The map $C\to C_0$ is proper, finite, and birational, hence is its normalization.

On this normalization, the order of the maximal ideal is exactly the restriction of $M_p$, since $C$ avoids the residual ideal in (12). Summing orders over all branches gives

$$
\boxed{\operatorname{mult}_p C_0=k^2M_pD_t^2.}
\tag{14}
$$

This equality includes tangencies and multiple branches; it does not identify multiplicity with a count of reduced intersection points.

The ordinary coefficient of $f^*H-D_t$ at $p$ is $b_p+2t$. Both pushed sections therefore vanish to order at least $k(b_p+2t)$ at $p$. Intersect $C_0$ with a general smooth surface through $p$. Its local length is $\operatorname{mult}_pC_0$, and local Bézout on that smooth surface gives

$$
\operatorname{mult}_pC_0\ge k^2(b_p+2t)^2.
\tag{15}
$$

When $b_p+2t=0$ the inequality is immediate. Combining (14)–(15), then using (13) and nefness of $D_t$, yields

$$
K_YD_t^2\ge2\sum_pM_pD_t^2
\ge2\sum_p(b_p+2t)^2.
\tag{16}
$$

The intersection expressions are continuous polynomials in $t$. Thus (16), proved for rational $t<1$, also holds at $t=1$ without assuming semiampleness of $A_Y$. Integrating gives

$$
\begin{aligned}
L_Y^3-A_Y^3
&=3\int_0^1K_YD_t^2\,dt\\
&\ge6\sum_p\int_0^1(b_p+2t)^2\,dt\\
&=\sum_p\bigl((b_p+2)^3-b_p^3\bigr),
\end{aligned}
$$

which proves (11).

## The precise comparison with the old point gap

For the ordinary model (1), the old gap is exactly

$$
\delta_0=\nu-\omega
=\sum_i\bigl(r_i^3-(r_i-2)^3\bigr).
\tag{17}
$$

Suppose every old $p_i$ is in $P_Y$ and impose the effective ordinary-order hypothesis

$$
\boxed{b_{p_i}\ge r_i-2\quad\text{for every old point}.}
\tag{18}
$$

Since $(b+2)^3-b^3$ is increasing for $b\ge0$, the gap theorem gives

$$
\boxed{\delta_Y\ge\delta_0.}
\tag{19}
$$

New nontrivial source points contribute further nonnegative terms. The final integral nef-big adjoint has $A_Y^3\ge1$, so

$$
\boxed{L_Y^3\ge\nu-\omega+1.}
\tag{20}
$$

For $\omega\le728$, this class of replacements can lower the objective by at most $727$, and for $\omega=1$ it cannot lower it at all. These assertions concern arbitrary extra point-supported valuations and do not require $Y\to T$ to be a morphism.

The hypothesis (18) is essential to this comparison. The persistence theorem says which ordinary valuations appear; it does not stop their weights from decreasing. Deleting old points, lowering their ordinary weights, or changing the source support along curves leaves the comparison (19) unproved. In particular, no $V^{3/4}$ floor is inferred merely from the presence of the old valuations.

## Remaining geometry

The point-local category is now more constrained: a nontrivial smooth compactification retains the ordinary point valuation, every final admissible pair satisfies (2), and its actual ordinary weights give the gap floor (11). Under the explicit dominance condition (18), even a non-dominating smooth point replacement preserves the old canonical gap. Discarding an ordinary valuation requires forgetting the source point altogether or changing the source outside the punctured open set. Relocation, decreased ordinary weights, and operations with positive-dimensional source support remain distinct possible constructions.

No uniform generated multiple of $A$, removal of the global Hodge contribution represented by $\sum r_i^2$, or upper bound for $\nu$ has been obtained. The accepted linear Hodge estimate in the actual point objective therefore retains that objective as an unbounded parameter. The results here constrain the next geometric replacement; they do not turn local persistence into an absolute Hodge bound.
