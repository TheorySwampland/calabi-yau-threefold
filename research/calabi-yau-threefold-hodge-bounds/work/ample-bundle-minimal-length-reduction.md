# Minimal rational length reduction for ample bundle presentation

Date: 2026-10-13. Status: standard-method deduction with full argument below; pending independent review. This note closes the lowest possible free-rational-curve length branch of the corank-four ample-bundle problem. It does not classify arbitrary corank-four Mukai pairs.

## Setup

Let $Y$ be a smooth projective $n$-fold with $\rho(Y)=1$, and let $E$ be an ample bundle of rank $r=n-3$ with $\det E\simeq-K_Y$. Suppose a regular section of $E$ has smooth strict Calabi–Yau threefold zero scheme $X$. The Fano and determinant conditions follow automatically from an ample-bundle presentation, as explained in [ample-bundle-zero-locus-bound.md](ample-bundle-zero-locus-bound.md).

Distinguish three invariants:

$$
i_Y=\max\{m:-K_Y=mH\text{ in }\operatorname{Pic}(Y)\},\qquad
\iota_Y=\min_{C\text{ rational}}(-K_Y)C,
$$

$$
\ell_Y=\min_{f:\mathbf P^1\to Y\text{ free}}\deg f^*(-K_Y).
$$

Here a free map has nef pullback tangent bundle. The standard inequalities and positivity of $E$ give

$$
i_Y\le\iota_Y\le\ell_Y\le n+1,
\qquad \iota_Y\ge r=n-3.
\tag{1}
$$

The last inequality follows by splitting $f^*E$ on the normalization of every rational curve: its $r$ line summands have positive integral degrees. It supplies no lower bound $i_Y\ge r$ without further argument.

## Reduction at equality

**Proposition.** If $\ell_Y=r$, then there is an ample line bundle $L$ with

$$
E\simeq L^{\oplus r},\qquad -K_Y=rL.
\tag{2}
$$

Moreover the given threefold $X$ is an anticanonical divisor in a smooth Fano fourfold $V$. Thus all threefolds in this branch form an algebraically bounded class, independently of $r$.

**Proof.** Choose an irreducible family $M$ of rational curves containing a free curve of anticanonical degree $r$. It dominates $Y$. Every rational component of a degeneration has anticanonical degree at least $r$ by (1), so a curve of total degree $r$ cannot split into two positive components or become a nontrivial multiple. Consequently $M$ is unsplit. Its evaluation is proper, hence its dominating image is all of $Y$.

Since $\rho(Y)=1$, an unsplit covering family chain-connects $Y$. For every normalization map $f$ represented by $M$, ampleness and total degree $r$ force

$$
f^*E\simeq\mathcal O_{\mathbf P^1}(1)^{\oplus r}.
$$

The equal-summand splitting criterion of Andreatta–Wiśniewski, Proposition 1.2, now gives $E\simeq L^{\oplus r}$ with $\deg f^*L=1$. This criterion requires an unsplit chain-connecting family and equal splitting on every curve of that family; it does not require an inclusion $E\hookrightarrow T_Y$. Although the cited paper's main theorem concerns such an inclusion, Proposition 1.2 does not. The criterion and its use in exactly this minimal-length argument are also recorded in [Kanemitsu, Proposition 2.10](https://aif.centre-mersenne.org/articles/10.5802/aif.3242/). The determinant gives (2), and $L$ is ample. In fact $L$ is primitive because it has degree one on $f$.

Write the given section as $(s_1,\ldots,s_r)$ with $s_j\in H^0(Y,L)$. These sections are linearly independent, since dependence would prevent their common zero scheme from having codimension $r$. Their span $W$ is a linear system with scheme-theoretic base locus exactly $X$.

Choose a general basis $(t_1,\ldots,t_r)$ of $W$ and put

$$
V=Z(t_1,\ldots,t_{r-1}).
$$

Bertini gives smooth successive intersections away from $X$. Along $X$, regularity of the original section and smoothness of its zero scheme imply that $ds_1,\ldots,ds_r$ are independent in the conormal space. The differentials of every independent subset of the $t_j$ therefore remain independent there. This proves smoothness of the successive intersections everywhere; no global generation of $L$ is assumed. Ample-divisor connectedness gives a connected smooth fourfold $V$.

Adjunction gives

$$
-K_V=\bigl(-K_Y-(r-1)L\bigr)|_V=L|_V,
\qquad
X=Z(t_r|_V)\in|-K_V|.
\tag{3}
$$

Thus $V$ is smooth Fano and the original $X$ has an ample rank-one presentation. The bounded-rank theorem in [ample-bundle-zero-locus-bound.md](ample-bundle-zero-locus-bound.md), applied with rank one, proves algebraic boundedness. Explicitly, if $V_4$ bounds the anticanonical volume of smooth Fano fourfolds, then $A=(-K_V)|_X$ is ample and $A^3=(-K_V)^4\le V_4$. This proves the proposition. $\square$

The proof of splitting works whenever $\ell_Y=r$; it needs no large-dimension threshold. For $r=1$, the final fourfold is simply $V=Y$.

## Residual at large rank

