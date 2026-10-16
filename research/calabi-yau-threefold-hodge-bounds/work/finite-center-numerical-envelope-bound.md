# Finite-center numerical envelope bound

Batch-forty-one application: the [unrestricted finite-vertex theorem](linked-curve-nonplane-valuation-bound.md) now supplies total nonplane charge at most 91,125 for every finite vertex in the accepted rank-six setting, so this envelope gives H³≤C(48,91,125) without a local generator hypothesis. The separate [smooth connected curve theorem](smooth-curve-vertex-degree-bound.md) gives H³≤123 by stability and mixed Hodge index, rather than by this finite-center envelope.

Batch-forty application: [a three-generator spinor hull](three-generator-spinor-valuation-bound.md) suffices for total nonplane charge 91,125, without an initial-base hypothesis. Mixtures with finite reduced initial bases retain C(48,91,125). The new [smooth curve-base identities](smooth-vertex-curve-spinor-defect.md) are outside this finite-center envelope and do not yet bound the original degree.

Batch-thirty-nine application: the [split-product theorem](split-product-vertex-valuation-bound.md) gives total nonplane charge 91,125 even with two nonfree hulls. The [reduced initial-base theorem](reduced-initial-base-spinor-charge-bound.md) gives 1728 and permits mixtures with free-hull and split-product vertices under the same C(48,91,125) envelope. Ordinary order alone, now bounded by twenty-one, does not control deep nonplane charge.

Batch-thirty-eight application: [the free-hull valuation bound](free-spinor-nonplane-valuation-bound.md) gives nonplane charge at most 91,125; [ordinary basepoint-free initial systems](ordinary-initial-spinor-charge-bound.md) give at most 1728 even when both hulls are nonfree. Their mixture is bounded by C(48,91,125). Two nonfree hulls with residual ordinary exceptional base points remain outside these local theorems.

Batch-thirty-seven advance: the [primitive finite-base projection theorem](finite-base-primitive-projection-dimension.md) supplies three-dimensional image for every finite vertex in this setting. The [arbitrary finite-vertex linkage theorem](arbitrary-finite-vertex-spinor-linkage-bound.md) therefore gives moving volume at most forty-eight and non-CI intersection budget twenty-two in the stated Chern range. The [initial-row determinantal calculation](determinantal-zero-jacobian-vertex-bound.md) supplies nonplane charge at most 133 for its mixed CI/determinantal subclass, giving C(48,133). The remaining finite-center input is a general nonplane-charge bound.

This note removes the remaining smooth-section and rational-singularity hypotheses from the plane-envelope mechanism. It proves a global degree bound for an arbitrary finite rank-six center once the moving volume and the nonplane exceptional charge are bounded. In combination with the new complete-intersection spinor calculation, it covers finite local complete intersections with zero Jacobian as well as positive Jacobian. It does not prove the original absolute Hodge-number bound. The new deduction awaits separate independent review.

## Statement

Let $X$ be a smooth integral projective threefold over $\mathbf C$, with $\operatorname{Pic}(X)=\mathbf ZH$ and $H$ primitive and very ample. Let $W\subset H^0(X,H)$ have dimension six, with finite base scheme defined by $\mathcal I$. Suppose the associated rational map has three-dimensional image

$$
T\subset Q^4\subset\mathbf P(W^*)=\mathbf P^5,
$$

where $Q^4$ is a smooth quadric. Thus this is the projection associated with a rank-six quadric relation. Let

$$
\pi:Y\longrightarrow X,
\qquad \mathcal I\mathcal O_Y=\mathcal O_Y(-D),
\qquad L=\pi^*H-D
\tag{1}
$$

be the normalized blowup. The base-free divisor $L$ defines $f:Y\to T$. Write $e=\deg f$, $T\in|\mathcal O_{Q^4}(a)|$, and

$$
d=H^3,
\qquad V=L^3=2ae,
\qquad D=\sum_iq_iF_i.
$$

All $q_i$ are positive integers. Partition the exceptional prime divisors according to whether their reduced image under $f$ is a plane, and define

$$
\mu_{\mathrm{np}}
=\sum_{f(F_i)\text{ not a plane}}q_iL^2F_i.
\tag{2}
$$

**Theorem.** For fixed finite constants $V_0,B_0$, the hypotheses

$$
0<V\le V_0,
\qquad \mu_{\mathrm{np}}\le B_0
\tag{3}
$$

imply $d\le C(V_0,B_0)$ for an absolute finite constant depending only on these two constants. No local complete-intersection condition, positive Jacobian, rational singularity of $Y$, or normality of $T$ is needed for this implication.

The three-dimensional-image statement now follows from the [primitive finite-base projection theorem](finite-base-primitive-projection-dimension.md). This numerical-envelope argument does not itself supply the bounds (3) for arbitrary finite ideals.

