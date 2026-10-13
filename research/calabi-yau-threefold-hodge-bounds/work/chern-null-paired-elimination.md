# Elimination of a repeated exceptional prime

Date: 2026-10-14. Status: new deduction, pending independent review. The proof combines the Chern-localization restriction on the original smooth threefold with an induction through divisorial contractions. It does not assume that every nef face is big, or that every rational nef divisor is semiample.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with rational polyhedral nef cone. Assume that every extremal ray of its Mori cone defines a primitive divisorial contraction and that $X$ has no proper algebraic fibration.

Then no prime divisor on $X$ supports two different primitive divisorial contractions. Moreover every nonzero nef divisor on $X$ is big.

The first assertion removes the repeated-prime configuration left in [chern-null-active-facet.md](chern-null-active-facet.md). The second follows by applying the face argument below after that configuration has been removed.

For the high-rank branch, combine this result with the previously established rational-polyhedral reduction and [chern-null-facet-fibration.md](chern-null-facet-fibration.md): if $X$ has no small contraction and $\rho(X)>40$, the absence of a fibration first gives a rational polyhedral nef cone, and the nonbig-facet theorem makes every Mori extremal ray divisorial. The result above then excludes the nonzero nef cubic-zero class supplied by the Nikulin–Shokurov high-rank theorem. Consequently that branch admits a fibration. This final application depends on the cited earlier reductions; the theorem proved here is the finite-cone statement with its explicit initial divisorial-ray hypothesis.

## The inherited restriction

