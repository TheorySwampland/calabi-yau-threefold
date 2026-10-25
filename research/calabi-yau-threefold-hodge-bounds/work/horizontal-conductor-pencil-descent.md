# Horizontal conductor descent of a surface pencil

Date: 2026-10-25. Status: new general descent theorem, pending separate mathematical review. On an integral projective $S_2$ surface with $H^1(\mathcal O)=0$, a morphism from the normalization to a smooth curve descends if and only if it descends in the actual local ring at every horizontal conductor curve. Vertical conductor and isolated points then add no obstruction. The local condition retains the conductor's nilpotent structure; equality only on reduced branches is insufficient in general. The theorem is independent of an involution or an anti-divisor.

## Result

Let $Z$ be an integral projective surface over $\mathbf C$ satisfying $S_2$, let

$$
\nu:\overline Z\longrightarrow Z
\tag{1}
$$

be its finite normalization, and assume

$$
H^1(Z,\mathcal O_Z)=0.
\tag{2}
$$

Let $f:\overline Z\to B$ be a nonconstant morphism to a smooth connected projective curve. A nonnormal curve $\Gamma\subset Z$ is called horizontal if some curve in $\nu^{-1}\Gamma$ dominates $B$ under $f$. Write $\eta_\Gamma$ for its generic point and identify the function fields of $Z$ and $\overline Z$.

Then the following conditions are equivalent:

* There is a morphism $f_Z:Z\to B$ with $f=f_Z\nu$.
* At every horizontal nonnormal curve, the actual local-ring inclusion holds:

$$
\boxed{f^*\mathbf C(B)\subset\mathcal O_{Z,\eta_\Gamma}.}
\tag{3}
$$

The descended morphism is unique. If $f$ has connected fibres, then

$$
\boxed{(f_Z)_*\mathcal O_Z=\mathcal O_B,\qquad B\simeq\mathbf P^1.}
\tag{4}
$$

