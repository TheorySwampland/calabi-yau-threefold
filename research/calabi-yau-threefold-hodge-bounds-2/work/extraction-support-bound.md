# Hodge boundedness from nonbig extraction support

Date: 2026-10-28. Status: new general criterion with complete derivation below, pending separate mathematical review. For a bounded-degree rational map to a rationally connected threefold, nonbigness of the reduced support of extracted-divisor images suffices for a uniform Hodge bound. No sign condition on the canonical norm boundary and no initial simple-normal-crossing hypothesis are imposed.

## Result

Let $X$ be a smooth connected complex projective threefold satisfying

$$
K_X\simeq\mathcal O_X,
\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
$$

Let $\phi:X\dashrightarrow S$ be a dominant generically finite rational map, where $S$ is a smooth projective threefold, and put

$$
e=[\mathbf C(X):\mathbf C(S)].
$$

Let $p:Z\to S$ be the normalization in $\mathbf C(X)$. Define the reduced divisor

$$
E=\bigcup_{F\in\mathcal E_X(Z)}p(F),
\qquad
\mathcal E_X(Z)=\{F\subset Z\text{ prime}:\operatorname{codim}_X\operatorname{cent}_X(F)\ge2\}
\tag{1}
$$

on $S$. Thus a target prime belongs to $E$ if at least one prime above it is exceptional over $X$; mixed exceptional and nonexceptional sheets are included. The divisor $E$ may be zero.

**Theorem.** The following conclusions hold.

* If $\kappa(S,E)\in\{1,2\}$, a smooth projective Calabi–Yau flop model of $X$ admits a fibration onto a base of dimension $\kappa(S,E)$. This assertion needs neither rational connectedness of $S$ nor a uniform bound for $e$.
* Fix $M\ge1$. If $S$ is rationally connected, $e\le M$, and $E$ is not big, then $X$ admits an integral big movable divisor of volume at most a constant $V(M)$. In particular this collection is birationally and Hodge bounded. The same conclusions hold after arbitrary finite chains of smooth projective deformations and smooth Calabi–Yau birational maps.

For an effective divisor, nonbigness is equivalent to $\kappa\in\{0,1,2\}$; use $\kappa(S,0)=0$. Neither the number of components of $E$, their degrees, the source Picard number, nor any coefficient of a negative norm boundary enters $V(M)$.

The theorem does not provide a uniformly bounded-degree map with nonbig extraction support for an arbitrary $X$.

## Norm divisor

Fix a nowhere-zero volume form $\Omega_X$. On $Z$ it defines the effective Weil canonical divisor

$$
K_Z^\Omega=\sum_{F\subset Z}(A_X(F)-1)F,
$$

where $A_X$ is the log discrepancy over smooth $X$. It is an integer at least one, and it equals one precisely when the valuation is represented by a prime divisor on $X$. Define

$$
\Gamma=\frac1e p_*(R_p-K_Z^\Omega).
\tag{2}
$$

At a prime $B$ of $S$, write $r_i,f_i$ for the ramification and residue degrees of the primes $F_i$ above it. Since $\sum_i r_if_i=e$,

$$
\boxed{\gamma_B=1-\frac1e\sum_i f_iA_X(F_i).}
\tag{3}
$$

Consequently every positive coefficient is at most $1-1/e$ and has denominator dividing $e$. If $B$ is outside $E$, all $A_X(F_i)=1$, so $\gamma_B\ge0$. Thus

$$
\operatorname{Supp}\Gamma^-\subseteq E.
\tag{4}
$$

Choose a rational top form $\omega$ on $S$ and write $p^*\omega=u\Omega_X$. The ramification and principal-norm formulas give the compatible identity

$$
e(K_S+\Gamma)=\operatorname{div}_S\operatorname{Nm}(u).
\tag{5}
$$

For any divisorial target valuation $B'$, normalization of a model containing it gives the same coefficient formula (3). Equivalently,

