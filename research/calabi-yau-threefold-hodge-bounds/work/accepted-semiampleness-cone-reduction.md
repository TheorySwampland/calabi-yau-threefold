# Accepted semiampleness and the nef-cone alternative

Date: 2026-10-22; scope corrected 2026-10-27. Status: a consequence of the accepted numerical-semiampleness input, conditional on the stated finiteness of primitive divisorial contractions, pending independent review. The unrestricted Type III finiteness argument has an uncovered vertically nonnormal branch, as recorded in [the corrected contraction theorem](infinite-contraction-fibration.md). The arithmetic-density and finite-hyperplane arguments remain in their stated scope. This note does not prove the unrestricted Hodge bound.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, and suppose that $X$ admits no proper algebraic fibration. Write

$$
V=N^1(X)_{\mathbf R},\qquad C=\operatorname{Nef}(X),\qquad F(D)=D^3.
$$

Assume additionally that this fixed $X$ has only finitely many primitive Type III contractions. Together with the retained Type II finiteness input, this gives finitely many primitive divisorial walls. A sufficient hypothesis is the linear negative-cube growth condition in [the corrected infinite-contraction theorem](infinite-contraction-fibration.md); its covered normal, specified semismooth conic and exact Brown–Wemyss-germ families satisfy that condition. The hypotheses of this paragraph apply to the equivalence, the small-wall accumulation statement and their high-rank consequences below.

Under the accepted numerical-semiampleness theorem, if $\rho(X)\ge19$, the following three conditions are equivalent.

1. There are only finitely many primitive small extremal contractions on this fixed $X$.
2. The cone $C$ is rational polyhedral.
3. Every nonzero real nef class on $X$ is big.

More precisely, if $0\ne\alpha\in C$ and $\alpha^3=0$, then every neighbourhood of its ray meets infinitely many distinct walls of primitive small contractions. Such a ray is necessarily irrational. Neither $c_2(X)\alpha>0$ nor any global strict positivity of $c_2(X)$ is needed.

The conclusion and its finite-small-contraction equivalence do not require positive Chern pairing, but do require the divisorial-finiteness hypothesis above. In that scope, the consequence

$$
\rho(X)>40\quad\text{and no small contraction}
\quad\Longrightarrow\quad X\text{ admits a proper fibration}
\tag{1}
$$

was already obtained in [chern-null-paired-elimination.md](chern-null-paired-elimination.md). The accepted input gives a substantially shorter route to that previously recorded result.

## Accepted input

The secondary-authority paper [Numerical Semiampleness of Nef Adjoint Divisors, introduction, Theorem 1.1 and Corollary 1.2](../input/openai/numerical-semiampleness/sections/introduction.tex) is the 2026-10-03 version at commit `1581d4cbdd69a0faf34b2089614fe2a814316a6a`, as fixed in [input/README.md](../input/README.md). It states that on a projective klt $\mathbf Q$-pair $(Y,B)$ with $K_Y+B\equiv0$, every nef $\mathbf Q$-Cartier divisor is numerically equivalent to a semiample $\mathbf Q$-Cartier divisor on $Y$ itself.

Applied to $(X,0)$, it gives the exact implication

$$
0\ne[D]\in N^1(X)_{\mathbf Q},\quad D\text{ nef},\quad D^3=0
\quad\Longrightarrow\quad X\text{ admits a proper fibration}.
\tag{2}
$$

Indeed, take a semiample $L\equiv D$. The image of a sufficiently divisible basepoint-free multiple of $L$ has dimension $\nu(L)=\nu(D)\in\{1,2\}$. Its Stein factorization is the required projective morphism with connected fibres. The inequality $\nu(D)>0$ follows from $D\not\equiv0$ and nefness. This argument needs only a semiample numerical representative; upgrading the original $D$ to actual semiampleness is unnecessary for the cone reduction.

Consequently, throughout this note,

$$
C\cap\{F=0\}\cap N^1(X)_{\mathbf Q}=\{0\}.
\tag{3}
$$

This excludes rational classes only. The accepted theorem has a rational nef summand and does not directly assert semiampleness, rationality, or an algebraic morphism for an irrational nef class.

## Existing geometric input

The following deductions are used in their existing scope.

