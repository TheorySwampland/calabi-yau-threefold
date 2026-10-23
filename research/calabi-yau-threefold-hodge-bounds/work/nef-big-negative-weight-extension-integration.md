# Integrating a nef-big negative-weight class on the ample model

Date: 2026-10-23. Status: new conditional integration bridge, pending separate mathematical review. Equivariant integration on the smooth principal $\mathbf G_m$-bundle followed by canonical blowdown of each Artin deformation produces an algebraic fourfold containing the canonical ample model as an ample Cartier divisor. A source class whose image in the cone tangent space is nonzero gives a nonconical canonical Gorenstein Fano extension. The raw source-cohomology vanishing required for that construction is impossible when the semismall contraction has an exceptional divisor. A separate intrinsic criterion below replaces it by vanishing of the actual cone obstruction spaces. Neither criterion is asserted to hold generally.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold, and let $H$ be a nef and big integral divisor. Let

$$
f:X\longrightarrow Y,\qquad H=f^*A,
\qquad R=\bigoplus_{j\ge0}H^0(X,jH),\qquad C=\operatorname{Spec}R
$$

be its full-ring ample model and affine cone. The divisor $A$ is ample Cartier, $Y$ is canonical Gorenstein with $K_Y\simeq\mathcal O_Y$, and $f$ is crepant. These facts are the established [Cartier descent and canonical-model construction](nef-big-locally-trivial-weight-cutoff.md#cartier-descent-and-tangent-pushforward).

Let $P$ be the principal $\mathbf G_m$-bundle of $\mathcal O_X(-H)$ and let $p:P\to C$ be its affinization morphism. Denote the tangent map of the canonical blowdown of deformations by

$$
\beta_{-1}:H^1(X,T_X(-H))\longrightarrow T_C^1(-1).
$$

Suppose there is a class $\eta$ such that

$$
\boxed{
\beta_{-1}(\eta)\ne0,
\qquad
H^1(X,\Omega_X^1(kH))=0\quad\text{for every }k\ge2.
}
\tag{1}
$$

Then there is a normal canonical Gorenstein Fano fourfold $Z$ containing $Y$ as an ample anticanonical Cartier divisor, with

$$
\boxed{
\mathcal O_Z(Y)|_Y\simeq A,
\qquad
K_Z\sim-Y,
\qquad
H^3=A^3=(-K_Z)^4\le V_4.
}
\tag{2}
$$

Here $V_4$ is the absolute canonical Gorenstein Fano volume bound in dimension four. The first square-zero neighborhood of $Y$ has the specified nonzero class corresponding to $\beta_{-1}(\eta)$ in

$$
\operatorname{Ext}^1_Y(\mathbb L_Y,\mathcal O_Y(-A)),
\tag{3}
$$

where $\mathbb L_Y$ is the cotangent complex. The smooth threefolds satisfying (1) therefore have uniformly bounded Hodge numbers by the [bounded nef-volume consequence](nef-big-fourfold-extension.md#hodge-bound).

In the jointly general minimum-selector setting of [semismall-cone-tangent-source-injection.md](semismall-cone-tangent-source-injection.md), $\beta_{-1}$ is injective. There condition (1) needs only $\eta\ne0$, together with the displayed obstruction vanishings. No very-ampleness or freeness of $|H|$ is added.

The raw obstruction hypothesis in (1) cannot hold when this semismall contraction has any exceptional prime divisor, as the positive-twist tail below shows. Thus this first criterion alone does not close the genuinely divisorial nef-big case. The intrinsic cone criterion retains the geometric construction while imposing a different, still unproved, obstruction condition.

## The smooth bundle and the singular cone

Kawamata–Viehweg vanishing, Serre duality, and strictness give

$$
H^1(X,jH)=H^2(X,jH)=0
\qquad(j\in\mathbf Z).
\tag{4}
$$

For the affine projection $\pi:P\to X$, the weight-$j$ tangent summand is

$$
(\pi_*T_P)_j=E_H(jH),\qquad
0\longrightarrow\mathcal O_X\longrightarrow E_H
\longrightarrow T_X\longrightarrow0.
\tag{5}
$$

Consequently

$$
H^1(P,T_P)_{-1}\simeq H^1(X,T_X(-H)),
\qquad H^1(P,\mathcal O_P)=0.
\tag{6}
$$

For every $k\ge2$, (4)–(5) give

$$
H^2(P,T_P)_{-k}
\hookrightarrow H^2(X,T_X(-kH))
\simeq H^1(X,\Omega_X^1(kH))^*=0.
\tag{7}
$$

The space $P$ is smooth. It maps projectively and birationally to the punctured cone over $Y$, but need not be that punctured cone. This difference does not affect the integration on $P$ or the blowdown of its deformations below.

## Equivariant formal integration and canonical blowdown

Give a parameter $t$ weight one. Represent $\eta$ by an equivariant first-order deformation of $P$. A finite affine cover of $X$ trivializing $H$ gives an invariant affine cover of $P$ with affine intersections. Smooth affine charts have trivial infinitesimal deformations. At the step from order $a-1$ to order $a$, lifted transition maps fail to satisfy the cocycle condition by a two-cocycle of vector fields of weight $-a$. Equation (7) removes that obstruction for every $a\ge2$. Taking homogeneous corrections is valid because $\mathbf G_m$ is linearly reductive.

Thus there are compatible equivariant flat deformations $P_a$ over

$$
B_a=\mathbf C[t]/(t^{a+1}),
\qquad a\ge1,
$$

with initial tangent $\eta$. This is the smooth-bundle part of the [negative-weight integration construction](negative-weight-extension-integration.md#equivariant-formal-integration); it uses neither ampleness of $H$ nor smoothness of the punctured cone.

Now set

$$
R_a=\Gamma(P_a,\mathcal O_{P_a}).
$$

The affinization map satisfies

$$
p_*\mathcal O_P=\mathcal O_C,
\qquad R^1p_*\mathcal O_P=0.
\tag{8}
$$

Indeed $C$ is affine, $\Gamma(P,\mathcal O_P)=R$, and (6) makes the degree-one cohomology zero; the pushforwards are quasi-coherent. [Cynk–van Straten, *Small Resolutions and Non-Liftable Calabi–Yau Threefolds*, Theorem 3.1](https://arxiv.org/pdf/0804.0668#page=2) therefore applies: taking sections gives the preferred flat deformation of $C$, with a morphism $P_a\to\operatorname{Spec}R_a$. The theorem does not require $p$ to be proper. Its construction is compatible with reduction and with the $\mathbf G_m$-action.

Explicitly, (6) gives the exact graded sequences

$$
0\longrightarrow t^aR\longrightarrow R_a
\longrightarrow R_{a-1}\longrightarrow0.
\tag{9}
$$

They imply flatness over $B_a$ and compatibility with every lower-order reduction. Lifting homogeneous generators of $R$ shows that $R_a$ is a finite-type $B_a$-algebra. Since $H$ is nef and big, $H^0(X,jH)=0$ for $j<0$; intersecting an effective divisor with $H^2$ proves this directly. Thus $R$ is nonnegatively graded with $R_0=\mathbf C$. Equation (9) gives the same assertions for $R_a$.

There is no claim that $P_a$ is an open subscheme of $\operatorname{Spec}R_a$. Only the canonical blowdown morphism and its flat target are needed.

## The first-order class is preserved in the target

The morphism $P_1\to\operatorname{Spec}R_1$ is a morphism of square-zero thickenings extending $p$. Compatibility of their extension classes is [Stacks, Lemma 91.7.6](https://stacks.math.columbia.edu/tag/0GQ1). More concretely, the induced tangent map is

$$
\operatorname{Ext}^1_P(\mathbb L_P,\mathcal O_P)
\longrightarrow
\operatorname{Ext}^1_P(Lp^*\mathbb L_C,\mathcal O_P)
\simeq
\operatorname{Ext}^1_C(\mathbb L_C,\mathcal O_C).
\tag{10}
$$

For the last isomorphism, derived adjunction and (8) suffice: the cone of $\mathcal O_C\to Rp_*\mathcal O_P$ starts in degree two, whereas $\mathbb L_C$ has degrees at most zero, so it cannot affect Ext in degree one. Thus

$$
[R_1]=\beta_{-1}(\eta)\ne0.
\tag{11}
$$

The comparison with (3) is also intrinsic. The full section ring $R$ is Cohen–Macaulay of dimension four by (4) and rationality of $Y$. Removing its vertex does not change Ext in degree one. On the resulting principal $\mathbf G_m$-bundle over $Y$, the derived Atiyah triangle and $H^1(Y,kA)=H^2(Y,kA)=0$ identify

$$
T_C^1(k)\simeq
\operatorname{Ext}^1_Y(\mathbb L_Y,\mathcal O_Y(kA)).
\tag{12}
$$

The detailed comparison and the negative-weight injectivity on the jointly general semismall representative are recorded in [semismall-cone-tangent-source-injection.md](semismall-cone-tangent-source-injection.md). This step uses the cotangent complex on the singular model, rather than replacing it by the ordinary cotangent sheaf.

## Positive grading algebraizes the target

For each fixed graded degree $j$, the term $t^aR$ in (9) has no component of degree $j$ when $a>j$. Hence $(R_a)_j$ stabilizes. Put

$$
\mathcal R_j=\varprojlim_a(R_a)_j,
\qquad\mathcal R=\bigoplus_{j\ge0}\mathcal R_j.
$$

This is an ordinary graded algebra satisfying

$$
\mathcal R/(t)\simeq R,
\qquad
\mathcal R/(t^{a+1})\simeq R_a.
\tag{13}
$$

The element $t$ is regular. Compatible lifts of finitely many homogeneous generators of $R$, together with $t$, generate $\mathcal R$: reduce a homogeneous element modulo $t$, subtract a polynomial in those lifts, divide by $t$, and induct on degree. Thus $\mathcal R$ is finitely generated. The grading and regularity of $t$ make it torsion free, hence flat, over $\mathbf C[t]$. The lowest nonzero $t$-order of a product, together with the fact that $R$ is a domain, shows that $\mathcal R$ is a domain.

Set

$$
Z=\operatorname{Proj}\mathcal R,
\qquad Y=(t=0)\subset Z.
\tag{14}
$$

The divisor has its original polarization $A$. To check the Cartier assertion without smoothness of $Y$, fix $y\in Y$ and take sections of consecutive sufficiently large powers $nA$ and $(n+1)A$, both nonvanishing at $y$. Lift them to $\mathcal R$. On the open where both lifts are invertible, their ratio is a homogeneous unit of degree one. It trivializes $\mathcal O_Z(1)$ near $y$. Away from $Y$, the element $t$ gives the same trivialization. Therefore $\mathcal O_Z(1)$ is an ample line bundle everywhere, $Y$ is its regular zero divisor, and $\mathcal O_Z(Y)|_Y=A$.

Normality follows by the same algebraic degeneration as in the ample case. Introduce $\lambda,u$ with degrees zero and one, and form

$$
\mathcal R\otimes_{\mathbf C[t]}\mathbf C[\lambda,u],
\qquad t\longmapsto\lambda u.
\tag{15}
$$

Its relative Proj is a projective flat family over the $\lambda$-line. The central fibre is the normal projective cone $\operatorname{Proj}R[u]$; every nonzero fibre is isomorphic to $Z$. Openness of geometric normality therefore makes $Z$ normal. The first square-zero neighborhood in (14) has class (11) under (12).

## The canonical extension and the Hodge consequence

The full ring $R=R(Y,A)$ is Gorenstein with graded canonical module $R$, since $K_Y\simeq\mathcal O_Y$ and (4) gives its intermediate cohomology vanishing. Lifting across the degree-one regular element $t$ and applying graded adjunction gives

$$
\omega_{\mathcal R}\simeq\mathcal R(-1),
\qquad \omega_Z\simeq\mathcal O_Z(-Y).
\tag{16}
$$

The canonical section $Y$ has rational singularities. The [canonical-section argument](nef-big-fourfold-extension.md#cone-alternative), using Elkik, makes $Z$ rational near $Y$. Its nonrational locus is therefore finite, since it is disjoint from the ample divisor $Y$. Ishii's cone theorem with relative finite generation gives the same dichotomy: $Z$ is canonical Gorenstein Fano, or it is the generalized projective cone over $(Y,A)$. This argument only needs a canonical rational Cartier section; it does not need a smooth Cartier boundary in the constructed fourfold.

In the cone alternative, $Y$ avoids the nonrational vertex. Projection from that vertex identifies $Y$ with the cone base and supplies a retraction of a neighborhood onto $Y$. Its first square-zero neighborhood is split, so its class in (3) is zero. Equation (11) excludes this alternative. The remaining canonical Fano case gives (2).

Finally the established effective base-point-free multiple $1536H$ has volume bounded by $1536^3V_4$. The bounded weak-Calabi–Yau polarization theorem used in [nef-big-fourfold-extension.md](nef-big-fourfold-extension.md#hodge-bound) gives a uniform bound for the Hodge numbers of the original smooth $X$, including its crepant exceptional geometry. No algebraic simultaneous resolution of $Y\subset Z$ is required for this conclusion.

## An intrinsic cone obstruction criterion

There is a separate sufficient criterion that does not require the source vanishings in (1). Keep the smooth nef-big polarized threefold and its full cone $C=\operatorname{Spec}R$, and suppose

$$
\boxed{
0\ne\theta\in T_R^1(-1),
\qquad T_R^2(-k)=0\quad\text{for every }k\ge2.
}
\tag{17}
$$

Then the same conclusion (2) holds: $Y$ admits a nonconical canonical Gorenstein Fano fourfold extension with its original polarization $A$, and the original smooth $X$ has bounded nef volume and Hodge numbers. The class $\theta$ may, in particular, be the nonzero image of a source class under the proved map $\beta_{-1}$.

To prove this proposition, deform the affine cone directly. The usual cotangent-complex obstruction theorem puts the obstruction to extending a flat deformation across the small extension from order $k-1$ to order $k$ in $T_R^2\otimes(t^k)$; see [Cynk–van Straten, Theorem 2.1](https://arxiv.org/pdf/0804.0668#page=2). Assigning $t$ weight one makes its relevant component $T_R^2(-k)$. Thus (17) constructs compatible equivariant flat affine deformations $R_a$ with prescribed initial class $\theta$. Reductivity of $\mathbf G_m$ permits homogeneous lifts at each step. Flatness supplies the exact sequences (9), so the positive-grading algebraization (13)–(16), the Cartier argument, normality, and the nonconical Fano conclusion apply unchanged. This proof does not require integration of the resolution or of its smooth principal bundle.

The precise intrinsic condition, by the [descended Atiyah triangle](semismall-cone-tangent-source-injection.md#the-descended-atiyah-triangle), is

$$
\boxed{
T_R^2(-k)\simeq
\ker\!\left[
\operatorname{Ext}_Y^2(\mathbb L_Y,A^{-k})
\xrightarrow{\operatorname{At}(A)\,\lrcorner\,}
H^3(Y,A^{-k})
\right].
}
\tag{18}
$$

Thus injectivity of the arrow in (18) for every $k\ge2$ is sufficient. Replacing its kernel by the whole $Y$-Ext group, by $H^2(Y,T_Y\otimes A^{-k})$, or by the smooth-source group $H^2(X,T_X(-kH))$ would impose a different condition. No vanishing of (18), and no assertion that its exceptional contributions automatically cancel, has been proved here. For a chosen path it would be enough to annihilate its actual successive obstruction classes, but that weaker requirement also remains to be established.

## Why the raw source hypothesis misses divisorial contractions

Assume now that $f$ is semismall. For each exceptional prime, let $C_i$ be the smooth Stein curve of a resolution of that prime, with its finite map $\nu_i:C_i\to Y$, and put $L_i=\nu_i^*A$, $d_i=\deg L_i>0$. The [exact cotangent direct-image formula](semismall-cotangent-direct-image.md#result) gives

$$
R^1f_*\Omega_X^1
\simeq\bigoplus_i(\nu_i)_*\mathcal O_{C_i}\oplus P_1,
$$

where $P_1$ has zero-dimensional support. Positive-twist Leray and Serre vanishing therefore give, for every sufficiently large integer $k$,

$$
\boxed{
H^1(X,\Omega_X^1(kH))
\simeq H^0(Y,R^1f_*\Omega_X^1\otimes A^k),
\qquad
h^1(X,\Omega_X^1(kH))
=\sum_i h^0(C_i,L_i^k)+\operatorname{length}P_1.
}
\tag{19}
$$

Indeed the two adjacent groups $H^1(Y,f_*\Omega_X^1\otimes A^k)$ and $H^2(Y,f_*\Omega_X^1\otimes A^k)$ vanish for large $k$. Curve Riemann–Roch makes the tail explicit:

$$
\boxed{
h^1(X,\Omega_X^1(kH))
=k\sum_i d_i+\sum_i(1-g(C_i))
+\operatorname{length}P_1
\qquad(k\gg0).
}
\tag{20}
$$

Any exceptional prime makes the leading coefficient positive. Consequently (1) is impossible for every genuinely divisorial semismall contraction, including the jointly general representative with $g(C_i)\le1$. If there are only small exceptional fibres, a nonzero $P_1$ still obstructs the raw all-weight vanishing. That hypothesis forces both the absence of exceptional primes and $P_1=0$ in this setting.

The uniform high-weight theorem $H^1(X,T_X(-mH))=0$ for $m\ge7$ does not alter this conclusion: its Serre dual is $H^2(X,\Omega_X^1(mH))=0$, whereas (19) concerns $H^1$. Thus the meaningful remaining integration question for divisorial nef-big selectors is the intrinsic obstruction kernel (18), or the vanishing of the particular obstruction classes generated by a surviving weight-one direction. The construction and source injection supply a route to a Fano extension once that condition is met; they do not establish unrestricted integration or the general absolute Hodge bound.

## A finite intrinsic test

Let $b>0$ satisfy that $bA$ is globally generated. The [section-ring cotangent degree bound](section-ring-negative-cotangent-degree-bound.md#result), applied in the original $A$-grading, gives $T_R^2(-k)=0$ for every $k>12b$. Therefore (17) reduces to

$$
\boxed{
0\ne\theta\in T_R^1(-1),\qquad
T_R^2(-k)=0\quad(2\le k\le12b).
}
\tag{21}
$$

This finite condition suffices for the canonical Fano extension and the volume and Hodge conclusions above. The sharper bounds in the same note give the following windows.

| Hypothesis on the ample-model polarization | Remaining weight-one obstruction test |
| --- | --- |
| General nef-big Cartier selector, using $b=1536$ | $2\le k\le18432$ |
| Birational complete system $|A|$ with finite base, using [high-weight Koszul cancellation](finite-base-cone-high-weight-koszul-cancellation.md) | $2\le k\le9$ |
| Globally generated $A$ | $2\le k\le12$ |
| Globally generated and birational $|A|$, with its degree-three generation bound and the same cancellation | $2\le k\le9$ |

The finite-base improvement uses parameters of degrees $(1,1,1,2)$, algebra generators of degrees at most three, and cancellation of the highest Koszul terms using the nonzero degree-one part. It is stronger than substituting the free multiple $2A$ into the general $12b$ bound. None of these degree bounds asserts that the remaining obstruction groups vanish. It also suffices to solve the individual obstruction equations along compatible lifts through the indicated order; the cutoff removes every higher obstruction, and the [finite multiplication-table construction](section-ring-negative-cotangent-degree-bound.md#direct-algebraization-from-a-finite-jet) algebraizes the resulting jet.

## A higher-weight direction

More generally, fix an integer $q\ge1$ and suppose

$$
0\ne\theta\in T_R^1(-q).
$$

Let $M$ be any proved cutoff with $T_R^2(-m)=0$ for $m>M$. Then the finite condition

$$
\boxed{
T_R^2(-nq)=0
\quad\text{for every integer }n\ge2\text{ with }nq\le M
}
\tag{22}
$$

produces a normal canonical Gorenstein Fano fourfold $Z_q$ containing $Y$ as an ample Cartier divisor with

$$
\boxed{
\mathcal O_{Z_q}(Y)|_Y\simeq qA,
\qquad K_{Z_q}\sim-Y,
\qquad q^3H^3=(-K_{Z_q})^4\le V_4.
}
\tag{23}
$$

One may assign $t$ weight $q$ in the graded integration, so that its successive obstructions are precisely $T_R^2(-nq)$. A direct reduction to the proved weight-one proposition also checks the polarization and nonconicality. The full section ring for $qA$ is the $q$-Veronese $R^{(q)}$. Equations (12) and (18) give

$$
T_{R^{(q)}}^1(-1)\simeq T_R^1(-q),
\qquad
T_{R^{(q)}}^2(-n)\simeq T_R^2(-nq).
\tag{24}
$$

For the second identification, the two Atiyah arrows differ by the nonzero scalar $q$, since $\operatorname{At}(qA)=q\operatorname{At}(A)$, and hence have the same kernel. The nonzero class therefore survives as a weight-one class for $(Y,qA)$. Applying (17) with that polarization proves (23); it is the first-neighborhood class for normal bundle $qA$, so the cone alternative is excluded by the same retraction argument.

In particular, $2q>M$ makes (22) empty: every nonzero direction in that range integrates without further obstruction tests. The universal bound permits $M=12b$. In the birational finite-base branch the [high-weight cancellation theorem](finite-base-cone-high-weight-koszul-cancellation.md) permits $M=9$, so every nonzero $T_R^1(-q)$ with $q\ge5$ integrates automatically. The full tangent cutoff $T_R^1(-q)=0$ for $q\ge7$ leaves exactly the possible weights $q=5,6$ in this automatic range. These statements concern the full cone tangent module; they neither force such a direction to exist nor identify it with the smooth geometric source.

In the same branch, weight $q=4$ has only its primary quadratic obstruction, in $T_R^2(-8)$: every subsequent weight $4n$, $n\ge3$, exceeds nine. Thus a nonzero zero of the primary quadratic map $T_R^1(-4)\to T_R^2(-8)$ already yields (23). In particular, the dimension inequality $\dim T_R^1(-4)>\dim T_R^2(-8)$ suffices. Indeed fewer homogeneous quadratic equations than variables have a positive-dimensional common affine zero locus over $\mathbf C$, so possess a nonzero common zero; its second-order lift extends through all higher orders by the cutoff. For $q=3$ only orders two and three remain, for $q=2$ only orders two through four, and for $q=1$ only orders two through nine. These finite tests retain the actual obstruction classes and do not require vanishing of their entire target groups.

Two further results refine the ceiling range. Under $c_2(X)H\le2H^3+24$, the [cyclotomic restriction](highest-cone-weight-cyclotomic-restriction.md) eliminates the entire weight-minus-six tangent space and every constant quintic component in weight minus five. If the complete base has length one and the residual general-position hypotheses of [the single-sextic theorem](sextic-relation-count-and-single-base-tangent.md) hold, its full syzygy argument eliminates the remaining weight-minus-five part. Thus only weights minus one through minus four can survive in that single-base branch. The [Euler-contraction comparison](euler-contraction-cone-obstruction-duality.md) and [ordinary/reflexive cotangent defect](lci-cotangent-defect-and-cone-obstruction.md) identify the remaining weight-four obstruction and its discriminant contribution on a cDV model; neither proves a nonzero quadratic zero generally.

The [subsequent sextic-generation theorem](square-zero-base-sextic-tangent-generation.md) removes the base-length-one restriction when its parameter-defect bound is at most one, retaining the stated residual position and degree hypotheses. In particular, this includes every curvilinear finite base on smooth or cDV points. The [exact quintic relation count](quintic-relation-count-from-residual-position.md) is $\beta(\delta_2-1)$; when $\beta=\delta_2=1$, its domain argument makes the quartic constant map injective, so the primary quadratic zero locus is only the zero vector under the ceiling. The [cDV cotangent HN theorem](cdv-full-cone-negative-tangent-vanishing.md) separately gives full tangent vanishing under $c<m\delta-\delta^2/V$ and removes the finite-base and genus assumptions from the actual-minimum tangent cutoff $m\ge7$. It does not remove those hypotheses from the finite obstruction window used for integration.

## Final finite-base obstruction window

In the recorded birational finite-base branch with smooth-or-cDV base length one through five, $V\ge360$ and $0\le c\le2V+24$, the [common-annihilator theorem](top-cone-obstruction-linear-annihilator.md) gives $T_R^2(-m)=0$ for every $m\ge9$. Thus any nonzero weight-minus-three primary quadratic zero integrates directly; no separate cubic obstruction remains. Weight minus two retains orders two through four, and weight minus one retains orders two through eight. The [cubic tangent residue theorem](cubic-cone-tangent-parameter-residue.md) removes an independent sextic cubic tail but leaves compatible quartic linear and quintic quadratic values modulo cubic translations. It does not produce the required tangent or primary zero.