$$
A_{S,\Gamma}(B')=
\frac1e\sum_{F_i\mid B'} f_iA_X(F_i)\ge\frac1e.
\tag{6}
$$

These identities are the norm mechanism of [Fujino–Gongyo, proof of Lemma 1.1](https://www.math.kyoto-u.ac.jp/~fujino/subadjunction5.pdf), with its valuation calculation made explicit in [the preceding criterion](volume-reduction.md). Effectiveness is not inferred for $\Gamma$ itself, and the MMP will not be applied to a negative boundary.

## Resolving the support without changing its Iitaka dimension

Choose a projective log resolution

$$
\pi:S'\longrightarrow S
$$

of $\operatorname{Supp}\Gamma\cup E$, with $S'$ smooth. Let $F$ be the reduced divisor consisting of the strict transform of $E$ and **all** $\pi$-exceptional prime divisors, including exceptional divisors whose centres do not lie in $E$. Then

$$
\boxed{\kappa(S',F)=\kappa(S,E).}
\tag{7}
$$

Here is the full section comparison. A rational function in $H^0(S',mF)$ satisfies all prime-divisor inequalities on $S'$; pushing those inequalities down gives

$$
H^0(S',mF)\subseteq H^0(S,mE).
\tag{8}
$$

Conversely, since $S$ is smooth, $E$ is Cartier, and the support of its effective pullback $\pi^*E$ lies in $F$. There is an integer $c\ge1$ with $\pi^*E\le cF$. Hence

$$
H^0(S,mE)
=H^0(S',m\pi^*E)
\subseteq H^0(S',mcF).
\tag{9}
$$

The two growth comparisons prove (7). They also cover $E=0$: then (8) makes every section space one-dimensional. The coefficient $c$ may depend on the resolution; no uniform bound for it is used.

Let $p':Z'\to S'$ be the normalization in $\mathbf C(X)$, and let $\Gamma'$ be its norm divisor. Compatibility of (5) says

$$
K_{S'}+\Gamma'=\pi^*(K_S+\Gamma).
\tag{10}
$$

Its support is contained in the strict transform of $\operatorname{Supp}\Gamma$ together with the exceptional divisor of $\pi$. Thus $\operatorname{Supp}\Gamma'\cup F$ is simple normal crossing. Every positive coefficient of $\Gamma'$ still has denominator dividing $e$ and is at most $1-1/e$, by (3) on the higher model.

Every prime of $Z'$ exceptional over $X$ maps into $F$. Indeed, if its image is $\pi$-exceptional, it is included by definition. Otherwise its image is the strict transform of a prime of $S$; outside the strict transform of $E$, all normalization primes are represented on $X$. Likewise, by (3),

$$
\boxed{\operatorname{Supp}(\Gamma')^-\subseteq F.}
\tag{11}
$$

This argument avoids assuming that the initial extraction-support condition is unchanged under resolution. The added exceptional divisor records every new possible extracted-prime image, while (7) preserves exactly the required Iitaka dimension.

## An effective boundary with the full support

Set

$$
\delta=\frac1{2e},\qquad
B=(\Gamma')^++\delta F,
\qquad N=(\Gamma')^-+\delta F.
\tag{12}
$$

Every coefficient of $B$ lies in the finite set

$$
\left\{\frac1{2e},\frac2{2e},\ldots,\frac{2e-1}{2e}\right\}
\tag{13}
$$

when it is nonzero. In particular, adding $\delta F$ at a component already present in $(\Gamma')^+$ still leaves its coefficient at most $1-1/(2e)$. Since the support is simple normal crossing, $(S',B)$ is $1/(2e)$-lc and hence klt. If $e\le M$, it is uniformly $1/(2M)$-lc and all positive coefficients are at least $1/(2M)$.

Equations (10) and (12) give

$$
K_{S'}+B\sim_{\mathbf Q}N\ge0,
\qquad \operatorname{Supp}N=F.
\tag{14}
$$

Two effective rational divisors with the same support have the same Iitaka dimension: positive rational scalar multiples bound either one coefficientwise by the other, and the corresponding reindexed section inclusions compare growth. Thus (7) gives

$$
\boxed{\kappa(S',K_{S'}+B)=\kappa(S',N)=\kappa(S,E).}
\tag{15}
$$

The support enlargement, rather than an inequality on negative coefficients, is the decisive step. Extracted primes over zero or positive norm coefficients are now covered by the adjoint's effective representative $N$.

## The adjoint minimal model

Use the supplied *Minimal models and Mori fibre spaces for generalized log canonical Q-pairs*, 2026-09-24, source commit `1581d4cbdd69a0faf34b2089614fe2a814316a6a`, [Corollary `cor:ordinary`](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex), and *Log abundance in characteristic zero* of the same date and commit, [Theorem `thm:main`](../input/openai/log-abundance/sections/introduction.tex). Their hypotheses apply to the effective rational klt boundary $B$ and the pseudoeffective adjoint (14).

They give a birational contraction extracting no divisors,

$$
S'\dashrightarrow S_1,
\qquad B_1=\phi_*B,
\qquad L_1=K_{S_1}+B_1,
$$

where $L_1$ is semiample and the discrepancies do not decrease. The adjoint section ring is preserved: on a common resolution the source pullback equals the endpoint pullback plus an effective divisor exceptional over the endpoint. Write $N_1$ for the strict pushforward of $N$. Then

$$
L_1\sim_{\mathbf Q}N_1\ge0,
\qquad \kappa(S_1,L_1)=k:=\kappa(S,E).
\tag{16}
$$

Let $Z_1$ be the normalization of $S_1$ in $\mathbf C(X)$. A prime of $Z_1$ corresponds to a prime of $Z'$ over a surviving target prime, since the target MMP extracts no divisor. Every prime exceptional over $X$ therefore lies above $\operatorname{Supp}N_1$. This statement is valid through flips, because a small modification changes no prime-divisor valuation.

## Iitaka dimension zero

If $k=0$, the semiample divisor $L_1$ is rationally linearly trivial. Its effective representative $N_1$ must be zero. Since $N$ has positive coefficient on every component of $F$, the MMP contracts the whole divisor $F$. Consequently every prime of $Z_1$ is represented by a prime divisor on $X$.

Assume now that $S$ is rationally connected and $e\le M$. The endpoint pair $(S_1,B_1)$ is a rationally connected $1/(2M)$-lc log Calabi–Yau threefold pair. If $B_1\ne0$, its positive coefficients are at least $1/(2M)$, so [Chen–Di Cerbo–Han–Jiang–Svaldi, arXiv:1804.09127v2, Theorem 1.6](https://arxiv.org/pdf/1804.09127) gives log boundedness modulo flops.

If $B_1=0$, the same paper's Corollary 5.2 applies with bounded global index. To see the index explicitly, (5), (10), and (12) show that $2e(K_{S'}+B-N)$ is principal. Pushing forward and using $N_1=0$ gives $2eK_{S_1}\sim0$. Thus its index divides $\operatorname{lcm}(2,4,\ldots,2M)$.

In either case choose a bounded model $T$ isomorphic to $S_1$ in codimension one, carrying a very ample Cartier divisor $A$ with $A^3\le v(M)$. Normalize $T$ in $\mathbf C(X)$ to obtain $q:Y\to T$. Its prime divisors are still all represented on $X$: normalization preserves the common open set and codimension under the small target change.

The ample generated divisor $P=q^*A$ has cube

$$
P^3=eA^3\le Mv(M).
\tag{17}
$$

On a common resolution $W\xrightarrow{a}X$, $W\xrightarrow{b}Y$, put $D=a_*b^*P$. It is integral Cartier and movable. Pullback and pushforward of effective divisors give $R(Y,P)\subseteq R(X,D)$; conversely, each prime inequality on $Y$ occurs at the corresponding prime on $X$, so normality gives the reverse inclusion. Thus

$$
R(X,D)=R(Y,P),\qquad
\operatorname{vol}_X(D)=P^3\le Mv(M).
\tag{18}
$$

There can be additional primes on $X$ contracted by the rational map to $Y$. They impose no additional restriction on a section already regular on $Y$, by the pullback-and-pushforward inclusion. No assertion that $X\dashrightarrow Y$ is small is required.

## Positive nonmaximal Iitaka dimension

If $k\in\{1,2\}$, let

$$
h:S_1\longrightarrow T
$$

be the contraction with connected fibres defined by $L_1$. Then $\dim T=k$. For a sufficiently divisible $m$, write $mL_1\sim h^*A_T$ with $A_T$ ample Cartier. The effective Cartier divisor $mN_1$ is defined by a section of this pullback; since $h_*\mathcal O_{S_1}=\mathcal O_T$, its section descends and

$$
mN_1=h^*C_T
\tag{19}
$$

for an effective divisor $C_T$ on $T$. Every component of $N_1$ is therefore vertical.

Take the Stein factorization

$$
Z_1\xrightarrow{g}T'\longrightarrow T
$$

of the composite finite cover and $h$. The normal projective $T'$ is finite over $T$ and has dimension $k$. Every prime of $Z_1$ not represented on $X$ lies above $N_1$ and is vertical over $T'$. Hence every horizontal prime of $Z_1\to T'$ is represented on $X$.

Choose a very ample effective Cartier divisor $H$ on $T'$, put $P=g^*H$, and define its integral movable trace $D$ on $X$ using a common resolution. Pulling back base sections and pushing effective divisors gives

$$
R(T',H)\subseteq R(Z_1,P)\subseteq R(X,D),
\tag{20}
$$

so $\kappa(X,D)\ge k$. For the reverse bound, represent a section of $mD$ by a rational function $u\in\mathbf C(X)=\mathbf C(Z_1)$. At every horizontal prime of $Z_1$, its section inequality on $X$ gives $\operatorname{ord}(u)\ge0$, because the vertical divisor $P$ has coefficient zero there. These are all codimension-one inequalities on the normal projective generic fibre of $g$. Therefore $u$ is regular on that fibre. Stein factorization gives

$$
H^0(Z_{1,\eta},\mathcal O_{Z_{1,\eta}})=\mathbf C(T'),
$$

so $u\in\mathbf C(T')$. Ratios of all sections of all multiples of $D$ lie in a field of transcendence degree $k$. Together with (20), this proves

$$
\boxed{\kappa(X,D)=k\in\{1,2\}.}
\tag{21}
$$

The full section rings need not be equal: omitted vertical prime inequalities can permit more poles along the base. They cannot permit functions varying along the generic fibre, which is precisely what (21) needs.

Choose a small effective klt multiple of $D$ and a terminating directed minimal-model program. Movability excludes divisorial negative steps, and pseudoeffectivity excludes the Mori-fibre alternative. Thus the program consists of smooth projective Calabi–Yau threefold flops. On the nef endpoint, log abundance makes the transform of $D$ semiample, and (21) gives the stated fibration of base dimension $k$.

This argument used no uniform lower bound for $1/e$, and no rational connectedness assumption on the original target. It proves the first assertion of the theorem at every finite degree.

## Uniform bound and remaining target

The supplied [Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 1.2/8.3](https://arxiv.org/html/2507.00973v1) bounds the fibred Calabi–Yau threefold collection. A relatively very ample divisor on a finite-type bounding family has uniformly bounded fibre cube, say $V_{\rm fib}$. Strict transform through the constructed flops preserves the full section ring and gives a big integral movable divisor of the same volume on $X$. Combined with (18), this proves

$$
\boxed{\mu_{\rm mov}(X)\le
V(M):=\max\{Mv(M),V_{\rm fib}\}.}
\tag{22}
$$

The accepted [movable-volume boundedness and spectrum theorem](../../calabi-yau-threefold-hodge-bounds/work/movable-volume-saturation.md) gives birational boundedness, uniform Hodge numbers, and the stated deformation-and-birational saturation.

Compared with [the preceding norm-boundary criterion](volume-reduction.md), the present result removes two extra hypotheses: every extracted image no longer has to carry a negative norm coefficient, and no log-smooth target model is required in advance. The support addition (12) handles zero and positive coefficients; the resolution comparison (7) handles arbitrary initial support singularities.

For fixed $M$, any source with Hodge sum above the bound supplied here has the following obstruction: **every** degree-at-most-$M$ rational map from it to a smooth rationally connected threefold has big extraction support. The theorem does not prove that such an exceptional source exists.

A universal bounded-degree construction with at least one nonbig extraction support for each strict projective Calabi–Yau threefold would now suffice for the original proposition. Such a construction, or an alternative argument controlling the big-support case, remains missing. The unrestricted Hodge-bound question is unresolved.
