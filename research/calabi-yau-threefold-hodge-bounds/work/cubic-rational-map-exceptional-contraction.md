# Contracting exceptional image divisors of a cubic rational map

Date: 2026-10-23. Status: new deduction with a global contraction argument below, pending independent mathematical review. This goes beyond the no-extraction criterion: divisors extracted over the smooth Calabi–Yau source are allowed and are removed by a birational contraction of the target. The construction uses the cycle of a finite fibre, rather than boundedness of the original cover family.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold and

$$
f:X\dashrightarrow Y
$$

a dominant rational map of degree three to a normal projective rationally connected threefold. Let $p:Z\to Y$ be the normalization of $Y$ in $\mathbb C(X)$. Assume:

* The birational correspondence from $Z$ to $X$ is an actual morphism $b:Z\to X$.
* The norm boundary $\Gamma$ of [rational-map-divisorial-base-criterion.md](rational-map-divisorial-base-criterion.md#the-norm-sub-pair-for-an-arbitrary-rational-map) is effective.
* Extraction is saturated over target prime divisors: if one prime $F\subset Z$ over $B\subset Y$ is $b$-exceptional, then every prime of $Z$ over $B$ is $b$-exceptional.

**Theorem.** There is a projective birational morphism $k:Y\to Y_0$, with $Y_0$ normal, and a finite morphism

$$
\boxed{f_0:X\longrightarrow Y_0,\qquad\deg f_0=3,\qquad f_0=k\circ f.}
\tag{1}
$$

The equality is an equality of rational maps. The variety $Y_0$ is rationally connected. Hence the original $X$ has an integral big movable divisor of volume at most $V(3)$ from [the bounded-degree morphism theorem](bounded-degree-rationally-connected-map.md). This class and its smooth-deformation-and-smooth-Calabi–Yau-birational saturation are birationally and Hodge bounded.

The extracted primes can have curve or point centres on $X$. Their image divisors on $Y$ can have coefficient zero in $\Gamma$. Both are accommodated by the contraction.

Two useful specializations are:

* If $b$ exists and every $b$-exceptional prime has point centre on $X$, effectiveness of $\Gamma$ makes the saturation condition automatic.
* If $f$ has a finite indeterminacy locus and is quasi-finite on its domain of definition, then $b$ exists and its exceptional primes have point centres. Consequently effectiveness of $\Gamma$ suffices for (1) in this cubic subclass.

Neither specialization says that point-centred valuations alone force $Z\to X$ to be a morphism. The second includes an explicit quasi-finiteness hypothesis that supplies that missing step.

## A general cycle contraction

The geometric construction works in any degree and needs no effectiveness hypothesis at this stage.

**Cycle contraction lemma.** Suppose $p:Z\to Y$ is a finite surjective morphism of degree $\delta$ between normal projective varieties, and $b:Z\to X$ is a projective birational morphism with $X$ smooth projective. There is a canonical morphism

$$
c:Y\longrightarrow\operatorname{Sym}^{\delta}X
\tag{2}
$$

which records the $b$-image of the generic finite fibre, with multiplicity. Let $Y\xrightarrow{k}Y_0\to\operatorname{Sym}^{\delta}X$ be its Stein factorization. If

$$
\dim c(B)<\dim X-1
\quad\text{for every }B=p(F)\text{ with }F\text{ a }b\text{-exceptional prime},
\tag{3}
$$

then the normalization of $Y_0$ in $\mathbb C(X)$ is $X$ itself. In particular $X\to Y_0$ is finite of degree $\delta$ and $k$ is birational.

For threefolds, the dimension bound in (3) is at most one. It holds, for example, under either of these conditions at every image divisor of an extracted prime:

* There is exactly one prime $F$ above $B$, with residue degree one and ramification index $\delta$.
* Every prime above $B$ maps by $b$ to a point of $X$.

Thus total ramification over the images of extracted divisors is a sufficient geometric condition in arbitrary bounded degree, provided the birational morphism $b$ exists. The cubic theorem will obtain total ramification from effectiveness and saturation.

### Construction of the fibre-cycle morphism

Here is a direct construction that does not assume $p$ flat or $Y$ $\mathbb Q$-factorial. Write $L=\mathbb C(Z)$ and $K=\mathbb C(Y)$, and let $N/K$ be a Galois closure of $L/K$. Normalize $Y$ in $N$ to obtain a finite projective morphism

$$
\pi:V\longrightarrow Y
$$

with group $G$. If $H=\operatorname{Gal}(N/L)$, then $V/H=Z$ and $V/G=Y$. The $\delta$ embeddings of $L$ into $N$ give $\delta$ regular morphisms $V\to Z\xrightarrow{b}X$. Their product maps $V$ to $X^\delta$. The group $G$ permutes the factors, so the composite to $\operatorname{Sym}^\delta X$ is $G$-invariant and descends through the finite quotient $V\to Y$. This is (2).

The symmetric product parametrizes effective zero-cycles in characteristic zero; see [Rydh, *Families of zero cycles and divided powers: I. Representability*](https://arxiv.org/abs/0803.0618). The quotient construction above supplies the needed family explicitly, including at nonflat fibres. It uses the Galois closure only to construct a morphism of cycle spaces and imposes no Calabi–Yau property on $V$.

On the dense open subset where $b$ is an isomorphism and $p$ is étale, $c(y)$ is the sum of the $\delta$ distinct points in the rational fibre of $f$. Distinct general fibres have different supports. Thus $c$ is generically injective and $k:Y\to Y_0$ is birational. All the varieties and morphisms are projective.

Moreover, for every closed point $y\in Y$,

$$
b\bigl(p^{-1}(y)\bigr)\subset\operatorname{Supp}c(y).
\tag{4}
$$

Indeed every point of $Z$ has a lift to $V$, and its $b$-image is one entry of the unordered tuple defining $c$.

### Descent of the source

Take the Stein factorization of $k\circ p$:

$$
Z\xrightarrow{q}Z_0\xrightarrow{p_0}Y_0.
\tag{5}
$$

The first map is birational with connected fibres, and $p_0$ is finite of degree $\delta$. A fibre of $q$ lies over a single point of $Y_0$, and therefore over one fixed cycle in $\operatorname{Sym}^{\delta}X$. By (4), its image under $b$ lies in the finite support of that cycle. Connectedness makes this image a single point.

This yields an actual morphism $b_0:Z_0\to X$. To justify the descent scheme-theoretically, take the reduced image of

$$
(q,b):Z\longrightarrow Z_0\times X.
$$

Its projection to $Z_0$ is proper, has singleton geometric fibres, and is birational. It is therefore finite and birational, and normality of $Z_0$ makes it an isomorphism. Hence

$$
b=b_0\circ q.
\tag{6}
$$

If $F$ is a $b$-exceptional prime and $B=p(F)$, hypothesis (3) gives

$$
\dim k(B)=\dim c(B)<\dim X-1.
$$

Since $p_0$ is finite, $q(F)$ has this same dimension. Thus $q$ contracts every $b$-exceptional prime. Any exceptional prime of $b_0$ would have a strict transform on $Z$ that is $b$-exceptional but not contracted by $q$, a contradiction. Consequently $b_0$ is small.

A projective small birational morphism to smooth $X$ is an isomorphism. For an elementary proof, choose an ample Cartier divisor $A_0$ on $Z_0$. Its trace $A_X$ on smooth $X$ is Cartier, and the absence of exceptional primes gives $A_0=b_0^*A_X$ as compatible Weil divisors. A contracted curve would then have $A_0$-degree zero, contradicting ampleness. Thus $b_0$ is finite and birational, hence an isomorphism. This proves the cycle contraction lemma.

### Two sufficient local patterns

Suppose $B$ has just one prime $F$ above it, with residue degree one and ramification index $\delta$. Over a dense open subset of $B$, its finite fibre consists of one point of multiplicity $\delta$. Therefore

$$
c(y)=\delta[b(z)]\qquad(z\in F,\ p(z)=y).
\tag{7}
$$

If $F$ is $b$-exceptional on a threefold, $\dim b(F)\le1$, so $\dim c(B)\le1$.

Alternatively, suppose every prime above $B$ maps by $b$ to a point. The generic cycle is then supported on a fixed finite collection of points, with fixed integer multiplicities. It is constant, so $c(B)$ is a point. This proves both sufficient patterns stated after (3).

## Why cubic effectiveness forces total ramification

Use the established norm formula only in its coefficient form. For a prime $B\subset Y$,

$$
\gamma_B=1-\frac13\sum_{F\mid B} f_FA_X(F),
\qquad
\sum_{F\mid B} e_Ff_F=3.
\tag{8}
$$

Here $A_X(F)$ is the log discrepancy over the original smooth $X$. If extraction is saturated over $B$, every prime in this sum is exceptional and therefore has $A_X(F)\ge2$. Effectiveness gives

$$
2\sum_{F\mid B}f_F
\le\sum_{F\mid B}f_FA_X(F)
\le3.
$$

Thus there is exactly one prime, its residue degree is one, and its ramification index is three. Its discrepancy is either two or three:

$$
\boxed{(e_F,f_F,A_X(F))=(3,1,2)\quad\text{or}\quad(3,1,3).}
\tag{9}
$$

The corresponding boundary coefficient is $1/3$ or zero. Both patterns satisfy (7). Applying the cycle contraction lemma contracts every exceptional image divisor, including those with zero norm coefficient, and proves (1).

If every extracted prime has point centre, smoothness of $X$ gives $A_X(F)\ge3$. The inequality in (8) then forces exactly one prime above its image, with $f_F=1$, $e_F=3$, and $A_X(F)=3$. Hence saturation is automatic in this case.

Such a point-centred valuation is the ordinary point-blowup valuation. After blowing up its point $x$, the relative canonical divisor is $2E$. Any other valuation centred in $E$ has

$$
A_X(F)=A_{\operatorname{Bl}_xX}(F)+2v_F(E)\ge2+2=4.
$$

This identifies the allowed valuations, but the preceding proof still requires the actual morphism $b$. Valuation data alone do not remove codimension-two indeterminacy of $Z\dashrightarrow X$.

## An isolated-base criterion that supplies the morphism

Assume that $f$ is defined on $U=X\setminus S$, with $S$ finite, and $f|_U$ is quasi-finite. Normality gives a lift

$$
g:U\longrightarrow Z.
$$

It is birational and quasi-finite. Zariski's Main Theorem therefore makes it an open immersion, so identify $U$ with an open subset of $Z$.

Let $G$ be the normalization of the graph closure of the inverse rational map $Z\dashrightarrow X$, with projections $q_G:G\to Z$ and $a_G:G\to X$. The fibres of $q_G$ are connected. The image under $a_G$ of any such fibre is contained in the finite set $S$, together with at most the one point of $U$ corresponding to its image in $Z$. It is a connected finite set, hence a point. The same graph-descent argument used for (6) supplies a birational morphism $b:Z\to X$.

This morphism is an isomorphism over $U$, so all its exceptional primes have point centres in $S$. In degree three, effectiveness and the previous section now give the theorem. This establishes the second specialization in the result.

The quasi-finiteness condition matters: without it, the lift $U\to Z$ can itself contract curves or divisors, and the inverse correspondence need not extend to a morphism $Z\to X$.

## Degree two and the mixed cubic obstruction

A degree-two rational map defines a quadratic Galois extension and thus a birational involution of $X$ with invariant field $\mathbb C(Y)$. When $Y$ is uniruled, the already established [finite birational quotient theorem](birational-quotient-regularization.md) gives uniform Hodge boundedness without the extra hypotheses above. The first non-Galois case addressed by the present theorem is degree three.

Without saturation, an effective cubic boundary permits a simply ramified fibre with two primes. Their ramification indices are two and one, their residue degrees are one, and their discrepancies can be

$$
(A_{\mathrm{ram}},A_{\mathrm{unram}})=(2,1)
\quad\text{or}\quad(1,2).
\tag{10}
$$

In both cases $\gamma_B=0$. Thus the extracted divisor can be the unramified sheet. There is also a nonexceptional sheet, whose image under $b$ is a divisor of $X$.

This is a precise obstruction to the cycle contraction. The support of $c(B)$ then sweeps that divisor of $X$. The incidence variety of the universal cycle over $\operatorname{Sym}^3X$ is finite over the symmetric product, so a curve of cycles can sweep a subset of dimension at most one. Consequently

$$
\dim c(B)=2
$$

in the mixed case. The morphism (2) cannot contract $B$. Removing such a divisor by another method would also have to handle the genuine divisor on $X$ carried by its nonexceptional sheet. Effectiveness alone has not supplied that geometry.

The degree-three argument is numerically special. In degree four, for example, the pattern $(e,f,A)=(3,1,3),(1,1,1)$ is compatible with an effective zero coefficient and a point-centred extracted prime. Hence point centres no longer force saturation by the same inequality.

## The Galois closure is not a Calabi–Yau replacement

There is also a direct obstruction to using the $S_3$ Galois closure as a new Calabi–Yau source. Let $U$ be an equivariant smooth projective model of that closure, let $H\simeq C_2$ be the subgroup with fixed field $\mathbb C(X)$, and let $T$ model the quadratic resolvent. Invariant top forms descend to smooth models of the invariant fields, giving

$$
H^0(U,K_U)^H\simeq H^0(X,K_X)=\mathbb C,
\qquad
H^0(U,K_U)^{S_3}=0.
$$

The second equality uses rational connectedness of $Y$. To justify regular descent, along a divisorial valuation a pulled-back top form has order $e\,\operatorname{ord}(\omega)+(e-1)$. Nonnegative order upstairs forces the integer $\operatorname{ord}(\omega)$ to be nonnegative downstairs; apply this on every smooth birational model.

The irreducible representations of $S_3$ are the trivial, sign, and standard representations. Their $H$-invariant dimensions are respectively one, zero, and one. Therefore

$$
H^0(U,K_U)\simeq\mathrm{Std}\oplus\mathrm{sign}^{\oplus m},
\qquad m=h^0(T,K_T),
$$

and $p_g(U)=2+m\ge2$. In particular $\kappa(U)\ge1$, so this closure is not birational to a Calabi–Yau threefold. Its use in constructing (2) avoids this obstruction because it requires only finite quotient descent, not a Calabi–Yau cover.

## Scope

The theorem removes saturated exceptional ramification divisors by an actual contraction of the target, including branch divisors invisible in $\Gamma$. It never infers boundedness of covers from boundedness of $(Y,\Gamma)$. Boundedness is applied only after the finite morphism (1) from the original smooth Calabi–Yau has been constructed.

The actual birational morphism $Z\to X$ and saturation remain hypotheses in the general cubic statement. Passing to another target model can change both its extracted divisors and the effectiveness of its norm boundary, so a model change is not assumed to preserve these conditions. Mixed exceptional/nonexceptional cubic fibres and arbitrary bounded-irrationality classes remain outside this result.

## Further geometric refinement

The [mixed-sheet follow-up](mixed-cubic-ruled-sheet-contraction.md) removes the mixed obstruction when its genuine source divisors are pairwise disjoint smooth projective-line bundles over curves of positive genus. A simultaneous crepant source contraction and birational uniqueness of those rulings reduce the mixed fibre-cycle images to curves; the resulting finite normalization extracts no prime over the original smooth source. Both mixed ramification orderings are covered. The actual normalized-source morphism and the smooth, disjoint ruled-sheet hypotheses remain explicit.
