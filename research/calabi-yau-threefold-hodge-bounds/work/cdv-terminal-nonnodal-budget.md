# Terminal Hodge budget for nonnodal small transition

Status: complete scoped derivation, pending independent review. Batch 25, 2026-10-14. The inputs are the completed local bound $\mu_p\ge n_p^2$ in [cdv-root-milnor-bound.md](cdv-root-milnor-bound.md) and the actual-transition homology formula in [cdv-small-transition-loss.md](cdv-small-transition-loss.md). No local deformation is assumed to globalize, and no smoothing is inferred from a partial relation.

## Result

Consider an actual nontrivial projective small transition

\[
X\longrightarrow Y\rightsquigarrow X'
\]

between smooth projective strict Calabi–Yau threefolds. Put

\[
r=\rho(X)-\rho(X'),\qquad
g=h^{2,1}(X')-h^{2,1}(X).
\]

For each isolated cDV point $p$ of $Y$, let $n_p$ be the number of irreducible exceptional curves over $p$ and let $\mu_p$ be its Milnor number. Let $P_1$ be the subset of points that are not ordinary double points. Define

\[
s_1=|P_1|,\qquad n_1=\sum_{p\in P_1}n_p,\qquad
\mu_1=\sum_{p\in P_1}\mu_p.
\]

Then

\[
\boxed{s_1\le g,\qquad n_1\le2g,\qquad\mu_1\le4g.}
\tag{1}
\]

Let $r_0$ be the dimension of the subspace of $H_2(X,\mathbf Q)$ spanned by the exceptional curves over the nodes. Then

\[
\boxed{r-r_0\le2g.}
\tag{2}
\]

These bounds telescope over any finite forward chain of actual projective small transitions, even with arbitrary smooth projective deformations and smooth Calabi–Yau flops between them. If its initial and terminal threefolds are $X_0$ and $X_m$, put

\[
G=h^{2,1}(X_m)-h^{2,1}(X_0)=\sum_jg_j.
\]

Then

\[
\boxed{
\sum_js_{1,j}\le G,\quad
\sum_jn_{1,j}\le2G,\quad
\sum_j\mu_{1,j}\le4G,\quad
\sum_j(r_j-r_{0,j})\le2G.
}
\tag{3}
\]

Thus bounded terminal $h^{2,1}$ bounds the total nonnodal local complexity and the rank contributed beyond the node spans, independently of the starting Picard rank. Any unbounded starting rank among chains ending in a family with bounded Hodge numbers must come from unbounded cumulative node-curve span.

For a chain whose targets have no nodes at all, the weighted Hodge number

\[
B(X)=h^{1,1}(X)+2h^{2,1}(X)
\]

is nondecreasing at every step. Consequently

\[
\boxed{
\rho(X_0)+2h^{2,1}(X_0)
\le\rho(X_m)+2h^{2,1}(X_m).
}
\tag{4}
\]

In particular, if terminal Hodge numbers obey $\rho(X_m)\le R$ and $h^{2,1}(X_m)\le H$, every such ancestor has $\rho(X_0)\le R+2H$ and $h^{1,1}(X_0)+h^{2,1}(X_0)\le R+2H$.

## Local cost

Set

\[
\delta_p=\frac{\mu_p-n_p}{2}.
\]

The local topology and monodromy argument in [cdv-small-transition-loss.md](cdv-small-transition-loss.md) gives $\delta_p\in\mathbf Z_{\ge0}$, with $\delta_p=0$ exactly at a node. The universal root estimate in [cdv-root-milnor-bound.md](cdv-root-milnor-bound.md) gives $\mu_p\ge n_p^2$.

For every nonnode,

\[
\mu_p\ge2n_p,\qquad
\delta_p\ge\frac{n_p}{2},\qquad\delta_p\ge1.
\tag{5}
\]

Indeed, if $n_p\ge2$, the quadratic estimate implies the first inequality. If $n_p=1$, nonnodality and parity give $\mu_p\ge3$. The other assertions follow immediately.

Define the local excess

\[
\kappa_p=\mu_p-2n_p\ge0\quad(p\in P_1),
\qquad\kappa=\sum_{p\in P_1}\kappa_p.
\tag{6}
\]

Equality $\kappa_p=0$ holds precisely for the suspension of an ordinary plane triple point, with $(n_p,\mu_p)=(2,4)$. To see this, $n_p\ge3$ would give $\mu_p>2n_p$, while $n_p=1$ was treated above. The remaining equality case is $(2,4)$, classified in the cited root-bound note. In particular, every other nonnode consumes a strictly positive excess in (6).

The stronger individual quadratic cost remains available:

\[
\delta_p\ge\frac{n_p(n_p-1)}2.
\tag{7}
\]

Thus any individual nonnodal exceptional fiber occurring anywhere in a chain with total increase $G$ obeys

\[
n_p\le\left\lfloor\frac{1+\sqrt{1+8G}}2\right\rfloor.
\tag{8}
\]

The case $n_p=1$ additionally has the strictly positive cost in (5).

## Exact mixed accounting

Let $N_0$ be the number of nodes. Since each node contributes one exceptional component and has Milnor number one,

\[
n=N_0+n_1,\qquad \mu=N_0+\mu_1.
\]

The relative rank $r$ is the rank of all exceptional curve classes. The homology formula in [Rossi, *Homological type of geometric transitions*, Theorem 4.3](https://arxiv.org/pdf/1001.0457#page=14) gives

\[
g=\frac{n+\mu}{2}-r
=(n-r)+\sum_{p\in P_1}\delta_p.
\tag{9}
\]

This formula concerns the actual smoothing in the hypothesis. A local nodal perturbation of $Y$ is not being substituted for that smoothing.

Let $V_0$ be the span of the node curves, and let $V$ be the span of all exceptional curves. Define

\[
r_0=\dim V_0,\qquad r_1=\dim(V/V_0)=r-r_0,
\]

\[
a=N_0-r_0\ge0,\qquad b=n_1-r_1\ge0.
\tag{10}
\]

Here $a$ is the dimension of the node-only relation space, while $b$ is the dimension of the kernel of the map from the vector space on nonnodal components to $V/V_0$. In particular,

\[
n-r=a+b.
\]

Substitution into (9) gives the exact identities

\[
\boxed{
g=a+b+\frac{n_1+\kappa}{2},
\qquad
r_1=2g-2a-3b-\kappa.
}
\tag{11}
\]

All four quantities $a,b,n_1,\kappa$ are nonnegative. Thus

\[
a\le g,\qquad
n_1\le2(g-a-b),\qquad
\mu_1=4g-4a-4b-\kappa\le4g,
\tag{12}
\]

and $r_1\le2g$, as asserted. Also $s_1\le\sum_{P_1}\delta_p\le g$ by (5) and (9). This proves (1) and (2).

The exact change of the weighted Hodge number is

\[
\boxed{
B(X)-B(X')=r-2g
=r_0-2a-3b-\kappa
\le r_0.
}
\tag{13}
\]

Thus node-only relations, further relations involving nonnodal components, and nontriple nonnodes each decrease the right-hand side by an explicit nonnegative amount. No full-support relation among the node curves alone is asserted in this mixed setting.

## Cumulative consequence

Smooth projective deformation and smooth Calabi–Yau flop preserve both Hodge numbers. Hence the Picard decreases and deformation-dimension increases telescope:

\[
\rho(X_0)-\rho(X_m)=\sum_jr_j,
\qquad
G=\sum_jg_j.
\tag{14}
\]

Summing (1) and (2) proves (3). Summing (13) gives the stronger exact formula

\[
\boxed{
B(X_0)-B(X_m)
=\sum_jr_{0,j}
-2\sum_ja_j-3\sum_jb_j-\sum_j\kappa_j.
}
\tag{15}
\]

In particular,

\[
\rho(X_0)
\le\rho(X_m)+\sum_jr_{0,j}+2G.
\tag{16}
\]

These sums count the respective configurations at each stage. They do not require transporting the individual exceptional subspaces through a smoothing, nor identifying exceptional classes from different stages in a common vector space.

If $\rho(X_m)\le R$ and $h^{2,1}(X_m)\le H$, then $G\le H$ because $h^{2,1}(X_0)\ge0$. Therefore

\[
\sum_js_{1,j}\le H,\qquad
\sum_jn_{1,j}\le2H,\qquad
\sum_j\mu_{1,j}\le4H,
\]

\[
\rho(X_0)\le R+2H+\sum_jr_{0,j}.
\tag{17}
\]

Consequently, under bounded terminal Hodge numbers, unbounded starting Picard rank is equivalent to unbounded $\sum_jr_{0,j}$: one implication is (17), and the reverse follows from $\sum_jr_{0,j}\le\sum_jr_j=\rho(X_0)-\rho(X_m)$. Meanwhile the entire nonnodal Milnor sum stays bounded. This isolates a global node-span problem rather than a possible proliferation of higher cDV fibers.

The earlier positivity theorem $g_j\ge1$ also gives $m\le G\le H$. Thus such a chain has bounded length; large starting rank would have to pass through a large node span at some individual stage.

## Chain without node

When every target contains no node, $r_{0,j}=a_j=0$. Equation (13) reads

\[
B(X_j)-B(X_{j+1})=-3b_j-\kappa_j\le0,
\tag{18}
\]

which proves (4). Equality holds for an individual transition exactly when its exceptional components are all globally independent and every singularity is an ordinary-triple suspension. This is an equality characterization conditional on existence; it constructs no compact transition of that type.

Writing $S=h^{1,1}+h^{2,1}$, one also has $S(X_j)-S(X_{j+1})=r_j-g_j\le g_j$. Hence

\[
\boxed{
\sum_j\max\{S(X_j)-S(X_{j+1}),0\}\le G\le H
}
\tag{19}
\]

for a chain without nodes ending with $h^{2,1}\le H$. This bounds cumulative positive Hodge-sum loss by terminal deformation dimension, rather than by the initially unknown Picard number.

The coefficient two in (4) is the optimal one detectable from the available local inequality: the ordinary-triple data have $(n,\mu)=(2,4)$ and local cost $\delta=1$. Global optimality would additionally require an actual transition with independent ordinary-triple components. That existence issue is separate.

## Scope

The conclusions allow arbitrary mixtures of cDV singularities, arbitrary projective exceptional relation spaces, and arbitrary intervening smooth deformations and flops. Every contraction must have a smooth projective small resolution and an actual smoothing to a smooth projective strict Calabi–Yau threefold. Divisorial transitions, inverse transitions in the middle of a chain, and deformations through other singular spaces are outside the stated class.

The mixed estimate does not bound the node span $r_0$. A collection of nodes can have large rank and few independent relations, even while its smoothing has small $h^{2,1}$ increase. Nor does (17) bound an arbitrary Calabi–Yau threefold without a chain to a terminal class having bounded Hodge numbers. The resulting precise residual problem is to bound cumulative node span, or to construct actual chains with unbounded such span and bounded terminal Hodge numbers.

## Primary input

* [Rossi, *Homological type of geometric transitions*, Proposition 2.7 and Theorem 4.3](https://arxiv.org/pdf/1001.0457): the exceptional topology and global small-transition homology formula.
* [Nabijou–Wemyss, *GV and GW invariants via the enhanced movable cone*, Lemma 2.9 and Corollary 2.10](https://arxiv.org/pdf/2109.13289#page=13): the local geometric deformation input used to prove the quadratic Milnor bound in the linked completed note.
* [Rollenske–Thomas, *Smoothing nodal Calabi–Yau n-folds*, Theorem 1.3](https://arxiv.org/pdf/0810.0141#page=2): the full-support criterion used in the linked positivity theorem when every singular point is a node. It is not applied here to the node subset of a mixed target.
