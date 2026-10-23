# Exceptional discrepancy and rigid plane support

Date: 2026-10-23. Status: proved local discrepancy estimate and target-plane rigidity, with an explicit global consequence for the remaining uniruled projection branch. The canonical charge outside point-centered plane images is uniformly bounded. The coefficients on those plane images remain uncontrolled in the general case.

## Setting and conclusion

Retain the hypotheses and notation of the [mixed linkage budget](minimum-selector-mixed-linkage-budget.md). In particular, $X$ is a smooth projective Calabi–Yau threefold, $H$ is a free birational minimum movable-volume selector, and a general rank-six relation with generically lci curve base gives

$$
\pi:Y\longrightarrow X,
\qquad f:Y\longrightarrow T\subset Q^4,
\qquad L=\pi^*H-D,
\qquad D=\sum_F q_FF.
\tag{1}
$$

The resolution factors through the normalized coordinate blow-up. Write $a_F$ for the coefficient of $F$ in $K_{Y/X}$ and $A_X(F)=a_F+1$ for its log discrepancy. For every coordinate Rees prime,

$$
\boxed{A_X(F)\le2q_F\text{ if its center is a curve},
\qquad A_X(F)\le3q_F\text{ if its center is a point}.}
\tag{2}
$$

No generic-lci assumption is needed for the local inequalities (2). That assumption enters the accepted global estimates

$$
b_C=L^2D_C\le44,
\qquad \mu_{P,\mathrm{np}}\le91125.
\tag{3}
$$

Let $K_{\mathrm{safe}}$ be the sum of the components of $K_{Y/X}$ whose images are surfaces, excluding point-centered components whose images are planes. Then

$$
\boxed{L^2K_{\mathrm{safe}}
\le2b_C+3\mu_{P,\mathrm{np}}
\le273463.}
\tag{4}
$$

Thus only point-centered plane images can carry unbounded canonical discrepancy charge. This conclusion is valid for both uniruled and nonuniruled targets.

## A local Rees discrepancy estimate

Let $(R,\mathfrak m)$ be the local ring of a smooth point of codimension $c$ on a smooth variety in characteristic zero, and let $I\subset R$ be a nonzero ideal. Suppose a Rees valuation $v=v_F$, normalized to have value group $\mathbf Z$, is centered at the closed point of $\operatorname{Spec}R$. Put $q=v(I)>0$. We prove

$$
A_R(v)\le c q.
\tag{5}
$$

