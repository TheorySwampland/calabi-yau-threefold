# Node activation by a further projective contraction

Date: 2026-10-28. Status: complete constructions and inequalities under the actual-configuration hypotheses below, pending separate mathematical review. The fixed-target maximality in [picard-transition-budget.md](picard-transition-budget.md) is retained. No unbounded projective Calabi–Yau family or universal new contraction is asserted.

There are two geometrically different ways that a further small contraction can remove the obstruction from retained node coloops. If its exceptional locus meets the old node points, the local cDV charge forces substantial growth of $h^{2,1}$. If it is an isomorphism near those points, new global relations can still make them smoothable. The latter mechanism is realized projectively inside every actual complete nodal circuit configuration, not just by an abstract matroid. Minimum polarization introduces an additional constraint on the divisors needed to change targets.

## A contraction meeting retained nodes has a Hodge cost

Let $f:X\to Y$ be a projective small crepant resolution of a nodal strict Calabi–Yau threefold, with $X$ smooth. Suppose the $b$ exceptional node curves are independent in $H_2(X,\mathbb Q)$. Thus every node is a coloop, and no nontrivial smoothing transition over this fixed $Y$ is possible.

Suppose an actual further projective birational morphism to a normal projective target

$$
g:Y\longrightarrow Z
\tag{1}
$$

is given, and that the composite $F=g\circ f:X\to Z$ is small. Then $Z$ is again terminal Gorenstein with isolated cDV singularities: the small crepant map introduces no exceptional prime divisor, and the discrepancies can be computed on the smooth $K$-trivial source.

Call an original node **met** if it belongs to the exceptional locus of $g$. Let $B_*$ be the set of these nodes and $b_*=|B_*|$. Group them by their images in $Z$, writing $b_j>0$ for the number over the $j$th image and $s$ for the number of such images.

**Theorem.** Applying the actual maximal partial transition to $F$ produces a smooth projective Calabi–Yau endpoint $W$ in which every curve over $B_*$ has been removed. Its Hodge gain $G=h^{2,1}(W)-h^{2,1}(X)$ satisfies

$$
\boxed{G\ge\sum_{j=1}^{s}\frac{b_j(b_j+1)}2
\ge b_*,\qquad
G\ge\frac12\left(\frac{b_*^2}{s}+b_*\right).}
\tag{2}
$$

The last expression is used only when $b_*>0$.

**Proof.** The fibre of $F$ over the $j$th image contains the $b_j$ old disjoint exceptional curves. It also contains at least one additional irreducible curve. Indeed, a positive-dimensional fibre of $g$ through an old node has a curve component, and its strict transform on $X$ is not one of the curves contracted by $f$. Equivalently, a connected fibre containing several old fibres must acquire a new component connecting them. Thus its total exceptional component count satisfies

$$
n_j\ge b_j+1.
$$

Such a point of $Z$ is nonordinary, since the small resolution of an ordinary node has just one reduced exceptional component. By the existing local cDV bound $\mu_j\ge n_j^2$,

$$
\delta_j:=\frac{\mu_j-n_j}{2}
\ge\frac{n_j(n_j-1)}2
\ge\frac{b_j(b_j+1)}2.
$$

The projective partial-transition construction [coloop-partial-transition.md](coloop-partial-transition.md) smooths every nonordinary point of $Z$, regardless of any remaining nodal obstruction. Its gain is the sum of all local $\delta$ terms plus the nonnegative global relation-space dimension. Therefore $G\ge\sum_j\delta_j$, proving the first inequality. The other two follow from $b_j\ge1$ and Cauchy–Schwarz. ∎

This is a statement about an actual different target (1). It is not the earlier controlled-coalescence argument in a family of smooth small resolutions, and no such simultaneous family is assumed. The missing production question is whether a contraction meeting the required old nodes can be constructed. The Heath–Brown–Wilson endpoint theorem does not include that incidence condition.

## An actual circuit allows activation away from the old nodes

**Theorem.** Suppose an actual projective small crepant contraction

