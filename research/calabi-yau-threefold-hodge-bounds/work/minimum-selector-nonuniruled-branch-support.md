# Nonuniruled projection and bounded branch support

Date: 2026-10-23. Status: new deduction. In the generically lci rank-six branch, the minimum-selector condition bounds the number of planes on the coordinate target, independently of its uniruledness. When the target is nonuniruled, pullback of a pluricanonical form forces every divisorial branch component of the associated finite cover to be a coordinate-exceptional image. The established nonplane-charge bound therefore bounds the reduced branch support. Bounded compactification and low-degree Hodge injection then give a uniform Hodge-sum bound for this branch, without a period-generic hypothesis or a bound on the original selector volume.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold over $\mathbf C$ in a nonfibred smooth birational class. Let $H$ be an integral nef minimum positive integral movable-volume selector whose complete system is free and birational, and suppose

$$
d=H^3>0,
\qquad c_2(X)H\ge2d.
\tag{1}
$$

Choose a general relation in an irreducible component of the reduced genuine rank-six relation locus. Assume that its coordinate image has dimension three and that the coordinate-base ideal is a regular sequence of length two at every generic curve point. Arbitrary non-lci, embedded, or isolated structure at finitely many points is allowed, as in the [mixed-base linkage budget](minimum-selector-mixed-linkage-budget.md).

Let $I$ be the coordinate ideal and let

$$
\pi_0:Y_0=\operatorname{Nor}(\operatorname{Bl}_I X)\longrightarrow X,
\qquad I\mathcal O_{Y_0}=\mathcal O_{Y_0}(-D_0),
\qquad L_0=\pi_0^*H-D_0.
\tag{2}
$$

The six divided coordinates define $f_0:Y_0\to T\subset Q^4\subset\mathbf P^5$. Write

$$
T\in|\mathcal O_{Q^4}(A)|,
\qquad e=[\mathbf C(X):\mathbf C(T)],
\qquad V=L_0^3=2Ae.
\tag{3}
$$

Suppose in addition that $T$ is nonuniruled. Let

$$
p:Z\longrightarrow T
\tag{4}
$$

be the normalization of $T$ in $\mathbf C(X)$. This is a finite dominant morphism from a normal integral threefold, and $Z$ is birational to $X$.

**Theorem.** There is a reduced union of surfaces $B\subset T$ satisfying

$$
\boxed{\deg T\le48,
\qquad\deg B\le118\,817,
\qquad e\le12,}
\tag{5}
$$

such that

$$
\boxed{p^{-1}(U)\longrightarrow U
\text{ is finite étale of degree }e,
\qquad U=T_{\mathrm{sm}}\setminus B.}
\tag{6}
$$

One may take $B$ to be the union of all planes contained in $T$ and all nonplane surface images of the prime components of $D_0$. Thus $(T,B)$ belongs to a family of pairs of bounded degree in the fixed projective space $\mathbf P^5$.

The theorem concerns the reduced support of the branch locus. The coefficients of exceptional plane divisors can remain large. Its final corollary below bounds $h^{1,1}(X)+h^{2,1}(X)$ uniformly under the stated assumptions. No period-generic hypothesis is imposed.

## Numerical input

