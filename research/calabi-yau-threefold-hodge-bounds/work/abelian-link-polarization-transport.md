# Abelian link polarization transport

Date: 2026-10-27. Status: new complete transport argument for arbitrary smooth projective abelian links, pending separate mathematical review. The actual ample restrictions at the two ends need not agree after the interfaces are identified. Their difference is nevertheless controlled by the normal class and a weighted effective defect. The proof uses a regular surface model over the generic point of each defect curve; it asserts no global blowup factorization of the threefold link.

## Result

Let $V$ be a smooth projective threefold with two disjoint abelian divisors $A_0,A_\infty$ such that

$$
K_V+A_0+A_\infty\sim0,
\tag{1}
$$

and suppose it is a birational standard $\mathbf P^1$-link. Identify its boundaries with an abelian surface $A$ by the orbit correspondence. The [abelian-interface argument](abelian-interface-albanese-constraint.md#internal-action-and-normal-defect) gives an effective integral divisor

$$
F=\sum_Cm_CC,\qquad N_0+N_\infty=-F,
\tag{2}
$$

where $N_i=\mathcal O_{A_i}(A_i)$ and line-bundle notation is additive.

Let $P$ be an ample rational divisor on $V$, write $H_i=P|_{A_i}$, and let $\ell>0$ be its degree on the general ruling fiber. Then there is an effective rational divisor $W$ supported on $F$ such that

$$
\boxed{H_\infty=H_0-\ell N_0-W,\qquad
0\le W\le\ell F.}
\tag{3}
$$

The inequalities in (3) hold coefficient by coefficient for the displayed effective representatives. In particular $W$ and $\ell F-W$ are nef on $A$. If $P$ is integral, then $\ell$ and the coefficients of $W$ are integers. Whenever $m_C>0$, the coefficient at $C$ is strictly between $0$ and $\ell m_C$.

## The ruling is a morphism

The birational ruling gives a rational map $V\dashrightarrow A$. It extends to a morphism

$$
g:V\longrightarrow A.
\tag{4}
$$

One can obtain (4) from the Albanese morphism and birational invariance of the Albanese variety. Equivalently, resolve the rational map: all exceptional rational curves map constantly to the abelian target, so the map descends. Its restrictions to the boundaries are the orbit identifications, hence isomorphisms. Its general fiber is $\mathbf P^1$. Stein factorization shows that its fibers are connected, because the finite factor is birational over the normal surface $A$.

The automatic multiplicative-group action has open cells

$$
U_0\simeq\operatorname{Tot}(N_0),\qquad
U_\infty\simeq\operatorname{Tot}(N_\infty),
\tag{5}
$$

over this same morphism. Compactify the first cell by its infinity section:

$$
P_0=\mathbf P_A(\mathcal O_A\oplus N_0).
\tag{6}
$$

The conventions in (6) make the zero section have normal $N_0$. The boundary $A_\infty$ on $V$ has the valuation of the infinity section of $P_0$.

## The generic regular surface model

Fix an irreducible curve $C\subset A$ and put $R=\mathcal O_{A,\eta_C}$. The base changes $V_R$ and $(P_0)_R$ are integral regular surfaces proper over the discrete valuation ring $R$. Regularity of $V_R$ follows by localization from smoothness of $V$. Their common generic fiber is $\mathbf P^1$, and they share the full open cell $(U_0)_R$.

Every prime divisor of $(P_0)_R$ persists on $V_R$. All primes other than the infinity section meet the common open cell; the infinity section persists as the second boundary valuation. Therefore the inverse birational map contracts no curve. It follows that

$$
\phi_C:V_R\longrightarrow(P_0)_R
\tag{7}
$$

is a morphism. Here is the surface argument. Resolve its indeterminacy by a minimal sequence of point blowups of $V_R$. If the last exceptional curve were contracted by the morphism to $(P_0)_R$, that morphism would descend across the last blowdown, contradicting minimality. Otherwise its image would be a curve contracted by the inverse birational map, which has just been excluded. Thus no blowup is required to resolve the map.

The needed surface resolution and factorization statements hold for regular two-dimensional schemes over a DVR, not only for surfaces over an algebraically closed field; see [Stacks, Lemma 54.4.3, tag 0C5H](https://stacks.math.columbia.edu/tag/0C5H), and [Lemma 54.17.1, tag 0C5R](https://stacks.math.columbia.edu/tag/0C5R).

The morphism (7) is consequently a sequence of point blowups. The logarithmic volume forms on $V$ and $P_0$ identify on the shared cell. Every exceptional divisor has ordinary discrepancy zero for the pair consisting of $P_0$ and its two sections. The [valuation calculation](link-divisor-budget.md#log-discrepancy-and-invariant-valuation) then forces every center to be the intersection of the strict infinity section with the most recently created exceptional curve. A blowup away from the strict boundary would create positive discrepancy, which could not disappear in the final regular model.

Thus, over $\eta_C$, (7) is precisely a chain of $m_C$ successive blowups along that boundary. Each blowup decreases the normal of the infinity section by $C$, so its length is the coefficient $m_C$ in (2). This proves the generic model needed below without requiring a factorization over closed points of the abelian base.

## The weighted coefficient

Multiply $P$ by an integer first, so that it is an ample line bundle. There is a line bundle $\overline P$ on $P_0$ whose degree on the ruling fiber is $\ell$ and whose zero-section restriction is $H_0$. Its infinity-section restriction is

$$
\overline P|_{A_\infty}=H_0-\ell N_0.
\tag{8}
$$

For the $m=m_C$ generic blowups, use total-transform exceptional classes $E_1,\ldots,E_m$. Write

$$
P|_{V_R}=\phi_C^*(\overline P|_{(P_0)_R})-
\sum_{j=1}^{m}a_jE_j.
\tag{9}
$$

The coefficients $a_j$ are integers. The degrees on the successive components of the special fiber, starting at the original fiber and ending next to the infinity section, are

$$
\ell-a_1,\quad a_1-a_2,\quad\ldots,\quad
a_{m-1}-a_m,\quad a_m.
\tag{10}
$$

All are positive because $P$ is ample. Hence

$$
\ell>a_1>a_2>\cdots>a_m>0.
\tag{11}
$$

Every total-transform exceptional class in (9) restricts to $C$ on the strict infinity boundary. Its correction to (8) is therefore

$$
w_C=\sum_{j=1}^{m_C}a_j,
\qquad 0<w_C<\ell m_C\quad(m_C>0).
\tag{12}
$$

The two boundary restrictions satisfy (8) away from the defect support. Their difference is consequently represented by a divisor supported there, and its coefficient at $C$ is determined by the generic computation (12). Codimension-two phenomena on the base do not change a line-bundle divisor class on the smooth surface $A$. Setting $W=\sum_Cw_CC$ proves (3), and dividing by the initial integer proves the rational version.

## Transport along a path

Consider a projective semistable abelian path with endpoint normals $N_-,N_+$, and internal links ordered from left to right. Transport all normal and divisor classes through the orbit identifications to one surface $A$. Write $F_j$ for the defect of the $j$th internal link, and $\ell_j>0$ for its actual polarization degree. Put

$$
F=\sum_jF_j,\qquad L=\sum_j\ell_j.
\tag{13}
$$

Let $H_-$ and $H_+$ denote the restrictions of the global polarization at the two endpoints. For a path without internal links, use $L=0$, $F=0$. Normal matching gives $N_-+N_+=F$. The incoming normal of the $j$th link is

$$
-N_-+\sum_{k<j}F_k.
\tag{14}
$$

Applying (3) successively gives the exact transport formula

$$
\boxed{H_+=H_-+L N_- -Z,\qquad 0\le Z\le LF,}
\tag{15}
$$

where an explicit representative is

$$
Z=\sum_k\left(\left(\sum_{j>k}\ell_j\right)F_k+W_k\right).
\tag{16}
$$

The bounds in (15) follow from $0\le W_k\le\ell_kF_k$. In particular $Z$ and $LF-Z$ are nef. Formula (15) retains the variation of the actual polarization from one interface to the next.

## Endpoint cancellation

Apply the [polarized Mori reduction](rational-abelian-cap-polarized-mmp.md) at the two rational endpoints. Let $N_i^0$ be their terminal normal classes, let $D_i=\sum B_{ij}$ be their unweighted boundary-center sums, and let $E_i=\sum a_{ij}B_{ij}$ be their polarization corrections. Write

$$
N_i=N_i^0-D_i,\qquad
H_i=t_iN_i^0+B_i-E_i,\qquad
0\le E_i\le t_iD_i,
\tag{17}
$$

where $B_i$ is the nef terminal base restriction. In the del Pezzo case $B_i=u_iC_i$ with $u_i>0$ and $C_i$ an Albanese fiber class. In the conic case $B_i$ is pulled back from a nef divisor on the ruled base.

Set

$$
S=N_-^0+N_+^0=D_-+D_++F,
\qquad T=t_-+t_++L>0.
\tag{18}
$$

Substitution of (17) into (15) yields two nef classes:

$$
\begin{aligned}
T N_-^0+B_- -B_+
&=(t_++L)D_-+E_-+(t_+D_+-E_+)+t_+F+Z,\\
T N_+^0+B_+ -B_-
&=(t_-+L)D_++E_++(t_-D_--E_-)+(t_-+L)F-Z.
\end{aligned}
\tag{19}
$$

Every summand on the right is nef: the last term in the second line is $t_-F+(LF-Z)$. Thus (19) is the exact replacement for a common transported polarization. It is available for arbitrary smooth internal links and for either terminal Mori type.

The [del Pezzo path bound](abelian-del-pezzo-chain-bound.md) applies this cancellation to bound the total defect and the smoothing Hodge numbers. General conic terminal output still requires an additional argument controlling its anti-invariant normal term.
