# Rank-two small removal and its commuting residual

Date: 2026-10-25. Status: new deduction combining the global cDV relation criterion, the null-prime specialization theorem and rank-two linear algebra, pending separate mathematical review. A smoothable projective small face of relative rank two removes a null-prime direction at additive Hodge cost at most one. Failure of smoothability forces two independent blocks of exceptional curves whose flops commute. Thus a noncommuting rank-two small configuration supplies a further controlled step even after every relevant primitive wall has become a single ordinary node.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with a carried nef-big Cartier divisor

$$
f:X\longrightarrow Y,\qquad H=f^*A,\qquad \dim f^{-1}(y)\le1.
\tag{1}
$$

Write $E_1,\ldots,E_e$ for its exceptional primes. On $X$, or a smooth projective flop model over $Y$, suppose there is a projective small contraction

$$
X\xrightarrow{p}Z\longrightarrow Y,\qquad \rho(X/Z)=2.
\tag{2}
$$

Let $C_i$ be all irreducible contracted curves and set

$$
M=(E_jC_i)_{i,j},\qquad k=\operatorname{rank}_{\mathbf Q}M.
\tag{3}
$$

Assume $M\ne0$. If $Z$ is smoothable, then it has an actual projective smoothing to a strict Calabi–Yau $T$, and a sufficiently general smooth fibre satisfies

$$
\boxed{
e_T\le e-k\le e-1,\qquad
S(T)\ge S(X)-1,\qquad S=h^{1,1}+h^{2,1}.
}
\tag{4}
$$

The carried Hilbert polynomial is preserved. If $H^3=\mu_{\mathrm{mov}}(X)>48$ and the established nonfibred-source hypothesis holds, the same continuation remains an actual minimum.

The only possible loss in (4) is exactly one, occurring in one of two configurations:

* three ordinary nodes whose exceptional classes form a rank-two circuit;
* one ordinary-plane-triple suspension $uv=zt(z+t)$, whose two exceptional components are independent in the global relative curve space.

Every other actual rank-two small smoothing is Hodge nondecreasing.

There is also a geometric sufficient condition for smoothability. If the rank-two contraction cannot be decomposed into two independent rank-one blocks supported over disjoint sets of target points, then it is smoothable and (4) applies. In particular, failure of commutativity of the two relative extremal flops forces this controlled transition.

## The global relation criterion in rank two

The target of (2) is terminal Gorenstein and has isolated cDV hypersurface singularities. Put

$$
V=N_1(X/Z)_{\mathbf Q},\qquad \dim V=2,
\qquad
V_1=\operatorname{span}_{\mathbf Q}
\{\text{components over nonnodal points}\}.
\tag{5}
$$

The [Namikawa quotient criterion](mixed-cdv-node-period-obstruction.md) says that $Z$ smooths precisely when the node classes in $V/V_1$ have a relation with every node coefficient nonzero. Numerical and rational homological relations coincide here because divisor classes span $H^2(X,\mathbf Q)$. Projectivity of a smoothing follows by extending an ample line bundle on $Z$.

The rank-two alternatives are elementary.

* If $\dim V_1=2$, all projected node classes vanish, so smoothing exists.
* If $\dim V_1=1$, the nonzero projected node classes span a one-dimensional space. They admit a full-support relation exactly when there are at least two of them. The case of exactly one such node is nonsmoothable. Nodes with zero projected class can be assigned arbitrary nonzero coefficients.
* If $V_1=0$, the target is nodal. Smoothing fails exactly when there is a node class outside the span of all the others, namely a nodal coloop. Because $\dim V=2$, all the other node classes then span one line.

The full-support assertion follows by choosing a relation outside the finitely many coordinate hyperplanes in its rational relation space. This is the general criterion of [nodal-coloop-flop-obstruction.md](nodal-coloop-flop-obstruction.md), specialized here to expose the geometry of a rank-two corner.

Thus failure of smoothing gives a direct-sum decomposition

$$
V=\mathbf Q[C_0]\oplus V',\qquad \dim V'=1,
\tag{6}
$$

where $C_0$ is one ordinary node curve and every other exceptional component has class in $V'$. If there are only two independent nodes, either can be chosen as $C_0$. Projectivity makes all the classes in $V'$ positive multiples of one ray generator: an ample divisor has positive degree on every effective curve.

## The failed corner is a commuting square

In the nonsmoothable case, every nonnodal fibre lies entirely in the second block in (6), while $C_0$ is the complete fibre over its own ordinary node. The two blocks therefore have disjoint supports. Their classes generate the two extremal rays of the relative cone:

$$
\overline{\operatorname{NE}}(X/Z)
=\mathbf R_{\ge0}[C_0]+\mathbf R_{\ge0}\beta,
\qquad \beta\in V'\text{ effective}.
\tag{7}
$$

