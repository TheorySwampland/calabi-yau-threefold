# Base persistence and the Atiyah class

Date: 2026-10-23. Status: new global description of the locally trivial part of the base-point persistence map, pending separate independent mathematical review. The section-evaluation obstruction is dual to explicit Yoneda classes on the whole projective threefold. Their nonvanishing is a sufficient deformation mechanism; no general nonvanishing theorem is asserted.

## Result

Let $Y$ be a connected normal projective Gorenstein threefold with

$$
\omega_Y\simeq\mathcal O_Y,
\qquad H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0.
$$

Let $H$ be an invertible sheaf with $H^1(Y,H)=0$, and let $y$ be an isolated hypersurface singularity. Suppose the complete base ideal of $V=H^0(Y,H)$ equals $\mathfrak m_y$ near $y$. Put

$$
M=I_y\otimes H,
\qquad
W=\ker\bigl(V\longrightarrow(\mathfrak m_y/\mathfrak m_y^2)\otimes H_y\bigr).
$$

Thus $W=H^0(Y,I_y^2H)$ and $\dim W=\dim V-4$. Let $\mathcal A_H$ be the sheaf of first-order differential operators on $H$ with scalar symbol. It has the Atiyah sequence

$$
0\longrightarrow\mathcal O_Y
\longrightarrow\mathcal A_H
\longrightarrow T_Y\longrightarrow0,
\qquad
H^1(\mathcal A_H)\simeq H^1(T_Y).
\tag{1}
$$

For every $s\in V$, evaluation of a differential operator on $s$ defines an $\mathcal O_Y$-linear map

$$
d_s:\mathcal A_H\longrightarrow M.
\tag{2}
$$

The global evaluation sequence gives a natural isomorphism $\delta:H_y\xrightarrow{\sim}H^1(M)$. For $\eta\in H_y^*$, let

$$
\xi_{y,\eta}\in\operatorname{Ext}^2_Y(M,\mathcal O_Y)
$$

be the Serre-dual class of $\eta\delta^{-1}$. Define

$$
\boxed{
\kappa_y:W\otimes H_y^*\longrightarrow
\operatorname{Ext}^2_Y(\mathcal A_H,\mathcal O_Y),
\qquad s\otimes\eta\longmapsto d_s^*\xi_{y,\eta}.
}
\tag{3}
$$

Under the duality $\operatorname{Ext}^2_Y(\mathcal A_H,\mathcal O_Y)\simeq H^1(\mathcal A_H)^*$, this is precisely the dual of the excess section-evaluation component of the persistence map, restricted to locally trivial first-order deformations. Consequently

$$
\boxed{
\operatorname{rank}(\mathfrak p_y^{\mathrm{excess}}|_{H^1(T_Y)})
=\dim\operatorname{Im}\kappa_y.
}
\tag{4}
$$

If $\kappa_y\ne0$ and all global tangent directions are integrable, some actual polarized deformation removes every base point sufficiently near $y$. Integrability here is needed only in the full deformation space; the subfunctor of locally trivial deformations need not be unobstructed.

## The one-dimensional dual extension

Since all global sections vanish at $y$, the sequence

$$
0\longrightarrow M\longrightarrow H\longrightarrow k_y\otimes H_y\longrightarrow0
\tag{5}
$$

gives $H^0(M)=V$ and $\delta:H_y\xrightarrow{\sim}H^1(M)$. Proper Gorenstein duality supplies the functorial identification

$$
\operatorname{Ext}^2_Y(F,\mathcal O_Y)\simeq H^1(Y,F)^*
\tag{6}
$$

