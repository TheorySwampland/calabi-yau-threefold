# Negative normal degree and fibre cancellation

Date: 2026-10-23. Status: new deductions and a uniform auxiliary construction, pending independent review. The [degree-zero descent theorem](normal-base-vertical-descent.md) removes terminal vertical centres of normal-bundle degree zero. For negative degree, the precise remaining cost comes from rational $(-1)$-components of a transverse fibre. Genus, the local quotient-order bound, and the terminal-blowup geometry alone do not bound that cost. In the Calabi–Yau setting, every such component must lie in an earlier vertical exceptional divisor.

## The exact correction term

Let $\pi:Y=\operatorname{Bl}_C W\to W$ blow up a smooth connected curve of genus $h$ in a smooth projective threefold. Suppose $q:Y\to T$ is a global equidimensional morphism with connected genus-$g$ general fibres, where $T$ is a normal projective surface and $g\geq2$. Let $E$ be the exceptional divisor, assume that $E$ is vertical and that an original ruling of $E\to C$ has positive $q^*A$-degree $b$ for an ample Cartier divisor $A$ on $T$.

Put

\[
 n=\deg N_{C/W}<0,
 \qquad D=q^*A=\pi^*D_0-bE.
\]

The image $\Gamma=q(E)$ is a curve with rational normalization. Factor $E\to\Gamma$ through its Stein curve $\Gamma'\simeq\mathbf P^1$. Write $\nu$ for the degree $\Gamma'\to\Gamma$, and let $G$ be a general smooth connected fibre of $E\to\Gamma'$. Put

\[
 w=\deg(G\to C),\qquad
 m=\nu w,\qquad
 \gamma=g(G).
\tag{1}
\]

Here $w$ is also the degree of an original ruling under $E\to\Gamma'$, and $m$ is its degree over $\Gamma$. Ruled-surface adjunction gives

\[
 \gamma-1=w(h-1),\qquad
 G^2_{\mathrm{tr}}=E\cdot G=\frac{wn}{2}=-a,
 \qquad a\in\mathbf Z_{>0},
\tag{2}
\]

where $G^2_{\mathrm{tr}}$ is the self-intersection on a smooth surface obtained by pulling back a general base curve transverse to $\Gamma$. Indeed, with $\xi=-E|_E$ and an original ruling class $P$, one has $\xi^2=-n$ and $G\equiv w\xi+(wn/2)P$. Consequently

\[
 K_Y\cdot G=2\gamma-2+a
 =w\left(2h-2-\frac n2\right).
\tag{3}
\]

Take the transverse base curve to avoid the singular points of $T$ and $\Gamma$, and choose a general intersection point $t\in\Gamma$. Let its fibre cycle on the smooth transverse surface be

\[
 F_t=\sum_j c_j Z_j.
\]

The $\nu$ components supplied by $E$ are disjoint smooth curves with the invariants in (2), each with a common multiplicity $c\geq1$. For every component $Z_j$, adjunction gives

\[
 K_Y\cdot Z_j=2p_a(Z_j)-2-Z_j^2.
\tag{4}
\]

A component has nonpositive square by the fibre intersection matrix. Since the general fibre has genus at least two, a component of square zero cannot be a rational curve supporting the whole fibre. Thus the only components with negative canonical degree are smooth rational $(-1)$-curves, and their canonical degree is $-1$.

Let

\[
 B_{\mathrm{tail}}
 =\sum_{\substack{Z_j\text{ outside the components supplied by }E\\
                   Z_j\simeq\mathbf P^1,\;Z_j^2=-1}}c_j.
\tag{5}
\]

Since $K_Y\cdot F_t=2g-2$, all the remaining contributions in (4) are nonnegative. It follows that

\[
 \boxed{c\nu(2\gamma-2+a)
 =cm\left(2h-2-\frac n2\right)
 \leq 2g-2+B_{\mathrm{tail}}.}
\tag{6}
\]

The exclusion of the components supplied by $E$ from (5) makes (6) valid even when those components themselves are rational $(-1)$-curves.

If there are no other rational $(-1)$-components, (6) is a genus bound for the terminal normal degree. For example, if $h\geq1$,

\[
 \boxed{-n\leq\frac{4(g-1)}{cm}.}
\tag{7}
\]

Relative minimalization of the transverse surface removes the terms in (5), but can change the original number $a$. A bound on the self-intersection after those contractions is therefore not a bound on $n$ before them.

## Where the correction lies for a Calabi–Yau target

