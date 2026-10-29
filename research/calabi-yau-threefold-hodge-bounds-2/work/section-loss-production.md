# A positive-width barrier to growing canonical subtraction

Date: 2026-10-28. Continuation from batch 8620a6a.

The growing-order canonical construction cannot reach the global adjoint minimum in the actual positive-width, all-line conductor sector while retaining its polarization. This remains true after an arbitrary smooth dominating refinement, followed by any smooth crepant small modification. It allows arbitrarily many centres and arbitrarily large section loss.

The decisive bound is geometric. If the retained polarization is $M$ and an admissible pair has classes

$$
L=nM-jK,\qquad A=L-K=nM-(j+1)K,
$$

then

$$
\boxed{L^3\ge\frac{V-6}{56+40\sqrt2}.}
$$

For $V^{1/4}\ge1600$, this is strictly larger than the already constructed point objective. Thus neither a growing canonical order nor multiplication of the same polarization repairs this route. The theorem does not cover the zero-width sector, a genuinely different polarization, or a non-dominating model change that discards old primes.

## Actual marked source

Retain the smooth degree-one conductor source and suppose every nontrivial fibre is a reduced degree-one line. Let

$$
\pi:W=\operatorname{Bl}_{D_0}X\longrightarrow X,\qquad
K_W=E_0,\qquad M_W=\pi^*H-E_0,\qquad V=H^3\ge730.
$$

The intrinsic width principalization is

$$
b:T\longrightarrow W,\qquad
M=b^*M_W,\qquad K=K_T^\Omega\ge0.
$$

Its total width is $w\ge1$. No equality between the global and intrinsic base ideals is assumed. Let $E$ be the strict transform of $E_0$. Every intrinsic curve centre meets the marked surface properly, so $E=b^*E_0$ as a divisor. The surface $E$ is obtained from the original elliptic ruled surface by point blowups.

Let $\xi$ be the pullback of the original tautological Cartier class. Semistability of the degree-zero normal bundle makes $\xi$ nef, with $\xi^2=0$. The source degree $H D_0=2$ gives

$$
\boxed{
E|_E=-\xi,\qquad
(M|_E)\xi=2,\qquad
(K|_E)\xi=0.
}
\tag{1}
$$

The marked intersection numbers are

$$
\boxed{M^2E=4,\qquad MKE=-2,\qquad K^2E=-w.}
\tag{2}
$$

Initially $M_W|_{E_0}=\xi_0+p^*(H|_{D_0})$ and $E_0|_{E_0}=-\xi_0$. Each intrinsic width blowup has a curve centre of canonical degree one, meeting the marked surface in one point. The first two mixed intersections in (2) are unchanged; the third decreases by $E_iC_i=1$ at each step. The relative canonical divisor restricts to curves exceptional for $E\to E_0$, so it has zero intersection with the pulled-back $\xi_0$. This also proves the last equality in (1).

