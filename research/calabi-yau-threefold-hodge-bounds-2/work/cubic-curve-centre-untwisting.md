# Cubic curve-centre untwisting

Date: 2026-10-28. Status: new bounded subcase with a complete derivation, pending separate mathematical review. This continues the unit at commit 3000d31. The main result reaches certain noncanonical, and even non-log-canonical, normalizations by producing a small pole field on a complete generic surface. It does not assume that an individual local flop is projective, and it does not construct a lower-degree rationally connected subfield.

## Result

Let $X$ be a strict smooth complex projective Calabi–Yau threefold and let $L/\mathbf C(X)$ be a connected quadratic extension. Write

$$
q:Z=\operatorname{Norm}_{L}(X)\longrightarrow X
$$

for its normal double cover, with reduced branch divisor $B$. Let $q_L$ be the irregularity of a smooth projective model of $L$.

We use the following precise ordinary-curve hypothesis. There are pairwise disjoint smooth connected projective curves $C_i\subset X$ such that, for the blowup

$$
\pi:W=\operatorname{Bl}_{\coprod_i C_i}X\longrightarrow X,
\qquad E_i=\pi^{-1}(C_i),
$$

the divisor $B$ is smooth away from the $C_i$, and

$$
\pi^*B=B_1+\sum_i m_iE_i,
\qquad m_i\ge2,
\tag{1}
$$

where $B_1$ is smooth, intersects every $E_i$ transversely, and $B_1\cap E_i\to C_i$ is finite étale of degree $m_i$. A smooth disconnected $B_1$ is permitted. Thus no unrecorded tangent collision or exceptional point is hidden in the hypothesis.

**Theorem.** Assume the ordinary-curve hypothesis and one of the following alternatives.

* $q_L=1$, every even $m_i$ is at most four, and every curve with $m_i=4$ has genus at most one.
* $q_L\ge2$, every even $m_i$ is at most $2q_L+2$, and every curve with $m_i=2q_L+2$ has genus at most one.

There is no bound on the odd multiplicities, the number of curves, or the genera of the other curves. Then a smooth projective Calabi–Yau flop model of $X$ admits a fibration onto a base of dimension one or two. Consequently these sources have a uniform Hodge bound, independent of $q_L$.

