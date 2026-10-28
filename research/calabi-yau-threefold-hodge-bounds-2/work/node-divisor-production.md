# Integral divisors detecting node curves

Date: 2026-10-28. Status: an exact integral obstruction and a precise effectivity limitation for the actual projective Calabi–Yau contraction. No bounded-degree effective divisor or absolute Picard bound is claimed.

Coloop independence produces rational Cartier divisors separating the corresponding curves. The integral refinement is governed by a finite Brauer kernel. It is unchanged, up to coordinate signs, by changing the small resolution at node curves. Even when this finite obstruction vanishes, the resulting integral divisors need not be effective in the degree range where minimum-polarization atomicity could give information.

## The actual contraction and its integral degree map

Let

$$
f:X\to Y,\qquad H=f^*A,
$$

be the projective small crepant contraction in [nef-model-hodge-transfer.md](nef-model-hodge-transfer.md), with $X$ smooth strict projective Calabi–Yau, $Y$ terminal Gorenstein, and $A$ ample Cartier. List all irreducible exceptional curves as $C_1,\ldots,C_n$. Each reduced exceptional fibre is a rational tree. Define

$$
\gamma:\operatorname{Pic}(X)\longrightarrow\mathbb Z^n,
\qquad D\longmapsto(D\cdot C_j)_j,
\qquad \Lambda=\operatorname{im}\gamma,
\qquad
\Lambda^{\mathrm{sat}}=(\Lambda\otimes\mathbb Q)\cap\mathbb Z^n.
\tag{1}
$$

There is an exact sequence of integral abelian groups

$$
\boxed{0\longrightarrow\operatorname{Pic}(Y)
\xrightarrow{f^*}\operatorname{Pic}(X)
\xrightarrow{\gamma}\mathbb Z^n
\longrightarrow H^3(Y,\mathbb Z)
\xrightarrow{f^*}H^3(X,\mathbb Z)
\longrightarrow0.}
\tag{2}
$$

**Proof.** Proper base change for the constant integral sheaf gives

$$
R^0f_*\mathbb Z=\mathbb Z_Y,
\qquad R^1f_*\mathbb Z=0,
\qquad
R^2f_*\mathbb Z=\bigoplus_{p\in\operatorname{Sing}Y}
\mathbb Z_p^{\,n_p},
\qquad R^kf_*\mathbb Z=0\ (k>2).
$$

The nonzero higher direct image is supported at finitely many points. The only possible nonzero differential from it in Leray is

$$
d_3:H^0(Y,R^2f_*\mathbb Z)\longrightarrow H^3(Y,\mathbb Z).
$$

The resulting low-degree exact sequence is (2) with $H^2(Y,\mathbb Z)$ and $H^2(X,\mathbb Z)$ in place of their Picard groups. The edge map is restriction to the exceptional fibres, hence gives the integral degrees on their irreducible components.