Assume throughout the proof that $X$ is nonfibred. On the original smooth $X$, every nonzero rational nef nonbig class $L$ has $c_2(X)L=0$. Otherwise positive-Chern semiampleness would produce a fibration. The Chern-localization argument in [chern-null-active-facet.md](chern-null-active-facet.md#chern-localization-on-a-nef-pullback) therefore gives

$$
L|_{E_R}\equiv0
\quad\text{whenever }L R=0
\tag{P}
$$

for the exceptional prime $E_R$ of any primitive divisorial ray $R$.

We retain (P) as an invariant on every intermediate model $Y$ obtained below. At each stage:

* $p:X\to Y$ is a projective crepant birational morphism;
* $Y$ is projective, $\mathbb Q$-factorial and canonical, with numerically trivial canonical class;
* its Mori cone is rational polyhedral, and all its extremal rays define primitive divisorial contractions;
* every rational nef nonbig $L$ on $Y$ satisfies (P) for every active ray of $Y$.

The third bullet includes actual contractibility; it is not an assumption about unsupported numerical rays. Its preservation is proved below.

Numerical triviality in (P) implies

$$
q_L(E_R,-)=0,\qquad q_L(A,B)=LAB.
\tag{5}
$$

It also ensures that if one ray supported by a repeated exceptional prime is active, then every ray supported by that prime is active.

On any such $Y$, a nonzero effective rational nef nonbig divisor $A$ is impossible. Indeed $p^*A$ is an effective rational nef nonbig divisor on the original smooth $X$. Threefold log abundance applied there makes a multiple of $p^*A$ semiample, giving a proper fibration on $X$. No abundance theorem for an arbitrary nef divisor on singular $Y$ is needed.

## A nonbig face requires a repeated prime

**Face lemma.** Under the invariant above, every proper nonbig Mori face contains both rays supported by a repeated exceptional prime.

Here a Mori face is called big if its dual nef face contains a big class. For a nonbig face, the cubic vanishes identically on the dual nef face.

Suppose instead that a proper nonbig face $\gamma$ contains no complete repeated-prime pair. Let $G$ be its dual nef face, let

$$
W=\operatorname{span}G,\qquad n=\rho(Y),
$$

and choose a nonzero rational $L\in\operatorname{relint}G$. Let $R_1,\ldots,R_N$ be all the extremal rays of $\gamma$, with positive rational generators $f_i$ and exceptional primes $E_i$.

Property (P) implies that each $E_i$ supports only this one extremal ray globally. A second ray supported by $E_i$ would also annihilate $L$, hence belong to $\gamma$, contrary to the assumption on $\gamma$. In particular the $E_i$ are distinct.

Consider the square rational matrix

$$
M_{ij}=f_i(E_j).
\tag{6}
$$

Its diagonal is negative and its off-diagonal entries are nonnegative. For the latter, a general contracted curve sweeping $E_i$ is not contained in a distinct effective prime $E_j$.

The matrix $M$ is singular. To prove this, suppose it were invertible and put $U=\operatorname{span}\{E_1,\ldots,E_N\}$. Invertibility makes the $E_i$ independent and gives $U\cap W=0$, since every $f_i$ annihilates $W$. Polyhedral duality and the fact that the rays generate $\gamma$ give

$$
N\ge\dim\gamma=n-\dim W.
$$

Together with $U\cap W=0$, this forces equality and

$$
N=n-\dim W,\qquad N^1(Y)_{\mathbb R}=U\oplus W.
\tag{7}
$$

By (5), $q_L(U,N^1(Y))=0$. Since the cubic vanishes on the relatively open cone $G\subset W$, it vanishes on all of $W$; polarization then gives $q_L(W,W)=0$. Equation (7) would imply $q_L\equiv0$, contradicting $LH^2>0$ for an ample $H$ and a nonzero nef $L$. This proves singularity.

A scalar shift makes $M+tI$ entrywise nonnegative. Perron–Frobenius gives a nonzero nonnegative vector $v$ with

$$
Mv=\lambda v,\qquad\lambda\ge0,
$$

because the singular matrix $M$ has zero among its eigenvalues and its Perron spectral abscissa is at least zero. The rational polytope

$$
\{v\ge0:Mv\ge0,\ \sum_i v_i=1\}
$$

is nonempty, so we may replace $v$ by a rational point in it. Set $A=\sum_i v_iE_i$. This is a nonzero effective rational divisor and is nonnegative on every active ray by construction. It is nonnegative on every other Mori extremal ray as well: those rays have exceptional primes distinct from every $E_i$, since the latter are globally unique. Thus $A$ is nef.

Property (5) gives $LAH=0$. The nef divisor $A$ cannot be big. If it were, Kodaira's lemma would give $A\equiv\varepsilon H+B$ with $\varepsilon>0$ and $B$ effective, whence

$$
LAH=\varepsilon LH^2+LBH>0,
$$

because $L,H$ are nef and $LH^2>0$. We have produced the forbidden effective nef nonbig divisor on $Y$. This contradiction proves the face lemma.

## Every two-dimensional face is big

A two-dimensional face of a pointed polyhedral cone has exactly two extremal rays. If it contains a repeated-prime pair, it equals that pair, which is a big face by [Nikulin–Shokurov, Lemma 1.2.6, pp. 6–7](https://arxiv.org/pdf/alg-geom/9401010v2#page=6). If it does not, the face lemma excludes its being nonbig.

Therefore every proper two-dimensional Mori face on $Y$ is big. More particularly, every two-dimensional face containing a ray whose exceptional prime is unique is big.

This is a conclusion derived from (P), not the stronger and unproved assumption that every proper face is big.

## Contracting a unique prime preserves the invariant

Let $Q$ be an extremal ray on $Y$ whose exceptional prime $E_Q$ supports only that ray, and let

$$
a:Y\longrightarrow Y'
$$

be its primitive divisorial contraction.

The target remains projective and $\mathbb Q$-factorial canonical, and the morphism is crepant. These are the usual divisorial-contraction properties in the Calabi–Yau class LT of [Nikulin–Shokurov, Definition 1.3.1 and §4.1](https://arxiv.org/pdf/alg-geom/9401010v2). Equivalently one can use a small effective boundary supported on $E_Q$ to place this divisorial contraction in the klt MMP. A primitive divisorial contraction lowers the Picard number by one.

The cone $\overline{\operatorname{NE}}(Y')$ is the image of the rational polyhedral cone $\overline{\operatorname{NE}}(Y)$ in the quotient by $\mathbb RQ$. Its extremal rays correspond to two-dimensional faces

$$
\gamma=Q+R
$$

of the old Mori cone. Every such face is big. Choose a rational big nef class in the relative interior of its dual face. Base-point freeness on the canonical variety $Y$ gives its birational contraction $Y\to Z$. That morphism factors through $a$, and its supporting line bundle descends to a big nef semiample class on $Y'$. It contracts precisely the quotient ray corresponding to $\gamma$.

The exceptional prime $E_R$ is distinct from $E_Q$, by the uniqueness of $E_Q$. It survives on $Y'$ as a divisor and is contracted by $Y'\to Z$. Thus the new extremal ray is divisorial. This verifies actual supporting semiampleness and preserves the all-divisorial-ray condition; merely taking a polyhedral quotient would not suffice.

Now let $M$ be a nonzero rational nef nonbig divisor on $Y'$, and let an active new ray have exceptional prime $E'_R=a(E_R)$. Its pullback $L=a^*M$ is nef and nonbig, annihilating both $Q$ and $R$. The old invariant gives $L|_{E_R}\equiv0$. Since $E_R\to E'_R$ is surjective, numerical triviality descends to $M|_{E'_R}\equiv0$: a curve on the target has a curve mapping onto it with positive degree, and the projection formula applies. Therefore (P) persists on $Y'$.

Every step contracts a unique exceptional prime by a primitive divisorial morphism. A simultaneous contraction of a repeated-prime pair, whose target could fail to be $\mathbb Q$-factorial, is never used.

## The repaired paired-ray neighbour

We use the following precise form of the neighbour statement in the diagram method:

**Neighbour lemma.** On a class-LT threefold with finite polyhedral Mori cone, all extremal rays divisorial, and every proper two-dimensional face big, a repeated-prime pair $\{R_1,R_2\}$ in Picard rank at least three has a neighbouring ray $Q$ with unique exceptional prime such that both $Q+R_1$ and $Q+R_2$ are two-dimensional faces.

The proof is [Nikulin–Shokurov, proof of Lemma 1.3.4, pp. 12–14](https://arxiv.org/pdf/alg-geom/9401010v2#page=12). The printed lemma's weak hypothesis must not be used without inspecting its proof: in the comparison step on printed p. 13 it invokes bigness of a two-dimensional face to derive $tt_1<4$. Our preceding section supplies exactly that input. The remaining proof uses polyhedral adjacency, the exceptional two-dimensional curve cones, and disjointness of repeated-prime surfaces. It requires no bigness of a face of dimension greater than two. Thus the stated version, with explicit bigness of all proper two-dimensional faces, is the version used here.

For precision, the source proof has two branches. If there is another repeated-prime pair, Lemma 1.3.3 supplies an adjacent ray meeting its prime; disjointness of repeated-prime surfaces and the two-dimensional curve cones then make that ray disjoint from the chosen prime and yield adjacency to both chosen rays by an effective-divisor perturbation. This branch uses no assertion about the Kodaira dimension of a three-dimensional face. With only one repeated-prime pair, the same perturbation handles a ray disjoint from its prime. In the remaining case the proof chooses adjacent pairs $R_1+Q_1$ and $R_2+Q_2$. Proposition 1.2.1 is used on these two-dimensional faces to obtain the strict products $tt_1<4$ and its counterpart. Those inequalities give opposite coefficient orders for the intersection curves inside the chosen prime; the final contradiction is convex geometry in a three-dimensional linear span, not a contraction of a three-dimensional Mori face. These are the only extra bigness inputs in the proof.

The neighbour is globally unique in its exceptional prime: the source states that it belongs to no pair of type $B_2$, and Lemmas 1.2.3–1.2.4 identify every repeated exceptional prime with exactly such a pair. The class-LT hypothesis also persists literally, not just by analogy: [§4.1, printed p. 35](https://arxiv.org/pdf/alg-geom/9401010v2#page=35) states that sequences of divisorial extremal contractions from a smooth Calabi–Yau threefold give $\mathbb Q$-factorial canonical models in class LT; the same statement is repeated at the start of [§5, printed p. 46](https://arxiv.org/pdf/alg-geom/9401010v2#page=46). Our induction uses only such contractions, and the previous section independently supplies the big semiample supporting class for every newly exposed ray.

Contract this neighbouring $Q$. By the preceding section the new model satisfies the full invariant. The images of $R_1,R_2$ are distinct extremal rays, because the two faces $Q+R_i$ give quotient extremal rays. Their contractions are divisorial and their exceptional prime is the image of their common old prime. They therefore remain a repeated-prime pair. Distinctness also follows because the old paired two-dimensional face does not contain $Q$ and meets its linear span only in itself.

## Termination at Picard rank two

If a repeated-prime pair exists initially, the neighbour lemma and the preservation step can be repeated while the Picard number is at least three. Each step lowers that number by one and preserves the pair.

At Picard rank two, the two paired rays generate the entire Mori cone. Their common effective exceptional prime $E$ has negative intersection with both generators. Hence it has negative intersection with every nonzero curve class in the cone, including $H^2$ for an ample $H$. This contradicts $EH^2>0$ for an effective nonzero prime.

There can therefore be no repeated-prime pair on the original $X$.

Finally, if any nonzero nef nonbig class existed on $X$, rational polyhedrality and nonnegative mixed nef intersections would give a rational nonzero nef nonbig class in a rational face. Its dual proper Mori face would be nonbig. With all repeated primes now absent, the face lemma excludes that face. Thus every nonzero nef class is big, proving the second assertion.

## Scope

The invariant comes from the original smooth threefold's Chern localization. Intermediate models require neither a new orbifold-Chern semiampleness theorem nor general nef abundance. Effective-nef semiampleness is applied only after pullback to the original smooth $X$.

The starting theorem assumes a finite rational polyhedral cone whose extremal rays are all actual divisorial contractions. Applying it to the general high-rank problem requires the prior rational-polyhedral and nonbig-facet reductions. It does not treat a smooth threefold with a small contraction, nor does it bound $h^{2,1}$ when the Picard number is bounded.
