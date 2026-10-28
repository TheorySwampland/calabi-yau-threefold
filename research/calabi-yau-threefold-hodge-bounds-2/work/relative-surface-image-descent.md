# Numerical production of a ruled relative canonical image

Date: 2026-10-28. Starting state: `3000d31`. Status: new applications of classical surface inequalities to actual quotient and lower-field production; pending separate mathematical review. The numerical conditions below force the needed image geometry. They have not been proved for every generic surface arising in the unrestricted problem.

## Result

Let $X$ be a smooth connected complex projective threefold with

$$
K_X\simeq\mathcal O_X,
\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
$$

Suppose $X$ has a rational fibration onto a curve, with geometrically connected smooth projective generic fiber $V$ of general type. Let $S$ be its geometric minimal model and write

$$
p=p_g(S),\qquad q=q(S),\qquad
\chi=\chi(\mathcal O_S)=1-q+p,\qquad v=K_S^2.
$$

**Theorem A.** If either

$$
\boxed{v<3p-7}
\tag{1}
$$

or $(p,v)=(3,2)$, then $X$ has an actual birational involution with an uniruled quotient. Consequently these sources are uniformly Hodge bounded by the inherited finite birational quotient theorem. Their new degree-two extension has normal closure $\mathbf C(X)$ itself, of canonical volume zero.

In particular, Theorem A includes every such generic minimal surface on the Noether line $v=2p-4$, for all $p\ge3$.

**Theorem B.** Suppose the complete canonical map of $S$ has two-dimensional image and degree $d$. If

$$
\boxed{\chi\ge31,\qquad d\ge5,}
\tag{2}
$$

then its geometric image is ruled and

$$
\boxed{5\le d\le9.}
\tag{3}
$$

