# Bounded-degree morphism to a rationally connected target

Date: 2026-10-23. Status: new deduction from published log-Calabi–Yau boundedness and the accepted movable-volume theorem, pending independent review. The map is a proper generically finite morphism. It need not be finite or Galois, and the Picard number of the source is unrestricted.

## Result

Fix an integer $M\ge1$. Let $X$ be a smooth strict complex projective Calabi–Yau threefold admitting a proper generically finite morphism

$$
f:X\longrightarrow Y,\qquad 1\le\deg f\le M,
\tag{1}
$$

where $Y$ is a normal projective rationally connected threefold. There is a constant $V(M)$ and a nonzero integral big movable divisor $D$ on $X$ such that

$$
\boxed{\operatorname{vol}_X(D)\le V(M).}
\tag{2}
$$

Consequently this class, and its saturation under smooth projective deformations and smooth Calabi–Yau birational maps, is birationally and Hodge bounded. The conclusion follows from [movable-volume saturation](movable-volume-saturation.md), not from a claim that all original morphisms form a bounded family.

The Hodge conclusion also holds when $Y$ is merely uniruled. In particular it holds whenever the finite part of (1) has nonzero divisorial ramification. These conclusions do not require simple connectivity, a Galois closure, or a nonzero ramification hypothesis in the rationally connected case.

The constant depends on the covering-degree bound. No existence of (1) with a uniform degree for arbitrary $X$ is asserted. A dominant rational map with a base locus is outside the theorem.

## Canonical Stein source

Take the Stein factorization

$$
X\xrightarrow{b}Z\xrightarrow{p}Y,
\qquad p\text{ finite of degree }\delta\le M.
\tag{3}
$$

Here $Z$ is normal and projective, and $b$ is birational. A nowhere-zero algebraic top form $\Omega_X$ defines a rational top form $\Omega_Z$. At every prime divisor of $Z$, the birational morphism is an isomorphism at its generic point, so $\operatorname{div}_Z\Omega_Z=0$. Thus $K_Z=0$ is a Cartier Weil divisor. Its compatible pullback to $X$ is $K_X=0$, making $b$ crepant.

On any higher resolution through $X$, the discrepancies are those of a smooth source, and are nonnegative. Hence $Z$ is canonical and Gorenstein. In particular,

$$
A_Z(F)\ge1
\tag{4}
$$

for every divisorial valuation $F$ of $\mathbf C(Z)$. The morphism $b$ may have divisorial exceptional loci; no smallness claim is used.

## A quantitative norm boundary

Let $R_p$ be the effective ramification divisor of the finite map in codimension one, with coefficient $e_F-1$ at a prime of ramification index $e_F$. Define

$$
\Gamma=\frac1\delta p_*R_p.
\tag{5}
$$

For a prime $B$ on $Y$, write $f_i=[k(F_i):k(B)]$ for the residue degrees of the primes above it. Since $\sum_i e_if_i=\delta$, its coefficient is

$$
\gamma_B=1-\frac{\sum_i f_i}{\delta}
\in\left\{0,\frac1\delta,\ldots,\frac{\delta-1}{\delta}\right\}.
\tag{6}
$$

The support is exactly the divisorial branch support. Choose a rational top form $\omega$ on $Y$, set $K_Y=\operatorname{div}\omega$, and write

$$
p^*\omega=u\Omega_Z.
$$

The codimension-one ramification formula and the norm formula for principal divisors give the compatible divisor identity

$$
\boxed{\delta(K_Y+\Gamma)=\operatorname{div}_Y\operatorname{Nm}(u).}
\tag{7}
$$

In particular the pair is $\mathbf Q$-Gorenstein, with log-canonical index dividing $\delta$. This does not assume that $K_Y$ is separately $\mathbf Q$-Cartier.

