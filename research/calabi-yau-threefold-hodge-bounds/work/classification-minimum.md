# Minimum Chern degree for the cyclic Beauville quotient

## Result

For every one of the four smooth Calabi–Yau threefolds obtained from the cyclic free quotients of Beauville's threefold,

\[
\min\{c_2(Y)\cdot H:H\text{ an integral very ample line bundle}\}=18.
\]

The four quotient models are rows 3–6 of [Gleißner–Kotonski, Theorem 1.1, p. 2](https://arxiv.org/pdf/2204.01414). Their fundamental group is $\mathbf Z/3$, and their unique crepant resolutions have nine exceptional planes. Remark 2.5, pp. 4–5, identifies the degree-three étale cover by Beauville's smooth threefold. The minimum assertion is the deduction below.

## Root of the exceptional divisor

Let $X$ be Beauville's threefold, obtained by resolving

\[
E_\zeta^3/\langle\zeta I\rangle.
\]

Write $E_1,\ldots,E_{27}$ for its exceptional planes and $B=\sum_iE_i$. Blowing up the 27 fixed points of the abelian threefold before taking the quotient gives a cyclic degree-three cover of $X$ branched along $B$. The eigensheaf decomposition of this cyclic cover gives a line bundle $M$ with

\[
M^{\otimes3}\simeq\mathcal O_X(B).
\]

The normal bundle of every $E_i$ is $\mathcal O_{\mathbf P^2}(-3)$, so

\[
M|_{E_i}\simeq\mathcal O_{\mathbf P^2}(-1),
\qquad
M^{-1}|_{E_i}\simeq\mathcal O_{\mathbf P^2}(1).
\]

The root $M$ is unique: $X$ is simply connected, so $\operatorname{Pic}(X)$ has no nontrivial torsion line bundles. In particular it has no three-torsion.

## Cyclic descent

For each of the four models there is a free deck action by $C_3=\langle\sigma\rangle$ on $X$, compatible with the contraction and preserving $B$. It follows that

\[
(\sigma^*M)^{\otimes3}\simeq\mathcal O_X(B)\simeq M^{\otimes3},
\]

and uniqueness of the root gives $\sigma^*M\simeq M$.

An invariant line bundle under a cyclic action admits a linearization in this situation. Explicitly, choose an isomorphism $\phi:\sigma^*M\to M$. Its composition around the three powers of $\sigma$ is multiplication by a nonzero constant $c$, since $X$ is connected and projective. Rescaling $\phi$ by a cube root of $c^{-1}$ makes this composition the identity. Thus $M$, and hence $M^{-1}$, has a genuine $C_3$-linearization.

Because the action is free, $M^{-1}$ descends to a line bundle $L$ on $Y=X/C_3$. The exceptional planes form nine free orbits of length three. Each plane maps isomorphically to its image $F_j\subset Y$, and therefore

\[
L|_{F_j}\simeq\mathcal O_{\mathbf P^2}(1)
\qquad (j=1,\ldots,9).
\]

This argument uses the cyclic deck group; invariance alone does not establish descent for the two Heisenberg models, whose deck group is $(\mathbf Z/3)^2$.

## Very ample realization

Let $f:Y\to W$ be the quotient's crepant resolution. Étale locally near each singular point of $W$, this is the resolution

\[
\operatorname{Tot}\mathcal O_{\mathbf P^2}(-3)
\longrightarrow
\mathbf A^3/\boldsymbol\mu_3.
\]

The map to the affine cone together with the projection to $\mathbf P^2$ is a closed embedding into the product. Consequently the line bundle restricting to $\mathcal O_{\mathbf P^2}(1)$ is relatively very ample. Thus $L$ is $f$-very ample, and for any ample line bundle $A$ on $W$,

\[
H_n=L\otimes f^*A^{\otimes n}
\]

is very ample for every sufficiently large $n$.

## Chern calculation and sharpness

Let $\ell_j$ be a line in $F_j$. The complement of the exceptional divisor has a finite étale cover by an open subset of an abelian threefold. Its second Chern class therefore vanishes rationally. Chow localization and $\mathrm{CH}_1(\mathbf P^2)=\mathbf Z[\ell]$ imply that $c_2(Y)$ is a rational combination of the $\ell_j$. Adjunction gives

\[
c_2(Y)\cdot F_j=e(\mathbf P^2)-K_{\mathbf P^2}^2=-6,
\qquad
F_j\cdot\ell_j=-3.
\]

The planes are disjoint, so

\[
c_2(Y)=2\sum_{j=1}^9[\ell_j]
\quad\text{in }\mathrm{CH}_1(Y)_{\mathbf Q}.
\]

For every integral ample line bundle $H$, each $H\cdot\ell_j$ is a positive integer. Hence $c_2(Y)\cdot H\ge18$. For the very ample family above,

\[
c_2(Y)\cdot H_n
=2\sum_{j=1}^9\deg(L|_{\ell_j})
=18.
\]

This proves the exact minimum.

The same argument without cyclic descent gives the exact minimum $54$ on Beauville's simply connected threefold itself. The Klein model is handled separately in [the Klein calculation](klein-chern.md). The second Heisenberg model has the explicit Chern-degree-twelve construction in [the Heisenberg calculation](heisenberg-chern.md), and a separate [equivariant theta-bundle proof](heisenberg-minimum.md) determines its exact minimum as eight. Cyclic descent alone does not prove that result, and the first Heisenberg model's minimum remains unasserted here.