These are actual compact intersections in the [width principalization](conductor-base-production.md#principalization-cost-and-the-remaining-global-gate). A simultaneous normal form preserving the marked divisor is unnecessary.

## The first order obstruction

On $T$ itself, nefness of $nM-sK$, for positive integers $n,s$, implies

$$
0\le(nM-sK)^2E
=4n^2+4ns-ws^2.
\tag{3}
$$

In particular, if $n=1$, no integer $s\ge5$ is possible. The obstruction applies to growing $s$; it is independent of the number of available sections.

The following theorem shows that resolving more base conditions cannot eliminate this order obstruction while keeping the same pulled-back polarization.

## Two transverse surface calculations

Let $a:Y\to T$ be any projective birational morphism with $Y$ smooth, and set

$$
R=K_Y-a^*K_T.
$$

The relative canonical divisor $R$ is effective and has positive coefficient on every exceptional prime. Let $E_Y$ be the strict transform of $E$.

There is an equality of pushed one-cycles

$$
\boxed{a_*(R^2)=-\sum_\Gamma n_\Gamma\Gamma,\qquad n_\Gamma\ge0,}
\tag{4}
$$

supported on curve centres over which $a$ is nontrivial. The coefficient is positive at every such curve centre.

To see this, take a general sufficiently ample surface section of $T$ meeting the chosen centre transversely and avoiding the other centres at its intersection points. Its pullback is a general member of a basepoint-free system on smooth $Y$, hence is smooth. The surface section contains no exceptional centre, so adjunction identifies the restricted $R$ with the relative canonical divisor of a proper birational morphism of regular surfaces.

Such a surface morphism factors into blowups of closed points by [Stacks Project, Lemma 54.17.1](https://stacks.math.columbia.edu/tag/0C5R). Each point blowup decreases the relative canonical self-intersection by its positive residue-field degree. Thus the local self-intersection is a negative integer, giving (4). Exceptional divisors with point centres contribute zero to the pushed one-cycle. No global strong factorization of a threefold morphism is used.

There is also the strict positivity statement

$$
\boxed{
\Gamma\subset E
\quad\Longrightarrow\quad
a_*(R\cdot E_Y)\text{ has positive coefficient along }\Gamma
}
\tag{5}
$$

for every nontrivial exceptional curve centre $\Gamma$. On the same transverse surface, the marked smooth curve passes through the blown-up point. Its strict transform meets the exceptional tree, whose relative canonical coefficients are all positive. Their intersection is therefore positive. This is exactly the coefficient in (5).

The cycle $R\cdot E_Y$ is effective because $E_Y$ is not a component of $R$. If a strict marked surface is not normal, the intersection calculation can be made after normalization; projection formula gives the same Cartier intersection numbers.

## Arbitrary dominating refinements

**Theorem.** Suppose

$$
B_Y=n\,a^*M-sK_Y
\tag{6}
$$

is nef. Then

$$
\boxed{
\frac{s}{n}\le
\max\left\{2,\frac{2(1+\sqrt{1+w})}{w}\right\}
\le2+2\sqrt2.
}
\tag{7}
$$

No nefness is required at intermediate stages of the morphism $a$.

**Proof.** Pull $\xi$ back to $E_Y$. Equation (1) gives

$$
0\le(B_Y|_{E_Y})\xi_Y
=2n-s\gamma,
\qquad
\gamma=(R|_{E_Y})\xi_Y\in\mathbf Z_{\ge0}.
\tag{8}
$$

The nonnegative integrality comes from effectivity of $R|_{E_Y}$ and nefness of the pulled-back integral class $\xi_Y$.

If $s>2n$, then $\gamma=0$. By (5), every exceptional curve centre $\Gamma\subset E$ must satisfy $\xi\Gamma=0$. Thus

$$
E\Gamma\ge0
$$

for every curve appearing in (4): for centres outside $E$, use effectivity of $E$; for centres inside $E$, use $E|_E=-\xi$ and the vanishing just proved.

Projection formula removes the terms containing only one $R$, so

$$
\begin{aligned}
K_Y^2a^*E
&=K_T^2E+R^2a^*E\\
&=-w-\sum_\Gamma n_\Gamma(E\Gamma)\le-w.
\end{aligned}
\tag{9}
$$

Likewise $(a^*M)^2a^*E=4$ and $a^*M\,K_Ya^*E=-2$. Nefness of $B_Y$ and effectivity of the total pullback $a^*E$ therefore give

$$
\boxed{0\le B_Y^2a^*E\le4n^2+4ns-ws^2
\qquad(s>2n).}
\tag{10}
$$

Solving this quadratic inequality, and retaining the alternative $s\le2n$, gives (7). $\square$

For $n=1$, this proves that no smooth dominating refinement can make $a^*M-sK_Y$ nef for an integer $s\ge5$. Arbitrary point extractions, infinitely near curve centres, and a growing number of steps are included.

The two marked tests have different roles. The strict transform $E_Y$ in (8) rules out the exceptional curve centres which could improve the canonical square. The effective total pullback $a^*E$ in (10) then supplies the global contradiction. They are not interchanged.

## Crepant small changes do not evade the bound

**Lemma.** Let $D$ be a big movable Cartier divisor on a smooth projective threefold. If $D-tK$ is nef for a positive rational $t$, then $D$ is nef.

Indeed a $D$-negative extremal ray must be $K$-negative, since $D=(D-tK)+tK$ is nonnegative on the $K$-nonnegative part of the cone. On a smooth threefold such a contraction is divisorial or fibre-type; there is no $K$-negative small contraction. Its negative curves cover the exceptional divisor or the variety. A movable big divisor cannot have negative degree on that covering family. The classification used here is [Clemens–Kollár–Mori, *Higher dimensional complex geometry*, §5.5](https://www.numdam.org/issue/AST_1988__166__1_0.pdf#page=33).

Now let $Y\dashrightarrow Y'$ be a smooth crepant small modification after any refinement $a:Y\to T$, and let $M'$ be the strict transform of $a^*M$. Suppose $nM'-sK_{Y'}$ is nef. Smallness makes $M'$ big and movable, so the lemma makes it nef.

Choose an integer $q>n/s$. Then

$$
qM'-K_{Y'}
=(q-n/s)M'
+(n/s)\bigl(M'-(s/n)K_{Y'}\bigr)
$$

