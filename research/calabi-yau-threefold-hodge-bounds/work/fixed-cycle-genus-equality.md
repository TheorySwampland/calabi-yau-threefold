# Genus equality in a canonical fixed subcycle

Date: 2026-10-27. Status: new equality-cycle classification, pending separate mathematical review. Every nonzero subcycle of the actual canonical fixed divisor satisfies $p_a(A)\le KA$. Equality occurs only for a null-root cycle or a degree-one Francia cycle. The apparent degree-two square-zero alternative is proved nef, descends as an actual Cartier curve, and is excluded by the existing atomic ideal-power theorem.

## Result

Use the actual nonfibred minimum-selector source with $V=H^3\ge730$. For a general normal Du Val member $S\in|H|$, let

$$
\pi:\Sigma\longrightarrow S,\qquad
K=K_\Sigma=\pi^*(H|_S),\qquad |K|=|M|+Z.
\tag{1}
$$

For every nonzero effective subcycle $A\le Z$, with its full multiplicity,

$$
\boxed{p_a(A)\le KA.}
\tag{2}
$$

If equality holds, precisely the following numerical alternatives remain.

| $KA$ | $A^2$ | $p_a(A)$ | Type |
| --- | --- | --- | --- |
| $0$ | $-2$ | $0$ | Effective null-root cycle |
| $1$ | $-1$ | $1$ | Degree-one Francia cycle |

In either equality case,

$$
\boxed{h^0(A,\mathcal O_A)=1,\qquad h^1(A,\mathcal O_A)=KA.}
\tag{3}
$$

Every degree-one equality cycle is numerically one-connected. Its unique positive-degree integral component has coefficient one and canonical degree one. That component may have arithmetic genus zero or one; it is not assumed to be a selected one-section component.

In particular,

$$
\boxed{0<A\le Z,\quad KA\ge2
\quad\Longrightarrow\quad p_a(A)\le KA-1.}
\tag{4}
$$

These statements classify the extremal subcycles relevant to intrinsic multiplication. They do not bound how many degree-one Francia cycles occur in the full fixed part or identify the actual ambient quartic quotient with an intrinsic quotient.

## The aggregate bound and the numerical reduction

