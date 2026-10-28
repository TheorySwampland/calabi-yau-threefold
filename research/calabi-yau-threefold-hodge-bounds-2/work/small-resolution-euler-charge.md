# Euler charge of a smooth small resolution

Date: 2026-10-28. Starting state: `876fc24`. Status: the comparison identities below follow from the standard small-resolution, MacPherson, and localized Milnor-class theorems; the stated source transfer is complete and requires no global smoothing. The additional local defect bound is proved in the companion note. No unrestricted Hodge bound is asserted here.

For a projective smooth small resolution $f:X\to Y$ of an isolated terminal Gorenstein threefold, the useful comparison is with the **virtual** Euler number:

$$
\boxed{e(X)=e_{\mathrm{vir}}(Y)+\sum_{p\in\operatorname{Sing}Y}(\mu_p+n_p).}
\tag{1}
$$

Here $\mu_p$ is the local threefold Milnor number and $n_p$ is the number of reduced exceptional curve components over $p$. Every summand is positive. The formula is intrinsic to the local complete intersection $Y$; it does not presume that the local smoothings fit together into a global deformation.

By contrast, Chern–Mather Euler exceeds the source Euler number:

$$
\boxed{e_{\mathrm{Ma}}(Y)=e(X)+\sum_p(m_p-n_p),\qquad m_p\ge n_p,}
\tag{2}
$$

where $m_p$ is the Milnor number of a generic Du Val hyperplane section. Thus a polar computation of Chern–Mather Euler and a computation of virtual Euler transfer in different directions. Intersection cohomology has a third role: it recovers the Hodge structure of $X$ exactly.

## Precise setting

Let $Y$ be a normal projective threefold with isolated terminal Gorenstein singularities, and let $f:X\to Y$ be a projective small crepant resolution with $X$ smooth. For the Hodge application assume $X$ is strict Calabi–Yau. Let $A$ be an ample Cartier divisor on $Y$ and set $H=f^*A$.

The singularities are isolated cDV hypersurface germs. In particular $Y$ is a local complete intersection; this is a local property and does not require a presentation of $Y$ as one global hypersurface. If $Y\hookrightarrow M$ is a closed embedding into a smooth variety, it is a regular embedding and

$$
T_Y^{\mathrm{vir}}=[T_M|_Y]-[N_{Y/M}]
$$

is the intrinsic virtual tangent class. Write

$$
c_F(Y)=c(T_Y^{\mathrm{vir}})\cap[Y],\qquad
e_{\mathrm{vir}}(Y)=\deg\bigl(c_3(T_Y^{\mathrm{vir}})\cap[Y]\bigr).
$$

The reduced exceptional fibre $E_p=f^{-1}(p)_{\mathrm{red}}$ is a rational tree, with

$$
H^0(E_p,\mathbb Q)=\mathbb Q,
\qquad H^2(E_p,\mathbb Q)=\mathbb Q(-1)^{n_p},
\qquad e(E_p)=1+n_p.
\tag{3}
$$

The nonreduced scheme structure of a fibre does not change these topological invariants. These local facts and the estimate $\mu_p\ge n_p^2$ are inherited from [the local cDV work](../../calabi-yau-threefold-hodge-bounds/work/cdv-root-milnor-bound.md); their use here does not add a global smoothability assumption.

## The virtual comparison is a localized class identity

The naturality and normalization of MacPherson's transformation give

$$
f_*\bigl(c(T_X)\cap[X]\bigr)
=c_*\bigl(f_*\mathbf1_X\bigr).
$$

Since $f$ is an isomorphism away from the isolated singularities and (3) gives the fibre Euler characteristic,

$$
f_*\mathbf1_X
=\mathbf1_Y+\sum_p n_p\mathbf1_p.
$$

Consequently,

$$
f_*\bigl(c(T_X)\cap[X]\bigr)
=c_{\mathrm{SM}}(Y)+\sum_p n_p[p].
\tag{4}
$$

