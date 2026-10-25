# Primitive cDV removal and the finite relative residual

Date: 2026-10-25. Status: new deduction from local Milnor topology, global cDV smoothability and relative finite generation, pending separate mathematical review. Every primitive small contraction that meets a null-prime direction and is not a single ordinary node gives an actual minimum-preserving smoothing that removes at least one null prime. Its Hodge sum is unchanged in exactly two configurations and increases in every other case. Over one fixed ample model there are only finitely many relative flop chambers to inspect. Failure of this operation on all of them leaves only single-node walls with nonzero null-prime intersection; all other small walls are orthogonal to every null prime. This is a finite residual for a fixed target, not a uniform bound on that residual.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, with a nef-big Cartier divisor and full-ring morphism

$$
f:X\longrightarrow Y,\qquad H=f^*A,\qquad \dim f^{-1}(y)\le1.
\tag{1}
$$

Write $E_1,\ldots,E_e$ for its exceptional prime divisors. Allow a finite sequence of smooth projective flops over $Y$, retaining the names $H,E_j$ for their strict transforms. Let

$$
X\xrightarrow{p}Z\longrightarrow Y
\tag{2}
$$

be a primitive projective small contraction on the resulting model. Choose one nonzero effective contracted curve class $\eta$, and put

$$
a(p)=(E_1\eta,\ldots,E_e\eta).
\tag{3}
$$

Only the vanishing or nonvanishing of this vector matters, so its positive normalization is immaterial. At each singular point $z\in Z$, let $n_z$ count the irreducible exceptional curves and let $\mu_z$ be its Milnor number. Define

$$
\nu_z=\frac{n_z+\mu_z}{2},\qquad \nu(p)=\sum_z\nu_z.
\tag{4}
$$

**Primitive removal criterion.** If $a(p)\ne0$ and $\nu(p)\ge2$, the target has an actual projective smoothing to a smooth strict Calabi–Yau threefold $T$. For a sufficiently general smoothing fibre, the continued polarization satisfies

$$
\boxed{
\begin{gathered}
e_T\le e-1,\qquad
\Delta h^{1,1}=-1,\qquad
\Delta h^{2,1}=\nu(p)-1,\\
\Delta S=\nu(p)-2\ge0,
\qquad S=h^{1,1}+h^{2,1}.
\end{gathered}}
\tag{5}
$$

The full Hilbert polynomial of $H$ is preserved. Under the existing nonfibred-source hypothesis, if $H^3=\mu_{\mathrm{mov}}(X)>48$, its continuation remains an actual movable-volume minimum.

There are exactly two possibilities for equality $\Delta S=0$:

* $Z$ has two ordinary double points and no other singularity;
* $Z$ has one singular point, analytically $xy=z^2-t^4$, with one exceptional curve: the width-two, length-one Reid pagoda.

Every other contraction satisfying the criterion has $\Delta S\ge1$. The second germ is the simple hypersurface singularity $A_3$, but its general surface section is $A_1$; its compound Du Val designation is $cA_1$.

**Finite residual over $Y$.** There are only finitely many marked projective models obtained by flops over the fixed $Y$, and finitely many primitive small contractions on each. Thus the criterion is a finite test on this fixed target. If it fails on every such model, then

$$
\boxed{
a(p)\ne0\quad\Longrightarrow\quad
p\text{ contracts one }(-1,-1)\text{-curve to one ordinary node}.
}
\tag{6}
$$

Equivalently, every nonordinary or multiple-curve primitive small contraction over $Y$ is orthogonal to the entire span of the null primes. Finiteness does not imply that a contraction satisfying (5) exists.

## Local charge and the neutral case

The local topological input is the resolved Milnor neighbourhood calculation in [cdv-small-transition-loss.md](cdv-small-transition-loss.md). A neighbourhood of the exceptional fibre retracts onto its rational-curve configuration, which has $n_z$ independent two-spheres and no first or third rational homology. Poincaré–Lefschetz duality gives, for its five-dimensional boundary link $L_z$,

$$
b_2(L_z)=b_3(L_z)=n_z.
\tag{7}
$$

The Milnor fibre has the homotopy type of a wedge of $\mu_z$ three-spheres. Its middle intersection form is skew-symmetric, with nullity $n_z$ by the exact sequence of the pair consisting of the Milnor fibre and its boundary. Consequently

