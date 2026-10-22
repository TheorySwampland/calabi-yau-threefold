# Uniform ADE geometry of a finite Wilson contraction

Date: 2026-10-23. Status: new deduction with a complete geometric argument below, pending independent mathematical review. The simultaneous contraction and its numerical description are taken from [finite-small-wilson-contraction.md](finite-small-wilson-contraction.md), without a new audit. This note removes the possible ramification, singular-image and dissident-point gaps in that contraction. Its all-smoothing conclusion is stated with the connectedness hypothesis required by the source checked here.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with finite small Wilson group. Let $E_1,\ldots,E_r$ be all its small roots, with intrinsic conic fibre classes $\ell_i$, and let

$$
f:X\longrightarrow Y
\tag{1}
$$

be their simultaneous semismall contraction. Then:

* The singular locus of $Y$ is a disjoint union of embedded smooth elliptic curves.
* Along each such curve, $Y$ has a constant transverse ADE singularity type and is analytically locally the product of that surface singularity with a disk. In particular there is no point of enhanced transverse singularity.
* The image curves correspond to the connected components of the small-root intersection graph. The finite maps from the intrinsic elliptic bases, and from the component covers of nonnormal roots, to the corresponding image curve are étale.

If the small-root graph is nonempty and connected, every sufficiently small smoothing of $Y$ is deformation-equivalent to $X$. Thus every smooth fibre $Y_t$ of every such smoothing satisfies

$$
\boxed{h^{1,1}(Y_t)=h^{1,1}(X),\qquad
h^{2,1}(Y_t)=h^{2,1}(X).}
\tag{2}
$$

The same all-smoothing assertion applies to the partial contraction of any one connected root component. For a simultaneous contraction with several connected components, the geometric conclusions above are unconditional, but an all-component deformation-space extension of the single-curve source is not proved in this note. The previously established natural smoothing component remains controlled in that case.

## Input and notation

