# Crossed Schoen contraction

Batch-thirty-five extension: [the intrinsic nodal A1 theorem](nodal-a1-curve-intrinsic-cost.md) treats arbitrary nonlinear overlap and twisting with xy=z²w² crossings. It proves the intrinsic T1 extension, a crepant partial resolution with two nodes per crossing, and the Euler/gain formula on every actual smoothing; arithmetic genus at least two forces positive gain. Unlike the special Schoen theorem below, it does not supply global smoothing existence or settle the low-genus equality case.

Status: proof developed in this exploration; pending independent review. The construction below realizes the crossing $xy=z^2w^2$ inside a compact projective Calabi–Yau contraction. It determines the full deformation germ of the compact target, including the globalization of each point-supported deformation direction. The theorem concerns this fiber-product family, not an arbitrary analytic gluing of crossing germs.

## Result

Let $S_1,S_2\to\mathbf P^1$ be rational elliptic surfaces with section. Assume that they are generically nonisogenous, that their only common singular value is $0$, and that their fibers there have types $I_k$ and $I_m$, respectively, with $k,m\geq2$. Assume that every other singular fiber of either surface has type $I_1$.

Let $\overline S_1$ be the Weierstrass surface obtained by contracting the $k-1$ nonidentity components of the $I_k$ fiber. Put

$$
W=S_1\times_{\mathbf P^1}S_2,
\qquad
Y=\overline S_1\times_{\mathbf P^1}S_2.
$$

There is a smooth projective Calabi–Yau threefold $X$ and a diagram of projective crepant morphisms

$$
X\xrightarrow{\text{small}}W\longrightarrow Y.
\tag{1}
$$

The reduced singular locus of $Y$ is the $I_m$ curve $C\subset S_2$. It has $m$ rational components and $m$ crossing points. The transverse singularity along its smooth part is $A_{k-1}$; at every crossing the equation is

$$
xy=(zw)^k.
\tag{2}
$$

For $k=2$, this is exactly $xy=z^2w^2$.

The following statements hold.

* The full analytic deformation germ $\operatorname{Def}(Y)$ is smooth and irreducible of dimension $19$.
* Every sufficiently small smoothing of $Y$ is deformation equivalent to a smooth Schoen fiber product and has Hodge pair $(19,19)$.
* The source has Hodge pair

$$
\bigl(h^{1,1}(X),h^{2,1}(X)\bigr)
=\bigl(19+(k-1)(m-1),\ 20-k-m\bigr).
\tag{3}
$$

* The transition therefore has Picard loss and Hodge gain

$$
\ell=(k-1)(m-1),\qquad G=k+m-1.
\tag{4}
$$

* The contraction $X\to Y$ itself has relative Picard rank $m(k-1)$, which exceeds the Picard loss $\ell$ by $k-1$.
* Each crossing contributes an independent one-dimensional subspace to $H^0(Y,\mathcal T_Y^1)$, and every such direction lifts to a global infinitesimal deformation and integrates. Any prescribed first-order point direction can occur in a genuine global smoothing after choosing higher-order terms.

In particular, for the requested $k=2$ family,

$$
(18+m,18-m)\longrightarrow(19,19),
\qquad
\ell=m-1,\quad G=m+1\geq3.
\tag{5}
$$

There is no zero-gain smoothing branch in this compact crossing family. Its cost is exactly that of the nodal partial resolution $W$: the remaining divisorial contraction becomes a neutral uniform elliptic $A_{k-1}$ contraction after moving the two singular values apart.

## Projective construction

At a node of an $I_k$ fiber, the map from its smooth elliptic surface to the base has local equation $t=ab$. Thus the fiber product $W$ has $km$ ordinary double points, locally

$$
ab=zw.
$$

