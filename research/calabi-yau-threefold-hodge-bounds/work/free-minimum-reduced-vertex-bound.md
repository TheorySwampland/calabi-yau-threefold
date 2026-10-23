# Free minimum selector and finite quadric vertex

Date: 2026-10-23. Status: new deductions, pending separate mathematical review. A free birational minimum movable-volume selector with a finite reduced rank-six coordinate base has volume at most $663600$, at arbitrary Picard rank. A finite rank-five coordinate base with nonzero Jacobian has volume at most $92$, allowing arbitrary thickness. The proof replaces the former primitive Picard-one hypotheses by a strict section exclusion supplied by volume minimality. A local isotropic-incidence lemma then shows that an unbounded free-selector sequence must retain a rank-at-most-two differential defect on a dominating family of rank-six vertices. Neither reduced vertices nor the required maximal differential rank are automatic.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model. Let $H$ be a nef integral divisor attaining the minimum positive integral movable volume of this birational class. Suppose $|H|$ is free and its complete morphism is birational. Put

$$
d=H^3,
\qquad c=c_2(X)H\ge2d,
\qquad r=h^0(X,H)=\frac{2d+c}{12},
\qquad j=3r-d\ge0.
\tag{1}
$$

Suppose a rank-six quadratic relation has six-dimensional support $W\subset H^0(X,H)$ and its coordinate base scheme $Z$ is finite and reduced, possibly empty. Then

$$
\boxed{d\le663600.}
\tag{2}
$$

More precisely, if $N=\operatorname{length}(Z)$, projection from the vertex has three-dimensional image

$$
T\in|\mathcal O_{Q^4}(a)|,
\qquad a\ge2,
\qquad e=[\mathbf C(X):\mathbf C(T)],
$$

and

$$
\boxed{d-N=2ae\le48,
\qquad N\le2ea^4,
\qquad d\le2ae+2ea^4\le663600.}
\tag{3}
$$

The empty-base case has $d\le48$. The theorem assumes neither Picard rank one nor very ampleness nor normality of $T$. Bounded positive integral movable volume gives a Hodge-sum bound by the unit's accepted bounded-volume reduction.

## Divisor section exclusion

