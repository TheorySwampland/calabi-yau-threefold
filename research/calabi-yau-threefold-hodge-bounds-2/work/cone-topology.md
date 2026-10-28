# Nodal circuit coalescence and the cone reduction

Date: 2026-10-28. Status: the coalescence statements below are new corollaries of the inherited quadratic Milnor estimate, with complete derivations and pending independent review. The underlying transition budget is inherited research, not a new result of this unit. The unrestricted Hodge bound remains unresolved.

The general consequence is a restriction on a possible route around the ordinary-node rank problem: a nodal circuit of rank at least three cannot develop any nonnodal isolated cDV cluster through a simultaneous family of smooth small resolutions with controlled local neighbourhoods. More generally, merging $N$ nodes of global rank $R$ into $s$ isolated cDV clusters in such a family requires

$$
\boxed{s\ge\left\lceil\frac{R^2}{2N-R}\right\rceil.}
$$

The statement concerns coalescence in a specified family. It does not obstruct changing the contraction, introducing new singularities, using a divisorial transition, or passing through a singular resolved fibre.

## Inherited input

The following notes belong to the old unit at the authorized input commit `8fd695b`. Their stated evidence status is “complete derivation, pending independent review,” which is retained here.

* [Quadratic Milnor bound](../../calabi-yau-threefold-hodge-bounds/work/cdv-root-milnor-bound.md): an isolated cDV germ with a smooth small resolution and $n$ exceptional components has Milnor number $\mu\ge n^2$. A controlled generic local nodal deformation of the contraction has exactly $N=(n+\mu)/2$ nodes. The proof uses restricted ADE roots and [Nabijou–Wemyss, Lemma 2.9 and Corollary 2.10](https://arxiv.org/pdf/2109.13289).
* [Small-transition loss](../../calabi-yau-threefold-hodge-bounds/work/cdv-small-transition-loss.md): at every such point, $\delta=(\mu-n)/2$ is a nonnegative integer and vanishes exactly at an ordinary node. The weaker trace estimate $\mu\ge2n-1$ is already proved there. For an actual nontrivial projective small transition, the increase of $h^{2,1}$ is at least one.
* [Terminal nonnodal budget](../../calabi-yau-threefold-hodge-bounds/work/cdv-terminal-nonnodal-budget.md): if $r$ is the Picard loss, $g$ the gain in $h^{2,1}$, and $r_0$ the rank of the node-curve span, then $r-r_0\le2g$. The number of nonnodes, their total exceptional component count, and their total Milnor number are at most $g$, $2g$, and $4g$, respectively.
* [Mixed node-period obstruction](../../calabi-yau-threefold-hodge-bounds/work/mixed-cdv-node-period-obstruction.md): Namikawa's criterion imposes a full-support relation on node classes modulo the nonnodal span. In particular, a gain-one transition is either one purely nodal circuit or one of the two specified nonnodal germs.

The exploratory trace calculation in this unit rediscovered a weaker coefficient-three budget. It has been superseded by the inherited coefficient-two statement rather than counted as new progress. The latter coefficient is globally sharp in the inherited [ordinary-triple transition](../../calabi-yau-threefold-hodge-bounds/work/toric-prism-ordinary-triple-transition.md).

## Coalescence setup

Let $\mathcal X\to\Delta$ be a smooth proper family of smooth projective strict Calabi–Yau threefolds, and suppose it carries a family of projective small crepant contractions

$$
f_t:X_t\longrightarrow Z_t.
$$

For $t\ne0$ sufficiently small, suppose $Z_t$ has exactly $N\ge1$ ordinary double points. Let $C_1(t),\ldots,C_N(t)$ be their exceptional curves and let

$$
R=\dim_{\mathbb Q}\operatorname{span}\{[C_1(t)],\ldots,[C_N(t)]\}
\subset H_2(X_t,\mathbb Q).
$$

Allow a finite base change to label the nearby nodes. Suppose $Z_0$ has precisely $s$ isolated cDV singularities $p_1,\ldots,p_s$ and $f_0$ is a smooth small resolution. Write $n_i$ for the number of irreducible components of $f_0^{-1}(p_i)$ and $\mu_i$ for the Milnor number of $(Z_0,p_i)$.

Impose the following local control explicitly. Choose disjoint Milnor neighbourhoods of the $p_i$, each containing $N_i$ of the nearby nodes, with $\sum_iN_i=N$. Their inverse images in the resolved family must form smooth compact families with boundary, topologically trivial over $\Delta$; all local exceptional curves stay inside these neighbourhoods. The corresponding target neighbourhoods must be deformations of the central hypersurface germs, with no additional singularity entering or leaving. An unrestricted collision of points without these properties is outside the statement.

All groups below have rational coefficients. Smooth properness identifies the global $H_2(X_t)$ by parallel transport. The local resolved neighbourhood $U_i(t)$ has

$$
b_2(U_i(t))=b_2(U_i(0))=n_i,
\qquad e(U_i(t))=e(U_i(0))=n_i+1,
$$

because the central exceptional fibre has the homology of a wedge of $n_i$ two-spheres.

## Rank and node count

**Proposition.** In the coalescence setup,

$$
\boxed{N_i=\frac{n_i+\mu_i}{2}\ge\frac{n_i(n_i+1)}2,\qquad
R\le\sum_i n_i.}
$$

Consequently

$$
\boxed{2N\ge\frac{R^2}{s}+R,\qquad
s\ge\left\lceil\frac{R^2}{2N-R}\right\rceil.}
$$

**Proof.** Smooth the $N_i$ nodes in the $i$th target neighbourhood locally. Replacing each small resolved node by its Milnor fibre decreases the Euler characteristic by two. The resulting local smooth fibre is a Milnor fibre of the original central isolated hypersurface germ, with Euler characteristic $1-\mu_i$. Thus

$$
(n_i+1)-(1-\mu_i)=2N_i.
$$

This is a local Euler calculation; it does not require the additional local smoothing to globalize on the compact threefold. The inherited quadratic Milnor estimate gives the lower bound for $N_i$.

The classes of the $N_i$ nearby node curves factor through $H_2(U_i(t))$, which has dimension $n_i$. The rank of their total global span is therefore at most $\sum_i n_i$.

Put $T=\sum_i n_i$. Summing the local inequality and applying Cauchy–Schwarz gives

$$
2N\ge\sum_i n_i^2+T\ge\frac{T^2}{s}+T\ge\frac{R^2}{s}+R.
$$

Here the last inequality uses $T\ge R\ge0$. Also $N\ge R$ since $R$ is the rank of $N$ classes, so $2N-R>0$. Rearranging and using integrality proves the stated bound.

For a nullity-one configuration, $N=R+1$. If $R\ge3$, then

$$
\boxed{s\ge R-1.}
$$

Thus even without using the support of its relation, a high-rank configuration with only one relation cannot collapse into boundedly many cDV clusters within this setup.

## Circuit rigidity

Call the nearby exceptional configuration a **circuit** if its relation space is one-dimensional and its generator has every coordinate nonzero. Equivalently, the entire set is dependent and every proper subset is independent. In this case $N=R+1$.

**Corollary.** If the nearby node curves form a circuit of rank $R\ge3$, every central singularity $p_i$ in the coalescence setup is again an ordinary double point, and every cluster contains exactly one nearby node. In particular, the number of singular points stays $s=N$.

**Proof.** Suppose a central point $p_i$ is not a node. The inherited local identity has $\delta_i=(\mu_i-n_i)/2\ge1$, so

$$
N_i=n_i+\delta_i>n_i.
$$

The map from the vector space on its $N_i$ nearby node curves to $H_2(U_i(t))$ therefore has a nonzero kernel. Composing with $H_2(U_i(t))\to H_2(X_t)$ gives a nonzero global relation supported entirely on those $N_i$ coordinates. Since the full configuration is a circuit, this support cannot be a proper subset: the cluster must contain all $N$ nodes.

Thus $s=1$ and the proposition gives

$$
R(R+1)\le2N=2(R+1),
$$

so $R\le2$, contrary to the hypothesis. Hence every central point is a node. Such a point has $n_i=\mu_i=1$, and the local Euler identity gives $N_i=1$.

The rank-two exception is compatible with the inherited ordinary-triple construction, where three nodes coalesce into a point with $(n,\mu)=(2,4)$. No further example is constructed here.

The source note [ordinary-triple global obstruction](../../calabi-yau-threefold-hodge-bounds/work/ordinary-triple-global-obstruction.md) treats particular compact constructions; its hypotheses differ from the general circuit argument above. The separate [wall-collision obstruction](../../calabi-yau-threefold-hodge-bounds/work/rigidity-obstructs-wall-collision.md) concerns rigid threefolds and marked nef-wall accumulation. Neither is being used to assume the controlled simultaneous family exists.

## What is already bounded through transitions

The exact small-transition homology formula is

$$
g=h^{2,1}(X')-h^{2,1}(X)
=(n-r)+\sum_p\frac{\mu_p-n_p}{2}.
$$

Its primary source is [Rossi, Theorem 4.3](https://arxiv.org/pdf/1001.0457v3), and the inherited notes above supply the local estimates. They give two distinct levels of control.

First, for targets without ordinary nodes, $r\le2g$. Hence $h^{1,1}+2h^{2,1}$ is nondecreasing along any forward chain of such actual small transitions, with arbitrary intervening smooth deformations and flops. If the endpoint Hodge sum is at most $B$, the source Hodge sum is at most $2B$. Relative-rank-one small transitions can also be included, since their $g\ge1$ gives $r\le g$.

Second, the inherited [backward small-transition theorem](../../calabi-yau-threefold-hodge-bounds/work/backward-small-transition-bound.md), with its linked [deformation-saturated extension](../../calabi-yau-threefold-hodge-bounds/work/deformation-saturated-backward-bound.md), already handles ordinary nodes when the endpoints lie in a bounded algebraic family. It uses bounded polarized representatives and degeneration boundedness, not only endpoint Hodge numbers. All allowed ancestors of the bounded fibre class then have uniformly bounded Hodge numbers. These are inherited scoped results with their recorded review status.

Thus the node-span problem is the obstruction to a bound using only endpoint Hodge data. It is not an additional unresolved requirement in the already established bounded-algebraic-endpoint route. For the unrestricted proposition, the missing step is universal reachability of a bounded endpoint collection, or a direct bound outside that closure.

## Rational nef class and the remaining cone gap

The supplied numerical semiampleness theorem, [Corollary `cor:cy`, version 2026-10-03 at commit `1581d4c`](../input/openai/numerical-semiampleness/sections/introduction.tex), makes every rational nef divisor numerically semiample. On the strict smooth class, $H^1(X,\mathcal O_X)=0$ implies that numerically trivial line bundles are torsion; clearing denominators upgrades this to actual semiampleness.

A numerically nontrivial rational nef divisor $D$ with $D^3=0$ therefore defines a fibration to a base of dimension one or two. Such a threefold lies in the bounded class of [Engel–Filipazzi–Greer–Mauri–Svaldi, Corollaries 1.2 and 8.3](https://arxiv.org/html/2507.00973v1). This supplies a bounded endpoint when such a class can be reached.

[Nikulin–Shokurov, Theorem 0.1 in the v2 PDF](https://arxiv.org/pdf/alg-geom/9401010v2) states that $\rho(X)>40$ implies either a small extremal ray or a nonzero **real** nef class with cube zero. The arXiv abstract webpage still displays the older constant $93$; the PDF theorem uses $40$. [Gross, Theorem 2.2](https://arxiv.org/pdf/alg-geom/9512002) gives the analogous alternative for primitive threefolds, with the remaining rank case $\rho=1$.

These results neither provide a rational class in the real cube-zero alternative nor make a small target smoothable. The supplied semiampleness theorem is rational. A flop alone preserves Hodge numbers, and a factorization of a contraction does not provide compatible smoothings of its intermediate targets.

The new circuit corollary removes one possible shortcut: high-rank circuits cannot be converted into nonnodal local charge merely by controlled coalescence while preserving a smooth simultaneous small resolution. A successful general argument must instead control their global geometry, change the contraction or transition type, or produce bounded endpoint models by another mechanism. No assertion is made that such alternatives are impossible.
