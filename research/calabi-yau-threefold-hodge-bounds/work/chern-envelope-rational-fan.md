# A Chern envelope and an actual nef fan

Date: 2026-10-22. Scope update: 2026-10-27. Status: deductions from the accepted smooth rational movable termination theorem, real negative-flop production and the nonnegative Chern pairing on the common movable cone. The envelope and finite actual nef covers use no prime Chern floor and survive the Type III source correction. The negative-prime follow-up at the end retains the corrected endpoint hypothesis. The result does not bound fan complexity uniformly or cover a wholly irrational boundary.

## Result

Fix a smooth strict projective Calabi–Yau threefold $X$. Write

$$
\Gamma=N^1(X)_{\mathbf Z},\qquad
V=\Gamma\otimes\mathbf R,\qquad
\mathcal C=\overline{\operatorname{Mov}}^1(X).
$$

The lattice is taken modulo torsion. For every marked smooth projective flop model $X_j$, let

$$
c_j(D)=c_2(X_j)D_j,
\qquad \mathcal N_j=\operatorname{Nef}(X_j).
$$

Define a function on the full **real closed movable cone** by

$$
\boxed{\kappa(D)=\inf_j c_j(D).}
\tag{1}
$$

Then $\kappa$ is finite, nonnegative, concave and homogeneous of degree one, and

$$
\boxed{\kappa(D)=c_j(D)\quad\Longleftrightarrow\quad D\in\mathcal N_j.}
\tag{2}
$$

In particular, the Chern functional alone determines its marked nef cone. Every rational $D\in\mathcal C$ attains the infimum; a general real class is not assumed to do so.

For every rational polyhedral cone

$$
K=\sum_{a=1}^s\mathbf R_{\ge0}v_a\subset\mathcal C,
\qquad v_a\in\Gamma,
\tag{3}
$$

there are finitely many actual marked smooth flop models $X_{j_1},\ldots,X_{j_r}$ such that

$$
\boxed{
\kappa|_K=\min_{1\le i\le r}c_{j_i}|_K,
\qquad
K=\bigcup_{i=1}^r(K\cap\mathcal N_{j_i}).}
\tag{4}
$$

The cones $K\cap\mathcal N_{j_i}$ are rational polyhedral and give a finite rational fan after including their faces and discarding repetition. Thus **every real point of $K$, including a nonbig point, has a nef trace on one of finitely many models**. This controls small nef chambers, rather than only divisorial negative parts.

If $K$ is lower dimensional, (4) does not imply that only finitely many models have nef cones containing a face of $K$. Infinitely many $K$-trivial flops can be invisible on its span. The assertion is a finite cover by actual nef traces. For a full-dimensional $K$, there are only finitely many marked models whose ample cones meet $K$.

## Accepted input and endpoint interpretation

[small-wall-nef-trace-production.md](small-wall-nef-trace-production.md) proves the following in the smooth projective scope used here.

* Every rational closed movable divisor reaches a nef model after finitely many strictly negative flops.
* Every $c_j$ is an integral linear form nonnegative on the common real cone $\mathcal C$.
* Every real nonnef class in $\mathcal C$ has a strictly negative primitive small flop.
* At such a flop, $\Delta c=2N\eta$, where $N$ is a positive integer and $\eta$ is the oriented primitive integral curve functional. Thus the Chern evaluation strictly decreases in a negative direction.

The endpoint Chern function on the big movable cone was already recorded in [chern-movable-escape.md](chern-movable-escape.md), there under an ordinary-flop hypothesis. The general smooth flop formula above gives the same lower-envelope description without that restriction. The new point here is the exact equality locus on the full real closed cone and its finite rational-fan consequence.

For a rational big movable divisor $D$, the endpoint value also has a section-theoretic interpretation. After clearing denominators, suppose $D$ is integral and becomes nef on $Y$. Nef-and-big vanishing and Riemann–Roch give

$$
\kappa(D)=c_2(Y)D_Y
=12h^0(X,\mathcal O_X(D))-2\operatorname{vol}(D).
\tag{5}
$$

The section spaces and volume are unchanged across the flops. This verifies endpoint independence in the big case directly. In particular, both volume and $\kappa$ are invariant under birational self-maps acting on integral big movable classes. The proof of (2) below also covers real and nonbig classes without requiring a Hilbert-polynomial interpretation there.

## The exact Chern equality locus

Nonnegativity of every $c_j$ gives

$$
0\le\kappa(D)\le c_0(D)<\infty
\qquad(D\in\mathcal C).
$$

The infimum of linear forms is concave and homogeneous, giving the first assertions about $\kappa$.

First suppose that $D$ is ample and rational on $X_j$. Starting from any marked model $X_k$, run a strictly $D$-negative program to a nef endpoint. The endpoint is the marked $X_j$: the common section ring of $D$ gives a projective small birational morphism to $X_j$, and the smooth target admits no nontrivial projective small birational morphism. This last fact and the ample-endpoint argument are detailed in [volume-jet-small-chamber-bound.md](volume-jet-small-chamber-bound.md). Chern descent therefore gives