In the non-Galois cubic situation, take $L$ to be the $S_3$ normal closure. The [irregularity calculation](cubic-resolvent-geometry.md#irregularity-bound) already gives $q_L\le2$, so the theorem treats explicit remaining irregular sectors. No rational connectedness or degree-minimality assumption is used in its proof.

The class includes ordinary odd multiplicity at least five and ordinary sextuple curves. Their original double-cover normalization need not be log canonical. Thus the result is not contained merely in the [canonical-normalization criterion](cubic-residual-bound.md).

## The normalized blowup

Write $m_i=2r_i+\epsilon_i$ with $\epsilon_i\in\{0,1\}$. If the original double-cover algebra is $\mathcal O_X\oplus N^{-1}$ with multiplication section of $N^2$, the normalization after the blowup has line bundle

$$
N_1=\pi^*N-\sum_i r_iE_i
$$

and reduced branch divisor

$$
B_1+\sum_i\epsilon_iE_i.
\tag{2}
$$

This follows by dividing a local square-root coordinate by the $r_i$th power of the exceptional equation. In particular the formula changes the model, not the quadratic field.

Let $q_1:Z_1\to W$ be this normal double cover. The branch divisor (2) is simple normal crossing, and at most two branch components meet. Thus $Z_1$ is smooth except for ordinary $A_1$ surface singularities along smooth curves, locally

$$
w^2=uv.
\tag{3}
$$

It has canonical singularities. An equivariant projective resolution $a:Y\to Z_1$ has rationally chain connected fibres; here this is visible directly from the rational exceptional curve of (3). It is also a special case of [Hacon–McKernan, Corollary 1.6](https://arxiv.org/pdf/math/0504330).

For comparison with the non-klt condition on the original cover, the canonical formula is

$$
K_{Z_1}
=q_1^*\!\left(\pi^*(K_X+\tfrac12B)+\sum_i(1-r_i)E_i\right).
\tag{4}
$$

The exceptional valuation of $\operatorname{Bl}_{C_i}X$ has $A_X=2$. Hence its half-branch discrepancy is $2-m_i/2$, which is nonpositive for every $m_i\ge4$. Formula (4) explains why resolving the branch alone cannot be identified with a crepant modification of the original double cover.

## Albanese descent on the blown-up source

Let $\sigma$ be the deck involution. On $Y$, invariant holomorphic one-forms and two-forms descend to $X$ and vanish. Therefore $\sigma$ acts by minus one on both spaces, and every wedge of two holomorphic one-forms is zero. If $q_L>0$, the Albanese image is a curve. Its connected Stein factorization is

$$
f:Y\longrightarrow A,
\qquad g(A)=q_L.
\tag{5}
$$

All holomorphic one-forms come from $A$, so the genus assertion follows. The induced involution $\iota$ on $A$ has no invariant holomorphic one-form, and hence

$$
A/\iota\simeq\mathbf P^1.
\tag{6}
$$

Every fibre of $a$ maps constantly to the positive-genus curve $A$. Thus $f$ descends to an equivariant morphism $h:Z_1\to A$. Taking the finite quotient gives a morphism

$$
g:W=Z_1/\sigma\longrightarrow A/\iota\simeq\mathbf P^1.
\tag{7}
$$

It has connected fibres. Indeed, $a_*\mathcal O_Y=\mathcal O_{Z_1}$ and $f_*\mathcal O_Y=\mathcal O_A$, so $h_*\mathcal O_{Z_1}=\mathcal O_A$; taking invariants after the finite map $A\to A/\iota$ gives $g_*\mathcal O_W=\mathcal O_{\mathbf P^1}$.

The question is whether the exceptional divisors of $W\to X$ permit too many poles on a generic fibre of (7). The remaining argument answers this using their actual curves on that fibre.

## Odd transverse multiplicity

If $m_i$ is odd, $E_i$ is a branch component in (2). Its reduced inverse image maps isomorphically to $E_i$, whose fibres over $C_i$ are projective lines. The morphism $h$ is constant on each such projective line because $g(A)>0$. Consequently

$$
g|_{E_i}\text{ factors through }E_i\longrightarrow C_i.
\tag{8}
$$

One can also see this before descending through the $A_1$ resolution: over a point of $C_i$, the resolution fibre consists of a central projective line and rational arms. Thus odd multiplicities remain harmless for this Albanese descent even when the original cover is not log canonical.

If the resulting map $C_i\to\mathbf P^1$ is nonconstant, the intersection of $E_i$ with a geometric generic fibre of $g$ is a disjoint union of projective lines, namely fibres of $E_i\to C_i$. If it is constant, $E_i$ contributes nothing to that generic fibre.

## Even transverse multiplicity

Suppose $m_i=2r_i$ is even. The inverse image

$$
P_i=q_1^{-1}E_i
$$

is smooth. It is a double cover of the ruled surface $E_i$, branched along the degree-$2r_i$ étale multisection $B_1\cap E_i$. The morphism $P_i\to C_i$ is a smooth family whose fibre $\Gamma$ is a double cover of $\mathbf P^1$ branched at $2r_i$ distinct points. Thus

$$
g(\Gamma)=r_i-1.
\tag{9}
$$

If $r_i-1<q_L$, Riemann–Hurwitz rules out a nonconstant morphism $\Gamma\to A$. Therefore (8) holds again, and the generic-fibre contribution is either empty or a disjoint union of projective lines.

The only remaining even multiplicity in the theorem has

$$
r_i-1=q_L.
\tag{10}
$$

The degree $d$ of $h|_\Gamma$ is constant in the smooth connected family. If it is zero, (8) again applies. Suppose it is positive. At equal genus, Riemann–Hurwitz gives

$$
2q_L-2=d(2q_L-2)+\deg\operatorname{Ram}(h|_\Gamma).
$$

For every $q_L\ge2$, the positive number $2q_L-2$ forces $d=1$ and zero ramification, so the map is an isomorphism. For $q_L=1$, the same formula makes it an étale morphism of elliptic curves, with unrestricted positive degree. In either case the morphism

$$
\Psi_i=(P_i\to C_i,h|_{P_i}):P_i\longrightarrow C_i\times A
\tag{11}
$$

is finite étale. It is an isomorphism for every $q_L\ge2$. To check the étale assertion, the first coordinate is a smooth family map, and the derivative of the second coordinate is nonzero in its fibre direction. Hence the differential of (11) is an isomorphism everywhere; properness and finite fibre degree make the map finite.

Choose a general point $b\in A/\iota$ with inverse image $\{a,\iota(a)\}$. The two curves $h^{-1}(a)\cap P_i$ and $h^{-1}(\iota(a))\cap P_i$ are interchanged by $\sigma$. Their quotient identifies either one with $E_i\cap g^{-1}(b)$. By (11), this curve is a finite étale cover of $C_i$. Every geometric connected component therefore has genus at most one whenever $g(C_i)\le1$.

No bound on the isogeny degree in the elliptic case is needed. A connected étale cover of a rational curve has degree one, and an étale cover of an elliptic curve is elliptic.

## The complete generic surface

Let $k=\mathbf C(\mathbf P^1)$ and let $F=W_\eta$ be the smooth proper generic surface of $g$. All the following intersection calculations may be made after extending $k$ to its algebraic closure. Sections of proper divisor systems commute with field extension, so this does not change their Iitaka dimension.

Let $R$ be the reduced sum of the curves obtained by restricting the horizontal $E_i$ to $F$. The previous two sections prove that its geometric components $R_j$ are smooth, pairwise disjoint, and have genus at most one. Reducedness follows from generic smoothness of each nonconstant map $E_i\to\mathbf P^1$.

Because $\pi$ blows up disjoint smooth curves in a Calabi–Yau threefold,

$$
K_W=\pi^*K_X+\sum_iE_i=\sum_iE_i.
$$

Restriction to the generic fibre therefore gives the exact canonical-support identity

$$
\boxed{K_F\sim R=\sum_jR_j.}
\tag{12}
$$

No exceptional component from the resolution $Y\to Z_1$ appears in (12): the quotient morphism (7) already exists on $W$ itself.

Adjunction and disjointness now give

$$
2g(R_j)-2=(K_F+R_j)R_j=2R_j^2,
\qquad
\boxed{R_j^2=g(R_j)-1\le0.}
\tag{13}
$$

Thus the whole intersection matrix of $R$ is negative semidefinite. This is a statement about the complete support, not merely about the birational type of an individual exceptional divisor.

It follows that

$$
\boxed{\kappa(F,R)=\kappa(F)\le1.}
\tag{14}
$$

Here is a direct section argument. If some multiple of $R$ had two-dimensional image, remove its fixed part to obtain a movable system with moving divisor $M$ and $M^2>0$. The particular member $mR$ contains that fixed part, so $M$ is linearly equivalent to an effective combination of the $R_j$. Its square is nonpositive by the intersection matrix, a contradiction. If all $R_j$ are rational, the matrix is negative definite; any nonzero movable part would have both negative square and nonnegative square. In that case $\kappa(F,R)=0$.

Equivalently, the rational components are disjoint $(-1)$-curves. After contracting them on the surface, the remaining canonical divisor is a disjoint union of elliptic curves of square zero, and is nef with square zero. The argument in (14) does not need a projective threefold contraction of the original curves $C_i$.

## The movable trace and Hodge bound

Choose an effective point divisor $H$ on $\mathbf P^1$ and put

$$
P=g^*H,\qquad D=\pi_*P.
$$

The divisor $D$ is integral Cartier and movable on smooth $X$, and the base pencil injects into its section ring. Thus $\kappa(X,D)\ge1$.

A rational section of $mD$, pulled to $W$ and then restricted to $F$, can have poles only along $R$: every other horizontal prime of $W$ is represented on $X$ and supplies its ordinary nonnegative valuation inequality. Hence ratios of all source sections lie in the pole field

$$
\operatorname{Frac}\!\left(\bigcup_{n\ge0}H^0(F,\mathcal O_F(nR))\right).
$$

Its relative transcendence degree over $k$ is $\kappa(F,R)$. Therefore (14) gives

$$
\boxed{1\le\kappa(X,D)\le1+\kappa(F,R)\le2.}
\tag{15}
$$

This is the [horizontal extraction tolerance criterion](horizontal-extraction-tolerance.md) with its required generic-surface hypothesis now produced by the branch geometry. When all the horizontal components are rational, (15) gives $\kappa(X,D)=1$.

For completeness, a directed minimal-model program for a small effective klt multiple of the movable $D$ consists of smooth projective Calabi–Yau flops. On the nef endpoint, the supplied log abundance theorem makes its transform semiample. Equation (15) supplies a genuine fibration of a smooth projective Calabi–Yau model. The inputs are the supplied 2026-09-24 ordinary minimal-model corollary and log abundance theorem at commit 1581d4cbdd69a0faf34b2089614fe2a814316a6a, used under their effective-boundary hypotheses as in the linked tolerance criterion. The fibred boundedness theorem of [Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 1.2/8.3](https://arxiv.org/html/2507.00973v1) gives the uniform Hodge bound.

## The local sextuple flop

The genus-two case also gives a concrete local untwisting. Suppose $m_i=6$, $C_i\simeq\mathbf P^1$, and $h$ is nonconstant on the exceptional genus-two fibres. Then (11) is an isomorphism

$$
P_i\simeq C_i\times A.
$$

Taking the involution quotient gives

$$
E_i=\mathbf P(N_{C_i/X})\simeq C_i\times\mathbf P^1,
$$

and $g|_{E_i}$ is the second projection. Since $\det N_{C_i/X}=K_{C_i}=\mathcal O_{\mathbf P^1}(-2)$, the splitting of vector bundles on $\mathbf P^1$ gives

$$
\boxed{N_{C_i/X}\simeq\mathcal O(-1)\oplus\mathcal O(-1).}
\tag{16}
$$

The six branch directions are the constant Weierstrass sections of $A\to A/\iota$. Write the first factor of $E_i\simeq\mathbf P^1\times\mathbf P^1$ for the original $C_i$. Then

$$
\mathcal O_{E_i}(E_i)=\mathcal O(-1,-1),\qquad
\mathcal O_{E_i}(B_1)=\mathcal O(0,6),\qquad B C_i=-6.
\tag{17}
$$

The local Atiyah flop contracts the other ruling of $E_i$. Formula (17) shows that the transformed branch divisor no longer contains the new curve: its strict transform meets $E_i$ in six curves contracted to six points. The original ordinary transverse condition makes the transformed branch smooth at those points. Thus the sextuple branch centre has a genuine local birational untwisting.

An isolated $(-1,-1)$ curve does not by itself guarantee an individually projective flop. The theorem avoids imposing that extra condition. On the complete generic surface, the same operation is simply the contraction of the $(-1)$-curve $R_j$, and the pole-field argument (15) produces a projective Calabi–Yau fibration by the authorized minimal-model machinery.

## A local restriction on finite cubic presentations

There is a useful sharper localization of the remaining cubic obstruction.

**Lemma.** If a degree-three morphism between smooth complex threefolds is finite, its normal closure has canonical singularities locally over the source. Consequently the reduced branch $B$ of the quadratic normal closure over that source satisfies $(X,B/2)$ klt there.

The assertion concerns the full finite cover, including every sheet over a target neighbourhood. It need not hold merely because one sheet is smooth and unramified.

**Proof.** Finite maps between smooth spaces of the same dimension are flat. A local fibre algebra is an Artinian complete intersection, hence Gorenstein, of length at most three. A local length-three Gorenstein algebra has embedding dimension one: the embedding-dimension-two alternative would have Hilbert function $(1,2)$ and two-dimensional socle. Thus the degree-three germ at a triple fibre point is monogenic. After a change of generator it has equation

$$
z^3+a z+b=0
\tag{18}
$$

over the smooth target. At a triple-root point $z=a=b=0$, smoothness of the source forces $db\ne0$. Take target coordinates $(x,y,b)$. Solving (18) for $b$ gives source coordinates $(x,y,z)$.

The other two roots have quadratic discriminant

$$
-3z^2-4a.
\tag{19}
$$

If $da$ has a nonzero $x$ or $y$ component, the branch germ is smooth. Otherwise its first derivative vanishes, while its $z^2$ coefficient is a unit: differentiating the implicit equation shows that $b_z=b_{zz}=0$ at the triple-root point. The analytic or formal Morse lemma with parameters puts the quadratic cover into the form

$$
uv+c(x,y)=0.
\tag{20}
$$

For nonzero $c$, a general hyperplane section is a Du Val $A$ surface, so (20) is a cDV singularity and is canonical; see [Reid, *Minimal models of canonical 3-folds*, Corollary 1.11](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/reid2.pdf). If $c=0$, its normalization is the disjoint union of the two smooth local branches.

At a fibre of type $2+1$, the local degree-two source is a smooth double cover of a smooth target. Its branch is smooth, because the double-cover hypersurface is smooth. The normal closure is therefore smooth locally both over that source sheet and over the unramified sheet. A $1+1+1$ fibre is étale. These cases prove the lemma. $\square$

This excludes a non-klt curve centre from every region admitting a full finite smooth cubic presentation. It does not produce such a presentation across a base curve of a rational map, or across a target whose other sheets are singular or exceptional.

## Remaining field-theoretic obstruction

The main theorem leaves three explicit mechanisms unresolved.

* At even multiplicity greater than $2q_L+2$, the exceptional hyperelliptic fibre has genus larger than the Albanese curve. A nonconstant map to the latter can be ramified, and the horizontal curves on the complete generic surface can have genus greater than one.
* At the critical even multiplicity $2q_L+2$, a centre of genus greater than one gives finite étale horizontal covers of genus greater than one. Their canonical self-intersection in (13) is positive, so the preceding negative-semidefinite support argument no longer applies.
* Nonordinary tangent collisions or unrecorded point centres can add further horizontal components and intersections. Their full intersection matrix must be controlled; individual ruled exceptional divisors do not suffice.

The blowup, normalization, and generic-surface contractions used here do not change $\mathbf C(X)$ or its chosen subfield $K$. In the non-Galois cubic case the natural Galois action does not itself supply a new involution of $\mathbf C(X)$ over $K$, since $N_{S_3}(H)/H$ is trivial. A lower-degree rationally connected subfield would therefore require additional global geometry that changes the subfield, not merely the local double-cover deck involution.

Degree-minimality has not been used to exclude any of these residual mechanisms. The achieved alternative is instead a genuine fibration whenever the ordinary curve-centre geometry supplies the required low-genus canonical support. No universal upper bound on the centre genus, transverse multiplicity, or generic-surface pole field is claimed.
