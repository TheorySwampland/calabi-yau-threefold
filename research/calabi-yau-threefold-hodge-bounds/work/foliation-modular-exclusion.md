# Foliation modular exclusion

## Result

The polydisk Shimura branch of the Loray–Pereira–Touzet classification is excluded in the numerical-dimension-one residual case. The new argument uses the metric on the **tangent bundle of the foliation**, rather than assuming that its transverse projective structure is transverse hyperbolic. Its full proof is below and remains pending independent review.

More generally, the argument proves the following statement.

**Proposition.** Let $X$ be a smooth projective threefold and $\mathcal F$ a saturated codimension-one foliation. Suppose $K_{\mathcal F}$ is nef and $\nu(K_{\mathcal F})=1$. If $\mathcal F$ is a rational pullback of a tautological Riccati foliation associated with a polydisk Shimura modular orbifold, then $\mathcal F$ is either algebraically integrable or a rational pullback of a foliation on a projective surface.

In the residual setting,

$$
K_X\simeq\mathcal O_X,
\qquad
K_{\mathcal F}=N_{\mathcal F}\simeq\mathcal O_X(kD),
\qquad
\nu(D)=1,
\qquad
\kappa(D)=-\infty,
$$

the last two alternatives have already been excluded in [Foliation pullback exclusion](foliation-pullback-exclusion.md). Hence the modular branch is impossible. The new metric proposition itself does not require simple connectedness, the Calabi–Yau condition, or canonical singularities; these hypotheses enter the earlier reduction and surface-pullback exclusion.

This note does not prove that an arbitrary residual foliation is transversely projective. The finite-cover closed-form branch is a separate argument and is not used here.

## Classification input

