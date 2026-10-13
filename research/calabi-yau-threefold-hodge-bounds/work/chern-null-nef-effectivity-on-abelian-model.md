# Chern-null nef effectivity on an abelian model

Date: 2026-10-14. Status: new deduction from primary structure theorems, pending independent review. This excludes the noneffective nef branch for the rigid quotient normal stars from batch 20 and, more generally, whenever a Chern-null nef face contains a big class.

## Result

Let $X$ be a smooth projective Calabi–Yau threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$.

**Theorem.** Suppose there is a big nef rational divisor $H$ with $c_2(X)\cdot H=0$. Then every nef Cartier divisor $D$ satisfying $c_2(X)\cdot D=0$ is semiample.

The conclusion also holds for a nef Cartier divisor on a smooth projective Calabi–Yau model connected to such an $X$ by a sequence of flops that are trivial for that divisor, provided its Chern pairing is zero. In particular, no such divisor can satisfy $H^0(X,nD)=0$ for every positive integer $n$.

The theorem concerns the entire rational Chern-null nef face, including its nonbig boundary. It does not assert that an arbitrary nonbig Chern-null nef divisor shares a nef cone with a big Chern-null class.

## Abelian quotient lemma

Let $A$ be an abelian variety, let a finite group $G$ act on $A$ by automorphisms, and suppose $Y=A/G$ has $H^1(Y,\mathcal O_Y)=0$. The action may contain translations. Then every nef Cartier line bundle on $Y$ is semiample.