Now assume additionally that $p:Y\to X$ is a birational morphism to a smooth Calabi–Yau threefold, as in the successive-blowup problem. A nowhere-vanishing volume form on $X$ gives

\[
 K_Y\sim R_p,
 \qquad R_p\geq0,
 \qquad\operatorname{Supp}R_p=\operatorname{Exc}(p).
\tag{8}
\]

If a transverse fibre component $Z_j$ is a rational $(-1)$-curve, then $R_p\cdot Z_j=-1$. An effective divisor has nonnegative intersection with a curve not contained in its support. Hence $Z_j$ lies in $\operatorname{Exc}(p)$.

As the point $t$ varies generally on $\Gamma$, these components sweep a divisor. It must be a component of $R_p$ and maps onto $\Gamma$ under $q$. In particular it is both $p$-exceptional and $q$-vertical. Thus

\[
 \boxed{B_{\mathrm{tail}}>0
 \ \Longrightarrow\
 \text{an additional vertical exceptional divisor lies over }\Gamma.}
\tag{9}
\]

Here “additional” means distinct from the terminal $E$, because (5) excludes its components. In an ordinary blowup sequence, such a divisor comes from an earlier step. This is a restriction supplied by the Calabi–Yau volume form; it is not a consequence of equidimensionality or of the genus alone.

There is also a useful distinction within the terminal rational case. If $h=0$, equation (2) forces $w=1$ and $\gamma=0$. A ruled surface over $\mathbf P^1$ with a second fibration transverse to its original ruling is $\mathbf P^1\times\mathbf P^1$. Hence

\[
 N_{C/W}\simeq\mathcal O_{\mathbf P^1}(-a)^{\oplus2},
 \qquad n=-2a,
 \qquad K_Y\cdot G=a-2.
\tag{10}
\]

The telescoping term is

\[
 \delta=D_0\cdot C-b(h-1)
 =-b\left(h-1-\frac n2\right).
\tag{11}
\]

For $h=0,a=1$, this term is zero, although $G$ is a rational $(-1)$-component. Every genuinely negative terminal term in (11) has nonnegative terminal canonical contribution in (6): this holds for $h\geq1$, and for $h=0$ it means $a\geq2$. Its uncontrolled cancellation is therefore carried by the earlier vertical exceptional divisors identified in (9).

This localizes the outstanding obstruction. It does not bound the number or multiplicities of those earlier divisors, and it does not by itself bound the earlier coefficients in $ae=\sum b_i(E_i^*\cdot F)$.

## A uniform auxiliary construction with unbounded correction

The correction in (6) cannot be bounded using only the stated global fibration and terminal-blowup assumptions, even with a fixed smooth rational base and bounded polarization. The following construction proves this for every fixed $g\geq2$ and every integer $a\geq1$. It is not a Calabi–Yau counterexample: the resulting threefold is birational to a projective-line bundle over a surface.

Fix a smooth curve $H$ of genus $g$ and let $B=\mathbf P^1$. Blow up $a$ distinct points of the smooth fibre $H\times\{b_0\}$ in $H\times B$, obtaining a surface fibration $S\to B$. Its fibre over $b_0$ is reduced with simple normal crossings:

\[
 F=G+R_1+\cdots+R_a,
 \qquad
 G\simeq H,\quad G^2=-a,\quad R_i^2=-1.
\tag{12}
\]

Each $R_i$ meets $G$ once, and the $R_i$ are pairwise disjoint.

On $Z=S\times\mathbf P^1_z$, first blow up $G\times\{0\}$, then the disjoint strict transforms of $R_i\times\{0\}$. Let the resulting smooth projective threefold be $Y$. These blowups principalize the pullback of the ideal of $(b_0,0)$ on $B\times\mathbf P^1$, and hence give a projective morphism

\[
 q:Y\longrightarrow
 T:=\operatorname{Bl}_{(b_0,0)}(B\times\mathbf P^1).
\tag{13}
\]

Equidimensionality can be checked on the only nontrivial local model. At a node of (12), write $t=xy$ with $G=(x=0)$ and $R_i=(y=0)$. Blowing up $(x,z)$ first gives the chart $z=x\zeta$, where the residual ideal is $(y,\zeta)$. Blowing up that ideal produces the two maps

\[
 (x,y,\eta)\longmapsto(t,\eta)=(xy,\eta),
 \qquad
 (x,\zeta,\eta)\longmapsto(z,\eta)=(x\zeta,\eta).
\tag{14}
\]