$$
\mu_z\ge n_z,\qquad \mu_z\equiv n_z\pmod2,
\qquad \nu_z\in\mathbf Z_{\ge n_z}.
\tag{8}
$$

The accepted primitive small-transition identity now gives the last three equalities in (5). In particular $\Delta S\ge n-2$, where $n=\sum_z n_z$.

Only $\nu_z=1,2$ require classification. An isolated hypersurface singularity with $\mu\le3$ is analytically $A_\mu$. Indeed, split off its nondegenerate quadratic part. If the remaining corank is $c\ge3$, its Jacobian algebra has dimension at least $1+c\ge4$. If $c=2$, the two quadratic initial Jacobian forms cannot span the three-dimensional space of quadratic monomials; its dimension is at least $1+2+1=4$. Thus $c\le1$, giving the one-variable $A_\mu$ normal form.

For these normal forms, [Reid, *Minimal Models of Canonical 3-Folds*, Corollary (1.16), printed p. 143](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/reid2.pdf#page=13), says that $x^2+y^2+z^2+t^q=0$ admits a small resolution precisely when $q$ is even. Hence $A_2$ admits none. It follows that local charge one is exactly an ordinary node, while charge two is exactly $A_3$ with its one exceptional curve. In particular the apparent alternative $(n_z,\mu_z)=(2,2)$ does not occur.

The only partitions of total charge two are therefore two ordinary nodes and one $A_3$ germ. The latter is the width-two pagoda of [Reid, §5.13(b), printed p. 164](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/reid2.pdf#page=34). More generally, an irreducible length-one contraction has local equation

$$
xy=z^2-t^{2w},\qquad \mu=2w-1,\qquad \nu=w.
\tag{9}
$$

The length-one classification is also recorded in [Katz–Morrison, introduction](https://arxiv.org/pdf/alg-geom/9202002#page=2). Thus an isolated primitive width-$w$ step has $\Delta S=w-2$: width one is the nonsmoothable single-node exception, width two is neutral, and every larger width is positive. Every irreducible higher-length contraction is positive, since it cannot be either local charge-one or local charge-two germ. A connected reducible exceptional fibre is positive for the same reason.

These are statements about arbitrary contractions in the stated classes; no list of individual Calabi–Yau examples is used.

## Actual smoothing and null-prime loss

The local condition $\nu(p)\ge2$ is equivalent here to saying that $Z$ is not a single ordinary double point. The [Namikawa quotient relation criterion](mixed-cdv-node-period-obstruction.md) supplies an actual projective smoothing of every such primitive target. If a nonnodal point occurs, its exceptional curves already span the primitive numerical ray; the projected node classes vanish. If all singularities are nodes, at least two positive proportional exceptional classes give a relation with every coefficient nonzero. Strict Calabi–Yau Hodge theory identifies numerical and rational homological relations among these curve classes. Extension of an ample line bundle on $Z$ makes the smoothing projective.

For $a(p)\ne0$, the intersection matrix of all contracted curves against the $E_j$ has rank one. The [small-transition null-prime theorem](small-transition-null-prime-decrease.md) therefore gives $e_T\le e-1$. Its proof applies to all isolated cDV hypersurface targets: after the necessary finite base change, the four-dimensional smoothing total space is locally factorial, so each generic exceptional divisor specializes to a nonnegative central cycle satisfying the contracted-curve Cartier equations. Negative definiteness of the slice intersection form makes these coefficient vectors independent.

The same theorem carries the polarization and its Hilbert polynomial, and its reflexive-floor argument preserves the actual minimum above forty-eight under the stated nonfibred-source hypothesis. No local deformation of a curve is being substituted for the global smoothing.

If every contracted curve is contained in none of the null primes, all entries of the intersection matrix are nonnegative. Let $J$ be the set of null primes it meets. The stronger conclusion from that theorem is

$$
e_T\le e-|J|.
\tag{10}
$$

In particular, a neutral width-two or two-node operation can remove several null primes at once. For an exposed primitive type-III residual, an $H$-null small ray cannot be a ruling component inside that divisor; nonzero intersection with an adjoining small ray is positive. Thus the criterion directly applies to an adjoining nonordinary ray, or to an adjoining primitive ray containing at least two exceptional curves.

## Why only finitely many chambers occur over the fixed target

Choose an ample Cartier divisor $B$ on $X$ and an ample Cartier divisor $A_0$ on $Y$. Since $f$ is birational, the coherent sheaf $f_*\mathcal O_X(-B)$ has generic rank one. A sufficiently positive twist by $mA_0$ has a nonzero section, giving an effective divisor

$$
D\sim mf^*A_0-B.
\tag{11}
$$

For a sufficiently small rational $\epsilon>0$, $(X,\epsilon D)$ is klt. Moreover

$$
-(K_X+\epsilon D)\sim_f\epsilon B
\tag{12}
$$

is ample over $Y$. Thus $X$ is of Fano type over $Y$, although it is not asserted to be of Fano type over a point.

Restrict to a finite affine open cover $Y=\bigcup U_i$. [BCHM, the relative Mori-dream corollary, arXiv version Corollary 1.3.1, p. 9](https://arxiv.org/pdf/math/0610203#page=9), applies to $f^{-1}(U_i)\to U_i$. In the published numbering this is Corollary 1.3.2. It gives finitely many marked projective small modifications and a finite rational polyhedral chamber decomposition. The corresponding finite-generation and geography assertions are in Corollaries 1.1.5 and 1.1.9 of the same paper.

Every global projective flop model restricts to one of these finitely many models over each $U_i$. A compatible tuple determines at most one global marked model: an isomorphism over an overlap extending the fixed identity of function fields is unique, because the varieties are integral and separated. There are only finitely many tuples. Hence there are finitely many global marked projective models obtainable by flops over $Y$.

Each such model is smooth by smooth threefold flop preservation. It is again of Fano type over $Y$ by the construction (11)–(12), so its relative Mori cone is rational polyhedral and every extremal ray is contractible. Consequently it has only finitely many primitive small contractions. The morphism to $Y$ still has no two-dimensional fibre: the strict transforms of its prime divisors have the same generic images as before the flops.

This proves the asserted finiteness without a cone-conjecture hypothesis or a bound on $\rho(X)$. The conclusion is about models marked over this fixed $Y$; a genuine smoothing changes the target.

## What remains when the finite test fails

Suppose no chamber contains a contraction satisfying (5). By (8) and the local classification, every primitive small contraction has $\nu(p)\ge1$, with equality exactly for one ordinary node. Thus $a(p)\ne0$ forces $\nu(p)=1$, proving (6).

This has a useful numerical consequence. Let $U$ be the span of the null-prime classes, identified on the relative flop models. Every wall except a single-node wall has zero intersection with $U$, so its flop leaves both the cubic restricted to $U$ and the Chern linear functional restricted to $U$ unchanged. At a remaining single-node wall, with exceptional curve $C$ and $D\in U$, the corrections are exactly

$$
(D^+)^3-D^3=-(DC)^3,
\qquad
c_2(X^+)D^+-c_2(X)D=2DC.
\tag{13}
$$

These are the ordinary case of [Wilson's flop formula](primitive-type-iii-cube-flop-invariance.md#why-a-favorable-local-flop-does-not-provide-the-smoothing). Thus all nontrivial variation of the null-prime cubic and Chern data is confined to a finite graph of single-node walls, with integral intersection labels. Nonordinary walls can remain, but their labels on $U$ vanish.

In the high-volume minimum-selector branch, each successful step still consumes at least one of the initially at most five null primes. Combined with the eligible rational type-III steps, there are at most five successful removals and no Hodge-sum loss. The new finiteness statement also means that, at any fixed stage, an endless search through relative flop chambers is unnecessary as a mathematical existence problem.

No bound is obtained for the number of single-node walls, their integral intersection labels, or the number of relative chambers as $Y$ varies. Nor does the argument show that the finite residual is empty. It does not control new chambers after changing the target by deformation or a transition. Universal elimination of the degree-seven/eight residual, and an absolute bound on the terminal Hodge sum, remain open.

After also exhausting the noncommuting rank-two removals on every relative flop model, the [nonordinary small-face orthogonality theorem](nonordinary-small-face-orthogonality.md) strengthens the residual statement: for every projective small target over $Y$, all curve components over every non-ODP point are orthogonal to all null primes. Its relative chamber argument produces the projective faces required by the local ADE path-root configuration. The null-prime pairing therefore factors through the quotient by the nonnodal curve span used in Namikawa's criterion. Higher-rank nodal circuits at distinct target points remain outside the primitive and rank-two exhaustion.
