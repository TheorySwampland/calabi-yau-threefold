# Chern-null polyhedral reduction

Date: 2026-10-13. Scope updated: 2026-10-27. The complete Type III numerical bridge restores divisorial-wall finiteness on a nonfibred threefold through the effective-nef-sum theorem. With no small contraction, the finite-hyperplane reduction proves rational polyhedrality. The previously recorded [paired-prime elimination](chern-null-paired-elimination.md) then closes the high-rank branch; the rational Chern-null ray below is an intermediate contradiction setup, not a remaining case. The deductions are pending independent review; no literature priority is asserted.

## Result

Let $X$ be a smooth simply connected projective Calabi–Yau threefold. Put

\[
V=N^1(X)_{\mathbf R},\qquad C=\operatorname{Nef}(X),\qquad
P(D)=D^3,\qquad c(D)=c_2(X)D.
\]

Suppose that $X$ has no proper algebraic fibre space structure, has no small extremal contraction, and has $\rho(X)\ge19$. The [complete numerical bridge](complete-type-iii-numerical-bridge.md#fixed-source-cube-growth) verifies condition (G) for every primitive type-III contraction. The [infinite-contraction fibration theorem](infinite-contraction-fibration.md) therefore makes their set finite on this nonfibred $X$. Type-II finiteness and the absence of small contractions make the entire set of primitive birational contraction walls finite. Then $C$ is rational polyhedral. More precisely, if $f_1,\ldots,f_r$ generate the finitely many rays of primitive divisorial contractions, then

\[
\boxed{C=\{D\in V:Df_i\ge0\ (1\le i\le r),\ c(D)\ge0\}.}
\tag{1}
\]

Some listed inequalities can be redundant. Dually,

\[
\boxed{\overline{\operatorname{NE}}(X)
=\sum_{i=1}^r\mathbf R_{\ge0}f_i+\mathbf R_{\ge0}c_2(X).}
\tag{2}
\]

Here $c_2(X)$ in (2) means its numerical curve class. The formula does not assert beforehand that this class is represented by a curve spanning an extremal ray.

If $\rho(X)>40$, there is consequently a nonzero rational nef divisor $D$ such that

\[
D^3=0,\qquad c_2(X)D=0,\qquad
H^0(X,\mathcal O_X(mD))=0\quad(m>0)
\tag{3}
\]

after making $D$ Cartier. These are intermediate consequences of assuming nonfibredness. The nonbig-facet argument and the previously recorded paired-prime elimination, applied below, make that assumption impossible when $\rho(X)>40$. Thus a smooth simply connected projective Calabi–Yau threefold with $\rho(X)>40$ and no small extremal contraction admits a proper algebraic fibration, without a strict-Chern-positivity assumption.

For $\rho(X)>36$, the whole Chern-null face

\[
Z=C\cap c^\perp
\tag{4}
\]

is nonbig. Thus, in the intermediate contradiction setup with $\rho(X)>40$ and $e(X)<0$, $Z$ is exactly one rational ray and every nonzero class on it has numerical dimension one. This assertion uses the numerical-dimension-two deduction in [exceptional-surface.md](exceptional-surface.md). It does not prove effectivity of that ray; the final paired-prime elimination excludes the setup itself and does not require $e(X)<0$.

## Input and scope

The following existing deductions are used without repeating their proofs.

* The [complete numerical bridge](complete-type-iii-numerical-bridge.md#fixed-source-cube-growth) gives $(-E^3)_+\le(\frac{13}{2}C_0+18)H^2E$ for every primitive type-III divisor on fixed $(X,H)$. Thus [infinite-contraction-fibration.md](infinite-contraction-fibration.md) constructs an effective integral nef divisor of zero cube from any infinite type-III family; log abundance would give a proper fibration. Nonfibredness excludes such a family. Primitive type-II contractions are finite by [Uehara, Remark 1.5](https://arxiv.org/pdf/math/0312498#page=7); together with absence of small contractions, this supplies the required finite set of birational walls.
* [high-rank-cubic-boundary.md](high-rank-cubic-boundary.md) proves that, for $\rho\ge19$, a nonzero nef class $\alpha$ with $\alpha^3=0$ and $c(\alpha)>0$ on a nonfibred threefold has infinitely many primitive birational walls in every neighbourhood of its ray. This uses arithmetic approximation on the actual nonconical intersection cubic and rational-nef semiampleness with positive Chern pairing. It applies also when $\alpha$ is a singular point of the projective cubic.
* The nef cone is locally rational polyhedral away from $P=0$, and its big faces are contractible. See [Nikulin–Shokurov, §4.1, pp. 34–35](https://arxiv.org/pdf/alg-geom/9401010v2#page=35). In particular, each big boundary point lies on the supporting hyperplane of a primitive birational contraction.
* Miyaoka nonnegativity gives $c\ge0$ on $C$. The functional $c$ is not identically zero here: a smooth Calabi–Yau threefold with $c_2\equiv0$ is a finite étale quotient of an abelian threefold, hence is not simply connected. This is recalled, with the classification, in [Oguiso–Sakurai, p. 2 and Theorem 0.1](https://arxiv.org/pdf/math/9909175#page=2).

The derived inputs remain pending their separately stated review. The conclusion of this note inherits that status. Absence of small contractions alone is not used to infer finiteness of the divisorial walls. More generally, the same proof applies whenever the entire set of primitive birational contraction walls is known to be finite.

## Finite-hyperplane lemma

Let $K\subset W$ be a full-dimensional closed convex cone in a finite-dimensional real vector space. Let $\ell_1,\ldots,\ell_s$ be nonzero linear forms such that $K\subset\{\ell_j\ge0\}$ for every $j$, and suppose

\[
\partial K\subset\bigcup_{j=1}^s\ker\ell_j.
\tag{5}
\]

Then

\[
K=\bigcap_{j=1}^s\{\ell_j\ge0\}.
\tag{6}
\]

To prove this, write $Q$ for the right side and choose $h\in\operatorname{int}K$. Every $\ell_j(h)>0$, since a nonzero supporting form cannot vanish at an interior point. If $x\in Q\setminus K$, then for sufficiently small $\varepsilon>0$ the point $x_\varepsilon=(1-\varepsilon)x+\varepsilon h$ still lies outside the closed set $K$, and lies in $\operatorname{int}Q$. The segment from $h$ to $x_\varepsilon$ crosses $\partial K$ at a point where all $\ell_j$ are strictly positive, contrary to (5). This proves (6). If the forms are rational, $K$ is rational polyhedral.

No density of big boundary points at $c=0$ is needed. The extra hyperplane $c=0$ covers that entire remaining boundary at once.

## Proof of polyhedrality

List the primitive birational contraction rays as $\mathbf R_{\ge0}f_i$. They are rational and divisorial under the assumptions. A nonzero nef boundary point $\alpha$ has one of the following two forms.

* If $\alpha^3>0$, the big-boundary input places it on one of the hyperplanes $f_i^\perp$.
* If $\alpha^3=0$, then $c(\alpha)=0$. Otherwise the high-rank cubic-boundary criterion would produce infinitely many primitive birational walls, contradicting finiteness.

Consequently,

\[
\partial C\subset c^\perp\cup\bigcup_{i=1}^r f_i^\perp.
\tag{7}
\]

All these hyperplanes are rational and supporting; $c^\perp$ is a genuine hyperplane because $c\ne0$. Apply the finite-hyperplane lemma to obtain (1). Polyhedral duality gives (2).

This is a global statement about $C$. It is stronger than local polyhedrality away from the intersection cubic. It also identifies the possible additional dual ray: every extremal ray of the Mori cone is either an actual divisorial contraction ray or the ray of $c_2(X)$. If $Z$ has codimension at least two, $c\ge0$ is redundant in (1), and the Mori cone is generated entirely by the divisorial contraction rays.

The last assertion follows either by the face correspondence for polyhedral cones or directly: an irredundant nonzero inequality in a full-dimensional polyhedral cone defines a facet. Thus $c\ge0$ could be necessary only if $Z$ were a facet.

## Rational null divisor and null-face dimension

[Nikulin–Shokurov, Theorem 0.1′](https://arxiv.org/pdf/alg-geom/9401010v2#page=2) now applies with its actual finite-polyhedral hypothesis satisfied. If $\rho>40$, it provides a nonzero rational nef class $D$ with $D^3=0$. A rational nef class with $c(D)>0$ would be semiample and give a proper fibration, so $c(D)=0$.

If a positive multiple of $D$ were effective, threefold log abundance would make $D$ semiample, again giving a proper fibration. This proves (3). The distinction is exact: rationality has been proved, whereas effectivity has not.

For $\rho>36$, $Z$ contains no big class. Indeed, because $Z$ is rational polyhedral, any big real point would be approximated inside $Z$ by a big rational nef point. Base-point freeness would then produce a birational $c_2$-contraction. The finite-fundamental-group classification yields $\rho\le36$; see [Oguiso–Sakurai, Theorem 3.4](https://arxiv.org/pdf/math/9909175) and its refinement in [Gleißner–Kotonski, Theorem 1.1](https://arxiv.org/pdf/2204.01414), with the explicit rank calculation recorded in [nef-lattice-budget.md](nef-lattice-budget.md). This contradicts the rank assumption.

Thus every nonzero rational class in $Z$ has numerical dimension one or two. If $e(X)<0$, the result of [exceptional-surface.md](exceptional-surface.md) makes a rational numerical-dimension-two nef divisor semiample. The nonfibred hypothesis therefore excludes such a class.

If $Z$ contained two independent rays, rational polyhedrality would give independent nonzero rational nef classes $D_1,D_2$ in $Z$. Neither can have numerical dimension two or three, so $D_i^2\equiv0$. For an ample $H$, the Lorentzian form $q_H(A,B)=HAB$ makes these two classes independent future null vectors. Hence

\[
HD_1D_2>0,\qquad H(D_1+D_2)^2>0.
\]

Their sum is nef, Chern-null, and nonbig, so it has numerical dimension two, a contradiction. Therefore $\dim Z=1$. Nonzero $Z$ was supplied by the rank-$40$ theorem, proving the asserted unique rational numerical-dimension-one ray. All other nonzero nef classes are big, because any nonbig class has zero Chern pairing by (7).

## Completion of the high-rank branch

The finite-hyperplane proof derives rational polyhedrality from nonfibredness, absence of small contractions, and the complete numerical bridge. Rationality alone does not convert the resulting divisor into an effective one. The further argument is the already recorded [paired-prime elimination](chern-null-paired-elimination.md), whose finite-cone theorem uses Chern localization, prime/ray incidence, and divisorial induction. It does not use an exhaustive smooth-centre classification, normality of every exceptional prime, or the former unrestricted conic cube formula.

At $\rho>36$, the possible extra dual ray in (2) is supported by the nonbig face $Z$. The [nonbig-facet theorem](chern-null-facet-fibration.md) excludes $Z$ being a facet on a nonfibred $X$. Hence $c\ge0$ is redundant in (1), and every extremal ray of the Mori cone is an actual primitive divisorial contraction. This verifies the initial hypothesis of the finite-cone paired-prime theorem.

That theorem proves that every nonzero nef class is big: its inherited restriction makes a hypothetical nonbig face without a repeated prime produce an effective nef nonbig divisor by Perron–Frobenius. It then proves that every proper two-dimensional Mori face is big and contracts a globally unique neighbouring prime while preserving a chosen repeated-prime pair. The induction reaches the impossible rank-two configuration. Its use of the original smooth source and of big supporting classes is explicit in the recorded proof.

For $\rho>40$, the resulting absence of a nonzero nef cubic-zero class contradicts Nikulin–Shokurov's rank theorem. Thus the high-rank no-small-contraction branch is closed. This restores the deduction already recorded in the paired-prime note; the new numerical bridge repairs its former finite-wall dependency. No general numerical-dimension-one semiampleness statement is inferred.

The [active-facet calculation](chern-null-active-facet.md) remains a useful intermediate description: Chern localization makes every incident exceptional prime numerically trivial for $D$, and non-effectivity forces repeated type-III rulings. The final induction contracts primes outside a preserved pair. It does not contract one ruling of that pair and assume the intermediate model has no small contractions; that operation can create small curves. Nor does the induction need the normality or smoothing of the paired surface.

The source distinction is retained precisely. The proof of [Nikulin–Shokurov, Lemma 1.3.4](https://arxiv.org/pdf/alg-geom/9401010v2#page=13) needs bigness for the two-dimensional faces used in its intersection comparison. The [recorded neighbour argument](chern-null-paired-elimination.md#the-repaired-paired-ray-neighbour) supplies those faces by its preceding lemma, rather than assuming every face is big from nonfibredness. Definition 1.3.1 and §4.1 preserve class LT under the divisorial contractions used there, without an exceptional-normality hypothesis. The broader small-contraction and bounded-Picard-rank moduli branches remain outside this conclusion.

Status: complete deduction as written, conditional on the cited research-unit results and pending independent review. No commit or forum communication was made.