First suppose $I$ is $\mathfrak m$-primary. Choose a parameter reduction $J=(f_1,\ldots,f_c)\subset I$. Such a reduction exists because the residue field is infinite and the analytic spread of a primary ideal equals $c$; see [Swanson–Huneke, *Integral Closure of Ideals, Rings, and Modules*, Proposition 8.3.7 and Corollary 8.3.9](https://www.math.purdue.edu/~iswanso/book/SwansonHuneke.pdf#page=178). A reduction has the same normalized blow-up, so $v$ is also a Rees valuation of $J$ and $v(J)=q$.

Work after completion, with a coefficient field $k$ and regular parameters $x_1,\ldots,x_c$. There is a finite flat inclusion

$$
S=k[[f_1,\ldots,f_c]]\subset R=k[[x_1,\ldots,x_c]].
\tag{6}
$$

Finiteness follows because the $f_i$ form a system of parameters; flatness follows from the regularity of $S$ and the Cohen–Macaulay property of $R$. The normalized blow-up of $J$ is finite over the blow-up of the maximal ideal of $S$. Consequently $v$ lies over the ordinary exceptional valuation $w$ of that blow-up, with

$$
v|_{\operatorname{Frac}S}=q w.
\tag{7}
$$

Indeed, the exceptional prime of the base blow-up has order one on each $f_i$, and the pullback of its ideal is $J$.

The differential Jacobian

$$
\mathcal J=\det\left(\frac{\partial f_i}{\partial x_j}\right)
\tag{8}
$$

is a nonzero element of $R$. Comparing the orders of the top differential $df_1\wedge\cdots\wedge df_c$ at $v$ gives

$$
A_R(v)-1+v(\mathcal J)=cq-1.
\tag{9}
$$

For clarity, the order on the base blow-up is $c-1$. Pullback with ramification index $q$ contributes $q(c-1)+(q-1)=cq-1$; the residue extension is separable in characteristic zero. On the source, the identity $df_1\wedge\cdots\wedge df_c=\mathcal J\,dx_1\wedge\cdots\wedge dx_c$ gives the left side. Since $v(\mathcal J)\ge0$, (9) proves (5) in the primary case. This calculation is unchanged under the local completion used above.

For arbitrary $I$, choose an integer $N$ with

$$
N v(\mathfrak m)>q,
\qquad I^+=I+\mathfrak m^N.
\tag{10}
$$

The same valuation remains a Rees valuation of $I^+$ and still has value $q$. To see this geometrically, divide all coordinate generators by a local generator of value $q$ near the generic point of $F$. Every added generator vanishes on $F$ by (10), so the generator image of $F$ is unchanged. That image has dimension $c-1$: the normalized blow-up is finite over the ordinary blow-up, whose fibre embeds in the coordinate projective space. Thus $F$ is not contracted on the normalized blow-up of $I^+$ and remains a Rees prime there. Apply the primary case to $I^+$.

Localizing at the generic point of a center of codimension $c$ proves (5) for that center. In a smooth threefold the relevant codimensions are two and three, giving (2).

## Global canonical charge

The number $L^2F$ is the degree of the map from $F$ to its image times the projective degree of that image when the image is a surface. It is zero when the image has dimension at most one. Any divisor introduced only after resolving the normalized graph has image of dimension at most one, so it contributes zero.

For curve-centered components, (2) gives

$$
\sum_{F\text{ curve-centered}}a_FL^2F
\le2\sum_{F\text{ curve-centered}}q_FL^2F
=2b_C\le88.
\tag{11}
$$

For point-centered components with nonplane surface image,

$$
\sum_{F\text{ point-centered, nonplane}}a_FL^2F
\le3\mu_{P,\mathrm{np}}\le273375.
\tag{12}
$$

Adding (11) and (12) proves (4). In particular, if a norm subpair on the normalization of $T$ has negative coefficient at a prime surface only from the pushed-forward discrepancy term $-e^{-1}f_*K_{Y/X}$, then the degree of its negative part away from point-centered plane images is at most $273463/e$. The effective ramification term can only improve this bound.

The estimate controls coefficients and degree of the nonplane canonical contribution. The already bounded reduced support alone would not have supplied that control.

## Rigidity of the plane cone on a normal target

Now assume $T$ is normal, and let $\Pi_1,\ldots,\Pi_s$ be its contained planes. Their finiteness and the bound $s\le27648$ are proved in the [branch-support reduction](minimum-selector-nonuniruled-branch-support.md), without assuming $T$ nonuniruled.

No prime divisor $E\subset X$ can have its rational-map image contained in a plane $\Pi_i$. The three independent linear forms vanishing on that plane would give

$$
h^0(X,H-E)\ge3,
\tag{13}
$$

contrary to the minimum-selector atomicity bound $h^0(X,H-E)\le1$. This applies whether the image of $E$ is a surface, curve, or point.

Let $P=\sum_i m_i\Pi_i$ for arbitrary nonnegative integers $m_i$. A rational function on $T$ with poles supported on $P$ is regular on $T\setminus\bigcup_i\Pi_i$, by normality. Its pullback to $X$ has no divisorial pole by (13), and therefore is constant. Thus, with the reflexive divisorial-sheaf interpretation,

$$
\boxed{h^0\bigl(T,\mathcal O_T(P)\bigr)=1
\quad\text{for every effective integral plane combination }P.}
\tag{14}
$$

Equivalently, an effective divisor linearly equivalent to $P$ is exactly $P$. This is stronger than finiteness of the set of planes, but it does not by itself bound the moving part of $M+P$ when a fixed nonzero divisor $M$ is added.

## A normal-target consequence for the norm subpair

Write $T\in|\mathcal O_{Q^4}(A)|$, so normal hypersurface adjunction gives $K_T\sim(A-4)h$. Suppose a rational divisor $\Gamma=\Gamma^+-\Gamma^-$ satisfies $K_T+\Gamma\sim_{\mathbf Q}0$, and suppose $\Gamma^-$ is supported only on planes. Choose a positive integer $m$ clearing coefficients and the rational linear equivalence. Then

$$
m\Gamma^-\sim m(A-4)h+m\Gamma^+.
\tag{15}
$$

If $A>4$, the right side moves because its positive hyperplane summand moves, contradicting (14). If $A=4$, uniqueness in (14) forces $m\Gamma^-=m\Gamma^+$ as divisors. Since their supports are disjoint, $\Gamma=0$.

Therefore

$$
\boxed{A\ge4,\ \operatorname{Supp}\Gamma^-\subset\bigcup_i\Pi_i
\quad\Longrightarrow\quad A=4\text{ and }\Gamma=0.}
\tag{16}
$$

For the klt norm subpair, the latter case makes normal Gorenstein $T$ canonical with trivial canonical class, hence nonuniruled. Thus an uniruled normal target with $A\ge4$ must have some negative norm contribution away from the plane union. Its total degree is bounded by (4), but no positive lower bound or coefficient domination argument has yet converted this fact into a bound on the remaining negative plane mass. The normal cases $A=2,3$ also remain: the hyperplane term in (15) then has the opposite sign.

## The remaining branch-support budget

Use the notation of the [norm-negative-mass branch bound](norm-negative-mass-branch-bound.md). Let $\mathscr P_0$ be the union of plane images having at least one point-centered Rees divisor above them, and put $J_{\mathrm{pp}}=\deg(\Gamma^-|_{\mathscr P_0})$. Equation (4) gives

$$
\deg\Gamma^-\le J_{\mathrm{pp}}+\frac{273463}{e}.
\tag{17}
$$

The cited branch theorem, with $\deg T\le48$, $e\le12$, and exceptional reduced support of degree at most $118817$, therefore bounds the total reduced branch support needed for compactification by

$$
\boxed{\deg B_{\mathrm{total}}
\le118817+12(2\cdot48+2)+273463+eJ_{\mathrm{pp}}
=393456+eJ_{\mathrm{pp}}.}
\tag{18}
$$

In particular, a uniform bound for $J_{\mathrm{pp}}$ would close the uniruled generically lci rank-six branch through the already proved tame-cover compactification and birational Hodge injection. The case $J_{\mathrm{pp}}=0$ is now included even when the norm subpair has a negative part elsewhere. The general case is not closed: the remaining uncontrolled quantity is precisely this negative norm mass on point-centered plane images, with the bounded contribution (4) retained.

The subsequent [fixed-target Cox bound](fixed-target-cox-rigid-boundary-bound.md) bounds this mass on any fixed target with finitely generated Cox ring. The [uniform Mori chamber argument](uniform-mori-chamber-rigid-boundary-bound.md), using its explicitly stated Choi–Li–Zhou v7 family input, makes the bound uniform for normal canonical Fano targets of types $(2,2)$ and $(2,3)$. Combined with the nonuniruled-target theorem, this covers all normal canonical coordinate targets under the present source hypotheses. The following continuation records the enlarged source scope and the additional target reductions.

## Gorenstein-center and target continuation

The [Gorenstein Rees discrepancy theorem](gorenstein-rees-discrepancy-bound.md) proves the local inequality $A_R(v)\le c\,v(I)$ for a normal Gorenstein local ring, using the regular trace section of a finite flat parameter map. Thus the discrepancy argument also works on the crepant Gorenstein ample model $Z$ of the minimum selector. A divisor above a null curve on $X$ that contracts to a point of $Z$ uses the point-center estimate $3q_F$.

For an actual genuine rank-six relation with three-dimensional image, positive-degree generically lci base curves and $\gamma=0$, arbitrary null-base structure is allowed. The extended estimates are $b_C\le44$, $\mu_{P,\mathrm{np}}\le182250$, safe canonical charge at most $546838$, and reduced exceptional surface support at most $209942$. Consequently the replacement for (18) in this broader setting is

$$
\deg B_{\mathrm{total}}\le757956+eJ_{\mathrm{pp}}.
$$

The free birational minimum-selector and high-Chern assumptions remain. The [completed theta witness transport](null-serre-curve-numerical-descent.md#witness-transport) supplies positive-degree generic lci, $\gamma=0$ and $s_\Delta\le2$ at a general point of every reached whole relation component when its endpoint relation has three-dimensional image. Its existence scope is the stated $j=6$ construction, not every high-Chern row.

The [intrinsic quadric reduction](general-quadric-canonical-reduction.md) makes all normal $(2,2)$ targets canonical and shows that a noncanonical normal $(2,3)$ target has a non-klt curve. The [normal $\mathbf Q$-factorial target theorem](minimum-selector-q-factorial-target-bound.md) separately excludes every plane and closes that target sector by $J_{\mathrm{pp}}=0$, whether or not the target is klt. Thus a remaining normal target must be uniruled, non-klt and non-$\mathbf Q$-factorial with an actual point-plane image. In the Fano range only the $(2,3)$ case with a non-klt curve remains; normal noncanonical targets with $A\ge4$ are still possible here.

For nonnormal targets, the [normalization conductor budget](minimum-selector-normalization-conductor-budget.md) bounds the weighted conductor degree by $1058$ and preserves plane-cone rigidity after normalization. It does not supply the missing coefficient bound on the point-plane part. The general uniruled nonnormal case remains outside these closures.
