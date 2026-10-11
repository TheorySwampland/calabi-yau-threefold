# Birational transition route

Research date: 2026-10-12. Scope: smooth connected projective complex threefolds with trivial canonical bundle and $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$. Write $S(X)=h^{1,1}(X)+h^{2,1}(X)$. The proposition remains unresolved by this route.

## Result

There is a useful conditional reduction: a directed chain of projective conifold transitions with relative Picard rank one cannot decrease $S$. Consequently, a uniform Hodge bound for the terminal class of such chains would bound every variety admitting a chain to that class, without requiring a separate bound on the chain length. Arbitrary conifold transitions need a correction term measuring the excess of lost divisor classes over gained complex moduli.

This reduction leaves an unavoidable terminal problem: every Picard-rank-one projective Calabi–Yau threefold admits neither a nontrivial birational contraction nor a fibration to a positive-dimensional smaller base. No argument that only contracts, flops, and smooths can remove this entire subclass from its terminal set.

## Surgery identity

Consider a projective conifold transition

\[
X\xrightarrow{f}Z\rightsquigarrow Y,
\]

where $X,Y$ are smooth strict projective Calabi–Yau threefolds, $Z$ has exactly $N$ ordinary double points, $f$ is a small resolution, and $Y$ is a smoothing. Let

\[
k=\dim_{\mathbf Q}V,\qquad
V=\operatorname{span}_{\mathbf Q}\{[C_1],\ldots,[C_N]\}\subseteq H_2(X,\mathbf Q)
\]

for the exceptional curves. The conifold homology formula gives

\[
h^{1,1}(Y)=h^{1,1}(X)-k,\qquad
h^{2,1}(Y)=h^{2,1}(X)+(N-k).
\tag{1}
\]