* [high-rank-cubic-boundary.md](high-rank-cubic-boundary.md) proves that, for $\rho\ge19$, rational zeros of the actual intersection cubic are dense near every nonzero smooth real zero. The argument includes a geometrically reducible cubic, and its nonconicality comes from Hodge index. Its primary arithmetic source is [Swarbrick Jones, Theorem A](https://msp.org/ant/2013/7-6/ant-v7-n6-p03-p.pdf).
* The same note records local rational polyhedrality of the nef cone away from $F=0$, contractibility of big nef faces, and a local face lemma producing a rational nef null class whenever $C$ is locally rational polyhedral at a nonzero null class. The geometric source is [Nikulin–Shokurov, version 2, §4.1](https://arxiv.org/pdf/alg-geom/9401010v2).
* [infinite-contraction-fibration.md](infinite-contraction-fibration.md) proves the required Type III finiteness under its linear negative-cube growth hypothesis. Without such a covering hypothesis, an infinite family of vertically nonnormal divisors with unbounded negative-cube ratio remains open. The present theorem assumes the needed finiteness explicitly; the Type II input remains unchanged.

The two appearances of positive Chern pairing in the earlier wall-accumulation argument only guaranteed semiampleness of a rational nef null class. Implication (2) now supplies that conclusion everywhere, including the entire Chern-null face.

## Local accumulation

Assume $\rho\ge19$ and choose $0\ne\alpha\in C$ with $F(\alpha)=0$. Work in a small neighbourhood of a nonzero representative of the ray. The proof has two steps.

First, the big nef boundary points are dense in the local boundary $\partial C$. Otherwise there is a relatively open boundary patch contained in $F=0$. As established in [high-rank-cubic-boundary.md](high-rank-cubic-boundary.md), the intersection cubic is reduced in this rank range, its singular locus has dimension at most $\rho-2$, and the boundary of a full-dimensional convex cone is locally a hypersurface. The patch therefore contains a smooth point of $F=0$. Near that point it is relatively open in the smooth real cubic hypersurface. Arithmetic density gives a nonzero rational point in this nef patch, contradicting (3).

Second, suppose only finitely many primitive birational walls meet a sufficiently small neighbourhood of $\alpha$. Each nearby big nef boundary point lies in one of their rational supporting hyperplanes. Density places the whole local boundary in this finite union. The finite-hyperplane convexity argument of [chern-null-polyhedral-reduction.md](chern-null-polyhedral-reduction.md) then makes $C$ locally rational polyhedral there. The local face lemma supplies a nonzero rational $\beta\in C$ with $\beta^3=0$, again contradicting (3).

Thus every such neighbourhood meets infinitely many primitive birational walls. By the added hypothesis, only finitely many on this fixed $X$ are divisorial, so infinitely many are small. Without that hypothesis, this proof gives birational-wall accumulation without identifying infinitely many of those walls as small. The statement applies also when $\alpha$ itself is a singular point of the projective intersection cubic: a smooth point is needed only in a hypothetical open boundary patch, not at the selected ray.

## Equivalence

Condition 1 implies condition 3 by the local accumulation result: a nonzero nonbig nef class would force infinitely many small walls.

Condition 2 implies condition 3 without a rank restriction. Write a nonzero $D\in C$ as a nonnegative linear combination of finitely many rational nef ray generators. By (3), every nonzero generator has positive cube. At least one coefficient is positive, and every mixed intersection of nef classes is nonnegative, so $D^3>0$.

Condition 3 implies condition 2, also without a rank restriction. Choose an ample class $H$ and the compact section

$$
S=C\cap\{D:H^2D=1\}.
$$

The section is compact because $H^2D$ is strictly positive on the nonzero nef cone. Every boundary point of $S$ is big under condition 3, hence has a neighbourhood with a rational polyhedral description. Compactness supplies finitely many such neighbourhoods. All supporting inequalities appearing in them are rational, and their intersection is $C$: a segment from an ample point to any alleged extra point would first leave $C$ through one of these locally described boundary patches. Thus $C$ is rational polyhedral.

Finally, condition 2 implies condition 1 because a rational polyhedral nef cone has finitely many facets, and every primitive small contraction determines one of those supporting facets. This completes the equivalence.

When the conditions hold, every facet has a rational big class in its relative interior and therefore defines a primitive birational contraction. If $f_1,\ldots,f_r$ are their extremal curve classes, the exact cone description is

$$
C=\{D:Df_j\ge0\ \text{for all }j\},\qquad
\overline{\operatorname{NE}}(X)=\sum_{j=1}^r\mathbf R_{\ge0}f_j.
\tag{4}
$$

In particular, no additional formal inequality $c_2(X)D\ge0$ is needed to close the finite cone. This simplifies the earlier description with an additional Chern halfspace.

## High Picard number

If $\rho>40$ and no small contraction exists, condition 1 holds. The equivalence gives positive cube for every nonzero real nef class. This contradicts the real nef-null alternative in [Nikulin–Shokurov, version 2, Theorem 0.1](https://arxiv.org/pdf/alg-geom/9401010v2#page=2), and proves (1). The threshold here is the revised PDF's $40$, not the earlier $93$ retained on the abstract landing page.

More generally, every nonfibred $X$ with $\rho>40$ satisfying the divisorial-finiteness hypothesis belongs to exactly one of the following alternatives.

* Its nef cone is rational polyhedral, every nonzero real nef class is big, and it has a finite nonempty collection of primitive small contractions.
* Its nef cone is not rational polyhedral, it has at least one nonzero real nef null class, and every neighbourhood of every such ray meets infinitely many primitive small walls.

The nonemptiness of the finite collection in the first alternative is the Nikulin–Shokurov theorem. The presence of a null class in the second is the contrapositive of condition 3 implying condition 2. Neither alternative provides a smoothable small contraction or decreases the Picard rank by a flop.

## Remaining Hodge obstacle

The accepted input removes every nonzero rational nef null class from every nonfibred model. Together with [geometric-reduction.md](geometric-reduction.md), a hypothetical unbounded Hodge sequence may still be taken simply connected and outside the deformation-and-birational saturation of the bounded fibred class. On every permitted smooth model of every member, all nonzero rational nef classes are big.

For an unbounded-rank subsequence satisfying the divisorial-finiteness hypothesis on each model, the two alternatives above isolate the remaining contraction geometry. In the nonpolyhedral alternative, infinitely many actual small walls accumulate, and their null limiting rays are irrational. In the polyhedral alternative, there are finitely many small contractions on each fixed model, but neither their number across the sequence nor their smoothing behavior is controlled. Outside this scope, the vertically nonnormal divisorial accumulation branch must also be retained.

A separate bounded-rank subsequence may still have $e(X)\to-\infty$, since

$$
h^{1,1}(X)+h^{2,1}(X)=2\rho(X)-\frac{e(X)}2.
$$

Thus the new input eliminates an abundance obstruction and sharpens the remaining cone geometry. It does not produce a rational nef null class on a suitable model, a transition to the bounded fibred class, or a bound on $h^{2,1}$ at fixed Picard rank.
