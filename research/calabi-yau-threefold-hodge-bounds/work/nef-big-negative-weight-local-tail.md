# The local tail of nef-big negative tangent cohomology

Date: 2026-10-23. Status: a deduction from the stated logarithmic vanishing and blowup theorems, pending independent mathematical review. The exact geometric calculation applies to every canonical ample model, including special points on its singular curves, and does not require a normal-crossing exceptional fibre.

For the actual minimum movable-volume selector in the strict nonfibred birational class, the final corollary is stronger: as soon as $h^0(X,H)\ge3$, no divisor is contracted to a point, so the tail is zero. This needs neither freeness of $|H|$ nor a generic deformation.

## Result

Let $X$ be a smooth projective threefold with $K_X\simeq\mathcal O_X$, let $f:X\to Y$ be a projective birational contraction to a normal projective threefold, and suppose $H=f^*A$ for an ample Cartier divisor $A$ on $Y$. Put

$$
Q_f:=R^2f_*\Omega_X^1,
\qquad
\lambda(f):=\operatorname{length}Q_f.
\tag{1}
$$

The sheaf $Q_f$ is supported on the finite set of points over which $f$ has a two-dimensional fibre. For all sufficiently large integers $m$,

$$
\boxed{
H^1(X,T_X(-mH))^*
\simeq H^0(Y,Q_f\otimes\mathcal O_Y(mA)),
\qquad
h^1(X,T_X(-mH))=\lambda(f).
}
\tag{2}
$$

Thus the negative tangent groups have a constant tail; eventual vanishing is equivalent to $Q_f=0$. The threshold in (2) is not asserted to be uniform.

Suppose now that $Y$ has canonical singularities and that $f$ is an isomorphism over $Y_{\mathrm{reg}}$. For every point $y$ with a surface fibre, let $F_{y,1},\ldots,F_{y,r_y}$ be the irreducible surface components of $f^{-1}(y)_{\mathrm{red}}$. Let $\widetilde F_{y,i}$ be a smooth projective resolution of the normalization of $F_{y,i}$. Then

$$
\boxed{
\mathfrak m_y(Q_f)_y=0,
\qquad
\dim_{\mathbf C}(Q_f)_y
=\sum_{i=1}^{r_y}q(\widetilde F_{y,i}),
\qquad
\lambda(f)=\sum_{y,i}q(\widetilde F_{y,i}).
}
\tag{3}
$$

In particular, no nilpotent thickening of the local support contributes to (3). Small exceptional fibres contribute zero. Singular or nonnormal exceptional surfaces are permitted, and the formula uses the irregularity of their resolutions. Divisors mapped onto curves contribute zero to (3), even when the base of their Stein factorization has positive genus.

The hypotheses of (3) hold for the ample model of any integral nef-big divisor on a smooth Calabi–Yau threefold. Crepancy alone does not make the right-hand side zero. The isolated case below also proves (3) for arbitrary isolated rational singularities, without assuming canonical singularities.

## Global derivation

The locus $\{y:\dim f^{-1}(y)\geq2\}$ is finite. Indeed, a positive-dimensional component of this locus would have inverse image of dimension at least three, contradicting birationality. Relative cohomological dimension shows that $R^2f_*\Omega_X^1$ vanishes outside this locus. It is coherent and hence has finite length.

Serre duality and the trivialization of $K_X$ give

$$
H^1(X,T_X(-mH))^*
\simeq H^2(X,\Omega_X^1(mH)).
\tag{4}
$$

In the Leray spectral sequence for the right-hand side, the projection formula identifies the second page with

$$
E_2^{p,q}
=H^p(Y,R^qf_*\Omega_X^1\otimes\mathcal O_Y(mA)).
\tag{5}
$$

For $m\gg0$, Serre vanishing kills every term with $p>0$. The edge map therefore gives (2). Tensoring a zero-dimensional coherent sheaf by a line bundle preserves its length and the dimension of its global sections.

This argument does not confuse the desired group with $H^1(X,\Omega_X^1(mH))$: its Serre dual is $H^2(X,\Omega_X^1(mH))$. It also avoids applying ordinary Serre vanishing to the nef-big divisor on $X$.

