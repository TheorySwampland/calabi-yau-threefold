# Tangent rank of a nonprimitive conic contraction

Date: 2026-10-25. Status: new deduction from the conic-blowup cotangent calculation and the actual restriction rank of ambient divisor classes. For a smooth rational conic exceptional surface with simple degenerate fibres, the excess deformation tangent dimension is exactly the number of fibre-component relations. Maximal relative Picard rank therefore excludes smoothing. The argument does not cover singular exceptional surfaces, and it does not resolve the degree-six relative-rank-two case.

Follow-up: the smooth degree-six rank-two case is now resolved by [the exact component-class criterion](degree-six-conic-all-component-neutrality.md#exact-criterion-in-the-smooth-case). Balance of the two unordered ambient fibre-component pairs is equivalent to actual smoothability. In that case the full deformation base is smooth and every smoothing has Hodge change $(-1,+1)$; otherwise its only extra direction is a square-zero thickening and every reduced deformation remains singular. The original tangent calculation below is unchanged.

## Result

Let $g:X\to Z$ be a projective crepant birational morphism from a smooth strict projective Calabi–Yau threefold. Assume that its exceptional locus is one smooth rational divisor $E$, that its image is $C\simeq\mathbf P^1$, and that $g$ is the blowup of the reduced curve $C$ in a target with canonical hypersurface singularities. Assume that

$$
p=g|_E:E\longrightarrow C
$$

is a conic bundle whose singular fibres are $N$ transverse pairs of lines. Thus

$$
d=E^3=K_E^2=8-N.
\tag{1}
$$

Suppose $d\ge5$, and write $\rho_g=\rho(X/Z)$. There is the usual blowdown morphism of deformation germs

$$
b:\operatorname{Def}(X)\longrightarrow\operatorname{Def}(Z).
$$

Then its differential is injective and

$$
\boxed{
\dim\operatorname{coker}(db)
=N+1-\rho_g=9-d-\rho_g.
}
\tag{2}
$$

If $\rho_g=N+1$, the map $b$ is an isomorphism of analytic germs and every nearby deformation of $Z$ remains singular. In particular,

$$
\boxed{\rho_g=9-d\quad\Longrightarrow\quad Z\text{ has no smoothing}.}
\tag{3}
$$

The consequences relevant to the residual conic problem are as follows.

* At $d=7$, the nonprimitive possibility is $\rho_g=2$, and (3) excludes its smoothing. Together with the accepted [primitive degree-seven obstruction](degree-seven-type-iii-obstruction.md), this excludes every relative rank in the present degree-seven scope.
* At $d=6$ with $E$ smooth, an actual smoothing forces $\rho_g\le2$. In relative rank two the tangent excess is exactly one. The argument does not decide whether that direction integrates to a smoothing.
* Consequently the accepted [nonprimitive conic Hodge-cost formula](nonprimitive-conic-smoothing-hodge-cost.md), applied to a smooth degree-six $E$, improves from $\Delta S\ge-4$ to $\Delta S\ge-2$. Relative rank one gives the already established $\Delta S=0$. Nonnegativity for every degree-six smoothing is not proved.
* At $d=5$ with $E$ smooth, an actual smoothing likewise forces $\rho_g\le3$, and the same Hodge-cost formula gives $\Delta S=4-2\delta\ge-2$.

The degree-seven normal conic case has exactly one simple reducible fibre and no surface singularity by the corrected discriminant formula, so its exclusion is not missing an ADE subcase. The degree-six conclusion above is deliberately restricted to smooth $E$.

## Cotangent input and its local length

The cotangent sequences used below are the conic-blowup sequences in [Gross, *Primitive Calabi–Yau Threefolds*, equation (1.4.4), Theorem 1.4(c), and the proof of Theorem 1.9, pp. 8–10 and 17–18](https://arxiv.org/pdf/alg-geom/9512002#page=8). Gross explicitly observes in the proof of Theorem 1.9 that these calculations require the smooth source and blowup description, rather than primitivity. His diagrams (1.7.2) and (1.7.4), pp. 15–16, supply the comparison below. We retain the full rank of ambient restrictions where his primitive argument uses rank one.

Let $j:E\hookrightarrow X$, put

$$
B=\Omega^1_{E/C},\qquad L=\omega_{E/C},
$$

and also regard $B$ as a sheaf on $X$ via $j_*$. Let $Q$ be the reduced set consisting of the nodes of the $N$ singular conic fibres. At a node, $p$ has the local form $t=uv$ on smooth $E$. The relative differential module is

$$
\frac{\mathcal O_E\,du\oplus\mathcal O_E\,dv}
{(v\,du+u\,dv)}.
$$

Its natural map to $L$ identifies it with the ideal $(u,v)$ times a local generator of $L$. Thus globally

$$
\boxed{B=I_Q\otimes L,\qquad B^{**}=L,\qquad
0\longrightarrow B\longrightarrow L\longrightarrow L|_Q\longrightarrow0.}
\tag{4}
$$

In particular $B^*=L^{-1}$. The local Koszul resolution of each reduced point on smooth $E$ gives

$$
\mathcal Ext^1_E(B,\omega_E)
\text{ supported on }Q\text{ with total length }N.
\tag{5}
$$

Write $A$ and $G$ for the two kernels in the conic cotangent sequence:

$$
0\longrightarrow A\longrightarrow\Omega_X^1\longrightarrow j_*B\longrightarrow0,
\tag{6}
$$

$$
0\longrightarrow G\longrightarrow g^*\Omega_Z^1\longrightarrow A\longrightarrow0,
\qquad
G=j_*(\omega_E\otimes p^*\mathcal O_C(d-4)).
\tag{7}
$$

Put

$$
T'=\mathcal Hom_X(A,\mathcal O_X)
=\mathcal Hom_X(g^*\Omega_Z^1,\mathcal O_X),
\qquad
P=\mathcal Ext_X^1(g^*\Omega_Z^1,\mathcal O_X).
$$

The local dual sequences, equivalently Gross's sequence (1.4.7), give

$$
0\longrightarrow j_*\mathcal Ext_E^1(B,\omega_E)
\longrightarrow P\longrightarrow j_*p^*\mathcal O_C(4-d)
\longrightarrow0.
\tag{8}
$$

Since $d\ge5$, (5)–(8) imply the exact value

$$
h^0(X,P)=N.
\tag{9}
$$

Also Serre duality on $X$ and then on $E$ gives

$$
\operatorname{Ext}_X^1(G,\mathcal O_X)
\simeq H^2(X,G)^*,\qquad
h^2(X,G)=h^0(C,\mathcal O_C(4-d))=0.
\tag{10}
$$

The vanishing in (10) is why the stated proof uses $d\ge5$.

## The two restriction ranks

Dualizing (6) sheafwise gives

$$
0\longrightarrow T_X\longrightarrow T'\longrightarrow j_*T\longrightarrow0,
\qquad
T=\mathcal Hom_E(B,\omega_E)=p^*\omega_C.
\tag{11}
$$

Since $p_*\mathcal O_E=\mathcal O_C$ and $R^1p_*\mathcal O_E=0$,

$$
H^0(E,T)=H^2(E,T)=0,\qquad h^1(E,T)=1.
\tag{12}
$$

Let

$$
\gamma_1:H^1(E,T)\longrightarrow H^2(X,T_X),
\qquad
\gamma_2:\operatorname{Ext}_E^1(B,\omega_E)\longrightarrow H^2(X,T_X)
\tag{13}
$$

be the maps from (11) and the global dual of (6). The natural local-to-global map makes $\operatorname{im}\gamma_1\subseteq\operatorname{im}\gamma_2$.

The Serre dual of $\gamma_2$ is the restriction map

$$
H^1(X,\Omega_X^1)\longrightarrow H^1(E,B).
\tag{14}
$$

The relative cotangent sequence of $p$, together with rationality of $E$, identifies

$$
H^1(E,B)=\bigl(\operatorname{Pic}(E)\otimes\mathbf C\bigr)/\mathbf C[f],
\tag{15}
$$

where $f$ is the fibre divisor class. Indeed $H^1(p^*\Omega_C^1)$ is one-dimensional, maps to the fibre class, and $H^2(p^*\Omega_C^1)=0$.

The ambient restriction image in $\operatorname{Pic}(E)\otimes\mathbf C$ has dimension $\rho_g+1$. To see this without assuming a primitive contraction, the image of $N_1(E)\to N_1(X)$ contains all $g$-contracted curve classes, of rank $\rho_g$, and its pushforward to $N_1(Z)$ is the one-dimensional span of $[C]$. This span is nonzero because $Z$ is projective. Duality of divisor and curve restrictions proves the claimed dimension.

Moreover $[f]$ belongs to the ambient restriction image: the pullback of an ample divisor on $Z$ restricts to a positive multiple of $f$. Equations (14)–(15) consequently give

$$
\boxed{\operatorname{rank}\gamma_2=\rho_g.}
\tag{16}
$$

The Serre dual of $\gamma_1$ is the composition of (14) with the map

$$
H^1(E,B)\longrightarrow H^1(E,L)\simeq\mathbf C
\tag{17}
$$

from (4). Its value on a divisor class is its degree on a general conic fibre, up to a nonzero fixed scalar. This can be checked on a smooth fibre, where $B$ and $L$ agree and the relative Chern class generates $H^1(\mathbf P^1,\omega_{\mathbf P^1})$. The ambient class $E$ restricts to $K_E$, of fibre degree $-2$. Hence

$$
\boxed{\operatorname{rank}\gamma_1=1.}
\tag{18}
$$

In particular $\gamma_1$ is injective. The cohomology sequence of (11) therefore gives

$$
H^1(X,T_X)\xrightarrow{\sim}H^1(X,T').
\tag{19}
$$

## Exact tangent excess

Let

$$
\beta:H^2(X,T')\longrightarrow\operatorname{Ext}_X^2(A,\mathcal O_X)
$$

be the natural edge map. Since $H^2(E,T)=0$, the cohomology sequence of (11) identifies $H^2(X,T')$ with $H^2(X,T_X)/\operatorname{im}\gamma_1$. The global dual sequence of (6) identifies the kernel of $H^2(X,T_X)\to\operatorname{Ext}_X^2(A,\mathcal O_X)$ with $\operatorname{im}\gamma_2$. Thus

$$
\ker\beta=\operatorname{im}\gamma_2/\operatorname{im}\gamma_1,
\qquad
\boxed{\dim\ker\beta=\rho_g-1.}
\tag{20}
$$

By (10), the map

$$
\operatorname{Ext}_X^2(A,\mathcal O_X)
\longrightarrow\operatorname{Ext}_X^2(g^*\Omega_Z^1,\mathcal O_X)
$$

is injective. Therefore the composite edge map

$$
\alpha:H^2(X,T')\longrightarrow
\operatorname{Ext}_X^2(g^*\Omega_Z^1,\mathcal O_X)
$$

has the same kernel as $\beta$.

The local-to-global Ext sequence now reads

$$
0\longrightarrow H^1(X,T')
\longrightarrow\operatorname{Ext}_X^1(g^*\Omega_Z^1,\mathcal O_X)
\longrightarrow H^0(X,P)
\longrightarrow H^2(X,T')
\xrightarrow{\alpha}\cdots.
\tag{21}
$$

The middle Ext group is the deformation tangent space of $Z$, by the cotangent comparison and $Rg_*\mathcal O_X=\mathcal O_Z$ used in Gross's proof. Under (19), the first arrow is the differential of the blowdown map. Combining (9), (20) and exactness of (21) gives

$$
\dim\operatorname{coker}(db)
=h^0(X,P)-\dim\ker\alpha
=N-(\rho_g-1),
$$

proving (2). This also recovers $\rho_g\le N+1$, but retains the deformation-theoretic meaning of equality.

## Why maximal rank forbids every smoothing component

Suppose $\rho_g=N+1$. Then (2) and (19) make $db$ an isomorphism. The source $\operatorname{Def}(X)$ is smooth by Bogomolov–Tian–Todorov. Embed $\operatorname{Def}(Z)$ in a smooth germ of its minimal embedding dimension, which is now $h^{2,1}(X)$. The composite from $\operatorname{Def}(X)$ to that ambient germ has invertible differential, so the analytic inverse function theorem makes it a local isomorphism. Its image lies in $\operatorname{Def}(Z)$, forcing the latter to be the whole ambient germ. Thus $b$ itself is an isomorphism of germs.

Every target in its image remains singular. Indeed $N_{E/X}=\omega_E$, and rationality gives

$$
H^0(E,N_{E/X})=H^1(E,N_{E/X})=0.
$$

The relative Hilbert scheme therefore extends $E$ uniquely across every small deformation of $X$. The blowdown family exists without primitivity, as in Gross's proof of Theorem 1.9. The extended pullback of an ample divisor on $Z$ has square degree zero on the continued $E$ and nontrivial restriction there, so the continued divisor is still contracted to a curve. A crepant contraction with an exceptional divisor cannot have smooth target. Hence the full deformation germ of $Z$ parametrizes singular fibres, proving (3), not merely the absence of a smoothing direction at first order.

## Remaining degree-six case

For a smooth degree-six conic surface, $N=2$. Relative rank three makes both potential torsion directions disappear from the global deformation tangent space, so there is no smoothing. Relative rank two leaves one direction, and relative rank one leaves two.

The one-dimensional local obstruction space in degree six is recorded in [Gross, Theorem 1.7, Step 1 and Remark 1.8, pp. 14 and 17](https://arxiv.org/pdf/alg-geom/9512002#page=14). A one-dimensional excess tangent space does not decide whether it is obstructed: its quadratic restriction and possible higher equations must be calculated. Accordingly the present result supplies no blanket extension of the primitive $d\le6$ smoothability theorem to nonprimitive contractions.

There is a second use of primitivity in that theorem, beyond the tangent-rank calculation. Gross invokes Lemma 1.6 to make the general target of an actual deformation escaping the blowdown locus $\mathbf Q$-factorial terminal, after which its smoothing follows. Without primitivity, his proof of Theorem 1.9 instead passes to a small modification of the total deformation space; the induced map on its central fibre may be divisorial. The resulting conclusion for $d\le4$ is a smoothable singular partial crepant resolution of the original target, not a smoothing of that same target. Thus even an integrated tangent direction escaping the blowdown image would not, by itself, justify smoothability of the unchanged nonprimitive $Z$.

For singular $E$, one must also replace (15) and check the local dual sequences and their point-supported contributions. The accepted Hodge-cost bound involving the ADE rank remains in force, but this note does not silently use the smooth-surface tangent-rank formula in that setting.

The remaining smooth rank-two issue is settled in [degree-six-conic-quadratic-relation.md](degree-six-conic-quadratic-relation.md): the common volume form identifies the liftable line with $\tau_1v_1+\tau_2v_2=0$ and its square with $\tau_1^2-\tau_2^2$. The balanced case is integrated by a forced primitive two-node contraction and a virtual Euler comparison in [degree-six-rank-two-flop-geometry.md](degree-six-rank-two-flop-geometry.md). The [all-component argument](degree-six-conic-all-component-neutrality.md) upgrades that one neutral smoothing to the full smooth deformation base. The earlier warning that a vanishing square alone is insufficient remains valid.

The singular degree-six case with one $A_1$ point and relative rank two is handled separately by [an explicit width-two partial contraction](degree-six-singular-conic-pagoda.md). It yields a neutral chosen smoothing without applying the smooth-surface tangent formula (2) to singular $E$.

In smooth degree five, the [discriminant smoothing theorem](degree-five-conic-discriminant-smoothing.md) uses $H^1(\mathcal T_Z^1)=0$ to show that the entire deformation base is smooth of dimension $h^{2,1}(X)+4-\rho_g$. For $\rho_g=2,3$, its normalized binary-quadratic discriminant gives a sufficient actual smoothing criterion, and the [resonance obstruction](degree-five-conic-resonance-obstruction.md) proves necessity. Thus the tangent excess has now been integrated and classified in that specific conic-blowup scope; maximal rank four still has no smoothing by the present theorem.

For smooth rational conic blowups with $d\le4$, the [free conic theorem](free-conic-smoothing.md) now uses Gross's vanishing of the next connecting map to replace (10). The free quotient $H^0(\mathbf P^1,\mathcal O(4-d))$ lifts surjectively, the full deformation base has dimension $h^{2,1}(X)+14-2d-\rho_g$, and a general free section gives an actual smoothing of the same target. Thus the earlier partial-resolution warning remains relevant outside this smooth conic scope, but is no longer a gap within it.
