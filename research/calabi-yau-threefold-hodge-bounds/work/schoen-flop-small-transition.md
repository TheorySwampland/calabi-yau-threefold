# Small transition after a Schoen flop

Research date: 2026-10-14. The block classification and transition construction below are new deductions from Namikawa's description of the minimal models. They have not undergone independent mathematical review. The statements concern projective minimal models of a fixed general smooth Schoen threefold, followed by one small transition; they do not classify further transitions from the resulting smoothing classes.

## Result

Let $X=S_1\times_{\mathbf P^1}S_2$ be a general smooth Schoen threefold, with non-isogenous generic elliptic fibers, only irreducible nodal singular fibers, and disjoint discriminant sets. Let $X'$ be any smooth projective minimal model birational to $X$. If $X'\to Z$ is a nontrivial projective small contraction, then $Z$ has only ordinary double points. There are positive integers

\[
(a_1,b_1),\ldots,(a_k,b_k),\qquad
\sum_{\ell=1}^k a_\ell\leq9,\quad
\sum_{\ell=1}^k b_\ell\leq9,
\tag{1}
\]

such that the number of nodes and the rank of their exceptional curve classes are

\[
N=\sum_{\ell=1}^k a_\ell b_\ell,
\qquad
r=\sum_{\ell=1}^k(a_\ell+b_\ell-1).
\tag{2}
\]

The target admits a smoothing precisely when every $a_\ell,b_\ell\geq2$. All such block data occur. Consequently the complete list of Hodge pairs obtained by one small transition after arbitrary flops of this fixed $X$ is

\[
\boxed{(h^{1,1},h^{2,1})=(19-r,\ 19+N-r),}
\tag{3}
\]

with (1) and all block dimensions at least two. There are **131 distinct pairs**, including the original 36 single-grid pairs and 95 additional pairs. Their Hodge sum still satisfies the sharp bound

\[
\boxed{h^{1,1}+h^{2,1}\leq85.}
\tag{4}
\]

Every primitive small contraction on every such minimal model contracts one $(-1,-1)$-curve and is nonsmoothable. The new smoothable contractions can have several rectangular blocks instead of the single rectangle available on the original model.

## Source input

