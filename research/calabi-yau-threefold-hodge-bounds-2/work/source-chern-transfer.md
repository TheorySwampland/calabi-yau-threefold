# Source Chern transfer for a canonical-weight blowup tower

Date: 2026-10-28. Assigned baseline: `f74f431`. Status: new exact source-Chern comparison and direct Hodge consequence for arbitrary smooth blowup towers with the stated final weighting; pending separate mathematical review. Intersecting and infinitely near centres are allowed. The correction need not be nonnegative for other final weights, even when both final nef conditions hold.

## Result and actual weighting

Let $X$ be a smooth strict projective Calabi–Yau threefold and let $H$ be integral nef-big. Take an actual finite tower

$$
T=T_n\xrightarrow{\pi_n}T_{n-1}\longrightarrow\cdots
\xrightarrow{\pi_1}T_0=X,
\qquad \pi:T\longrightarrow X,
\tag{1}
$$

where every step is the blowup of a smooth connected curve or a point. There is no disjointness condition: later centres may lie in previous exceptional divisors or their intersections. Put $H_i=(\pi_1\circ\cdots\circ\pi_i)^*H$.

Use the source volume form to choose the full effective relative canonical divisor

$$
K=K_T^\Omega=K_{T/X}\ge0.
$$

Suppose the actual final divisor satisfies

$$
\boxed{L\sim_{\mathbf Q}\pi^*H-\lambda K,\qquad \lambda\ge0,}
\tag{2}
$$

where $L$ and $A=L-K$ are integral nef-big. No nefness of an intermediate transform of $L$ or $A$ is required. In (2), $K$ includes its full discrepancy coefficients; it is not the reduced exceptional divisor.

Write $\nu=L^3$ and $c=c_2(X)H$.

**Theorem.** There is the exact formula

$$
\boxed{
c_2(T)L
=c+\sum_{\substack{i\text{ a curve}\text{ blowup}}}
H_{i-1}\cdot C_i
\ge c.
}
\tag{3}
$$

Here $C_i\subset T_{i-1}$ is the actual centre at that step. In particular,

$$
\boxed{c_2(X)H\le12\nu+36.}
\tag{4}
$$

If all centres map to points on $X$, the sum in (3) is zero, so the two Chern pairings are equal. Arbitrarily long infinitely near towers in that sector have no accumulated source-Chern error.

