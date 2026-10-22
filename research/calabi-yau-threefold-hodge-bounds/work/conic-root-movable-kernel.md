# Movability and fibration from a conic-root matrix

Date: 2026-10-22. Status: new deduction from the threefold log minimal model program and the intrinsic positive-genus ruling of an SQM-conic surface, pending independent mathematical review. This extends the actual affine-pair result in [wilson-affine-pair-fibration.md](wilson-affine-pair-fibration.md) to arbitrary finite root configurations. Initial effectivity makes ordinary threefold log abundance sufficient; the accepted numerical-semiampleness input is not needed here.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, and let $E_1,\ldots,E_m$ be distinct actual big Wilson roots: prime SQM-conic fibration surfaces over curves of positive genus. Let $\ell_i$ be their intrinsic whole general fibre classes. Set

$$
K_I=\sum_{i=1}^{m}\mathbf R_{\ge0}[E_i],
\qquad
A_{ij}=-E_j\cdot\ell_i.
\tag{1}
$$

Thus $A_{ii}=2$, its off-diagonal entries are nonpositive integers, and $A_{ij}=0$ if and only if $A_{ji}=0$. The $E_i$ need not be linearly independent, and they need not be contractible on one common smooth model.

There is an exact description of the part of the closed movable cone supported by these roots:

$$
\boxed{
\overline{\operatorname{Mov}}^1(X)\cap K_I
=K_I\cap\bigcap_{i=1}^{m}\{D:D\cdot\ell_i\ge0\}
=\left\{\sum_i d_iE_i:d_i\ge0,\ Ad\le0\right\}.}
\tag{2}
$$

Every rational class in this cone reaches a nef and semiample transform by finitely many smooth projective flops.

More strongly, suppose a nonzero rational vector $d\ge0$ satisfies

$$
Ad=0.
\tag{3}
$$

After clearing denominators, the effective integral divisor

$$
D=\sum_i d_iE_i
$$

is nonzero, closed movable and nonbig on $X$. Its nef transform defines a proper fibration over a curve or surface. Consequently every threefold admitting an actual finite root configuration with a nonnegative rational kernel as in (3) belongs to the uniformly Hodge-bounded fibred birational class.

It is enough to impose (3) on the support of $d$. Equivalently, one may discard every index with $d_i=0$ and seek a strictly positive kernel vector for the smaller actual root configuration.

## Ruling under a flop