$$
c_k(D)\ge c_j(D).
\tag{6}
$$

Every real nef divisor on $X_j$ is a limit of rational ample divisors there. Taking limits in the linear inequality (6), for each fixed $k$, shows that (6) holds for every real $D\in\mathcal N_j$. Taking the infimum over $k$ proves $\kappa(D)=c_j(D)$ on $\mathcal N_j$.

Conversely, let $D\in\mathcal C$ be nonnef on $X_j$. The accepted real negative-flop argument supplies a smooth flop to a model $X_{j'}$ with $D\eta<0$. Its formula gives

$$
\kappa(D)\le c_{j'}(D)
=c_j(D)+2N(D\eta)<c_j(D).
\tag{7}
$$

This proves (2). It also shows that an infimum attained by any model is automatically a genuine nef trace. Rational termination supplies attainment for rational classes; no real termination theorem has been smuggled into the definition.

Equal Chern functionals now give equal marked nef cones by (2). Equal marked nef cones give the same marked model up to isomorphism, by taking a rational divisor in their common ample interior and recovering both models from its section ring. Thus $c_j$ distinguishes the marked models as well as their cones.

Birational self-maps permute these marked models by changing the marking. Taking the infimum over the same permuted collection in (1) shows that $\kappa$ is birationally invariant on the full real cone, including its nonbig boundary.

## Dickson finiteness on a rational cone

For each marked model associate the nonnegative integral vector

$$
w_j=(c_j(v_1),\ldots,c_j(v_s))\in\mathbf Z_{\ge0}^{s}.
\tag{8}
$$

Dickson's lemma gives finitely many componentwise-minimal vectors in this set, and every $w_j$ dominates one of them. One elementary formulation of the lemma is that every infinite sequence in $\mathbf Z_{\ge0}^s$ has an earlier term componentwise at most a later term: successively pass to an infinite nondecreasing subsequence in each coordinate. This excludes an infinite antichain. A vector dominates a minimal member because its coordinatewise lower box is finite.

Choose one actual model $X_{j_i}$ for each minimal vector. If $D=\sum_at_av_a$ with $t_a\ge0$, componentwise dominance gives

$$
c_{j_i}(D)\le c_j(D)
$$

whenever $w_{j_i}\le w_j$. Therefore

$$
\kappa(D)=\min_i c_{j_i}(D)
\qquad(D\in K).
\tag{9}
$$

The equality locus (2) proves the cover in (4). More explicitly,

$$
K\cap\mathcal N_{j_i}
=\{D\in K:c_{j_i}(D)\le c_{j_\ell}(D)\text{ for all }\ell\}.
\tag{10}
$$

These are rational polyhedral cones. Their pairwise intersections are supporting equality faces, so including all faces gives the asserted fan. If two chosen forms restrict equally to $K$, choose either representative for their common cell.

When $K$ is full dimensional, an ample cone meeting $K$ also meets its interior. The finite cover then forces a full-dimensional intersection with one of the selected nef cones; distinct marked models have disjoint ample interiors. Hence every such marked model is among the finite list. For a lower-dimensional $K$, the final argument is unavailable, which is why (4) is stated as a cover rather than a count of all models touching it.

## A finite generator procedure

The proof can be expressed as an adaptive finite procedure using the accepted rational nef programs. It requires the usual geometric operations of testing nefness and running a negative program; it is not asserted to be an effective software algorithm from numerical lattice data alone.

Start with any finite nonempty list of actual models and their Chern forms. Their lower envelope subdivides $K$ into rational polyhedral cells as in the right side of (10).

1. For every cell assigned to a form $c_i$, inspect its finitely many integral extreme-ray generators on $X_i$.
2. If all these generators are nef on the assigned models, convexity puts every cell in its assigned nef cone. The finite cover is complete.
3. Otherwise choose a nonnef generator $r$ of a cell assigned to $c_i$. Run its strictly negative rational program to a nef model $X_j$. Its Chern evaluation satisfies $c_j(r)<c_i(r)$, and $c_i(r)$ is the current minimum of all forms at $r$. Add $X_j$ to the list and recompute the finite subdivision.

This process cannot add infinitely many models. The new vector $w_j$ in (8) is never componentwise at least an earlier recorded vector: such a vector would have evaluation at most $c_j(r)$, contradicting the strict improvement over the current minimum. An infinite sequence of additions would therefore contradict Dickson's lemma.

The argument gives finite termination of this cone-cover procedure, not a uniform bound on its number of additions. The coefficient sizes of new generators and the minimal antichain in (8) remain model dependent. In particular, finite termination does not supply the absolute Chern budget needed for Hodge selection.

## A scalar regularity criterion

The equality locus gives a shorter chamber-count bound than the cubic-tensor route. Fix an integral ample $H$ on the original model, an integral basis $e_a$, and an integer $m$ with $mH\pm e_a$ ample there. For every model with $c_j(H)\le B$, nonnegativity on $\mathcal C$ gives

$$
|c_j(e_a)|\le mB.
$$

Since the coordinates are integral and the Chern functional determines the cone,

$$
\boxed{
\#\{\mathcal N_j:c_j(H)\le B\}
\le(2\lfloor mB\rfloor+1)^\rho.}
\tag{11}
$$

This is a count on the fixed birational class. The quantitative bound for the cubic tensors themselves remains the one in [volume-jet-small-chamber-bound.md](volume-jet-small-chamber-bound.md).

For an open convex neighbourhood $U$ meeting the interior of $\mathcal C$, the following are equivalent.

* Only finitely many marked ample cones meet $U$.
* The function $\kappa$ is Lipschitz on $U\cap\mathcal C$.
* The volume Hessian is uniformly Lipschitz on $U\cap\operatorname{int}(\mathcal C)$.

For the first two conditions, a Lipschitz constant bounds every gradient $c_j$ on a chamber interior meeting $U$. The integral lattice then leaves only finitely many such forms, and (2) identifies the chambers. Conversely, finitely many chambers cover the interior locally; approximation and their closedness cover $U\cap\mathcal C$, so $\kappa$ is a finite minimum of linear forms there. The equivalence with the Hessian condition is the theorem of the cited volume-jet note.

Thus the small-chamber regularity obstruction is already visible in a scalar concave function of degree one. In the actual rank-two infinite-birational-automorphism class, [hyperbolic-chern-envelope.md](hyperbolic-chern-envelope.md) gives a square-root boundary profile for $\kappa$, alongside the degree-three volume profile. These functions have different orders of homogeneity, but both detect the same infinite chamber accumulation.

## A conditional fundamental-domain reduction

Suppose a rational polyhedral cone $\Pi\subset\mathcal C$ has birational translates covering all integral movable classes. Applying (4) to $\Pi$ gives a finite list of actual nef models for the fundamental-domain calculation. On each resulting rational polyhedral cell, the integral semigroup is finitely generated, and both $\kappa$ and the corresponding cubic are the actual linear and cubic forms of its nef model. This gives finitely many geometric pieces on which to seek the required integral class; it supplies no absolute bound for their Hilbert-basis degrees.

If moreover $\kappa$ is positive at every nonzero rational generator of $\Pi$, then for every fixed $B$ there are only finitely many birational orbits of integral movable classes satisfying $\kappa(D)\le B$. Indeed, concavity and homogeneity give

$$
\kappa\!\left(\sum_at_av_a\right)
\ge\sum_at_a\kappa(v_a),\qquad t_a\ge0.
\tag{12}
$$

The positive generator values make the sublevel set in $\Pi$ bounded; it contains finitely many lattice points. Birational invariance of $\kappa$ then gives the assertion. In the high-rank nonfibred residual where no big Chern-null nef trace is possible, the generator positivity follows from the accepted results recorded in [integral-movable-chern-selection.md](integral-movable-chern-selection.md). Existence of such a fundamental domain is an additional hypothesis.

[minimal-chern-section-reduction.md](minimal-chern-section-reduction.md) adds uniform branches for an actual global positive $\kappa$-minimizer in the nonfibred residual with $\rho>36$. On its nef endpoint $L$, one section gives $L^3\le5$, while a complete pencil without fixed divisors gives $L^3\le11$. With at least two sections, a nonzero fixed part must contain an actual negative-Chern prime. Its value is restricted to $-6$, $-4$ or $-2$ only when the corrected Chern-floor hypothesis holds for that prime.

The further [complete-map bound](nef-big-pencil-map-bound.md) gives a fibred model or $L^3\le53$ for surface image with a smooth general section, and $L^3\le119$ for generically finite degree at least seven. Under its stated primitive-endpoint hypothesis, the [negative-prime short path](negative-chern-prime-short-path.md) gives four possible numerical triples and at most two flops, with nef-minimizer transport except for its explicit nonnormal cube-one step. Its exclusion of a single-supported already primitive type-II fixed part of degree seven or eight is independent of the unrestricted Type III floor. Singular general sections, map degree at most six, the remaining fixed-prime configurations and uncovered vertically nonnormal endpoints still require a uniform argument.

The new rational fan therefore improves the available control from divisorial repair to actual small nef models, including real points on rationally generated nonbig faces. It does not turn an entirely irrational movable boundary into a rational polyhedral cone. Nor does finite reduction inside a fixed class bound the intrinsic integral Chern minimum across different threefolds. The actual dynamical obstruction and the remaining sign-constrained selection cost are made explicit in [hyperbolic-chern-envelope.md](hyperbolic-chern-envelope.md).
