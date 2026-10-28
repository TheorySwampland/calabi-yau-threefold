# Integral volume descent on a crepant quotient field

Date: 2026-10-28. Starting state: 876fc24. Status: new integral-volume descent theorem, with complete derivation below; pending separate mathematical review. On an actual finite smooth-source endpoint, rounding a descended Weil polarization removes the previous Cartier-index obstruction. A smooth projective crepant target model is also produced, including for non-Galois finite maps. The remaining model hypothesis is actual finiteness from a smooth source.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold, $H$ an integral nef-big divisor, and $V=H^3$. Suppose a section subspace

$$
A\subseteq H^0(X,H)
$$

has no fixed prime divisor and defines the lower field

$$
R=\mathbf C(a/a_0:a\in A)\subseteq F=\mathbf C(X),
\qquad e=[F:R]\ge2.
\tag{1}
$$

Assume this inclusion is realized by an actual finite surjective morphism

$$
q:X\longrightarrow T
\tag{2}
$$

to a normal projective model of $R$. Assume also that the source volume form descends: there is a rational three-form $\theta$ of $R$ such that

$$
q^*\theta=\Omega_X.
\tag{3}
$$

**Theorem.** There is a smooth strict projective Calabi–Yau threefold $Z$ with function field $R$, and an explicitly constructed integral big movable divisor $M$ on $Z$, such that

$$
\boxed{0<\operatorname{vol}_Z(M)\le\frac Ve.}
\tag{4}
$$

The degree-one system of $M$ is birational. If $H$ is the actual minimum movable selector on $X$, then

$$
\boxed{\mu_{\rm mov}(Z)\le
\left\lfloor\frac{\mu_{\rm mov}(X)}e\right\rfloor
<\mu_{\rm mov}(X).}
\tag{5}
$$

No Galois hypothesis or Cartier hypothesis on the descended Weil divisor is required. The variety $Z$ is on the new field $R$, so (5) is a genuine decrease across fields, not a contradiction to the minimum on the original $X$.

The same theorem applies when (2) is finite on a smooth Calabi–Yau flop model carrying the nef transform of the same selector and section space. A finite endpoint with only a singular terminal source does not automatically satisfy this smooth-source hypothesis.

## Rounding an integral Weil polarization

The elementary mechanism is useful independently of the finite map. Let $T$ be normal projective, let $B$ be an effective integral $\mathbf Q$-Cartier Weil divisor, and let $r:Z\to T$ be a projective birational morphism with $Z$ smooth. Put

$$
P=r^*B,\qquad D=\lfloor P\rfloor.
\tag{6}
$$

Although $P$ may be fractional, $D$ is an integral Cartier divisor on $Z$. For every integer $m\ge1$ there is an exact identification

$$
\boxed{
H^0(T,\mathcal O_T(mB))
=H^0(Z,\mathcal O_Z(\lfloor mP\rfloor)).
}
\tag{7}
$$

Here the downstairs sheaf is the rank-one reflexive divisorial sheaf. A rational function $u$ belongs to its section space exactly when $\operatorname{div}_T(u)+mB\ge0$. This is an effective $\mathbf Q$-Cartier divisor, so its pullback is effective. Since $\operatorname{div}_Z(u)$ is integral, rounding gives

$$
\operatorname{div}_Z(u)+\lfloor mP\rfloor\ge0.
$$

Conversely, push this effective divisor to $T$. The strict-transform coefficients of $mB$ are integral and the exceptional terms disappear, giving the original downstairs inequality. This proves (7).

Now assume $B$ is nef and big and a subspace of $H^0(T,\mathcal O_T(B))$ has ratios generating $\mathbf C(T)$. By (7) with $m=1$, the same subspace belongs to $H^0(Z,D)$ and gives a birational map. Let $F_D$ be the fixed divisor of the complete system $|D|$, and define

$$
M=D-F_D.
\tag{8}
$$

Then $M$ is integral, has no fixed prime divisor, and has a birational degree-one system. In particular it is big. Moreover $M\le D\le P$, so volume monotonicity and nefness of $P$ give

$$
\boxed{0<\operatorname{vol}_Z(M)\le
\operatorname{vol}_Z(P)=B^{\dim T}.}
\tag{9}
$$

This does not identify $H^0(Z,mD)$ with $H^0(T,\mathcal O_T(mB))$ for all $m$: usually $m\lfloor P\rfloor\ne\lfloor mP\rfloor$. The exact degree-one transfer supplies bigness, and the divisor inequality supplies the volume bound. No equality of those two Cartier section rings is needed.

Changing $B$ by a principal divisor changes $D$ by its integral principal pullback, so the construction is independent of that choice at the level of linear equivalence.

## The finite map supplies the Weil divisor

