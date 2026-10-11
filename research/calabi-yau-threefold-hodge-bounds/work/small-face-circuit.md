# Circuit size in a nodal small contraction

Date: 2026-10-12. Status: a proved conditional rank estimate and an explicit linear-algebra obstruction. This note does **not** bound the rank of a small contraction in terms of a fixed very ample Chern pairing.

## Setup

Let $X$ be a smooth projective strict Calabi–Yau threefold, and let

\[
f:X\longrightarrow Z
\]

be a projective small contraction whose target has exactly $N>0$ ordinary double points. Its exceptional locus consists of disjoint $(-1,-1)$-curves $C_1,\ldots,C_N$. Put

\[
k=\rho(X/Z),\qquad
R=\ker\left(\mathbf Q^N\longrightarrow H_2(X,\mathbf Q),\quad
(a_i)\longmapsto\sum_i a_i[C_i]\right),\qquad r=N-k.
\tag{1}
\]

Here homological and numerical ranks agree: $H^2(X,\mathbf Q)$ consists of divisor classes because $H^2(X,\mathcal O_X)=0$, and its pairing with $H_2(X,\mathbf Q)$ is perfect. Thus $\dim R=r$.

A **circuit vector** is a nonzero element of $R$ whose support is minimal among supports of nonzero relations. Its support is a minimally dependent set of exceptional curve classes.

Friedman's criterion, with unobstructedness, says that $Z$ admits a smoothing precisely when $R$ contains a vector with every coordinate nonzero. Equivalently, for each $i$ some relation has nonzero $i$th coordinate: over an infinite field a vector space is not the union of finitely many proper hyperplanes. The real or complex formulation gives the same condition over $\mathbf Q$. See [Rollenske–Thomas, Theorems 1.2–1.3](https://arxiv.org/pdf/0810.0141).

For a smoothing $Y$ the standard conifold formulas give

\[
h^{1,1}(Y)=h^{1,1}(X)-k,\qquad
h^{2,1}(Y)=h^{2,1}(X)+r.
\tag{2}
\]