The required geometric input is [Lutz, Lemma 3.8](https://arxiv.org/html/2410.05949v3#S3.SS3). The positive-genus base and the class $\ell_i$ are intrinsic to the SQM-conic surface. Any smooth flop model carries the transformed prime and its same covering fibre class under the numerical identification. A general whole fibre avoids the finitely many rational curves involved in a fixed finite flop sequence. In the reducible-fibre case the whole cycle is used.

In particular, if a transformed $E_i$ is the exceptional prime of a primitive type-III contraction, the contraction uses this same ruling and fibre ray. If it is contracted to a point, every curve in $E_i$, including a general ruling fibre, is contracted.

These are actual geometric statements about surfaces and their covering curves. An arbitrary integral matrix with the signs in (1) does not supply them.

## A small minimal model program

Take an effective rational divisor

$$
D=\sum_i d_iE_i,\qquad d_i>0,
$$

and suppose $D\cdot\ell_i\ge0$ for every component of its support. Choose a positive rational $\varepsilon$ sufficiently small that $(X,\varepsilon D)$ is klt. Run a threefold log minimal model program for this pair. Its log canonical divisor is $\varepsilon D$, which is pseudoeffective, so the program terminates in a minimal model rather than a Mori fibre space. This is the same effective-divisor MMP input used in [Lutz, Proposition 3.11](https://arxiv.org/html/2410.05949v3#S3.SS3).

We show inductively that every step is small. Assume the earlier steps were flops, so the current model is smooth and the transformed primes retain the intrinsic fibre classes. A $D$-negative divisorial contraction has an exceptional prime $P$ covered by contracted $D$-negative curves. Such curves must lie in $\operatorname{Supp}D$, because an effective Cartier divisor has nonnegative degree on a curve outside its support. Hence $P$ is one of the transformed $E_i$.

If the contraction is type II, its relative Picard number is one and every curve in $E_i$ is contracted. The positive effective cycle $\ell_i$ then belongs to that same negative ray, contradicting $D\cdot\ell_i\ge0$.

If it is type III, the ruling observation above identifies its fibre ray with $\mathbf R_{\ge0}\ell_i$. This gives the same contradiction. These are the two divisorial possibilities for a smooth Calabi–Yau threefold. Thus a negative divisorial step cannot occur.

Every remaining birational step is a $K$-trivial small flop. The smooth threefold flop result used throughout this unit retains smoothness; see [bounded-birational-cy-model.md](bounded-birational-cy-model.md#smoothness-of-the-required-representative). Termination therefore yields a smooth projective flop model $X'$ on which the effective transform $D'$ is nef.

An effective rational nef divisor on a Calabi–Yau threefold is semiample by ordinary threefold log abundance. One explicit statement is [Lazić–Oguiso–Peternell, Proposition 2.2(i)](https://arxiv.org/html/1601.01273#S2): a nef Cartier divisor which is not semiample has no sections in any positive multiple. Apply its contrapositive after clearing the denominator of $D'$.

Strict transform across flops preserves complete section spaces and prime divisors. Thus a multiple of the original $D$ has no fixed prime divisor, proving $D\in\overline{\operatorname{Mov}}^1(X)$. This establishes the nontrivial inclusion in (2) for rational classes.

The opposite inclusion follows by intersecting a movable divisor with the curves covering each $E_i$, and then taking limits. Finally, the cone of coefficient vectors $d\ge0$, $Ad\le0$ is rational polyhedral. Its rational points are dense, so the rational result and closedness prove (2) for real classes as well. This also handles numerical dependences among the roots.

## A kernel gives zero volume

Suppose now that $d_i>0$ and $Ad=0$. On the nef model just constructed,

$$
D'\cdot\ell_i=0
\qquad\text{for every }i.
\tag{4}
$$

The surface $E_i'$ is covered by these ruling fibres. Pull $D'|_{E_i'}$ to a resolution of the surface. This pullback is nef and has degree zero on a covering family of curves. If the whole general fibre is reducible, nefness and (4) give degree zero on each component, so the same argument applies to a covering component family. The pullback cannot be big: a Kodaira decomposition into an ample rational divisor and an effective rational divisor would give positive degree on a general member of that family. Hence

$$
(D')^2E_i'=0.
\tag{5}
$$

Since the same effective divisor has support precisely these primes,

$$
(D')^3
=\sum_i d_i(D')^2E_i'=0.
\tag{6}
$$

Therefore $D'$ is nonbig, and flop invariance gives $\operatorname{vol}_X(D)=0$. It is nonzero because a nonzero effective divisor has positive intersection with the square of an ample divisor. Its semiample morphism, followed by Stein factorization, has base dimension one or two. This proves the fibration assertion and the uniform Hodge conclusion, using [geometric-reduction.md](geometric-reduction.md#fibration-reduction).

There is also a useful birational interpretation of the zero-volume step. If that semiample map were birational, (4) would contract every prime in the support of $D'$. A nonzero effective exceptional divisor cannot be relatively nef by the negativity lemma. Formula (6) proves the same exclusion directly and does not require any description of the singular target.

## A spectral matrix criterion

Write $B=2I-A$, so $B$ is a nonnegative integral matrix with zero diagonal and symmetric zero pattern. Suppose its support graph is connected, and let $r(B)$ denote its Perron spectral radius. The actual root-supported movable cone has the following trichotomy.

* If $r(B)<2$, the cone in (2) is zero. Indeed, a positive left Perron vector $v$ would give $r(B)v^Td\ge2v^Td$ from $Bd\ge2d$, impossible for nonzero $d\ge0$.
* If $r(B)=2$, the Perron vector is strictly positive and can be chosen rational, since it spans the kernel of the integral matrix $B-2I$ and the Perron eigenvalue is simple. Clearing denominators gives (3), and therefore an actual fibration.
* If $r(B)>2$, a positive Perron vector satisfies $Bd>2d$. This strict inequality persists near it, so a positive rational vector with the same property exists. After clearing denominators, (2) supplies an explicit effective integral movable divisor. This argument does not bound its volume or force it to be nonbig.

For a disconnected support graph, apply the statement to each connected component. In particular, any component with spectral radius exactly two gives the fibration conclusion.

For two roots with cross-intersection numbers $a,b$, the matrix is

$$
B=\begin{pmatrix}0&a\\b&0\end{pmatrix},\qquad r(B)=\sqrt{ab}.
\tag{7}
$$

Thus the new kernel criterion recovers the affine-pair threshold $ab=4$, and extends it to any finite configuration with a positive kernel. No affine-Dynkin classification, symmetrizability assumption, Weyl translation, or generic deformation is required for this extension.

## Remaining rank production

Outside the fibred birational class, no actual finite conic-root configuration has a nonzero nonnegative kernel. In a connected configuration its Perron radius is therefore strictly below or strictly above two. The former sector contributes no positive root-supported movable class; the latter supplies movable divisors whose volume must be positive in the nonfibred residual.

This is an exact geometric reduction to finite intersection data, not a claim that high Picard rank forces the critical eigenvalue. Neither the number of roots nor the rank of their numerical span has been bounded. The strict $r(B)>2$ sector still needs a uniform volume or Chern selector, or another fibration mechanism. The piecewise volume function of the big Wilson action cannot be replaced by the fixed-model cubic there.

For every intrinsic-genus-at-least-two root, [positive-genus-rank-reduction.md](positive-genus-rank-reduction.md) bypasses that budget problem by producing a small transition with Picard rank one lower and Hodge sum no smaller. Genus-one roots qualify only when non-quasi-ruled on an actual contraction model. Iteration terminates in the saturation-wide class $\mathcal R$ specified there, while the remaining elliptic big-group configurations are not automatically eliminated.

For the distinct finite-small-Wilson sector, [finite-small-wilson-contraction.md](finite-small-wilson-contraction.md) supplies a simultaneous semismall contraction and exact intersection-Hodge accounting. Its elliptic roots contribute equally to $h^{1,1}$ and $h^{2,1}$, with no positive Euler or linear $c_2$ charge. That reduction and the matrix criterion here identify different geometric quantities that an absolute rank argument would still have to control.
