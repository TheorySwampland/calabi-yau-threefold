# Normal Noether images and the deformation gate

Date: 2026-10-28. Status: new finite-flat obstruction and a bound on the dimension of the actual normal-presentation locus, with proofs below, pending separate mathematical review. The companion note constructs an explicit pencil of actual fifth sections and identifies its flat limit. These results do not produce a normal five-section image for every minimum source.

## Actual setting

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $H$ be ample with standard section ring

$$
R=\bigoplus_{m\ge0}H^0(X,mH),
\qquad V=H^3,
$$

and choose a linear Noether normalization

$$
S=\mathbf C[x_0,x_1,x_2,x_3]\subset R.
$$

The finite free $S$-module $R$ has rank $V$. Put $A=R/S_+R$. For a section $u\in R_1$, assume $\bar u^4\ne0$ in the degree-four socle of $A$. Then

$$
W=\langle x_0,x_1,x_2,x_3,u\rangle
$$

defines an actual finite map to its hypersurface image

$$
q:X\longrightarrow Y\subset\mathbf P^4.
\tag{1}
$$

The existing [trace-socle theorem](quadratic-graded-lift.md#a-normal-five-section-image-bounds-the-source) says that, if this raw image is normal, then it is a canonical Gorenstein quintic, $q$ is quasi-étale, and

$$
q^*\mathcal O_Y(1)=H,
\qquad \deg q=e=V/5.
\tag{2}
$$

That theorem already bounds the corresponding minimum-source sector using a positive Chern ratio. The present note concerns whether normality can actually be produced by varying the frame or source. Its results apply to any smooth polarized source in the stated standard setup, without assigning minimum properties to an arbitrary multiple.

## The finite-flat gate

**Theorem.** Under the normal-image hypothesis in (1), the following are equivalent:

* $q$ is flat;
* $q$ is étale;
* $q$ is an isomorphism onto a smooth quintic and $V=5$.

In particular, every nontrivial normal five-section quotient from a smooth source is **nonflat** over the target singular locus.

To prove the nontrivial implication, suppose $q$ is finite flat. Its trace pairing on the locally free sheaf $q_*\mathcal O_X$ has a discriminant section

$$
\operatorname{disc}(q)\in
H^0\!\left(Y,(\det q_*\mathcal O_X)^{-2}\right).
$$

The quasi-étale property makes this section nonzero at every codimension-one point. A nonzero section of a line bundle on a normal integral variety cannot have a nonempty zero scheme supported only in codimension at least two: a nonunit local equation has a height-one prime in its zero set. Hence the discriminant has no zero. The [finite locally free discriminant criterion](https://stacks.math.columbia.edu/tag/0BJF) makes $q$ étale.

Smoothness descends through a surjective étale morphism, so $Y$ is smooth. A smooth projective hypersurface of complex dimension at least two is simply connected by the Lefschetz hyperplane theorem; see [Andreotti–Frankel, *The Lefschetz theorem on hyperplane sections*](https://doi.org/10.2307/1970034). Thus the connected finite étale map $q$ has degree one. Equation (2) gives $V=5$.

This is a distinction between two actual module structures. The source ring is free over the polynomial Noether ring $S$, but need not be flat over the intermediate hypersurface ring $S[u]$. Requiring a finite-flat algebra deformation over the latter would discard every nontrivial favorable normal image. The trace retraction in the existing theorem does not make that intermediate module locally free.

## A normal presentation has at most 101 moduli

**Theorem.** Let (1) be a normal five-section presentation. The germ of deformations of this finite presentation with smooth source has dimension at most $101$ after target projective coordinate changes. In particular, its image in the polarized source deformation space has dimension at most $101$.

Consequently, if $h^{2,1}(X)>101$, an incidence family retaining a normal five-section presentation cannot dominate the local deformation space of $(X,H)$. Its image has codimension at least

$$
\boxed{h^{2,1}(X)-101.}
\tag{3}
$$

This is a bound on an actual presentation locus. It is not a theorem that every source deformation class meets that locus.

### The cover is determined infinitesimally by its target

Set $U=Y_{\rm reg}$ and $U_X=q^{-1}(U)$. Purity over the smooth locus makes

$$
U_X\longrightarrow U
$$

a finite étale cover. Consider a deformation of the finite map over an Artinian local base, with smooth relative source. Once its target deformation is fixed, its restriction over the corresponding open thickening of $U$ is uniquely determined by the central cover. This is [topological invariance of the étale site](https://stacks.math.columbia.edu/tag/06NE). The restriction remains étale: flatness over the Artinian base and the central étale map give flatness over the target on this open set, and the unramified condition then follows by the infinitesimal criterion.

The omitted subset of the source has codimension at least two. A smooth deformation over an Artinian local base is Cohen–Macaulay, so its structure sheaf has depth at least two along that subset. The local-cohomology extension criterion therefore recovers its structure algebra uniquely from the restriction to $U_X$. Equivalently, the finite algebra is the pushforward of its restriction from this open set. The same argument extends the algebra homomorphisms and their multiplication. Thus two such finite-cover deformations over the same target are uniquely isomorphic once their central identification is fixed.

The forgetful map from deformations of $q$ to deformations of $Y$ is therefore formally unramified; in particular its tangent map is injective. No claim that every target deformation admits a smooth covering source is being made. The possible failure of such existence is exactly compatible with the nonflat intermediate algebra above.

### The quintic target has 101 tangent parameters

Let $Y\subset\mathbf P^4$ be the normal quintic from (1). The hypersurface deformation sequence and the restricted Euler sequence give

$$
H^1(Y,T_{\mathbf P^4}|_Y)=0,
\qquad h^0(Y,T_{\mathbf P^4}|_Y)=24,
\qquad h^0(Y,\mathcal O_Y(5))=125.
\tag{4}
$$

Here the intermediate cohomology of $\mathcal O_Y$ and $\mathcal O_Y(1)$ vanishes by the projective hypersurface sequence. The cotangent-complex tangent sequence is

$$
0\longrightarrow H^0(Y,T_Y)
\longrightarrow H^0(Y,T_{\mathbf P^4}|_Y)
\longrightarrow H^0(Y,\mathcal O_Y(5))
\longrightarrow\operatorname{Ext}^1(\mathbb L_Y,\mathcal O_Y)
\longrightarrow0.
\tag{5}
$$

In the present cover situation, $H^0(Y,T_Y)=0$. A vector field restricts to $U$, lifts through its étale cover to $U_X$, and extends to $X$ across codimension at least two because $T_X$ is locally free. Contraction with the source volume form identifies $H^0(X,T_X)$ with $H^0(X,\Omega_X^2)=0$. Thus the lifted vector field, and hence the original one, vanishes.

Equations (4)–(5) prove

$$
\boxed{\dim\operatorname{Ext}^1(\mathbb L_Y,\mathcal O_Y)=125-24=101.}
\tag{6}
$$

Combined with formal unramifiedness, this bounds the deformation space of the finite presentation and its source image. This includes singular normal quintics; it is not a calculation only on the smooth quintic locus.

Since $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$, the source polarization extends uniquely through small deformations, up to a base line bundle. The polarized source Kuranishi space has dimension $h^{2,1}(X)$ by unobstructedness. This proves (3). One can also realize the incidence by graphs in fixed projective spaces; their Hilbert polynomial is fixed by $(X,H)$, so the statement concerns finite-dimensional actual deformation loci, not a count of arbitrarily prescribed branch coefficients.

## Fixed-source normal frames are discrete

The companion [normal-image-frame-rigidity.md](normal-image-frame-rigidity.md) proves that the eligible normal five-dimensional subspaces $W\subset H^0(X,H)$ form a finite set for a fixed polarized source. It uses only bounded-degree étale covers and finite polarized automorphism groups, so the statement does not require a finite fundamental group.

The broader finite-field structure in the finite-fundamental-group case is recorded separately in [proper-noether-field.md](proper-noether-field.md#finite-polarized-overgroup-criterion). The additional five-section observation is that a normal quintic has

$$
h^0(Y,\mathcal O_Y(1))=5.
$$

Thus its complete pulled-back section space is exactly $W$. Once its polarized quotient presentation is fixed, there is no remaining Grassmannian parameter for a different normal five-space. Changing the ordered Noether frame inside $W$ changes coordinates, not that quotient.

This finite-set assertion is about actual complex points. No reducedness assertion about a chosen scheme structure on the normal-image incidence is required for the argument.

## An actual section pencil gives a multiple-quintic flat limit

The companion note also supplies an explicit family showing why normality openness cannot be invoked for pointwise raw images. Suppose $u_0$ gives a normal quintic $Q_0=0$, retain the actual four-section normalization $S$, and choose $v\in R_1$ primitive over $\operatorname{Frac}S$. Such a $v$ exists because $R$ is generated by $R_1$ and the extension is separable.

Set

$$
u_t=u_0+t v.
\tag{7}
$$

For all but finitely many parameters, $u_t$ is primitive. Hence the corresponding actual raw image is birational to $X$ and has degree $V$. The socle condition stays nonzero near $0$.

Multiplication by $u_t$ on the actual free $S$-module $R$ has a monic homogeneous characteristic polynomial $\chi_t(z)$ of degree $V$. Generically this is the minimal polynomial and defines the raw image. It gives a flat hypersurface family, but at the normal endpoint

$$
\boxed{\chi_0(z)=Q_0(z)^e,
\qquad e=V/5.}
\tag{8}
$$

The flat limit is therefore the nonreduced multiple $eY$, whereas the pointwise image of $u_0$ is the reduced normal quintic $Y$. For $e>1$ these are different schemes. Normality of that pointwise image is not normality of the central fibre in the flat family (8).

This construction varies existing global sections of the fixed source. It does not assume generic projection images are normal. It starts from an already existing normal endpoint and moves away from it; it does not prove that such an endpoint can be reached from an arbitrary source.

## Remaining production requirement

The exact gates now differ sharply:

* Over the polynomial Noether ring, the source remains finite free throughout the actual section variation.
* Over a nontrivial normal quintic intermediate image, the finite source map must be nonflat.
* On a fixed source, favorable normal five-spaces are a finite set, possibly empty.
* In a varying-source incidence, retaining a normal presentation supplies at most $101$ source moduli.
* The natural characteristic-polynomial family has a multiple-quintic flat limit at such an endpoint, so ordinary normality openness does not produce it.

No argument here forces the finite set to be nonempty or solves the nonlinear equations defining its source-family incidence. In particular, a large source deformation space supplies transverse directions away from an existing presentation, not a theorem that it reaches one. The actual minimum source still needs a proper trace-socle field or an independently constructed normal presentation; those are production requirements, not consequences of its Artinian socle alone.

No new uniform Hodge bound or favorable normal endpoint for an arbitrary source is claimed.
