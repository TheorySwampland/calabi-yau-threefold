# Chern-null polyhedral reduction

Date: 2026-10-13. Scope corrected: 2026-10-27. This note proves a finite-hyperplane reduction under an explicit finite-wall hypothesis, then separates rationality from effectivity. The former unrestricted deduction of that hypothesis from the absence of a fibration used contraction-finiteness inputs that do not cover vertical nonnormal exceptional divisors. The finite-hyperplane proof is retained; the unsupported automatic finite-wall step is withdrawn. The deductions are pending independent review; no literature priority is asserted.

## Result

Let $X$ be a smooth simply connected projective Calabi–Yau threefold. Put

\[
V=N^1(X)_{\mathbf R},\qquad C=\operatorname{Nef}(X),\qquad
P(D)=D^3,\qquad c(D)=c_2(X)D.
\]

Suppose that $X$ has no proper algebraic fibre space structure, has no small extremal contraction, and has $\rho(X)\ge19$. Assume additionally that only finitely many primitive type-III contraction rays occur on $X$. Type-II finiteness then makes the entire set of primitive birational contraction walls finite. Under these hypotheses, $C$ is rational polyhedral. More precisely, if $f_1,\ldots,f_r$ generate the finitely many rays of primitive divisorial contractions, then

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

after making $D$ Cartier. In particular, under the explicit finite-wall hypothesis the high-rank residual is a rational Chern-null non-effective divisor. Without that hypothesis, an infinite family of contraction walls outside the controlled conic scope remains an unresolved alternative.

For $\rho(X)>36$, the whole Chern-null face

\[
Z=C\cap c^\perp
\tag{4}
\]

is nonbig. Thus, when $\rho(X)>40$ and $e(X)<0$, $Z$ is exactly one rational ray and every nonzero class on it has numerical dimension one. This last assertion uses the numerical-dimension-two deduction in [exceptional-surface.md](exceptional-surface.md). It does not prove effectivity of that ray.

## Input and scope

The following existing deductions are used without repeating their proofs.

* Finiteness of the primitive type-III walls is an explicit hypothesis here. The argument in [infinite-contraction-fibration.md](infinite-contraction-fibration.md) constructs an effective nef divisor for an infinite family satisfying its cube-growth condition (G); the nef correction after finite discard is independent of that condition. The known normal, explicit conic and marked-germ classes satisfy (G). Its unrestricted application previously used the missing vertical nonnormal classification and is not a substitute for the present finite-wall hypothesis. Primitive type-II contractions are finite by [Uehara, Remark 1.5](https://arxiv.org/pdf/math/0312498#page=7); together with absence of small contractions, this supplies the required finite set of birational walls.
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

## Remaining issue

This proof replaces the finite-polyhedral hypothesis in the rank-$40$ rationality conclusion by the explicit finite-wall hypothesis. It does not establish that hypothesis for every nonfibred model with no small contraction, or convert its rational divisor into an effective one. Even after polyhedrality, a rational nef ray of numerical dimension one and Chern degree zero need not be treated as semiample without a further theorem or an effective representative.

At $\rho>36$, the whole possible defect is the nonbig rational face $Z$. At negative Euler characteristic and $\rho>40$, it is a single rational square-zero ray. The associated line bundles satisfy $\chi(X,\mathcal O_X(mD))=0$ for every $m$, so Riemann–Roch alone has no positive Euler term from which to extract a section. Neither the finite cone description nor Gordan's lemma supplies that missing section.

The further [nonbig-facet argument](chern-null-facet-fibration.md) treats a higher-dimensional boundary case: under its stated hypotheses, a nonbig facet yields an effective nef divisor by a Perron–Frobenius combination of exceptional divisors and hence a fibration. This forces $Z$ to have codimension at least two in the present high-rank nonfibred branch, but still leaves smaller faces and the single square-zero ray described above.

That note also proves that a reducible intersection cubic, rational polyhedral nef cone, and absence of small contractions force a fibration when $\rho\ge4$. Therefore the present nonfibred, no-small-contraction branch with $\rho\ge19$ has an irreducible intersection cubic. This removes the earlier global strict-Chern-positivity assumption from the reducible-cubic exclusion: the new step is the finite cone description, followed by an effective nef sum of its exceptional divisors.

The [active-facet calculation](chern-null-active-facet.md) further confines each rational Chern-null extremal nef ray. Orbifold Chern localization makes every incident exceptional prime numerically trivial for its divisor $D$. If $r=\operatorname{rank}q_D$, non-effectivity then requires at least $r$ exceptional primes with two distinct type-III rulings when $\nu(D)=1$, or at least $r-1$ when $\nu(D)=2$. These primes are integral Gorenstein del Pezzo surfaces of degree $1,2,4$, or $8$; normality requires the additional hypothesis in that calculation and is not automatic for an arbitrary pair. The same count gives $r\le\lfloor(\rho-1)/2\rfloor$ in numerical dimension one and $r\le\lfloor(\rho+1)/2\rfloor$ in numerical dimension two. Thus the remaining negative-Euler ray requires a definite exceptional configuration in addition to its square-zero and Chern-null equations. Contracting a paired ruling surface creates a small contraction on an intermediate singular model, so absence of small contractions on the original $X$ does not remove it.

A source distinction matters for any further attempt to eliminate a prime exceptional divisor supporting two divisorial rays. In [Nikulin–Shokurov, the proof of Lemma 1.3.4, PDF p. 13](https://arxiv.org/pdf/alg-geom/9401010v2#page=13), the inequality needed to eliminate such a configuration uses that every face has Kodaira dimension three. Absence of a proper fibration does not establish this for a noncontractible face supported by a non-effective nef divisor. The printed wording of Basic Theorem 1.3.2 should therefore not be used here as a shortcut across that gap. This note uses the rational-null conclusion of Theorem 0.1′, whose finite-polyhedral hypothesis has been verified, and does not assert that every face is contractible. The source does explicitly put smooth Calabi–Yau threefolds in its class LT in §4.1; failure to check the null face, rather than failure of that class membership, is the unresolved point in this proposed shortcut.

Status: complete deduction as written, conditional on the cited research-unit results and pending independent review. No commit or forum communication was made.