Write $\mathbb D$ for the unit disk. The third alternative in [Loray–Pereira–Touzet, Theorem D, published p. 267](https://www.numdam.org/item/10.5802/jep.34.pdf) provides a rational map

$$
\Phi:X\dashrightarrow P_\rho
  =\mathcal H\times_\rho\mathbf P^1,
\qquad
\mathcal H=\mathbb D^m/\Gamma,
\qquad
\mathcal F=\Phi^*\mathcal R_\rho.
$$

Here $\mathcal R_\rho$ is the horizontal Riccati foliation. Their proof in Section 8.2, published p. 302, also supplies the base map $\psi=\pi\circ\Phi$. On a dense algebraic open set $U\subset X$, the orbifold map $\psi:U\to\mathcal H$ has a lift from the universal cover of $U$ to $\mathbb D^m$. Its projective transverse monodromy is $\rho\circ\psi_*$.

### Faithful monodromy

The tautological representation is faithful on the effective orbifold group. This is displayed in [LPT, Section 1.1, published p. 265](https://www.numdam.org/item/10.5802/jep.34.pdf), using $\mathrm{SU}(P,\Phi)/\{\pm I\}$ and its embeddings into $\mathrm{PSL}_2(\mathbf C)$.

For completeness, faithfulness under every number-field embedding follows directly from the matrix description. If an embedded arithmetic matrix becomes scalar, injectivity of the field embedding implies that the original off-diagonal entries vanish and its diagonal entries agree. Thus it was scalar before applying the embedding. Such a scalar acts trivially on every disk factor, and disappears from the effective orbifold group. In the determinant-one description it is $\pm I$.

Consequently, a loop with trivial projective transverse monodromy also has trivial monodromy for the lifted base map. There is no undetected finite inertia to produce a fractional pole in the metric argument below.

## Rank reduction

Let $Z$ be the closure of $\Phi(X)$ in a projective compactification of $P_\rho$.

If $\dim Z=1$, the fibres of $X\dashrightarrow Z$ are the leaves of $\mathcal F$, so $\mathcal F$ is algebraically integrable. If $\dim Z=2$, restrict the Riccati distribution to the smooth locus of $Z$ and resolve $Z$. Since the pullback has codimension one, this restriction defines a foliation on the resulting projective surface, from which $\mathcal F$ is rationally pulled back.

It remains to exclude $\dim Z=3$. In that case $d\Phi$ is generically injective. At a point where all maps and foliations are regular,

$$
d\Phi(\mathcal F)\subset T_{\mathcal R_\rho},
\qquad
T_{\mathcal R_\rho}\cap T_{P_\rho/\mathcal H}=0.
$$

Therefore

$$
d\psi|_{\mathcal F}:\mathcal F\longrightarrow\psi^*T_{\mathcal H}
$$

is generically injective and has rank two. Indeed, a vector in its kernel maps under $d\Phi$ to a vector which is both vertical and horizontal, hence zero, and then the generic injectivity of $d\Phi$ applies.

All remaining work concerns this rank-two case.

## Metric on the canonical bundle

Equip $\mathbb D^m$ with the product Poincaré metric

$$
g=\sum_{i=1}^m h_i\,|dz_i|^2,
\qquad
h_i=(1-|z_i|^2)^{-2}.
$$

It is $\Gamma$-invariant. Pulling it back along local lifts of $\psi$, and restricting to $\mathcal F$, defines a Hermitian metric $g_{\mathcal F}$ on the open set where $d\psi|_{\mathcal F}$ is injective.

Let $v_1,v_2$ be a local holomorphic frame of $\mathcal F$, put $a_{ia}=d\psi_i(v_a)$, and let $G=(g_{\mathcal F}(v_a,v_b))_{a,b=1}^2$ be its Gram matrix. Cauchy–Binet gives

$$
\det G
=\sum_{i<j}h_i h_j\,|a_{i1}a_{j2}-a_{i2}a_{j1}|^2.
\tag{1}
$$

Each $\log h_i=-2\log(1-|\psi_i|^2)$ is plurisubharmonic. Equation (1), or the usual log-sum-exponential calculation, shows that

$$
\varphi=\log\det G
\tag{2}
$$

is plurisubharmonic. Where the differential drops rank it extends with value $-\infty$ when necessary. The changes of a holomorphic frame add $\log|\det A|^2$ to $\varphi$, and changes of the disk lift preserve the metric. Thus these are weights of the induced singular metric on

$$
\det\mathcal F^*=K_{\mathcal F},
$$

whose local curvature is $dd^c\varphi\ge0$. We use $d^c$ normalized so that this curvature represents $c_1(K_{\mathcal F})$.

### Positivity in two directions

At a point where $G$ is positive definite, write

$$
p_{ij}
=\frac{h_i h_j|a_{i1}a_{j2}-a_{i2}a_{j1}|^2}{\det G},
\qquad
\sum_{i<j}p_{ij}=1.
$$

The same log-sum calculation gives the lower bound

$$
dd^c\varphi
\ \ge\ \sum_{i<j}p_{ij}
\bigl(dd^c\log h_i+dd^c\log h_j\bigr).
\tag{3}
$$

Terms from differentiating the weights are nonnegative; the formula extends across zero minors by continuity.

For a nonzero $v\in\mathcal F$, the vector $d\psi(v)$ is nonzero. Choose a coordinate $i$ for which its $i$-th component is nonzero. The $i$-th row of $(a_{ia})$ is then nonzero, and, since this matrix has rank two, there is a row $j$ independent of it. Consequently $p_{ij}>0$, and $dd^c\log h_i(v,\bar v)>0$. Equation (3) proves

$$
(dd^c\varphi)|_{\mathcal F}>0.
\tag{4}
$$

In particular, the smooth curvature has rank at least two on a nonempty open set. What remains is to show that it represents the untwisted class $c_1(K_{\mathcal F})$ on all of $X$, with no negative boundary correction.

## Extension across a divisor

Enlarge the deleted set defining $U$ so that its divisorial part is a reduced divisor $B$. At a general point of any component of $B$, choose a small polydisk $V\simeq\Delta\times\Delta^2$, with $B\cap V=\{t=0\}$, such that $\mathcal F$ is regular there. Only a set of codimension at least two is omitted by doing this.

### A transverse divisor has trivial monodromy

Suppose $B$ is not $\mathcal F$-invariant. Shrink $V$ and choose a flow box in which the foliation is $ds=0$ and $B$ is a coordinate hypersurface in the leaf variables. On the universal cover of $V\setminus B$, a developing first integral is constant along the lifted leaves, hence depends only on $s$.

A meridian around $B$ does not change $s$. Its projective monodromy therefore fixes every value in an open set of this nonconstant first integral, and is the identity. Faithfulness of $\rho$ makes the corresponding base monodromy trivial as well.

The base map consequently lifts to a single-valued holomorphic map

$$
V\setminus B\longrightarrow\mathbb D^m.
$$

Each bounded coordinate extends holomorphically through $B$. The extension still has values in the open disk by the maximum principle. On a smaller polydisk its differential and the pulled-back Poincaré metric are bounded. Thus $\varphi$ is locally bounded above and extends plurisubharmonically through a general point of this component of $B$.

### An invariant divisor has bounded tangent metric

Suppose instead that $B$ is $\mathcal F$-invariant. Every holomorphic vector field $v\in\mathcal F$ has the form

$$
v=t\,a(t,y)\frac{\partial}{\partial t}
  +\sum_{j=1}^2 b_j(t,y)\frac{\partial}{\partial y_j}.
\tag{5}
$$

Apply Schwarz–Pick to each coordinate of a lift of $\psi$ from the universal cover of $\Delta^*\times\Delta^2$ to $\mathbb D^m$. On a smaller polydisk, it gives

$$
\|d\psi(v)\|_g^2
\le C\left(
\frac{|v_t|^2}{|t|^2\,|\log|t||^2}
 +\sum_{j=1}^2|v_{y_j}|^2
\right).
\tag{6}
$$

This estimate can also be obtained directly by first varying $t$ with $y$ fixed, using the Poincaré metric of the punctured disk, and then varying each $y_j$ with the other coordinates fixed. The bound is independent of the lift because $\Gamma$ acts isometrically.

Substitution of (5) into (6) bounds the metric norm of every element of a holomorphic local frame of $\mathcal F$. Hadamard's determinant inequality bounds $\det G$ from above. Hence $\varphi=\log\det G$ is locally bounded above and extends plurisubharmonically across this component too.

This argument allows arbitrary monodromy along the invariant divisor. In particular, it does not need a finite ramified cover to remove elliptic inertia, and it allows parabolic cusp monodromy.

## Extension in codimension two

After the preceding step the weights are plurisubharmonic away from an analytic subset of codimension at least two. They extend uniquely over that subset by the removable-singularity theorem for plurisubharmonic functions. A primary reference is [Shiffman, *Extension of positive line bundles and meromorphic maps*, Theorem 3](https://math.jhu.edu/~shiffman/publications/08%20extension%20of%20positive%20line%20bundles%201972.pdf), which applies more generally across sets of zero $(2n-2)$-dimensional Hausdorff measure.

One may also see the local boundedness needed here using a Hartogs figure: choose a coordinate projection whose generic one-dimensional fibres miss the codimension-two set, and whose fixed boundary circles avoid it. The submean inequality bounds the weight by its bound on those circles. Upper semicontinuity gives the same bound on the remaining points of its domain, and bounded-above plurisubharmonic extension applies.

Since $K_{\mathcal F}$ is a line bundle on the smooth threefold, the local transition functions already extend. Uniqueness of the extension preserves their transformation rule. We obtain a global closed positive current

$$
T\in c_1(K_{\mathcal F})
\tag{7}
$$

whose smooth restriction has rank at least two on the open set in (4). No modification of $X$, change in $K_X$, or twisting by the polar divisor has occurred.

## Numerical contradiction

Let $\omega$ be a Kähler form. For a nef class $\alpha$ and every closed positive current $T\in\alpha$, [Boucksom, *On the volume of a line bundle*, arXiv version, Lemma 4.4](https://arxiv.org/pdf/math/0201031) proves

$$
\int_X T_{\mathrm{ac}}^j\wedge\omega^{n-j}
\le \int_X\alpha^j\wedge\omega^{n-j},
\qquad 0\le j\le n.
\tag{8}
$$

Here the left-hand product is the pointwise product of the absolutely continuous part. Apply (8) with $n=3$, $j=2$, and $\alpha=c_1(K_{\mathcal F})$. Nefness and numerical dimension one give

$$
\int_X T_{\mathrm{ac}}^2\wedge\omega
\le K_{\mathcal F}^2\cdot[\omega]=0.
$$

But (4) makes $T^2\wedge\omega$ strictly positive on a nonempty open set. This is a contradiction. Therefore $\dim\Phi(X)=3$ is impossible and the proposition follows.

## Scope

The argument resolves the orbifold and polar-extension issue for this branch by using three specific facts together: the tautological representation is faithful; every boundary divisor with nontrivial projective monodromy is invariant; and the full-dimensional Riccati pullback immerses the rank-two tangent foliation into the polydisk tangent bundle. Negative curvature then yields a globally positive current in the foliated canonical class with too much smooth rank.

It is unnecessary to infer that the original foliation is transversely hyperbolic, to invoke Campana specialness of a compactification, or to make a finite cover of the threefold. Those shortcuts would require additional boundary control. Here the invariant-divisor estimate supplies that control directly.

Combining this note with the surface-pullback exclusion and [Closed form cover exclusion](closed-form-cover-exclusion.md) excludes every alternative of LPT Theorem D. Hence the residual foliation admits no singular transversely projective structure, including one with a polar divisor. This does not prove that an arbitrary residual foliation has such a structure; that existence implication remains missing.

[Transverse Schwarzian obstruction](transverse-schwarzian-obstruction.md) locates the remaining existence problem in the Schwarzian class on the regular locus. It proves that an ordinary splitting, also with a sufficiently small invariant polar divisor, would automatically be basic and produce the excluded structure. Negative-twist cohomology on \(X\) does not itself give that splitting: even a linear canonical Kupka germ has a nonzero local-cohomology obstruction.