[Namikawa, *On the birational structure of certain Calabi–Yau threefolds*, Proposition 1.1, Proposition 1.2, and the conclusion on p. 158](https://doi.org/10.1215/kjm/1250519897), describes the following mechanism. The negative curves of a movable big divisor on $X$ are section products in a finite grid of disjoint sections on the two factors. The selected entries form a Ferrers diagram after ordering the rows and columns. Simultaneously flopping the negative curves makes the divisor nef and big. Every smooth projective minimal model is obtained in this way. An [author-uploaded full text](https://www.researchgate.net/publication/241680082_On_the_birational_structure_of_certain_Calabi-Yau_threefolds) is also accessible.

The two section sets have size at most nine. The original curves are pairwise disjoint and have normal bundle $\mathcal O(-1)^{\oplus2}$. As established in [schoen-small-transition.md](schoen-small-transition.md),

\[
N^1(X)_{\mathbf R}=p_1^*N^1(S_1)_{\mathbf R}+p_2^*N^1(S_2)_{\mathbf R},
\qquad
D\cdot(e_i\times_{\mathbf P^1}e'_j)=\alpha_i+\beta_j
\tag{5}
\]

for appropriate row and column values of any divisor $D$.

For context, [Gachet–Lin–Stenger–Wang, *The effective cone conjecture for Calabi–Yau pairs*, arXiv v2, Theorems 1.4 and 1.6, Corollary 1.7](https://arxiv.org/html/2406.07307v2), proves the movable cone conjecture and finiteness of minimal models here; every model not isomorphic to the original has rational polyhedral nef cone. The earlier Grassi–Morrison theorem concerns the original nef cone. These finiteness results alone do not give (1)–(4); the additional argument uses Namikawa's explicit negative locus.

## Opposite perturbation

We first identify the entire exceptional locus of an arbitrary small contraction on a minimal model. This is the step needed to avoid mistaking a description of the flop centers for a description of all subsequent contractions.

Let $g:X'\to Z$ be small, and let $D$ be the divisor class on the original $X$ corresponding to $g^*A_Z$, where $A_Z$ is ample. Then $D$ is big and belongs to the interior of the movable cone.

For completeness, the interior assertion follows directly from smallness. For any fixed line bundle $B$ on $X'$, the pushforward $g_*B$ is rank-one reflexive, and $g_*B\otimes A_Z^m$ is globally generated for sufficiently large $m$. Its pullback generates $B\otimes g^*A_Z^m$ outside the exceptional curves. Applying this to positive and negative members of a basis of divisor classes gives movable classes on both sides of $D$ in every direction. Their convex hull contains a neighborhood of $D$.

Fix an ample divisor $H$ on the original $X$. Choose a positive rational $\epsilon_0$ with $D-\epsilon_0H$ still movable and big. Its negative curve set $T_0$ is finite by Namikawa. Define, on the original model,

\[
M=\{C:D\cdot C<0\},\qquad
Q=\{C:D\cdot C=0\},
\tag{6}
\]

where the sets range over irreducible curves. Every member of $M\cup Q$ belongs to $T_0$, because $H$ is ample. Thus **all** these curves belong to one disjoint section grid; in particular $Q$ is finite and disjoint from $M$.

After shrinking $\epsilon>0$, the negative curve sets are exactly

\[
\operatorname{Neg}(D+\epsilon H)=M,
\qquad
\operatorname{Neg}(D-\epsilon H)=M\cup Q.
\tag{7}
\]

Indeed, curves outside $T_0$ remain positive for $D-\epsilon H$ whenever $\epsilon<\epsilon_0$, while the finitely many positive ratios $(D\cdot C)/(H\cdot C)$ within $T_0$ can all be avoided by shrinking $\epsilon$.

These negative sets remain constant on full open neighborhoods of the two classes. For the minus sign, choose $H'$ near $H$ such that $2H-H'$ is ample and $2\epsilon<\epsilon_0$. Then every curve outside $T_0$ stays positive for $D-\epsilon H'$, and the finitely many signs inside $T_0$ persist. The plus sign follows in the same way, using ampleness of $H'$ and finiteness of $M$.

Let $X_M$ and $X_{M\cup Q}$ denote the simultaneous flops of the indicated sets. Namikawa's nefness theorem applies throughout these open neighborhoods. Hence the transforms of $D+\epsilon H$ and $D-\epsilon H$ are interior points of the corresponding nef cones, and are therefore ample. The transform of $D$ is nef and big on both models, and its section ring defines the same $Z$.

The map

\[
X_M\dashrightarrow X_{M\cup Q}
\tag{8}
\]

is the simultaneous flop of the disjoint curves $Q$, since both constructions first flop $M$, which is disjoint from $Q$. It is a map over $Z$. Moreover $H$ is relatively ample on $X_M/Z$, whereas its negative is relatively ample on $X_{M\cup Q}/Z$. Thus (8) is the relative flop of the whole contraction $X_M\to Z$. Its exceptional locus is exactly $Q$; no further $D$-null curve survives this comparison of opposite relatively ample models.

Consequently $Z$ is nodal, with one node for each member of $Q$. Any other smooth small resolution $X'\to Z$ only changes the choices of rulings at these nodes, so it has the same node count and exceptional rank. This also shows that one may calculate the relations on $X_M$, where all curves of $Q$ are unchanged from the original $X$.

## Block relation

Write the containing grid using row values $\alpha_i$ and column values $\beta_j$ from (5). An entry belongs to $Q$ precisely when $\alpha_i=-\beta_j$. Group the rows with the same value $t$ and the columns with value $-t$, discarding empty groups. The zero entries form a disjoint union of complete rectangles

\[
Q=\coprod_{\ell=1}^k(I_\ell\times J_\ell),
\qquad |I_\ell|=a_\ell,\quad |J_\ell|=b_\ell.
\tag{9}
\]

Distinct blocks use distinct row sets and distinct column sets. Since the chosen sections in each factor have intersection matrix minus the identity, a relation among the exceptional curves is equivalent to zero row sums and zero column sums. These conditions separate by blocks. The relation space has dimension

\[
\sum_\ell(a_\ell-1)(b_\ell-1),
\tag{10}
\]

which gives (2). Flopping the disjoint set $M$ does not alter these relations: divisor classes are identified, and all curves in $Q$ are unchanged in neighborhoods of their supports.

The nodal smoothing criterion recalled in [schoen-small-transition.md](schoen-small-transition.md) requires a relation whose coefficient at every node is nonzero. This is possible exactly when every block has at least two rows and two columns. In each such block, use coefficients $u_iv_j$ with all $u_i,v_j$ nonzero and with both sums zero, then combine the block relations. Since the target has rational singularities and $H^2(\mathcal O_Z)=0$, an ample line bundle extends across the smoothing, giving a projective smoothing.

## Realization

Conversely, take any block data satisfying (1). Choose $a=\sum a_\ell$ disjoint sections of $S_1$ and $b=\sum b_\ell$ disjoint sections of $S_2$. The original grid construction gives a projective small contraction

\[
f:X\longrightarrow W
\tag{11}
\]

with $ab$ nodes and no other exceptional curve.

Choose distinct rational numbers $t_1,\ldots,t_k$. Prescribe row value $t_\ell$ on $I_\ell$ and column value $-t_\ell$ on $J_\ell$. These values are realized by a rational divisor class $B$ on $X$: independent disjoint section classes on the two surfaces permit arbitrary prescribed intersections, and then (5) applies. Clear denominators.

Over $W$, flop precisely those exceptional curves on which $B$ is negative. This is a projective relative flop: one can run the relative $B$-MMP, or add a sufficiently large multiple of $f^*A_W$ and apply Namikawa's construction. The exceptional curves of $f$ are disjoint, so after these flops the transform of $B$ is nonnegative on every remaining fiber curve, and is zero exactly on (9).

The relative base-point-free theorem makes this relatively nef class semiample over $W$; relative bigness holds because the morphism to $W$ is birational. Adding a sufficiently large ample pullback yields a global contraction which contracts exactly the zero blocks. This produces the nodal target with data (2). The preceding relation calculation supplies its smoothing whenever every block dimension is at least two.

## Explicit new successor

Take a $4\times4$ grid and choose

\[
(\alpha_1,\alpha_2,\alpha_3,\alpha_4)=(0,0,1,1),\qquad
(\beta_1,\beta_2,\beta_3,\beta_4)=(0,0,-1,-1).
\tag{12}
\]

Flop the four curves in the upper-right $2\times2$ block. The resulting small contraction kills the two diagonal $2\times2$ blocks. It has eight nodes and exceptional rank six. The relations

\[
[C_{11}]-[C_{12}]-[C_{21}]+[C_{22}]=0,
\qquad
[C_{33}]-[C_{34}]-[C_{43}]+[C_{44}]=0
\tag{13}
\]

give a smoothing, and its Hodge pair is

\[
\boxed{(13,21).}
\tag{14}
\]

This pair is absent from the original single-grid list: that list would require $a+b=7$ and $ab=8$. Thus allowing flops strictly enlarges the small successor set. In combination with the whole-deformation-class result in [schoen-deformation-successor.md](schoen-deformation-successor.md), this construction also shows that the flopped source in (12) cannot belong to the original Schoen smooth projective deformation class.

## Numerical bound

For $k$ smoothable blocks, (1) forces $1\leq k\leq4$. The Hodge sum is

\[
38+\sum_\ell\bigl(a_\ell b_\ell-2a_\ell-2b_\ell+2\bigr).
\tag{15}
\]

Increasing any block dimension does not decrease this expression. With total row and column counts nine each, set $a_\ell=2+x_\ell$, $b_\ell=2+y_\ell$, so $\sum x_\ell=\sum y_\ell=9-2k$. Then $\sum x_\ell y_\ell\leq(9-2k)^2$, giving the sharp bound at each block count

| Block count $k$ | Maximum Hodge sum | Number of distinct pairs with exactly $k$ blocks |
| --- | --- | --- |
| 1 | 85 | 36 |
| 2 | 59 | 75 |
| 3 | 41 | 26 |
| 4 | 31 | 4 |

The four pair sets overlap, and their union has 131 elements. Enumeration was performed by iterating multisets of $k$ ordered block dimensions from $\{2,\ldots,9\}^2$, retaining those whose row and column sums are both at most nine, and applying (2)–(3). Exchanging all rows with all columns causes no change to the pair; taking a set removes this duplication. The single $9\times9$ block attains (4), as in the original bicubic transition.

## Scope

For a fixed general Schoen $X$, Namikawa's finite isomorphism-class result and the established nef cone conjecture on each model imply finitely many small successor deformation classes after arbitrary flops. The number 131 counts Hodge pairs, not deformation classes. Extending this exact block classification through arbitrary deformations of every flopped class requires a separate transport argument; it is not included here.

The bound 85 is for one small transition after flops. It does not replace the forward-closure bound 130 in [schoen-forward-small-closure.md](schoen-forward-small-closure.md), and it does not give a bound for arbitrary repeated alternations of deformation, flop, and transition.

For bibliographic precision, Namikawa prints 56,120,347,647,983,773,489 as the minimal-model count. [Gachet's research page and linked counting program](https://cecilegachet.github.io/research.html) report 56,120,347,647,983,744,449. No exact minimal-model count is used here; the discrepancy is left unresolved.
