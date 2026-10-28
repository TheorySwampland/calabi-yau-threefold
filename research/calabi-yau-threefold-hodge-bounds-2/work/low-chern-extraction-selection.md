# Weighted residue in the low-Chern selector

Date: 2026-10-28. Status: new source-volume deduction in the currently unbounded selector sector, pending separate mathematical review. The argument uses the actual full weighted Francia divisor and the original threefold minimum. It proves new bounded alternatives when the Chern deficit grows; it does not produce a bounded-degree projection or assume that its target is canonical.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold in a smooth flop class with no nontrivial fibration. Let $H$ be its actual integral nef-big minimum positive integral movable-volume selector. Put

$$
V=H^3\ge730,\qquad c=c_2(X)H,\qquad
r=h^0(X,H)=\frac{2V+c}{12},\qquad
\delta=V-3r=\frac{2V-c}{4}.
\tag{1}
$$

Let $R=\bigoplus_{m\ge0}H^0(X,mH)$ and retain the full primitive quartic count

$$
w=q_4(R)=\dim\frac{R_4}{R_1R_3+R_2R_2}.
\tag{2}
$$

The inherited full weighted equality identifies $w$ with the sum of the intrinsic weights of every minimal Francia core, including its actual nilpotent parameter length. Define

$$
\Delta=\delta-2w.
$$

**Theorem.** Every source in this scope satisfies

$$
\boxed{3V-\frac{4w^2}{V}\le164\Delta+1624,}
\tag{3}
$$

and the integral consequences

$$
\boxed{\Delta\ge3,\qquad
11V\le656\Delta+6536,\qquad
41c+327w\le79V+1629.}
\tag{4}
$$

In particular, for each fixed $D_0\ge0$, the source sector $\delta-2w\le D_0$ has uniformly bounded volume and Hodge numbers. One may use

$$
V\le\max\left\{729,
\left\lfloor\frac{656D_0+6536}{11}\right\rfloor\right\}.
\tag{5}
$$

This allows $\delta$ and $w$ individually to grow in the hypothesis. The earlier [linear deficit theorem](../../calabi-yau-threefold-hodge-bounds/work/linear-deficit-canonical-volume-bound.md) bounded $V$ in terms of $\delta$, while the [weighted adjoint estimate](../../calabi-yau-threefold-hodge-bounds/work/weighted-francia-adjoint-budget.md) gave only $2w\le\delta+10$.

There is a further geometric refinement. On the actual canonical resolution, let $Z_L$ be the fixed divisor of the weighted adjoint system described below, let $N$ be its moving part, and let $m_i$ be the multiplicities of its successive point base. Set

$$
a_L=K_\Sigma Z_L,\qquad
\gamma_L=\frac{NZ_L+\sum_i m_i(m_i-1)}2,
\qquad
\lambda=\delta-2w-a_L-\gamma_L.
\tag{6}
$$

These are actual source quantities, with $a_L,\gamma_L$ nonnegative integers. Then

$$
\boxed{\lambda\ge-10,\qquad
V\le160\max\{\lambda,0\}+1624.}
\tag{7}
$$

Thus a bounded $\lambda$ gives another bounded source sector even when $\Delta$ grows. No freeness of $|H|$, regularity of a six-coordinate base, or chosen rank-six relation is required. The divisor $K_\Sigma+D_{\mathrm{wt}}$ is never assigned the minimum property of $H$.

## The full weighted adjoint on the actual section

Take a general normal Du Val member $S\in|H|$ and its minimal resolution $\Sigma\to S$. The inherited [all-Chern source theorem](../../calabi-yau-threefold-hodge-bounds/work/all-chern-canonical-section-normality.md) gives

$$
K=K_\Sigma,\qquad K^2=V,\qquad
q(\Sigma)=0,\qquad p_g(\Sigma)=r-1,
$$

with $K$ nef and big and its complete canonical map birational. Write $|K|=|M_K|+Z_K$.

Use the full actual weighted divisor

$$
D=D_{\mathrm{wt}}\le Z_K
$$