The [mixed-base linkage budget](minimum-selector-mixed-linkage-budget.md#point-centered-nonplane-charge) gives

$$
4\le V\le48,
\qquad \mu_{\mathrm{np}}
=\sum_{f_0(F_i)\text{ a nonplane surface}}
q_iL_0^2F_i
\le91\,169,
\tag{7}
$$

where $D_0=\sum_iq_iF_i$. Divisors whose image has dimension at most one contribute zero. Since the six coordinate sections are independent, $T$ is not contained in a hyperplane; consequently $A\ge2$. Equation (3) therefore gives

$$
\boxed{2\le A\le24,
\qquad 1\le e\le12,
\qquad\deg T=2A\le48.}
\tag{8}
$$

No bound for $d$ is needed in the following argument.

## Plane count

The set of planes contained in $T$ is finite for every coordinate target in the stated minimum-selector setting, whether or not $T$ is nonuniruled. To prove this, fix a plane $\Pi\subset T$ and use the finite normalization cover $Z\to T$ in (4). Lying over under a finite dominant morphism supplies a prime divisor of $Z$ dominating $\Pi$. The coordinate morphism factors as $Y_0\to Z\to T$, with the first map proper and birational. Its strict transform is therefore a prime divisor $F\subset Y_0$ mapping onto $\Pi$; at the generic point of the divisor on normal $Z$, the birational map is an isomorphism.

If $\pi_0(F)$ were a prime divisor $E\subset X$, the three independent linear equations of $\Pi\subset\mathbf P^5$ would give three independent sections of $H$ vanishing along $E$. The coordinate base has no divisorial component, so this assertion can be checked at the generic point of $E$. Dividing by the defining section of $E$ would give $h^0(X,H-E)\ge3$, contradicting the [minimum-selector divisor section exclusion](free-minimum-reduced-vertex-bound.md#divisor-section-exclusion), which gives $h^0(X,H-E)\le1$ for every nonzero effective $E$.

Thus $F$ is $\pi_0$-exceptional and is a component of $D_0$. There are only finitely many such components. Distinct planes require distinct image divisors among them, so the set of contained planes is finite. This argument allows curve-centered inverse divisors and a nonnormal target.

The two families of maximal planes in $Q^4=\operatorname{Gr}(2,4)$ are each parametrized by $\mathbf P^3$. For the family of two-planes containing a fixed vector $v$, substitute $v\wedge w$ into a homogeneous degree-$A$ equation of $T$ on $Q^4$. Its coefficients as a polynomial in $w$ are homogeneous degree-$A$ equations in $v$. Their common zero locus parametrizes exactly the planes of this family contained in $T$.

That zero locus is finite. Three general linear combinations of its defining degree-$A$ equations have zero-dimensional common zero locus, so Bézout bounds its number of reduced points by $A^3$. The dual construction gives the same bound for the other plane family. Therefore

$$
\boxed{\#\{\Pi\simeq\mathbf P^2:\Pi\subset T\}
\le2A^3\le27\,648.}
\tag{9}
$$

Both finiteness and the bound (9) hold without nonuniruledness. They do not require a finite coordinate base or assume that every plane has a point-centered inverse divisor. Nonuniruledness will be used only to obtain the pluricanonical section in (12).

## Bounded exceptional-image support

If $F_i$ is a prime component of $D_0$ with surface image $S_i$, then $F_i\to S_i$ is generically finite. Thus

$$
q_iL_0^2F_i
=q_i[\mathbf C(F_i):\mathbf C(S_i)]\deg S_i
\ge\deg S_i.
\tag{10}
$$

In particular, the sum of the degrees of the distinct nonplane surface images is at most $\mu_{\mathrm{np}}$. Adding every plane in (9), the reduced union $B$ in the theorem satisfies

$$
\boxed{\deg B\le2A^3+\mu_{\mathrm{np}}
\le27\,648+91\,169=118\,817.}
\tag{11}
$$

Further resolutions introduce no additional surface image of a source-exceptional divisor. More precisely, let $r:Y\to Y_0$ be a common smooth resolution, and put $\pi=\pi_0r$ and $f=f_0r$. Suppose a $\pi$-exceptional prime $E\subset Y$ has two-dimensional image under $f$. Then $r(E)$ also has dimension two, since a curve or a point cannot map to a surface. It is therefore a prime divisor $F\subset Y_0$, and the birational morphism to the normal $Y_0$ is an isomorphism at its generic point. Thus $E$ is the strict transform of $F$.

The image of $F$ in $X$ has dimension at most one. The normalized coordinate blow-up is isomorphic to $X$ away from the coordinate base, so the center of $F$ lies in that base. At its generic discrete valuation ring every coordinate generator has positive valuation. Hence $q_F=v_F(I)>0$, and $F$ is a component of $D_0$, namely a Rees prime. Its surface image and covering degree agree with those of $E$.

Conversely, every $r$-exceptional prime has image of dimension at most one in $Y_0$, and hence in $T$. This proves that the support bound (11) captures every surface image needed after resolving the source or lifting the map to a smooth target resolution.

## Pluricanonical pullback and branch containment

Choose a smooth projective resolution $\widetilde T\to T$ which is an isomorphism over $T_{\mathrm{sm}}$. Nonuniruledness makes $K_{\widetilde T}$ pseudoeffective by [Boucksom–Demailly–Păun–Peternell, Corollary 0.3](https://arxiv.org/pdf/math/0405285#page=2). Apply the accepted September 24 [minimal-model theorem, Theorem 1.1 and its ordinary-pair corollary](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex), followed by [log abundance, Theorem 1.1](../input/openai/log-abundance/sections/introduction.tex), to the smooth projective pair $(\widetilde T,0)$. These inputs give a good minimal model and hence nonvanishing of a pluricanonical section. Thus, for some $m>0$,

$$
\eta\in H^0(\widetilde T,mK_{\widetilde T}).
\tag{12}
$$

These are the same accepted inputs used in the [nonuniruled middle-Hodge argument](nonuniruled-projection-middle-hodge-bound.md#the-canonical-index-divides-the-map-degree). The integer $m$ need not be uniformly bounded for the branch-support argument, and no new audit of those inputs is undertaken here.

Take a common smooth resolution $Y$ of the normalized coordinate blow-up and the rational map to $\widetilde T$. Denote its morphisms by

$$
\pi:Y\to X,
\qquad g:Y\to\widetilde T.
$$

Pullback by the generically finite $g$ gives a nonzero section of $mK_Y$. Birational invariance of pluricanonical sections identifies it with a nonzero section of $mK_X$. Since $K_X\simeq\mathcal O_X$, that section is nowhere zero on $X$. Consequently

$$
\boxed{\operatorname{div}(g^*\eta)=mK_{Y/X}.}
\tag{13}
$$

Here $g^*\eta$ means pullback as a pluricanonical differential, including the Jacobian factor. The right side is effective and supported on $\pi$-exceptional divisors.

Let $C$ be a prime divisor of $T_{\mathrm{sm}}$ and let $E$ be a prime of $Y$ dominating it, with ramification index $\rho_E$. At their generic discrete valuation rings, the standard differential calculation gives

$$
\operatorname{ord}_E(g^*\eta)
=\rho_E\operatorname{ord}_C(\eta)+m(\rho_E-1).
\tag{14}
$$

The first term is nonnegative because $\eta$ is regular over $T_{\mathrm{sm}}$. If $\rho_E>1$, equations (13)–(14) imply that $E$ is $\pi$-exceptional. Its image is the surface $C$, so the Rees-image argument in the preceding section places $C$ inside $B$.

Apply this to a ramified prime of the finite normalization cover $p:Z\to T$ over $T_{\mathrm{sm}}$. The map $Y\to T$ factors through $Z$, and $Y\to Z$ is birational. It is an isomorphism at the generic point of that prime, so its ramification index equals the index used in (14). We have proved

$$
\boxed{\text{every divisorial branch component of }p
\text{ over }T_{\mathrm{sm}}\text{ is contained in }B.}
\tag{15}
$$

In particular, deleting only the zero divisor of $\eta$ would not suffice: the Jacobian term in (14) can produce ramification over a target divisor where $\eta$ is nonzero. The coordinate-exceptional image bound is what controls those additional branch components.

## Étale open cover

The open threefold $U=T_{\mathrm{sm}}\setminus B$ is smooth. The finite dominant map $p^{-1}(U)\to U$ has normal source, is generically separable, and is unramified at every codimension-one point by (15). Zariski–Nagata purity therefore makes it étale everywhere on $U$; see [Stacks Project, Purity of branch locus, Tag 0BMB](https://stacks.math.columbia.edu/tag/0BMB). Its degree is the function-field degree $e\le12$.

This proves (5)–(6). Exceptional divisors with line or point image create no additional issue at this step. Their images have codimension at least two in the smooth open target, and purity removes the possibility of an additional branch locus supported only there.

## Uniform Hodge bound

**Corollary.** There is an absolute finite constant $C$ such that every $X$ satisfying the hypotheses of this note has

$$
\boxed{h^{1,1}(X)+h^{2,1}(X)\le C.}
\tag{16}
$$

To prove this, let $\mathscr P$ be the bounded family of pairs

$$
(T,A_T),
\qquad A_T=B\cup\operatorname{Sing}T,
\qquad T\subset\mathbf P^5,
\qquad\deg T\le48,
\qquad\deg B\le118\,817.
\tag{17}
$$

The singular locus is included even when it is divisorial. These pairs form the specific bounded family covered by the [bounded tame-cover compactification theorem](bounded-tame-cover-compactification.md#result). By (6), the extension $\mathbf C(X)/\mathbf C(T)$ has degree at most twelve and is finite étale over $T\setminus A_T$. That theorem therefore supplies a smooth projective variety $W$, birational to $X$, for which

$$
\sum_i b_i(W,\mathbf Q)\le C(\mathscr P,12).
\tag{18}
$$

The compactification theorem uses a bounded log resolution of the pair, the finite list of transverse tame covering cones, a chosen projective toroidal resolution, and bounds on proper direct-image local systems over a finite cell stratification. It does not require bounded defining equations for the covers or a claim that all covers spread from a fixed finite list of generic covers.

Apply the [low-degree Hodge injection](birational-calabi-yau-low-degree-hodge-injection.md) to the smooth projective $K$-trivial $X$ and its smooth birational model $W$. It gives

$$
h^{1,1}(X)\le h^{1,1}(W),
\qquad h^{2,1}(X)\le h^{2,1}(W).
$$

Their sum is at most $b_2(W)+b_3(W)/2$, which is bounded by (18). This proves (16), with an existential constant depending only on the fixed numerical bounds in (17) and the covering degree twelve.

The nonuniruled, generically lci rank-six branch for a free birational minimum selector in the high-Chern range is therefore closed at the level of the Hodge-sum bound. No period-generic selection, Picard-rank-one assumption, or upper bound on the original selector volume $H^3$ is needed. The minimum-selector hypothesis itself remains essential to the available input, and this conclusion does not treat an uniruled coordinate target, a generically non-lci curve base, or the existence of a relation satisfying these selection hypotheses for every Calabi–Yau threefold.
