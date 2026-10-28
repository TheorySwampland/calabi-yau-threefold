# Cubic promotion from the actual graded image

Date: 2026-10-28. Status: new explicit field construction, equivalent graded-image test, and boundedness consequence, with proofs below, pending separate mathematical review. This continues from commit 7e68658. The test produces an actual cubic quotient when it succeeds. Existence of a successful choice for an arbitrary source is not proved.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold and let $H$ be an integral nef-big divisor whose complete system is free and birational. Choose independent sections $s_0,s_1\in H^0(X,H)$ whose zero divisors are reduced and have no common prime, and extend them to a basis $s_0,s_1,s_2,\ldots,s_{n-1}$. Put

$$
F=\mathbf C(X),\qquad
u=\frac{s_0}{s_1},\qquad M=F(r),\quad r^2=u,
$$

and define actual rational functions

$$
J=\frac{27(1-u)^2}{(u+3)^3},\qquad
a_i=\frac{s_i}{s_0+3s_1}\quad(i\ge2),\qquad
K_*:=\mathbf C(J,a_2,\ldots,a_{n-1})\subset F.
\tag{1}
$$

**Theorem A.** The construction has exactly two field-degree outcomes:

$$
\boxed{[F:K_*]=1\quad\text{or}\quad[F:K_*]=3.}
\tag{2}
$$

In the proper case, $M/K_*$ is $S_3$-Galois and is the actual normal closure of $F/K_*$. There is then a proper generically finite morphism of degree three

$$
X\longrightarrow Q
\tag{3}
$$

with $Q$ uniruled. Consequently all successful constructions have uniformly Hodge-bounded sources. If $Q$ is rationally connected, in particular in the finite-fundamental-group residual source class, both $H^3$ and $\operatorname{vol}(M)$ have absolute upper bounds.

No canonical-singularity assumption on the normalization in $M$ is needed. If $M$ is the third quadratic cover of the preceding parity construction, a proper $K_*$ is genuinely outside the old four-element field frame: its two old cubic targets have different quadratic normal closures.

The equivalent success test is finite. On the actual dualizing image of the double cover, use coordinates $(s_0,z,s_1,s_i)$ with $z^2=s_0s_1$, and consider

$$
\begin{aligned}
T(s_0)&=(s_0+6z+9s_1)/4,\\
T(z)&=(-s_0-2z+3s_1)/4,\\
T(s_1)&=(s_0-2z+s_1)/4,\\
T(s_i)&=s_i\quad(i\ge2).
\end{aligned}
\tag{4}
$$

**Theorem B.** One has

$$
\boxed{K_*\ne F
\quad\Longleftrightarrow\quad
T\text{ preserves the full homogeneous ideal of that actual image}.}
\tag{5}
$$

The matrix always preserves $z^2-s_0s_1$. That universal relation alone does not prove (5). The remaining source equations must also be preserved.

## Input and distinction from the rigid operation

[ENTRY.md](../ENTRY.md) was reread in full. The fixed-cover rigidity of [parity-tie-production.md](parity-tie-production.md) is retained: changing a quadratic generator at minimum volume supplies no new minimum pencil, and the old $S_3\times S_3$ action supplies no third cubic field in its fixed frame.

Operation (1) instead chooses a new embedded subfield using a complement to the distinguished sections. Its properness depends on the complete source equations. In the proper case it supplies the missing order-three automorphism and a regular quotient; a lift is not inferred merely from a Möbius formula on a rational function.