$$
F:X\longrightarrow Z
$$

from a smooth strict projective Calabi–Yau threefold has exactly $N\ge3$ nodal fibres, and its complete exceptional-curve configuration $C_1,\ldots,C_N$ is a circuit: its rank is $N-1$ and every proper subset is independent. Then there is a projective factorization

$$
X\xrightarrow{f}Y\xrightarrow{g}Z
\tag{3}
$$

with the following properties:

* $Y$ has exactly $N-2$ nodes. Their small-resolution curves on $X$ are independent, so these nodes are coloops and cannot smooth in any sufficiently small deformation of $Y$.
* The morphism $g$ has relative Cartier Picard rank one and contracts two disjoint $(-1,-1)$-curves in the smooth locus of $Y$. It is an isomorphism near all $N-2$ old nodes.
* The target $Z$ has an actual projective smoothing $W$, with

    $$
    \rho(X)-\rho(W)=N-1,
    \qquad h^{2,1}(W)-h^{2,1}(X)=1.
    \tag{4}
    $$

Thus a different projective target can remove a large set of independent node obstructions without its exceptional locus meeting their points. The hypothesis is an existing projective Calabi–Yau circuit; the theorem does not manufacture circuits of arbitrary size.

**Proof.** Choose the unique rational relation up to scale,

$$
\sum_{i=1}^{N}\lambda_i[C_i]=0,
\qquad \lambda_i\ne0.
$$

Its coefficients have both signs: an ample divisor on the projective $X$ has positive degree on every $C_i$. Choose indices $p,q$ with $\lambda_p>0$ and $\lambda_q<0$, and let $B$ be the other $N-2$ indices.

The classes indexed by $B$ are independent. There is a rational functional on their full span which is zero on them and positive on $C_p,C_q$, with the latter two values chosen to satisfy the relation. Strictness of $X$ and the Lefschetz $(1,1)$ theorem realize it by a rational Cartier divisor $D$. After multiplying, $D$ is Cartier, $F$-nef and $F$-big. Relative basepoint freeness gives (3), contracting exactly the $B$-curves in the first map and retaining $C_p,C_q$.

The local description of $Y$ follows directly: it agrees with $Z$ at the $B$-nodes and resolves the other two nodes by the prescribed small resolutions. Hence it is projective, and the two curves contracted by $g$ are in its smooth locus, disjoint from all old nodes. The rank calculation is

$$
\rho(Y)-\rho(Z)
=[\rho(X)-(N-2)]-[\rho(X)-(N-1)]=1.
$$

The exceptional classes of $f$ are independent, so the exact node smoothing criterion makes every node of $Y$ a persistent coloop. In contrast, the relation for $F$ has full support, so the same global theorem supplies a projective smoothing of $Z$. Its conifold budget gives (4). ∎

There is no conflict with fixed-target maximality. Over the intermediate target $Y$, the maximal smoothing Picard drop is zero. The second contraction changes the target and adds two curve classes to the relation problem. Their images are proportional numerically on $Y$, while their difference on $X$ involves the old exceptional classes.

## What happens to the minimum polarization

The construction (3) is not a statement that a given minimum polarization on $X$ becomes the ample pullback from $Y$. If the given minimum is $H=F^*A_Z$, it still has degree zero on $C_p,C_q$. Its descent to $Y$ is therefore not ample. To obtain an ample line bundle on $Y$, one adds a sufficiently large pullback from $Z$ to the relatively ample class produced from $D$. The resulting polarization need not be minimum and need not satisfy section atomicity.

This limitation cannot be removed by replacing the rational detecting functional with an unspecified integral divisor. The exact integral obstruction is recorded in [node-divisor-production.md](node-divisor-production.md): for a pure-coloop contraction $f:X\to Y$ with $b$ nodes,

$$
\frac{\mathbb Z^b}{\{(D\cdot C_i)_i:D\in\operatorname{Pic}(X)\}}
\simeq
\ker\bigl(H^3(Y,\mathbb Z)\longrightarrow H^3(X,\mathbb Z)\bigr).
\tag{5}
$$

