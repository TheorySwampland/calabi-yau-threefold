# Hodge boundedness from a rational map with nonbig negative norm boundary

Date: 2026-10-28. Status: new conditional deduction, with proof below, pending separate mathematical review. A nonbig negative norm boundary gives either bounded integral movable volume or a fibred smooth Calabi–Yau birational model. The initial rational map may extract divisors. The argument does not establish that every target Calabi–Yau threefold admits such a map.

## Result

Fix an integer $M\ge1$. Let $X$ be a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. Suppose there is a dominant rational map

$$
\phi:X\dashrightarrow S,\qquad [\mathbf C(X):\mathbf C(S)]=e\le M,
$$

where $S$ is a smooth projective rationally connected threefold. Let $p:Z\to S$ be the normalization in $\mathbf C(X)$. Fix a nowhere-zero volume form $\Omega_X$, and define the canonical norm divisor

$$
\Gamma=\frac1e p_*\bigl(R_p-\operatorname{div}_Z\Omega_X\bigr)
=\Gamma^+-\Gamma^-.
\tag{1}
$$

The positive and negative parts have disjoint support. Assume the following three conditions on this actual target model.

* The support of $\Gamma$ is simple normal crossing.
* $\Gamma^-$ is not big, equivalently $\kappa(S,\Gamma^-)\in\{0,1,2\}$, with the convention $\kappa(S,0)=0$.
* Every prime divisor of $Z$ whose centre on $X$ has codimension at least two maps into $\operatorname{Supp}\Gamma^-$.

Then the following alternative holds.

* If $\kappa(S,\Gamma^-)=0$, there is a constant $V(M)$, independent of $X$, $S$, their Picard numbers, and the coefficients or number of components of $\Gamma^-$, such that $X$ has an integral big movable divisor $D$ satisfying

$$
\boxed{\operatorname{vol}_X(D)\le V(M).}
\tag{2}
$$

* If $\kappa(S,\Gamma^-)\in\{1,2\}$, a smooth projective Calabi–Yau flop model of $X$ admits a fibration onto a base of that dimension. This implication does not require a uniform degree bound for the initial map.

Consequently, for fixed $M$, the entire stated collection has uniformly bounded Hodge numbers. The first branch uses the accepted earlier [movable-volume boundedness theorem](../../calabi-yau-threefold-hodge-bounds/work/movable-volume-saturation.md); the second uses the fibred boundedness input specified in [the problem](../input/02-calabi-yau-threefold-hodge-bounds.md). Actual boundedness of the fibred collection also supplies a uniform movable-volume bound in the second branch, as explained below. Hence the whole collection, and its smooth-deformation and smooth-birational saturation, is birationally and Hodge bounded.

The third condition is a condition on all sheets of the finite normalization, including unramified sheets. It permits extracted divisors over the negative norm support. It is stronger than merely saying that every negative coefficient comes from extraction; that latter implication holds automatically and is insufficient.

## Input

The supplied *Minimal models and Mori fibre spaces for generalized log canonical Q-pairs*, 2026-09-24, source commit `1581d4cbdd69a0faf34b2089614fe2a814316a6a`, [Corollary `cor:ordinary`](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex), supplies a minimal model extracting no divisors, with improving discrepancies, for an ordinary projective lc rational pair with pseudoeffective adjoint. The same version of *Log abundance in characteristic zero*, [Theorem `thm:main`](../input/openai/log-abundance/sections/introduction.tex), supplies semiampleness on that minimal model. These results are used directly in their stated scope.

