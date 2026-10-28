# Orbifold reduction for a Calabi–Yau rational map

Date: 2026-10-28. Status: new general deductions with complete arguments below, pending separate mathematical review. The main comparison identifies exactly what is added when the canonical norm boundary of a rational map is replaced by the branch orbifold of its normal closure. The complementary [branch and tensor calculation](orbifold-tensor-descent.md) identifies that closure's Kodaira dimension directly on the original smooth source.

## Result

Let $X$ be a smooth connected complex projective variety with $K_X\simeq\mathcal O_X$, let $F=\mathbf C(X)$, and let $K\subset F$ be a finite subextension of degree $e$. Kodaira dimension and canonical volume of a function field mean those of any smooth projective model. Let $L/K$ be its normal closure, put

$$
G=\operatorname{Gal}(L/K),\qquad H=\operatorname{Gal}(L/F),
$$

and choose a smooth projective $G$-model $Y$ of $L$ on which every conjugate rational map to $X$ is a morphism. Write $q:Y\to Q=Y/G$ and $Z=Y/H$. Then $Z\to X$ is a birational morphism, and $p:Z\to Q$ is finite of degree $e$.

Let $\Gamma$ be the canonical norm boundary of $p$, defined using a nowhere-zero volume form on $X$, and let $\Delta_G$ be the branch boundary of $q$. The following effective divisor measures their difference:

$$
T:=\Delta_G-\Gamma\ge0.
\tag{1}
$$

At a prime $D\subset Q$, denote the ramification index of $Y\to Q$ by $r_D$, and the ramification indices, residue degrees, and source log discrepancies of the primes of $Z$ above $D$ by $r_i,f_i,a_i$. Then

$$
\boxed{
t_D=\frac1e\sum_i f_i a_i-\frac1{r_D}
=\sum_i\frac{r_if_i}{e}\left(\frac{a_i}{r_i}-\frac1{r_D}\right).
}
\tag{2}
$$

Every summand is nonnegative. Moreover,

$$
t_D=0
\quad\Longleftrightarrow\quad
a_i=1\text{ and }r_i=r_D\text{ for every }i.
\tag{3}
$$

Let $E_Q$ be the reduced images of the primes of $Z$ exceptional over $X$, and let $M_Q$ be the reduced sum of the primes of $Q$ over which at least one intermediate sheet has $r_i<r_D$. The comparison gives

$$
\boxed{
\operatorname{Supp}T=E_Q\cup M_Q,
\qquad
\kappa(L)=\kappa(Q,T)=\kappa(Q,E_Q+M_Q).
}
\tag{4}
$$

The expression $E_Q+M_Q$ may have coefficient two on an overlap; this does not affect its Iitaka dimension. For a zero divisor use $\kappa(0)=0$.

There is also an exact description on the original source. Let $B_X$ be the reduced divisorial branch support of the finite normalization of $X$ in $L$. The extension $L/F$ is Galois, and

$$
\boxed{\kappa(L)=\kappa(X,B_X).}
\tag{5}
$$

Thus the general-type normal closure left by the preceding reduction is exactly the case where $B_X$ is big. Specialness of the variety $X$ does not make the larger orbifold boundary pull back regularly to $X$.

## Canonical norm

Fix a nowhere-zero top form $\Omega_X$ on $X$. Its rational pullback to $Z$ defines the effective canonical Weil divisor

$$
K_Z^\Omega=\sum_P(A_X(P)-1)P.
\tag{6}
$$

Here $A_X(P)\in\mathbf Z_{\ge1}$, and equality to one is equivalent to $P$ being represented by a prime divisor on $X$. This follows from smoothness of $X$ and the fact that $Z$ is birational to $X$.

Let $R_p$ be the divisorial ramification divisor of $p$. Define

$$
\Gamma=\frac1e p_*(R_p-K_Z^\Omega).
\tag{7}
$$

