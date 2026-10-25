# Rank-six deficit budget below the high-Chern range

Date: 2026-10-25. Status: new transport of the actual rank-six and spinor arguments, pending separate mathematical review. Genuine rank-six relations exist in every fixed ratio range $c_2(X)H/H^3>1$ once the minimum volume is large. The three-dimensional coordinate-image budget, under its separate free-selector and base hypotheses, grows with the negative Chern gap. A fixed ratio strictly between one and two therefore does not give a bounded target from these inequalities alone. It instead forces positive point-supported spinor charge of order $c_2(X)H-H^3$.

## Source and notation

Let $X$ be a smooth strict projective Calabi–Yau threefold in a class with no fibred smooth flop model. Let $H$ be an integral nef representative of the actual minimum positive integral movable volume. Put

$$
d=H^3,\qquad c=c_2(X)H,\qquad
r=h^0(X,H)=\frac{2d+c}{12},\qquad
J=3r-d=\frac{c-2d}{4}.
\tag{1}
$$

The [canonical moving-volume theorem](canonical-moving-volume-bound.md) already bounds the range $J\ge-2$. The present note concerns $J<0$ and writes

$$
D=-J=\frac{2d-c}{4}>0.
\tag{2}
$$

The [minimum birationality theorem](minimum-volume-birationality.md) makes $|H|$ birational for $d\ge730$, without a Chern lower bound. It does not make $H$ free.

The [all-Chern section theorem](all-chern-canonical-section-normality.md) supplies a general normal Du Val member of $|H|$ throughout this minimum-selector range. The subsequent [linear deficit theorem](linear-deficit-canonical-volume-bound.md) gives $41c\le79d+1624$ for $d\ge730$. Thus an unbounded sequence has Chern ratio at most $79/41$. These advances do not assert that $H$ is free or that the chosen rank-six coordinate base has the generic regularity required below. The lower ratio range still contains the point-charge problem studied here.

The next rank-production statement requires no freeness. Freeness is added explicitly for the later Serre-curve and residual calculation. No minimum property is assigned to $2H$.

## Actual rank-six production

Let $\eta\ge0$ be the cokernel dimension of

$$
\operatorname{Sym}^2H^0(X,H)\longrightarrow H^0(X,2H),
\tag{3}
$$

and let $K$ be its kernel. Riemann–Roch gives

$$
\operatorname{codim}K=d+2r-\eta.
\tag{4}
$$