The [aggregate cycle theorem](canonical-degree-cycle-cohomology.md#result) applies because

$$
0\le KA\le KZ\le\frac{3V}{10}+6<V.
\tag{5}
$$

It gives $h^1(A,\mathcal O_A)\le KA$. Since a nonempty projective scheme has the constant section, $h^0(A,\mathcal O_A)\ge1$, and

$$
p_a(A)=h^1(A,\mathcal O_A)-h^0(A,\mathcal O_A)+1\le KA.
\tag{6}
$$

This proves (2), and equality forces both equalities in (3).

Suppose now that $p_a(A)=KA=e$. Adjunction gives

$$
A^2=e-2.
\tag{7}
$$

Hodge index yields

$$
e^2-Ve+2V\ge0.
\tag{8}
$$

By (5), $e\le V-3$. If $e\ge3$, the convex polynomial in (8) is at most its common endpoint value $9-V<0$ on $[3,V-3]$. Thus

$$
e\in\{0,1,2\}.
\tag{9}
$$

When $e=0$, every component is $K$-null. Such integral curves are smooth rational $(-2)$-curves, by nef-big Hodge index and adjunction. Their intersection matrix is a sum of negative ADE Cartan matrices. Equation (7) says exactly that $A$ is an effective root cycle of square $-2$. Its structure-sheaf cohomology is (3).

## Orthogonality in degree two

Suppose $e=2$, so $A^2=0$. We first prove orthogonality to every integral $K$-null curve $R$, whether or not it occurs in $A$. Such a curve has $R^2=-2$. If $AR\ne0$, choose $\epsilon\in\{1,-1\}$ so that $\epsilon AR>0$. Then

$$
K(2A+\epsilon R)=4,\qquad
(2A+\epsilon R)^2=4|AR|-2\ge2.
\tag{10}
$$

Hodge index would imply $16\ge2V$, contrary to $V\ge730$. Hence

$$
\boxed{AR=0\quad\text{for every integral }K\text{-null }R.}
\tag{11}
$$

The class with a minus sign in (10) need not be effective. Hodge index applies to every divisor class, so this test does not assume effectivity of $2A-R$.

## Actual nefness of the degree-two cycle

Write $A=\sum_i m_iC_i$. If some component satisfies $AC_i>0$, equation (11) shows that $d=KC_i>0$. Since $KA=2$, one has $d\in\{1,2\}$.

If $d=2$, the component has coefficient one and is the only positive-degree component. All remaining components are null and have zero intersection with $A$ by (11). Therefore

$$
A^2=AC_i>0,
\tag{12}
$$

contrary to $A^2=0$.

If $d=1$, adjunction on the integral curve gives $C_i^2=2p_a(C_i)-3\ge-3$. Consequently

$$
K(2A+C_i)=5,\qquad
(2A+C_i)^2=4AC_i+C_i^2\ge1.
\tag{13}
$$

Hodge index would give $25\ge V$, again a contradiction. Thus no component has positive intersection with $A$. Since

$$
0=A^2=\sum_i m_iAC_i,
\tag{14}
$$

all these intersections are zero. Every curve outside the support of the effective $A$ meets it nonnegatively. Hence

$$
\boxed{A\text{ is nef}.}
\tag{15}
$$

This proves the required geometric property. Square zero alone was not substituted for nefness.

## Descent and exclusion

The degree-two nef square-zero cycle is connected and primitive. Indeed, each connected component is nef and square zero, with positive even canonical degree. Their degrees sum to two, so there is only one. If every coefficient were divisible by $m>1$, then $m=2$ and $A=2B$ would have $KB=1$, $B^2=0$, contradicting adjunction parity.

The [numerical one-connectedness lemma](atomic-nef-genus-two-cycle-exclusion.md#numerical-one-connectedness) therefore applies. Equation (11) makes $A$ orthogonal to every $\pi$-exceptional curve. The [Cartier descent theorem](degree-two-fixed-chain-residual-vanishing.md#cartier-descent) supplies an actual effective Cartier divisor $\bar A$ on $S$, with

$$
\pi^*\bar A=A.
\tag{16}
$$

Thus $\bar A$ is an actual lci curve in the smooth threefold, including at its Du Val contacts. The [small nef square-zero cycle theorem](atomic-nef-genus-two-cycle-exclusion.md#result) gives

$$
h^0(X,H)\le2KA+7=11.
\tag{17}
$$

This contradicts $h^0(X,H)\ge\lceil V/6\rceil\ge122$. The degree-two equality alternative is excluded with its actual scheme structure retained.

## Structure in degree one

It remains to explain the degree-one assertion. Here $KA=1$ and $A^2=-1$. For every nonzero effective subcycle $B\le A$, its canonical degree is zero or one. If $KB=0$, Hodge index gives $B^2<0$. If $KB=1$, then $B^2\le1/V<1$, and adjunction makes $B^2$ odd, so again $B^2\le-1$.

For any decomposition $A=B+C$ into two nonzero effective divisors,

$$
2BC=A^2-B^2-C^2=-1-B^2-C^2\ge1.
\tag{18}
$$

The left side is an even integer, hence $BC\ge1$. Thus $A$ is numerically one-connected. Its degree-one positive component has coefficient one, and all other components are null.

For that positive component $C$, Hodge index gives $C^2<1$, while adjunction gives $C^2=2p_a(C)-3$. Therefore its possible data are

$$
(KC,p_a(C),C^2)=(1,0,-3)\quad\text{or}\quad(1,1,-1).
\tag{19}
$$

The first alternative is relevant to higher-section gluing. For example, the numerical configuration $C^2=-3$, $KC=1$, $R^2=-2$, $KR=0$, $CR=2$ gives the cycle $A=C+R$ with $KA=1$, $A^2=-1$, and $p_a(A)=1$. This is a configuration illustrating the distinction, not an existence claim for the actual minimum source. If such an $R$ is the entire exceptional $A_1$ configuration, the cycle is orthogonal to it and the Cartier-descent theorem applies. The equality classification therefore should be formulated for actual cycles, rather than only for integral genus-one positive components.

## Multiplication boundary

For every nonzero $B\le Z$, equation (2) gives

$$
\deg(2K|_B)=2KB\ge2p_a(B).
\tag{20}
$$

If $B$ is not one of the two equality types in the table, the stronger inequality is

$$
\deg(2K|_B)\ge2p_a(B)+2.
\tag{21}
$$

Thus the only subcycles at the numerical boundary for intrinsic normal generation are null roots and degree-one Francia cycles. Deciding which of these actually contribute to multiplication, and passing from intrinsic multiplication to the full ambient primitive quartic quotient, are separate statements. The [intrinsic multiplication analysis](fixed-cycle-francia-multiplication.md) uses this classification for the former step.
