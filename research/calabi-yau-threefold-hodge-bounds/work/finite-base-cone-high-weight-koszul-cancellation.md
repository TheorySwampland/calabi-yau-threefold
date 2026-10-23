# High-weight Koszul cancellation for a finite-base cone

Date: 2026-10-23. Status: new algebraic improvement of the full-cone cutoff, pending separate mathematical review. The proof uses the nonzero degree-one part of the Artin Gorenstein reduction to eliminate its highest Koszul terms. In the birational finite-base branch, the full cone tangent module vanishes in weights at most minus seven, and its obstruction module vanishes in weights at most minus ten. Consequently every nonzero weight-minus-five or weight-minus-six tangent direction integrates to a canonical Fano extension. This does not prove that either tangent space is nonzero.

## Result

Let $Y$ be a connected normal projective Gorenstein threefold over $\mathbf C$, let $A$ be ample Cartier, and assume the Calabi–Yau cohomological hypotheses of [birational finite-base quadratic freeness](birational-finite-base-quadratic-freeness.md#result). Suppose that the complete system $|A|$ has finite base scheme and defines a birational map onto its three-dimensional image. Put

$$
R=\bigoplus_{n\ge0}H^0(Y,nA),\qquad
T_R^i=\operatorname{Ext}_R^i(\mathbb L_{R/\mathbf C},R).
$$

Then

$$
\boxed{
T_R^1(-m)=0\quad(m\ge7),\qquad
T_R^2(-m)=0\quad(m\ge10).
}
\tag{1}
$$

The groups are those of the full singular affine cone. No identification with a resolution-source tangent space is made, and no local complete intersection hypothesis on $Y$ is needed for this algebraic statement.

If $Y$ is the canonical ample model of a smooth strict Calabi–Yau threefold with nef and big polarization $H=f^*A$, then every nonzero class

$$
\theta\in T_R^1(-q),\qquad q\in\{5,6\},
\tag{2}
$$

produces a canonical Gorenstein Fano fourfold extension with normal bundle $qA$ and

$$
\boxed{q^3H^3\le V_4.}
\tag{3}
$$

Here $V_4$ is the absolute canonical Gorenstein Fano volume bound used in [the extension argument](nef-big-negative-weight-extension-integration.md#a-higher-weight-direction). A weight-minus-four class has only its primary quadratic obstruction, in $T_R^2(-8)$.

## The Artin reduction

The [quadratic-freeness and generation theorem](birational-finite-base-quadratic-freeness.md) gives that $2A$ is globally generated and $R$ is generated as a $\mathbf C$-algebra in degrees at most three. As in [the mixed-parameter construction](section-ring-negative-cotangent-degree-bound.md#application-to-the-calabiyau-ample-model), choose a homogeneous system of parameters of degrees $(1,1,1,2)$ and set

$$
Q=R/(s_1,s_2,s_3,u),\qquad
\deg s_i=1,\quad \deg u=2.
\tag{4}
$$

The ring $R$ is Cohen–Macaulay Gorenstein with $a(R)=0$. Thus $Q$ is Artin Gorenstein with one-dimensional socle $Q_5$, and $Q_j=0$ for $j>5$. It is generated in degrees at most three. Also

$$
\dim Q_1=h^0(Y,A)-3\ge1,
\tag{5}
$$

because a system with a three-dimensional image has at least four sections. In particular, choose a nonzero $\ell\in Q_1$. The perfect Gorenstein pairing $Q_1\otimes Q_4\to Q_5$ implies

$$
\boxed{Q_5=\ell Q_4.}
\tag{6}
$$

Present $R$ by a weighted polynomial ring $P=\operatorname{Sym}(U_1\oplus U_2\oplus U_3)$, where the variables in $U_j$ have weight $j$. Some of the spaces may be zero. A linear change in $U_1$ makes one variable map to the chosen $\ell$. The same variables generate $Q$, although their presentation of $Q$ need not be minimal. Every weight-four monomial in variables of weights at most three has a factor of weight one or two. Hence

$$
\boxed{Q_4=U_1Q_3+U_2Q_2.}
\tag{7}
$$

The notation on the right means multiplication by the images of the indicated variables. A product of a weight-three variable with a weight-one variable is included in the first summand.

## Cancellation of the highest relation term

Let $K_\bullet=Q\otimes\bigwedge^\bullet(U_1\oplus U_2\oplus U_3)$ be the weighted Koszul complex on the variables of $P$. Its homology is $\operatorname{Tor}^P_\bullet(Q,\mathbf C)$. Write $[v]$ for a basis variable in an exterior factor; its differential is its image in $Q$.

Since $Q$ has top weight five, $K_1$ has no component above weight eight. The weight-eight component is $Q_5\otimes U_3$. It is a boundary: for $a\in Q_4$ and $v\in U_3$,

$$
\partial\bigl(a[\ell]\wedge[v]\bigr)
=\ell a[v]-va[\ell]
=\ell a[v],
\tag{8}
$$

because $va\in Q_7=0$. Equation (6) covers every coefficient in $Q_5$.

The weight-seven component is

$$
(K_1)_7=(Q_4\otimes U_3)\oplus(Q_5\otimes U_2).
\tag{9}
$$

The second summand is a boundary by the same calculation, since $U_2Q_4\subseteq Q_6=0$. For the first summand, use (7). A term $xb[v]$, where $x\in U_1$, $b\in Q_3$, and $v\in U_3$, is the boundary of $b[x]\wedge[v]$ because $vb=0$. A term $yc[v]$, where $y\in U_2$ and $c\in Q_2$, is congruent modulo boundaries to $vc[y]$. This latter term belongs to the already eliminated summand $Q_5\otimes U_2$.

Thus the entire components $(K_1)_7$ and $(K_1)_8$ are boundaries. They are cycles because their images lie in zero graded components of $Q$. Consequently

$$
\boxed{\operatorname{Tor}^P_1(Q,\mathbf C)_j=0\quad(j\ge7).}
\tag{10}
$$

## Cancellation of the highest syzygy term

The complex $K_2$ has no component above weight eleven. Its weight-eleven component is $Q_5\otimes\bigwedge^2U_3$. Every such term is a boundary of

$$
a[\ell]\wedge[v]\wedge[w],
\qquad a\in Q_4,\quad v,w\in U_3,
\tag{11}
$$

because the two terms involving $va$ or $wa$ vanish and (6) supplies every socle coefficient.

In weight ten,

$$
(K_2)_{10}
=(Q_4\otimes\bigwedge^2U_3)
\oplus(Q_5\otimes(U_2\wedge U_3)).
\tag{12}
$$

The second summand is again a boundary of $a[\ell]\wedge[y]\wedge[v]$, with $a\in Q_4$, $y\in U_2$, and $v\in U_3$: the two unwanted coefficients have weights six and seven and vanish.

For a term in the first summand, expand its coefficient using (7). The part with coefficient $xb$, $x\in U_1$ and $b\in Q_3$, is the boundary of $b[x]\wedge[v]\wedge[w]$; its other coefficients lie in $Q_6=0$. The part with coefficient $yc$, $y\in U_2$ and $c\in Q_2$, is the boundary of $c[y]\wedge[v]\wedge[w]$ modulo two terms in $Q_5\otimes(U_2\wedge U_3)$. Those terms were just eliminated.

The relevant exterior factors have different weights whenever a lower-weight variable is introduced, so none of these arguments uses an invalid wedge with a repeated variable. A repeated pair in $\bigwedge^2U_3$ is zero from the outset. It follows that

$$
\boxed{\operatorname{Tor}^P_2(Q,\mathbf C)_j=0\quad(j\ge10).}
\tag{13}
$$

## Passage to the actual cone

The [weighted Tor argument](section-ring-negative-cotangent-degree-bound.md#a-sharper-bound-from-a-weighted-koszul-complex) applies to the same polynomial presentation $P$. If $F_\bullet$ is the minimal $P$-resolution of $R$, then tensoring it with the Koszul complex on the regular parameter sequence in (4) gives a minimal $P$-resolution of $Q$. Therefore $\operatorname{Tor}^P_i(R,\mathbf C)$ is a graded direct summand of $\operatorname{Tor}^P_i(Q,\mathbf C)$. Equations (10) and (13) show that the defining ideal of $R$ has homogeneous generators of weights at most six, and its first syzygy module has generators of weights at most nine.

The [absolute cotangent-cohomology presentation](section-ring-negative-cotangent-degree-bound.md#passage-to-the-full-cotangent-cohomology), using the relation module and first syzygies modulo Koszul syzygies, now gives (1). A homogeneous map of degree $-m$ from either generating module to $R$ vanishes once every generator would land in a negative graded piece. This uses the actual cotangent module of $R$, not the Koszul homology of $Q$ as a substitute for it.

## The remaining obstruction window

The [intrinsic higher-weight integration theorem](nef-big-negative-weight-extension-integration.md#a-higher-weight-direction) puts the successive obstruction for a weight-minus-$q$ path in $T_R^2(-nq)$, $n\ge2$. Equation (1) leaves only $nq\le9$.

| Initial weight | Remaining obstruction order | Consequence |
| --- | --- | --- |
| $q=5,6$ | None | Every nonzero class integrates and satisfies (3). |
| $q=4$ | $n=2$ | A nonzero primary quadratic zero suffices. |
| $q=3$ | $n=2,3$ | Only the quadratic and cubic obstruction remain. |
| $q=2$ | $n=2,3,4$ | Only orders two through four remain. |
| $q=1$ | $n=2,\ldots,9$ | A compatible jet through order nine suffices. |

In particular, $\dim T_R^1(-4)>\dim T_R^2(-8)$ guarantees a nonzero quadratic zero over $\mathbf C$, hence a Fano extension with $4^3H^3\le V_4$. This is the dimension criterion from the integration theorem with the new obstruction cutoff. Neither the inequality nor nonvanishing in (2) follows merely from the present Koszul cancellation.

The result reduces the finite deformation problem and removes weight five from its potentially obstructed part. It does not bound the dimensions of the surviving groups, supply a discriminant estimate, or prove the unrestricted Hodge bound.

## Top-obstruction continuation

The [common-annihilator theorem](top-cone-obstruction-linear-annihilator.md) removes the remaining endpoint $T_R^2(-9)$ under the stated residual-position and finite-base multiplicity inequalities. These hold for smooth-or-cDV complete base length one through five, $V\ge360$, and $0\le c\le2V+24$. The resulting cutoff is $T_R^2(-m)=0$ for $m\ge9$: weight three has only its primary quadratic obstruction, and weight one requires a compatible jet only through order eight. The general algebraic first-syzygy degree bound remains nine; its top constant maps vanish by lower-syzygy compatibility.