To prove this, write $q:A\to Y$ and let $L$ be nef on $Y$. Put $M=q^*L$. It is nef and $G$-invariant as a line bundle. [Bauer, *On the cone of curves of an abelian variety*, proof of Lemma 1.1, PDF p. 3](https://arxiv.org/pdf/alg-geom/9712019#page=3), proves that a nef line bundle on an abelian variety has a twist by some $P\in\operatorname{Pic}^0(A)$ which descends to an ample line bundle on an abelian quotient. Thus

$$
N=M\otimes P
$$

is semiample. This twist is necessary: an arbitrary nef line bundle on an abelian variety need not be semiample.

Consider the homomorphism

$$
T:\operatorname{Pic}^0(A)\longrightarrow\operatorname{Pic}^0(A),
\qquad
P\longmapsto\bigotimes_{g\in G}g^*P.
$$

Its differential is the sum of the $G$-actions on $H^1(A,\mathcal O_A)$. This sum is $|G|$ times the projection onto the invariant subspace, which equals $H^1(Y,\mathcal O_Y)=0$. A homomorphism of complex abelian varieties with zero differential is zero. Consequently $T(P)\simeq\mathcal O_A$, and

$$
\bigotimes_{g\in G}g^*N\simeq M^{\otimes |G|}.
\tag{1}
$$

The left side is a tensor product of semiample line bundles, hence is semiample. Therefore $M$ is semiample.

For completeness, semiampleness descends through $q$. Choose $r$ with $M^r$ globally generated. For any $y\in Y$, a section of $M^r$ can be chosen nonzero at every point of the finite set $q^{-1}(y)$: avoid the finitely many proper evaluation hyperplanes in $H^0(A,M^r)$. The product of its $G$-translates, using the natural linearization on $q^*L$, is an invariant section of $M^{r|G|}$ nonzero over $y$. It descends to a section of $L^{r|G|}$. The exponent is independent of $y$, so $L^{r|G|}$ is globally generated.

## Descent from the Chern-null face

After multiplying $H$ by a positive integer, assume it is Cartier. The divisor $H+D$ is big and nef. Basepoint-freeness gives a projective birational contraction

$$
f:X\longrightarrow Y
$$

with connected fibers, defined by a sufficiently divisible multiple of $H+D$. It is a $c_2$-contraction because $c_2(X)\cdot(H+D)=0$.

The primary structure theorem is [Oguiso–Sakurai, *Calabi–Yau threefolds of quotient type*, Theorems 3.3–3.4](https://arxiv.org/pdf/math/9909175#page=26). A nontrivial birational $c_2$-contraction has target a finite quotient of an abelian threefold, and the source is its crepant resolution. The finite classification has subsequently been refined; the structural statement needed here is restated explicitly in [Gleißner–Kotonski, *Crystallographic groups and Calabi–Yau 3-folds of type III$_0$*, introduction, PDF p. 1](https://arxiv.org/pdf/2204.01414#page=1). If $f$ is an isomorphism, Theorem 3.3 gives a Calabi–Yau of type A, which is itself a finite étale quotient of an abelian threefold. Thus in both cases $Y=A/G$. No completeness of the older finite list is used.

If $C$ is a curve contracted by $f$, then

$$
0=(H+D)\cdot C=H\cdot C+D\cdot C.
$$

Both summands are nonnegative, so $D\cdot C=0$. Hence $D$ is numerically trivial over $Y$.

A multiple of $D$ descends to a Cartier line bundle $L$ on $Y$. One way to justify this without a local class-group assumption is relative basepoint-freeness. The divisor $D$ is $f$-nef, and $aD-K_X$ is $f$-nef and $f$-big for $a>0$: a birational morphism has a point as generic fiber, so every divisor is relatively big. Relative basepoint-freeness makes a multiple of $D$ generated over $Y$. The resulting morphism is constant on every fiber of $f$, since $D$ has degree zero on every curve in that fiber. Its Stein target is finite birational over the normal variety $Y$, hence equals $Y$. Therefore

$$
\mathcal O_X(mD)\simeq f^*L
\tag{2}
$$

for some $m>0$. The line bundle $L$ is nef: every curve on $Y$ is dominated by a curve on $X$, and the projection formula applies to (2).

The quotient singularities of $Y$ are rational, so $H^1(Y,\mathcal O_Y)=H^1(X,\mathcal O_X)=0$. The abelian quotient lemma makes $L$ semiample, proving the theorem.

## Flop transport

Suppose $X\to W\leftarrow X'$ is a projective flop between smooth projective Calabi–Yau threefolds and $D$ is nef on $X$ and numerically trivial on its flopping curves. The same relative basepoint-free argument gives, after a positive multiple, a line bundle $B$ on $W$ whose pullback is $mD$. Its pullback to $X'$ is nef and is the corresponding multiple of the strict-transform divisor $D'$.

The section rings agree in these multiples because both contractions have connected fibers. Moreover their cubic intersections agree. The target $W$ is canonical and has rational singularities, so higher direct images of the structure sheaves vanish; consequently

$$
\chi(X,nmD)=\chi(W,B^n)=\chi(X',nmD').
$$

Calabi–Yau Riemann–Roch and equality of cubes give $c_2(X)\cdot D=c_2(X')\cdot D'$. Semiampleness is equivalent on the two sides. Iteration proves the stated extension along a divisor-trivial flop chain. This argument uses triviality of the divisor on every flop in the chain; arbitrary flops are not covered.

## Rigid normal-star consequence

Let $Z$ be the smooth crepant resolution of $E_\zeta^3/\langle\zeta\rangle$. Pulling back an ample divisor on this quotient gives a big Chern-null nef class, so the theorem applies to $Z$.

There is also a direct numerical verification. [Filippini–Garbagnati, *A rigid Calabi–Yau 3-fold*, §1.4](https://arxiv.org/pdf/1102.1854#page=8), gives

$$
c_2(Z)=2\sum_{p=1}^{27}[\ell_p],
$$

where $\ell_p$ is a line in the exceptional plane $B_p\simeq\mathbf P^2$. Every nef Chern-null divisor therefore has degree zero on every $\ell_p$. Since the quotient is locally $\mathbf Q$-factorial and $B_p\cdot\ell_p=-3$, the divisor descends after a multiple. The abelian quotient lemma then proves semiampleness directly.

In the actual three-prime normal star constructed in [normal-star-smoothing-criterion.md](normal-star-smoothing-criterion.md), a coordinate-curve flop $Z\dashrightarrow X$ turns three exceptional planes into three incident $\mathbb F_1$ surfaces, with the flopped curve as their common negative section. If a nef Chern-null divisor $D$ on $X$ is numerically trivial on the incident surfaces, then it is trivial on this common section. The reverse flop is therefore $D$-trivial. Its transform on $Z$ is nef and Chern-null, hence semiample, and so is $D$ on $X$.

Thus **every divisor satisfying the noneffective Chern-null hypothesis excludes this entire normal-star construction**, not merely its particular fibration divisor used in batch 20. The same conclusion applies to any star reached from a model with a big Chern-null nef class by a divisor-trivial flop chain.

This does not exclude a degree-nine star on an unrelated Calabi–Yau model whose Chern-null nef face is entirely nonbig. The local rigidity obstruction for such a star remains exactly as recorded in the batch-20 note.
