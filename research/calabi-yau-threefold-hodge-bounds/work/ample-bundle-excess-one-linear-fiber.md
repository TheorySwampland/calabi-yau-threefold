# Linear fiber reduction in the excess-one branch

## Scope

This note continues [the excess-one contraction argument](ample-bundle-excess-one-fiber.md). The deductions below are new internal results, pending independent review. The submaximal-fiber conclusion uses the stated results of Dewer's 2024 preprint, with their hypotheses specified below.

Let $Y$ be a smooth Fano $n$-fold of Picard number one, let $E$ be ample of rank $r=n-3$, and assume

$$
n\ge 11,\qquad \det E=-K_Y,\qquad \ell=r+1.
$$

Write $p:P=\mathbf P_Y(E)\to Y$, with quotient convention and tautological divisor $\xi$. By [comparison](ample-bundle-minimal-lift-comparison.md), the divisor

$$
\mathcal D=(r+1)\xi+p^*K_Y
$$

is nef and supports the second contraction $\varphi:P\to T$. The earlier argument makes this contraction divisorial. Put $A=\operatorname{Exc}(\varphi)$, $Z=\varphi(A)$, and

$$
m=\dim A-\dim Z.
$$

Thus $\dim P=2r+2$, $\dim A=2r+1$, the ray length is $r$, and $r\le m\le r+3$. The divisor $A$ dominates $Y$; its geometric generic $p$-fiber is a reduced union of $b$ hyperplanes. The [exceptional-degree calculation](ample-bundle-exceptional-degree.md) gives $A\cdot\Gamma=-1$ on every minimal contracted curve $\Gamma$, and hence

$$
-A\equiv_\varphi\xi.
\tag{1}
$$