from [weighted Francia section lifting](../../calabi-yau-threefold-hodge-bounds/work/weighted-francia-section-lifting.md#result) and the [minimal-core parameter theorem](../../calabi-yau-threefold-hodge-bounds/work/minimal-core-parameter-weight.md#result). The [endpoint equality](../../calabi-yau-threefold-hodge-bounds/work/endpoint-exceptional-point-equality.md#result) identifies its weight with (2). Their structural conclusions give

$$
KD=w,\qquad D^2=-w,\qquad
\omega_D\simeq\mathcal O_D,\qquad
h^0(D,\mathcal O_D)=w,
\tag{8}
$$

$$
L:=K+D\text{ nef and big},\qquad
L|_D\simeq\mathcal O_D,\qquad
L^2=V+w.
\tag{9}
$$

Different minimal-core blocks have disjoint support. Within a weighted block the nested cycles may overlap and may be nonreduced; those multiplicities are retained in (8). No reduced decomposition of a weight-$b$ block into $b$ elliptic curves is used.

The residue sequence

$$
0\longrightarrow\omega_\Sigma
\longrightarrow\omega_\Sigma(D)
\longrightarrow\omega_D\longrightarrow0
\tag{10}
$$

and $H^1(\Sigma,K)=q(\Sigma)=0$ give

$$
\boxed{h^0(\Sigma,L)=r-1+w.}
\tag{11}
$$

A section restricting to the unit of $\mathcal O_D$ makes $|L|$ generated along the entire support of $D$. The system contains the canonical system multiplied by the defining section of $D$, so its rational map is birational. For $w=0$, take $D=0$; the same formulas hold with the empty support.

## The adjoint moving curve and its residue

Write

$$
|L|=|N|+Z_L
$$

on $\Sigma$. Because $|L|$ is generated on $D$, $Z_L$ is disjoint from $D$ and the point base of $|N|$ is also disjoint from $D$. Resolve that base, including its infinitely near points,

$$
\rho:T\longrightarrow\Sigma,\qquad
P=\rho^*K,\qquad
M=\rho^*N-\sum_i m_iE_i^*.
\tag{12}
$$

The $E_i^*$ are the orthogonal total-transform exceptional classes. All blowup centres are away from $D$. Both $N$ and $M$ are nef, $M$ is free and big, and

$$
M\cdot\rho^*D=0,\qquad
h^0(T,M)=r-1+w,\qquad P^2=V.
\tag{13}
$$

Set

$$
d=M^2=V+w-\beta,\qquad
\beta=(L+N)Z_L+\sum_i m_i^2\ge0,
\tag{14}
$$

$$
p=PM=KN=V+w-a_L\le V+w,
\qquad a_L=KZ_L=LZ_L\ge0.
\tag{15}
$$

The equality $KZ_L=LZ_L$ uses the disjointness from $D$. No equality $p\le V$ is asserted for this adjoint system.

A general $C\in|M|$ is smooth and integral and is disjoint from $\rho^*D$. Put $A=M|_C$. Since $q(T)=0$, its complete free birational series has

$$
h^0(C,A)=r+w-2=b+2,
\qquad b=r+w-4.
\tag{16}
$$

Adjunction on $T$, followed by restriction to $C$, gives

$$
K_C=2A+D_0,
\qquad
D_0=\left(\rho^*Z_L+\sum_i(m_i+1)E_i^*\right)\big|_C\ge0.
\tag{17}
$$

The term $-\rho^*D$ in $K_T-M$ restricts to zero because $C$ is disjoint from it. Write $\deg D_0=2t$. Then

$$
2t=NZ_L+\sum_i m_i(m_i+1),\qquad
0\le t\le\beta.
\tag{18}
$$

For example, the upper bound follows from $LZ_L,NZ_L\ge0$ and $m_i\le m_i^2$.

The adjunction calculation in the inherited [weighted adjoint lemma](../../calabi-yau-threefold-hodge-bounds/work/weighted-francia-adjoint-budget.md#a-castelnuovo-estimate-for-the-actual-adjoint-system) applies to this actual $M$. It gives the Castelnuovo lower bound

$$
d\ge3h^0(T,M)-7=3b+2.
$$

Thus, writing $d=3b+c_0$,

$$
\boxed{
c_0=\delta-2w+12-\beta=\Delta+12-\beta\ge2,\qquad
\beta\le\Delta+10,\qquad c_0+t\le\Delta+12.
}
\tag{19}
$$

The full fixed and point data give the sharper exact identity

$$
\begin{aligned}
\beta-t
&=LZ_L+\frac{NZ_L+\sum_i m_i(m_i-1)}2\\
&=a_L+\gamma_L,
\end{aligned}
\tag{20}
$$

and hence

$$
\boxed{c_0+t=\lambda+12.}
\tag{21}
$$

Here $\gamma_L\ge0$ because $N$ is nef and $m_i\ge1$. It is integral because $\beta,t,a_L$ are integers. The identity is the weighted-adjoint version of the inherited [canonical half-discrepancy formula](../../calabi-yau-threefold-hodge-bounds/work/canonical-half-discrepancy-section-budget.md#the-source-discrepancy-decomposition). It retains $NZ_L$ and all excess point multiplicities. Since $c_0\ge2$ and $t\ge0$, (21) gives $\lambda\ge-10$.

## Transfer to the original minimum

Let $k$ be the degree of a base-point-free pencil on $C$. The key estimate is

$$
\boxed{16k\ge3V-4\beta-\frac{4w^2}{V}.}
\tag{22}
$$

This uses the original threefold minimum, not a minimum for $L$ or $M$. The inherited [ambient rational-pencil theorem](../../calabi-yau-threefold-hodge-bounds/work/minimum-selector-linear-pencil-transfer.md#the-ambient-pencil-kernel) says that every nonconstant rational pencil on a resolution of the same actual normal section $S\subset X$ has carried degree

$$
f\ge V/4
\tag{23}
$$

against the pullback of $H|_S$, which is $P$ in (12).

If $d\le4k$, then $16k\ge4d=4V+4w-4\beta$, which already implies (22). Suppose $d>4k$. The surface Lazarsfeld–Mukai kernel for the pencil on $C$ is Bogomolov unstable. As in the inherited transfer proof, it supplies a divisor $Q$ with a nonconstant rational pencil such that

$$
G=M-2Q\text{ lies in the positive cone},\qquad
G^2\ge d-4k>0.
\tag{24}
$$

Its carried degree $f=PQ$ satisfies (23). Resolving its point base does not change that degree against $P$. Therefore

$$
0<PG=p-2f\le p-V/2\le V/2+w.
\tag{25}
$$

Surface Hodge index gives

$$
d-4k\le G^2\le\frac{(PG)^2}{V}
\le\frac{(V/2+w)^2}{V}.
\tag{26}
$$

Substitution of $d=V+w-\beta$ proves (22). This is precisely the change needed to transfer a pencil from the weighted adjoint: its mixed degree can reach $V+w$, so the square correction $4w^2/V$ is retained.

There is also a useful lower bound independent of $\Delta$. Nef Chern nonnegativity gives $c\ge0$, so

$$
\delta\le V/2,\qquad
w\le\delta/2+5\le V/4+5.
\tag{27}
$$

Using (19) in (22) gives

$$
16k\ge V-40+8w-\frac{4w^2}{V}\ge V-40,
\tag{28}
$$

where the last inequality uses $0\le w<2V$, automatic from (27) and $V\ge730$.

## The linear curve theorem with the new budget

The inherited [linear curve threshold](../../calabi-yau-threefold-hodge-bounds/work/linear-deficit-canonical-volume-bound.md#the-linear-curve-threshold) applies to any actual data

$$
\deg A=3b+c_0,\qquad h^0(A)=b+2,\qquad
K_C=2A+D_0,\qquad\deg D_0=2t,
$$

with $c_0\ge2$, $t\ge0$, and $c_0+t\le s$, for an integer $s\ge12$. Put

$$
\ell_s=\left\lceil\frac{10(s-2)}3\right\rceil,
\qquad B_s=3\ell_s+4s-3.
\tag{29}
$$

If $b>B_s$, it gives

$$
\operatorname{gon}(C)\le10s-21.
\tag{30}
$$

No arbitrary curve is substituted for (17): the full weighted adjoint constructed above supplies every hypothesis. The theorem is used directly with two different valid choices of $s$.

### Quartic-weight remainder

First choose $s=12+\max\{\Delta,0\}$, using (19). If $b>B_s$, combine (22), (30), and $\beta\le s-2$ to obtain

$$
3V-\frac{4w^2}{V}
\le16k+4\beta
\le164s-344.
\tag{31}
$$

If $b\le B_s$, the identity $V+w=3b+\Delta+12$ and the bound $\ell_s\le(10s-18)/3$ instead give

$$
V+w\le3B_s+s\le43s-63.
$$

This implies (31) as well: $3V-4w^2/V\le129s-189\le164s-344$ for $s\ge12$. Consequently

$$
3V-\frac{4w^2}{V}\le164\max\{\Delta,0\}+1624.
\tag{32}
$$

Equation (27) gives

$$
3V-\frac{4w^2}{V}
\ge\frac{11V}{4}-10-\frac{100}{V}>1624
\qquad(V\ge730).
\tag{33}
$$

Thus $\Delta>0$, proving (3). Combining (3) and (33) and rounding the integral inequality using $400/V<1$ yields

$$
11V\le656\Delta+6536.
\tag{34}
$$

In particular $V\ge730$ forces $\Delta\ge3$.

Substituting $\delta=(2V-c)/4$ into (3) gives the sharper weighted Chern form

$$
41c+328w\le79V+\frac{4w^2}{V}+1624.
\tag{35}
$$

Since (27) also implies $4w^2/V\le w+5+100/V$, integrality and $100/V<1$ give

$$
41c+327w\le79V+1629.
$$

This completes (4) and (5).

### Full geometric residue

Now choose $s=12+\max\{\lambda,0\}$, using the exact identity (21). If $b>B_s$, equations (28) and (30) give

$$
V\le16k+40\le160s-296.
\tag{36}
$$

If $b\le B_s$, then $\Delta\le\delta\le V/2$ gives

$$
V+w=3b+\Delta+12\le3B_s+V/2+12,
$$

and therefore

$$
V\le6B_s+24-2w\le84s-102.
\tag{37}
$$

For every $s\ge12$, $84s-102\le160s-296$. The two cases prove

$$
V\le160s-296=160\max\{\lambda,0\}+1624,
$$

as claimed in (7). In particular $\lambda>0$ once $V>1624$. The inequality does not exclude $\lambda\le0$ throughout the smaller interval $730\le V\le1624$.

## Consequence for extraction selection

The source-boundary theorem now identifies $\kappa_{\mathrm{exc}}$ with $\kappa(X,D_X)$ for the actual reduced divisor of represented sheets sharing a target valuation with an exceptional sheet; see [big-extraction-geometry.md](big-extraction-geometry.md#the-source-boundary-theorem). The bounds above do not assert a numerical inequality between this $D_X$ and the surface divisor $D_{\mathrm{wt}}$. They address another allowed alternative: a bounded source before a projection is selected.

In particular, the old growing-deficit regime is now narrowed as follows. A sequence escaping every movable-volume bound must have

$$
\boxed{
\delta-2q_4(R)\ge\frac{11V-6536}{656}\longrightarrow\infty,
\qquad
\delta-2q_4(R)-a_L-\gamma_L
\ge\frac{V-1624}{160}\longrightarrow\infty.
}
\tag{38}
$$

The second inequality is stated for $V>1624$, where $\lambda>0$. Thus large intrinsic Francia weight, residual fixed degree, and excess point-base contribution cannot collectively account for almost all of the Chern deficit in an unbounded source sequence. The remaining effective residue on the actual adjoint moving curve must itself grow linearly with $V$.

This closes sectors that were left open by the previous $V\le(164\delta+1624)/3$ bound: $\delta$ may grow while $\delta-2w$ stays bounded, or even while $\delta-2w$ grows but $\lambda$ stays bounded. Bounded minimum movable volume gives the Hodge conclusion through the inherited [movable-volume theorem](../../calabi-yau-threefold-hodge-bounds/work/movable-volume-saturation.md). No smoothness or canonicality of a projected coordinate target enters that implication.

The actual low-Chern spinor projection still has, under its separate free-selector, generic-lci and zero-evaluation-excess hypotheses, only $e\le12+\delta$. The argument above does not replace that estimate by $12+\Delta$ or $12+\lambda$. The weighted divisor lies on the canonical surface resolution, and the adjoint pencil is transferred back through the original source; no subtraction of $D_{\mathrm{wt}}$ from the threefold class $H$, or identification of its residual base with a six-coordinate base, is justified.

Nor is a suitable relation with automatic small extraction span produced. The new contribution is the genuinely larger bounded-source alternative (3)–(7). The remaining source sector has both growing map-degree allowance and the positive linear residue in (38); controlling its mixed-support divisor or selecting a bounded-degree map there remains open.
