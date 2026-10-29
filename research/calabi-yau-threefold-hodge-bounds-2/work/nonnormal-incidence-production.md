# A rank jump produces a divisor-contracting source projection

Date: 2026-10-28. Starting state: `8620a6a`. Status: a new actual source-system construction for the remaining three-generator surface sector, pending separate mathematical review. The construction uses the full normalization module and its actual rank-jump locus. It does not normalize the source divisor or replace the module by a hull.

## Source and result

Retain the exact remaining source sector of [conductor-parameter-production.md](conductor-parameter-production.md#the-remaining-inverse-prime-is-primitive). Thus $X$ is a smooth strict projective Calabi–Yau threefold with Picard number one, $H$ is its ample free actual minimum, and

$$
V=H^3\ge730,\qquad
0\le c=c_2(X)H\le2V,\qquad
r=h^0(X,H)=\frac{2V+c}{12}\ge122.
\tag{1}
$$

The complete first map is the finite birational normalization

$$
\nu:X\longrightarrow C\subset\mathbf P^{r-1}.
$$

Write $R=\bigoplus_mH^0(X,mH)$, $T=\mathbf C[R_1]$, $Q=R/T$, and $\mathcal Q=\widetilde Q$. The primitive quadratic generator count is three, and the actual presentation is

$$
\mathcal O_{\mathbf P^{r-1}}(-1)^h
\xrightarrow{M}
\mathcal O_{\mathbf P^{r-1}}^3
\longrightarrow\mathcal Q(2)\longrightarrow0.
\tag{2}
$$

There is one surface component $Z$ of the normalization defect. Its actual incidence component is ruled by ambient lines over an integral plane parameter curve $B\subset\mathbf P^2$ of degree three or four. The full inverse cycle of the reduced $Z$ is one reduced integral source prime

$$
\boxed{D\equiv H,\qquad [\mathbf C(D):\mathbf C(Z)]=2.}
\tag{3}
$$

The preceding result supplies (3) under $c<V+24$ in the remaining unbounded residual. Its normal-prime argument excludes normality of $D$. The proof below permits the actual nonnormal $D$.

**Theorem.** In this sector there is an actual point or line $\Lambda\subset C$ such that projection from $\Lambda$ contracts $Z$ to a curve. Its pullback is an unscaled source subsystem

$$
\boxed{
U\subset H^0(X,H),\qquad \operatorname{codim}U\le2,
}
\tag{4}
$$

contracting the genuine source prime $D$ to a curve. Outside the retained Hodge-sum-$42$ alternative, its image is a threefold and its field satisfies

$$
\boxed{
e(r-5)\le V,\qquad
1\le e=[\mathbf C(X):K_U]\le6.
}
\tag{5}
$$

The [contracted-source-prime theorem](birational-divisor-production.md#the-contracted-source-prime-theorem) applies with $(k,g)=(2,3)$. Thus this entire remaining surface sector is uniformly Hodge bounded, including its nonnormal source prime and both proper and birational outputs.

No morphism $D\to B^\nu$ or to the smooth incidence bundle is assumed or produced. A failure of the cyclic local cover along the rulings instead forces the actual projection centre in (4). No regular or crepant contraction is inferred from this rational map.

## The true incidence and its rank jump

The normalization sequence is

$$
0\longrightarrow\mathcal O_C
\longrightarrow\nu_*\mathcal O_X
\longrightarrow\mathcal Q
\longrightarrow0.
\tag{6}
$$

The actual bilinear incidence, with all its scheme structure, is

$$
\mathcal I=\mathbf P(\mathcal Q(2))
=\{(x,[\lambda])\in\mathbf P^{r-1}\times\mathbf P^2:
\lambda M(x)=0\}.
\tag{7}
$$

Let $s_x=\dim_{\mathbf C}(\mathcal Q\otimes\mathbf C(x))$. The fibre over $x$ is the linear space $\mathbf P^{s_x-1}$ in the parameter plane. By the retained [surface-rank theorem](linear-defect-source.md#the-general-rank-restriction), every surface component has generic $s_x=1$. Consequently

$$
J=\{x:s_x\ge2\}=\{x:\operatorname{rank}M(x)\le1\}
\tag{8}
$$

has dimension at most one. Equation (8) refers to the true matrix and module; extra generators contributed by embedded or nilpotent structure are retained.

For a fixed parameter $[\lambda]$, the fibre of (7) is an ambient projective linear space. The first image contains no plane, by minimum-selector atomicity. Thus every such fibre is empty, a point, or a line. Along the reduced parameter curve $B$, the kernel dimension is exactly two everywhere: the generic line cannot drop in dimension, and any larger kernel would give a plane.

In particular, before normalizing $B$, the restriction of the parameter matrix gives a rank-two vector bundle $K_B$, and

$$
\Gamma_B=\mathbf P_{\rm sub}(K_B)\longrightarrow B
\tag{9}
$$

is the reduced surface incidence component. Its first projection is proper and birational onto $Z$. A general fibre $\ell_b$ of (9) is an actual line in $C$.

## A complete ruling cannot avoid the rank jump

**Lemma.** The locus of pairs $(x,b)$ with $x\in J\cap\ell_b$ dominates $B$. Equivalently, every general ruling line meets the actual rank-jump locus $J$.

**Proof.** Suppose otherwise. Choose a smooth point $b\in B$ such that the entire line $\ell=\ell_b$ avoids $J$. Then $\mathcal Q$ is locally cyclic at every point of $\ell$.

For any locally cyclic coherent module $\mathcal F$, its projectivization is locally the closed subscheme defined by $\operatorname{Ann}(\mathcal F)$: a chosen cyclic generator identifies $\mathcal F$ with the quotient by its annihilator. Therefore the first projection $\mathbf P(\mathcal Q(2))\to C$ is a closed immersion near $\ell$. Restrict it to (9). Since $b$ is smooth on $B$, this identifies an open neighbourhood $Z^\circ\subset Z$ of the complete line $\ell$ with an open part of the smooth projective bundle (9). After shrinking while retaining $\ell$, the surface $Z^\circ$ is smooth, and $\ell$ has trivial normal bundle in it. Thus

$$
\deg\omega_{Z^\circ}|_\ell=-2.
\tag{10}
$$

The restriction $\mathcal Q_Z=\mathcal Q\otimes\mathcal O_{Z^\circ}$ is a line bundle. Indeed a local cyclic presentation becomes one free generator after restricting to the reduced component: its annihilator vanishes identically there.

Now take the full scheme inverse image

$$
D'=X\times_C Z^\circ,
\qquad q:D'\longrightarrow Z^\circ.
$$

Finite base change and right exactness of (6) give

$$
0\longrightarrow\mathcal O_{Z^\circ}
\longrightarrow q_*\mathcal O_{D'}
\longrightarrow\mathcal Q_Z\longrightarrow0.
\tag{11}
$$

The initial unit map is injective. Its kernel is an ideal in the integral $\mathcal O_{Z^\circ}$ and vanishes generically, where the inverse algebra has length two; hence that ideal is zero. This argument does not assume that tensoring (6) is left exact.

Both outer terms in (11) are line bundles, so the middle term is locally free of rank two. Thus $q$ is finite flat. The inverse scheme $D'$ is Cohen–Macaulay and pure of dimension two because it is finite flat over the smooth surface $Z^\circ$. At its generic point it is the reduced prime in (3). A Cohen–Macaulay scheme has no embedded associated point; being generically reduced, $D'$ is therefore reduced. Flatness leaves no additional component supported over a proper closed subset of $Z^\circ$. Hence $D'$ is exactly the corresponding open part of the original Cartier divisor $D$. In particular no embedded part of the inverse image has been omitted: its absence on this open set was proved from (11).

Trace splitting in characteristic zero identifies

$$
q_*\mathcal O_{D'}
=\mathcal O_{Z^\circ}\oplus N^{-1},
\qquad N^{-1}\simeq\mathcal Q_Z.
\tag{12}
$$

A finite-flat quadratic algebra is locally given by one monic quadratic equation. Its dualizing formula is

$$
\omega_{D'}\simeq q^*(\omega_{Z^\circ}\otimes N).
\tag{13}
$$

Let $L=\mathcal O_C(1)|_{Z^\circ}$. Then $q^*L=\mathcal O_D(H)|_{D'}$ and $L\ell=1$. Adjunction on $X$ gives $\omega_D=\mathcal O_D(D)$, numerically equivalent to $\mathcal O_D(H)$ by (3). Intersect (13) with the full inverse cycle of $\ell$. The finite-flat degree is two, so (10) gives

$$
2=\deg\omega_D|_{q^{-1}(\ell)}
=2\bigl(-2+\deg N|_\ell\bigr).
$$

Hence $\deg N|_\ell=3$, or

$$
\mathcal Q_Z|_\ell\simeq\mathcal O_{\mathbf P^1}(-3).
\tag{14}
$$

But (2) makes $\mathcal Q(2)$ globally generated. Its quotient restriction to $\ell$ would be $\mathcal O_{\mathbf P^1}(-1)$, which has no nonzero global section and cannot be generated. This contradiction proves the lemma. $\square$

The lemma needs an entire ruling line avoiding $J$ in the hypothetical branch. It does not merely assert that some rank-jump point lies on $Z$, and it permits a singular parameter curve away from the chosen general $b$.

## The rank jump contains a projection centre

First suppose $s_x=3$ at some point $x_0$. Then $M(x_0)=0$, so $(x_0,[\lambda])$ belongs to (7) for every parameter. In particular all ruling lines of $Z$ pass through $x_0$.

The locus $M(x)=0$ is itself an ambient linear space contained in $C$. It cannot contain a line in the present surface situation: every parameter fibre would then contain that fixed line and, by the no-plane property, would equal it; the incidence could have no surface image. Thus this case gives an actual common vertex point. Projection from $x_0$ contracts every general ruling.

Now suppose $s_x\le2$ everywhere. Then at every point of $J$, the matrix has rank one, and its parameter fibre is a line $L_x\subset\mathbf P^2$. The preceding lemma and the finiteness of the components of $J$ supply an integral curve

$$
\Sigma\subset J\cap Z
\tag{15}
$$

whose incidence with the ruling lines dominates $B$. Finite points could not do this: each has one fixed parameter line, and that line meets the irreducible cubic or quartic $B$ in only finitely many points.

The lines $L_x$ vary along $\Sigma$. If they were one fixed line, their union would not contain the nonline $B$. A nonconstant one-dimensional family of lines covers the parameter plane. Consequently the reduced incidence

$$
\Gamma_\Sigma=\{(x,[\lambda]):x\in\Sigma,\ [\lambda]\in L_x\}
\longrightarrow\mathbf P^2
\tag{16}
$$

is dominant.

The generic parameter fibre of the full incidence (7) is a single reduced point. It is nonempty by (16). If instead it were a line, upper semicontinuity and the no-plane property would make the parameter kernel have constant dimension two everywhere on $\mathbf P^2$. The whole incidence would then be one irreducible projective bundle of dimension three. Its first image would be an irreducible component of $\operatorname{Supp}\mathcal Q$ containing $Z$, hence the surface $Z$ itself. Its generic fibre over $Z$ would have dimension one, contradicting the already established generic defect dimension $s_Z=1$.

It follows that (16) has generic degree one. This forces the varying parameter lines to be a pencil. Here is the precise degree calculation. Let

$$
T_\Sigma\subset(\mathbf P^2)^*
$$

be the reduced image of $x\mapsto L_x$, and let $a$ be the degree of $\Sigma^\nu\to T_\Sigma^\nu$. A general point of $\mathbf P^2$ lies on $\deg T_\Sigma$ of these lines, with $a$ general preimages on $\Sigma$ per line. Characteristic zero makes these intersections generically reduced. Therefore

$$
\boxed{a\,\deg T_\Sigma=1.}
\tag{17}
$$

Thus $T_\Sigma$ is a line in the dual plane: every $L_x$ contains one fixed parameter $[\lambda_0]$. Closedness of the original bilinear incidence gives

$$
\Sigma\subset\mathcal I_{[\lambda_0]}.
\tag{18}
$$

The right side is an ambient linear space of dimension at most one. Since $\Sigma$ is a curve, (18) identifies $\Sigma$ itself as an actual ambient line in $C$.

Finally, this same $\Sigma$ meets every general ruling of $Z$: it was selected precisely by dominance of its ruling incidence in (15). Projection from $\Sigma$ therefore contracts every such ruling line.

Only reduced components were used in the function-field and line-family count (17). They were selected from the true rank-jump scheme (8); the module, its relations and its base conditions have not been replaced by reduced or saturated substitutes.

## The produced source field

Let $\Lambda$ be the common vertex point or the line just obtained. Define

$$
U=H^0\bigl(\mathbf P^{r-1},\mathcal I_\Lambda(1)\bigr)
\subset H^0(X,H).
\tag{19}
$$

Because the complete image is nondegenerate, these are actual independent source sections and

$$
\operatorname{codim}U=\dim\Lambda+1\le2.
$$

Projection is constant along the general rulings of $Z$, and therefore along their inverse curves in $D$. Its image of $D$ has dimension at most one. It cannot be a point: then at least $\dim U-1\ge r-3\ge2$ independent linear combinations of $U$ would vanish on $D$, contradicting the retained atomicity $h^0(X,H-D)\le1$. Thus the genuine source prime has curve image.

The same atomicity excludes any fixed source prime of $U$. The retained [image-dimension alternative](normal-selector-feedback.md#the-image-dimension-alternative) makes the source image a threefold outside the Hodge-sum-$42$ class. Resolve the full base ideal of (19), with generated moving divisor $L_U$ and

$$
0\le L_U\le\pi^*H.
$$

Both divisors are nef, so $L_U^3\le V$. The coordinate image is nondegenerate and has degree at least $\dim U-3\ge r-5$. Hence

$$
e(r-5)\le e\deg\overline{\varphi_U(X)}=L_U^3\le V.
\tag{20}
$$

If $e\ge7$, the bound $r\ge V/6$ would give

$$
V\ge7(V/6-5),\qquad V\le210,
$$

contrary to (1). This proves (5), retaining the full actual base throughout.

The fixed-$(2,3)$ proper-field theorem covers $2\le e\le6$. For $e=1$, the [birational contracted-prime bound](birational-divisor-production.md#picard-number-one-rules-out-a-rigid-contracted-prime) gives

$$
\boxed{
r\le C_{\rm con}(2,3)+3,\qquad
s(X)\le72\bigl(C_{\rm con}(2,3)+3\bigr)+1.
}
\tag{21}
$$

Combining the two outputs and the Hodge-$42$ alternative proves uniform Hodge boundedness of the stated sector. The all-output constant is not evaluated here.

## Scope after the construction

The previously missing nonnormal morphism lift is bypassed by an actual source field. A generic ruling with no rank jump would itself give a contradictory local finite-flat cover. The forced rank jump supplies a point or line projection centre, and the resulting source-prime contraction falls within the existing field theorem.

This closes the exact degree-three/four surface remainder defined by (1)–(3). Together with the earlier degree-five-through-seven construction and the line/conic exclusions, no unbounded source sequence remains in that three-generator Picard-one surface residual. No unrestricted Hodge bound follows: normalization defects supported only on curves or points, higher-dimensional parameter loci for larger generator count, and growing $g$ remain outside this theorem.

The proof does not identify the entire conductor ideal with $\mathcal O_X(-D)$, assert global flatness of the original incidence, or turn the rational projection into a regular crepant contraction. The one finite-flat identification used in the hypothetical cyclic branch was established on its actual open neighbourhood by (11) and Cohen–Macaulayness.