Every $E_i$ is quasi-ruled over a smooth elliptic curve $C_i$. In the terminology of [Lutz, Definition 1.2](https://arxiv.org/html/2410.05949v3#S1), its conic fibration

$$
p_i:E_i\longrightarrow C_i
$$

is locally trivial in the étale topology. Its fibre is either $\mathbf P^1$ or two $\mathbf P^1$'s meeting transversely. In the latter case the surface has an ordinary double curve, and its normalization is a $\mathbf P^1$-bundle over a connected étale double cover of $C_i$.

The earlier contraction theorem supplies an integral nef-big class $A$, generically ample under deformation, with

$$
\overline{\operatorname{NE}}(X/Y)
=\sum_i\mathbf R_{\ge0}\ell_i,
\qquad
\operatorname{Exc}(f)=\bigcup_iE_i.
\tag{3}
$$

The classes $E_i$ and $\ell_i$ are separately linearly independent; every $E_i$ maps onto a curve; all fibres of $f$ have dimension at most one; $Y$ is normal Gorenstein canonical and $f$ is crepant. The form

$$
q_A(D,D')=ADD'
$$

is negative definite on the root span. Put

$$
a_{ij}=E_j\ell_i\ge0\quad(i\ne j),
\qquad G_{ij}=-AE_iE_j.
\tag{4}
$$

The symmetric matrix $G$ is positive definite with nonpositive off-diagonal entries. The root reflection preserves the intersection cubic, gives $E_i^3=0$, and satisfies

$$
AE_iD=-\frac{AE_i^2}{2}\,\ell_i(D).
\tag{5}
$$

These are the established finite-small-group inputs. In particular, the graph with edge $ij$ when $a_{ij}>0$ is the same as the graph with edge $ij$ when $G_{ij}<0$.

## Pair intersection

Let $i\ne j$, and suppose that $E_i\cap E_j$ is nonempty. Every irreducible curve in that intersection is horizontal for both $p_i$ and $p_j$. Indeed, a vertical component for one ruling is rational. Its map to the other elliptic base must be constant, so it is vertical for both. Its numerical class would then be a positive multiple of both $\ell_i$ and $\ell_j$, contradicting their independence. Here a component of a nodal-pair fibre is proportional to the whole fibre class because each small root has its actual primitive contraction.

Consequently both $a=a_{ij}$ and $b=a_{ji}$ are positive. Conversely, a positive fibre intersection forces the surfaces to meet. Thus geometric intersection agrees exactly with the root graph. Distinct Cartier prime divisors on the smooth threefold cannot meet only in isolated points.

The scheme-theoretic curve

$$
Z_{ij}=E_i\cap E_j
$$

is a local complete intersection, hence Cohen–Macaulay and without embedded points. It is generically reduced: each of its components maps onto a curve in the singular locus of $Y$, and at a general point of that image the transverse surface singularity is ADE. The crepant transverse resolution is its minimal resolution, whose distinct exceptional components intersect transversely. This standard codimension-two description is independent of any possible special points, which are addressed below. Since a Cohen–Macaulay curve that is generically reduced is reduced, $Z_{ij}$ is reduced everywhere.

Cubic invariance gives an exact arithmetic-genus calculation. Applying the $i$th reflection to $E_j$ and using $E_i^3=E_j^3=0$ yields

$$
E_iE_j^2+aE_i^2E_j=0.
$$

Interchanging the indices gives

$$
E_i^2E_j+bE_iE_j^2=0.
\tag{6}
$$

If $ab\ne1$, both mixed cubic values vanish. If $ab=1$, integrality and positivity give $a=b=1$, and their sum still vanishes. Adjunction on the complete-intersection curve therefore gives

$$
2p_a(Z_{ij})-2=(E_i+E_j)E_iE_j=0,
\qquad \chi(\mathcal O_{Z_{ij}})=0.
\tag{7}
$$

Each normalization component maps nontrivially to an elliptic base, so has genus at least one. The normalization exact sequence gives

$$
0=\chi(\mathcal O_{Z_{ij}})
=\sum_{T\subset Z_{ij}^{\nu}}(1-g(T))
-\operatorname{length}\bigl(\nu_*\mathcal O_{Z_{ij}^{\nu}}/\mathcal O_{Z_{ij}}\bigr).
\tag{8}
$$

Every term on the right is nonpositive. Hence all normalization components are elliptic and the normalization quotient is zero. Thus $Z_{ij}$ is a disjoint union of smooth elliptic curves. Each map from one of these curves to either $C_i$ or $C_j$ is finite étale by Riemann–Hurwitz.

## Normal crossing of the exceptional divisor

No three distinct roots meet. To see this without a classification table, average a positive definite inner product over the finite group and normalize the root vectors to length one. For an edge $ij$, their inner product is

$$
-\frac{\sqrt{a_{ij}a_{ji}}}{2}\le-\frac12.
$$

A triangle would make the squared length of the sum of its three normalized root vectors nonpositive, contrary to positive definiteness and root independence. Since every geometric pair intersection is an edge, a triple intersection is impossible.

Moreover, $Z_{ij}$ cannot meet the ordinary double locus of a nonnormal $E_i$. At such a point the two local branches of $E_i$ each meet the Cartier divisor $E_j$ in a curve through the point. Their union is either singular or nonreduced, contrary to the smooth reduced intersection established in (8). The same applies with $i,j$ interchanged.

Away from the double loci, both surfaces are smooth. Their smooth scheme-theoretic complete intersection means their local defining equations have independent differentials, so they meet transversely. It follows that $\bigcup_iE_i$ has normal crossings, allowing the self-identification of the two branches of a nonnormal quasi-ruled root, and has no point with three local branches. Therefore any rational boundary supported there with every prime coefficient less than one is klt.

## A smooth embedded image curve

Fix a connected component $J$ of the root graph. Choose a strictly positive rational column vector $w$ and put

$$
d=G^{-1}w.
$$

The inverse of $G$ is entrywise nonnegative, so all $d_i$ are positive. A generic rational choice of $w$ makes the coefficients in each block have a unique maximum: the rows of the invertible matrix $G^{-1}$ are distinct. Since $G$ is block diagonal along the graph components, rescale the blocks so that the unique global maximum is attained at some $k\in J$, and then normalize it to one. The effective rational divisor

$$
D=\sum_i d_iE_i
$$

now satisfies

$$
\lfloor D\rfloor=E_k,
\qquad D\ell_i<0\quad\text{for every }i.
\tag{9}
$$

For the sign, (5) and $Gd=w$ give $AE_iD=-w_i<0$, hence $D\ell_i<0$. By (3), $-D$ is relatively ample for $f$.

Set $\Delta=\{D\}=D-E_k$. The previous normal-crossing argument makes $(X,\Delta)$ klt, and

$$
-E_k-(K_X+\Delta)=-D
$$

is $f$-ample. Relative Kawamata–Viehweg vanishing gives

$$
R^1f_*\mathcal O_X(-E_k)=0.
\tag{10}
$$

One usable relative formulation is [Fujino, Theorem 3.3](https://www.math.kyoto-u.ac.jp/~fujino/cano-vani-bessatsu.pdf#page=8); the klt formulation follows by taking a log resolution, including for the normal-crossing self-identifications above.

Since $f_*\mathcal O_X=\mathcal O_Y$, the sequence for $E_k$ now gives a surjection

$$
\mathcal O_Y\longrightarrow f_*\mathcal O_{E_k}.
\tag{11}
$$

The morphism $f|_{E_k}$ is constant on every connected fibre of $p_k$, so it factors as

$$
E_k\xrightarrow{p_k}C_k\xrightarrow{q_k}Y.
$$

The map $q_k$ is finite onto its curve image, and $p_{k*}\mathcal O_{E_k}=\mathcal O_{C_k}$. Thus (11) is $\mathcal O_Y\twoheadrightarrow q_{k*}\mathcal O_{C_k}$, which says that $q_k$ is a closed immersion. The image of this root block is consequently an embedded smooth elliptic curve.

Adjacent roots have the same image because their horizontal intersection maps onto both image curves. Hence all roots in $J$ have this image. Every other intrinsic base map $C_i\to f(E_i)$ in that block is a finite map between smooth elliptic curves, and is therefore étale. The normalization-component cover in the nonnormal case is already étale over $C_i$, so it remains étale over the image.

Distinct graph components have disjoint exceptional supports. Their image curves cannot coincide or meet: over a common image point the fibre would be a union of nonempty disjoint closed curve configurations, contradicting connectedness of the fibres of $f$ and the exact exceptional locus in (3). Applying the preceding construction to each block proves that the image is a disjoint union of smooth elliptic curves.

## Constant transverse type

Let $B$ be one image curve and $b\in B$. Choose a local parameter on $B$ at $b$ and lift it to a holomorphic function $t$ on a neighborhood in $Y$. On each local smooth branch of each exceptional root, the pullback $f^*t$ is a submersion: the intrinsic ruling is smooth on the normalization and its base maps étale to $B$. The same conclusion holds at a node between local branches. Therefore

$$
S_X=\{f^*t=0\}
$$

is a smooth surface near the entire fibre over $b$.

Put $S_Y=\{t=0\}$. Rationality of the singularities of $Y$ gives $R^if_*\mathcal O_X=0$ for $i>0$. Applying this to the divisor sequence shows that $f_*\mathcal O_{S_X}=\mathcal O_{S_Y}$. Thus $S_Y$ is normal. Adjunction and crepancy show that $S_X\to S_Y$ is a crepant surface resolution. Consequently $S_Y$ has a Du Val singularity at $b$, and the resolution is its minimal resolution.

The exceptional graph in these slices is locally constant as $b$ moves along $B$: the component covers and pair-intersection curves are étale over $B$, the rulings are locally trivial, and no three branches meet. Every component is a $\mathbf P^1$ of self-intersection $-2$ in the slice, by adjunction. Thus the ADE type has no enhancement at any point of $B$.

Finally an equisingular family of a fixed Du Val type over a disk is analytically locally trivial. This is the usual equisingular rigidity of ADE surface singularities, equivalently the zero-dimensional equisingular stratum of their miniversal deformation; see the classical simultaneous-resolution discussion in [Wahl, *Simultaneous resolution of rational singularities*](https://www.numdam.org/item/CM_1979__38_1_43_0.pdf). It identifies the threefold germ along $B$ with the product of that ADE surface germ and a disk. Finite diagram monodromy around the elliptic curve is allowed; there is no ramification or dissident point.

Since $X$ is smooth and $f$ is an isomorphism away from the exceptional image, there are no other singular points of $Y$. This proves the geometric assertions.

## Consequence for a connected root component

If the graph is connected, $Y$ is smooth away from one smooth elliptic curve and has a uniform ADE singularity along that curve. This is exactly the genus-one case in [Markman, §6.3, Lemma 6.3 and footnote 9](https://arxiv.org/pdf/0807.3502v4#page=37). The cited footnote gives surjectivity of $\operatorname{Def}(X)\to\operatorname{Def}(Y)$ in this scope. Combined with [the natural smoothing-component theorem](finite-small-wilson-smoothing-component.md), every smoothing lifts after finite base change to a smooth deformation of $X$, proving (2) for all sufficiently small smoothings.

For a connected block $J$ in a disconnected graph, average an ample class only over the subgroup generated by that block. It pairs to zero with its root fibres and positively with every root fibre outside the block, since the cross pairings are zero. The same local cone argument as for (1) gives a projective partial contraction with exceptional locus exactly $\bigcup_{i\in J}E_i$. Its target is smooth away from its single elliptic image curve, so the preceding all-smoothing conclusion applies to that partial contraction as well.

The source checked here states the deformation conclusion for a single curve. For the simultaneous target with several disjoint elliptic curves, the geometry now satisfies the corresponding local uniformity everywhere, but a global multi-curve surjectivity argument is not supplied here. One must either extend that deformation theorem with a proof or cite a result in precisely that scope; local product structure alone is not used to infer equality of global deformation components.

## Effect on the terminal reduction

The connected finite-small contraction cannot provide a Picard-rank exit by choosing a different smoothing component: every smoothing keeps the source Hodge numbers. In particular, the central identities

$$
h^{1,1}(X)=ih^{1,1}(Y)+r,\qquad
h^{2,1}(X)=ih^{2,1}(Y)+r
$$

do not become a subtraction of $r,r$ on any smooth fibre in this connected case. The same obstruction holds for contracting one connected root block at a time from a smooth source.

This strengthens the elliptic part of the terminal class in [positive-genus-rank-reduction.md](positive-genus-rank-reduction.md). It does not bound the number or ranks of its elliptic root blocks, handle a root-free terminal model, or prove that a big Wilson group can be made small on one common model. In the disconnected simultaneous case, the additional-component issue is now a global deformation question rather than an unexcluded local singularity enhancement.

## Follow-up

The [global disconnected extension](finite-small-wilson-deformation-neutrality.md) now removes the connectedness restriction from the all-smoothing conclusion. A root-local-system Gysin calculation and a filtered transverse-deformation calculation bound the full tangent dimension by the dimension of the existing natural component, making the entire target deformation germ smooth and irreducible. All sufficiently small smoothings of the simultaneous contraction preserve both source Hodge numbers.

## Further continuation

This geometry also supports the [full finite-small Chern budget](finite-small-wilson-chern-budget.md), including diagram monodromy and nonnormal roots. The root rank is at most $4c_2H/3$ for integral ample $H$, or $4c_2H/9$ for very ample $H$. The [generic-root-free theorem](generic-root-free-representative.md) separately removes all actual positive-genus SQM-conic roots at a very general deformation representative, without lowering its Picard rank.