is nef and big. The [base-point-free theorem](https://www.math.kyoto-u.ac.jp/~fujino/effective-final.pdf#page=1) makes a multiple of $M'$ generated.

Smallness preserves the full section ring. Take a common multiple for which both retained polarizations are generated. On a common resolution, the two basepoint-free systems have the same ratios and hence the same pullback line bundle. Thus the common pullbacks of $a^*M$ and $M'$ coincide. Crepancy also identifies the canonical pullbacks. The nef divisor $nM'-sK_{Y'}$ therefore pulls back to the pullback of $n a^*M-sK_Y$. Nefness descends to $Y$, and (7) applies.

This proves the refinement theorem also after an arbitrary smooth crepant small modification, including a sequence of smooth flops. Multiplication of $M$ does not permit an unbounded relative canonical order.

## Both nef conditions give a linear objective floor

The order bound alone did not transport any old cube identity across a noncrepant refinement. The two final nef conditions now give an independent volume estimate that does hold on every covered model.

Let $M_Y$ denote the retained polarization on a refinement or its smooth crepant small modification, and suppose

$$
L=nM_Y-jK_Y,\qquad
A=L-K_Y=nM_Y-(j+1)K_Y
\tag{11}
$$

are integral nef-big divisors, with $n\ge1$ and $j\ge0$ integers. The preceding lemma makes $M_Y$ nef, and its cube is $V-6$. Applying (7) to $A$ gives

$$
\frac{j+1}{n}\le2+2\sqrt2.
\tag{12}
$$

The exact class identity is

$$
nM_Y=(j+1)L-jA.
$$

Since $M_Y,L,A$ are nef,

$$
n^3(V-6)\le(j+1)^3L^3.
$$

Combining with (12) proves

$$
\boxed{
L^3\ge\frac{V-6}{(2+2\sqrt2)^3}
=\frac{V-6}{56+40\sqrt2}.
}
\tag{13}
$$

For $n=1$, integrality gives $j\le3$, so

$$
\boxed{L^3\ge(V-6)/64.}
\tag{14}
$$

These bounds hold on arbitrary smooth dominating refinements and the subsequent crepant small models. They use both nef conditions and the retained polarization, not the formal cube of a non-nef divisor.

In the residual point-packing scope, [point-capacity-repair.md](point-capacity-repair.md#result-and-scope) supplies an actual admissible objective

$$
\mu_{\rm adj}(X)\le
8V^{3/4}+32V^{5/8},
\qquad V^{1/4}\ge1600.
$$

In that range the right side is at most $11V/2000$. Since $56+40\sqrt2<113$,

$$
\frac{V-6}{56+40\sqrt2}
>\frac{V-6}{113}
>\frac{11V}{2000}
$$

throughout the same range. Therefore

$$
\boxed{L^3>\mu_{\rm adj}(X)}
\tag{15}
$$

for every pair (11) in this scope. The excluded family permits growing section loss and arbitrarily many centres. Its failure is not the previously proved fixed-codimension obstruction.

If $j<0$ is an integer, adding the effective canonical divisor cannot lower the volume below $n^3(V-6)$, so it does not supply a competitor either.

## The stronger cube formula on crepant models alone

On the original intrinsic model, the actual width intersections also give

$$
M^3=V-6,\qquad M^2K=4,\qquad MK^2=-2,\qquad K^3=0.
$$

Hence

$$
(nM-jK)^3=n^3V-6n(n+j)^2.
\tag{16}
$$

The same formula holds on its smooth crepant small models whenever the final nef condition has forced the common pullback of $M$.

For the unscaled admissible ladder, $j\le3$ gives $L^3\ge V-96$. More generally (3) bounds $(j+1)/n$ by $2+2\sqrt2$, so (16) gives the coarse estimate $L^3\ge n^3(V-204)$.

Neither of these stronger formulas is asserted on an arbitrary noncrepant refinement. Such a refinement can change $MK^2$ and $K^3$. Its valid objective floor is (13), derived separately from the final nef classes.

## The necessary change of construction

The attempted order $j\asymp\sqrt V$ is impossible in this positive-width conductor sector while retaining $M$, even if all required global generation were granted. A bounded-principalization theorem cannot supply missing nefness here: arbitrary smooth dominating principalizations are already included in the obstruction. Subsequent elementary-transformation flops do not help if they carry the same polarization.

The conclusion does not exclude a genuinely different polarization or section ring, independently chosen exceptional weights outside (11), or a non-dominating contraction/replacement that discards old divisors. The fixed-order systems and their bounded proper-field alternatives remain useful; the theorem limits their conversion into minimum competitors through the retained classes (11). The zero-width case $w=0$ and other conductor fibre types remain outside the marked data used here. No Seshadri estimate or growing-order nefness is inferred for those cases.

No proper field or new admissible minimum is produced. The theorem identifies a geometric family that cannot compete, beyond fixed source codimension, and specifies what a successful growing-section-loss construction must change.
