# Hodge boundedness from a normal closure of nonmaximal Kodaira dimension

Date: 2026-10-28. Status: new conditional deduction, pending separate mathematical review. The argument does not require the normal closure to be unramified over the Calabi–Yau source. It does not prove that an arbitrary source admits a map with the required field-theoretic property.

## Result

Let $X$ be a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. Set $F=\mathbf C(X)$. The Kodaira dimension of a function field of transcendence degree three means the Kodaira dimension of any smooth projective model of that field.

**Theorem.** Suppose $K\subset F$ is a finite subextension of degree $e=[F:K]$, and let $L/K$ be its normal closure. Put $k=\kappa(L)$. Then $k\ge0$, and the following statements hold.

* If $k\in\{1,2\}$, $X$ has a smooth projective Calabi–Yau flop model with a fibration onto a base of dimension $k$. No bound on $e$ and no rational-connectedness hypothesis on a model of $K$ are needed.
* Fix $M\ge1$. If $e\le M$, $K$ has a rationally connected projective model, and $k=0$, the Hodge sum of $X$ has a bound depending only on $M$.

Consequently, bounded-degree maps to rationally connected targets with $\kappa(L)\le2$ form a uniformly Hodge-bounded class. The conclusion includes their smooth-birational and smooth-deformation saturation through the inherited movable-volume reduction.

The structural core is slightly more general: **any finite Galois extension $L/F$ with $\kappa(L)\in\{1,2\}$ forces a fibred smooth flop model of $X$**. The lower field $K$ is used only to obtain a bounded rationally connected quotient in the $k=0$ branch.

## Provenance and input

The old [unramified-normal-closure result](../../calabi-yau-threefold-hodge-bounds/work/minimum-selector-unramified-normal-closure.md), at source-unit commit `8fd695b`, already handles a normal closure whose normalization over smooth $X$ is unramified in codimension one. Purity then supplies an étale Calabi–Yau cover, and its uniruled-quotient Hodge bound is inherited from [finite birational quotient regularization](../../calabi-yau-threefold-hodge-bounds/work/birational-quotient-regularization.md). Those proofs are not re-audited here.

The present theorem replaces that unramified-cover condition by nonmaximal Kodaira dimension of the normal-closure field. Its positive-Kodaira-dimension branch uses horizontal prime divisors, not a claim that the cover is Calabi–Yau. Its zero-dimensional branch permits a canonical quotient model with divisorial crepant contractions from $X$; a smooth small resolution of the normal-closure model is not required.

The supplied *Minimal models and Mori fibre spaces for generalized log canonical Q-pairs*, 2026-09-24, source commit `1581d4c`, [Corollary `cor:ordinary`](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex), gives a nonextracting ordinary minimal model with improving discrepancies. The supplied *Log abundance in characteristic zero*, same source commit and date, [Theorem `thm:main`](../input/openai/log-abundance/sections/introduction.tex), makes its nef adjoint semiample. These are used in their stated scope.