The boundedness input is the established [effective rationally connected norm-pair mechanism](cubic-residual-bound.md#the-effective-rationally-connected-norm-pair), using [Chen–Di Cerbo–Han–Jiang–Svaldi, Theorem 1.6, arXiv:1804.09127v2](https://arxiv.org/pdf/1804.09127). The inherited uniruled-image reduction treats finite fundamental group, while the infinite-fundamental-group strict Calabi–Yau class is already Hodge bounded; see [selector-extraction-bridge.md](selector-extraction-bridge.md#atomicity-gives-the-geometric-condition). These inputs are not re-audited.

## The index is one or three

Birationality of the complete $|H|$ map gives

$$
F=\mathbf C(u,a_2,\ldots,a_{n-1})=K_*(u),
\qquad M=K_*(r).
\tag{6}
$$

Indeed $s_i/s_1=a_i(u+3)$, so these functions recover all complete-system ratios. The reduced, disjoint nonzero zero and pole divisors make $u$ nonsquare, so $[M:F]=2$.

The extension $\mathbf C(r)/\mathbf C(J)$ is the fixed $S_3$ extension from [the cubic normal form](cubic-field-reduction.md#explicit-canonical-field-normal-form), with generators

$$
r\longmapsto-r,\qquad r\longmapsto\frac{r+3}{1-r}.
\tag{7}
$$

After scalar extension to $K_*$, the compositum $M/K_*$ is Galois with group a subgroup of $S_3$. Its degree is twice $[F:K_*]$. The even subgroup orders of $S_3$ are two and six, proving (2). In the latter case, the order-two subgroup fixing $F$ has trivial core, so $M$ is exactly the normal closure.

This constructs a field, rather than merely a possible target image. It leaves a concrete failure mode: the functions in (1) may already generate all of $F$.

## The free ample model and its double cover

Let $p:X\to Y$ be the Stein factorization of the complete $H$ morphism. There is an ample generated Cartier divisor $A$ on normal $Y$ with $H=p^*A$, and $p$ is birational. The [nonextracting Calabi–Yau lemma](cubic-residual-bound.md#a-nonextracting-calabiyau-model) gives

$$
Y\text{ canonical and Gorenstein},\qquad K_Y=0.
\tag{8}
$$

The sections descend to $A$. Their product $b=s_0s_1$ has reduced divisor at every prime of $Y$, since every such prime is represented on $X$. Normalize $Y$ in $M$:

$$
q:\overline Z\longrightarrow Y,\qquad
q_*\mathcal O_{\overline Z}
=\mathcal O_Y\oplus\mathcal O_Y(-A),\qquad z^2=b.
\tag{9}
$$

This algebra is Cohen–Macaulay because $Y$ is Gorenstein, and regular in codimension one because the branch is reduced. Thus it is normal and is the required normalization. Adjunction gives

$$
\omega_{\overline Z}\simeq q^*\mathcal O_Y(A).
\tag{10}
$$

This line bundle is ample and generated. Its complete section coordinates are $s_0,z,s_1,s_i$ and generate $M$: the $s_i$ recover $F$, and $z/s_1=r$. Its complete morphism is therefore finite and birational onto its projective image $C$. Hence $\overline Z$ is the normalization of $C$.

The image is defined by the dualizing line bundle (10). It is not being identified with the canonical model of a smooth model of $M$, since $\overline Z$ need not be canonical.

## The order-three test on the full image

The matrix (4) has order three, fixes $s_0+3s_1$, and preserves $z^2-s_0s_1$. On the conic it gives $T(z)/T(s_1)=(r+3)/(1-r)$. Together with the deck reflection it satisfies the $S_3$ relations. In the natural dualizing linearization the reflection acts by $+1$ on $z$, the pulled-back source form, and by $-1$ on every $s_i$.

If $K_*\ne F$, the field automorphism in (7) fixes every $a_i$. Its action on coordinate ratios is exactly (4), so $T$ preserves their image and its homogeneous ideal. Conversely, if $T$ preserves $C$, it gives a nontrivial order-three automorphism of $M$ fixing $J,a_i$. Together with the deck reflection it supplies six automorphisms over $K_*$. Equation (6) bounds the degree by six, so the proper case of (2) holds. This proves (5).

Image automorphisms lift uniquely to the normalization $\overline Z$. Therefore the successful test yields a regular $S_3$ action on (9), with order-two quotient $Y$. The quotient

$$
Q=\overline Z/S_3
$$

receives a finite degree-three morphism from $Y$. Composing with $p$ proves (3).

Let $I_Y$ be the homogeneous ideal of the complete coordinate image of $Y$. The actual image ideal is

$$
I_C=I_Y\cdot\mathbf C[s_0,z,s_1,s_i]+(z^2-s_0s_1).
\tag{11}
$$

Indeed reduction modulo the monic quadratic leaves $a(s_i)+z\,b(s_i)$; independence of $1,z$ over $F$ forces both coefficients to vanish on the source image. Thus (5) is an ideal-membership test on a finite set of actual source equations.

## The quotient is uniruled and the source is bounded

The canonical form on $Y$ gives the norm boundary of its finite cubic map:

$$
3(K_Q+\Gamma)\sim0,\qquad
(Q,\Gamma)\text{ is }\tfrac13\text{-lc},\qquad \Gamma\ge0.
\tag{12}
$$

For the reduced full-inertia-two and full-inertia-three divisors $B_2,B_3$, the partial and full branch boundaries are

$$
\Gamma=\tfrac13B_2+\tfrac23B_3,\qquad
\Theta=\tfrac12B_2+\tfrac23B_3.
\tag{13}
$$

Finite ramification and (12) give

$$
K_{\overline Z}\sim_{\mathbf Q}
\pi^*(\Theta-\Gamma)=\pi^*(B_2/6),
\qquad \pi:\overline Z\to Q.
\tag{14}
$$

Since (10) is ample, $B_2\ne0$, so $\Gamma\ne0$. For an ample Cartier divisor $L$ on $Q$ and a smooth resolution $\rho:Q'\to Q$,

$$
K_{Q'}\cdot(\rho^*L)^2
=K_Q\cdot L^2
=-\Gamma\cdot L^2<0.
$$

Thus $K_{Q'}$ is not pseudoeffective and $Q$ is uniruled. This is the ramified-target implication in [the bounded-degree morphism argument](../../calabi-yau-threefold-hodge-bounds/work/bounded-degree-rationally-connected-map.md). Outside the already bounded infinite-fundamental-group source sector, the inherited rational-image reduction makes $Q$ rationally connected without changing degree.

For rationally connected $Q$, the norm pairs (12)–(13) are log bounded modulo flops. Normalize a bounded target model in $F$. Its primes are represented on $Y$, hence on $X$, so the established section-ring transfer produces uniformly bounded integral movable source volume. This proves the Hodge conclusion; the infinite-fundamental-group sector is included by its existing Hodge bound.

There is also a bound for the actual $H^3$ when $Q$ is rationally connected. The bounded norm-pair models have bounded reduced branch support. A uniformly bounded-degree Cartier hypersurface contains that support. Normalize the bounded target in $M$ and compare reflexive canonical sections in codimension one with those on $\overline Z$. Equation (14) embeds them into pullback hypersurface sections. The [normal-closure volume calculation](cubic-residual-bound.md#bounding-the-normal-closure-volume-itself) then supplies an absolute constant $C$ such that

$$
\boxed{2H^3=K_{\overline Z}^3\le C,\qquad
\operatorname{vol}(M)\le K_{\overline Z}^3\le C.}
\tag{15}
$$

The equality uses the ample dualizing class (10) and $\deg q=2$. The smooth canonical-volume inequality uses injection into reflexive pluriforms, not canonicality of $\overline Z$. Thus successful promotion controls volume as well as producing a genuine cubic field.

## A trace-and-norm form of the test

Put $R=\mathbf C(a_2,\ldots,a_{n-1})$. Suppose the codimension-one subsystem defining $R$ has degree three, so $[F:R]=3$, and write the minimal polynomial of $u$ as

$$
u^3+\alpha u^2+\beta u+\gamma=0.
$$

Then $J\in R$, equivalently $K_*=R$, holds exactly when

$$
\boxed{\beta+2\alpha=45,\qquad\gamma-\alpha=18.}
\tag{16}
$$

Indeed expansion of $J(u+3)^3-27(1-u)^2$ gives

$$
\alpha=9-27/J,\qquad
\beta=27+54/J,\qquad
\gamma=27-27/J.
$$

Conversely (16) gives $J=27/(9-\alpha)$. The denominator cannot vanish for an irreducible cubic: that case gives $(u+3)^3$. In trace-and-norm form,

$$
\operatorname{Nm}_{F/R}(u)=\operatorname{Tr}_{F/R}(u)-18,
\qquad
\operatorname{Tr}_{F/R}(u^2)
=\operatorname{Tr}_{F/R}(u)^2-4\operatorname{Tr}_{F/R}(u)-90.
\tag{17}
$$

These traces are over the new projection field $R$. Taking them only over the old cubic field cannot produce a different cubic target: any subfield of the old $K$ with index three in $F$ equals $K$.

## Why the conic matrix is intrinsic in the atomic sector

Assume additionally that the source degree-one image has no nonzero quadratic relation of rank at most four. This is an inherited property of an actual minimum selector in the nonfibred class; see [the minimum relation exclusion](../../calabi-yau-threefold-hodge-bounds/work/free-minimum-reduced-vertex-bound.md#divisor-section-exclusion).

The unique rank-at-most-three quadric in $I_C$ is then

$$
z^2-s_0s_1.
\tag{18}
$$

Every quadratic relation is $a(z^2-s_0s_1)+q_Y(s_i)$, by (11). If $a\ne0$ and its rank is at most three, the rank of $q_Y-a s_0s_1$ is at most two. Hence $q_Y$ has rank at most four and vanishes. The case $a=0$ follows from the same source exclusion.

Every regular automorphism of $\overline Z$ acts on its complete dualizing section space and preserves the three-dimensional support of (18). A faithful regular $S_3$ extension of the deck reflection has exactly one standard summand on that section space: its reflection-fixed space is the one-dimensional source canonical space, and a faithful action on the finite birational image requires a standard summand. All remaining summands are sign representations.

Thus the conic support is the standard summand plus a sign line; a stable complementary sign space can be chosen inside $H^0(X,H)$. Every $S_3$ subgroup of the conic's $\operatorname{PGL}_2$ containing $r\mapsto-r$ is conjugate to (7) by a transformation centralizing that reflection, namely rescaling or inversion of $r$. After these changes and the choice of complementary sign sections, its action is (4).

The matrix family is therefore exhaustive for **regular** $S_3$ promotions on this model in the stated sector. It is not asserted to exhaust birational actions that do not preserve this finite normalization.

## Relation to the high-jet construction

The test applies to an actual reduced high-jet pair from the source system whenever the complete $|H|$ is free and birational. The remaining basis sections are a complete-system complement; the free full model is not replaced by the base-pointed jet subsystem. Highly noncanonical branch points imposed by those jets are allowed in the proof above.

What the jet construction supplies so far is section existence and a sublinear generic-surface canonical volume, as recorded in [selector-volume-deficit.md](selector-volume-deficit.md). It does not supply invariance of (11). The universal quadric imposes no condition on the remaining source equations, and preserving it alone gives no order-three automorphism of the threefold field.

There is an immediate failure certificate. If

$$
\langle s_0+3s_1,s_2,\ldots,s_{n-1}\rangle
$$

already maps $X$ birationally, its ratios $a_i$ generate $F$, so $K_*=F$. Success requires a genuinely nonbirational one-point projection with the additional full-ideal symmetry. High jet orders at chosen points do not automatically force this global condition.

The equations can be incorporated into a finite presentation of the actual graded image or its multiplication tensors. No Reynolds average is substituted for a solution: averaging equations or a multiplication table need not preserve the source ideal, associativity, normality, or the Calabi–Yau field. Existence of a point on the invariant locus remains the production problem.

## Remaining requirement

The new contribution is a field that is explicitly constructed, whose index is proved to be one or three, and whose successful proper case yields a regular finite cubic quotient and a uniform bound. It gives a concrete full-image symmetry to test against source equations and high-jet choices.

The construction has not been forced to succeed for every residual source. The missing assertion is full ideal stability for some permitted pair and complement, or another argument that the field in (1) is proper. The reduced-zero rigidity remains valid; an arbitrary quadratic extension or same-class pencil is not being declared a cubic quotient. The unrestricted Hodge problem remains unresolved.
