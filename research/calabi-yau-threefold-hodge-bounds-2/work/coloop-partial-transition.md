# The partial transition selected by the node coloops

Date: 2026-10-28. Baseline: `610b294`. Status: an explicit coloop form of Namikawa's global deformation construction, with projectivity and an exact Hodge budget proved below. This is an actual partial transition. No local nodal splitting is substituted for a global deformation.

Let $f:X\to Y$ be a projective small crepant resolution, with $X$ a smooth connected strict projective Calabi–Yau threefold and $Y$ normal projective with isolated terminal Gorenstein singularities. Fix an ample Cartier divisor $A$ on $Y$. Partition the singular points into ordinary double points $I$ and nonordinary points $J$.

For $i\in I$, let $C_i$ be the exceptional curve. Let $N\subset H_2(X,\mathbb Q)$ be the span of all exceptional curve components over $J$, and let $\bar c_i$ be the image of $[C_i]$ in $H_2(X,\mathbb Q)/N$. Define

$$
B=\{i\in I:\bar c_i\notin
\operatorname{Span}_{\mathbb Q}\{\bar c_j:j\ne i\}\},
\qquad b=|B|,
\qquad I_0=I\setminus B.
\tag{1}
$$

Thus $B$ is the set of coloops modulo the nonordinary-fibre span. A zero class is in $I_0$, not in $B$.

There is a projective factorization

$$
X\xrightarrow{h}Z\xrightarrow{g}Y
\tag{2}
$$

in which $g$ resolves exactly the nodes in $B$, using the resolution choices induced by $X$, and is an isomorphism elsewhere. The variety $Z$ has an actual projective smoothing with smooth strict Calabi–Yau fibre $W$. The $b$ node curves retained in $Z$ persist uniquely on $W$, remain disjoint $(-1,-1)$-curves, and have independent rational homology classes.

The partition and the partial model $Z$ are determined by $f$ up to isomorphism over $Y$. The smoothing arc and the smooth fibre $W$ are not claimed to be canonical.

## Exact budget

For each singular point $p$, let $n_p$ be the number of exceptional curve components and $\mu_p$ its local Milnor number. Put

$$
n=\sum_p n_p,\qquad \mu=\sum_p\mu_p,
\qquad
r=\dim\operatorname{Span}_{\mathbb Q}
\{[C]:C\text{ an exceptional component of }f\},
\qquad q=\frac{n+\mu}{2}-r.
\tag{3}
$$

Then the produced smooth endpoint satisfies

$$
\boxed{\begin{aligned}
h^{1,1}(W)&=h^{1,1}(X)-r+b,\\
h^{2,1}(W)&=h^{2,1}(X)+q,\\
e(X)-e(W)&=n+\mu-2b.
\end{aligned}}
\tag{4}
$$

All nonordinary points and all original cyclic nodes have disappeared from the target of the nearby contraction. Its residual singularities are exactly the $b$ original coloop nodes. When $b>0$, this residual nodal target is not smoothable by a sufficiently small flat deformation.

If every singular point is a coloop node, then $Z=X$, $r=b=n=\mu$, and $q=0$. In that case the construction is a deformation of an already smooth source; no nontrivial transition is asserted.

## The projective partial resolution

Set

$$
V_0=N+\operatorname{Span}_{\mathbb Q}\{[C_i]:i\in I_0\},
\qquad
V=V_0+\operatorname{Span}_{\mathbb Q}\{[C_b]:b\in B\}.
$$

Every relation among all node classes modulo $N$ has zero coefficient at every coloop. It follows that

$$
V=V_0\oplus\bigoplus_{b\in B}\mathbb Q[C_b],
\qquad \dim V_0=r-b.
\tag{5}
$$

Choose a rational linear functional on $H_2(X,\mathbb Q)$ which vanishes on $V_0$ and takes the value one on each $[C_b]$. Strictness gives $H^{2,0}(X)=0$, so the Lefschetz $(1,1)$ theorem realizes this functional by a rational Cartier divisor $D$ on $X$. After multiplication, $D$ is Cartier and has