The group on the right is finite. Rational independence supplies rational detectors, but integral degree-one detectors require this torsion obstruction to vanish. Even when it vanishes, a uniform twist making those divisors effective or globally movable has not been produced. Atomicity applies to effective source divisors; a class detecting exceptional curves is not automatically such a divisor.

## An exact minimum-polarization detector obstruction

The local flop formulas also give a concrete test on any proposed global detecting divisor. Let $f:X\to Y$ be a projective small resolution of nodes and let $H=f^*A$ be an integral nef-big minimum of positive movable volume in its smooth flop class. Put

$$
V=H^3,\qquad c=c_2(X)H,
\qquad d_i=D\cdot C_i
$$

for an integral divisor $D$ on $X$.

Let $X_+$ be the projective model obtained by flopping precisely the node curves with $d_i<0$, and let $X_-$ be the model obtained by flopping precisely those with $d_i>0$. Suppose these projective models are available and, crucially, that the transforms of $H+D$ on $X_+$ and $H-D$ on $X_-$ are both globally nef and big. No additional curve is flopped in this hypothesis.

Then

$$
\boxed{\sum_i|d_i|\le c,
\qquad
\sum_i|d_i|^3\ge-6HD^2.}
\tag{6}
$$

**Proof.** [Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, arXiv:alg-geom/9707008v4, §2](https://arxiv.org/pdf/alg-geom/9707008) gives, for a collection of disjoint $(-1,-1)$-curves, the changes $L'^3=L^3-\sum(L\cdot C_i)^3$ and $c_2(X')L'=c_2(X)L+2\sum L\cdot C_i$.

Applying these formulas to the two specified flop models gives

$$
\begin{aligned}
\operatorname{vol}(H+D)+\operatorname{vol}(H-D)
&=2V+6HD^2+\sum_i|d_i|^3,\\
c_2(X_+)(H+D)_+ +c_2(X_-)(H-D)_-
&=2c-2\sum_i|d_i|.
\end{aligned}
\tag{7}
$$

The two Chern pairings are nonnegative for nef classes on smooth Calabi–Yau threefolds, proving the first inequality. Both nef-big classes are integral and belong to the same smooth flop class as the minimum. Their volumes are therefore at least $V$, proving the second inequality. ∎

For a numerically nonzero $D$ with $H^2D=0$, one has $HD^2<0$ in this small-map setting. Indeed, choose a general smooth $S\in|mH|$ avoiding the exceptional fibres. Under the small-map identification with intersection cohomology, weak Lefschetz makes $H^2(X,\mathbb Q)\to H^2(S,\mathbb Q)$ injective. The restriction $H|_S$ is ample, and the surface Hodge-index theorem gives $mHD^2=(D|_S)^2<0$. Integrality then gives $HD^2\le-1$.

Consequently an orthogonal integral detector with $|D\cdot C_i|\le1$ and at most five nonzero pairings cannot satisfy both global nef-big hypotheses in (6). In particular, a degree-one detector of a single coloop cannot be orthogonal to $H^2$ and simultaneously have both $H+D$ and $H-D$ nef and big on those two node-flop models. Minimum volume obstructs that proposed construction outright; it does not justify assuming the two competitors exist.

## Resulting scope

The first theorem gives a rank-by-gain mechanism when a constructed further small contraction meets retained nodes. The second theorem shows why the incidence hypothesis matters: existing projective circuits give actual contractions away from the old nodes which activate all their relations with gain one. Neither theorem asserts an unbounded sequence of such circuits or applies minimum atomicity to a newly chosen polarization.

The detector inequalities use the minimum itself and actual projective flops, but their global nef-big competitors must be produced. The integral class-group obstruction and the required section or nef thresholds are separate. No uniform bound on them, no rank-by-gain inequality for unrestricted circuits, and no further contraction for an arbitrary minimum-polarized coloop configuration is obtained in this batch.