The [strict movable-volume decrement](negative-chern-prime-short-path.md#a-strict-decrement-of-movable-volume) and the [minimum-selector construction](section-preserving-volume-replacement.md#a-minimum-volume-selector) imply

$$
\boxed{E>0\text{ effective}\quad\Longrightarrow\quad h^0(X,H-E)\le1.}
\tag{4}
$$

Indeed, if $h^0(H-E)\ge2$, remove the full fixed divisor from $|H-E|$. Its nonzero integral movable part $D$ is big, since every nonzero integral movable class has a nef big smooth realization in the nonfibred class. Moreover $H-D$ is a nonzero effective divisor. Strict decrement gives

$$
0<\operatorname{vol}(D)<H^3,
$$

contradicting the minimum.

We also use the already established [absence of rank-at-most-four relations](rank-six-complete-base-selection-obstruction.md#a-minimum-movable-selector-has-no-rank-at-most-four). Its proof is rank-independent: such a relation writes $H=A+D_1+D_2$ or $H=A+2D$ with $A\ge0$ and nonzero integral movable classes. The cube-root volume inequality contradicts minimality.

In particular, (4) supplies the exact part of primitive Picard-one geometry that excludes genuine source divisors over a projected plane. It does not assert that every effective divisor is a multiple of $H$.

## Clean resolution and four spinor sections

Blow up the distinct points of $Z$:

$$
\pi:Y=\operatorname{Bl}_Z X\longrightarrow X,
\qquad D=\sum_{p\in Z}D_p,
\qquad M=\pi^*H-D.
\tag{5}
$$

The six divided coordinates generate $M$ and define $f:Y\to Q^4\cong\operatorname{Gr}(2,4)$. Each $D_p\cong\mathbf P^2$ maps linearly and isomorphically to a maximal plane in $Q^4$. To see this, the six linear terms generate the three-dimensional cotangent space at $p$, and the quadratic relation makes their image a maximal isotropic three-space. Thus the induced exceptional map is the linear plane map, and one point blowup resolves the coordinate ideal.

The image is nondegenerate in $\mathbf P^5$. If $Z\ne\varnothing$ and the image had dimension two, it would equal an exceptional image plane, contradicting nondegeneracy. If $Z=\varnothing$, then $M^3=d>0$, which also forces three-dimensional image. Consequently

$$
T\sim a\mathcal O_{Q^4}(1),
\qquad a\ge2,
\qquad M^3=d-N=2ae>0.
\tag{6}
$$

Pull back the two spinors to globally generated rank-two bundles $A,B$ on $Y$. They have determinant $M$, exact sequences

$$
0\to A^*\to\mathcal O_Y^4\to B\to0,
\qquad
0\to B^*\to\mathcal O_Y^4\to A\to0,
\tag{7}
$$

and

$$
M c_2(A)=M c_2(B)=M^3/2>0,
\qquad s_3(A)=s_3(B)=0.
\tag{8}
$$

Their duals have no section: a fixed nonzero vector in every universal kernel would put the image in a maximal plane. The [rank-independent zero-Segre argument](rank-six-complete-base-selection-obstruction.md#an-extra-zero-segre-section-produces-lower-rank) says that a fifth section of either bundle produces a rank-three or rank-four quadratic relation in $H^0(Y,M)$. Multiplication by the defining section of $D$ embeds this section space in $H^0(X,H)$ and preserves the rank of the relation. The preceding minimum-selector exclusion therefore gives

$$
\boxed{h^0(Y,A)=h^0(Y,B)=4.}
\tag{9}
$$

This application does not need the coordinate base to equal the complete base. Here the complete base is empty, whereas $D$ records the extra coordinate points.

## Birational restriction in the spinor estimate

Let $E=(\pi_*A)^{**}$ and $F=(\pi_*B)^{**}$. The clean local spinor calculation is unchanged: each point contributes a defect of length one in precisely one chirality. With global labels write their totals as $\alpha,\beta$, so that

$$
\alpha+\beta=N.
$$

The [clean spinor calculation](clean-vertex-spinor-defect.md) gives

$$
0\to F^*\to\mathcal O_X^4\to E\to Q_\alpha\to0,
\qquad
0\to E^*\to\mathcal O_X^4\to F\to Q_\beta\to0,
\tag{10}
$$

where $Q_\alpha,Q_\beta$ have the indicated lengths, and

$$
\chi(E)=\chi(F)=\frac{c-d}{12}+\frac N4.
\tag{11}
$$

Put $u=h^0(E)-4$, $v=h^0(F)-4$, and $k=(d-N)/4>0$. Equation (9), cohomology of (10), and Serre duality give the same exact identity as the [finite spinor section calculation](nonzero-jacobian-vertex-spinor-bound.md#integral-serre-curve): for an integer $b\ge0$,

$$
k\in\mathbf Z,
\qquad
\boxed{k+3b+(\alpha-3u)+(\beta-3v)=12-j.}
\tag{12}
$$

For clarity, the cohomological input is $h^1(E)=h^1(F)=b$, $h^2(E)=v$, $h^2(F)=u$, and $h^3(E)=h^3(F)=0$. It follows from the four canonical sections and the finite defect sequences, without any Picard-rank assumption. All line-bundle vanishings used here hold for nef big $H$ on the Calabi–Yau source.

The remaining inequalities are

$$
\alpha\ge3u,
\qquad \beta\ge3v.
\tag{13}
$$

The original proof used very ampleness only in a curve-genus step. The following observation replaces it by the current free birational hypothesis.

A general canonical section of $F$ gives an integral local-complete-intersection curve $C$ and an effective Cartier divisor $\Delta$ on it, with

$$
0\to\mathcal O_X\to F\to\mathcal I_C(H)\to0,
\qquad
\omega_C\cong\mathcal O_C(H)(\Delta),
\qquad \deg\Delta=\alpha.
\tag{14}
$$

The resolved zero curve is smooth and connected: (9) and (7) give $H^1(B^*)=0$, while nef-big vanishing gives $H^2(-M)=0$; the Koszul sequence then gives connectedness. A general ruling plane meets the finitely many exceptional image planes properly, so this curve has a dense open part away from $D$. Its pushforward is integral; the clean local syzygy module gives the asserted complete intersection at each vertex. The same argument shows that a general such $C$ meets the open subset where the complete morphism of $H$ is an isomorphism.

The extension calculation and Riemann–Roch on $C$ give

$$
\deg H|_C=2k+\alpha,
\quad p_a(C)=k+\alpha+1,
\quad h^0(H|_C)=k+u+1,
\quad h^0(\Delta)=u+1.
\tag{15}
$$

Since $H$ is free, $H|_C$ is free. Its complete morphism is birational: the subsystem restricted from $H^0(X,H)$ already is birational on $C$. A nonconstant morphism from an integral projective curve is finite. If $C'$ is the image of the complete system, then

$$
p_a(C)\le p_a(C'),
\qquad \deg C'=\deg H|_C,
$$

by the finite birational inclusion $\mathcal O_{C'}\subset\nu_*\mathcal O_C$. Thus the arithmetic Castelnuovo bound for $C'$ is also an upper bound for $p_a(C)$.

Here is the numerical step. If $u>0$, the no-zero-products inequality applied to $H|_C$ and $\Delta$ gives $\alpha\ge2u$. If $\alpha\le3u-1$, set $s=k+u\ge2$ and $\epsilon=\alpha-2u$, so that $0\le\epsilon\le u-1\le s-2$. The image has degree $2s+\epsilon$ in $\mathbf P^s$, and Castelnuovo gives

$$
p_a(C)\le s+2\epsilon+1.
$$

But (15) gives $p_a(C)=s+u+\epsilon+1$, forcing $u\le\epsilon$, a contradiction. This proves $\alpha\ge3u$; exchanging the spinors proves the other inequality. No embedding of $C$ or $X$ was required.

Equations (12)–(13) imply $k\le12$, hence

$$
\boxed{0<M^3=d-N\le48,\qquad ae\le24.}
\tag{16}
$$

## Counting the point exceptional divisors

No nonexceptional prime divisor of $Y$ can map into a maximal plane $\Pi\subset Q^4$. Its image on $X$ would be a nonzero prime divisor $E_0$ on which the three independent linear equations of $\Pi$ vanish. This would give three independent sections of $H-E_0$, contrary to (4).

Normalize $T$. Every prime divisor of $\overline T$ over a plane has a prime divisor of $Y$ above it, because the proper generically finite morphism is finite over its generic point. By the preceding exclusion, all those source primes are among the $N$ exceptional planes $D_p$. Consequently $T$ contains only finitely many maximal planes.

Each chirality of maximal planes in $Q^4$ is parametrized by $\mathbf P^3$. Substituting the universal plane into a degree-$a$ equation of $T$ gives homogeneous degree-$a$ equations on this parameter space: for one chirality, substitute Plücker coordinates $p\wedge v$ and take coefficients in $v$; use the dual construction for the other. Because their common zero set is finite, three general linear combinations meet properly and Bézout gives at most $a^3$ distinct planes in each chirality. Thus

$$
\#\{\Pi\subset T\}\le2a^3.
\tag{17}
$$

There are at most $a$ normalization branches over the generic point of any such plane. This bound has a direct local proof. Move the plane to $p_{23}=p_{24}=p_{34}=0$ in Plücker coordinates, and use the chart $p_{12}=1$. At its generic point put $x=p_{13}$, $y=p_{14}$, $u=p_{23}$, $v=p_{24}$. The quadric equation gives

$$
p_{34}=xv-yu.
$$

Over the field $K=\mathbf C(x,y)$, a degree-$a$ homogeneous equation of $T$ becomes a nonzero polynomial $G(u,v)$ of degree at most $a$, with $G(0,0)=0$. Hence its order at $(0,0)$ is at most $a$. After passing to an algebraic closure of $K$ and completing, its reduced plane-curve branches are irreducible factors, each of positive order; additivity of order bounds their number by $\operatorname{ord}G\le a$. The original normalization has no more branches than this geometric count. Therefore

$$
\#\{P\subset\overline T:P\text{ lies over a maximal plane}\}\le2a^4.
\tag{18}
$$

For any such normalized prime $P$, each $D_p$ above it maps with degree one to $P$, since its composite map to the original plane is an isomorphism. The valuation degree formula gives

$$
\sum_{D_p\mapsto P}\operatorname{ram}_{D_p/P}=e,
$$

so at most $e$ point exceptional divisors lie above $P$. Every $D_p$ is counted once. Combining this with (18) proves $N\le2ea^4$. Finally $ae\le24$ and $a\le24$ give

$$
d=2ae+N\le48+48a^3\le48+48\cdot24^3=663600.
$$

This count uses reduced vertices essentially. Thick local complete intersections can have exceptional maps of larger degree and unbounded base valuation coefficients; counting their exceptional primes alone would not bound their Samuel charge.

## Rank-five finite vertex

The companion [rank-five positive-Jacobian theorem](rank-five-positive-jacobian-vertex-bound.md) has the following arbitrary-rank consequence under the same free birational minimum-selector hypotheses (1). Suppose a rank-five relation has finite coordinate base and at every support point some coordinate differential is nonzero. Then

$$
\boxed{d\le92.}
\tag{19}
$$

Here the local ideal is $(x,(a,b)^2)$, where $(a,b)$ is any parameter ideal in the transverse regular two-dimensional ring. If $T_0$ is the sum of its parameter colengths, the local Samuel contribution is $4T_0$ and the scheme length is $3T_0$. Projection dominates $Q^3$ with degree $e\ge2$, and

$$
d=4T_0+2e,
\qquad T_0+e\le24,
\qquad T_0\le22.
\tag{20}
$$

Only two global steps of that companion proof need the original primitive very ample hypotheses. Its four-section spinor assertion used exclusion of rank-three and rank-four relations; the minimum-selector exclusion supplies exactly this assertion at arbitrary rank. Its curve-genus step used very ampleness of $H|_C$; the birational-restriction argument above supplies the same Castelnuovo inequality, including for its integral possibly singular Serre curve. Such a general curve meets the complete-map isomorphism locus, because the general spinor-zero lines cover $Q^3$ and their inverse images are integral. All remaining local module, cohomology, degree and Kodaira-dimension steps apply unchanged to nef big $H$. Thus the full identities of the companion proof give (19)–(20), with no rank-one hypothesis.

## Maximal isotropic incidence

There is a useful local fact about a family of quadratic relations. Let $S$ be smooth and let $F:S\to\mathbf A^{2k}$ satisfy a nondegenerate quadratic equation $q(F)=0$. Suppose $F(s)=0$ and $\operatorname{rank}dF_s=k$, the maximal possible isotropic rank. After a constant orthogonal change write

$$
F=(u_1,\ldots,u_k,v_1,\ldots,v_k),
\qquad q(F)=\sum_i u_iv_i=0,
$$

with the $du_i$ independent at $s$. The $u_i$ form part of a regular parameter system. Exactness of their Koszul complex makes $(v_i)$ a skew-symmetric linear combination of $(u_i)$. Hence

$$
\boxed{(F)=(u_1,\ldots,u_k),}
\tag{21}
$$

and the zero scheme is smooth of codimension $k$. The argument is local and works equally after trivializing a varying nondegenerate quadratic form étale locally.

For odd rank $2k+1$, write $q(F)=\sum u_iv_i+w^2$. Modulo $(u_i)$ the regular quotient ring has $w^2=0$, so $w\in(u_i)$. Absorbing this term into the $v_i$ reduces to (21). Thus the same conclusion holds at maximal isotropic rank $k$ in odd rank.

Apply this to a smooth irreducible algebraic family $U$ of rank-six relations in $H^0(X,H)$ and its coordinate-base incidence

$$
\mathcal B=\{(t,x)\in U\times X:W_t(x)=0\}.
\tag{22}
$$

The support spaces form a rank-six bundle on $U$. In local frames, their evaluation vector satisfies a nondegenerate quadratic identity on the smooth space $U\times X$. The differential has isotropic image and rank at most three at every point of $\mathcal B$.

Suppose this total differential has rank three at the generic point of every irreducible component of $\mathcal B$ dominating $U$. Then these components are generically smooth of codimension three in $U\times X$, hence have dimension $\dim U$. Their projections are generically finite. Properness of $\mathcal B\to U$, removal of the images of nondominating components and proper bad subsets, and characteristic-zero generic smoothness show that over a nonempty open subset of $U$ the vertex schemes are finite and reduced, possibly empty. The preceding theorem therefore gives $d\le663600$.

Equivalently, in the free minimum-selector scope,

$$
\boxed{d>663600\quad\Longrightarrow\quad
\text{every nonempty rank-six family has a dominating vertex component}
\text{ with generic total differential rank at most two}.}
\tag{23}
$$

This is a defect in the combined relation and source directions, stronger than a defect of the six coordinate derivatives on $X$ alone. It concerns actual vertex incidence, rather than only excess tangent dimension of the determinantal relation scheme.

The same local lemma explains a rank-five distinction: maximal total rank two gives a smooth incidence of codimension two, so a dominating component has a one-dimensional generic vertex. Maximality in rank five does not produce finite points. In rank eight, maximal rank four cannot occur generically on a dominating vertex component over a threefold, recovering the earlier rank-eight avoidance criterion.

## Remaining issue

The result supplies general arbitrary-rank bounds in two extra-base branches and identifies a precise lower-rank incidence obstruction beyond them. It does not force finite reduced rank-six vertices, eliminate the dominating rank-at-most-two incidence component in (23), or produce a rank-six family if every low-rank component consists generically of rank-five relations. A rank-five survivor may have zero-Jacobian points or positive-dimensional base. Nonfree complete selectors and the Chern-poor branch are separate. The universal Hodge-bound proposition remains unresolved.

## Current relation-family reduction

The [degree-divisibility argument](rank-six-relation-degree-divisibility.md) now guarantees a genuine rank-six family in the high-volume high-Chern selector range, so the former rank-five-only escape is closed. The [general lci descent](minimum-selector-lci-cycle-descent.md) excludes a general entire pure lci curve base above volume forty-eight, including disconnected, nonreduced and selector-null curves. With a merely generically lci curve base, the [generic defect budget](minimum-selector-generic-curve-defect-budget.md) instead bounds the curve degree by eleven and locates remaining volume growth in point-supported reflexive singularity charge and actual zero-dimensional torsion in the canonical cokernels. Generic non-lci curve structure and the unbounded point charge remain.