Both rays contract projectively. The contraction of $C_0$ is an ordinary flop; the contraction of the second block is a primitive small contraction, possibly with several components. Flopping one block leaves the other block and its neighbourhood unchanged. The flops therefore commute.

Under the marking of relative divisor and curve spaces, a block flop reverses its own curve ray and leaves the other ray fixed. There are exactly four marked relative flop models over this $Z$, with cones generated by the four sign choices

$$
(\pm[C_0],\pm\beta).
\tag{8}
$$

To justify exhaustiveness, every contracted curve is in one of these two disjoint local blocks. After a block flop, all replacement curves lie on the reversed one-dimensional relative ray. No third relative ray appears. Any further flop therefore reverses one of the two blocks, and a common relatively ample class determines a marked model uniquely.

It follows that a rank-two small contraction with noncommuting extremal flops cannot be nonsmoothable. This statement concerns a small face: if the joint contraction also contracts a divisor, the argument does not apply.

Suppose now that the primitive removal criterion has already failed on every relative flop model over $Y$. Then each primitive small ray with nonzero null-prime intersection is a single ordinary node, by [primitive-cdv-null-prime-finite-residual.md](primitive-cdv-null-prime-finite-residual.md). In a failed rank-two corner, every block on which $M$ is nonzero must consequently be exactly one such node. Any more complicated second block is orthogonal to every $E_j$.

Thus after the primitive and rank-two tests fail, all relevant rank-two small corners are commuting squares of independent blocks; their nonzero null-prime labels occur only on independent single-node blocks. This is a precise obstruction to deriving a smoothing merely by joining two adjacent ordinary walls.

## Hodge cost and prime decrease

For an actual small transition of relative rank two, the established topological formula gives

$$
\Delta h^{1,1}=-2,\qquad
\Delta h^{2,1}=g=\frac{n+\sum_z\mu_z}{2}-2.
\tag{9}
$$

The [positive moduli-gain theorem](cdv-small-transition-loss.md) gives $g\ge1$, hence

$$
\Delta S=g-2\ge-1.
\tag{10}
$$

The [gain-one classification](mixed-cdv-node-period-obstruction.md#gain-one-classification) shows that $g=1$ in rank two occurs exactly in the two configurations listed above. The width-two one-curve alternative in that classification has rank one and cannot occur in (2). Mixed nodal and nonnodal targets have $g\ge2$ and therefore no Hodge loss.

The [small-transition null-prime theorem](small-transition-null-prime-decrease.md) applies to arbitrary actual small cDV smoothings. Its Cartier specialization matrix is exactly (3), so it gives $e_T\le e-k$. Its polarization and reflexive-floor arguments give the remaining assertions of (4).

No number-of-node bound is needed. A rank-two target with many nodes or larger Milnor numbers only increases $g$ and improves the Hodge estimate.

## A uniform budget for these steps

Start in the high-volume actual minimum-selector branch with $e_0\le5$. Allow the existing primitive small and eligible rational type-III removals, together with the rank-two steps (4), and the established intermediate generic smooth deformations and relative flops. Every removal decreases the current null-prime count by at least one; the intervening operations do not replenish it.

The number of rank-two steps, and indeed the total number of removals, is at most $e_0$. Therefore

$$
\boxed{
\sum_{\text{steps}}\max\{S(X_{\mathrm{before}})-S(X_{\mathrm{after}}),0\}
\le e_0\le5.
}
\tag{11}
$$

In particular, if this program removes all null primes and reaches a small carried model on a smooth $T$, then $S(X)\le S(T)+5$. The actual minimum and Hilbert polynomial remain those of the original selector in the stated nonfibred scope.

This is a uniform additive cost, independent of the ambient Picard number or the number of relative flop chambers. It is conditional on finding an eligible small face at each required stage. Faces with $M=0$ consume none of this prime budget and are not included in (11).

## The degree-five conic realization

The [degree-five conic arrangement theorem](degree-five-conic-small-face-arrangement.md) supplies a concrete general class of the rank-two operation. For a smooth rational conic exceptional surface with three simple degenerate fibres, its relative flop chambers are cut out by the affine hyperplanes $\lambda(v_i)=\pm1$. A triple concurrency with three distinct fibre components produces three nodes forming a rank-two circuit, hence exactly the cost-one step in (4). Pairwise intersections alone give two independent nodes and the commuting obstruction above.

The arrangement criterion applies across all relative chambers of that conic contraction, so it also identifies configurations in which this small-face mechanism cannot work. It does not obstruct a direct divisorial smoothing; the latter has a separate deformation-theoretic criterion.

Neither the commuting residual nor the finite chamber count proves a universal Hodge bound. Higher-rank circuits, changes of target, orthogonal transitions and divisorial configurations can still lie outside the stated program.