The minimum-selector ruling argument excludes every nonzero relation of rank at most four. Applying the general result of [rank-six relation from degree divisibility](rank-six-relation-degree-divisibility.md#result), put

$$
\begin{aligned}
E_{\rm rel}
&=6r-16-\operatorname{codim}K\\
&=4r-d+\eta-16
=\frac{c-d}{3}+\eta-16,\\
w_r&=s_2(r-3)+s_2(r-2)+s_2(r-1)-5.
\end{aligned}
\tag{5}
$$

Here $s_2$ is binary digit sum. Its unchanged odd-rank degree argument gives

$$
\boxed{E_{\rm rel}>w_r
\quad\Longrightarrow\quad
\text{an actual rank-six family of dimension at least }E_{\rm rel}.}
\tag{6}
$$

In particular, $c>d+48$ gives a positive-dimensional intersection with the rank-at-most-six locus. That dimension inequality alone does not distinguish rank five from rank six; (6) does.

For $0<\varepsilon<1$ and

$$
(1+\varepsilon)d\le c<2d,
\tag{7}
$$

one explicit sufficient threshold is

$$
\boxed{
d\ge\max\{730,169/\varepsilon^2\}.
}
\tag{8}
$$

Indeed, $r<d/3$ gives $w_r\le3\log_2d-2$, while $E_{\rm rel}\ge\varepsilon d/3-16$. For $d\ge730$, $\log_2d\le\sqrt d$. If $\sqrt d\ge13/\varepsilon$, then

$$
\varepsilon d-9\sqrt d
=\sqrt d\,(\varepsilon\sqrt d-9)
\ge52/\varepsilon>42.
\tag{9}
$$

This proves the strict inequality in (6). No claim of an optimal threshold is made.

A curve image of the six coordinates is excluded by divisor-section exclusion: a general fibre divisor would make five independent linear combinations vanish along one effective prime. A surface image is a separate possibility, already covered by [the surface-projection theorem](minimum-selector-surface-projection-bound.md), which gives Hodge sum at most $42$ with arbitrary coordinate base and no Chern or freeness hypothesis. Outside that bounded branch, the rank-six coordinate image is a threefold

$$
T\subset Q^4,\qquad
T\in|\mathcal O_{Q^4}(\alpha)|,\qquad
\alpha\ge2.
\tag{10}
$$

Production of this relation does not produce generic lci base curves, free $H$, or vanishing full-evaluation excess.

## Hypothesis for the spinor budget

For the remainder assume that $H$ is free, and fix an actual rank-six relation with three-dimensional image. Require that every positive-$H$-degree coordinate-base curve is generically lci. Null base curves can have arbitrary local structure.

Let $E,F$ be the two reflexive spinor hulls. Define

$$
\begin{gathered}
a=Hc_2(E),\quad b=Hc_2(F),\qquad
t_E=c_3(E),\quad t_F=c_3(F),\quad N=t_E+t_F,\\
u=h^0(E)-4,\quad v=h^0(F)-4,\qquad
p=h^2(E),\quad q=h^2(F),\\
B=h^1(E)+h^1(F),\qquad
\gamma=(u-q)+(v-p)\ge0.
\end{gathered}
\tag{11}
$$

Write $s$ for the $H$-degree of the common one-dimensional canonical cokernel cycle. The positive generic-lci hypothesis identifies it with the positive coordinate-base degree.

The geometric construction in [null Serre-curve numerical descent](null-serre-curve-numerical-descent.md#the-point-defect-inequality) does not use $c\ge2d$: the integral Stein curve, its free birational $H$-series, and Castelnuovo give

$$
t_E\ge3p,\qquad t_F\ge3q,\qquad
\zeta:=N-3(p+q)\ge0.
\tag{12}
$$

The relevant cohomological inequalities likewise do not use that Chern condition:

$$
q\le u,\qquad p\le v,\qquad
u+v\le r-5,\qquad a+b=d-s.
\tag{13}
$$

Freeness is used in the curve-series step. Normality of a general member of $|H|$ is not substituted for it. In particular, a hull-singular point lying in the complete base cannot simply be avoided when restricting to such a member.

## Exact deficit identity

Rank-two Riemann–Roch and the canonical complexes give

$$
\frac{c-d+3s+3N}{6}
=8+\gamma+2(p+q)-B.
\tag{14}
$$

Substituting (2) and (12) yields the exact identity

$$
\boxed{
d-N+3s+4\zeta+6B
=48+4D+6\gamma.
}
\tag{15}
$$

For the two integral Stein curves, set

$$
\kappa_E=\frac{a-t_E}{2},
\qquad
\kappa_F=\frac{b-t_F}{2}.
\tag{16}
$$

Equation (13) gives the slightly sharper individual estimates

$$
\kappa_E\ge h^1(E)+1+(v-p),\qquad
\kappa_F\ge h^1(F)+1+(u-q).
\tag{17}
$$

Consequently

$$
d-s-N\ge2B+4+2\gamma,
\qquad
\boxed{s+\zeta+2B\le11+D+\gamma.}
\tag{18}
$$

Let $L$ be the free six-coordinate moving divisor on a resolution, put $W=L^3$, and write $e=[\mathbf C(X):\mathbf C(T)]$. The same residual-duality calculation on the Gorenstein ample model gives nonnegative integers $\bar z_E,\bar z_F$ with

$$
a-t_E=W/2+\bar z_E,\qquad
b-t_F=W/2+\bar z_F.
\tag{19}
$$

Only the substitution of a sign changes from the former high-Chern budget. Its exact form is now

$$
\boxed{
W+\bar z_E+\bar z_F+4s+4\zeta+6B
=48+4D+6\gamma,\qquad W=2\alpha e.
}
\tag{20}
$$

These formulas retain $\gamma$; its vanishing is not inferred from genuine rank-six production.

## Stationary relation and positive point charge

Assume additionally $\gamma=0$. For example, the [generic curve defect theorem](minimum-selector-generic-curve-defect-budget.md#generic-flatness-forces-vanishing) supplies this for a general point of a whole relation component whose entire curve base is generically lci. With arbitrary non-lci null curves, a separate stationarity input is retained, as in the null-curve descent theorem.

Equations (15), (18), and (20) become

$$
\boxed{
s+\zeta+2B\le11+D,\qquad
4\le W\le48+4D-4s.
}
\tag{21}
$$

Thus the target and covering bounds are

$$
\alpha e\le24+2D-2s,\qquad
\alpha\le24+2D-2s,\qquad
e\le12+D-s.
\tag{22}
$$

Most importantly, (15) is equivalently

$$
\boxed{
N=c-d+3s+4\zeta+6B-48
\ge c-d-48.
}
\tag{23}
$$

Hence in the fixed lower-ratio range $c\ge(1+\varepsilon)d$,

$$
N\ge\varepsilon d-48.
\tag{24}
$$

The point-supported reflexive singularity charge is therefore necessary for an unbounded sequence in this conditional free-selector sector. It cannot be discarded as a bounded correction.

If both hulls are locally free, $N=0$, and (23) gives the actual conclusion

$$
\boxed{d\le48/\varepsilon.}
\tag{25}
$$

More generally, a bound $N\le C$ gives $d\le(C+48)/\varepsilon$. This is a conditional source-volume bound, not production of locally free hulls.

## What a fixed ratio does not bound

Suppose $0<\varepsilon\le1/2$ and

$$
(1+\varepsilon)d\le c\le(2-\varepsilon)d.
\tag{26}
$$

Then the stationary budget gives only

$$
W\le2d-c+48\le(1-\varepsilon)d+48.
\tag{27}
$$

This is a relative decrease in the moving cube, not an absolute target-degree or covering-degree bound. The moving divisor $L$ is on a resolution of a subsystem; minimum volume for $H$ does not assert $L^3\ge H^3$.

The limitation is visible even in the numerical sector $s=B=\gamma=\zeta=\bar z_E=\bar z_F=0$. For integers $n\ge5$, set

$$
\begin{gathered}
d=24n,\qquad c=36n,\qquad r=7n,\qquad D=3n,\\
a=b=12n,\qquad
t_E=t_F=6n-24,\qquad
p=q=u=v=2n-8,\\
N=12n-48,\qquad
\kappa_E=\kappa_F=3n+12,\qquad
W=12n+48.
\end{gathered}
\tag{28}
$$

These integers satisfy all identities and nonnegativity inequalities (12)–(24), including $u+v\le r-5$. Numerically one may take $e=1$ and $\alpha=6n+24$, or $\alpha=2$ and $e=3n+12$. Thus the displayed inequalities alone bound neither factor of $\alpha e$. This is an arithmetic consistency ray, not a Calabi–Yau construction or a claim that its sheaves and target exist.

More precisely, put

$$
P_{\rm res}=\bar z_E+\bar z_F+4s+4\zeta+6B.
\tag{29}
$$

For a stationary relation, an absolute bound for $W$ from (20) requires a new estimate of the form

$$
\boxed{P_{\rm res}\ge2d-c-C}
\tag{30}
$$

with an absolute constant $C$. The present arguments give $P_{\rm res}\ge0$, which does not absorb a Chern deficit proportional to $d$. Alternatively, a uniform upper bound on $N$ would close the source directly through (23). Neither estimate is established.

The actual lower-Chern frontier consequently has two distinct unresolved interfaces: extending or replacing the free-selector and generic-base hypotheses needed for the curve budget, and controlling the linear deficit after those hypotheses are granted. Genuine rank-six production and the already bounded surface-image alternative do not remove either interface.

## Subsequent geometric interface

The [Du Val restriction calculation](du-val-spinor-restriction-correction.md) cancels the surface-hull correction under explicit Serre-descent hypotheses without requiring $H$ to be free. The stronger point-charge inequality becomes $t_E+\eta_E\ge3p$, where $\eta_E$ is the genus lost on blowing up the non-Cartier base ideal of the integral Stein-curve series. Its exact pair budget retains $4(\eta_E+\eta_F)$ on the right. This cost has not been bounded by the complete-system surface defect.

In the free-selector setting of this note, [the smooth Serre-curve theorem](smooth-serre-curve-ratio-bound.md) gives

$$
c\le\frac95d+48+6\gamma-\frac85e
$$

if the larger-degree hull has a smooth integral full general canonical Serre curve. The proof retains the point charge through the self-intersection of that curve on a resolved coordinate section. It permits singular reflexive hulls, but does not establish the required curve smoothness for every relation.

The [projective-line construction](coordinate-base-projective-line-interface.md) presents the entire coordinate base by explicit adjoint multiplication maps with entries of degree at most three. Their ranks grow with $d$. It supplies an exact finite-module interface without identifying the resulting cokernel with $N$ or claiming a uniform point-charge bound.