See [Rossi, Theorem 4.1](https://arxiv.org/pdf/1001.0457). In this projective strict setting an ample line bundle on $Z$ extends over a sufficiently small smoothing disk because $H^2(Z,\mathcal O_Z)=0$; its extension remains ample. Hence the smoothing can be taken projective.

## Conditional rank estimate

**Proposition.** Suppose that $Z$ is smoothable and that $R$ is spanned over $\mathbf Q$ by circuit vectors with support of size at most $b$. Then

\[
\boxed{k\le (b-1)(N-k)
=(b-1)\bigl(h^{2,1}(Y)-h^{2,1}(X)\bigr).}
\tag{3}
\]

The same hypothesis over $\mathbf C$ suffices. More generally, the spanning vectors need not be circuit vectors; the support bound alone is enough.

**Proof.** Choose a basis $u_1,\ldots,u_r$ of $R$ from the stated spanning set. Every coordinate occurs in the support of at least one basis vector. Otherwise that coordinate would vanish on all of $R$, contradicting the smoothing criterion. Therefore

\[
N=\left|\bigcup_{j=1}^{r}\operatorname{supp}(u_j)\right|
\le\sum_{j=1}^{r}|\operatorname{supp}(u_j)|\le br.
\]

Since $k=N-r$, this proves (3).

Writing $S=h^{1,1}+h^{2,1}$, equation (2) also gives

\[
S(Y)-S(X)=r-k\ge -(b-2)r.
\tag{4}
\]

A bounded circuit size is therefore a useful reduction, but still requires a bound on $r$ to bound $k$ absolutely. Neither bound follows here from $c_2(X)\cdot H$.

## Simplicial case

Suppose the contracted cone has $k$ linearly independent extremal rays and **every** exceptional curve class lies on one of these rays. This includes the assertion that no exceptional curve class lies in the interior of a higher-dimensional face. Partition the curves into the corresponding groups $I_1,\ldots,I_k$, and write

\[
[C_i]=a_i\gamma_j\quad(i\in I_j),\qquad a_i>0.
\]

Independence of the $\gamma_j$ makes the relation space a direct sum of the kernels of the forms

\[
\sum_{i\in I_j}a_i\lambda_i.
\]

Consequently $Z$ is smoothable **if and only if** every group contains at least two curves. Necessity follows because a singleton coordinate vanishes in every relation. For sufficiency, each group of size at least two has a relation with all its coordinates nonzero, and the direct sum of these relations has full support.

All these kernels are spanned by two-coordinate relations. Thus $b=2$ in (3), and

\[
\boxed{N\ge2k,\qquad
h^{2,1}(Y)-h^{2,1}(X)\ge k,\qquad S(Y)\ge S(X).}
\tag{5}
\]

Simpliciality alone is insufficient for this argument if some exceptional curve classes lie inside higher-dimensional faces. Conversely, requiring every exceptional curve to span an extremal ray is insufficient if the cone is not simplicial.

The [four-node Schoen construction](small-face-factorization-obstruction.md) is an actual projective example with $N=4$, $k=3$, and one full-support relation. Its entire small face smooths, while every proper subset of exceptional curve classes is independent. It lies outside (5) and shows that a projective smoothable small contraction need not split into primitive smoothable contractions. The construction there is distinct from the formal examples below.

## Formal obstruction

For every integer $k\ge3$, consider the integral vectors

\[
v_i=(1,i,i^2,\ldots,i^{k-1})\in\mathbf Z^k,
\qquad 0\le i\le k.
\tag{6}
\]

The Vandermonde determinant shows that every $k$ of these vectors are independent. Their unique relation is

\[
\sum_{i=0}^{k}(-1)^i\binom{k}{i}v_i=0,
\tag{7}
\]

because the $k$th finite difference of a polynomial of degree less than $k$ vanishes. Every coefficient in (7) is nonzero. Hence these $N=k+1$ vectors form one circuit, with $r=1$ and arbitrarily large rank $k$.

The first-coordinate functional assigns degree one to every $v_i$, so their cone is pointed and admits a strictly positive integral functional. Each ray is exposed extreme: the linear functional represented by the polynomial $(t-i)^2$ takes the value $(j-i)^2$ on $v_j$, and vanishes precisely when $j=i$. The degree-two polynomial is available because $k\ge3$.

Thus full-support smoothing relations, positivity, all generators spanning extremal rays, and degree-one generators are simultaneously compatible with arbitrarily large circuit rank at the level of linear algebra. Every proper subset in this example is independent, so none has a full-support relation.

**These are formal vector configurations, not constructions of Calabi–Yau threefolds or of very ample polarizations.** They carry no verified cubic intersection form, Chern class, or global contraction. They show exactly why Friedman's relation criterion plus positivity of the exceptional degrees cannot by themselves yield a rank bound. A bound in terms of the original very ample pairing $c_2(X)\cdot H$ would require an additional geometric restriction on realizable relation spaces.

[The embedded node budget](embedded-node-budget.md) supplies such a restriction for a nodal anticanonical hypersurface in a smooth projective fourfold. If the anticanonical bundle is globally generated and the whole relation space has dimension one, all nodes lie in one fibre of its morphism. A bound of $d$ points per fibre gives $k\leq d-1$; a very ample anticanonical bundle excludes a nontrivial whole configuration of this kind. This does not bound circuits inside a larger relation space. The same note gives a weighted curve budget with an ambient mixed Chern term, whose control by the prescribed $c_2(X)H$ remains additional input.

For larger relation spaces, [the complete-intersection node theorem](complete-intersection-node-circuit.md) gives a restriction from the actual embedding: if all nodes of a quintic form a reduced global complete intersection and a projective small resolution exists, their degree type is $(1,1,4,4)$, $(1,2,3,4)$, or $(2,2,3,3)$. In each case $k=1$ and every circuit has size two. The [two-plane model](two-plane-circuit-model.md) instead realizes $31$ nodes with $k=2$ and $r=29$: its curve classes are fifteen copies of each of $e_1,e_2$ and one copy of $e_1+e_2$, giving exactly the stated two- and three-element circuits. Its displayed very ample polarization has $c_2H=98$. These controlled global configurations do not give a circuit bound for arbitrary node schemes at fixed $c_2H$.

[The Gorenstein node theorem](gorenstein-node-circuit.md) enlarges the first class: an arithmetically Gorenstein entire node scheme of a quintic with projective small resolution forces $k=1$, two-element circuits, and $N\leq50$. The sharp determinantal example has $50$ nodes and $c_2H=100$. For arbitrary nodal quintics, $k$ is the degree-six tail of the Artinian node Hilbert function; the Gorenstein condition makes that tail equal to one. This hypothesis concerns the entire node scheme and cannot be imposed on individual subsets of a larger configuration.
