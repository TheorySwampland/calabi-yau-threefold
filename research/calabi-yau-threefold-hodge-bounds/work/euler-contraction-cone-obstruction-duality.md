# Euler contraction and cone obstruction duality

Date: 2026-10-23. Status: new deduction from the weight decomposition, the Atiyah class, and Gorenstein duality, pending separate mathematical review. For a locally complete intersection Calabi–Yau ample model, the Atiyah arrow defining the cone obstruction kernel is zero in every negative weight. Thus the intrinsic obstruction group is dual to ordinary cotangent cohomology on the singular model. This identifies the remaining target; it does not make its primary quadratic obstruction zero.

## Result

Let $Y$ be a normal integral projective Gorenstein threefold over $\mathbf C$, with $\omega_Y\simeq\mathcal O_Y$, and assume that $Y$ is a local complete intersection. Let $A$ be ample Cartier and suppose

$$
H^1(Y,A^j)=H^2(Y,A^j)=0\qquad(j\in\mathbf Z).
$$

Write $R=\bigoplus_{j\ge0}H^0(Y,A^j)$ and $T_R^i(j)=\operatorname{Ext}_R^i(\mathbb L_R,R)_j$. For every integer $k>0$, the [descended Atiyah comparison](semismall-cone-tangent-source-injection.md#the-descended-atiyah-triangle) improves to

$$
\boxed{
T_R^1(-k)\simeq\operatorname{Ext}_Y^1(\Omega_Y^1,A^{-k}),
\qquad
T_R^2(-k)\simeq\operatorname{Ext}_Y^2(\Omega_Y^1,A^{-k}).
}
\tag{1}
$$

Choosing a trivialization of $\omega_Y$ gives dual descriptions

$$
\boxed{
T_R^1(-k)^*\simeq H^2(Y,\Omega_Y^1\otimes A^k),
\qquad
T_R^2(-k)^*\simeq H^1(Y,\Omega_Y^1\otimes A^k).
}
\tag{2}
$$

Here $\Omega_Y^1$ is the ordinary sheaf of Kähler differentials. It is not replaced by $\Omega_Y^{[1]}$ or by the cotangent bundle of a crepant resolution. The locally complete intersection hypothesis applies, in particular, when the ample model has only cDV singularities.

## The cotangent complex and the dual Atiyah arrow

Locally embed $Y$ as a complete intersection in a smooth variety $W$. Its cotangent complex is represented by

$$
[I/I^2\longrightarrow\Omega_W^1|_Y]
$$

in degrees $-1,0$. The first term is locally free. The map is generically injective because $Y$ is integral and generically smooth in characteristic zero. Its kernel is therefore a torsion subsheaf of a locally free sheaf on an integral scheme, so is zero. Consequently

$$
\mathbb L_Y\simeq\Omega_Y^1,
\qquad \Omega_Y^1\text{ is a perfect complex of amplitude }[-1,0].
\tag{3}
$$

This does not assert that $\Omega_Y^1$ is locally free.

The existing cone comparison gives

$$
T_R^2(-k)\simeq\ker a_k,
\qquad
a_k:\operatorname{Ext}_Y^2(\mathbb L_Y,A^{-k})
\longrightarrow H^3(Y,A^{-k}),
\tag{4}
$$

where $a_k$ is Yoneda composition with the Atiyah class of $A$. Gorenstein Serre duality, using (3), identifies its dual with

$$
a_k^*:H^0(Y,A^k)
\longrightarrow H^1(Y,\Omega_Y^1\otimes A^k),
\qquad s\longmapsto s\operatorname{At}(A).
\tag{5}
$$

The Atiyah class here is the class in $\operatorname{Ext}^1_Y(\mathcal O_Y,\Omega_Y^1)$, up to the harmless sign convention for the torsor coordinate. Its principal-parts construction is [Stacks, Section 92.19](https://stacks.math.columbia.edu/tag/09DF).

## The weighted differential is a nullhomotopy

In fact (5) is zero for every nonzero integer $k$. This is an elementary assertion about a line bundle on any complex scheme; smoothness is not needed.

Choose local frames $e_i$ of $A$, with $e_j=g_{ij}e_i$, and write a global section of $A^k$ as $s=s_i e_i^k$. Thus $s_i=g_{ij}^ks_j$. Define local sections

$$
\lambda_i=\frac1k\,ds_i\otimes e_i^k
\quad\text{of }\Omega_Y^1\otimes A^k.
$$

On an overlap, the Leibniz rule gives

$$
\lambda_i-\lambda_j
=s_i\,d\log g_{ij}\otimes e_i^k.
\tag{6}
$$

The right side represents $s\operatorname{At}(A)$. It is a Čech coboundary, proving $a_k^*=0$. Hence $a_k=0$, and (4) proves the second isomorphism in (1). The first is the already established degree-one cone comparison. Serre duality then proves (2).

Equivalently, on the punctured cone $U\to Y$, let $\mathsf E$ be the Euler vector field. The section $s$ is a homogeneous function $F_s$ of weight $k$. Then

$$
\iota_{\mathsf E}(dF_s)=kF_s.
\tag{7}
$$

Thus $dF_s/k$ lifts every global weight-$k$ function through the torsor cotangent sequence. This is a splitting on global sections as complex vector spaces, sufficient to kill its connecting map; it is not an $\mathcal O_Y$-linear splitting of the Atiyah extension. At weight zero division by $k$ is unavailable, and the untwisted class $c_1(A)$ need not vanish.

## The precise quadratic target

Let $q>0$, put

$$
V_q=T_R^1(-q),\qquad W_q=T_R^2(-2q),
$$

and denote the primary obstruction by

$$
\mathfrak q_q:V_q\longrightarrow W_q.
\tag{8}
$$

This is a homogeneous quadratic map. Its polarization is the symmetric primary obstruction pairing; the usual second-order obstruction is one half of the self-pairing. See [Manetti, *Deformation theory via differential graded Lie algebras*, Example 2.16](https://arxiv.org/pdf/math/0507284#page=11). Equations (2) identify the dual of its target with

$$
W_q^*=H^1(Y,\Omega_Y^1\otimes A^{2q}).
\tag{9}
$$

Thus the primary obstruction is a linear system of quadrics on $V_q$ indexed by this ordinary cotangent cohomology group. More precisely, let

$$
\rho_q=\operatorname{rank}\!\left[
H^1(Y,\Omega_Y^1\otimes A^{2q})
\longrightarrow\operatorname{Sym}^2 V_q^*
\right],
\tag{10}
$$

where the map is dual to the polarized primary obstruction. Then

$$
\boxed{
\dim V_q>\rho_q
\quad\Longrightarrow\quad
\text{there is }0\ne\theta\in V_q\text{ with }\mathfrak q_q(\theta)=0.
}
\tag{11}
$$

Indeed the zero locus is cut out in the affine space $V_q$ by at most $\rho_q$ homogeneous quadratic equations. The height theorem gives dimension at least $\dim V_q-\rho_q>0$, so this cone contains a nonzero point. A sufficient, stronger numerical condition is

$$
\boxed{
h^2(Y,\Omega_Y^1\otimes A^q)
>h^1(Y,\Omega_Y^1\otimes A^{2q}).
}
\tag{12}
$$

The same argument applies after restricting the quadrics to any chosen linear subspace of $V_q$, including the geometric source image. It is the number of independent restricted quadratic equations that matters, not necessarily the dimension of the entire obstruction space.

In the birational finite-base branch, the sharper [Koszul cancellation cutoff](finite-base-cone-high-weight-koszul-cancellation.md#result) gives $T_R^2(-m)=0$ for $m\ge10$. Thus every nonzero direction of weight $-5$ or $-6$ integrates automatically. For $q=4$, every obstruction after the quadratic one has weight $-nq$ with $n\ge3$ and therefore vanishes; only the primary obstruction in $T_R^2(-8)$ remains. Consequently a nonzero point provided by (11), or by (12), for $q=4$ integrates and yields a canonical Fano extension with normal bundle $4A$ and $4^3H^3\le V_4$, by the [higher-weight integration theorem](nef-big-negative-weight-extension-integration.md#a-higher-weight-direction).

## Scope

Euler contraction removes no part of the negative-weight obstruction space in this locally complete intersection setting: the Atiyah arrow is zero on the whole space. It therefore cannot itself serve as a semiregularity map annihilating a smaller primary-obstruction image. An additional nonzero map or a numerical estimate is needed to improve (10) or establish (12).

The ordinary cotangent cohomology in (9) is distinct from $H^1(X,\Omega_X^1(2qH))$. The latter has the exceptional positive tail described in [the integration note](nef-big-negative-weight-extension-integration.md#why-the-raw-source-hypothesis-misses-divisorial-contractions). Neither that tail nor the vanishing of high-weight tangent classes proves the comparison in (12). No inequality between these two remaining dimensions, and no existence of a nonzero weight-four, weight-five, or weight-six direction, is asserted here.