Rational singularities and the strict Calabi–Yau vanishings give $H^1(\mathcal O)=H^2(\mathcal O)=0$ on both $X$ and $Y$. The exponential sequence and projective GAGA therefore identify their Picard groups with integral $H^2$, including torsion. This proves (2). Its integral kernel agrees with the rank-one descent statement in [hyperplane-cartier-monodromy.md](hyperplane-cartier-monodromy.md#injectivity-and-the-cartier-condition).

At a node, the analytic or completed local class group is $\mathbb Z$. With the sign fixed by the chosen small resolution, the local class of $f_*D$ is $D\cdot C_i$. Thus the nodal coordinates of (1) are the actual global-to-local class-group map, rather than a chosen abstract lattice model. The existence of an analytic local degree-one divisor does not by itself identify its generator with an element of the global image $\Lambda$.

## The finite obstruction

Let $\operatorname{Br}'$ denote the torsion cohomological Brauer group. The finite group measuring failure of saturation is

$$
\boxed{T:=\Lambda^{\mathrm{sat}}/\Lambda
\simeq
\ker\!\left[\operatorname{Br}'(Y)\to\operatorname{Br}'(X)\right].}
\tag{3}
$$

Indeed, (2) identifies $\mathbb Z^n/\Lambda$ with the kernel on integral $H^3$. Its torsion subgroup is precisely $\Lambda^{\mathrm{sat}}/\Lambda$. When $H^2(\mathcal O)=0$, the exponential sequence identifies the torsion in analytic $H^2(\mathcal O^*)$ with $H^3(-,\mathbb Z)_{\mathrm{tors}}$; the projective Kummer comparison gives the same torsion cohomological Brauer group. Taking torsion kernels proves (3).

Now let $B$ be the original node coloops modulo the nonordinary-fibre span, as in [coloop-partial-transition.md](coloop-partial-transition.md). If $i\in B$, its coordinate vector $e_i\in\mathbb Z^n$ lies in $\Lambda^{\mathrm{sat}}$: rational coloop independence and $\operatorname{NS}(X)_{\mathbb Q}=H^2(X,\mathbb Q)$ give a rational divisor having degree one on $C_i$ and degree zero on every other exceptional component.

Let $d_i$ be the least positive integer for which an integral Cartier divisor $D_i$ satisfies

$$
D_i\cdot C_j=d_i\delta_{ij}
\quad\text{for every exceptional component }C_j.
$$

Then

$$
\boxed{d_i=\operatorname{ord}([e_i]\in T),
\qquad d_i\mid\exp(T).}
\tag{4}
$$

In particular, $T=0$ produces degree-one integral detectors for every coloop. For a configuration with other exceptional classes, degree-one detectors for its coloops require only that their particular classes $[e_i]$ vanish in $T$; other elements of $T$ may remain.

For the pure-coloop endpoint $W\to Y_t$ produced in [picard-transition-budget.md](picard-transition-budget.md), all $b$ node curves are independent. Its degree lattice has full rank in $\mathbb Z^b$, so

$$
\mathbb Z^b/\Lambda=T,
\qquad
0\to T\to\operatorname{Br}'(Y_t)\to\operatorname{Br}'(W)\to0.
\tag{5}
$$

The surjectivity on Brauer groups in (5) follows from (2): a lift of a finite-order class in $H^3(W,\mathbb Z)$ has finite order when the kernel is finite. Thus degree-one detectors for all those nodes exist exactly when the Brauer pullback is injective, and the least common multiplier allowing all standard coordinate detectors is $\exp(T)$. Also,

$$
d_i\le\exp(T)\le |T|
=\frac{|\operatorname{Br}'(Y_t)|}{|\operatorname{Br}'(W)|}.
\tag{6}
$$

The Brauer groups here are finite because they identify with torsion subgroups of finitely generated integral cohomology. No uniform bound for the right side, or vanishing of $T$ in the minimum-selector sector, has been proved. Formula (3) is an obstruction criterion, not a counterexample to such a possible theorem.

## Flop and deformation invariance

Change the small resolution at any subset of the ordinary double points, assuming the resulting flop is projective. Strict transform identifies the Picard groups of the two smooth sources, while the local Atiyah flop changes

$$
D\cdot C_i\longmapsto-D\cdot C_i
$$

at each flopped node and leaves the coordinates at the other fibres unchanged. Thus $\Lambda$ changes by the corresponding diagonal sign matrix in $\operatorname{GL}_n(\mathbb Z)$. Its saturation quotient and the orders in (4) are unchanged. Choosing the other ruling at a node therefore cannot remove this integral obstruction.

For the pure-coloop endpoint, any subset of its disjoint node curves can be flopped projectively: independence supplies the required relative rational divisor with the chosen signs. Hence this invariance applies to every one of its small-resolution choices.

The degree lattice is also locally constant in the nodal contraction family obtained by deforming the smooth source. The exceptional $(-1,-1)$-curves persist, their integral homology classes are identified by transport, and the exponential sequence identifies the source Picard group with integral $H^2$ on every nearby fibre. This is an integral refinement of the persistence statement in [small-model-deformation.md](small-model-deformation.md#persistence-under-deformation-of-the-resolved-source). It is not asserted for a transition that smooths and removes some of the original exceptional curves.

## The separate effectivity threshold

Even a degree-one detector is initially a line bundle, not an effective divisor. Let $D$ be any integral isolating detector and put $V=H^3>0$. Twisting by $H$ leaves every exceptional degree unchanged. Therefore there is a unique integer twist for which

$$
0\le d:=H^2D<V.
\tag{7}
$$

This gives a bounded numerical degree relative to the chosen $H$, but it does not produce a section. In fact, if $d=0$, then

$$
H^0(X,\mathcal O_X(D))=0.
\tag{8}
$$

To see this, every nonzero effective divisor $E$ satisfies $H^2E=A^2f_*E>0$, because $f$ is small and $A$ is ample. A nowhere vanishing section of $D$ is also impossible, since the detector has positive degree on its chosen exceptional curve. This is the same effectivity obstruction that prevents exceptional surface cycles from triggering atomicity in [the hyperplane note](hyperplane-cartier-monodromy.md#why-an-exceptional-surface-cycle-does-not-trigger-atomicity).

For $k\gg0$, the positive detector $D+kH$ is nef and big, and a positive multiple has sections and is movable. One way to see this eventual production is to use relative basepoint freeness for the $f$-nef divisor $D$, descend it to its relative ample model, and add a sufficiently positive pullback of $A$ there. This argument supplies no uniform bound for the first sufficient $k$.

Moreover, after the normalization (7), every positive twist lies outside the informative range of the original atomicity condition. If an effective divisor $E$ has class $D+kH$ with $k\ge1$, then

$$
H^2(H-E)=(1-k)V-d\le0.
$$

Strict inequality excludes any nonzero section of $H-E$. In the equality case $k=1,d=0$, the class is $-D$, which is nontrivial and has degree zero against $H^2$, so it again has no section. Hence

$$
\boxed{H^0(X,\mathcal O_X(H-D-kH))=0
\quad(k\ge1).}
\tag{9}
$$

Thus sufficiently positive twists automatically satisfy $h^0(H-E)\le1$. Their existence gives no contradiction to minimum-selector atomicity. If a multiple of such a positive twist is used instead, its degree is still at least $V$, with the same conclusion.

## Remaining production problem

There are two distinct global requirements. Integral separation asks for control of the finite group (3), or of the relevant coordinate orders (4). Applying atomicity asks for an effective or movable representative in a controlled range before the large positive twists in (9) make the condition vacuous. Neither requirement follows just from the rational coloop decomposition, the local node class group, or changing the small-resolution rulings.

The note produces exact integral detectors with their minimal multipliers and identifies the geometric torsion obstruction. It does not produce a uniform effective twist, a bound on the number of coloops, or a new minimum-volume competitor.