At a prime $D$ of $Q$ one has $\sum_i r_if_i=e$, so

$$
\gamma_D
=\frac1e\sum_i f_i\bigl((r_i-1)-(a_i-1)\bigr)
=1-\frac1e\sum_i f_i a_i.
\tag{8}
$$

For a rational top form $\omega$ on $Q$, write $p^*\omega=u\Omega_X$ in the common function field $F$. The ramification formula and the principal-divisor norm formula give

$$
e(K_Q+\Gamma)=\operatorname{div}_Q\operatorname{Nm}_{F/K}(u).
\tag{9}
$$

In particular, $K_Q+\Gamma\sim_{\mathbf Q}0$. Negative coefficients of $\Gamma$ are allowed. Equation (7) is the norm construction from [Fujino–Gongyo, proof of Lemma 1.1, version 2010-09-12](https://www.math.kyoto-u.ac.jp/~fujino/subadjunction5.pdf), here applied as an explicit identity rather than as an assertion that the resulting divisor is effective. The valuation formula (8) proves the identity needed in this setting.

The construction of $Y$ causes no loss of generality: start with a projective model of the normal-closure field, take the simultaneous graph of the finitely many conjugate maps to $X$, and resolve equivariantly in characteristic zero. The map $Y\to X$ associated with $F\subset L$ is $H$-invariant and therefore factors through the birational morphism $Z=Y/H\to X$.

## Branch comparison

Since $Y$ is smooth and $q$ is a finite group quotient, the ramification formula gives

$$
K_Y=q^*(K_Q+\Delta_G),
\qquad
\operatorname{coeff}_D(\Delta_G)=1-\frac1{r_D}.
\tag{10}
$$

The divisor $K_Q+\Delta_G$ is $\mathbf Q$-Cartier. Consequently $T$ is $\mathbf Q$-Cartier by (9), even though $Q$ need not be smooth.

Every $r_i$ divides $r_D$. Since $a_i\ge1$,

$$
\frac{a_i}{r_i}\ge\frac1{r_i}\ge\frac1{r_D}.
$$

Combining this with (8) proves (2), effectiveness of $T$, and the equality criterion (3). The condition $a_i>1$ means extraction over $X$. The condition $r_i<r_D$ means ramification of $Y\to Z$ over that intermediate prime. This proves the support assertion in (4).

For clarity, the closure inertia order is

$$
r_D=\operatorname{lcm}_i r_i.
\tag{11}
$$

Indeed, after an unramified extension of the divisorial local field, the inertia generator acts on the $e$ embeddings of $F$ in $L$ with cycle lengths $r_i$, each repeated $f_i$ times. This permutation action is faithful because $L$ is the normal closure of $F/K$. Its order is therefore the order of inertia. The characteristic-zero inertia group is cyclic; the valuation-theoretic facts used here are in [Stacks Project, Section 15.114, especially Lemma 15.114.5](https://stacks.math.columbia.edu/tag/09E3).

Uniformity of ramification at a target prime is consequently much stronger than a bound for its indices: it is precisely the requirement that every cycle of this inertia permutation has the same length.

## Product of the conjugate volume forms

For every embedding $\sigma:F\hookrightarrow L$ over $K$, let $\Omega_\sigma$ be the corresponding pullback of $\Omega_X$ to $Y$. Each is a nonzero regular top form. The tensor product

$$
\eta=\prod_{\sigma:F\hookrightarrow L}\Omega_\sigma
\in H^0(Y,eK_Y)
\tag{12}
$$

is $G$-invariant. There are exactly $e$ factors, not $|G|$ factors. The action merely permutes them.

Using $p^*\omega=u\Omega_X$ and taking the product over the embeddings gives the identity of rational pluriforms

$$
\eta=q^*\left(\frac{\omega^e}{\operatorname{Nm}_{F/K}(u)}\right).
\tag{13}
$$

The downstairs rational $e$-pluriform has divisor $-e\Gamma$ by (9). Pulling it back adds $eR_q=e q^*\Delta_G$. Thus

$$
\boxed{
q^*T=\frac1e\operatorname{div}_Y\eta
=\frac1e\sum_{\sigma:F\hookrightarrow L}\operatorname{div}_Y\Omega_\sigma.
}
\tag{14}
$$

This proves more than coefficientwise effectiveness. Its right side is $\mathbf Q$-linearly equivalent to $K_Y$, and therefore

$$
K_Y\sim_{\mathbf Q}q^*T.
\tag{15}
$$

Iitaka dimension is invariant under finite surjective pullback, and effective divisors with the same support have the same Iitaka dimension. Equations (14)–(15) prove (4). The finite-pullback formula for volume also gives

$$
\boxed{\operatorname{vol}(K_Y)=|G|\operatorname{vol}_Q(T).}
\tag{16}
$$

No canonical-singularity assumption on a different normalization of $L$ is being made here: $Y$ itself is smooth, and $Q$ is its actual finite quotient. On an arbitrary smooth model $S$ of $K$, the formal branch divisor of the normalization can have a larger canonical ring than a smooth resolution. The use of $Q=Y/G$ is what makes (15)–(16) exact.

## Branch on the original source

The independent [branch theorem](orbifold-tensor-descent.md#branch-theorem) proves (5) in every dimension. The decisive argument is short enough to record here.

Normalize $X$ in the finite Galois extension $L/F$:

$$
a:V\to X,
\qquad
\Delta_X=\sum_D\left(1-\frac1{s_D}\right)D,
\qquad B_X=\operatorname{Supp}\Delta_X,
$$

where $s_D$ is the common ramification index over $D$. The rational pullback of $\Omega_X$ defines

$$
K_V^\Omega=a^*\Delta_X.
\tag{17}
$$

In particular, $K_V$ is $\mathbf Q$-Cartier. On a resolution $\mu:W\to V$, regular pluriforms satisfy every prime-divisor inequality on $V$, giving

$$
H^0(W,mK_W)\hookrightarrow H^0(V,mK_V)
$$

for divisible $m$. This gives $\kappa(L)\le\kappa(X,\Delta_X)=\kappa(X,B_X)$, regardless of the signs of exceptional discrepancies of $V$.

For the converse, put $f=a\mu$. At a prime $P$ of $W$, let $v$ be its primitive restriction to $F$ and $s$ its ramification index. The exact volume-form order is

$$
\operatorname{ord}_P(f^*\Omega_X)=sA_X(v)-1.
\tag{18}
$$

If $P$ lies over the generic point of a component of $B_X$, Galoisness gives $s\ge2$ on every sheet. If its center on $X$ has codimension at least two, smoothness gives $A_X(v)\ge2$. Thus every prime in the full pullback $f^*B_X$ has positive order in (18). Some $c>0$ therefore satisfies

$$
c f^*B_X\le\operatorname{div}_W(f^*\Omega_X).
\tag{19}
$$

The resulting Iitaka-dimension inequality is the reverse of the preceding one and proves (5). This is where Galoisness matters: for a non-Galois cover a branch prime can have an unramified sheet, where $s=A_X(v)=1$ and (19) fails.

There is quantitative information as well. Let $d=[L:F]$, $n=\dim X$, and $t=\operatorname{lct}(X,B_X)>0$ when $B_X\ne0$. At every prime in $f^*B_X$, $sA_X(v)\ge2$, so

$$
sA_X(v)-1\ge\frac{sA_X(v)}2
\ge\frac t2\operatorname{ord}_P(f^*B_X).
$$

Hence

$$
\boxed{
d\left(\frac t2\right)^n\operatorname{vol}_X(B_X)
\le\operatorname{vol}(K_L)
\le d\operatorname{vol}_X(\Delta_X)
\le d\operatorname{vol}_X(B_X).
}
\tag{20}
$$

The upper bound follows from (17) and the pluriform injection. The threshold $t$ is particular to the branch divisor; no uniform lower bound is asserted.

For arbitrary finite extensions over $F$, the same argument gives the exact replacement

$$
\kappa(X,B_{\rm all})\le\kappa(L)\le\kappa(X,B_{\rm any}),
\tag{21}
$$

where the first support consists of primes over which every sheet ramifies, and the second of primes over which at least one sheet ramifies. Galoisness makes the two supports coincide.

## Boundary comparison for a finite morphism

The distinction between orbifold boundaries is especially transparent when the original rational map is an actual finite morphism

$$
f:X\longrightarrow S
$$

with both $X$ and $S$ smooth. All intermediate prime valuations are then represented on $X$, so $a_i=1$. At a target prime $D$ define

$$
\begin{aligned}
\delta_{{\rm inf},D}&=1-\frac1{\min_i r_i},\\
\gamma_D&=1-\frac1e\sum_i f_i,\\
\delta_{{\rm lct},D}&=1-\frac1{\max_i r_i},\\
\delta_{G,D}&=1-\frac1{\operatorname{lcm}_i r_i}.
\end{aligned}
\tag{22}
$$

The corresponding divisors satisfy

$$
\boxed{\Delta_{\rm inf}\le\Gamma\le\Delta_{\rm lct}\le\Delta_G.}
\tag{23}
$$

The first boundary is the largest one whose ordinary orbifold multiplicity condition holds on every source sheet. The third is the log-canonical-threshold discriminant: over the generic point of $D$,

$$
\operatorname{lct}(X;f^*D)=\min_i\frac1{r_i}=\frac1{\max_i r_i}.
$$

These are different constructions. Their extrema occur on opposite sheets.

The norm identity gives the complete sign comparison

$$
\begin{aligned}
K_S+\Delta_{\rm inf}&\sim_{\mathbf Q}-(\Gamma-\Delta_{\rm inf}),\\
K_S+\Gamma&\sim_{\mathbf Q}0,\\
K_S+\Delta_{\rm lct}&\sim_{\mathbf Q}\Delta_{\rm lct}-\Gamma,\\
K_S+\Delta_G&\sim_{\mathbf Q}\Delta_G-\Gamma.
\end{aligned}
\tag{24}
$$

In particular,

$$
\boxed{
\kappa(S,K_S+\Delta_{\rm inf})=
\begin{cases}
0,&\text{all }r_i\text{ agree over every target prime},\\
-\infty,&\text{otherwise}.
\end{cases}
}
\tag{25}
$$

Indeed, a weighted average of the numbers $1/r_i$, with positive weights $r_if_i/e$, equals their maximum exactly when they all agree. Thus $\Gamma-\Delta_{\rm inf}$ vanishes precisely in the first case. In the second case its negative has negative intersection with an ample complete-intersection curve, and no positive multiple can be linearly equivalent to an effective divisor.

The first case has a useful field-theoretic equivalent: the normalization of $X$ in $L$ is étale over $X$. Its ramification index over a source prime is $r_D/r_i$, so equiramification is equivalent to being unramified in codimension one. Purity over the smooth base $X$ then gives étaleness. The resulting cover again has trivial canonical bundle. Thus the zero-dimensional infimum-orbifold branch corresponds exactly to the unramified-normal-closure case already treated in the prior unit.

## Why a nef moduli term cannot be inferred

For the finite morphism above, suppose one uses the usual log-canonical-threshold discriminant $\Delta_{\rm lct}$ and tries to write a canonical bundle formula

$$
K_X\sim_{\mathbf Q}f^*(K_S+\Delta_{\rm lct}+M).
$$

Taking the norm and using $K_X\sim0$ forces

$$
M\sim_{\mathbf Q}\Gamma-\Delta_{\rm lct}.
\tag{26}
$$

If the ramification indices differ above any target prime, the right side is the negative of a nonzero effective divisor. It is not pseudoeffective, hence not nef. No replacement on a higher birational model can make this class the trace of a nef divisor: pushing forward a pseudoeffective divisor would still be pseudoeffective.

This is a direct obstruction to applying connected-fiber canonical-bundle-formula positivity to a finite non-Galois map. The generic fiber has $e$ geometric points, and the discriminant based on the smallest log-canonical threshold is larger than the norm average. The positivity hypothesis cannot be recovered by averaging those points.

For a rational map, the same calculation uses $a_i$ and replaces the extremes in (22) by

$$
\theta_D=1-\max_i\frac{a_i}{r_i},
\qquad
\psi_D=1-\min_i\frac{a_i}{r_i}.
$$

One still has $\Theta\le\Gamma\le\Psi\le\Delta_G$ and

$$
K_Q+\Theta\sim_{\mathbf Q}-(\Gamma-\Theta),
\qquad
K_Q+\Psi\sim_{\mathbf Q}\Psi-\Gamma.
\tag{27}
$$

The divisor $\Theta$ can have negative coefficients and should not be called an effective orbifold boundary. Equation (27) records the discrepancy correction needed when extracted primes occur.

## Specialness and descent

Every smooth projective variety of Kodaira dimension zero is special by [Campana, Theorem 5.1, arXiv:math/0110051v9](https://arxiv.org/pdf/math/0110051v9). Its core is a point. That statement concerns the orbifold structure permitted by the given map, and does not assert that an arbitrary ramified finite cover is special. Campana's finite-cover invariance statement in Theorem 5.12 is for étale covers.

The relevant local condition is explicit. For a map from an ordinary smooth source to an orbifold with multiplicity $m_D$, every source prime above $D$ must have pullback multiplicity at least $m_D$. This is [Bartsch–Javanpeykar, Definition 2.4](https://doi.org/10.1017/S1474748024000094). For the branch orbifold of the normal closure, $m_D=r_D$, while an intermediate sheet can have multiplicity $r_i<r_D$. On such a sheet the map fails the orbifold condition.

Equivalently, for a local coordinate map $z=t^{r_i}$, pullback of a local generator of $m(K_S+\Delta_G)$ has normal order

$$
m\left(\frac{r_i}{r_D}-1\right).
\tag{28}
$$

For divisible $m$, this is a negative integer whenever $r_i<r_D$. The positivity of the closure orbifold therefore arrives with a pole on precisely the sheets that ordinary specialness would need to test.

The complementary [tensor calculation](orbifold-tensor-descent.md#local-tensor-descent) also addresses averaging. Under $z=t^r$, an invariant holomorphic tensor with $a$ normal differential factors can descend with a pole of order

$$
\left\lfloor a\left(1-\frac1r\right)\right\rfloor.
\tag{29}
$$

Invariance only forces a congruence on the coefficient's vanishing order. It does not force ordinary regular descent. Invariant pluricanonical forms on the cover land in

$$
H^0\left(X,mK_X+\lfloor m\Delta_X\rfloor\right),
\tag{30}
$$

possibly subject to further exceptional-valuation conditions. Their subspace that actually descends regularly to $X$ is the one-dimensional space generated by $\Omega_X^m$. Thus a tensor or norm argument must control the branch poles before using ordinary Bochner or specialness constraints. Equations (5) and (20) show that these poles carry exactly the relevant Iitaka growth.

## Literature consequence

[Verni, *Galois covers of Calabi–Yau manifolds*, arXiv:2507.14359v3](https://arxiv.org/html/2507.14359v3), Questions 1.7–1.8 and Remark 1.9, studies factorization through smooth Calabi–Yau or Kodaira-zero Galois covers and identifies the latter with Kodaira dimension zero of the normal closure. There is no general production theorem: Corollary 1.18 disproves Kodaira-zero factorization for certain abelian-fourfold-to-hyper-Kähler-fourfold covers; §4 also gives failures among elliptic K3 self-maps. Proposition 1.19 is a necessary uniruledness condition assuming a smooth Calabi–Yau Galois envelope already exists. Theorem 1.20 requires a hyper-Kähler target and a regular group action; Theorem 6.3 instead assumes a suitable small compactification. Lemma 3.1 gives a positive rigidity statement for a Kodaira-zero source dominating an abelian target, which is unavailable for our strict source with $H^1(\mathcal O)=0$. Thus universal Kodaira-zero factorization should not be pursued without extra hypotheses. These statements neither construct our maps to rationally connected targets nor disprove the weaker non-general-type criterion in dimension three.

Within Verni's setting where both source and target are smooth with trivial canonical bundle, our arguments give an additional exact comparison. Let $f:X'\dashrightarrow X$ be such a generically finite rational map, and let $B_f$ be its reduced divisorial branch support on $X$. On a common resolution the pullbacks of the two nowhere-zero volume forms are proportional, since the source has geometric genus one. At a normalization prime above a divisor of $X$, their orders therefore give

$$
A_{X'}(v_i)-1=r_i-1,
\qquad\text{hence}\qquad A_{X'}(v_i)=r_i.
\tag{31}
$$

Consequently, the extraction support on $X$ is exactly $B_f$. Moreover, on the domain of definition of $f$ its Jacobian is nowhere zero, so every prime divisor of $X'$ has divisorial center on $X$. The original target is already source-saturated. Inertia acts faithfully on the sheets of the normal closure, so that closure has the same branch support $B_f$ over $X$. Writing $\kappa(E_{\min})$ for the minimum extraction-support Iitaka dimension among smooth target models, the branch theorem and the [intrinsic extraction-support theorem](extraction-production.md#source-divisor-saturation) yield

$$
\boxed{\kappa(L)=\kappa(X,B_f)=\kappa(E_{\min}).}
\tag{32}
$$

Thus a Kodaira-zero Galois envelope exists in this setting exactly when $\kappa(X,B_f)=0$: if such an envelope exists its field contains $L$ and dominates a smooth model of $L$; conversely $L$ itself supplies an envelope when $\kappa(L)=0$. This concerns a Kodaira-zero smooth model, not necessarily a smooth model with trivial canonical bundle. Uniruledness of the branch components alone does not prove this Iitaka-dimension condition. The remaining action is still to produce a map with controlled support, rather than assuming that a Galois envelope removes that support.

## Consequence for the Hodge problem

Return to the strict projective Calabi–Yau threefold class. The two structure-sheaf vanishings are needed for the input class and its inherited Hodge-boundedness results; they were not needed for (1)–(30).

Combining (5) with [the non-general-type normal-closure reduction](non-general-type-normal-closure.md) gives a criterion formulated entirely on the original source:

* If $\kappa(X,B_X)\in\{1,2\}$, a smooth projective Calabi–Yau flop model of $X$ has a fibration over a base of that dimension.
* If $K$ has a rationally connected projective model, $[F:K]\le M$, and $B_X$ is not big, the Hodge sum is uniformly bounded in terms of $M$.
* The complementary case for that criterion is precisely $B_X$ big. Its canonical volume is related to branch volume and branch singularities by (20).

On the target side, (4) refines the earlier extraction-support comparison: extraction contributes to the closure's canonical growth, but unequal ramification contributes as well. Consequently, a general-type closure can contain positivity that has no counterpart in the extraction support alone. One cannot replace the nonbig-extraction criterion by a claim that specialness automatically makes the closure nongeneral type.

The remaining problem is to construct, uniformly in $X$, a bounded-degree lower field with nonbig branch support, or to control the big-branch case by additional geometry. No such construction or control is proved here. The original unrestricted Hodge bound remains unresolved.