$$
D\cdot C_b>0\quad(b\in B),\qquad
D\cdot C=0
\quad\text{for every other exceptional component}.
\tag{6}
$$

Every curve contracted by $f$ is contained in one of the listed exceptional fibres. Thus $D$ is $f$-nef. It is also $f$-big: $f$ is birational and its generic fibre has dimension zero. Since $X$ is smooth and $K_X=0$, the relative basepoint-free theorem makes a sufficiently divisible multiple of $D$ generated over $Y$. Its relative section ring gives (2), with connected fibres for $h$ and $Z$ normal. A curve is contracted by $h$ exactly when it is contracted by $f$ and has $D$-degree zero.

Consequently $h$ contracts all exceptional components over $J\cup I_0$ and none over $B$. Over a point in $J\cup I_0$, the map $g$ is proper, birational and quasi-finite, hence an isomorphism. Near a curve $C_b$, the map $h$ is an isomorphism, and $g$ is the original chosen small resolution of the node. This proves the stated local description of $Z$.

In particular, $Z$ is projective over the projective variety $Y$, is smooth near the retained curves, and has exactly the original terminal Gorenstein singularities over $J\cup I_0$. Crepancy and rationality give

$$
\omega_Z\simeq\mathcal O_Z,
\qquad H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0.
\tag{7}
$$

Different divisors satisfying (6) produce the same partial model: they contract the same fibres, and locally the only retained modifications are the fixed small-resolution choices at $B$. Equivalently, $Z$ is obtained by gluing those chosen node resolutions to $Y$ away from $B$.

## A global smoothing of the partial model

For each $i\in I_0$, non-coloopness supplies a relation among the $\bar c_j$ whose $i$th coefficient is nonzero. Every such relation has zero coefficients on $B$. Therefore the kernel of

$$
\mathbb Q^{I_0}\longrightarrow H_2(X,\mathbb Q)/N,
\qquad (a_i)\longmapsto\sum_{i\in I_0}a_i\bar c_i,
$$

is not contained in any coordinate hyperplane. Since the coefficient field is infinite, it contains a vector with every coordinate nonzero. This also covers the empty set $I_0$.