## Geometry of the plane image

Because the six sections are independent, $T$ is not contained in a hyperplane. Therefore $a\ge2$ and

$$
a\le\lfloor V_0/2\rfloor,
\qquad e\le\lfloor V_0/4\rfloor.
\tag{4}
$$

Since every exceptional divisor lies above a point of $X$, all mixed intersections involving both $\pi^*H$ and a positive power of $D$ vanish. Hence

$$
d=V+DL^2
=V+\mu_{\mathrm{pl}}+\mu_{\mathrm{np}}.
\tag{5}
$$

Here $DL^2=D^3$ is the total Samuel multiplicity. It need not equal the length of the finite base scheme.

Every $F_i$ maps finitely onto a surface. Indeed, each fiber of the ordinary blowup is a closed subscheme of $\mathbf P(W^*)$, and normalization is finite. The morphism on that fiber is the same coordinate morphism as $f$. In particular no $F_i$ maps to a curve.

No nonexceptional prime divisor of $Y$ maps into a plane $\Pi\subset Q^4$. Otherwise its image $E\subset X$ would be a prime divisor on which the three independent linear equations of $\Pi\subset\mathbf P^5$ vanish. Write $E\sim mH$, $m\ge1$. Those equations would give three independent sections of $H-E$, whereas $h^0(X,H-E)\le1$.

Every plane in $T$ is therefore the image of some $F_i$. To see this even when $T$ is nonnormal, normalize $T$ and choose a prime divisor above the plane. A proper generically finite morphism is finite over its generic point: a positive-dimensional fiber there would give a three-dimensional proper closed subset of the integral source. A prime divisor above it then exists and must be exceptional by the preceding paragraph.

It follows that $T$ contains only finitely many planes. Their number is at most $2a^3$. Indeed, each of the two families of maximal planes in $Q^4=\operatorname{Gr}(2,4)$ is parametrized by $\mathbf P^3$. For one family, substitute $p\wedge v$ into the degree-$a$ equation of $T$ and take coefficients in $v$. These are equations of degree $a$ in $p$ defining the finite parameter scheme set-theoretically. Three general linear combinations and Bézout give at most $a^3$ points. The dual description treats the other family.

Put

$$
\nu:\overline T\longrightarrow T,
\qquad \overline f:Y\longrightarrow\overline T,
$$

and let $P_1,\ldots,P_r$ be all prime divisors of $\overline T$ above its image planes. Their maps to those planes can have degree greater than one. Every prime divisor of $Y$ above $P_s$ is exceptional for $\pi$.

The morphism $\overline f$ is finite near $P_s$ except over finitely many points of $P_s$. A curve in its nonfinite locus would have positive-dimensional fibers sweeping out a divisor of $Y$. An exceptional divisor cannot do this because it maps finitely to a surface. A nonexceptional divisor cannot do it because its image would lie in a plane. Properness makes the nonfinite locus closed, giving the stated finiteness.

## Normal surface slice

Choose a general hyperplane $A_0\subset\mathbf P^5$, avoiding those finite exceptional sets, and put

$$
R=T\cap A_0,
\qquad \overline S=\nu^{-1}(R),
\qquad S_Y=f^{-1}(A_0),
\qquad S_X\in\mathbf P(W).
$$

All four surfaces are integral. For $S_X$, any decomposition of an effective member of the primitive class $H$ would contradict $\operatorname{Pic}(X)=\mathbf ZH$. Bertini makes $S_X$ smooth away from the finite base set. It is a Cartier surface in the smooth threefold, so it is Cohen–Macaulay and regular in codimension one, hence normal. It can be singular at a zero-Jacobian base point; no smoothness there is required.

The other normality assertions are general-hyperplane Bertini statements on normal threefolds. More explicitly, a normal threefold is Cohen–Macaulay outside finitely many points, and a general member of the relevant base-free system avoids those points. Its possible singularities lie in a finite intersection with the original singular locus. The associated morphisms have image dimension three, and $S_Y$ is also birational to the integral $S_X$. Thus $S_Y$ and $\overline S$ are normal. The finite birational map $\overline S\to R$ is its normalization.

We obtain morphisms

$$
\pi_S:S_Y\longrightarrow S_X,
\qquad g:S_Y\longrightarrow\overline S,
\tag{6}
$$

with $\pi_S$ birational and $g$ generically finite of degree $e$. The map $g$ is finite over a neighborhood of every integral curve

$$
C_s=P_s\cap\overline S,
\qquad \delta_s=\deg(C_s\to\Pi_s\cap A_0)>0.
\tag{7}
$$

The same general hyperplane preserves the generic ramification and covering degrees along all finitely many relevant primes. In particular, if $F_i$ dominates $P_s$, then $\Gamma_i=F_i\cap S_Y$ is integral and dominates $C_s$. Let $\gamma_i$ be that degree and $\rho_i$ the generic ramification index. Then