In the projectively faithful canonical-orbit setting of [the exact field-replacement theorem](canonical-orbit-moduli-descent.md#result), an original degree $e\ge10$ therefore decreases to an actual degree-$d$ uniruled-target map. For finite $\pi_1(X)$, the new target is rationally connected by the inherited Kollár–Larsen reduction. The infinite-fundamental-group source class is already bounded. At smaller $e$, the same replacement decreases degree whenever the actual value $d<e$.

Theorem B supplies a lower degree, not by itself a Hodge bound: degrees from five through nine can still have general-type normal closures.

## Provenance and classical input

The preceding [relative-image result](canonical-orbit-moduli-descent.md) constructs $R=K_mC^H$ and proves exact preservation of the relative image degree. It already proves boundedness when a degree-two generic-surface map with geometrically uniruled image is available. The present contribution is replacing that uniruled-image hypothesis by explicit surface numerical conditions.

The surface inputs are classical. [Beauville, *L'application canonique pour les surfaces de type général*, Theorem 5.5](https://math.univ-cotedazur.fr/~beauvill/pubs/ac.pdf) states that (1) forces the complete canonical map to have degree two onto a ruled surface. Its Lemmas 1.2 and 1.4 give

$$
d\deg\Sigma\le v,\qquad
\deg\Sigma\ge p-2,
\qquad
\deg\Sigma\ge2p-4\quad\text{if }\Sigma\text{ is not ruled}.
\tag{4}
$$

The Bogomolov–Miyaoka–Yau inequality gives $v\le9\chi$. These statements are used under their original hypotheses, not claimed as new surface theorems. The inequalities concern the geometric minimal surface; the degree bounds allow fixed canonical curves and base points.

For the geometric generic fiber, the same characteristic-zero statements follow by descending its finite algebraic data to a finitely generated field and embedding that field in $\mathbf C$. The geometric invariants and canonical-map degree are unchanged by algebraically closed field extension. The actual quotient then descends through the canonical map defined over the original base field, as explained below.

For comparison, the summary of Beauville in [Du, Theorem 2.1](https://arxiv.org/pdf/1612.06974) lists the general nonruled-image bound $d\le11$. The stronger $d\le4$ under $\chi\ge31$ used below is derived explicitly from (4) and $v\le9\chi$; it is not attributed to that displayed statement in Du.

The [birational quotient theorem](../../calabi-yau-threefold-hodge-bounds/work/birational-quotient-regularization.md#result) is an inherited research result, used with its recorded evidence status. No independent audit of it, of the preceding unit batch, or of the supplied 2026 papers is made here.

## The numeric quadratic sector

Let $k$ be the function field of the base curve. The complete canonical map of the generic surface is defined over $k$: it is constructed from the $k$-vector space $H^0(V,\omega_V)$. Canonical sections are birationally invariant and commute with field extension, so its geometric degree and image are those of $S$.

Under (1), Beauville's Theorem 5.5 supplies degree two and a geometrically ruled image. There is no remaining canonical-pencil alternative in that theorem; its Lemma 5.3 excludes a pencil in this precise numerical range.

Let $R\subset\mathbf C(X)$ be the image field of the generic canonical map, retaining $k$. Then

$$
[\mathbf C(X):R]=2.
\tag{5}
$$

This quadratic extension in characteristic zero has a unique nonidentity automorphism. It is defined over $k$ and therefore defines a birational involution of the actual threefold $X$. A projective model of $R$ has geometrically ruled generic surface over $k$ and is uniruled: a covering family of rational curves on that geometric generic surface spreads after a finite base extension and dominates the total space.

Thus the involution has an uniruled quotient, precisely the input of the inherited quotient theorem. The original rational fibration need not extend to a morphism on $X$. In particular, no general-type fiber is being identified with the fiber of a $K$-trivial morphism.

The replacement is also explicit at the level of normal closures. The extension in (5) is already Galois, so its normal closure is $\mathbf C(X)$ and its canonical volume is zero. An original primitive non-Galois map of degree at least three is replaced by a smaller degree-two map.

## The endpoint of the Noether line

For $p\ge4$, the Noether-line equality gives

$$
v=2p-4<3p-7,
$$

so (1) applies. It remains to justify $(p,v)=(3,2)$ without enlarging the strict inequality in Beauville's theorem.

If the canonical system of $S$ were composed with a pencil, write its movable class numerically as $M\equiv aF$, where $F$ is the class of a general irreducible pencil member and $a\ge p-1=2$. Both $M$ and $F$ are nef, and minimality makes $K_S$ nef. If $F^2>0$, then

$$
2=v\ge M^2=a^2F^2\ge4,
$$

a contradiction. If $F^2=0$, the pencil has no base point. Adjunction and general type give $K_SF=2g(F)-2\ge2$, and

$$
2=v\ge K_SM=aK_SF\ge4,
$$

again a contradiction. Thus the canonical image is a surface in $\mathbf P^2$, and hence is $\mathbf P^2$. Its degree is at most $v=2$ by (4). Degree one would make the general-type surface rational. The degree is therefore two, and the same field construction (5) proves Theorem A at this endpoint.

## Forcing a ruled image at larger canonical degree

Suppose the canonical image is a surface $\Sigma\subset\mathbf P^{p-1}$. The lower bounds in (4) do not require normality of $\Sigma$; they concern a smooth model of its function field.

First, regardless of its birational type,

$$
d\le\frac{v}{p-2}
\le\frac{9\chi}{\chi+q-3}
\le\frac{9\chi}{\chi-3}.
\tag{6}
$$

For $\chi\ge31$, the last quantity is strictly less than ten. Thus $d\le9$.

If $\Sigma$ were not ruled, (4) would instead give

$$
d\le\frac{v}{2p-4}
\le\frac{9\chi}{2\chi+2q-6}
\le\frac{9\chi}{2\chi-6}<5.
\tag{7}
$$

Hence $d\le4$, contradicting the hypothesis $d\ge5$. This proves Theorem B, including both the image geometry and its numerical degree bound.

More generally, for any generically finite canonical map, the actual inequality

$$
v<2d(p-2)
\tag{8}
$$

already forces the image to be ruled. The role of (2) is to ensure (8) using only $\chi$ and the lower bound on $d$.

## Exact replacement in the canonical-orbit setting

Retain the established notation

$$
F=\mathbf C(X),\quad C=\mathbf C(T),\quad
A=C^G,\quad B=C^H,\quad F=KB,
$$

with $K/A$ regular and $[F:K]=e$. Let $K_1\subset K$ be the image field of the complete canonical map of the generic surface over $A$. The ruled-image conclusion above applies after geometric field extension and therefore to this map. The [degree-preservation proof](canonical-orbit-moduli-descent.md#degree-is-preserved-by-the-finite-base-change) gives

$$
\boxed{R=K_1B\subset F,\qquad [F:R]=[K:K_1]=d\le9.}
\tag{9}
$$

Its projective model is uniruled because its generic image is geometrically ruled. For $e\ge10$, (9) is a strict degree decrease; primitivity makes $R$ incomparable with the original lower field $K$. For finite fundamental group, the exact rational-connectedness argument is the one already recorded in [the preceding field-descent note](canonical-orbit-moduli-descent.md#the-rational-connectedness-scope), not an inference that every uniruled variety is rationally connected.

## Remaining production requirement

The new bounded sector in Theorem A has no bound on the geometric genus or canonical volume of the generic surface. Its numerical slope forces an intrinsic quadratic quotient. Theorem B forces a ruled image from a different numerical regime and produces a smaller field when $e\ge10$.

Neither condition follows merely from the fact that $V$ is the generic surface of a rational pencil on a strict Calabi–Yau threefold. The equality $K_X=0$ does not make $K_V=0$ for a rational pencil with unresolved base locus. No bound on the horizontal fixed divisor, no maximal-singularity extraction, and no noncanonical double-cover-center construction has been established here that forces (1) or (2).

In an optimized degree at least ten, the surface canonical image cannot simultaneously have $\chi\ge31$ and degree at least five, unless the new replacement improves the optimization. The remaining possibilities include canonical pencils, birational canonical maps, degree at most four, and $\chi\le30$. These are residual cases of the production argument, not counterexamples to the Hodge proposition.