The remaining ordinary double points of $Z$ are exactly $I_0$. Applying [the exact mixed smoothing criterion](small-model-smoothing-criterion.md#exact-criterion) to the smooth small resolution $h:X\to Z$ now gives an actual smoothing of $Z$. Its nonordinary span is still $N$, and the displayed relation is exactly the hypothesis of Namikawa's theorem.

The primary inputs are [Namikawa, *Stratified local moduli of Calabi–Yau threefolds*, Theorem 2.5, MPI/95-6](https://archive.mpim-bonn.mpg.de/id/eprint/3412/1/preprint_1995_6.pdf#page=12), and the modern sufficient criterion [Friedman–Laza, arXiv:2203.04823v7, Theorem 5.8 and Corollary 5.10](https://arxiv.org/html/2203.04823v7#S5). They integrate the global deformation direction; merely having local smoothing parameters would not suffice.

Choose an ample line bundle on the projective $Z$. The vanishings in (7) extend it to the smoothing, and openness of ampleness makes the family projective after shrinking. The relative canonical bundle is trivial, and the smooth fibres are strict Calabi–Yau threefolds, by [the polarization extension argument](small-model-deformation.md#polarization-and-relative-canonical-class). Thus (2) followed by this smoothing is an actual projective partial transition.

## The retained curves and the target deformation

Each retained $C_b\subset Z$ lies in the smooth locus and has normal bundle

$$
N_{C_b/Z}\simeq\mathcal O_{\mathbb P^1}(-1)^{\oplus2}.
$$

Its two normal cohomology groups $H^0$ and $H^1$ vanish. The relative Hilbert space is therefore étale at $C_b$, so after shrinking the smoothing base the curve extends uniquely. The curves remain disjoint, smooth and of the same normal-bundle type. This applies to a smoothing of a singular $Z$, since the whole curve neighbourhood is in the smooth locus of the family. It is the same compact-submanifold stability argument used in [the source deformation note](small-model-deformation.md#persistence-under-deformation-of-the-resolved-source).

The stronger target statement is present in Namikawa's proof. In the implication $(2)\Rightarrow(3)$ of Theorem 2.5, he takes the node coordinates forced to be zero in every relation, resolves precisely those nodes, and proves equality of the two Kuranishi spaces. The tangent map is an isomorphism because those local smoothing coordinates vanish on the global deformation image; both deformation spaces are smooth. In the notation here, this gives

$$
\boxed{\operatorname{Def}(Z)\simeq\operatorname{Def}(Y).}
\tag{8}
$$

This is more than an assertion that a first derivative vanishes. It excludes higher-order smoothing of a coloop node in any sufficiently small flat deformation of $Y$.

The projective contraction extends over this deformation base, as in [Namikawa, Theorem 2.7](https://archive.mpim-bonn.mpg.de/id/eprint/3412/1/preprint_1995_6.pdf#page=14). Thus the chosen smoothing of $Z$ fits into an actual diagram

$$
\begin{array}{ccc}
\mathcal Z&\longrightarrow&\mathcal Y\\
\downarrow&&\downarrow\\
\Delta&=&\Delta,
\end{array}
\qquad
\mathcal Z_0=Z,\quad \mathcal Y_0=Y,
$$

whose general contraction $W\to Y_t$ resolves exactly the retained $b$ nodes. No other singularities remain: $W$ is smooth, and the contraction is an isomorphism away from the persistent node-curve neighbourhoods.

One can retain the original ample class $A$ on the target. Its pullback to $Z$ extends; a sufficiently large generated power remains generated by cohomology and base change, since it is nef and big and higher cohomology vanishes. The relative section ring gives the same contraction. Its restriction to $W$ is nef and big, with precisely the retained curves contracted. If $b>0$, this class is not ample on $W$.

## Proof of the Hodge budget

The contraction $h$ has exceptional rank $r-b$, total exceptional component count $n-b$, and total local Milnor number $\mu-b$, because each removed coloop point has $n_p=\mu_p=1$. The actual transition formula from [the Hodge correction in the source deformation note](small-model-deformation.md#the-precise-hodge-correction) therefore gives

$$
\begin{aligned}
h^{1,1}(W)&=h^{1,1}(X)-(r-b),\\
h^{2,1}(W)&=h^{2,1}(X)
+\frac{(n-b)+(\mu-b)}2-(r-b).
\end{aligned}
$$

This is (4). Equivalently, replacing just those remaining singular neighbourhoods changes Euler characteristic by $n+\mu-2b$.

Topologically the corresponding degree-two identification is

$$
H_2(W,\mathbb Q)\simeq H_2(X,\mathbb Q)/V_0.
\tag{9}
$$

The collapsing step kills exactly $V_0$, and the three-dimensional isolated hypersurface Milnor fibres have zero first and second reduced homology. Under (9), the persistent curves represent the images of $[C_b]$. Their independence follows from (5). In particular, when $b>0$, their relation space is zero. The nodal criterion then proves that $Y_t$ is not smoothable by a sufficiently small deformation.

The gain $q$ in (3) is unchanged by retaining the coloops. This is because each retained node removes one from both the local node-type count $(n+\mu)/2$ and the contracted rank. In the purely nodal case, $q=|I|-r$ is exactly the dimension of the node relation space.

## Scope of the reduction

This construction removes every cyclic nodal coordinate and every nonordinary singularity in one actual partial transition, while isolating exactly the independent coloop nodes as the residual target obstruction. It identifies the projective partial resolution promised abstractly by Namikawa in terms of the original global exceptional classes.

It supplies no bound for $r-b$ in terms of $q$. A single large nodal circuit has $q=1$ while its contracted rank can be large, so the exact budget (4) must retain both quantities. It also does not bound $b$, which is at most the original exceptional rank. The operation produces a smooth endpoint with explicitly determined Hodge changes; it does not produce a uniformly bounded endpoint or change the original nef class into an ample class when coloops remain.