for every coherent $F$. In particular, this applies to $M$ and $\mathcal A_H$ even though they need not be locally free. The precise general statement used is [Stacks Project, Lemma 48.27.1(5)](https://stacks.math.columbia.edu/tag/0FVU), with dualizing complex $\mathcal O_Y[3]$.

There is also an intrinsic Yoneda description of $\xi_{y,\eta}$. Applying $\operatorname{Ext}^\bullet_Y(-,\mathcal O_Y)$ to (5) gives

$$
\operatorname{Ext}^2_Y(M,\mathcal O_Y)
\xrightarrow{\ \sim\ }
\operatorname{Ext}^3_Y(k_y\otimes H_y,\mathcal O_Y).
\tag{7}
$$

Indeed, the preceding group $\operatorname{Ext}^2_Y(H,\mathcal O_Y)$ is dual to $H^1(H)=0$, and the following map is dual to the zero evaluation map $V\to H_y$. Thus $\xi_{y,\eta}$ is the unique class mapping to the local Gorenstein fundamental class paired with $\eta$. Formula (3) pulls this specific two-extension back along $d_s$; it does not introduce an arbitrary extension class.

## Differential operators preserve the singular point

The target in (2) is $M$, rather than merely $H$, because a derivation of the local ring at an isolated characteristic-zero singularity preserves its maximal ideal. In the present hypersurface case this can be seen directly. Represent the derivation by an ambient vector field $D$ with $D(F)\in(F)$. Differentiating this identity shows that $D$ preserves the Jacobian ideal modulo $F$. Its radical is $\mathfrak m_y$, and a derivation in characteristic zero preserves the radical of a differential ideal. Equivalently, the local analytic flow preserves the isolated singular locus and fixes $y$.

After trivializing $H$, an element of $\mathcal A_H$ has the form $D+a$. Every $s\in V$ lies in $\mathfrak m_yH_y$, so $(D+a)(s)$ also vanishes at $y$. This proves (2). For $s\in W$, the same argument gives the stronger factorization

$$
d_s:\mathcal A_H\longrightarrow I_y^2H\longrightarrow M.
\tag{8}
$$

The construction is independent of the trivialization of $H$: the scalar term of an operator changes together with its symbol so that its action on a section is unchanged.

## The global Čech calculation

A locally trivial first-order deformation of $(Y,H)$ is obtained by gluing trivial deformations on an open cover. Its gluing data form a Čech cocycle $P_{ij}\in\mathcal A_H$, hence a class

$$
\theta\in H^1(\mathcal A_H)\simeq H^1(T_Y).
$$

For $s\in V$, local lifts $s+\epsilon b_i$ glue precisely when, with a fixed Čech sign convention,

$$
b_i-b_j=P_{ij}(s).
\tag{9}
$$

Such lifts in $H$ exist because $H^1(H)=0$. Requiring them to vanish at the distinguished singular section means that the $b_i$ belong to $M$. The obstruction is therefore

$$
H^1(d_s)(\theta)\in H^1(M),
\qquad
\lambda_y(\theta)(s)=\delta^{-1}H^1(d_s)(\theta)\in H_y.
\tag{10}
$$

Adding a global central section to a lift changes no value at $y$. Changing the local trivialization of a locally trivial deformation also changes no value there, since its derivations preserve $\mathfrak m_y$. Thus (10) is well-defined for the distinguished singular section.

The persistence problem permits the common zero to move away from that section. A first-order motion $v\in T_yY$ changes (10) by $s\mapsto ds_y(v)$. The first-jet map $V\to(\mathfrak m_y/\mathfrak m_y^2)H_y$ is surjective, so quotienting these point motions is exactly restriction of the functional $\lambda_y(\theta)$ to $W$. In particular, the locally trivial deformation has a lift of $y$ as a common zero if and only if

$$
\lambda_y(\theta)|_W=0.
\tag{11}
$$

Functoriality of (6) now gives

$$
\eta\bigl(\lambda_y(\theta)(s)\bigr)
=\langle\theta,d_s^*\xi_{y,\eta}\rangle.
\tag{12}
$$

This proves (3)–(4), including the point-motion quotient. The hypersurface-equation component of $\mathfrak p_y$ is zero for a locally trivial tangent direction. The implicit-function argument in [null-base-rank-and-persistence-obstruction.md](null-base-rank-and-persistence-obstruction.md#a-measurable-base-point-persistence-map) then proves the removal assertion whenever the chosen tangent direction is integrable.

## Separation from local smoothing

For a projective threefold with isolated lci singularities, the local-to-global tangent sequence is

$$
0\longrightarrow H^1(T_Y)
\longrightarrow\operatorname{Ext}^1_Y(\mathbb L_Y,\mathcal O_Y)
\xrightarrow{\mathrm{loc}}\bigoplus_z T^1_{Y,z}
\xrightarrow{\partial}H^2(T_Y).
\tag{13}
$$

At the hypersurface point $y$, let $c_y:T^1_{Y,y}\to\mathbf C$ take a deformation equation $G$ to $G(y)$. This is well-defined modulo the Jacobian ideal. Its extension by zero at the other singular points is denoted $\widehat c_y$. Linear algebra and exactness give

$$
\boxed{
c_y\circ\mathrm{loc}\text{ vanishes on every global tangent direction}
\quad\Longleftrightarrow\quad
\widehat c_y\in\operatorname{Im}(\partial^*).
}
\tag{14}
$$

Thus the constant local smoothing test and (3) use different global data. Nonmembership in (14), or nonvanishing of $\kappa_y$, suffices to obtain a first-order removal direction. Their simultaneous failure does not settle the full persistence map: a non-locally-trivial direction with zero constant term can still change excess section evaluations.

The accepted unobstructedness theorem for the stated isolated rational lci Calabi–Yau class makes global tangent directions integrable, as recorded in the preceding note. It does not establish either of these nonvanishing tests. Large $h^0(H)$ enlarges $W$, but does not by itself prevent the linear map (3) from vanishing. Even assuming slope semistability of the Atiyah sheaf of slope zero would not exclude the maps $d_s$ to the positive-degree rank-one sheaf $M$; the usual slope-Hom vanishing has the opposite direction. No absolute null-rank or minimum-volume bound follows without a further global input controlling these Yoneda classes or the map $\partial$.

## A supplied non-locally-trivial direction

The [reduced base-removal theorem](reduced-null-base-transition-reduction.md#global-nonvanishing) supplies the missing constant smoothing direction at nonnodal isolated canonical hypersurface points, using Friedman–Laza's global construction. Thus the smoothing functional in (14) is nonzero on an actual integrable global direction in that scope, and a maximal-ideal complete base point disappears. This does not prove nonvanishing of the locally trivial Yoneda map (3), nor does it cover nodes without their global relation criterion or nonreduced base ideals. The two mechanisms remain distinct.