The conclusion of this note is that $m=r$ and $m=r+1$ force $b=1$. The same holds when $m=r+2$ and the general fiber of $A\to Z$ is smooth. Combined with the [maximal general-fiber argument](ample-bundle-exceptional-degree.md#maximal-general-fiber), which handles $m=r+3$, the only remaining case with $b>1$ has $m=r+2$, nonsmooth general fiber, and no polarized projective plane of the type required below through a general point.

## Linear-space criterion

**Lemma.** Suppose there is a finite morphism $h:Q=\mathbf P^k\to P$ whose image lies in a $\varphi$-fiber, such that

$$
h^*\xi=\mathcal O_Q(1),\qquad k\ge2,\qquad r+k-2>\dim Z.
\tag{2}
$$

Suppose also that $j=p\circ h$ meets the open subset of $Y$ over which $A_y$ is a reduced union of $b$ distinct hyperplanes. Then $b=1$.

The morphism $j$ is finite because $p$ is finite on every $\varphi$-fiber. Pullback of the supporting divisor to $Q$ gives

$$
j^*(-K_Y)=(r+1)\mathcal O_Q(1).
$$

Set $G=j^*E(-1)$. On $\mathbf P_Q(G)=\mathbf P_Q(j^*E)$, with tautological divisor $\eta$ for $G$, the natural finite map $g:\mathbf P_Q(G)\to P$ satisfies

$$
g^*\mathcal D=(r+1)\eta.
$$

Therefore $G$ is nef and $c_1(G)=1$. [Ohno, Theorem 6.3](https://arxiv.org/pdf/1409.4191) gives exactly the two possibilities

$$
G\simeq\mathcal O_Q(1)\oplus\mathcal O_Q^{\oplus(r-1)},
\qquad
G\simeq T_Q(-1)\oplus\mathcal O_Q^{\oplus(r-k)}.
\tag{3}
$$

Since $g^{-1}(A)$ is proper and $g$ is finite, $\varphi\circ g$ is generically finite onto its image. Its contracted curves are exactly the curves of $\eta$-degree zero. The second bundle in (3) has a tautological morphism to $\mathbf P^r$ with general fiber $\mathbf P^{k-1}$: the Euler sequence realizes its projectivization as the incidence hypersurface in $\mathbf P^k\times\mathbf P^r$. This contradicts generic finiteness. Thus the first bundle occurs.

For this split bundle, the tautological morphism is the blowup of $\mathbf P^{r+k-1}$ along $\mathbf P^{r-2}$. Its exceptional locus is the single divisor

$$
B_0=\mathbf P_Q(\mathcal O_Q^{\oplus(r-1)}),
$$

which restricts to one hyperplane in every projective-bundle fiber.

Every irreducible component $B$ of $g^{-1}(A)$ has dimension $r+k-2$ and maps into $Z$. By (2), all fibers of $B\to Z$ have positive dimension. Thus $B$ is contained in the exceptional locus of the tautological morphism, and consequently

$$
\operatorname{Supp}g^{-1}(A)=B_0.
$$

At the point of $Q$ lying over the specified open subset of $Y$, the pullback on the projective-bundle fiber is an isomorphism onto $P_y$. Its intersection with $g^{-1}(A)$ is therefore the original reduced union of $b$ distinct hyperplanes, while the support on the left is one hyperplane. Hence $b=1$.

This is an extension of the restriction argument in [Kanemitsu, Lemma 6.3](https://www.numdam.org/item/10.5802/aif.3242.pdf). The larger linear space is essential: in the present submaximal case $\mathbf P^2$ gives equality of the relevant dimensions, whereas $\mathbf P^3$ gives the strict inequality required in (2).

## Maximal-length fiber

Suppose $m=r$. [Höring–Novelli, Remark 2.2](https://arxiv.org/pdf/1201.4009) applies to each component $F$ of a general nontrivial fiber: the fiber-locus inequality is an equality. Its normalization is $\nu:\mathbf P^r\to F$, and their polarization calculation gives

$$
\nu^*(-K_P)=r\mathcal O_{\mathbf P^r}(1).
$$

Since $-K_P=r\xi$, the pullback of $\xi$ is $\mathcal O(1)$. These normalized components cover a dense subset of $A$, hence their images under $p$ meet general points of $Y$. Choose a linear $\mathbf P^4$ through such a point. Here $\dim Z=r+1$, while $r+4-2=r+2>r+1$, so the lemma gives $b=1$.

This argument permits higher-dimensional special fibers. It does not require every nontrivial fiber to have dimension $r$.

## Submaximal-length fiber

Suppose $m=r+1$. The contraction is elementary and divisorial, its source is smooth and projective, and its length equals $m-1$. These are exactly [Dewer, Setup 1.4](https://arxiv.org/pdf/2411.17549). Equation (1) selects the branch $-A\cdot\Gamma=1$.

Choose a general fiber over the smooth locus of $Z$. It is generically reduced by generic flatness and characteristic zero. The relevant alternatives in Dewer are:

* If this fiber is irreducible, Proposition 3.3 identifies it with a normal, possibly singular, $m$-dimensional quadric. Its hyperplane polarization is $-A|_F$, hence also $\xi|_F$ by (1).
* If it is reducible, Theorem 4.5 and Corollary 4.8 give two components, each with reduction normalized by $\mathbf P^m$. Corollaries 4.7–4.8 identify the pullback of $-A$, and hence of $\xi$, with $\mathcal O_{\mathbf P^m}(1)$.

Thus no assumption of irreducibility of the general fiber is needed here. In either alternative there is a finite polarized map from a linear $\mathbf P^3$ into a fiber component through a sufficiently general point of $A$. In the quadric alternative, any point of a complex quadric of dimension $m\ge9$ lies on a linear $\mathbf P^3$; this also holds for singular normal quadrics, by extending the corresponding isotropic vector to a maximal isotropic subspace.

Now $\dim Z=r$ and $r+3-2=r+1>r$. The linear-space lemma gives $b=1$.

The argument uses Dewer's description of the individual fiber components, rather than an assertion that $A$ or $Z$ is normal. In particular, it bypasses a possible conductor component over a divisor in $Z$.

## Smooth del Pezzo fiber

There is a second useful restriction criterion. Suppose $h:F\to P$ is a finite map into a $\varphi$-fiber, $H=h^*\xi$ is ample, $j=p\circ h$ meets general points of $Y$, and

$$
j^*E(-H)\simeq\mathcal O_F(H)\oplus\mathcal O_F^{\oplus(r-1)}.
\tag{4}
$$

The tautological divisor $\eta$ on $\mathbf P_F(j^*E(-H))$ is semiample by comparison. Its top intersection is $H^{\dim F}>0$, so its morphism is generically finite. More precisely, take a sufficiently divisible multiple $tH$ which is very ample. On the complement of $\mathbf P_F(\mathcal O_F^{r-1})$, the monomials in the nonzero $\mathcal O_F(H)$ coordinate, the sections of $tH$, and the mixed monomials with the trivial coordinates separate the base point and the projective-fiber coordinates. The tautological morphism is therefore an isomorphism onto its image there. Its exceptional locus is exactly $\mathbf P_F(\mathcal O_F^{r-1})$, contracted to $\mathbf P^{r-2}$.

It follows by the same divisor-dimension argument that (4) forces $b=1$ whenever

$$
r+\dim F-2>\dim Z.
\tag{5}
$$

Now assume $m=r+2$ and the general fiber $F$ of $A\to Z$ is smooth. Adjunction over a smooth point of $Z$, together with (1), gives

$$
-K_F=(-K_P-A)|_F=(r+1)H.
$$

Hence $(F,E|_F)$ is a Mukai pair of corank three: $\dim F=r+2$, $\operatorname{rank}E|_F=r$, and $\det E|_F=-K_F$. Since $\dim F\ge10$, [Kanemitsu, Theorem 1.3](https://www.numdam.org/item/10.5802/aif.3242.pdf) excludes every nonsplit case. The high-dimensional del Pezzo classification gives $\operatorname{Pic}(F)=\mathbf ZH$; $H$ is primitive, since otherwise the index would exceed $\dim F+1$. Positivity and the determinant then force

$$
E|_F\simeq\mathcal O_F(2H)\oplus\mathcal O_F(H)^{\oplus(r-1)}.
$$

Thus (4) holds. Inequality (5) is $2r>r-1$, so again $b=1$.

## Residual boundary

Relative degree one gives the splitting already proved in the preceding excess-one note:

$$
E\simeq M^{\otimes2}\oplus M^{\oplus(r-1)},
\qquad -K_Y=(r+1)M.
$$

For the split bundle, $A\simeq Y\times\mathbf P^{r-2}$ and its second contraction projects to $\mathbf P^{r-2}$. Thus the actual general fiber dimension is $r+3$; the conclusions $b=1$ above exclude the branches with $m\le r+2$.

The [separate maximal general-fiber argument](ample-bundle-exceptional-degree.md#maximal-general-fiber) proves $b=1$ also when $m=r+3$. Consequently the exact remaining excess-one case has $b>1$, $m=r+2$, and nonsmooth general fiber. By the linear-space lemma, it cannot admit a finite map $\mathbf P^2\to F$ into a general fiber component, through a general point of $A$, pulling $\xi$ back to $\mathcal O_{\mathbf P^2}(1)$: here $r+2-2=r>\dim Z=r-1$.

No classification of these singular fiber normalizations is asserted. The corank-three theorem cannot be applied to a singular fiber. A concrete next target is therefore to establish coverage by polarized projective planes for the remaining high-dimensional fibers; full bundle classification would not be necessary.