For (1)–(2), the [finite-model divisor descent](canonical-field-descent.md#an-actual-finite-model-forces-divisor-descent) supplies an effective integral Weil divisor $B$ on $T$ with

$$
\boxed{q^*B=\operatorname{div}(a_0),\qquad
eB\text{ Cartier},\qquad B\text{ nef and big},\qquad
B^3=V/e.}
\tag{10}
$$

At a prime $P$ of $T$, let $E_i$ be the primes above it, with ramification indices $r_i$, and let $n_i$ be their coefficients in $\operatorname{div}(a_0)$. For $f_a=a/a_0\in R$, the absence of a fixed prime in $A$ gives

$$
0=n_i+r_i\min_{a\in A}\operatorname{ord}_P(f_a).
\tag{11}
$$

Thus $n_i/r_i$ is the same nonnegative integer for every sheet; use it as the coefficient of $P$ in $B$. Finiteness ensures every source prime is covered by this calculation. Taking a local norm of a trivialization of the Cartier pullback gives the Cartier divisor $eB$. Nefness and the top intersection number descend under the finite map.

The same calculation identifies the ratios $f_a$ with sections of the reflexive sheaf $\mathcal O_T(B)$. Their field is all of $\mathbf C(T)$ by the definition of $R$. Thus the birational degree-one hypothesis in the rounding argument comes from the actual section space.

## A finite smooth-source endpoint has a projective crepant resolution

At a prime $E$ of $X$ over a prime $P$ of $T$, let $r_E$ be its ramification index and $k_P=\operatorname{ord}_P(\theta)\in\mathbf Z$. Equation (3) and the top-form order formula give

$$
0=\operatorname{ord}_E(\Omega_X)
=r_Ek_P+(r_E-1),
$$

hence

$$
\boxed{r_E(k_P+1)=1,\qquad r_E=1,\qquad k_P=0.}
\tag{12}
$$

Thus $q$ is quasi-étale. Actual finiteness ensures the source valuations in this calculation are genuine primes of the smooth $X$.

Let $L/R$ be the normal closure of $F/R$, and let $W$ be the normalization of $T$ in $L$. The normal closure is unramified over every target prime, since the original extension is unramified at every sheet there. Therefore the finite map $W\to X$ is unramified over every prime of $X$. [Zariski–Nagata purity, Stacks Project Lemma 58.21.4](https://stacks.math.columbia.edu/tag/0BMB), makes

$$
W\longrightarrow X
\tag{13}
$$

finite étale. In particular $W$ is smooth and projective. This is the normal-closure argument of [the purity note](nonuniruled-cover-purity.md#the-normal-closure-and-purity), with both valuation gates supplied by the actual finite morphism.

The deck group $G=\operatorname{Gal}(L/R)$ acts regularly on $W$, and $T=W/G$. The pullback of $\theta$ is a nowhere-zero volume form on $W$, since it is also the étale pullback of $\Omega_X$. It is $G$-invariant.

[Bridgeland–King–Reid, *The McKay correspondence as an equivalence of derived categories*, Theorem 1.2, J. Amer. Math. Soc. 14 (2001), printed p. 537](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/BKR.pdf#page=3), applies to a smooth quasiprojective complex variety of dimension at most three whose canonical bundle is locally equivariantly trivial. It makes $G$-Hilb$(W)$ a smooth crepant resolution of $W/G$. The Hilbert–Chow morphism is projective, as stated on [printed p. 536](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/BKR.pdf#page=2). The global invariant volume form verifies the equivariant hypothesis.

Consequently

$$
r:Z=G\text{-Hilb}(W)\longrightarrow T
\tag{14}
$$

is a smooth projective crepant resolution with $K_Z\simeq\mathcal O_Z$. It is strict Calabi–Yau: the dominant generically finite rational map $X\dashrightarrow Z$ injects holomorphic one- and two-forms on $Z$ into those on a smooth resolution of $X$, hence into those on $X$. These spaces vanish, and Hodge symmetry gives $H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0$.

Applying (6)–(9) to (10) on this $Z$ proves (4). The inherited integral movable-volume spectrum consists of positive integers on smooth strict Calabi–Yau flop classes, so (5) follows.

## The quadratic index-two case is included

For a regular involution preserving $\Omega_X$, the quotient has its actual projective crepant resolution; it can also be constructed by blowing up the disjoint fixed curves before taking the quotient. The previous descended polarization satisfies

$$
q^*B\sim H,\qquad B^3=V/2,\qquad 2B\text{ Cartier}.
$$

Even when $B$ itself is not Cartier, (6)–(9) produce an integral big movable divisor of volume at most $V/2$ on the new smooth field. Along a quotient curve of index two, the fractional coefficient of $r^*B$ on the corresponding exceptional prime is $1/2$; rounding subtracts that fractional exceptional part. It does not replace $B$ by $2B$.

Thus the Cartier-index-two branch no longer obstructs integral-volume descent once the finite endpoint exists. The fixed part removed in (8) may contain further exceptional contributions; the volume bound remains valid.

## Application to actual canonical fields

In the positive-geometric-genus canonical-image branch, [canonical-form descent](canonical-field-descent.md#what-canonical-form-descent-supplies) gives precisely (3). The actual adjoint space has no fixed prime and its ratios generate the selected lower field. Hence an actual finite realization from a smooth source is enough to apply the theorem.

If that extension is Galois and $X$ has Picard number one, its deck transformations are regular by the inherited Picard-one regularity lemma. Its quotient is an actual finite realization. The theorem therefore applies to the quadratic case, cyclic cubic case, and both quartic Galois groups whenever they arise as these actual canonical fields. At arbitrary Picard rank it also applies when the relevant action is already regular.

An invariant pluricanonical form alone is weaker than (3): it need not make the canonical character trivial. A merely birational deck action is likewise not substituted for a regular finite endpoint.

## What has and has not descended

The output is a genuine integral movable divisor on a different smooth strict Calabi–Yau field, with a multiplicative decrease at least $e$. It closes both the Cartier-index and projective-crepant-resolution gates for actual finite maps from a smooth source satisfying (3).

It does not make an arbitrary rational map finite. In particular, a finite map on a singular terminal small model does not automatically give (13) with a regular deck action on a smooth model. That model-production question remains separate.

At each stage where the same hypotheses are produced again for the new minimum selector, (5) permits another integer descent. This alone does not establish that every endpoint admits a useful lower field, that the terminal sector is uniformly bounded, or that Hodge bounds transfer back through a chain with a uniform constant. No unrestricted Hodge bound follows solely from this note.