$$
\sum_{i\mapsto s}\rho_i\gamma_i=e,
\qquad L^2F_i=\gamma_i\delta_s.
\tag{8}
$$

Let $B_1,\ldots,B_t$ be the general hyperplane curves in those normalized prime divisors above nonplane exceptional image surfaces which have an exceptional branch. The $B_j$ are distinct from the $C_s$.

## Numerical pullback

We use Mumford's intersection product of Weil divisors on a normal surface. If $h:V\to\overline S$ is a resolution with exceptional intersection matrix $M$, the numerical pullback of a prime curve $C$ is

$$
h^*_{\mathrm{num}}C
=\widetilde C+\sum_kx_kE_k,
\qquad Mx=-\bigl(\widetilde C E_k\bigr)_k.
\tag{9}
$$

The negative definiteness of $M$ and its nonnegative off-diagonal entries imply $-M^{-1}\ge0$ entrywise. Thus numerical pullback preserves effectivity. Formula (9) also shows that distinct effective curves have nonnegative intersection on the normal surface.

Numerical pullback is functorial for dominant morphisms of normal surfaces, agrees with usual pullback for Cartier divisors, and satisfies the projection formula. For a proper generically finite map $g$, one has $g_*g^*_{\mathrm{num}}C=eC$. Over a finite open set, its coefficients agree with pullback of divisorial valuations. These statements, including effectivity and the support property, are given in [Nakayama, *Singularity of Normal Complex Analytic Surfaces Admitting Non-Isomorphic Finite Surjective Endomorphisms*, Lemma–Definition 1.23 and Remark 1.24](https://www.kurims.kyoto-u.ac.jp/preprint/file/RIMS1920.pdf#page=17).

There is also a direct explanation of the compatibility needed below. Resolve $S_Y$, lift to a resolution $V$ of $\overline S$, and write $r:Z\to S_Y$, $q:Z\to V$. The ordinary pullback $q^*h^*_{\mathrm{num}}C$ has intersection zero with every $r$-exceptional curve: its image in $V$ is either a point or $h$-exceptional. Its pushforward therefore has this divisor as its numerical pullback by the uniqueness in (9). This proves the required functoriality without making $C$ Q-Cartier.

Define

$$
A_{su}=C_sC_u,
\qquad B_{sj}=C_sB_j
\tag{10}
$$

using this numerical product. Then $A$ has nonnegative off-diagonal entries and $B\ge0$ entrywise.

Moreover $A$ is negative definite. To see this, resolve $S_Y$ by $r:Z\to S_Y$ and let $p:Z\to S_X$ be the composite. Every component of the numerical pullback of $C_s$ to $Z$ is exceptional for $p$. The divisors dominating $C_s$ come from the $F_i$, hence lie over the finite base set. Extra resolution curves map to points on $S_Y$ and then on $S_X$. Finiteness of $g$ near $C_s$ excludes any other curve in the preimage.

The exceptional curve lattice of the birational map from $Z$ to the normal surface $S_X$ is negative definite. The pullbacks of the $C_s$ are linearly independent, since pushforward multiplies their independent Weil cycles by $e$. Their Gram matrix is $eA$ by the projection formula. Thus

$$
A<0,
\qquad (-A)^{-1}\ge0\quad\text{entrywise}.
\tag{11}
$$

The final assertion is elementary linear algebra: after scaling $-A$ by a sufficiently large positive scalar, its inverse is a convergent Neumann series in an entrywise nonnegative matrix.

## Envelope inequality

For every plane prime define

$$
\lambda_s=\max_{i\mapsto s}\frac{q_i}{\rho_i}.
$$

For every marked nonplane prime define $\zeta_j$ by the same maximum over its exceptional branches. All branches above a plane prime are exceptional; unexceptional branches above a nonplane prime have coefficient zero in $D$ and do not affect the maximum. By (2), every nonplane $q_i\le B_0$, and consequently

$$
0\le\zeta_j\le B_0.
\tag{12}
$$

On $\overline S$ form the effective Weil Q-divisor

$$
\Delta=\sum_s\lambda_sC_s+\sum_j\zeta_jB_j.
$$

Consider

$$
E_0=g^*_{\mathrm{num}}\Delta-D|_{S_Y}.
\tag{13}
$$

This is effective. Along all exceptional curves of $\pi_S$, the valuation coefficients of the first term dominate those of the second by the chosen maxima. Any such curve comes from a divisor $F_i$ mapping finitely to a surface, so it is not $g$-exceptional. Along other curves the second term has coefficient zero, and numerical pullback of $\Delta$ is effective. This also covers possible $g$-exceptional curves away from the plane curves.

Choose a maximizing branch $\Gamma_i$ above $C_s$. Finiteness of $g$ near $C_s$ makes its coefficient in $E_0$ exactly zero. Therefore $E_0\Gamma_i\ge0$ by nonnegativity of intersections of distinct effective curves on a normal surface. The projection formula applies to the numerical pullback, while $D$ itself is Cartier. Since $\pi^*H|_{F_i}$ is numerically trivial, we have

$$
D\Gamma_i=-L^2F_i=-\gamma_i\delta_s.
$$

Consequently

$$
0\le E_0\Gamma_i
=\gamma_i\bigl((A\lambda+B\zeta)_s+\delta_s\bigr).
$$

Equations (11)–(12) give

$$
\lambda\le(-A)^{-1}(\delta+B\zeta)
\le(-A)^{-1}(\delta+B_0B\mathbf1).
\tag{14}
$$

Meanwhile (8) gives

$$
\mu_{\mathrm{pl}}
=\sum_s\delta_s\sum_{i\mapsto s}q_i\gamma_i
\le e\,\delta^{\mathsf T}\lambda.
$$

Combining these inequalities with (5) proves

$$
d\le V_0+B_0+
\lfloor V_0/4\rfloor\,
\delta^{\mathsf T}(-A)^{-1}(\delta+B_0B\mathbf1).
\tag{15}
$$

The matrix contribution is zero when there are no plane primes. No ratio $q_i/\rho_i$ is assumed constant between different branches.

## Uniformity

The matrix term in (15) takes only finitely many values for fixed $V_0,B_0$. We apply the [finite matrix lemma](nonnormal-projection-vertex-bound.md#finite-matrix-lemma): normalizations of integral surfaces of bounded degree, with a bounded number and total degree of marked reduced curves, have only finitely many degree vectors and Mumford intersection matrices for the normalized marked components.

That lemma uses finite-type incidence families, normalization and resolution on a cover of each geometric generic fiber, spreading over a dense open set, and Noetherian induction on the complement. On a resolved stratum the integer intersection matrix is constant; (9) then fixes the numerical matrix downstairs. Rational singularities and a simultaneous normalization over an unstratified base are not hypotheses of the lemma.

Here $R\subset\mathbf P^4$ has degree $2a\le V_0$. Its marked plane lines number at most $2\lfloor V_0/2\rfloor^3$. The sum of the degrees of all distinct nonplane image surfaces is at most $\mu_{\mathrm{np}}\le B_0$: each has at least one exceptional branch, with positive integral multiplicity and covering degree in (2). The same bound holds for the total degree of their hyperplane curves. These are reduced markings, with no arbitrary embedded scheme structure.

Thus the finite matrix lemma gives a finite set of triples $(A,B,\delta)$ including all configurations in (15), even when a normalized component has covering degree greater than one. Restrict to the triples with negative-definite $A$, include zero for the empty configuration, and let

$$
K(V_0,B_0)
=\max\delta^{\mathsf T}(-A)^{-1}(\delta+B_0B\mathbf1).
$$

Then one valid constant is

$$
C(V_0,B_0)
=\left\lceil V_0+B_0+
\lfloor V_0/4\rfloor K(V_0,B_0)\right\rceil.
\tag{16}
$$

This proves the theorem. The constant is qualitative; the finite collection of resolution matrices has not been enumerated.

## Consequence and remaining task

The earlier finite positive-Jacobian product branch supplies $V_0=48$, $B_0=1012$, so it is an immediate special case. The present proof shows that rationality of the normalized blowup and Q-Cartier plane curves were sufficient technical devices, not necessary hypotheses for the global envelope.

For a finite local complete-intersection vertex, its ordinary blowup fiber is a plane. Thus every normalized exceptional prime maps to a plane and $B_0=0$. The [companion local spinor calculation](arbitrary-complete-intersection-vertex-spinor-bound.md) supplies $0<V\le48$ under the standing Calabi–Yau and $c_2(X)H\ge2H^3$ hypotheses, including zero-Jacobian points. Together these give a uniform degree bound $C(48,0)$ for that entire finite complete-intersection branch. The companion note records the local calculation and its own geometric hypotheses.

The accepted very-ample estimate $h^{1,1}(X)+h^{2,1}(X)\le38H^3$ consequently gives a uniform Hodge-sum bound $38C(48,0)$ in this same conditional branch.

For a general finite zero-Jacobian non-complete-intersection ideal, the linkage theorem bounds the moving volume and the subsequent primitive projection theorem supplies three-dimensional image. A general nonplane-charge bound is still needed. Positive-dimensional vertices and the existence of a suitable rank-six quadric remain separate tasks. These residual problems, and the other endpoint routes, prevent a conclusion about the original universal Hodge-sum proposition.