No condition is imposed in (3) on a curve whose entire normalization inverse image has finite image in $B$. In particular this contains [vertical conductor descent](vertical-conductor-pencil-descent.md#scheme-theoretic-conductor-descent) as the case with no horizontal conductor.

The proof actually uses the two conditions

$$
\mathcal Q:=\nu_*\mathcal O_{\overline Z}/\mathcal O_Z
\text{ has no nonzero zero-dimensional subsheaf},
\qquad H^0(Z,\mathcal Q)=0.
\tag{5}
$$

The assumptions on $Z$ imply both. Thus the same descent conclusion applies whenever (5) is supplied directly.

## Purity and the global quotient

The normalization sequence is

$$
0\longrightarrow\mathcal O_Z
\longrightarrow\nu_*\mathcal O_{\overline Z}
\longrightarrow\mathcal Q\longrightarrow0.
\tag{6}
$$

Both integral projective surfaces have only constant global regular functions. The first map on global sections is therefore the identity on $\mathbf C$. Equation (2) and the cohomology sequence give

$$
\boxed{H^0(Z,\mathcal Q)=0.}
\tag{7}
$$

The support of $\mathcal Q$ has dimension at most one because normalization is birational. At a closed point $z\in Z$, the ring $A=\mathcal O_{Z,z}$ has depth two by $S_2$. The finite semilocal normalization algebra has depth two as an $A$-module. Indeed an $A$-system of parameters is a system of parameters in every two-dimensional normal local ring above $z$, and those rings are Cohen–Macaulay. The depth lemma applied to (6) gives

$$
\operatorname{depth}_{\mathcal O_{Z,z}}\mathcal Q_z\ge1
\quad\text{whenever }\mathcal Q_z\ne0.
\tag{8}
$$

The exact depth inequality is [Stacks Project, Lemma 10.72.6](https://stacks.math.columbia.edu/tag/00LX). In particular $\mathcal Q$ has no associated closed point and no nonzero zero-dimensional subsheaf. If nonzero, it is pure of dimension one.

Consequently, a section of $\mathcal Q$ on an open set which vanishes at the generic points of every support curve there is zero. More generally, if it vanishes generically on all support curves except a specified union $K$, then its restriction outside $K$ is zero. This is the step that removes possible defects concentrated at finitely many points; no normality of $Z$ is substituted for $S_2$.

## Affine neighbourhood and extension by zero

Let $K_v$ be the union of the nonnormal curves which are not horizontal. Its inverse image under $\nu$ has finite image under $f$:

$$
A_v=f(\nu^{-1}K_v)\subset B
\quad\text{is finite}.
\tag{9}
$$

Every one-dimensional component of that inverse image is vertical by definition, and any zero-dimensional part also has finite image.

Fix an arbitrary closed point $z\in Z$. Since $\nu$ is finite, the set $f(\nu^{-1}z)$ is finite. Choose a nonempty affine open $B^\circ\subset B$ containing

$$
A_v\cup f(\nu^{-1}z).
\tag{10}
$$

Such an open exists by removing a point outside this finite set. Put

$$
U=Z\setminus\nu\bigl(f^{-1}(B\setminus B^\circ)\bigr).
\tag{11}
$$

The removed set is closed, and (10) gives

$$
z\in U,\qquad K_v\subset U,\qquad
\nu^{-1}U\subset f^{-1}(B^\circ).
\tag{12}
$$

The last inclusion need not be equality: different normalization points over one closed point could initially have different images in $B$. The argument does not assume that they already agree.

For $u\in\Gamma(B^\circ,\mathcal O_B)$, its pullback is regular on $\nu^{-1}U$. Let

$$
q(u)\in\Gamma(U,\mathcal Q)
\tag{13}
$$

be its image through (6). At a horizontal support curve, hypothesis (3) says precisely that this image vanishes at its generic point. Purity from (8) therefore gives

$$
q(u)|_{U\setminus K_v}=0.
\tag{14}
$$

Because the whole closed set $K_v$ lies inside $U$, the section in (13) glues with zero on $Z\setminus K_v$ to a global section of $\mathcal Q$. Equation (7) makes that global section zero. Thus $q(u)=0$, and (6) gives a unique regular function

$$
\widetilde u\in\Gamma(U,\mathcal O_Z)
\quad\text{with}\quad
\nu^*\widetilde u=f^*u.
\tag{15}
$$

Uniqueness and the injectivity in (6) preserve addition, multiplication, and the unit. Therefore $u\mapsto\widetilde u$ defines a morphism $U\to B^\circ$ whose pullback is $f|_{\nu^{-1}U}$.

As $z$ varies, the opens (11) cover $Z$. The descended maps agree on overlaps because their pullbacks through the dominant finite map $\nu$ agree; equivalently, they agree on a dense open set and the target is separated. They glue to the required $f_Z:Z\to B$.

This proof requires no finite list of additional bad points along the horizontal conductor. The varying affine neighbourhood in (10) deals with every closed point, while purity deals with every generically vanishing local quotient section.

## Necessity and the base curve

If $f=f_Z\nu$, the image of the generic point of a horizontal curve under $f_Z$ is the generic point of $B$. The morphism's map on local rings is therefore

$$
\mathbf C(B)=\mathcal O_{B,\eta_B}
\longrightarrow\mathcal O_{Z,\eta_\Gamma},
\tag{16}
$$

which is (3). Thus the local condition is necessary as well as sufficient.

The condition also rules out a mixture of horizontal and vertical normalization branches above the same generic conductor curve. If one branch mapped to a point $b\in B$, choose a rational function on $B$ having a pole at $b$. Its pullback has negative valuation along that branch and cannot lie in $\mathcal O_{Z,\eta_\Gamma}$ or its normalization. Hence (3) cannot hold when such a vertical branch accompanies a horizontal one.

If $f$ has connected fibres, properness and normality give $f_*\mathcal O_{\overline Z}=\mathcal O_B$. The descended morphism supplies inclusions

$$
\mathcal O_B
\subset (f_Z)_*\mathcal O_Z
\subset f_*\mathcal O_{\overline Z}
=\mathcal O_B.
\tag{17}
$$

Thus its structure-sheaf pushforward is $\mathcal O_B$. The Leray edge map injects $H^1(B,\mathcal O_B)$ into $H^1(Z,\mathcal O_Z)=0$, proving (4).

## The actual generic conductor test

Condition (3) is a finite conductor-algebra condition, not a statement only about reduced branch values. At the generic point of a horizontal curve put

$$
A_\Gamma=\mathcal O_{Z,\eta_\Gamma},
\qquad
R_\Gamma=(\nu_*\mathcal O_{\overline Z})_{\eta_\Gamma},
\qquad
I_\Gamma=\operatorname{Ann}_{A_\Gamma}(R_\Gamma/A_\Gamma).
\tag{18}
$$

The conductor $I_\Gamma$ is an ideal in both rings. Directly from its definition,

$$
A_\Gamma
=R_\Gamma\times_{R_\Gamma/I_\Gamma}(A_\Gamma/I_\Gamma).
\tag{19}
$$

Indeed, an element of $R_\Gamma$ whose residue lies in $A_\Gamma/I_\Gamma$ differs from an element of $A_\Gamma$ by an element of the common ideal $I_\Gamma\subset A_\Gamma$.

If all normalization branches above $\Gamma$ are horizontal, every element of $f^*\mathbf C(B)$ is regular in $R_\Gamma$. Equation (3) is therefore equivalent to

$$
\boxed{
f^*\mathbf C(B)\bmod I_\Gamma
\subset
A_\Gamma/I_\Gamma
\ \subset R_\Gamma/I_\Gamma.
}
\tag{20}
$$

These finite local algebras retain every transverse jet through the actual conductor order.

If $B=\mathbf P^1$, choose any rational coordinate $t$. At a horizontal curve, (3) is equivalent simply to $f^*t\in A_\Gamma$. Its residue is nonconstant, since its image on a horizontal normalization branch is nonconstant. Hence every nonzero polynomial in that residue is nonzero, all required denominators are units in $A_\Gamma$, and membership of $t$ implies membership of every rational function of $t$.

If $I_\Gamma$ is radical in $R_\Gamma$, then

$$
A_\Gamma/I_\Gamma=\mathbf C(\Gamma),
\qquad
R_\Gamma/I_\Gamma=\prod_j K_j
\tag{21}
$$

for the finite residue extensions of the branches. In this reduced-conductor case, (20) asks that the branch maps to $B$ arise from one rational map $\Gamma\dashrightarrow B$, with the displayed residue-field embeddings. For a split ordinary double curve this is equality of the two branch maps. For a nonsplit double curve it includes the actual residue-field descent.

Reduced support alone does not suffice without the radical hypothesis. For example, in the transverse cusp algebra

$$
A=K[[s^2,s^3]]\subset R=K[[s]],
\qquad K=\mathbf C(t),
\qquad I=(s^2),
\tag{22}
$$

the horizontal coordinate $t+s$ has reduced residue $t$ but is not in $A$. It fails exactly the first-jet condition in (20). This is a local algebra illustration, not a Calabi–Yau realization.

## Consequence for an integral Cartier section

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $H$ be integral nef and big, and suppose $Z\in|H|$ is integral. As a Cartier divisor in a smooth threefold, $Z$ is Cohen–Macaulay and satisfies $S_2$. The exact sequence

$$
0\longrightarrow\mathcal O_X(-H)
\longrightarrow\mathcal O_X
\longrightarrow\mathcal O_Z
\longrightarrow0
\tag{23}
$$

and nef-big vanishing, Serre duality, and strictness give $H^1(Z,\mathcal O_Z)=0$.

Suppose an actual connected-fibre pencil

$$
p:T\longrightarrow B
\tag{24}
$$

is given on a smooth resolution $\sigma:T\to\overline Z$ of its normalization. Assume every $\sigma$-exceptional curve is vertical. Then the proper graph of $(\sigma,p)$ descends $p$ to a morphism $f:\overline Z\to B$: its projection to the normal surface $\overline Z$ is finite and birational because each connected exceptional fibre maps to one point. Moreover $f_*\mathcal O_{\overline Z}=\mathcal O_B$.

If the generic conductor test (3), or equivalently (20), holds, the theorem gives a morphism

$$
f_Z:Z\longrightarrow\mathbf P^1.
\tag{25}
$$

Its pencil is the actual invertible sheaf $A=f_Z^*\mathcal O_{\mathbf P^1}(1)$, generated by two sections on the whole singular surface. Let $N=(\nu\sigma)^*(H|_Z)$, and let $F$ be a smooth general fibre of (24), with $NF=e$. A general fibre on $Z$ has the same polarization degree $e$, by finite birational pushforward and projection formula.

The general fibre on $Z$ can meet the horizontal nonnormal locus and need not be smooth. This does not prevent the ambient elementary-transform construction. Its defining section is a nonzero divisor on the integral Cartier surface, so the fibre is a codimension-two local complete intersection in $X$. The kernel

$$
0\longrightarrow\mathcal E
\longrightarrow\mathcal O_X^2
\longrightarrow i_*A\longrightarrow0
\tag{26}
$$

is locally free of rank two, with $c_1(\mathcal E)=-H$ and $c_2(\mathcal E)$ equal to the effective fibre cycle. Locally one generating coefficient of $A$ is a unit modulo the Cartier equation, giving the same free kernel basis as in [the singular Cartier pencil lemma](canonical-section-pencil-descent.md#the-pencil-lemma-for-a-singular-cartier-section). Neither this basis nor the Chern-cycle calculation requires a smooth fibre.

Consequently the accepted nef-big pencil argument applies with

$$
\boxed{
e<\sqrt{H^3}-1
\quad\Longrightarrow\quad
\text{a nonzero integral nonbig movable divisor on }X,
}
\tag{27}
$$

and the accepted movable-realization and semiampleness input gives a fibred smooth flop model. In a nonfibred minimum-selector branch, any such normalization pencil must therefore fail one of the actual hypotheses: exceptional verticality, horizontal generic descent, or the short-degree inequality. The theorem does not construct the normalization pencil itself.

## A positive-genus obstruction

Suppose $f:\overline Z\to B$ has connected fibres and $g(B)>0$. Then at least one horizontal conductor curve fails (3); otherwise (4) would force $B\simeq\mathbf P^1$. In particular, the obstruction cannot be confined to vertical conductor or isolated points.

Every normalized horizontal conductor curve $A$ carrying a degree-$d$ map to $B$ satisfies the characteristic-zero Riemann–Hurwitz inequality

$$
2g(A)-2\ge d(2g(B)-2).
\tag{28}
$$

Thus it is nonrational when $g(B)>0$. If every normalized conductor curve is rational, no positive-genus connected pencil exists on $\overline Z$. The same conclusion holds for a pencil on a resolution when its exceptional curves are all vertical; rational exceptional curves are automatically vertical for a map to a positive-genus curve.

This applies in particular to an Albanese pencil once it is an actual morphism to a curve and descends through the resolution. It does not assert that an irregular surface has an Albanese pencil rather than a two-dimensional Albanese image.

## Remaining scope

This is a general codimension-one criterion for scheme-theoretic descent. It proves that actual generic horizontal compatibility is sufficient; it does not derive that compatibility from a conductor degree bound, equality on reduced support, or a numerical polarization identity. In the nonreduced-conductor case the transverse conditions in (20) remain substantive.

The Cartier-section consequence retains the actual normalization pencil, exceptional verticality, and degree hypotheses. It neither asserts that a general minimum section is nonnormal nor creates a new unresolved requirement in a branch where normal Du Val sections are already established. No unrestricted Hodge bound follows from this theorem alone.