The other chart of the first blowup is $x=z\chi$, with map

\[
 (z,\chi,y)\longmapsto(z,\tau)=(z,\chi y).
\tag{15}
\]

These are maps to the two usual charts of the blown-up base, and every fibre has dimension one. Away from the nodes, the same calculation is a projection or the blowup of the ideal $(t,z)$ in a smooth product. Thus $q$ is globally equidimensional. Its general fibre is $H$; Stein factorization and normality of $T$ give connected fibres.

To exhibit $Y$ as a terminal curve blowup, put $M=\mathcal O_S(G)$ and use projectivization parametrizing lines. The elementary transformation

\[
 S\times\mathbf P^1\dashrightarrow
 W_0=\mathbf P_S(M\oplus\mathcal O_S),
 \qquad [u:v]\longmapsto[su:v],
\tag{16}
\]

where $s$ is the canonical section defining $G$, has as its graph the first blowup $\operatorname{Bl}_{G\times\{0\}}Z$. Here $z=v/u$ near $0=[1:0]$. On the other side this graph is the blowup of the copy $C=G$ in the $\mathcal O_S$-section of $W_0$.

The strict transform of $G\times\mathbf P^1$ is unchanged as a surface, and the graph contracts it along its projective-line ruling. The later centres $R_i\times\{0\}$ map to the copies of $R_i$ in the other, $M$-section of $W_0$. They are smooth, pairwise disjoint, and disjoint from $C$. Blowing up those centres on $W_0$ gives a smooth projective $W$ with

\[
 \boxed{Y=\operatorname{Bl}_C W.}
\tag{17}
\]

Let $L=\mathcal O_G(G)$, so $\deg L=-a$. The neighbourhood of the $\mathcal O_S$-section of $W_0$ is the total space of $M$. The normal bundle of $C$ there splits into its normal bundle in the zero section and the fibre direction. The later blowups are disjoint from $C$, so

\[
 \boxed{N_{C/W}\simeq L\oplus L,
 \qquad \deg N_{C/W}=-2a.}
\tag{18}
\]

The terminal exceptional divisor is $E=G\times\mathbf P^1$. Its image under $q$ is the strict transform

\[
 \Gamma=\widetilde{\{b_0\}\times\mathbf P^1}\subset T,
\]

not the exceptional curve of the base blowup. It is a $(-1)$-curve, and $q|_E$ is its product projection. Thus $c=\nu=w=m=1$ in the notation above. The base $T$ is the fixed blowup of $\mathbf P^1\times\mathbf P^1$ at one point, independent of $a$, so all its local quotient groups are trivial. The ample divisor $A=-K_T$ satisfies $A\cdot\Gamma=1$ and $A^2=7$, giving $b=1$ independently of $a$.

For a general point of $\Gamma$, the fibre is exactly (12). The contributions to its canonical degree are

\[
 K_Y\cdot G=2g-2+a,
 \qquad
 K_Y\cdot R_i=-1,
 \qquad
 B_{\mathrm{tail}}=a.
\tag{19}
\]

Thus (6) is an equality and $-n=2a$ is unbounded at fixed genus, fixed smooth base, fixed polarization, and fixed terminal coefficient $b=1$. Contracting the rational tails removes precisely the arbitrary correction $a$; no bound on that number is retained by relative minimality.

## Consequence for the remaining route

The auxiliary construction excludes an unconditional genus-only bound for the negative normal degree from the global/equidimensional/terminal-ruled hypotheses. It also shows why the local quotient-order bound cannot repair the argument: those groups are trivial throughout the construction.

For the actual Calabi–Yau problem, the additional restriction (9) remains available. An effective next step must control or eliminate the earlier vertical exceptional divisors carrying the rational $(-1)$-tails, while retaining the morphism to the original target or an equally strong way of controlling the image degree. Passing to a relatively minimal transverse surface without accounting for their correction is insufficient. The general negative-degree successive-centre bound is still unresolved.

## Further geometric refinement

The [Calabi–Yau tail contraction](cy-vertical-tail-contraction.md) runs smooth curve blowdowns over the normalized graph of the two maps. It removes all tails with point image on the original Calabi–Yau, and removes every tail under the stated nonrational-centre condition. An exact discrepancy/multiplicity ratio also gives a no-tail criterion on the original model. The terminal blowup survives specified simple incidences, with its normal bundle twisted by a point; multiple incidence can make its image nonnormal. These are changes of factorization, not retrospective bounds on the original negative normal degree.
