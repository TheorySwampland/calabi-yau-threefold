# Low-degree Hodge injection from a smooth Calabi–Yau model

Date: 2026-10-23. Status: proved comparison lemma. A smooth projective model birational to a smooth variety with trivial canonical bundle contains its degree-two and degree-three rational Hodge structures as direct summands. This supplies the compactification comparison in the nonuniruled projection branch without a period-generic hypothesis or a minimal-model program.

## Statement

Let $X$ and $Y$ be connected smooth projective complex varieties of the same dimension $n$, with $K_X\simeq\mathcal O_X$, and suppose they are birational. Choose a smooth projective common resolution

$$
p:W\longrightarrow X,
\qquad q:W\longrightarrow Y.
\tag{1}
$$

One may choose $q$ to be a sequence of blow-ups along smooth centers of codimension at least two. For $0\le k\le3$, define the morphisms of rational Hodge structures

$$
\iota_k=q_*p^*:H^k(X,\mathbf Q)\longrightarrow H^k(Y,\mathbf Q),
\qquad
r_k=p_*q^*:H^k(Y,\mathbf Q)\longrightarrow H^k(X,\mathbf Q).
\tag{2}
$$

Then

$$
\boxed{r_k\iota_k=\operatorname{id}_{H^k(X,\mathbf Q)}
\quad(0\le k\le3).}
\tag{3}
$$

In particular, for a smooth Calabi–Yau threefold $X$,

$$
\boxed{h^{1,1}(X)\le h^{1,1}(Y),
\qquad h^{2,1}(X)\le h^{2,1}(Y).}
\tag{4}
$$

The conclusion is an inequality for an arbitrary smooth birational compactification. It does not assert equality of the Hodge numbers of arbitrary smooth birational varieties.

## Exceptional divisor containment

Choose a nowhere-vanishing volume form $\Omega_X$. Its rational transform on $Y$ is a nonzero regular volume form $\omega_Y$. For completeness, the rational map $Y\dashrightarrow X$ is defined at the generic point of every divisor of $Y$, because $X$ is proper and $Y$ is smooth. Its pullback of $\Omega_X$ is therefore regular outside a subset of codimension at least two, and extends to the line bundle $K_Y$ across that subset.

The two rational volume forms on $W$ agree:

$$
p^*\Omega_X=q^*\omega_Y.
\tag{5}
$$

Their effective divisors are

$$
\operatorname{div}(p^*\Omega_X)=K_{W/X},
\qquad
\operatorname{div}(q^*\omega_Y)
=K_{W/Y}+q^*\operatorname{div}(\omega_Y).
\tag{6}
$$

Every $q$-exceptional prime appears in $K_{W/Y}$ with strictly positive coefficient. This is immediate for the chosen sequence of smooth-center blow-ups. The second summand on the right of (6) is effective. By (5), such a prime must occur in $K_{W/X}$ and is therefore $p$-exceptional. Hence

$$
\operatorname{Exc}(q)\subseteq\operatorname{Exc}(p).
\tag{7}
$$

Here $\operatorname{Exc}(q)$ denotes the full exceptional locus; for a composition of these blow-ups it is the union of its exceptional divisors. Put

$$
Z=p\bigl(\operatorname{Exc}(q)\bigr)\subset X.
\tag{8}
$$

This is a closed algebraic subset of complex codimension at least two.

## Vanishing of low-degree supported cohomology

For a closed algebraic subset $Z$ of a smooth complex $n$-fold, Poincaré duality with supports identifies

$$
H_Z^k(X,\mathbf Q)
\simeq H_{2n-k}^{\mathrm{BM}}(Z,\mathbf Q).
\tag{9}
$$

If $\dim_{\mathbf C}Z\le n-2$, the Borel–Moore homology on the right vanishes in degrees greater than $2n-4$. Thus

$$
H_Z^k(X,\mathbf Q)=0
\quad\text{for }k<4,
\qquad
H^k(X,\mathbf Q)\longrightarrow H^k(X\setminus Z,\mathbf Q)
\text{ is injective for }k<4.
\tag{10}
$$

This argument allows singular or reducible $Z$. Equivalently, one can stratify $Z$ into smooth locally closed strata and use purity with the localization sequence. The standard purity formulation is recorded in [Milne, *Lectures on Étale Cohomology*, §16](https://www.jmilne.org/math/CourseNotes/LEC.pdf); over $\mathbf C$ the same codimension vanishing follows from comparison with singular cohomology. Only the elementary consequence (10) is used here.

## The splitting correspondence

Take $\alpha\in H^k(X,\mathbf Q)$ and set

$$
\delta=p^*\alpha-q^*q_*p^*\alpha\in H^k(W,\mathbf Q).
\tag{11}
$$

The map $q$ is an isomorphism outside its exceptional locus. Proper pushforward is compatible with restriction to an open subset, so $\delta$ restricts to zero on $W\setminus\operatorname{Exc}(q)$. Its pushforward $p_*\delta$ consequently restricts to zero on $X\setminus Z$. By (10),

$$
p_*\delta=0
\quad\text{for }k<4.
\tag{12}
$$

The degree-one projection formula gives $p_*p^*=\operatorname{id}$. Applying $p_*$ to (11) therefore yields

$$
\alpha=p_*q^*q_*p^*\alpha=r_k\iota_k(\alpha),
\tag{13}
$$

as claimed. All pullbacks and proper pushforwards in (2) are morphisms of pure rational Hodge structures with no degree or Tate shift, because the varieties have equal dimension. Thus the splitting gives the componentwise inequalities (4).

## Compactification consequence

Suppose a collection of function fields admits smooth projective models $Y$ with uniformly bounded $b_2(Y)$ and $b_3(Y)$. Every smooth projective Calabi–Yau threefold $X$ with one of these function fields then satisfies uniform bounds on both $h^{1,1}(X)$ and $h^{2,1}(X)$ by (4).

In particular, the [bounded tame-cover compactification theorem](bounded-tame-cover-compactification.md), applied to the finite étale covers produced by the [nonuniruled branch-support reduction](minimum-selector-nonuniruled-branch-support.md), controls both required Hodge numbers. No choice of period-generic representative is needed for this comparison. The separate middle-Hodge argument for arbitrary generically finite maps remains useful in situations where no bounded branch support is known.