Here $N-k$ is the rank of the vanishing-cycle span. See [Rossi, *Homological Type of Geometric Transitions*, Theorem 3.1](https://arxiv.org/pdf/1001.0457). In particular,

\[
S(Y)-S(X)=N-2k,\qquad e(X)-e(Y)=2N.
\tag{2}
\]

The Euler identity can also be derived directly: replace $N$ disjoint local exceptional $S^2$'s by Milnor $S^3$'s; each replacement subtracts two from Euler characteristic. Together with $e(X)=2(h^{1,1}(X)-h^{2,1}(X))$ and the $b_2$ change, this recovers (1).

For projective $X$, each exceptional curve is nonzero in rational homology because it pairs positively with an ample divisor. Smoothability of a nodal Calabi–Yau with such a resolution requires a relation among the exceptional classes with every coefficient nonzero. Thus a one-node contraction cannot smooth. The corresponding primitive-contraction statement is [Gross, *Deforming Calabi–Yau Threefolds*, Theorem 5.1](https://arxiv.org/pdf/alg-geom/9506022); this is the only smoothability input needed below.

## Conditional theorem

**Proposition.** Let $\mathcal C$ and $\mathcal T$ be classes of strict projective Calabi–Yau threefolds. Suppose that:

1. $S(T)\leq B_T$ for all $T\in\mathcal T$.
2. Every $X\in\mathcal C$ admits a finite directed sequence of conifold transitions
    \[
    X=X_0\longrightarrow X_1\longrightarrow\cdots\longrightarrow X_m\in\mathcal T,
    \]
    where the arrow denotes contraction followed by smoothing.
3. For each chosen sequence, with node counts $N_i$ and exceptional ranks $k_i$,
    \[
    L:=\sum_{i=0}^{m-1}\max\{0,2k_i-N_i\}\leq L_0.
    \]

Then $S(X)\leq B_T+L_0$ for every $X\in\mathcal C$.

**Proof.** Telescoping (2) gives the exact identity

\[
S(X)=S(X_m)+\sum_{i=0}^{m-1}(2k_i-N_i).
\tag{3}
\]

Replacing each summand by its positive part proves the claim. No upper bound on $m$ is used. This is an elementary consequence of the known surgery formula, not a new global boundedness theorem.

**Primitive conifold corollary.** If all contractions in condition 2 have relative Picard rank one, then $k_i=1$. The nonsmoothability of the one-node case implies $N_i\geq2$, so $L=0$ and $S(X)\leq B_T$.

A second useful consequence is

\[
m\leq h^{2,1}(X_m)-h^{2,1}(X),
\]

since every primitive conifold transition increases $h^{2,1}$ by at least one. Thus a uniform terminal bound would automatically bound the number of these transitions as well. This conclusion depends on the rank-one and smoothability hypotheses; it does not apply to an arbitrary factorization of a contraction.

If a separate theorem supplies $S(T)\leq F(d_T)$ from a very ample degree $d_T$, then the same proposition applies under the additional assumption that every terminal $T$ admits such a polarization with $d_T\leq D$. The geometric missing input is a uniform degree for the terminal class, not another rearrangement of a degree-dependent inequality.

## Factorization obstruction

A birational contraction can factor into primitive contractions, but this does not imply that its **transition** factors into a chain of primitive transitions between smooth projective Calabi–Yau threefolds. Intermediate singular targets need not admit the necessary smoothings, and even when they do, the remaining contraction need not persist on those smoothings.

The numerical distinction is decisive. For an arbitrary conifold transition, $c=N-k\geq1$ need not imply $c\geq k$. Its Hodge sum decreases precisely when $k>c$. Splitting such a transition into primitive conifold transitions with the same smooth endpoints would contradict monotonicity.

A concrete literature example is the mirror of the usual sixteen-node quintic transition: the resolution has Hodge pair $(101,1)$, the smoothing has $(86,2)$, and $(N,k,c)=(16,15,1)$. The toric construction and transition are described in [Chialva–Danielsson–Johansson–Larfors–Vonk, *Deforming, revolving and resolving*, §3–§5.1](https://arxiv.org/pdf/0710.0620). Consequently,

\[
S(X)-S(Y)=102-88=14=2\cdot15-16.
\]

This illustrates the loss term in (3). It rules out a general monotonicity assertion for all conifold transitions, and rules out decomposition of this transition into a directed chain consisting only of primitive projective conifold transitions. It is not an unbounded sequence and hence is not a counterexample to the target proposition.

## Rank-one obstruction

**Lemma.** A smooth projective threefold $X$ with $\rho(X)=1$ has no nontrivial birational contraction to a normal projective variety and no surjective morphism with connected fibers to a projective variety of dimension one or two.

**Proof.** Choose an ample divisor $H$ on $X$. For a nonconstant morphism $f:X\to Z$ and an ample divisor $A$ on $Z$, $f^*A$ is nef and numerically nonzero, hence $f^*A\equiv aH$ with $a>0$. It is therefore ample. This excludes a positive-dimensional fiber, since any curve in such a fiber would have intersection zero with $f^*A$. In the birational case, an everywhere finite birational morphism to a normal target is an isomorphism. In the fiber case there necessarily is a positive-dimensional fiber. This proves both assertions.

For a strict Calabi–Yau threefold $h^{2,0}=0$, so the Lefschetz $(1,1)$ theorem gives $\rho(X)=h^{1,1}(X)$. Thus the rank-one subclass asks for a uniform bound on $h^{2,1}$ alone. The lemma explains why the fibered boundedness theorem does not cover this subclass. It also explains why allowing ordinary flops does not help directly: a flop requires a nontrivial small contraction.

Smooth deformations preserve the Hodge pair in the strict projective Calabi–Yau setting, so deforming a rank-one member first does not escape this obstruction. Passing through more general singular transitions in the reverse direction would be a genuinely additional method and needs its own quantitative control.

## Divisorial extension

The monotonicity mechanism also works for several divisorial cases. For a type-II transition whose exceptional surface is a smooth del Pezzo surface of degree $d$, let $c_d=h^{2,1}(Y)-h^{2,1}(X)$. The known values are:

| $d$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $c_d$ | 29 | 17 | 11 | 7 | 4 | 1 or 2 | 1 | 1 |

Since $h^{1,1}$ drops by one, $\Delta S=c_d-1\geq0$. Sources: [Kapustka–Kapustka, *Primitive contractions of Calabi–Yau threefolds I*, Proposition 3.1 and Theorem 3.3](https://arxiv.org/pdf/math/0703810), and [Rossi, Remark 5.6](https://arxiv.org/pdf/1001.0457). The degree-eight entry concerns the smoothable case, not every degree-eight del Pezzo contraction.

If a type-III exceptional surface is a smooth geometrically ruled surface over a curve of genus $g>1$, the Hodge changes are $(-1,2g-3)$, so $\Delta S=2g-4\geq0$. An elliptic scroll instead admits the trivial deformation of the contraction to an isomorphism; both Hodge numbers remain unchanged. See [Grzelakowski, *On quintic threefolds with triple point*, Theorem 2.6 and Proposition 2.7](https://arxiv.org/pdf/2010.13866). Thus one must not substitute $g=1$ into the displayed $g>1$ formula.

These cases may be added to the zero-loss arrows of the conditional theorem, provided the chosen transitions satisfy exactly the listed hypotheses. No general monotonicity assertion for every primitive divisorial transition is proved here. For arbitrary type-II exceptional $E$, with local Milnor fiber $M$, Rossi's Theorem 5.2 instead yields

\[
\Delta S=
\frac{b_2(E)-b_3(E)+b_3(M)-b_2(M)-3}{2}.
\]

The follow-up [primitive transition sign](primitive-transition.md) resolves the type-II sign for every normal low-degree smoothing and constructs a nondecreasing compatible branch for every smoothable high-degree type-II contraction, including nonnormal degree seven. It also proves $e(X)-e(Y)=28-4E^3$ and $\Delta S\geq12-2E^3\geq0$ for every rational type-III smoothing with $E^3\leq6$, including nonnormal divisors. Positive-genus type III admits a compatible nondecreasing branch by deformation to a primitive small contraction or an isomorphism. Arbitrary other high-degree type-II branches and the exceptional rational type-III degrees seven and eight remain open in these notes. The type-III proof uses only $h^{1,1}(Y)\geq h^{1,1}(X)-1$, since equality fails for an elliptic scroll.

## Primitive geometry

“Primitive” and “birationally primitive” must be distinguished. Gross defines the former using the absence of a contraction with a smoothing to a different deformation class; the latter requires this property for every minimal model. His Example 2.3 exhibits a primitive threefold whose flop is nonprimitive. His Theorem 2.2 gives a trichotomy for primitive smooth threefolds: Picard rank one, a small contraction, or a nonzero nef real class with cube zero. [Gross, *Primitive Calabi–Yau Threefolds*, Definition 0.2, Theorem 2.2, Example 2.3, Definition 2.4](https://arxiv.org/pdf/alg-geom/9512002).

For a general reduction, the real nef class still has to be replaced by suitable rational semiample data before one obtains a fibration. The existence of a nef real isotropic class alone does not supply the morphism required by the recent fibered boundedness theorem. Likewise, a small contraction by itself does not supply a smoothing.

There is a separate numerical route using cup-product data. Wilson proves boundedness for Picard rank two when the integral cubic form and the $c_2$-linear form are fixed; he also treats the absence of rigid nonmovable surfaces. This fixes substantially more than the rank. It therefore cannot be read as an absolute Picard-rank-two Hodge bound. [Wilson, *Boundedness questions for Calabi–Yau threefolds*, Theorems 0.1 and 0.3](https://arxiv.org/abs/1706.01268).

## Next target

The conifold calculation isolates two specific possible advances.

* Prove that a useful nonfibered subclass reaches a bounded terminal class through primitive smoothable transitions. One would then get its Hodge bound for free from monotonicity.
* For general directed transitions to bounded endpoints, bound the cumulative loss $L$, or prove a geometric inequality controlling $k$ by $N-k$ plus a bounded error. The mirror example shows that an error-free inequality $k\leq N-k$ is false.

Both leave the Picard-rank-one terminal class. A global approach needs an independent constraint on its complex-moduli dimension, minimal polarization degree, or comparable intrinsic data. Neither the cited contraction theorem nor a connectivity conjecture supplies that constraint.
