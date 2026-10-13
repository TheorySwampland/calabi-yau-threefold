# Finite birational quotient regularization

Date: 2026-10-14. Status: new deduction, pending independent review. The purpose is to extend [rationally connected quotient boundedness](rationally-connected-quotient-bound.md) from regular group actions to finite subgroups of the birational automorphism group.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold. Let $G\subset\operatorname{Bir}(X)$ be finite and faithful. Let $Y$ be a projective model of the invariant field $\mathbf C(X)^G$.

**Theorem.** If $Y$ is uniruled, the Hodge sum of $X$ is uniformly bounded. When $\pi_1(X)$ is finite, both $|G|$ and $|\pi_1(X)|$ are uniformly bounded in this class.

The property of $Y$ being uniruled depends only on its birational class. The theorem does not require a regular $G$-action on a smooth Calabi–Yau model, or an equivariant smooth resolution of the quotient. It does require a genuine finite subgroup and its invariant field; a generically finite rational map to a rationally connected variety alone does not suffice.

## A terminal model with regular action

Every element of $\operatorname{Bir}(X)$ is an isomorphism in codimension one. This is the minimal-model fact underlying [Kawamata, *Flops connect minimal models*, Theorem 1](https://arxiv.org/pdf/0704.1013), applied to smooth projective $K$-trivial threefolds.

Choose a very ample effective divisor $A$ on $X$, and form the actual divisor
\[
M=\sum_{g\in G}g^*A,
\tag{1}
\]
where each pullback is the strict transform. Codimension-one functoriality makes $M$ invariant as a Weil divisor, not only numerically invariant. On smooth $X$ it is Cartier. Each summand has a movable linear system. The identity summand is $A$, so $M$ is movable and big.

For sufficiently small rational $\epsilon>0$, a general effective representative gives a klt pair $(X,\epsilon M)$. The directed program is an all-small sequence of smooth projective flops: movability excludes divisorial contractions, bigness excludes a fiber-type outcome, and effective-directed threefold termination applies. On its final smooth model $Z$, the transform of $M$ is nef and big. Its section ring is finitely generated and its ample model
\[
W=\operatorname{Proj}R(X,M)
\tag{2}
\]
is projective and normal. These are the same directed-flop and basepoint-free inputs used in [the quotient transport](rationally-connected-quotient-bound.md#smooth-small-resolution-by-directed-flops).

No prime of $X$ is contracted by the rational map to $W$. Indeed, fix a prime $D$. For each $g\ne1$, choose a section of $g^*A$ that is nonzero at the generic point of $D$, and multiply them to obtain $t$. The product subsystem
\[
t\,H^0(X,A)\subset H^0(X,M)
\]
restricts on a dense open subset of $D$ to the very ample system $|A|$ multiplied by a nowhere-zero factor. Therefore the image of $D$ under $|M|$, and hence under the full section ring, has dimension two. This holds for every prime.

Consequently the induced morphism
\[
h:Z\longrightarrow W
\tag{3}
\]
is small. The compatible rational volume form has zero divisor on $W$, so $K_W=0$ is Cartier. Since $X\dashrightarrow W$ is an isomorphism in codimension one, every exceptional divisorial valuation over $W$ is exceptional over smooth $X$, with the same discrepancy. Thus $W$ is terminal Gorenstein, and (3) is a smooth small crepant resolution.

The divisor invariance in (1) gives an action on its entire section ring, hence a regular faithful action on $W$. Faithfulness follows on its function field. Thus
\[
q:W\longrightarrow V=W/G
\tag{4}
\]
is a finite projective quotient whose function field is $\mathbf C(X)^G$. The resolution $Z$ need not carry the regular $G$-action.

## The quotient pair remains in the boundedness theorem

Let $B$ be the divisorial branch boundary of (4), with coefficient $1-1/e$ at ramification index $e$. Since $K_W=0$ and the finite group acts on its volume form through a finite character,
\[
K_V+B\sim_{\mathbf Q}0.
\]
A suitable invariant tensor power of the volume form gives the required $\mathbf Q$-Cartier log canonical divisor. The finite discrepancy formula makes $(V,B)$ klt, because $W$ is terminal.

The proof of [rationally-connected-quotient-bound.md](rationally-connected-quotient-bound.md) applies unchanged to this initial cover with a smooth small resolution. More explicitly:

* The standard-coefficient index theorem makes $(V,B)$ uniformly $\epsilon$-lc.
* If $V$ is rationally connected, its labeled branch pair has a bounded model isomorphic in codimension one.
* Normalizing that model in $\mathbf C(W)=\mathbf C(X)$ gives a terminal Gorenstein cover still isomorphic in codimension one to smooth $X$.
* The movable-trace argument gives a smooth small resolution connected to $X$ by flops.
* In the simply connected case, deleting the bad quotient strata removes only codimension-two subsets of that smooth resolution. The full deck group therefore equals the orbifold group with the prescribed meridian powers.
* Finite topological stratification bounds that group, and [finite-cover intersection boundedness](finite-cover-intersection-bound.md) bounds the Betti numbers of the small resolution.

Thus rational connectedness of the quotient gives the claimed Hodge bound for simply connected $X$, even though the initial action on $X$ was only birational.

## From uniruledness to rational connectedness

Suppose $X$ is simply connected and $V$ is uniruled. Compose the generically finite rational map $X\dashrightarrow V$ with the maximal rationally connected fibration of a resolution of $V$. Its base is nonuniruled and has dimension strictly less than three.

[Kollár–Larsen, Theorem 3](https://math.nyu.edu/~tschinke/.manin/final/kollar/kollar.pdf#page=2) says that a dominant rational map from smooth simply connected Calabi–Yau $X$ to a nonuniruled base factors generically finitely through a direct Calabi–Yau factor of $X$. Here $X$ has no nontrivial product decomposition: in dimension three a nontrivial decomposition would have a one-dimensional factor, contrary to simple connectivity. Hence the base has dimension zero. This proves that $V$ is rationally connected.

This use of the rational-map theorem avoids applying the regular-action version of the Reid–Tai criterion to a birational action at points where it is not defined.

## Lift through a finite universal cover

Assume $\pi_1(X)$ is finite, and let $\widetilde X\to X$ be its finite étale universal cover. Each $g\in G$ is an isomorphism between dense Zariski open subsets $U_g,V_g\subset X$ whose complements have codimension at least two. Therefore
\[
\pi_1(U_g)\simeq\pi_1(X)\simeq\pi_1(V_g),
\]
and the restricted covers from $\widetilde X$ are their universal covers.

Every such isomorphism lifts to an isomorphism of these restricted universal covers, with exactly $|\pi_1(X)|$ choices. The lifts are algebraic: the pullback finite étale cover and its connected components are algebraic, and the covering-space identification is the corresponding finite étale isomorphism. Each lift defines a birational selfmap of $\widetilde X$. The collection of all lifts of all elements forms a finite group
\[
1\longrightarrow\pi_1(X)\longrightarrow\widetilde G
\longrightarrow G\longrightarrow1.
\tag{5}
\]
Equality of compositions holds on dense open subsets, hence as birational maps.

The invariant field of $\widetilde G$ is again $\mathbf C(X)^G$, so its quotient is uniruled. Applying the simply connected result to $(\widetilde X,\widetilde G)$ gives
\[
|\pi_1(X)|\,|G|=|\widetilde G|\le M.
\]
The finite étale Hodge injection gives the Hodge bound on $X$.

If $\pi_1(X)$ is infinite, its Hodge sum is already at most $22$ by [geometric-reduction.md](geometric-reduction.md#infinite-fundamental-group). This finishes the theorem.

## Scope

A deck involution visible only birationally across a small resolution is now within the quotient argument whenever its quotient is uniruled. This can be useful for a transition model without first finding a smooth equivariant phase.

The construction regularizes a finite birational group on a terminal model with a smooth small resolution. It does not prove that arbitrary infinite birational automorphism groups are bounded or regularizable on one such model. Nor does it produce a finite birational symmetry on an arbitrary Calabi–Yau threefold. The universal Hodge-bound problem remains open.
