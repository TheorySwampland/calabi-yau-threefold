# Duality between the semismall special-point terms

Date: 2026-10-23. Status: a new consequence of Grothendieck duality, the semismall cotangent direct-image formula, and the ordinary-to-reflexive cotangent comparison; pending independent mathematical review. It identifies the kernel and image of the local resolution-to-singularity tangent map and relates both finite direct-image corrections to the point torsion of the local deformation sheaf.

## Result

Let $f:X\to Y$ be a projective crepant resolution of a projective canonical local complete intersection threefold with $K_Y\simeq\mathcal O_Y$. Assume that every fibre has dimension at most one. Set

$$
F=\Omega_Y^{[1]}=f_*\Omega_X^1,
\qquad M_1=R^1f_*\Omega_X^1,
\qquad M_2=R^1f_*T_X.
\tag{1}
$$

Let $P_i$ be the maximal zero-dimensional subsheaf of $M_i$. Let $P$ be the maximal zero-dimensional subsheaf of $\mathcal T_Y^1=\mathcal Ext_Y^1(\Omega_Y^1,\mathcal O_Y)$. Write

$$
G=\bigoplus_i(\nu_i)_*\omega_{C_i},
\qquad
\mathbb D_0(Z)=\mathcal Ext_Y^3(Z,\mathcal O_Y)
\tag{2}
$$

for a zero-dimensional sheaf $Z$, where the $C_i$ are the component-label curves of the [semismall direct-image formula](semismall-cotangent-direct-image.md). The local tangent map induced by blowdown is

$$
\mu:M_2\longrightarrow\mathcal T_Y^1.
$$

There are exact sequences

$$
\boxed{0\longrightarrow G\longrightarrow M_2
\xrightarrow{\mu}P\longrightarrow\mathbb D_0(P_1)
\longrightarrow0,}
\tag{3}
$$

$$
\boxed{0\longrightarrow P_2\xrightarrow{\mu}P
\longrightarrow\mathbb D_0(P_1)\longrightarrow0.}
\tag{4}
$$

In particular,

$$
\ker\mu\simeq G,\qquad
\operatorname{im}\mu=\mu(P_2),\qquad
\operatorname{length}P
=\operatorname{length}P_1+\operatorname{length}P_2.
\tag{5}
$$

Thus the entire curve part of $M_2$ is killed by the first-order blowdown map. The point part $P_2$ injects into the local deformation sheaf, and the remaining point torsion is dual to $P_1$. No vanishing of either finite correction is assumed.

## Duality of the direct-image complex

Since $X$ and $Y$ are Gorenstein threefolds with compatible trivial canonical bundles, $f^!\mathcal O_Y\simeq\mathcal O_X$. Grothendieck duality gives

$$
R\mathcal Hom_Y(Rf_*\Omega_X^1,\mathcal O_Y)
\simeq Rf_*R\mathcal Hom_X(\Omega_X^1,\mathcal O_X)
\simeq Rf_*T_X.
\tag{6}
$$

