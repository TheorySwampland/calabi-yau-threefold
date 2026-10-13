# Smoothing criterion for a normal star

Date: 2026-10-14. Status: new deduction, pending independent review. The actual flop, surface morphism, and simultaneous contraction in [normal-star-reduction.md](normal-star-reduction.md) are accepted input.

## Result

Use the normal-star notation

$$
X\dashrightarrow X^+\xrightarrow{g}Y,
\qquad \operatorname{Exc}(g)=F_1\sqcup\cdots\sqcup F_p,
\qquad p\ge2,
$$

where $F_i=E_i^+$ is a normal Du Val del Pezzo surface of degree $4$, $8$, or $9$. Each $F_i$ has one-dimensional ambient numerical curve space, and $Y$ is projective, canonical, and $\mathbf Q$-factorial.

**Theorem.** The target $Y$ has a projective smoothing to a smooth strict Calabi–Yau threefold if and only if no $F_i$ has degree nine. In the smoothable case the smoothing $Y_t$ satisfies

$$
\boxed{\rho(Y_t)=\rho(X)-p.}
\tag{1}
$$

In particular, there are two smoothable cases in the normal-star table:

* $m=2$: every $F_i$ has degree eight and is either $\mathbf P^1\times\mathbf P^1$ or a quadric cone.
* $m=1$ and every ruling degree $q_i=2$: every $F_i$ has degree four.

If $m=4$, every $F_i$ is $\mathbf P^2$, and $Y$ is not smoothable. If $m=1$ and at least one $q_i=1$, the resulting $\mathbf P^2$ likewise prevents any smoothing of $Y$.

For a nonzero nef Cartier divisor $D$ on $X$ satisfying $D|_{E_i}\equiv0$, the smoothable case transports $D$ to a nef divisor of the same numerical dimension and Chern pairing on a very general $Y_t$. If every positive multiple of $D$ has no section, the transported divisor has the same property. Thus the smoothable branches give a genuine decrease of Picard rank with the residual divisor retained. The rigid branch does not give that decrease within the smooth category.

## Excluding the degree-eight Hirzebruch surface

The degree-eight normal rational Du Val del Pezzo surfaces are $\mathbf P^1\times\mathbf P^1$, the Hirzebruch surface $\mathbb F_1$, and the quadric cone. The additional star geometry excludes $\mathbb F_1$.

Fix an original incident surface $E=E_i$ with transformed degree eight. The normal-star table gives $m=2$, $q_i=1$, and $K_E^2=6$. Let $f$ be a whole general ruling fiber and $T=E_j|_E$ for another incident prime. The established surface-incidence calculation gives

$$
f\equiv-\frac12(K_E+T)
\quad\text{in }N^1(E)_{\mathbf Q}.
\tag{2}
$$

The actual birational surface morphism $\phi:E\to F_i$ contracts the support of $T$. Suppose $F_i\simeq\mathbb F_1$. Since this target is smooth, numerical pushforward of divisors is defined and compatible with intersection against pullbacks. Pushing (2) forward gives

$$
\phi_*f\equiv-\frac12K_{\mathbb F_1}.
\tag{3}
$$

The left side is an integral divisor. Its intersection with the negative section $s$ is therefore integral, while the right side has intersection $(-K_{\mathbb F_1})s/2=1/2$. This contradiction excludes $\mathbb F_1$. No smoothness of the original $E$ or ordinary-flop assumption enters this argument.

## Smoothing when no plane occurs

The common integer $m$ makes the cases with no degree-nine surface homogeneous: all transformed surfaces have degree four, or all have degree eight.

