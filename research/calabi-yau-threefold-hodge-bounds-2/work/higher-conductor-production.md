# A three-generator conductor and a point contraction

Date: 2026-10-28. Starting state: `b151f8f`. Status: new actual source contraction in a specified three-generator incidence sector, pending separate mathematical review. The construction produces a nef-big Cartier divisor and forces a nonempty divisorial contraction to points, away from the conductor. It excludes this sector in Picard rank one. Rank-jumping incidence, lower-dimensional defects, and an absolute Hodge bound remain open.

## Source and incidence condition

Let $X$ be a smooth strict projective Calabi–Yau threefold with actual minimum integral nef-big movable-volume selector $H$. Retain

$$
V=H^3\ge730,\qquad c=c_2(X)H,\qquad
0\le c\le2V,\qquad |H|\text{ free},
\qquad r=h^0(H)=\frac{2V+c}{12}.
\tag{1}
$$

Use the actual section-ring normalization

$$
R=\bigoplus_{m\ge0}H^0(X,mH),\qquad
T=\mathbf C[R_1],\qquad Q=R/T,
\tag{2}
$$

and suppose that the primitive quadratic ring-generator count is $g=3$. The established [linear presentation theorem](quadratic-generator-production.md#the-actual-normalization-module-has-a-linear-presentation) gives

$$
P(-3)^h\xrightarrow{M}P(-2)^3\longrightarrow Q\longrightarrow0,
\qquad P=\operatorname{Sym}R_1.
\tag{3}
$$

The full degree-one image is $C=\operatorname{Proj}T$, with normalization $Y=\operatorname{Proj}R$. Assume either that $H$ is ample, or that $f:X\to Y$ is small and $Y$ has isolated terminal Gorenstein singularities. The latter is the established high-volume residual ample model.

For $[\lambda]\in\mathbf P^2$, collect the coefficients in the ambient coordinates $x$ of $\lambda M(x)$. This defines

$$
\phi:\mathcal O_{\mathbf P^2}^r\longrightarrow
\mathcal O_{\mathbf P^2}(1)^h.
\tag{4}
$$

The additional condition of this note is that $\phi$ has **constant kernel rank one on all of $\mathbf P^2$**, and that the incidence has surface image in $C$. This is a condition on the actual normalization module. It is not asserted for every three-generator defect.

## Result

**Theorem.** Under these hypotheses, there are an $H$-trivial smooth flop model $X^+$, an effective integral nef-big Cartier divisor $D$ on it, and a projective crepant birational morphism

$$
\beta:X^+\longrightarrow W
\tag{5}
$$

defined by a positive multiple of $D$, with the following properties.

The divisorial exceptional locus is nonempty. Every contracted prime divisor maps to a point and is disjoint from $D$. Thus (5) simultaneously contracts actual source divisors away from the conductor. The target is normal Gorenstein canonical with $K_W\simeq\mathcal O_W$.

There is an integer $d\ge3$ such that, writing $H^+$ for the transform of $H$,

$$
\boxed{
(H^+)^2D=2d^2,\qquad
H^+D^2=4d(d-2),\qquad
D^3=8(d-2)^2,
}
\tag{6}
$$

and

$$
\boxed{c_2(X^+)D=8d^2+4d-16.}
\tag{7}
$$

In particular, this constant-rank incidence sector is impossible when $\rho(X)=1$. No bound on $d$, no decrease of the original integral minimum volume, and no boundedness of the contracted target is concluded at higher Picard rank.

## The actual support is a projective plane

Let $K=\ker\phi$. It is a line subbundle of $\mathcal O^r$, so

$$
K\simeq\mathcal O_{\mathbf P^2}(-d),\qquad d\ge0.
$$

The entire projectivized defect incidence is

$$
\mathcal I=\mathbf P_{\rm sub}(K)\simeq\mathbf P^2.
\tag{8}
$$

Its first projection is given by a generated subsystem of $\mathcal O_{\mathbf P^2}(d)$. The surface-image hypothesis makes $d>0$. This projection is finite: a positive-dimensional fibre would contain a curve of degree zero against the ample $\mathcal O(d)$.

On the other hand, a fibre over an ambient point is the projective space of one-dimensional quotients of $\widetilde Q(2)$ at that point. Finiteness makes every nonempty such fibre a single $\mathbf P^0$. Thus $\widetilde Q(2)$ is locally cyclic along its support. The projectivization of a cyclic module is the closed subscheme defined by its annihilator, so the first projection in (8) is a closed immersion. In particular,

$$
\boxed{Z\simeq\mathbf P^2,\qquad
\mathcal O_Z(1)=\mathcal O_{\mathbf P^2}(d).}
\tag{9}
$$

The second projection of (8) is the identity on the parameter plane. Its tautological quotient therefore gives the actual sheaf and annihilator

$$
\boxed{
\widetilde Q\simeq i_*\mathcal O_{\mathbf P^2}(1-2d),
\qquad \operatorname{Ann}(\widetilde Q)=\mathcal I_Z.
}
\tag{10}
$$

This identifies the conductor scheme directly; no reflexive-hull replacement is made.

The ambient subsystem in (9) need not initially be assumed complete. It has dimension at most $h^0(\mathbf P^2,\mathcal O(d))$. Atomicity on a source prime dominating $Z$ gives

$$
r\le h^0(\mathbf P^2,\mathcal O(d))+1.
\tag{11}
$$

Since $r\ge122$, this excludes $d=1,2$; in fact it gives $d\ge15$. Only $d\ge3$ is needed below.

## A Gorenstein double conductor and its Cartier model

The annihilator in (10) is the conductor ideal of the finite normalization. Its actual inverse conductor scheme $D_Y\subset Y$ is finite flat of degree two over $Z$, with

$$
\pi_*\mathcal O_{D_Y}
\simeq\mathcal O_{\mathbf P^2}
\oplus\mathcal O_{\mathbf P^2}(1-2d).
\tag{12}
$$

Indeed, its quotient by the unit summand is the line bundle in (10), so it is locally free of rank two, and normalized trace splits it. Its algebra multiplication is a section of $\mathcal O_{\mathbf P^2}(4d-2)$. The scheme can be singular, reducible, or nonreduced.

Finite double-cover duality gives

$$
\boxed{\omega_{D_Y}\simeq\pi^*\mathcal O_{\mathbf P^2}(2d-4).}
\tag{13}
$$

This line bundle is ample because $d\ge3$.

If $Y=X$ is smooth, the Gorenstein Cohen–Macaulay codimension-one scheme $D_Y$ is Cartier. In the small-model case, apply the established [Cartierization construction](conductor-model-production.md#cartierization-on-the-small-ample-model). Its hypotheses hold because (12) makes $D_Y$ Gorenstein of pure codimension one. It produces

$$
\gamma:Y_D\longrightarrow Y,
\qquad D'\subset Y_D,
\qquad D'\simeq D_Y,
\tag{14}
$$

where $\gamma$ is small and crepant, $Y_D$ is terminal Gorenstein, and $D'$ is effective Cartier. Locally the intrinsic modification of $\mathcal O_Y(D_Y)$ has equations $av=du$, $bv=-cu$ when $Y=(ac+bd=0)$ and $D_Y=(a,b)$. The Cartier divisor is $u=0$. Thus the required Cartier model is constructed rather than presumed to descend through the original singularities.

Adjunction gives

$$
\mathcal O_{D'}(D')\simeq\omega_{D_Y}
\simeq\pi^*\mathcal O_{\mathbf P^2}(2d-4).
\tag{15}
$$

It is ample on $D'$. Curves outside $D'$ have nonnegative intersection by effectivity, and curves inside have positive intersection by (15). Hence $D'$ is nef. Its cube, computed on the finite cover, is $8(d-2)^2>0$, so it is big.

The same relative effective-divisor flop construction gives an actual smooth $X^+$ and a small morphism

$$
p:X^+\longrightarrow Y_D,
\qquad D=p^*D',\qquad H^+=p^*\gamma^*A.
\tag{16}
$$

The divisor $D$ is integral, effective, nef and big. All preparatory flops are $H$-trivial, and $V,r,c$ are unchanged: the section ring of $H$ and its Riemann–Roch polynomial remain those in (1)–(2).

## The exact numerical data

On $D'\simeq D_Y$, the restrictions of the two line bundles in (16) are

$$
H^+|_{D'}=\pi^*\mathcal O(d),\qquad
D'|_{D'}=\pi^*\mathcal O(2d-4).
$$

Intersection on the degree-two cover proves (6). It also gives the adjacent equality

$$
\boxed{(H^+D^2)^2=((H^+)^2D)(D^3).}
\tag{17}
$$

The double-cover module in (12) gives

$$
\chi(\mathcal O_{D_Y})
=1+\chi(\mathbf P^2,\mathcal O(1-2d))
=2d^2-5d+4.
\tag{18}
$$

The terminal $Y_D$ has rational singularities, so $Rp_*\mathcal O_{X^+}=\mathcal O_{Y_D}$. Projection formula and the exact sequence of the Cartier divisor $D'$ imply $Rp_*\mathcal O_D=\mathcal O_{D'}$. Thus (18) is also $\chi(\mathcal O_D)$ on the smooth source model.

Smooth Calabi–Yau Riemann–Roch applied to the Cartier divisor gives

$$
\chi(\mathcal O_D)=\frac{D^3}{6}+\frac{c_2(X^+)D}{12}.
$$

Substituting (6) and (18) proves (7). No smoothness of the double-cover surface was used.

## The contraction cannot be semismall

A positive multiple of the nef-big $D$ is generated, giving its connected birational ample contraction $\beta:X^+\to W$. Its crepant Calabi–Yau target is normal Gorenstein canonical, as for the other actual ample-model contractions in this unit.

Suppose $\beta$ were semismall. Then $D$ is a lef line bundle: a positive multiple defines a semismall map. [de Cataldo–Migliorini, *The hard Lefschetz theorem and the topology of semismall maps*, Theorem 2.3.1](https://numdam.org/item/10.1016/s0012-9593(02)01108-4.pdf) gives Hard Lefschetz and Hodge–Riemann for this polarization. In particular, the form

$$
q_D(\alpha,\beta)=D\alpha\beta
$$

is negative definite on the real primitive divisor subspace $D^2\alpha=0$.

Set

$$
\eta=H^+-\frac{d}{2(d-2)}D.
$$

Equations (6)–(17) give $D^2\eta=0$ and $D\eta^2=0$. Hodge–Riemann therefore forces $\eta=0$. Hence

$$
D\equiv\frac{2(d-2)}dH^+,
\qquad V=\frac{d^3}{d-2}.
\tag{19}
$$

Pairing the first equality with $c_2(X^+)$ and using (7) yields

$$
\boxed{\frac cV=4+\frac2d-\frac8{d^2}>2\qquad(d\ge3).}
\tag{20}
$$

This contradicts (1). Thus $\beta$ is not semismall. For a birational morphism of threefolds, failure of semismallness means that a surface is contracted to a point. Its divisorial exceptional locus is therefore nonempty.

The semismall hypothesis in this argument is essential. Equation (17) by itself does not force numerical proportionality for an arbitrary nef-big divisor; the point-divisor fibre just produced is precisely a possible source of degeneracy of $q_D$.

## All exceptional divisors lie away from the conductor

The contraction factors through $p$ in (16), since $D=p^*D'$ and $p_*\mathcal O_{X^+}=\mathcal O_{Y_D}$. Write $\beta':Y_D\to W$ for the induced map. Choose $m>0$ with

$$
mD'=\beta'^*B_W
$$

for an ample Cartier divisor class $B_W$. The section cutting out $mD'$ descends to a section of $B_W$. Let $B_0\subset W$ be its zero divisor.

Every positive-dimensional fibre over $B_0$ lies in $D'$, which is impossible: it would contain a contracted curve of degree zero against $D'$, whereas (15) is ample on $D'$. Therefore $B_0$ avoids every positive-dimensional fibre image.

An exceptional image curve cannot avoid an ample divisor. If it lies in $B_0$, or meets $B_0$ at a point, the preceding contradiction occurs. Hence every exceptional prime divisor of $\beta'$ maps to a point outside $B_0$, and is disjoint from $D'$.

The map $p$ is small. Every exceptional prime divisor of $\beta$ is therefore the strict transform of such a divisor on $Y_D$. It maps to a point and is disjoint from $D=p^*D'$, proving the theorem. Small exceptional curves introduced by $p$ may still meet $D$; the disjointness conclusion concerns prime divisors.

## Remaining incidence

The new output is an actual simultaneous contraction on a smooth source model, with at least one point-divisor fibre. It excludes the constant-rank case in Picard rank one and identifies a source-model operation in higher rank. The polarization $H$ is not asserted to descend through (5), and the target is not asserted to have smaller integral minimum volume or bounded Hodge numbers.

The condition (4) remains substantive. A three-generator incidence may have rank jumps, or may map to a proper parameter locus in $\mathbf P^2$ with line fibres. Those cases do not supply the projective plane and double-cover identities used here. The actual two-generator curve and point defects are also unchanged by this theorem. No formal apolar target or replacement of a thick conductor by its hull is used.