This is the proper duality formula for a locally free sheaf on the source; it does not require $f$ to be flat. See [Stacks, *Duality for Schemes*](https://stacks.math.columbia.edu/download/duality.pdf).

Relative cohomological dimension gives $R^jf_*\Omega_X^1=R^jf_*T_X=0$ for $j\ge2$. Hence the truncation triangle is

$$
F\longrightarrow Rf_*\Omega_X^1
\longrightarrow M_1[-1]\longrightarrow F[1].
\tag{7}
$$

The [cotangent-defect calculation](lci-cotangent-defect-and-cone-obstruction.md#local-proof) identifies

$$
\mathcal Hom_Y(F,\mathcal O_Y)=T_Y,
\qquad \mathcal Ext_Y^1(F,\mathcal O_Y)=P,
\qquad \mathcal Ext_Y^j(F,\mathcal O_Y)=0\ (j\ge2).
\tag{8}
$$

Dualizing (7), using (6), and taking cohomology gives

$$
0\longrightarrow\mathcal Ext_Y^2(M_1,\mathcal O_Y)
\longrightarrow M_2\longrightarrow P
\longrightarrow\mathcal Ext_Y^3(M_1,\mathcal O_Y)
\longrightarrow0.
\tag{9}
$$

Here the degree-zero map $f_*T_X\to T_Y$ is the known isomorphism, so it contributes no kernel or cokernel to (9).

The semismall formula gives

$$
M_1\simeq\bigoplus_i(\nu_i)_*\mathcal O_{C_i}\oplus P_1,
\qquad M_2/P_2\simeq G.
\tag{10}
$$

Finite duality on each smooth curve gives

$$
\mathcal Ext_Y^2((\nu_i)_*\mathcal O_{C_i},\mathcal O_Y)
\simeq(\nu_i)_*\omega_{C_i},
\qquad
\mathcal Ext_Y^3((\nu_i)_*\mathcal O_{C_i},\mathcal O_Y)=0.
$$

A zero-dimensional sheaf has its only nonzero Ext into $\mathcal O_Y$ in degree three. Thus (9) becomes (3).

The map $M_2\to P\hookrightarrow\mathcal T_Y^1$ is indeed $\mu$. The cotangent differential $\Omega_Y^1\to Rf_*\Omega_X^1$ factors through $F=\mathcal H^0(Rf_*\Omega_X^1)$, and its dual is the resolution-to-singularity tangent map. This also explains intrinsically why its image is point-supported.

## Removing the curve term

Let $j:G\hookrightarrow M_2$ be the injection in (3). Since $G$ has no nonzero zero-dimensional subsheaf, $j(G)\cap P_2=0$. Thus composition with the quotient gives an injection

$$
G\hookrightarrow M_2/P_2\simeq G.
\tag{11}
$$

Its cokernel is zero-dimensional: the two sides have the same generic rank on every supporting curve. It also has Euler characteristic zero, because its source and target are isomorphic coherent sheaves on projective $Y$. A zero-dimensional coherent sheaf of Euler characteristic zero is zero. Hence (11) is an isomorphism.

It follows that $M_2/j(G)\simeq P_2$, via the natural inclusion of $P_2$ into $M_2$. Substituting this in (3) proves (4). Matlis duality preserves finite length, giving (5). In particular this deduction does not infer $P_i=0$ from the absence of point-supported summands in semismall Hodge-module decomposition.

## Consequence for the geometric source

Let $A$ be ample Cartier on $Y$, let $H=f^*A$, and retain the full section-ring cone. The [exact source-kernel comparison](semismall-cone-tangent-source-injection.md#the-exact-source-kernel) now becomes the explicit formula

$$
\boxed{
\ker\!\left[H^1(X,T_X(kH))\longrightarrow T_R^1(k)\right]
\simeq\bigoplus_iH^0(C_i,\omega_{C_i}\otimes\nu_i^*A^k).
}
\tag{12}
$$

The earlier negative-weight injection under $g(C_i)\le1$ follows immediately. The new information is the exact kernel sheaf and the identification of its complementary local image with $P_2$ in every weight.

The zero-dimensional torsion left after removing this local resolution image is precisely

$$
P/\mu(P_2)\simeq\mathbb D_0(P_1).
\tag{13}
$$

Thus the finite correction in the positive cotangent direct image is exactly dual to the local point directions absent from the resolution tangent image. It cannot simply be discarded when estimating the remaining singular-cone deformation problem.

## A conditional conic-bundle specialization

In the smooth $A_1$ conic-bundle model with $N$ simple discriminant points, the [Jacobian calculation](a1-discriminant-negative-weight-local-term.md) gives $\operatorname{length}P=N$. Therefore (5) yields

$$
\boxed{\operatorname{length}P_1+\operatorname{length}P_2=N.}
\tag{14}
$$

Whenever the local resolution calculation also proves $P_2=0$, one gets $P_1\simeq\mathbb D_0(P)$ and $\operatorname{length}P_1=N$. The [one-nodal-fibre calculation](rational-conic-one-fibre-local-model.md) supplies such an explicit calculation in its stated setting, by proving $R^1f_*T_X=i_*K_C$. The present note does not extend that premise to a more general conic or cDV configuration without a corresponding local argument.

For a rational conic curve, the previous [Euler-characteristic comparison](lci-cotangent-defect-and-cone-obstruction.md#euler-characteristic-cancellation) consequently refines to

$$
\chi(Y,\Omega_Y^1(kA))
-\chi(X,\Omega_X^1(kH))
=2N-2-\operatorname{length}P_2.
\tag{15}
$$

In particular a configuration with $P_2=0$ retains a point correction of length $N$ in $R^1f_*\Omega_X^1$. Period generality alone does not remove it by the genus argument used for the curve summands. Equations (4) and (13) locate the remaining special-point contribution precisely, but do not force the weight-$-4$ quadratic obstruction to vanish.