If every degree is four, the filtered anticanonical-ring argument in [paired-delpezzo-smoothing.md](paired-delpezzo-smoothing.md) shows that every contracted germ is an isolated canonical complete intersection of two equations, with embedding dimension five. It is therefore not an ordinary double point. [Gross, *Deforming Calabi–Yau Threefolds*, Theorem 3.8](https://arxiv.org/pdf/alg-geom/9506022#page=28) smooths all these points simultaneously. This theorem does not require primitivity.

If every degree is eight, the preceding argument leaves only the smooth quadric or the quadric cone. Contracting any one $F_i$ first is primitive and gives the same germ at its image as the simultaneous contraction, since the other surfaces are disjoint. The local proof of [Gross, Theorem 5.8, pp. 43–45](https://arxiv.org/pdf/alg-geom/9506022#page=43) proves that either contracted germ is good in the precise sense of Definition 4.2: its blowup deformation space is smooth, its map into the germ deformation space is an immersion, and its image lies in a smoothing component. For the singular quadric, Gross deforms the exceptional surface and its neighborhood to the smooth-quadric case; he does not identify the original germ with the nonisolated anticanonical cone of the singular surface. Since the simultaneous target $Y$ is already $\mathbf Q$-factorial, [Gross, Theorem 4.3](https://arxiv.org/pdf/alg-geom/9506022#page=32) now supplies a global smoothing of all points.

This uses the local conclusion inside the proof of Theorem 5.8 and the simultaneous theorem 4.3. It does not infer simultaneous smoothability merely from a primitive factorization. The previously established full-support obstruction for a paired smooth degree-eight surface does not recur here: the two rulings have the same class in the ambient threefold because its restriction rank is one. Gross's theorem supplies the sufficiency needed in this setting.

Rational singularities give $H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0$. An ample line bundle extends over a sufficiently small smoothing disk and remains relatively ample. The smoothing can consequently be chosen projective, with smooth strict Calabi–Yau fibers.

## Rigidity of a contracted plane

A normal Du Val del Pezzo surface of degree nine is $\mathbf P^2$. In a smooth Calabi–Yau threefold its normal bundle is $\mathcal O_{\mathbf P^2}(-3)$ by adjunction. Its analytic neighborhood is the neighborhood of the zero section of that line bundle.

For completeness, the neighborhood assertion follows from the same formal principle used in [Gross, Proposition 5.4](https://arxiv.org/pdf/alg-geom/9506022#page=40). All the relevant line-bundle $H^1$ groups vanish on $\mathbf P^2$, and

$$
H^1\bigl(\mathbf P^2,T_{\mathbf P^2}(3n)\bigr)=0
\qquad(n\ge1)
$$

follows from the twisted Euler sequence and $H^2(\mathcal O_{\mathbf P^2}(3n))=0$. These vanishings identify the formal neighborhood with the normal bundle; negativity and Grauert's formal principle give the analytic identification. Uniqueness of the analytic contraction then gives

$$
(Y,g(F_i))\simeq
\operatorname{Spec}\!\bigoplus_{n\ge0}
H^0(\mathbf P^2,\mathcal O(3n))
\simeq\mathbf C^3/\tfrac13(1,1,1).
\tag{4}
$$

This isolated quotient singularity is infinitesimally rigid by [Schlessinger, *Rigidity of quotient singularities*, Inventiones 14 (1971), 17–26](https://doi.org/10.1007/BF01418741); the precise degree-nine conclusion is also stated in Gross §5.5. Its local deformation functor has no smoothing direction. Restricting any deformation of the projective $Y$ to this germ leaves a singular germ in every sufficiently small fiber. Hence a single contracted plane prevents a global smoothing, independently of the other contracted points or any relations among their local classes.

Flops supported away from this point preserve its analytic germ and cannot remove this obstruction. A proposed flop meeting the point, or meeting its exceptional plane on a resolution, must change the contraction problem and needs a separate construction. No automatic such replacement is supplied by the normal-star theorem.

## Picard rank after smoothing

Here is a direct argument for (1) which does not assume that a non-complete-intersection Milnor fiber has zero second homology.

Every $F_i$ is rational with $H_1(F_i,\mathbf Q)=H_3(F_i,\mathbf Q)=0$ and $H_4(F_i,\mathbf Q)=\mathbf Q$. Their ambient curve-image ranks are one and their rays are independent. The collapse exact sequences therefore give

$$
b_2(Y)=b_2(X^+)-p,
\qquad b_4(Y)=b_4(X^+)-p=b_2(Y).
\tag{5}
$$

For the fourth-homology assertion, the exceptional surface classes are independent: intersecting a relation with squares of divisor classes supported numerically on the individual exceptional rays detects each coefficient, or use their nonzero self-intersections and pairwise disjointness.

Every local Milnor fiber is a smooth Stein threefold and has the homotopy type of a CW complex of real dimension at most three. Thus its fourth homology vanishes. The collapse sequence for a smoothing gives an injection

$$
H_4(Y_t,\mathbf Q)\hookrightarrow H_4(Y,\mathbf Q).
$$

On the other hand, the $\rho(Y)=\rho(X)-p$ independent line bundles downstairs extend because $H^2(\mathcal O_Y)=0$; their classes remain independent. Hence

$$
\rho(Y)\le b_2(Y_t)=b_4(Y_t)\le b_4(Y)=\rho(Y),
$$

proving (1). The contraction and the preceding $D$-trivial flop satisfy every hypothesis of [chern-null-smoothing-transport.md](chern-null-smoothing-transport.md), which supplies integral descent, extension, very general nefness, preservation of numerical dimension, and preservation of noneffectivity.

## An actual rigid star with a Chern-null class

The rigid alternative is realized by a projective normal star. It is also compatible with Chern-null nefness, although the class in this example is semiample.

Let $A=E_\zeta^3$, with scalar multiplication by a primitive cube root of unity, and let $Z$ be the crepant resolution of $A/\langle\zeta\rangle$. It is a smooth strict projective Calabi–Yau threefold with Hodge pair $(36,0)$ and twenty-seven exceptional planes $B_{ijk}$. Write $l_{ijk}$ for a line in $B_{ijk}$. The coordinate elliptic curves give twenty-seven disjoint rational curves $A^h_{jk}$ on $Z$. Their primary construction, their $(-1,-1)$ normal bundles, and the projective contraction of all twenty-seven curves to nodes are given in [Filippini–Garbagnati, *A rigid Calabi–Yau 3-fold*, §1, Proposition 3.3, and §4.2](https://arxiv.org/pdf/1102.1854).

Fix $C=A^1_{jk}$. It meets precisely the three planes $B_{ijk}$, $i=1,2,3$, once each. This curve is an extremal ray of the relative cone of the twenty-seven-node contraction. Indeed, the curve-class formula from the same paper is

$$
3A^1_{jk}=f_1-\sum_i l_{ijk},
\tag{6}
$$

with cyclic counterparts for the other two coordinate directions; the $f_h$ and $l_{ijk}$ are linearly independent. A positive expression for $C$ in terms of the other twenty-six curves would, by the $f_h$ coefficients, use only the first coordinate direction. The coefficient of a line $l_{ijk}$ belonging to this fixed pair $(j,k)$ then gives an immediate contradiction. Relative basepoint-freeness factors the existing projective contraction through the contraction of this one ray. Its ordinary flop is therefore projective.

Let $X$ be the result of that flop. The three planes become surfaces $E_i\simeq\mathbb F_1$, all containing the flopped curve $S$ as their negative section. Pairwise intersections are exactly $S$. Let $r_i$ denote their ruling-fiber classes. They satisfy

$$
E_i r_i=-2,\qquad E_i r_j=1\ (i\ne j),\qquad E_iS=-1.
\tag{7}
$$

To check the missing global contraction condition, use the elliptic fibration to $B=E_\zeta^2/\langle\zeta\rangle$. Before the flop, the fiber at the selected fixed base point is $C$ together with the three planes; afterwards it is the union of the three $E_i$. All curves in this fiber lie in the cone generated by $S,r_1,r_2,r_3$, and all vertical curves in other fibers pair to zero with every $E_i$.

Each $r_i$ is extremal in the relative cone over $B$. In a purported expression of $r_i$ by the other generators and classes from other fibers, pairing with $E_1+E_2+E_3$ forces the coefficient of $S$ to vanish, while pairing with $E_i$ then gives a negative number on the left and a nonnegative number on the right. The same argument applies to limits of effective vertical classes. The relative cone and contraction theorem for the klt pair $(X,\epsilon E_i)$ gives a primitive divisorial contraction of $r_i$. Its exceptional locus is exactly $E_i$, because a curve with negative intersection against $E_i$ lies on $E_i$; the restriction is its ruling. Its target is projective over the projective base $B$, and hence projective absolutely. The relative Picard number of this morphism is one, so it is also an absolute extremal contraction. Thus these are actual primitive type-III rays.

The reverse small flop is precisely a normal star with $p=3$, $m=1$, and $q_i=1$. Its reduction contracts the three planes and produces three rigid quotient points. Its canonical target is not smoothable.

Finally choose an ample Cartier divisor $H$ on $B$ and pull it back to $Z$. The paper's §1.4 computes

$$
c_2(Z)=2\sum_{i,j,k}l_{ijk}.
$$

Since all planes map to points of $B$, this pullback has $c_2D=0$ and numerical dimension two. The selected curve is also vertical, so the flop is $D$-trivial; the resulting divisor on $X$ remains nef, Chern-null, and trivial on all three incident $\mathbb F_1$ surfaces. It is semiample because it still defines the map to $B$.

This example has Picard rank $36$ and does not satisfy the residual noneffectivity hypothesis. It proves that neither normal-star geometry nor Chern-null nefness alone removes the rigid branch. Whether the additional existence of a nef divisor with no effective positive multiple excludes every rigid star is not established here. Assuming such an exclusion would reintroduce the unresolved nonvanishing problem into the induction.