For a local complete intersection with isolated singularities, the localized Milnor-class formula is

$$
c_F(Y)-c_{\mathrm{SM}}(Y)
=\sum_p\bigl(e(F_p)-1\bigr)[p],
\tag{5}
$$

where $F_p$ is a local Milnor fibre. This is [Schürmann, arXiv:math/0202175v1, equation (30)](https://arxiv.org/pdf/math/0202175), with his convention $M_0=c_F-c_{\mathrm{SM}}$. His regular-embedding construction applies to general local complete intersections, not only global complete intersections. In complex dimension three, $F_p$ has the homotopy type of a wedge of $\mu_p$ three-spheres, so $e(F_p)-1=-\mu_p$.

Combining (4) and (5) gives the full comparison

$$
\boxed{f_*\bigl(c(T_X)\cap[X]\bigr)
=c_F(Y)+\sum_p(\mu_p+n_p)[p].}
\tag{6}
$$

Taking degrees gives (1), since the degree of the zero-dimensional CSM component is $e(Y)$. Equivalently,

$$
e_{\mathrm{vir}}(Y)=e(Y)-\sum_p\mu_p,
\qquad
e(X)=e(Y)+\sum_p n_p.
\tag{7}
$$

All positive-dimensional components in (6) agree. In particular,

$$
\boxed{H^3=A^3,\qquad
c_2(X)\cdot H=c_2(T_Y^{\mathrm{vir}})\cdot A.}
\tag{8}
$$

Thus both numerical terms needed in a polarized virtual Chern inequality transfer to the source. There is no additional correction along the exceptional curves in this pushforward identity.

Equation (5) uses local Milnor fibres to calculate a localized class. It is not the assertion that $e_{\mathrm{vir}}(Y)$ is the Euler characteristic of some existing global smooth projective variety. If a global lci smoothing is separately supplied, then its Euler number equals $e_{\mathrm{vir}}(Y)$, but that interpretation is unnecessary for (6)–(8).

## Intersection Hodge structure

The map $f$ is small in the topological sense: the only positive-dimensional fibres are curves over points of codimension three, and $3>2\cdot1$. The small-resolution theorem gives

$$
Rf_*\mathbb Q_X[3]\simeq IC_Y,
\qquad IH^k(Y,\mathbb Q)\simeq H^k(X,\mathbb Q).
\tag{9}
$$

See [Goresky–MacPherson, *Intersection homology II*, §6.2](https://www.maths.ed.ac.uk/~v1ranick/papers/gormac2.pdf). In the projective setting this isomorphism respects the pure Hodge structures, by the projective direct-image theorem for polarizable Hodge modules; see [Saito, *Mixed Hodge Modules*, the introduction and §2(c)](https://ems.press/content/serial-article-files/42511).

Therefore

$$
e_{IH}(Y)=e(X)=2\bigl(h^{1,1}(X)-h^{2,1}(X)\bigr).
\tag{10}
$$

One can also compare with the ordinary mixed-Hodge Euler polynomial without invoking a smoothing. Additivity and (3) give

$$
E(X;u,v)=E(Y;u,v)+\sum_p n_puv.
\tag{11}
$$

Thus the difference between ordinary and intersection-Hodge Euler data is exactly the exceptional rational-curve contribution. The ordinary cohomology of $Y$ need not be pure and must not be substituted for $IH(Y)$ in (10).

## Chern–Mather and polar comparison

Let $m_p$ be the Milnor number of the generic Du Val surface section of $(Y,p)$. The local Lefschetz formula for Euler obstruction gives

$$
\operatorname{Eu}_Y(p)=e\bigl(Y\cap B_\varepsilon\cap\{\ell=t\}\bigr)=1+m_p.
\tag{12}
$$

The last fibre is a smoothing of the isolated surface section, so it has Euler characteristic $1+m_p$. This fixes the dimension sign explicitly. The local Lefschetz formula is [Brasselet–Massey–Parameswaran–Seade, arXiv:math/0302238v1, Theorem 1.3](https://arxiv.org/pdf/math/0302238). Since the Euler obstruction is one on the smooth locus,

$$
\operatorname{Eu}_Y=\mathbf1_Y+\sum_p m_p\mathbf1_p.
$$

Using $c_{\mathrm{Ma}}(Y)=c_*(\operatorname{Eu}_Y)$ and (4) yields

$$
\boxed{c_{\mathrm{Ma}}(Y)
=f_*\bigl(c(T_X)\cap[X]\bigr)+\sum_p(m_p-n_p)[p]
=c_F(Y)+\sum_p(\mu_p+m_p)[p].}
\tag{13}
$$

The inequality $n_p\le m_p$ follows by slicing the small contraction: the surface over a generic Du Val section is a partial crepant resolution of the section, and its surviving exceptional curves correspond to a subset of the $m_p$ vertices of the ADE diagram. A microlocal interpretation gives the same sign: with the perverse normalization in (9),

$$
\chi(IC_Y)=-\operatorname{Eu}_Y+\sum_p(m_p-n_p)\mathbf1_p,
$$

so $m_p-n_p$ is the point-conormal multiplicity in the effective characteristic cycle of $IC_Y$.

Consequently the three relevant Euler numbers are ordered as

$$
e_{\mathrm{vir}}(Y)\le e(X)=e_{IH}(Y)\le e_{\mathrm{Ma}}(Y).
\tag{14}
$$

A polar formula computing $e_{\mathrm{Ma}}(Y)$ therefore does not directly give the same lower bound for $e(X)$. Its precise loss is

$$
D_{\mathrm{Ma}}=\sum_p(m_p-n_p).
$$

The companion [cdv-elephant-defect.md](cdv-elephant-defect.md) proves the useful local estimate

$$
\boxed{0\le D_{\mathrm{Ma}}
\le\frac38\sum_p(\mu_p-n_p).}
\tag{15}
$$

It uses sectional Milnor-number log-convexity and the inherited local parity, rather than a global smoothing. A-type has zero defect. This bounds the possible Nash correction but is not needed for the favorable virtual comparison (6).

## Transfer to the source inequality

Set $c=c_2(X)H=c_2(T_Y^{\mathrm{vir}})A$. Suppose an intrinsic calculation on $(Y,A)$ establishes

$$
e_{\mathrm{vir}}(Y)+6c\ge B
$$

for a specified lower term $B$. Then (1) gives the stronger source inequality

$$
\boxed{e(X)+6c\ge B+\sum_p(\mu_p+n_p).}
\tag{16}
$$

This is the exact transfer used by [small-model-chern-bound.md](small-model-chern-bound.md), whose full principal-parts calculation supplies the virtual inequality when $A$ is very ample. The use of the full principal-parts scheme rather than a Nash tangent substitute belongs to that note; no such positivity claim is inferred here from (13).

If $B\ge0$, write $(\rho,h)=(h^{1,1}(X),h^{2,1}(X))$. The local quadratic estimate $\mu_p\ge n_p^2$ then gives

$$
\boxed{2h+\sum_p n_p(n_p+1)
\le2\rho+6c-B.}
\tag{17}
$$

Every ordinary node contributes two to the stronger sum in (16). These inequalities require neither a global smoothing nor a choice of relations among the exceptional curves. If only a multiple $kA$ is used to obtain a very ample divisor, replace $c$ by $kc$ in (16)–(17); the local charge remains unchanged.

The local-to-global issue left by a smoothing argument has therefore been removed from this particular transfer: a virtual Chern inequality already contains the relevant smoothing contribution intrinsically. A uniform Hodge bound still requires the separate global control of the polarized numerical data and the source Picard number; this note supplies the exact signed bridge to those arguments.