For $n\ge8$, every minimal free family is unsplit: a reducible degeneration would have total anticanonical degree at least $2r=2n-6>n+1\ge\ell_Y$. The possible lengths after the preceding reduction are

$$
\ell_Y\in\{n-2,n-1,n,n+1\}.
\tag{4}
$$

The standard numerical characterization of projective space and quadrics implies that $\ell_Y\ge n$ and $\rho(Y)=1$ force $Y\simeq\mathbf P^n$ or $Q^n$; see [Kanemitsu, Theorem 2.2 and its primary references](https://aif.centre-mersenne.org/articles/10.5802/aif.3242/). Therefore the residual has three ambient branches:

* $Y\simeq\mathbf P^n$ or $Q^n$. The projective-space branch is closed by the concurrent [minimal-lift comparison deduction](ample-bundle-minimal-lift-comparison.md); the quadric bundle analysis is separate.
* $\ell_Y=n-2=r+1$, with splitting $\mathcal O(2,1^{r-1})$ along every curve of a minimal free family.
* $\ell_Y=n-1=r+2$, with splitting either $\mathcal O(3,1^{r-1})$ or $\mathcal O(2,2,1^{r-2})$ along such a curve. The splitting type may vary.

This is an exhaustive reduction for high-rank presentations satisfying the setup, rather than a general corank-four classification. In particular, a sequence whose minimum ample-bundle presenting rank tends to infinity cannot use the equality branch $\ell_Y=r$.

## Second contraction

There is a further unconditional normalization at $n\ge8$. Let $p:P=\mathbf P_Y(E)\to Y$ use the quotient convention, with tautological class $\xi$. Then

$$
\dim P=2n-4,\qquad -K_P=r\xi,\qquad\rho(P)=2.
$$

Let $\varphi:P\to Z$ contract the extremal ray different from the ray of $p$, and let $\lambda$ be its length. For every irreducible component $F$ of a $\varphi$-fiber, $p|_F$ is finite: any positive-dimensional fiber would contain a curve contracted by both distinct extremal contractions. Hence $\dim F\le n$.

The Ionescu–Wiśniewski fiber-locus inequality gives, for the relevant exceptional component $T$,

$$
\dim T+\dim F\ge\dim P+\lambda-1.
$$

Since $\dim T\le\dim P$, this implies $\lambda\le n+1$. But $\lambda$ is a positive multiple of $r$, and $2r>n+1$ at $n\ge8$. Therefore

$$
\lambda=r.
\tag{5}
$$

Also every minimal free curve admits a lift $\widetilde C\subset P$ with $\xi\widetilde C=1$, since the positive summands of $E|_{\mathbf P^1}$ cannot all have degree at least two. These two facts do not prove that $\widetilde C$ belongs to the $\varphi$-ray.

The comparison statement needed to continue is nefness of

$$
D=\ell_Y\xi-p^*(-K_Y).
\tag{6}
$$

It vanishes on every such minimal lift and is positive on $p$-fibers. If nef, it supports the other contraction. Kanemitsu proves the corresponding statement in Theorem 4.2 for corank three, under the explicit rank assumption $\operatorname{rank}E=n-2$; that theorem cannot itself be applied here. The concurrent [minimal-lift comparison deduction](ample-bundle-minimal-lift-comparison.md) supplies a new argument for (6) when $n\ge11$, using general unsplit-family and fiber-locus inequalities. Its status is a deduction of this exploration, pending independent review.

For $Y=\mathbf P^n$ or $Q^n$, (6) becomes a positive multiple of $\xi-p^*H$ and hence says precisely that $E(-H)$ is nef. This closes the normalized-nefness gap in [projective-ample-bundle-splitting.md](projective-ample-bundle-splitting.md) at high dimension. For the two nonhomogeneous residual lengths, it gives only the rational normalization $E\langle-(i_Y/\ell_Y)H\rangle$. The equality $\ell_Y=i_Y$ is still an extra assertion.

## Source and limitation

* Marco Andreatta and Jarosław A. Wiśniewski, *On manifolds whose tangent bundle contains an ample subbundle*, Inventiones Mathematicae 146 (2001), 209–217, Proposition 1.2. [DOI](https://doi.org/10.1007/s002220100177), [author-uploaded primary article](https://www.researchgate.net/publication/261834350_On_manifolds_whose_tangent_bundle_contains_an_ample_subbundle). The proposition's exact statement was inspected in the author upload; the author-hosted preprint URL returned HTTP 403.
* Akihiro Kanemitsu, *Classification of Mukai pairs with corank 3*, Annales de l'Institut Fourier 69 (2019), 231–282. [Primary article and PDF](https://aif.centre-mersenne.org/articles/10.5802/aif.3242/). Definitions 2.1, Theorem 2.2, Proposition 2.10, Lemma 2.12, and Setting 4.1–Theorem 4.2 distinguish the transferable preliminary arguments from the corank-three comparison theorem.

The literature search did not identify a published general corank-four comparison theorem or a theorem converting (1) alone into $i_Y\ge n-3$. Absence from this search is not a claim of nonexistence. The positive result here is the exact equality-branch reduction (2)–(3), together with the residual description and normalization (4)–(5); the concurrent note supplies (6) at $n\ge11$.