Assume additionally that $H$ has the actual small terminal Gorenstein ample presentation required in [hodge-carrier-production.md](hodge-carrier-production.md#general-carrier-theorem). Then its general source-carrier theorem applies to the same trace $H$. With its retained rank $r_L\ge0$, equation (4) gives

$$
\boxed{
h^{1,1}(X)+h^{2,1}(X)
\le4\,834\,228\,288\,\nu+93\,888-2r_L.
}
\tag{5}
$$

The source trace need not attain a minimum. If an actual pair of the form (2) attains an adjoint minimum, its objective may be substituted for $\nu$; no general presentation theorem for minimizers is asserted.

## Pullback transport through every centre

For a blowup $\rho:W'\to W$ of a smooth curve $C$ in a smooth projective threefold, and any Cartier divisor $D$ on $W$, the exact Chern identity is

$$
\boxed{c_2(W')\rho^*D=c_2(W)D+D\cdot C.}
\tag{6}
$$

One can obtain it by comparing the Riemann–Roch formulas for $\rho^*D$ and $D$. Their Euler characteristics agree because $R\rho_*\mathcal O_{W'}=\mathcal O_W$. Their cubes and canonical-square-degree terms satisfy

$$
(\rho^*D)^3=D^3,\qquad
K_{W'}(\rho^*D)^2=K_WD^2,\qquad
K_{W'}^2\rho^*D=K_W^2D-D\cdot C.
$$

The remaining Riemann–Roch term gives (6). For a point blowup, the last correction is zero and

$$
c_2(W')\rho^*D=c_2(W)D.
\tag{7}
$$

Apply (6)–(7) to the actual pullbacks $H_{i-1}$ in (1). They remain nef at every step, regardless of the behaviour of the moving or adjoint classes. Therefore every curve degree $H_{i-1}C_i$ is nonnegative, and induction proves

$$
\boxed{
c_2(T)\pi^*H
=c_2(X)H+\sum_{i\text{ curve}}H_{i-1}C_i.
}
\tag{8}
$$

This sum includes the actual infinitely near centres. If $C_i$ maps to a point on $X$, its degree against the pulled-back $H$ is zero. No sign assertion is being made for $c_2(T)$ paired with an individual exceptional divisor.

## The full canonical correction pairs to zero

Every $T_i$ is smooth and birational to $X$, so $\chi(\mathcal O_{T_i})=0$. Threefold Riemann–Roch gives

$$
\boxed{c_2(T)K_T=-24\chi(\mathcal O_T)=0.}
\tag{9}
$$

This is the existing canonical identity recorded in [adjoint-covering-curve.md](adjoint-covering-curve.md). It applies to the whole divisor $K_T$, including the additional coefficients created by infinitely near centres.

Pair (2) with $c_2(T)$ and use (9). The entire canonical term vanishes, and (8) becomes exactly (3). Thus the proof uses the full canonical support rather than assigning a nonnegative sign to its separate components.

The final admissibility supplies the already proved [general numerical estimate](direct-hodge-production.md#a-numerical-bound-on-an-arbitrary-admissible-model)

$$
c_2(T)L\le12L^3+36.
$$

Together with (3), it proves (4). The [general small-trace Picard bound](hodge-carrier-production.md#a-linear-picard-bound-without-a-source-chern-comparison) and the original source inequality $e(X)+96c_2(X)H\ge0$ then give (5). The source's $H^2$ and $H^3$ carrier injections are those already proved there; no smallness of the new $L$-carrier is assumed.

## What the weighting means at an infinitely near step

For a centre of codimension $r_i$, let $F_i$ be its exceptional divisor. The actual recursive canonical formula is

$$
K_{T_i}=\pi_i^*K_{T_{i-1}}+(r_i-1)F_i.
$$

Consequently the classes in (2) have the recursive form

$$
L_i=\pi_i^*L_{i-1}-\lambda(r_i-1)F_i,
\qquad
A_i=\pi_i^*A_{i-1}-(\lambda+1)(r_i-1)F_i.
\tag{10}
$$

When a centre is contained in older canonical support, its old multiplicity also enters the pullback in this formula. The final strict-prime weights are therefore proportional to the actual discrepancies, which need not remain one or two. Equation (3) handles those weights without a bound on the tower length or on the discrepancies.

The theorem assumes the final nef-big conditions. It does not assert that the recursion (10) preserves nefness for an arbitrary proposed tower, or that every admissible tower has the proportionality (2).

## A negative correction for other actual weights

The restriction (2) cannot simply be dropped. There is an elementary actual infinitely near configuration showing that both final nef conditions alone do not make the Chern correction nonnegative.

Blow up a point of $X$, with exceptional plane $E$, then blow up a line $\ell\subset E$. On the resulting smooth $T$, write $E'$ for the strict plane and $F$ for the second exceptional divisor. Then

$$
K_T=2E'+3F.
$$

For an actual moving class

$$
L=\pi^*H-aE'-(a+b)F,
$$

the Chern calculation (6), together with

$$
c_2(T)F=-K_{\operatorname{Bl}_pX}\cdot\ell=2,
\qquad c_2(T)E'=-3,
$$

gives

$$
\boxed{c_2(T)L-c_2(X)H=a-2b.}
\tag{11}
$$

The canonical-weight case is $a=2b$, and its correction is zero as predicted by (3).

The negative case $a=b=t>0$ is realizable with both final classes nef-big. In local parameters $x,y,z$ at the source point, choose the line $z=0$ in the first exceptional plane. The two blowups principalize the actual finite-colength ideal

$$
\mathfrak a=(z)+\mathfrak m_p^2,
\qquad
\mathfrak a\mathcal O_T=\mathcal O_T(-E'-2F).
$$

For example, in the first $x$-chart the pulled ideal is $x(x,z/x)$, and the second blowup makes its remaining factor principal. Thus $\mathcal O_T(-tE'-2tF)$ is generated over $X$. For a sufficiently positive ample source $H$, the corresponding $L$ is generated and big.

The other divisor $A=L-K_T$ is ample for sufficiently positive $H$. Indeed $E'\simeq\mathbf P^2$ has normal bundle $\mathcal O(-2)$, and $F\simeq\mathbb F_2$. On these two fibre components its exceptional part restricts respectively to $\mathcal O_{\mathbf P^2}(1)$ and to

$$
(t+1)S+(2t+3)f,
\qquad S^2=-2,
$$

which is ample. It is therefore relatively ample over $X$, and adding a sufficiently positive pullback makes $A$ ample globally. Formula (11) then gives the genuinely negative correction $-t$.

This is a construction on any supplied smooth Calabi–Yau source, with a varying sufficiently positive trace. It is not an unbounded-Hodge family or an assertion about a minimizing trace. Its role is to show why the cancellation of the **whole** canonical divisor in (9), or another proved geometric budget, is necessary.

## Remaining source comparison

The canonical-weight tower supplies a direct source-Chern and full-Hodge estimate beyond disjoint or nodal all-crossing centres, including arbitrarily deep infinitely near support. The general carrier theorem already retains all source cohomology in this sector; equation (3) supplies its missing source-Chern input.

For arbitrary final exceptional weights, the terms in (11) and their higher analogues need a separate bound. Neither final nefness alone nor persistence of an ordinary point valuation proves their nonnegativity. No universal source-Chern comparison, uniform adjoint objective, or unrestricted Hodge bound is concluded.