Because both fibers are reducible, products of their individual components supply global Weil divisors through these points. Successively blowing up suitable such divisors gives a projective small resolution $X\to W$. The canonical bundle of $W$ is trivial by adjunction in $S_1\times S_2$, and the resolution is crepant. The resulting $X$ is a smooth projective Calabi–Yau threefold with $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$. The projective small-resolution statement is Proposition 1.2 of Kapustka–Kapustka. [Kapustka–Kapustka, *Fiber products of elliptic surfaces with section and associated Kummer fibrations*](https://arxiv.org/pdf/0802.3760)

The map $S_1\to\overline S_1$ contracts a chain of $k-1$ $(-2)$-curves to an $A_{k-1}$ surface point. With the original base coordinate retained, its local equation is $xy=t^k$. This follows from the parametric normal form for a nodal Weierstrass fiber: its smoothing function has vanishing order $k$, and its nonzero unit can be absorbed into one of $x,y$.

Base change by $S_2\to\mathbf P^1$ gives $W\to Y$. Near a smooth point of $C$ the base coordinate is a submersion, while near a crossing it is $t=zw$. This proves the stated local equations. There are no other singularities, since the other singular values of the two surfaces are disjoint. The target is a normal Gorenstein local complete intersection. The composite $f:X\to Y$ is crepant: over the generic point of each singular curve it is the minimal $A_{k-1}$ resolution, and there is no other exceptional divisor with a nonzero discrepancy. In particular, $Y$ has canonical singularities.

The exceptional divisors of $f$ are indexed by a nonidentity component of the $I_k$ fiber and a component of $C$. There are $m(k-1)$ of them. Divisors over adjacent components of $C$ intersect over the corresponding crossing point: before the small resolution their intersection contains the interior of the same contracted component of $S_1$, and resolving its endpoints does not remove that intersection.

For clarity, the smallest example needs no existence classification of elliptic surfaces. Take a generic pencil of plane cubics containing the union of a smooth conic and a line. Choose the other cubic so that its nine base points are distinct, six lie on the conic, three lie on the line, and none is an intersection of the two components. After blowing them up, the proper transforms of the conic and line have self-intersection $-2$ and meet at two points. They form an $I_2$ fiber; the other singular fibers are ten $I_1$ fibers for a generic pencil. Take two independent such pencils and identify their $I_2$ values, leaving every other singular value distinct.

Their product $W$ has four nodes. The product of one chosen component from each $I_2$ fiber is a global Weil surface, locally a ruling plane at each of the four nodes. Blowing it up gives a projective small resolution. Its composite with the contraction in the first surface has two exceptional divisors, and its target has two distinct $xy=z^2w^2$ crossings. This gives the concrete transition

$$
(20,16)\longrightarrow(19,19).
\tag{6}
$$

## Source Hodge number and contraction rank

The standard fiber-product Picard calculation, with no homomorphism between the two generic elliptic curves, gives

$$
h^{1,1}(X)=19+(k-1)(m-1).
$$

The only fiber contributing to $\chi(W)$ is the common singular fiber, so $\chi(W)=km$. Replacing each of its $km$ nodes by a projective line adds $km$ to the Euler characteristic. Thus

$$
\chi(X)=2km,
\qquad
h^{2,1}(X)=h^{1,1}(X)-km=20-k-m.
$$

These are also the specialization of the formulas in §1, pages 3–4 of Kapustka–Kapustka. [Hodge calculation for the resolved fiber product](https://arxiv.org/pdf/0802.3760#page=4)

It is useful to distinguish the rank of the contraction from the Picard loss of the transition. Let $E_{ij}$ be the divisor indexed by the $i$th nonidentity component of $S_1$ and the $j$th component of $C$, and let $F_{ij}$ be its generic contracted fiber. Intersecting these curves with the $E_{ab}$ gives, for each fixed $j$, the negative $A_{k-1}$ Cartan matrix. Different values of $j$ give zero entries, because a generic point of a component of $C$ avoids every other component. Hence all $m(k-1)$ classes $F_{ij}$ are independent, and

$$
\rho(X/Y)\geq m(k-1).
$$

On the other hand, $\rho(\overline S_1)=11-k$ and $\rho(S_2)=10$. Pullback from the two factors gives a subspace of $N^1(Y)$ of dimension

$$
(11-k)+10-1=20-k.
$$

Only the common fiber class is identified; this can also be seen by restricting to the two embedded surfaces supplied by the sections. Combining this lower bound for $\rho(Y)$ with (3) gives the reverse bound for $\rho(X/Y)$. Therefore

$$
\rho(Y)=20-k,\qquad
\rho(X/Y)=m(k-1).
\tag{7}
$$

The smooth target will have Picard number $19$, so smoothing increases the Picard number of this singular $Y$ by $k-1$. Counting exceptional divisors would therefore give the wrong transition loss.

## Crossing deformation sheaf

Choose a small disk around $0$ in the common base and write

$$
\pi:U\longrightarrow\Delta
$$

for its inverse image in the smooth surface $S_2$. The compact central fiber is $C=(t=0)$. A neighborhood of the entire singular curve of $Y$ is described by the single hypersurface equation

$$
xy-t^k=0
$$

in a neighborhood of $\{0\}\times U$ in $\mathbf C^2\times U$. The defining-equation line is trivial in this description. This is an actual global neighborhood supplied by the fiber product, rather than an arbitrary identification of local crossing models.

Let $P=\{p_1,\ldots,p_m\}$ be the nodes of $C$, and let $J\subset\mathcal O_U$ be the critical ideal generated by the coefficients of $dt$. Away from $P$, it is the unit ideal. At $p_a$, with $t=zw$, it is $(z,w)$. In particular, $\mathcal O_U/J=\bigoplus_a\mathbf C_{p_a}$ and $t\in J$.

The Jacobian presentation of the deformation sheaf gives

$$
\mathcal T_Y^1
=\mathcal E xt^1(\Omega_Y,\mathcal O_Y)
\simeq\mathcal O_U/(t^{k-1}J).
\tag{8}
$$

Indeed, the partial derivatives in $x,y$ eliminate these variables, while differentiating in $U$ gives $t^{k-1}dt$. The original equation contributes $t^k$, which is already in this ideal because $t\in J$.

Since multiplication by $t^{k-1}$ is injective on the smooth surface $U$, there is an exact sequence

$$
0\longrightarrow
\bigoplus_{a=1}^m\mathbf C_{p_a}
\xrightarrow{\ \cdot t^{k-1}\ }
\mathcal T_Y^1
\longrightarrow
\mathcal O_{(k-1)C}
\longrightarrow0.
\tag{9}
$$

At a crossing this reads

$$
T^1_{Y,p_a}
\simeq
\frac{\mathbf C\{z,w\}}
{(z^{k-1}w^k,z^kw^{k-1})}.
$$

Its point submodule is generated by $(zw)^{k-1}$, annihilated by both $z$ and $w$. In the requested case $k=2$, the generator is $zw$ and the quotient is the reduced nodal curve ring $\mathbf C\{z,w\}/(zw)$.

The proper flat elliptic family $\pi$ has connected fibers, and cohomology and base change give

$$
H^0((k-1)C,\mathcal O_{(k-1)C})
\simeq\mathbf C[t]/(t^{k-1}).
$$

One can obtain this by pushing forward to the infinitesimal base $\operatorname{Spec}\mathbf C[t]/(t^{k-1})$; $\pi_*\mathcal O_U=\mathcal O_\Delta$ and $R^1\pi_*\mathcal O_U$ is locally free, so no base-change torsion is present. The skyscraper term has no $H^1$. Taking cohomology in (9) therefore gives

$$
\tau:=h^0(Y,\mathcal T_Y^1)=m+(k-1)=k+m-1.
\tag{10}
$$

This is more than a sum of transverse $A_{k-1}$ parameters along the smooth curve. The $m$ independent crossing directions are additional global sections. A global perturbation of the defining function with $U$ fixed only visibly supplies their diagonal combination $t^{k-1}$. Independent directions at different crossings can require deformation of the ambient neighborhood or its gluing. Their globalization will be established below, rather than inferred from equation (8) alone.

## Dimension exhaustion lemma

The following observation isolates the global argument.

Let $f:X\to Y$ be a projective crepant resolution of a projective Gorenstein canonical local complete intersection threefold with trivial canonical bundle, where $X$ is a smooth projective Calabi–Yau threefold with $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$. Write $h=h^{2,1}(X)$ and $\tau=h^0(Y,\mathcal T_Y^1)$. If $Y$ has an actual smoothing to a smooth fiber $Z$ satisfying

$$
h^{2,1}(Z)=h+\tau,
\tag{11}
$$

then the full germ $\operatorname{Def}(Y)$ is smooth of dimension $h+\tau$, all its small smoothing fibers are deformation equivalent, and the map

$$
\operatorname{Ext}^1(\Omega_Y,\mathcal O_Y)
\longrightarrow H^0(Y,\mathcal T_Y^1)
$$

is surjective.

To prove this, first note that

$$
f_*T_X=T_Y. \tag{12}
$$

Contraction with the crepant volume form identifies $T_X$ with $\Omega_X^2$, and identifies $T_Y$ with the reflexive sheaf $\Omega_Y^{[2]}$. The extension theorem for differential forms on klt varieties gives $f_*\Omega_X^2=\Omega_Y^{[2]}$. If necessary, apply it on a higher log resolution and then push down to the smooth $X$. This proves (12) without assuming that automorphisms preserve a particular choice of small resolution. The cited extension statement is GKKP, Theorem 1.4. [Greb–Kebekus–Kovács–Peternell, *Differential forms on log canonical spaces*](https://sites.math.washington.edu/~kovacs/2013/papers/Greb_Kebekus_Kovacs_Peternell__Differential_forms_on_log_canonical_spaces.pdf)

Leray now gives an injection $H^1(Y,T_Y)\hookrightarrow H^1(X,T_X)$. The local-to-global deformation sequence gives

$$
\operatorname{embdim}\operatorname{Def}(Y)
\leq h^1(Y,T_Y)+\tau
\leq h+\tau. \tag{13}
$$

Versality is open for the global proper deformation problem. An ample bundle extends since $H^2(Y,\mathcal O_Y)=0$, so this can be applied in a polarized Hilbert presentation and then analytically. Near the smooth fiber $Z$, the base of the semiuniversal family has dimension at least $h^{2,1}(Z)$. There are no infinitesimal automorphisms, by (12) and $H^0(X,T_X)=H^0(X,\Omega_X^2)=0$. Thus (11) and (13) force dimension to equal embedding dimension at the distinguished point. Its analytic local ring is regular. [Stacks Project, Lemma 99.13.9, openness of versality for proper flat objects](https://stacks.math.columbia.edu/tag/0D1D)

Equality throughout (13) also forces

$$
h^1(Y,T_Y)=h,
$$

and surjectivity onto $H^0(\mathcal T_Y^1)$. Finally, the smooth-fiber locus in a sufficiently small representative of the smooth irreducible base is the complement of a proper analytic subset and is connected. Proper smoothness there gives deformation equivalence and constant Hodge numbers. This proves the lemma.

It also proves a useful jet statement. Choose a preimage in the full tangent space of any prescribed local deformation section. Smoothness of the base integrates it. The integrating arc can be chosen to avoid the discriminant away from its origin while retaining its first derivative: in local coordinates take $tv+t^2w$ for a suitable generic $w$. A nonzero analytic equation vanishing on the discriminant cannot vanish identically on every such arc. Thus each prescribed section can be the first-order local part of a genuine smoothing, even when it vanishes at every smooth point of the central singular curve.

## Global smoothing and every component

Perturb the Weierstrass coefficients of $\overline S_1$ slightly and generically. Its $I_k$ fiber separates into nodal fibers, the total Weierstrass surface becomes smooth, and its singular values avoid every singular value of the fixed $S_2$. The resulting fiber products form an actual flat projective deformation of $Y$ with smooth general fiber $Z$.

These smooth fiber products have Hodge pair $(19,19)$. They can also be deformed to the usual generic Schoen fiber product by splitting the remaining reducible fiber of $S_2$ while keeping the two sets of singular values disjoint. This explains the deformation class directly.

Equations (3) and (10) give the exact equality

$$
h^{2,1}(X)+h^0(Y,\mathcal T_Y^1)
=(20-k-m)+(k+m-1)=19=h^{2,1}(Z).
$$

The dimension exhaustion lemma therefore applies. It proves that the entire deformation germ of $Y$ is smooth and irreducible of dimension $19$, and that every small smoothing has Hodge pair $(19,19)$ and the same deformation class. It also proves the missing globalization statement for all the independent point sections in (9). No extra smoothing component can change the cost in (4).

The role of a point-supported first-order term can be seen directly for $k=2$. Locally consider

$$
xy=(zw-a\epsilon)(zw-b\epsilon),
\qquad a b(a-b)\ne0,\quad a+b\ne0.
\tag{14}
$$

For $\epsilon\ne0$ the fiber is smooth near the crossing. Its first-order perturbation is a nonzero multiple of $zw$, the point-supported class. At a smooth point of the central singular curve that first-order perturbation is locally trivial, but the higher-order term completes a smoothing. Consequently, point support of the tangent vector does not mean that an integrating family leaves the neighboring singular curve unsmoothed. The global lemma supplies the corresponding global integration with any specified crossing coefficients; equation (14) alone is only the local illustration.

For $k=2$, the Hodge gain has the exact decomposition

$$
G=m+1=
\underbrace{m}_{\text{crossing section}}
+\underbrace{1}_{\text{curve quotient section}}.
$$

This is an equality of the dimensions in the global deformation sequence and of the resulting Hodge gain, not an assertion that arbitrary local perturbations glue without adjustment.

## Nodal reduction and neutral remainder

The diagram (1) gives a geometric interpretation of the cost. Move the $I_m$ value of $S_2$ slightly away from the $I_k$ value of $S_1$, preserving the individual elliptic surfaces and using a small relative automorphism of the base. It produces a deformation of the entire diagram

$$
W_a\longrightarrow Y_a.
$$

At $a=0$ this is $W\to Y$. For general small $a\ne0$, $W_a$ is a smooth projective fiber product with Hodge pair $(19,19)$, whereas $Y_a$ has a uniform split $A_{k-1}$ singularity along a smooth elliptic fiber of $S_2$. The contraction $W_a\to Y_a$ is therefore neutral by the uniform genus-one theorem. [Uniform common-contraction theorem](uniform-an-common-contraction.md)

In the local coordinates used in (8), the relative base displacement has the form

$$
xy=(t-a)^k.
$$

Its first-order class is $-k\,t^{k-1}$, a nonzero diagonal combination of the $m$ point-supported directions in (9). Thus the crossing term has a concrete geometric meaning: it can move the singular curve from a nodal fiber to a smooth elliptic fiber. The extra point directions need not be diagonal, and their existence as global deformations follows from the preceding dimension argument.

Meanwhile $X\to W$ is the projective small resolution of $km$ nodes, and the same relative base displacement smooths $W$ to $W_a$. Its nodal Picard loss and gain are

$$
r=(k-1)(m-1),\qquad
km-r=k+m-1.
$$

These are exactly (4). Hence, at the level of the actual smooth deformation classes, the crossing transition is a nodal transition followed by a neutral elliptic divisorial transition. This uses the explicit singular partial resolution $W$ and its global deformation; it does not assume a chain of smooth primitive intermediates.

## Collision sum

The argument extends to finitely many common singular values, with pairs $I_{k_a}\times I_{m_a}$, all $k_a,m_a\geq2$, all other singular fibers of type $I_1$, and nonisogenous generic elliptic curves. Contract every nonidentity component in the indicated fibers of $S_1$ and take a projective small resolution of the original fiber product.

The neighborhoods of the resulting singular cycles are disjoint, so (9) and (10) add. Put

$$
G_{\mathrm{tot}}=\sum_{a=1}^s(k_a+m_a-1),
\qquad
\ell_{\mathrm{tot}}=\sum_{a=1}^s(k_a-1)(m_a-1).
$$

Then the source has Hodge pair $(19+\ell_{\mathrm{tot}},19-G_{\mathrm{tot}})$, the full target deformation germ is again smooth of dimension $19$, and every smoothing has Hodge pair $(19,19)$. Every crossing skyscraper direction globalizes. In particular,

$$
G_{\mathrm{tot}}\geq3s>0
$$

for a nonempty collision configuration. If $A=\sum_a(k_a-1)$ and $B=\sum_a(m_a-1)$, then $A+B=G_{\mathrm{tot}}-s$ and

$$
\ell_{\mathrm{tot}}
\leq AB
\leq\left\lfloor\frac{(G_{\mathrm{tot}}-s)^2}{4}\right\rfloor.
\tag{15}
$$

For the $k_a=2$ crossing family this sharpens to $\ell_{\mathrm{tot}}=G_{\mathrm{tot}}-2s$. These are cost bounds within the stated compact family; the rational-elliptic construction also forces $G_{\mathrm{tot}}\leq19$ because the source has nonnegative $h^{2,1}$.

## Scope boundary

The proof resolves the globalization problem for the specified compact crossing family. Its decisive equality is $h^{2,1}(X)+h^0(\mathcal T_Y^1)=19$, attained by an explicit global smoothing. The local calculation alone would not establish that equality, unobstructedness, or globalization of the independent point terms.

The theorem does not cover an arbitrary compact threefold obtained by gluing $xy=z^2w^2$ neighborhoods. In that setting, the equation line can twist, the thickened-curve quotient in (9) need not have the same global section count, and the existence of a smoothing attaining the tangent bound has not been proved. It also does not cover diagram monodromy, other enhancement points, additional exceptional surfaces over points, or an isogenous fiber-product setup without a separate dimension calculation.

Thus no nonneutral zero-gain counterexample is produced. Instead, this actual crossing family has strictly positive cost on every smoothing branch and an explicit reduction to a nodal transition with a neutral divisorial remainder. The unrestricted canonical zero-gain question remains open.