The construction is [Fujino–Gongyo, Lemma 1.1 and its proof in §2](https://www.math.kyoto-u.ac.jp/~fujino/subadjunction5.pdf), with a quantitative discrepancy estimate. For clarity, that estimate can be computed directly. Let $E$ be a prime on a smooth birational model $\widetilde Y$, normalize this model in $\mathbf C(Z)$, and denote the valuations over $E$ by $F_i$, with indices $e_i$ and residue degrees $f_i$. If $k_E$ is the coefficient of $\operatorname{div}_{\widetilde Y}\omega$ at $E$, then

$$
v_{F_i}(u)=e_i(k_E+1)-A_Z(F_i).
\tag{8}
$$

Indeed the order of the pulled-back top form is $e_i k_E+e_i-1$, whereas the order of $\Omega_Z$ is $A_Z(F_i)-1$. Using the valuation formula for the norm in (7), and $\sum_i e_if_i=\delta$, gives

$$
\boxed{A_{Y,\Gamma}(E)
=\frac1\delta\sum_i f_iA_Z(F_i)
\ge\frac1\delta\ge\frac1M.}
\tag{9}
$$

Thus $(Y,\Gamma)$ is uniformly $1/M$-lc. Its nonzero boundary coefficients belong to a finite set depending only on $M$, and each is at least $1/M$. This is an averaged norm boundary; it is not the Galois branch formula $1-1/e$.

## Bounded target in codimension one

Suppose first that $\Gamma\ne0$. Rational connectedness of $Y$, (7), (9), and the lower bound on the positive coefficients are precisely the hypotheses of [Chen–Di Cerbo–Han–Jiang–Svaldi, Theorem 1.6 and Corollary 4.2](https://arxiv.org/pdf/1804.09127#page=3). The pairs $(Y,\Gamma)$ are log bounded modulo flops.

If $\Gamma=0$, put $I=\operatorname{lcm}(1,\ldots,M)$. Equation (7) gives $IK_Y\sim0$. The same paper's [Corollary 5.2](https://arxiv.org/pdf/1804.09127#page=22) bounds rationally connected klt Calabi–Yau threefolds of this fixed index modulo flops.

In either case, the meaning of boundedness modulo flops supplies a bounded collection of normal projective models $Y'$ with

$$
Y\dashrightarrow Y'
\quad\text{an isomorphism in codimension one}.
\tag{10}
$$

Choose a very ample Cartier divisor $A_{Y'}$ from a bounded projective presentation. There is a constant $v(M)$ with

$$
A_{Y'}^3\le v(M).
\tag{11}
$$

Only the bounded underlying target is needed below. There is no requirement to bound all finite covers of that target as algebraic families.

## Transport and the integral movable trace

Let $Z'$ be the normalization of $Y'$ in the field $\mathbf C(X)$. The induced morphism

$$
p':Z'\longrightarrow Y'
\tag{12}
$$

is finite of degree $\delta$. The models $Z$ and $Z'$ are isomorphic in codimension one: restrict (10) to a common open set with codimension-at-least-two complements, normalize that open set in the common extension field, and use preservation of codimension under a finite morphism.

Consequently every prime divisor on $Z'$ corresponds to a prime divisor on $X$. There may also be primes of $X$ exceptional for $b$; these do not correspond to primes on $Z'$. This distinction is essential when $f$ is generically finite but not finite.

The divisor

$$
A'=(p')^*A_{Y'}
$$

is ample Cartier and globally generated, with

$$
(A')^3=\delta A_{Y'}^3\le Mv(M).
\tag{13}
$$

Take a common projective resolution $W\xrightarrow{a}X$, $W\xrightarrow{q}Z'$. Define the integral Cartier divisor class $D=a_*q^*A'$ on the smooth $X$. A general member of $|A'|$ avoids the centres of the finitely many divisors on $W$ relevant to this pushforward, so $D$ is its strict transform. More generally the whole pulled-back system has no fixed prime on $X$: for the valuation of any such prime, a globally generated system has a member whose divisor avoids its centre on $Z'$. Thus $D$ is movable.

There is exact equality of section rings

$$
\boxed{R(X,D)=R(Z',A').}
\tag{14}
$$

For one inclusion, an effective Cartier divisor $\operatorname{div}(g)+mA'$ pulls back effectively to $W$ and pushes forward effectively to $X$. For the other, if $\operatorname{div}_X(g)+mD$ is effective, its inequalities at the primes corresponding to every prime of $Z'$ give $\operatorname{div}_{Z'}(g)+mA'\ge0$. Normality of $Z'$ then makes $g$ a section of $mA'$. The additional prime inequalities on $X$ impose no extra restriction on a section already regular on $Z'$, by the first inclusion. This proves (14) without assuming that $X\dashrightarrow Z'$ is small.

Equations (13)–(14) prove

$$
\operatorname{vol}_X(D)=(A')^3\le Mv(M),
$$

so $V(M)=Mv(M)$ is admissible in (2). Accepted smooth movable realization gives a nef big integral endpoint with this same cube. The established bounded-volume theorem gives the stated birational and Hodge bounds, and movable-volume saturation gives the deformation-and-birational extension.

In Picard rank one, $D$ is ample. If $L$ generates the free ample ray, $D\equiv aL$ with an integer $a\ge1$, so $L^3\le V(M)$ as well. The general-rank theorem itself does not need this additional conclusion.

## Uniruled and ramified target

The [uniruled-target reduction](finite-map-uniruled-base.md) proves that if $\pi_1(X)$ is finite, any uniruled threefold dominated by $X$ is rationally connected. It applies Lazić–Peternell's lower-dimensional rational-image theorem to a hypothetical positive-dimensional non-uniruled MRC base. The original morphism and its degree in (1) remain unchanged. Thus the present theorem applies.

If $\pi_1(X)$ is infinite, the accepted type K/A reduction already gives $h^{1,1}(X)+h^{2,1}(X)\le22$. Consequently the uniruled-target Hodge bound is the maximum of $22$ and the rationally connected bound. A uniform movable-volume conclusion for this entire infinite-fundamental-group subcase is not needed or claimed.

Finally suppose $R_p\ne0$, equivalently $\Gamma\ne0$, with no prior assumption on the target. Let $\mu:\widehat Y\to Y$ be a smooth projective resolution and $H$ an ample Cartier divisor on $Y$. Using the compatible Weil canonical divisor, (7) and projection formula give

$$
K_{\widehat Y}\cdot(\mu^*H)^2
=K_Y\cdot H^2
=-\Gamma\cdot H^2<0.
\tag{15}
$$

Every effective divisor has nonnegative intersection with the square of the nef class $\mu^*H$, and the same holds by continuity for a pseudoeffective divisor. Thus $K_{\widehat Y}$ is not pseudoeffective. [Boucksom–Demailly–Păun–Peternell, Corollary 0.3](https://arxiv.org/pdf/math/0405285#page=2) makes $\widehat Y$, and therefore $Y$, uniruled. The preceding paragraph proves the ramified assertion at arbitrary Picard rank.

## Complete-map consequence and remaining issue

Combine this theorem with [section-preserving volume replacement](section-preserving-volume-replacement.md) and [the rational-hyperplane-surface criterion](canonical-section-pencil-descent.md#a-rationally-connected-low-degree-image). For a minimum-volume nef class whose complete system is globally generated and whose complete map has degree four, five or six, there is an absolute Hodge bound. Small section count gives the explicit bounded-volume alternatives; large section count gives a rationally connected normalization of the image, and its induced proper morphism has degree at most six. The same reasoning allows zero Chern pairing by the weaker estimate $L^3\le6h^0(L)$.

For a system with base curves, resolving the rational map introduces a nonzero relative canonical divisor on the source. Its Stein finite source need not have the canonical trivial-volume-form property proved from (3). The effective norm boundary and its uniform discrepancy bound therefore do not automatically survive. General bounded-degree rational maps, complete-map degrees one through three without a target criterion, and existence of a universal bounded-degree morphism remain open. None of these gaps is removed by taking a Galois closure.

## Further continuation

The [rational-map criterion](rational-map-divisorial-base-criterion.md) now extends the theorem exactly when every source-exceptional divisor on a resolution maps to a curve or point of the target. This is equivalent to a same-degree morphism after smooth flops. The norm discrepancy lower bound in fact survives for all rational maps as a sub-pair statement; boundary effectiveness and extracted divisor inequalities remain separate obstacles.

## Subsequent projection consequence

The [negative-mass branch theorem](norm-negative-mass-branch-bound.md) now gives a separate Hodge criterion for rational maps with bounded target degree, exceptional-image support and negative norm mass. In the free high-Chern generically lci rank-six setting, the [exceptional discrepancy budget](minimum-selector-exceptional-discrepancy-budget.md) reduces the missing mass to point-plane images. The [fixed-target Cox theorem](fixed-target-cox-rigid-boundary-bound.md) and [uniform Mori chamber theorem](uniform-mori-chamber-rigid-boundary-bound.md), using the latter's stated Choi–Li–Zhou v7 input, close all normal canonical targets in that setting. The remaining target cases there are uniruled nonnormal targets and uniruled normal non-klt targets.

The [unramified normal-closure reduction](minimum-selector-unramified-normal-closure.md) further restricts the surviving conjugate-error case. These are additional projection results; they neither weaken the morphism hypothesis of the theorem above nor produce a universal bounded-degree morphism.