For target boundedness, [Chen–Di Cerbo–Han–Jiang–Svaldi, arXiv:1804.09127v2, Theorem 1.6 and Corollary 5.2](https://arxiv.org/pdf/1804.09127) give boundedness modulo flops for rationally connected threefold log Calabi–Yau pairs with fixed positive lower discrepancy and coefficient bounds, and for rationally connected klt Calabi–Yau threefolds of bounded global index, respectively.

The earlier [bounded-degree morphism theorem](../../calabi-yau-threefold-hodge-bounds/work/bounded-degree-rationally-connected-map.md) already proves the volume conclusion when the map is a proper generically finite morphism from $X$. Its norm calculation and section-ring transfer are retained below, while the new step removes the permitted extracted divisors by a target MMP. No independent re-audit of that earlier research record is being claimed.

## Norm coefficient and discrepancy

For a prime $B$ of $S$, let $F_i$ be the primes of $Z$ above it, with ramification indices $r_i$ and residue degrees $f_i$. Then

$$
\sum_i r_if_i=e,\qquad
\operatorname{coeff}_{F_i}\operatorname{div}_Z\Omega_X=A_X(F_i)-1,
$$

where $A_X$ is the log discrepancy. Smoothness of $X$ gives $A_X(F_i)\in\mathbf Z_{\ge1}$, with equality exactly when $F_i$ is a prime divisor on $X$. Formula (1) becomes

$$
\boxed{\gamma_B=1-\frac1e\sum_i f_iA_X(F_i).}
\tag{3}
$$

In particular every positive coefficient belongs to

$$
\left\{\frac1e,\frac2e,\ldots,\frac{e-1}{e}\right\}.
\tag{4}
$$

Choose a rational volume form $\omega$ on $S$, write $p^*\omega=u\Omega_X$, and use compatible canonical divisors. The characteristic-zero ramification formula and norm of a principal divisor give

$$
\boxed{e(K_S+\Gamma)=\operatorname{div}_S\operatorname{Nm}(u).}
\tag{5}
$$

Thus $K_S+\Gamma\sim_{\mathbf Q}0$, and its index divides $e$. On any higher target model the same norm identity holds; for a divisorial valuation $E$ the discrepancy is

$$
A_{S,\Gamma}(E)=\frac1e\sum_{F_i\mid E} f_iA_X(F_i)\ge\frac1e.
\tag{6}
$$

This is the quantitative form of the norm mechanism in [Fujino–Gongyo, proof of Lemma 1.1](https://www.math.kyoto-u.ac.jp/~fujino/subadjunction5.pdf). Formula (5) makes sense before claiming any effectiveness. A negative norm boundary is not an ordinary effective log pair, so the MMP is not applied to $(S,\Gamma)$.

## The adjoint minimal model

Put $B=\Gamma^+$ and $N=\Gamma^-$. The log smooth pair $(S,B)$ is $1/M$-lc: all coefficients are at most $1-1/e$, and the elementary discrepancy calculation for a simple-normal-crossing pair preserves this lower bound. Its positive coefficients are at least $1/M$. Equation (5) gives

$$
K_S+B\sim_{\mathbf Q}N\ge0,\qquad
k:=\kappa(S,K_S+B)=\kappa(S,N)\in\{0,1,2\}.
\tag{7}
$$

Apply the supplied ordinary minimal-model theorem and then log abundance. Write the output as

$$
S\dashrightarrow S_1,\qquad B_1=\phi_*B,
\qquad L_1=K_{S_1}+B_1.
$$

The map extracts no divisor, $(S_1,B_1)$ remains $1/M$-lc, and $L_1$ is semiample. The adjoint section ring is unchanged by this minimal-model operation: on a common resolution, the pullback from $S$ equals the pullback of $L_1$ plus an effective divisor exceptional over $S_1$. Therefore $\kappa(S_1,L_1)=k$. Write $N_1$ for the strict pushforward of $N$. Pushing (5) gives $L_1\sim_{\mathbf Q}N_1$.

Every prime of $Z_1$, the normalization of $S_1$ in $\mathbf C(X)$, has its corresponding prime on the normalization of $S$, because the target MMP extracts no divisors. Consequently the third hypothesis persists in the precise form

$$
\boxed{\text{every prime of }Z_1\text{ exceptional over }X
\text{ lies above }\operatorname{Supp}N_1.}
\tag{7a}
$$

This remains true through flips: prime-divisor valuations are unchanged by a small modification. It is a statement about surviving primes, rather than about a morphism between the two normalizations.

## Contracting the negative part when its Iitaka dimension is zero

Assume first $k=0$. Semiampleness then gives

$$
L_1\sim_{\mathbf Q}0.
\tag{8}
$$

The effective divisor $N_1$ is consequently rationally linearly trivial and must vanish on the projective integral variety $S_1$. Hence

$$
\boxed{\text{every component of }N\text{ is contracted}.}
\tag{9}
$$

This conclusion does not require a bound on the negative coefficients or a predetermined sequence of extremal contractions. The hypothesis is the Iitaka dimension of the whole negative part, not rigidity of its individual components.

Rational connectedness is preserved birationally. The pair $(S_1,B_1)$ is therefore a rationally connected $1/M$-lc log Calabi–Yau pair. If $B_1\ne0$, its positive coefficients still lie in the finite set (4), so Theorem 1.6 cited above gives log boundedness modulo flops. If $B_1=0$, pushing (5) through the contraction gives $eK_{S_1}\sim0$; Corollary 5.2 applies with index dividing $\operatorname{lcm}(1,\ldots,M)$.

In both cases choose a bounded normal projective model $S'$ isomorphic to $S_1$ in codimension one, with a very ample Cartier divisor $A$ satisfying

$$
A^3\le v(M).
\tag{10}
$$

## No remaining extracted prime

Let $Z_1$ and $Z'$ be the normalizations of $S_1$ and $S'$ in $\mathbf C(X)$. Any prime divisor of $S_1$ is the transform of a prime divisor of $S$ not contracted by the target MMP. By (9) that prime has nonnegative coefficient in $\Gamma$. The third hypothesis of the theorem says that every prime above it in the normalization is a prime divisor on $X$.

It follows that every prime of $Z_1$ is represented on $X$. Passing from $S_1$ to $S'$ introduces no new divisorial valuation, since the models are isomorphic in codimension one and their normalizations agree over the common open set. Thus

$$
\boxed{\text{every prime divisor of }Z'\text{ is a prime divisor on }X.}
\tag{11}
$$

There may be additional primes on $X$ whose centres on $Z'$ have codimension at least two. These are harmless for the section comparison below. The assertion is deliberately one-sided; the birational map $X\dashrightarrow Z'$ need not be small.

## The integral movable divisor

The finite morphism $p':Z'\to S'$ has degree $e$. Its pullback

$$
A'=(p')^*A
$$

is ample Cartier and globally generated, with

$$
(A')^3=eA^3\le Mv(M).
\tag{12}
$$

Take a common projective resolution $W\xrightarrow{a}X$, $W\xrightarrow{q}Z'$ and put $D=a_*q^*A'$. This is an integral Cartier divisor on the smooth $X$. The pushed system has no fixed prime, because for every relevant prime valuation a member of the globally generated system on $Z'$ avoids its centre. Thus $D$ is movable.

There is an equality of section rings

$$
\boxed{R(X,D)=R(Z',A').}
\tag{13}
$$

One inclusion follows by pulling back an effective Cartier divisor in $|mA'|$ to $W$ and pushing to $X$. Conversely, a rational section regular on $X$ satisfies the prime-divisor inequalities for every prime of $Z'$ by (11); normality of $Z'$ makes it a section of $mA'$. The extra primes of $X$ impose no further condition on a section already regular on $Z'$, by the first inclusion.

Taking asymptotic section growth in (13) and using (12) proves (2), with $V(M)=Mv(M)$. The accepted minimum-volume boundedness theorem now supplies birational boundedness and uniform Hodge numbers.

## A geometric sufficient condition for Iitaka dimension zero

There is a useful stronger replacement for the second hypothesis. Take a common resolution with morphisms

$$
W\xrightarrow{a}X,\qquad h:W\longrightarrow S.
$$

If the entire effective divisor $h^*N$ is $a$-exceptional, then $\kappa(S,N)=0$. For a sufficiently divisible $m$, an effective exceptional divisor on a smooth birational model has

$$
H^0(W,mh^*N)=H^0(X,\mathcal O_X)=\mathbf C:
$$

a rational section with poles only on exceptional divisors has no pole at any prime of the normal projective $X$, and hence is constant. Dominant pullback injects $H^0(S,mN)$ into this space, while effectivity provides one nonzero section. Thus every such space has dimension one.

The condition concerns the full pullback. It is not enough to know that every prime of the finite normalization above $\operatorname{Supp}N$ is exceptional over $X$: the full pullback on $W$ may also contain the strict transform of a prime of $X$ whose image in $Z$ has codimension at least two. Such a prime is not recorded by the finite source's codimension-one support list. No automatic implication from that shorter support condition is used here.

## The positive Iitaka dimension alternative

Suppose $k\in\{1,2\}$. The semiample adjoint defines a contraction with connected fibres

$$
h:S_1\longrightarrow T,\qquad \dim T=k.
$$

Choose $m>0$ and an ample Cartier divisor $A_T$ so that $mL_1\sim h^*A_T$ and $mN_1$ is an effective Cartier divisor in this linear system. Since $h_*\mathcal O_{S_1}=\mathcal O_T$, its defining section descends to $T$. Thus

$$
mN_1=h^*B_T
\tag{14}
$$

for an effective divisor $B_T\in|A_T|$. In particular every component of $N_1$ is vertical over $T$.

Take the Stein factorization of the composite $Z_1\to S_1\to T$:

$$
Z_1\xrightarrow{g}T'\longrightarrow T.
$$

The variety $T'$ is normal projective and finite over $T$, so $\dim T'=k$; moreover $g_*\mathcal O_{Z_1}=\mathcal O_{T'}$. By (7a) and (14), every prime of $Z_1$ exceptional over $X$ is vertical over $T'$. Equivalently,

$$
\boxed{\text{every horizontal prime of }Z_1\to T'
\text{ is a prime divisor on }X.}
\tag{15}
$$

Choose a very ample effective Cartier divisor $H$ on $T'$, put $P=g^*H$, and take a common resolution $W\xrightarrow{a}X$, $W\xrightarrow{q}Z_1$. Define the integral Cartier divisor

$$
D=a_*q^*P.
$$

The pushed linear system has no fixed prime, because $P$ is generated. Pullback and pushforward of effective divisors give graded injections

$$
R(T',H)\hookrightarrow R(Z_1,P)\hookrightarrow R(X,D).
\tag{16}
$$

Thus $D$ is nonzero and movable, and $\kappa(X,D)\ge k$.

For the reverse inequality, represent a section of $mD$ by a rational function $u\in\mathbf C(X)=\mathbf C(Z_1)$. Every horizontal prime $F$ of $Z_1$ is represented on $X$ by (15), and the coefficient of the vertical divisor $P$ at $F$ is zero. The corresponding coefficient of $D$ is zero as well. The section inequality on $X$ therefore gives

$$
\operatorname{ord}_F(u)\ge0
\qquad\text{for every horizontal prime }F.
\tag{17}
$$

Every codimension-one point of the generic fibre $Z_{1,\eta}$ of $g$ is obtained from such a horizontal prime. This generic fibre is normal and projective over $K=\mathbf C(T')$, and connectedness in the Stein factorization gives $H^0(Z_{1,\eta},\mathcal O)=K$. Inequality (17) makes $u$ regular at every codimension-one point of the normal generic fibre, and hence globally regular there. Consequently

$$
u\in K.
\tag{18}
$$

All ratios of sections of positive multiples of $D$ therefore belong to a field of transcendence degree $k$. Together with (16), this proves

$$
\boxed{\kappa(X,D)=k\in\{1,2\}.}
\tag{19}
$$

There is no need to prove equality of the full section rings: extracted vertical primes can remove pole inequalities on the base, but cannot add functions varying along the generic fibre. This is exactly the distinction needed for an Iitaka-dimension bound.

A directed minimal-model program for a sufficiently small effective klt multiple of $D$ has only smooth projective flops: movability excludes a negative divisorial step, and pseudoeffectivity excludes a Mori-fibre outcome. On its nef endpoint, log abundance makes $D$ semiample. Equation (19) gives a genuine fibration of a smooth Calabi–Yau birational model onto a base of dimension $k$, hence enters the supplied bounded fibre-space class.

The fibration implication does not use the quantitative bound $e\le M$ or rational connectedness of $S$: it uses the actual finite extension, the effective log-smooth adjoint MMP, and (15). Without (15), a missing horizontal prime inequality can allow a fibrewise pole, and the argument no longer bounds the Iitaka dimension of the pushed divisor.

For completeness, [Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 1.2/8.3](https://arxiv.org/html/2507.00973v1) gives actual boundedness of the fibred Calabi–Yau threefold collection. A relatively very ample divisor on a finite-type bounding family has uniformly bounded fibre cube, say $V_{\rm fib}$. Choose its restriction on the fibred flop model of $X$ and take strict transform back to $X$. Codimension-one invariance of sections under flops gives an integral big movable divisor of the same volume. Thus the positive-Iitaka branch also has a uniform volume bound, now imported from fibred boundedness. Together the two branches give

$$
\boxed{\mu_{\rm mov}(X)\le
\max\{Mv(M),V_{\rm fib}\}.}
\tag{20}
$$

The previously accepted movable-volume spectrum theorem propagates this bound through arbitrary finite chains of smooth deformations and smooth Calabi–Yau birational maps.

## Comparison with inherited route

| Earlier result | Existing hypothesis | Contribution of the present criterion |
| --- | --- | --- |
| [Bounded-degree morphism](../../calabi-yau-threefold-hodge-bounds/work/bounded-degree-rationally-connected-map.md) | A proper generically finite morphism from a smooth Calabi–Yau model to a rationally connected target, with bounded degree | The initial map may be rational and its normalization may extract divisors. |
| [Divisorial base criterion](../../calabi-yau-threefold-hodge-bounds/work/rational-map-divisorial-base-criterion.md) | The initial normalization extracts no divisor; this is equivalent to becoming a same-degree morphism after smooth flops | At Iitaka dimension zero a target MMP removes all extracted primes. At dimension one or two, only their verticality is needed and the generic-fibre argument yields a fibration. |
| [Negative norm mass](../../calabi-yau-threefold-hodge-bounds/work/norm-negative-mass-branch-bound.md) | Bounded target degree, covering degree, reduced exceptional-image degree, and degree of the negative norm part | No bound on those target or negative-support sizes is required here; nonbigness of the whole negative part and the sheet condition replace them. The earlier theorem permits a different extraction configuration and has a noncomparable scope. |
| [Birational quotient regularization](../../calabi-yau-threefold-hodge-bounds/work/birational-quotient-regularization.md) | A genuine finite birational group with uniruled quotient | The extension need not be Galois or come from a finite birational group, but its degree and the new target hypotheses are required. |

The norm identity, discrepancy averaging, bounded-target theorem, and section-ring transport are inherited mechanisms. The new implication is the effective-boundary MMP dichotomy: at Iitaka dimension zero it removes the missing source valuation inequalities, while at positive nonmaximal Iitaka dimension it makes the omitted primes vertical and therefore controls the Iitaka field using horizontal valuations alone. It is not a general theorem that bounded-degree rational maps have bounded Calabi–Yau sources.

## Relation to the unrestricted problem

The original unit already established the following facts with the same numerical-semiampleness input: the positive integral movable-volume minimum exists; it is invariant under alternating smooth deformations and flops; a uniform upper bound for it is sufficient for the Hodge target; and normalizing a polarization to cube at most one merely moves the missing bound to its Cartier denominator. See [the spectrum result](../../calabi-yau-threefold-hodge-bounds/work/movable-volume-saturation.md) and [the denominator calculation](../../calabi-yau-threefold-hodge-bounds/work/accepted-semiampleness-polarization-gap.md). Those facts are not new conclusions of this unit.

The new criterion replaces control of the size of a negative norm boundary by two geometric conditions: the whole divisor is nonbig, and it contains every image of an extracted prime. The target MMP either removes it or turns it into vertical data for a fibration.

None of the following has been proved for every strict projective Calabi–Yau threefold:

* A uniformly bounded degree $e$ for a rational map to a rationally connected threefold with the stated target conditions.
* Nonbigness of the whole negative norm part on a suitable log smooth target model.
* The exclusion of extracted normalization primes over a nonnegative norm coefficient.

The last obstruction includes coefficient cancellation: an extracted prime may have ramification index large enough that its target norm coefficient is zero or positive. Merely knowing the norm sub-pair has discrepancy at least $1/M$ does not exclude it. Passing to a log resolution also does not automatically preserve the two additional hypotheses, so a suitable resolved target must be part of the actual construction.

The unrestricted proposition remains unresolved. A useful next general step is a geometric production or dichotomy theorem for these target conditions, rather than another computation for a fixed threefold.