There is no Cartier-index ambiguity for the nef-big $H$ in the Calabi–Yau setting. The argument in [nef-big-fourfold-extension.md, Semiampleness and Cartier descent](nef-big-fourfold-extension.md#semiampleness-and-cartier-descent) applies directly on $X$: the base-point-free theorem makes $mH$ free for every sufficiently large integer $m$. The morphisms for adjacent $m$ and $m+1$ factor through the connected-fibre ample-model contraction. Their descended line bundles $A_m,A_{m+1}$ satisfy

$$
H=f^*(A_{m+1}\otimes A_m^{-1})=:f^*A.
\tag{6}
$$

Since a positive power of $A$ is the original ample polarization of the model, $A$ is ample. Thus (2) covers every sufficiently large integer weight for the original integral selector.

## The good-resolution calculation

Work over a sufficiently small Stein representative $(V,y)$ of an isolated rational threefold singularity. Let $g:W\to V$ be a projective good resolution, with reduced exceptional divisor $E=\bigcup_jE_j$ having simple normal crossings. Every $E_j$ is a smooth projective surface.

The decisive published input is [Mustaţă–Olano–Popa, *Local vanishing and Hodge filtration for rational singularities*, Proposition 7.1 and Lemma 6.2](https://www.math.toronto.edu/seolano/RatSing.pdf#page=8). Restriction and the residue connecting map give isomorphisms

$$
\bigoplus_j H^1(E_j,\mathcal O_{E_j})
\xrightarrow{\ \alpha\ }
H^2(W,\Omega_W^1)
\xrightarrow{\ \beta\ }
\bigoplus_j H^2(E_j,\Omega_{E_j}^1).
\tag{7}
$$

Consequently

$$
h^2(W,\Omega_W^1)=\sum_jq(E_j).
\tag{8}
$$

The restriction map $\beta$ is $\mathcal O_{V,y}$-linear. A function in $\mathfrak m_y$ restricts to zero on every $E_j$, so (7) also proves

$$
\mathfrak m_yH^2(W,\Omega_W^1)=0.
\tag{9}
$$

The logarithmic vanishing theorem by itself would not prove ordinary cotangent vanishing. In fact, (7) exhibits precisely the ordinary cotangent term that is killed by allowing logarithmic poles.

## Removal of the normal-crossing hypothesis

Let $f:M\to V$ now be any smooth projective resolution, with reduced fibre $F$ and irreducible surface components $F_1,\ldots,F_r$. Principalize $F$ and resolve its components by a sequence

$$
h:W\longrightarrow M
\tag{10}
$$

of blowups along smooth compact curve and point centres contained over $y$. Then $g=f\circ h$ is a good resolution. Write $C_a$ for the curve centres and set $G=\sum_a g(C_a)$.

[Meng, *Leray–Hirsch theorem and blow-up formula for Dolbeault cohomology*, Theorem 1.2](https://arxiv.org/pdf/1806.11435v6#page=2), applies to noncompact complex manifolds. In bidegree $(1,2)$ its formula gives

$$
H^2(W,\Omega_W^1)
\simeq H^2(M,\Omega_M^1)
\oplus\bigoplus_aH^1(C_a,\mathcal O_{C_a}).
\tag{11}
$$

A point centre adds nothing in this bidegree. The inclusion of the first summand in (11) is the actual pullback map, hence is $\mathcal O_{V,y}$-linear. Equation (9) therefore implies that $\mathfrak m_y$ kills $H^2(M,\Omega_M^1)$ as well.

There is an exact numerical cancellation on the exceptional surface side. The strict transform of each $F_i$ on $W$ is a smooth surface birational to $\widetilde F_i$, and therefore has irregularity $q(\widetilde F_i)$. A curve blowup introduces a projective-line bundle over $C_a$, whose irregularity is $g(C_a)$. Subsequent blowups preserve that irregularity. A point blowup introduces a rational surface. Hence

$$
\sum_jq(E_j)
=\sum_{i=1}^rq(\widetilde F_i)+G.
\tag{12}
$$

Combining (8), (11), and (12) proves

$$
h^2(M,\Omega_M^1)
=\sum_{i=1}^rq(\widetilde F_i).
\tag{13}
$$

Since the base is Stein and the higher direct image is supported at $y$, (13) is the stalk calculation in (3). This is why irregular curve centres introduced only to obtain normal crossings must not be counted as an obstruction on the original crepant source.

The same calculation, together with the purity statement used in the proof of [Mustaţă–Olano–Popa, Proposition 7.1](https://www.math.toronto.edu/seolano/RatSing.pdf#page=8), gives the topological interpretation

$$
\dim_{\mathbf C}(R^2f_*\Omega_M^1)_y
=\frac12b_3(F).
\tag{14}
$$

For a good resolution, $H^3(E)$ is pure of weight three with types $(2,1)$ and $(1,2)$, and its $(1,2)$ piece is (7). Under a curve blowup both sides of (14) increase by $g(C_a)$; a point blowup changes neither side. Thus (14) also descends to the original, possibly nonnormal fibre.

## Extension across the singular curve

The isolated calculation can be extended using two complementary vanishing theorems. Let $g:W\to Y$ be a projective log resolution of a canonical threefold, isomorphic over its smooth locus, and let $E=\bigcup_iE_i$ be the reduced exceptional divisor. Write $I_0$ for the set of components contracted to points and $I_1$ for the components mapped onto curves. Then

$$
R^2g_*\Omega_W^1(\log E)=0,
\qquad
R^2g_*\bigl(\Omega_W^1(\log E)(-E)\bigr)=0.
\tag{15}
$$

The first is [Kebekus–Schnell, *Extending holomorphic forms from the regular locus of a complex space to a resolution of singularities*, Theorem 1.10](https://www.math.stonybrook.edu/~cschnell/pdf/papers/ratlExt.pdf#page=4), since canonical singularities are rational. The second is [Greb–Kebekus–Kovács–Peternell, *Differential forms on log canonical spaces*, Theorem 14.1](https://www.numdam.org/item/10.1007/s10240-011-0036-0.pdf#page=47), with empty boundary. Neither theorem assumes isolated singularities.

### The curve-centre term

For $i\in I_1$, factor $g|_{E_i}$ through its Stein factorization

$$
E_i\xrightarrow{p_i}C_i\longrightarrow g(E_i).
\tag{16}
$$

The curve $C_i$ is smooth, and the second map is finite. A canonical threefold has transverse Du Val singularities along the general point of each singular curve; equivalently, outside finitely many points its singularity is locally the product of a Du Val surface singularity and a smooth curve. For this standard local description, see [Kaplan–Schedler, *Crepant resolutions of stratified varieties via gluing*, the discussion of canonical threefolds following Corollary 3.39](https://documentserver.uhasselt.be/bitstream/1942/43473/1/2311.07539.pdf), citing Reid, Corollary 1.14.

Every component of an exceptional fibre of a resolution of a Du Val surface is rational, including those introduced by further point blowups. It follows that the geometric generic fibre of $p_i$ is a projective line. The smooth surface $E_i$ is therefore birational over $C_i$ to a projective-line bundle. Resolve this birational correspondence by smooth surface blowups. Such blowups have trivial higher direct images of the structure sheaf, and a projective-line bundle has $R^1p_*\mathcal O=0$. Consequently

$$
R^1(g|_{E_i})_*\mathcal O_{E_i}=0
\qquad(i\in I_1).
\tag{17}
$$

This proves vanishing of the full coherent sheaf, not merely of its generic rank. It therefore also rules out torsion at degenerate fibres of the ruling. Monodromy is absorbed by the Stein factorization; no split-ADE hypothesis is required.

### Two maps with equal endpoint dimension

The residue sequence and the first vanishing in (15) give a surjection

$$
\bigoplus_{i\in I_0}R^1g_*\mathcal O_{E_i}
\twoheadrightarrow R^2g_*\Omega_W^1.
\tag{18}
$$

Equation (17) removes every term indexed by $I_1$. The source of (18) is a direct sum of reduced skyscrapers of total length $\sum_{i\in I_0}q(E_i)$.

Set $\mathcal A=\Omega_W^1(\log E)(-E)$. The normal-crossing restriction complex in dimension three is

$$
0\longrightarrow\mathcal A\longrightarrow\Omega_W^1
\longrightarrow\bigoplus_i\Omega_{E_i}^1
\longrightarrow\bigoplus_{i<j}\Omega_{E_i\cap E_j}^1
\longrightarrow0.
\tag{19}
$$

This is [Mustaţă–Olano–Popa, Lemma 4.1](https://www.math.toronto.edu/seolano/RatSing.pdf#page=5). Terms on triple intersections are zero because those intersections are zero-dimensional. If $\mathcal M$ is the image of the middle restriction map, the second vanishing in (15), together with $R^3g_*\mathcal A=0$, gives $R^2g_*\Omega_W^1\simeq R^2g_*\mathcal M$. All pairwise intersections have dimension at most one, so the second half of (19) gives a surjection

$$
R^2g_*\Omega_W^1
\twoheadrightarrow\bigoplus_iR^2g_*\Omega_{E_i}^1
=\bigoplus_{i\in I_0}H^2(E_i,\Omega_{E_i}^1)\otimes\mathbf C_{g(E_i)}.
\tag{20}
$$

The equality uses relative cohomological dimension for $E_i\to g(E_i)$ when $i\in I_1$. The target of (20) has the same total length $\sum_{i\in I_0}q(E_i)$ as the source of (18). Hence both surjections are isomorphisms. Stalkwise,

$$
\boxed{
\mathfrak m_y(R^2g_*\Omega_W^1)_y=0,
\qquad
\dim(R^2g_*\Omega_W^1)_y
=\sum_{i:g(E_i)=y}q(E_i).
}
\tag{21}
$$

The argument proves that no additional term arises from the way curve-centred exceptional surfaces meet the point-centred fibre. It does not use isolated-singularity purity at such a point.

### Descent to the original smooth source

Now principalize the exceptional set of the original $f:X\to Y$ by smooth curve and point blowups $h:W\to X$. Apply Meng's formula locally over Stein open subsets of $Y$. For a curve centre $C_a$, the contribution to $R^2(f\circ h)_*\Omega_W^1$ is $R^1(f|_{C_a})_*\mathcal O_{C_a}$. If $C_a$ maps to a point, this is $H^1(C_a,\mathcal O_{C_a})$ supported at that point. If $C_a$ maps onto a curve, its map to its image is finite, so this higher direct image is zero. Point centres again contribute zero.

The added exceptional surface of a curve blowup is a projective-line bundle over its centre. It is counted in (21) exactly when the centre maps to a point, and then its irregularity is precisely the correction just described. Strict transforms of the original point-centred surfaces preserve their resolution irregularities. The cancellation in (11)–(13) therefore works point by point even when $y$ lies on a singular curve. Pullback is an $\mathcal O_Y$-linear injection, so reduced support also descends. This proves (3) in full generality for canonical $Y$.

## Meaning in the crepant good case

Suppose the original resolution over an isolated singularity is already good and crepant. Adjunction identifies the normal bundle of $E_i$ with $K_{E_i}$. [Friedman–Laza, *Deformations of some local Calabi–Yau manifolds*, Theorem 2.6(ii)](https://arxiv.org/html/2203.11738v6#S2) identifies

$$
H^0(E,T_E^1)
\simeq\bigoplus_iH^1(E_i,K_{E_i}).
\tag{22}
$$

Dualizing the first map in (7) and using Serre duality on the surfaces gives

$$
H^2(M,\Omega_M^1)^*\simeq H^0(E,T_E^1).
\tag{23}
$$

Thus the persistent negative-weight term has a direct exceptional-divisor interpretation: it is the space of first-order smoothing directions of the normal-crossing exceptional divisor, with the one-dimensional polarization fibre recording the twist. This does not identify it with the entire local deformation space of the singularity or of its resolution.

The Type II configuration of [Friedman–Laza, Definition 3.6 and Remark 3.7](https://arxiv.org/html/2203.11738v6#S3) has $r-1$ elliptic ruled components followed by a rational component. In that case (3) gives local tail dimension $r-1$. The existing [nonrigid crepant calculation](projective-crepant-rigidity-euler.md#nonrigid-comparison) provides another decisive check: its fibre is $\mathbf P^2$ joined to a ruled surface over a plane quintic, so the local tail dimension is six. These are obstructions to blanket vanishing, rather than new isolated CY examples used toward the global boundedness problem.

## The generic representative and its limit

Choose the generic representative used in [exceptional-surface.md](exceptional-surface.md), simultaneously with the root-free choice of [generic-root-free-representative.md](generic-root-free-representative.md). On that representative, the stated Wilson classification gives

$$
q(\widetilde F_i)\leq1
\tag{24}
$$

for every nonmovable prime exceptional surface. A divisor exceptional for a birational contraction is nonmovable: the pushforward of any linearly equivalent effective divisor is zero, so it remains exceptional, and the negativity lemma forces its exceptional class to agree with the original divisor. Consequently (3), including its nonisolated extension, yields

$$
\boxed{
\lambda(f)\leq\#\{\text{exceptional surface components}\}
\leq\rho(X/Y)\leq\rho(X)-1.
}
\tag{25}
$$

For the middle inequality, exceptional divisor classes are independent in $N^1(X/Y)$: an exceptional real divisor numerically trivial over $Y$ is zero by applying the negativity lemma to it and its negative. This argument does not require $Y$ to be $\mathbf Q$-factorial.

Root absence should not be substituted for a proof of $q(\widetilde F_i)=0$. A type-II elliptic cone is permitted by the cited generic classification and has resolution irregularity one. Formula (25) is a bound by relative Picard rank, not an absolute bound. If every original surface contracted to a point has rational normalization, then (3) gives $Q_f=0$ and all sufficiently negative tangent groups vanish.

For a general nef-big polarization, the tail has therefore been reduced to an explicit finite sum of resolution irregularities of the original divisors contracted to points, with no remaining special-point correction along the singular curve. An absolute bound for that sum and an effective onset for (2) are not supplied by this calculation. The Picard-rank estimate (25) is sufficient to bound the tail once the rank is bounded, and rationality of all original point-centred surfaces is sufficient to eliminate it altogether.

## The actual minimum has no point-contracted divisor

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model. Suppose that $H$ is a nef integral divisor attaining the minimum positive integral movable volume in its smooth birational class. Put $r=h^0(X,H)$, and assume $r\ge3$. No freeness or very-ampleness assumption is made.

The geometric input is the [exceptional-image and fibre-dimension theorem](minimum-selector-positive-prime-degree.md#exceptional-image-and-fibre-dimension). Its short section-count argument is recorded here to show why it removes the entire local tail.

The already established [divisor section exclusion](free-minimum-reduced-vertex-bound.md#divisor-section-exclusion) says

$$
E>0\text{ effective}\quad\Longrightarrow\quad h^0(X,H-E)\le1.
\tag{26}
$$

Although that source uses freeness later for its projection argument, the proof of (26) uses only minimum volume and the nonfibred hypothesis. Apply it to a hypothetical prime divisor $E$ contracted by $f:X\to Y$ to a point. The Cartier descent (6) gives $\mathcal O_E(H)\simeq\mathcal O_E$. Since $E$ is a proper integral surface, $h^0(E,\mathcal O_E)=1$. Therefore the restriction sequence gives

$$
h^0(X,H-E)
=\dim\ker\bigl(H^0(X,H)\to H^0(E,\mathcal O_E(H))\bigr)
\ge r-1\ge2,
\tag{27}
$$

contradicting (26). Every two-dimensional fibre of a birational threefold morphism contains such a prime divisor. Consequently

$$
\boxed{
\dim f^{-1}(y)\le1\quad\text{for every }y\in Y,
\qquad
R^2f_*\Omega_X^1=0,
\qquad
H^1(X,T_X(-mH))=0\quad(m\gg0).
}
\tag{28}
$$

In fact $R^2f_*\mathcal F=0$ for every coherent sheaf $\mathcal F$ on $X$, by relative cohomological dimension. Thus the vanishing of $Q_f$ in this corollary does not require the logarithmic computation above; that computation remains the exact result for other nef-big polarizations. Divisors contracted onto curves may still occur.

For the target Calabi–Yau threefold, Kawamata–Viehweg vanishing and Riemann–Roch give

$$
r=\frac{H^3}{6}+\frac{c_2(X)H}{12},
\qquad c_2(X)H\ge0.
\tag{29}
$$

Hence $r\le2$ forces $H^3\le12$. The actual-minimum branch of volume $H^3\ge13$ therefore always satisfies (28); the smaller-volume branch already belongs to the unit's bounded-volume reduction.

The separate [locally trivial weight cutoff](nef-big-locally-trivial-weight-cutoff.md) gives effective vanishing for $H^1(Y,T_Y(-mA))$, including the uniform $m\ge7$ cutoff in its stated large-volume actual-minimum range. Equation (28) establishes eventual vanishing of the whole smooth-source group. A uniform explicit onset for that latter statement requires control of the curve-supported Leray term as well; it does not follow merely by identifying the point-supported tail with zero.

The subsequent [uniform vanishing theorem](nef-big-negative-weight-uniform-vanishing.md) supplies that control through [the exact semismall cotangent direct image](semismall-cotangent-direct-image.md). On the generic representative with $q(\widetilde E)\le1$, it proves whole-group vanishing for every $m\ge7$ when $V\ge137$ and $c\le2V+24$.