The target boundedness and section-ring transfer are the same mechanisms used in [volume-reduction.md](volume-reduction.md). The only external bounded-target input is [Chen–Di Cerbo–Han–Jiang–Svaldi, Theorem 1.6 and Corollary 5.2, arXiv:1804.09127v2](https://arxiv.org/pdf/1804.09127): respectively, a fixed discrepancy and positive coefficient lower bound, or a bounded Calabi–Yau index, gives boundedness modulo flops for the rationally connected threefold class in question.

## A finite-group good model from the ordinary pair theorem

Let $G=\operatorname{Gal}(L/K)$ and $H=\operatorname{Gal}(L/F)$. For the more general structural core, use only the given group $H$ in the construction below. In the normal-closure setting, $G$ acts faithfully and transitively on the $e$ embeddings of $F$, so

$$
|G|\le e!.
\tag{1}
$$

Choose a smooth projective $G$-model $Y$ of $L$ resolving all conjugate rational maps to $X$. Such a model is obtained by resolving the finite collection of graphs equivariantly in characteristic zero. Fix a nowhere-zero three-form $\Omega_X$ on $X$ and denote its pullback, for the chosen inclusion $F\subset L$, by $\Omega$. This is a nonzero regular three-form on $Y$. Thus $\kappa(Y)\ge0$.

Let $q:Y\to Q=Y/G$ be the finite quotient and let $\Delta$ be its divisorial branch boundary. At a prime with inertia order $r$, its coefficient is $1-1/r$. The finite ramification formula gives

$$
K_Y=q^*(K_Q+\Delta).
\tag{2}
$$

The pair $(Q,\Delta)$ is klt. Its adjoint is pseudoeffective, because its finite pullback is effective up to linear equivalence. Apply the supplied ordinary minimal-model theorem to obtain

$$
Q\dashrightarrow Q_0,\qquad
\Delta_0=\text{strict pushforward of }\Delta,
\qquad D_0=K_{Q_0}+\Delta_0\text{ nef}.
$$

This map extracts no divisor and improves all log discrepancies, strictly for every contracted prime on $Q$. Let $Y_0$ be the normalization of $Q_0$ in $L$. It is normal projective and carries a regular $G$-action, with finite quotient $q_0:Y_0\to Q_0$.

Because $Q\dashrightarrow Q_0$ extracts no prime, every prime of $Q_0$ is represented on $Q$. Its ramification indices in $L/K$ have not changed. Hence its branch boundary is exactly $\Delta_0$, and

$$
K_{Y_0}=q_0^*D_0.
\tag{3}
$$

The lifted birational map $Y\dashrightarrow Y_0$ likewise extracts no divisor. To check its singularities, let $w$ be any divisorial valuation of $L$, let $v$ be its restriction to $K$, and let $r=r(w/v)$. The finite-cover discrepancy formula gives

$$
A_{Y_0}(w)=rA_{Q_0,\Delta_0}(v)
\ge rA_{Q,\Delta}(v)=A_Y(w).
\tag{4}
$$

Thus $Y_0$ is canonical. In fact it is terminal: a valuation exceptional over $Y$ already has $A_Y(w)>1$; a prime of $Y$ contracted in $Y_0$ lies over a contracted prime of $Q$ and receives the strict increase in (4). Canonical singularities suffice below.

Log abundance makes $D_0$ semiample. Equation (3) makes $K_{Y_0}$ semiample. The discrepancy comparison and nonextraction preserve the relevant section rings on common resolutions, so

$$
\kappa(Y_0,K_{Y_0})=\kappa(Y)=k.
\tag{5}
$$

The rational form $\Omega$ has an effective divisor on $Y_0$: every prime of $Y_0$ was already a prime of $Y$, where the form was regular. This construction supplies the required good model with a regular group action directly from the ordinary pair theorem; it does not assume that an arbitrary equivariant MMP terminates.

## The valuation identity for the source volume form

For a prime divisor $P$ on $Y_0$, write $w=\operatorname{ord}_P$, and let $v$ be the primitive divisorial valuation of $F$ obtained by restriction. Write $r=r(w/v)$. Then

$$
\boxed{\operatorname{ord}_P\Omega=rA_X(v)-1.}
\tag{6}
$$

Indeed, the order of $\Omega_X$ at $v$ is $A_X(v)-1$. Pullback multiplies that order by $r$ and adds the characteristic-zero different $r-1$. Smoothness of $X$ gives

$$
A_X(v)\in\mathbf Z_{\ge1},
\qquad
A_X(v)=1\ \Longleftrightarrow\ v\text{ is a prime divisor on }X.
\tag{7}
$$

In particular,

$$
\operatorname{ord}_P\Omega=0
\quad\Longrightarrow\quad r=1\text{ and }A_X(v)=1.
\tag{8}
$$

Formula (6) is applied to the actual rational top form, so no singular-normalization identification of its Kodaira dimension with the Iitaka dimension of a branch divisor is needed.

## Positive nonmaximal Kodaira dimension

Suppose $k\in\{1,2\}$. The semiample canonical divisor defines its connected-fiber morphism

$$
g:Y_0\longrightarrow T,\qquad\dim T=k.
$$

The group acts on the canonical section ring and hence on $T$. Choose $m>0$ and an ample Cartier divisor $A_T$ with $mK_{Y_0}\sim g^*A_T$. The pluriform $\Omega^m$ is a global section of this line bundle. Since $g_*\mathcal O_{Y_0}=\mathcal O_T$, that section descends to $T$. Therefore its zero divisor, and the support of $\operatorname{div}_{Y_0}\Omega$, are vertical over $T$.

Form the quotients

$$
X_0=Y_0/H,\qquad B=T/H.
$$

The induced morphism $f:X_0\to B$ has connected fibers. One may check this using finite-group invariants:

$$
f_*\mathcal O_{X_0}
=\bigl((T\to B)_*g_*\mathcal O_{Y_0}\bigr)^H
=\bigl((T\to B)_*\mathcal O_T\bigr)^H
=\mathcal O_B.
\tag{9}
$$

Every prime of $X_0$ horizontal over $B$ lifts to primes of $Y_0$ horizontal over $T$. Their $\Omega$-orders vanish, so (8) proves

$$
\boxed{\text{every horizontal prime of }X_0\to B
\text{ is represented by a prime divisor on }X.}
\tag{10}
$$

For completeness, this gives a divisor on $X$ of exact Iitaka dimension $k$. Choose an effective very ample Cartier divisor $A_B$ and transfer $f^*A_B$ through a common resolution of $X\dashrightarrow X_0$. The result is a nonzero integral movable divisor $D$ on $X$. The generated system on $B$ injects into its section ring, so $\kappa(X,D)\ge k$.

Conversely, a rational section of $mD$ has nonnegative order at every horizontal prime of $X_0$, by (10). It is therefore regular on the normal proper generic fiber of $f$. Its field of constants is $\mathbf C(B)$ by (9). All such sections, viewed as rational functions using the chosen vertical representative, consequently lie in $\mathbf C(B)$. This gives $\kappa(X,D)\le k$ and hence

$$
\kappa(X,D)=k.
\tag{11}
$$

The directed threefold MMP for a small effective klt multiple of $D$ uses only smooth projective flops: movability rules out negative divisorial steps, and pseudoeffectivity rules out a Mori-fiber outcome. On the nef endpoint, log abundance makes the transform of $D$ semiample. Its morphism is the required fibration of a smooth projective Calabi–Yau flop model of $X$.

The Hodge numbers of the fibered class are uniformly bounded by [Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 1.2/8.3](https://arxiv.org/html/2507.00973v1#S8). This argument used only the finite Galois extension $L/F$, so it proves the structural core stated above.

## Kodaira dimension zero

Now suppose $k=0$. Semiampleness gives $K_{Y_0}\sim_{\mathbf Q}0$. The effective divisor $\operatorname{div}_{Y_0}\Omega$ is a canonical divisor, so it must be zero: a positive multiple would otherwise be a nonzero effective principal divisor on a projective variety. Thus $K_{Y_0}=0$ is Cartier for this canonical-divisor choice.

Set again $X_0=Y_0/H$. Applying (8) to every prime gives simultaneously

$$
\boxed{Y_0\to X_0\text{ is quasi-étale, and every prime of }X_0
\text{ is represented on }X.}
\tag{12}
$$

The descended rational form on $X_0$ has zero divisor, so $K_{X_0}=0$ is Cartier. The finite-cover discrepancy formula makes $X_0$ klt; Cartier integrality then makes it canonical. These conclusions allow divisorial crepant contractions from smooth $X$. They do not assert that the normalization of the original $X$ in $L$ is unramified.

Assume now that $K$ has a rationally connected projective model and $e\le M$. The quotient $Q_0$ is rationally connected, because it has function field $K$. Put $n=|G|\le M!$. Its branch pair satisfies

$$
K_{Q_0}+\Delta_0\sim_{\mathbf Q}0,
\qquad
A_{Q_0,\Delta_0}(v)\ge\frac1n\ge\frac1{M!}.
\tag{13}
$$

The discrepancy bound follows by lifting a valuation to $Y_0$: its log discrepancy upstairs is at least one, and the ramification index is at most $n$. Every positive branch coefficient is at least $1/2$. If $\Delta_0\ne0$, the bounded-pair input gives a bounded model isomorphic to $Q_0$ in codimension one. If $\Delta_0=0$, the action on the one-dimensional space generated by $\Omega$ shows that $nK_{Q_0}\sim0$; the bounded-index input gives the same conclusion.

Choose such a bounded normal projective model $Q'$ and a very ample Cartier divisor $A$ with

$$
A^3\le v(M).
\tag{14}
$$

Normalize $Q'$ in $F$, obtaining $p:X'\to Q'$. Since $Q'$ and $Q_0$ are isomorphic in codimension one, every prime of $X'$ corresponds to one of $X_0$, and hence by (12) is represented on $X$. The ample generated divisor $p^*A$ has cube $eA^3$. Its transfer $D$ to smooth $X$ is integral and movable, and the prime-divisor inequalities give equality of section rings

$$
R(X,D)=R(X',p^*A),
\qquad
\operatorname{vol}_X(D)=eA^3\le Mv(M).
\tag{15}
$$

The two inclusions are the established transfer argument in [volume-reduction.md](volume-reduction.md#the-integral-movable-divisor): generated sections transfer to $X$, while every prime inequality on $X'$ is present on $X$. The inherited [movable-volume boundedness theorem](../../calabi-yau-threefold-hodge-bounds/work/movable-volume-saturation.md) now proves the required Hodge bound.

## Comparison with the intrinsic extraction support

Use the [source divisor saturation](extraction-production.md#source-divisor-saturation) of the target field $K$. It supplies a smooth projective target $S_*$ on which **every prime divisor of $X$ has a divisorial center**. Let $E_*$ be the reduced images of primes of its finite normalization in $F$ that are exceptional over $X$. The linked result proves that $\kappa(S_*,E_*)$ is the minimum extraction-support Iitaka dimension across smooth projective models of $K$.

There is a direct comparison

$$
\boxed{\kappa(S_*,E_*)\le\kappa(L).}
\tag{16}
$$

Choose a smooth projective $G$-model $W$ mapping to $S_*$ and to all conjugate copies of $X$. Every conjugate $g\Omega$ is regular on $W$, so

$$
\eta=\prod_{g\in G}g\Omega
\in H^0(W,|G|K_W)
\tag{17}
$$

is a nonzero pluriform. Let $\pi:W\to S_*$ be the generically finite map. Every prime in the full support of $\pi^*E_*$ is contained in $\operatorname{div}\eta$.

To prove this, first consider a prime lying over the generic point of a component of $E_*$. By definition some extension of that target valuation to $F$ is exceptional over $X$. Transitivity of the normal-closure group on extensions gives a conjugate $g\Omega$ with strictly positive order at the chosen prime, by (6)–(7). All other factors have nonnegative order. Second, consider a prime whose center on $S_*$ has codimension at least two. Its restricted valuation on $F$ cannot be a prime on $X$, by the saturation property. Formula (6) again gives a positive order, already for $\Omega$ itself.

There is consequently a rational $c>0$ with

$$
c\pi^*E_*\le\operatorname{div}\eta.
\tag{18}
$$

Monotonicity of Iitaka dimension, its invariance under positive rational rescaling, and invariance under dominant generically finite pullback yield (16). The case $E_*=0$ follows from the convention $\kappa(0)=0$ and $\kappa(L)\ge0$.

The full-pullback argument is where source saturation is essential: merely listing the exceptional primes of a finite normalization would miss primes on $W$ lying over codimension-two target centers. Equation (16) also proves the contrapositive structural obstruction

$$
\kappa(S_*,E_*)=3\quad\Longrightarrow\quad L\text{ is of general type}.
\tag{19}
$$

The converse is not proved. A general-type normal closure can in principle have nonbig extraction support.

## Remaining obstruction

For a source with no fibred smooth Calabi–Yau birational model, every finite Galois extension of $F$ has Kodaira dimension zero or three. In particular, among bounded-degree maps to rationally connected targets, any sequence outside the proved Hodge-bounded class must have general-type normal closures.

This gives a field-theoretic obstruction that is invariant under changing the target model. It does not give an upper bound for the canonical volume or Betti numbers of a general-type closure. Nor does bounded extension degree alone control those invariants. A non-Galois cover of $X$ of Kodaira dimension one or two is insufficient for the positive branch unless its relevant Galois closure still has nonmaximal Kodaira dimension; the quotient descent is essential to the proof.

The unrestricted Hodge problem remains open. A useful next step is to force non-general-type normal closure for a bounded-degree rational-map construction, or to control the general-type closure by information intrinsic to the original Calabi–Yau source.
