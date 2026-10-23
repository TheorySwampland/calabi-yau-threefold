# The geometric source inside singular-cone tangent cohomology

Date: 2026-10-23. Status: a new deduction from cotangent-complex descent, depth at the cone vertex, and the previously established semismall direct-image formula; pending independent mathematical review. The cone comparison does not require a local complete intersection hypothesis. The source injection applies in every negative weight on the semismall representative whose exceptional-divisor resolutions have irregularity at most one.

## Result

Let $f:X\to Y$ be a projective crepant birational morphism from a smooth projective strict Calabi–Yau threefold to a normal canonical threefold. Thus $K_X\simeq\mathcal O_X$, $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$, $K_Y\simeq\mathcal O_Y$, and $Rf_*\mathcal O_X\simeq\mathcal O_Y$. Let $A$ be ample Cartier on $Y$, put $H=f^*A$, and form the full section ring

$$
R=\bigoplus_{n\ge0}H^0(Y,A^n),\qquad
C=\operatorname{Spec}R,\qquad
U=C\setminus\{v\}.
\tag{1}
$$

Write $L_Y=L_{Y/\mathbf C}$ for the full cotangent complex and

$$
T_R^i(k)=\operatorname{Ext}_R^i(L_{R/\mathbf C},R)_k,
\qquad
\mathcal T_Y^1=\mathcal Ext_Y^1(L_Y,\mathcal O_Y).
$$

There are canonical identifications, for every integer $k$,

$$
\boxed{T_R^1(k)\simeq\operatorname{Ext}_Y^1(L_Y,A^k),}
\tag{2}
$$

and a natural geometric source map

$$
\beta_k:H^1(X,T_X(kH))\longrightarrow T_R^1(k).
\tag{3}
$$

The map (3) is the tangent map obtained by deforming the smooth punctured line bundle over $X$ and taking its affinization. In particular it lands in actual cone deformations.

Assume now that every fibre of $f$ has dimension at most one. For each exceptional prime divisor $E_i$, resolve it and take the Stein factorization

$$
\widetilde E_i\longrightarrow C_i\xrightarrow{\nu_i}Y,
\qquad d_i=\deg\nu_i^*A>0.
\tag{4}
$$

The curves $C_i$ are smooth and $g(C_i)=q(\widetilde E_i)$. For every positive integer $m$ satisfying

$$
md_i>2g(C_i)-2\quad\text{for every }i,
\tag{5}
$$

the map $\beta_{-m}$ is injective. Consequently

$$
\boxed{
q(\widetilde E_i)\le1\text{ for every }i
\quad\Longrightarrow\quad
H^1(X,T_X(-mH))\hookrightarrow T_R^1(-m)
\quad(m\ge1).
}
\tag{6}
$$

This assertion does not identify the source with the whole cone tangent space. The additional part is controlled by the local-to-global map in (25) below.

## The punctured full section cone

The full section ring is essential in (1). Its puncture is the genuine $\mathbf G_m$-torsor

$$
\pi:U=\operatorname{Spec}_Y\!\left(\bigoplus_{n\in\mathbf Z}A^n\right)\longrightarrow Y,
\qquad
\pi_*\mathcal O_U=\bigoplus_{n\in\mathbf Z}A^n.
\tag{7}
$$

No generation-in-degree-one assumption is needed. Indeed, for a nonzero homogeneous section $s\in H^0(Y,A^d)$, the degree-$j$ part of $R_s$ is $H^0(Y_s,A^j)$: a section on $Y_s$ extends after multiplication by a sufficiently high power of $s$. The affine opens $Y_s$ cover $Y$, and the corresponding $D(s)$ cover $U$. This identifies the two sides of (7) by their graded coordinate algebras. The morphism $\pi$ is smooth and affine, but $U$ is generally singular because $Y$ is singular.

Kawamata–Viehweg vanishing, Serre duality, and the strict Calabi–Yau condition give

$$
H^1(Y,A^n)=H^2(Y,A^n)=0
\qquad(n\in\mathbf Z).
\tag{8}
$$

For $n>0$ use the canonical singularities and $K_Y\simeq\mathcal O_Y$; for $n<0$ use duality on the Cohen–Macaulay Gorenstein threefold $Y$; for $n=0$ use rational singularities and $Rf_*\mathcal O_X=\mathcal O_Y$. The same vanishings hold on $X$ for $nH$ by projection formula. Equation (7) implies $H^1(U,\mathcal O_U)=H^2(U,\mathcal O_U)=0$. Ampleness also gives $H^0(Y,A^n)=0$ for $n<0$, so $R\simeq\Gamma(U,\mathcal O_U)$. The local-cohomology sequence at the vertex therefore yields

$$
H_{R_{>0}}^a(R)=0\quad(a<4),\qquad
\operatorname{depth}_{R_{>0}}R=4.
\tag{9}
$$

## Restriction across the vertex

For any finitely generated positively graded algebra of depth at least $d$ at its vertex, cotangent cohomology restricts isomorphically to the puncture in degrees $i\le d-2$, and injectively in degree $d-1$. This remains true if its cotangent complex is not perfect.

Here is the relevant proof. Choose a graded finite-free representative $P^\bullet$ of $L_R$, bounded above with $P^j=0$ for $j>0$; it may be unbounded on the left. Such a representative exists by cotangent-complex finiteness and pseudo-coherence; see [Stacks, Tag 08PZ](https://stacks.math.columbia.edu/tag/08PZ), [Tag 066E](https://stacks.math.columbia.edu/tag/066E), and [Tag 064U](https://stacks.math.columbia.edu/tag/064U). The complex $D^\bullet=\operatorname{Hom}_R(P^\bullet,R)$ is bounded below, with each $D^b$ a finite sum of shifts of $R$. A finite Čech complex for the vertex, tensored with $D^\bullet$, has local-cohomology terms $H^a_{R_{>0}}(D^b)=0$ for $a<d$. Its first-quadrant spectral sequence gives

$$
H^j(R\Gamma_{R_{>0}}D^\bullet)=0\quad(j<d).
$$

The Čech direction is bounded, so no convergence or infinite-product issue occurs. Apply the support triangle and use localization of the cotangent complex. These steps are [Stacks, Tag 0952](https://stacks.math.columbia.edu/tag/0952), [Tag 0A6T](https://stacks.math.columbia.edu/tag/0A6T), and [Tag 08SF](https://stacks.math.columbia.edu/tag/08SF). The result is

$$
T_R^i\xrightarrow{\sim}
\operatorname{Ext}_U^i(L_U,\mathcal O_U)
\quad(i=0,1,2)
\tag{10}
$$

under (9), respecting every weight. This proof compares derived Ext on the singular puncture. It does not replace that group by $H^i(U,T_U)$.

## The descended Atiyah triangle

The transitivity triangle for the torsor (7) is equivariant for its $\mathbf G_m$-action. Since its relative cotangent bundle is canonically generated by $d\log t$, it has the form

$$
\pi^*L_Y\longrightarrow L_U\longrightarrow\mathcal O_U
\longrightarrow\pi^*L_Y[1].
$$

Equivariant descent along a torsor gives an object $\mathcal E_A$ on $Y$ with $\pi^*\mathcal E_A\simeq L_U$ and a triangle

$$
L_Y\longrightarrow\mathcal E_A\longrightarrow\mathcal O_Y
\xrightarrow{\eta_A}L_Y[1].
\tag{11}
$$

The class $\eta_A$ is the Atiyah class of the line bundle, with the sign fixed by the choice of fibre coordinate and the identification of the relative generator with $1$. Reversing that sign changes none of the kernels or isomorphisms used below. Locally the assertion follows from the transition formula $d\log(g_{ij}t)=d\log t+d\log g_{ij}$. The cotangent transitivity triangle is [Stacks, Tag 08QR](https://stacks.math.columbia.edu/tag/08QR), and its derived Atiyah interpretation is [Stacks, Section 92.19](https://stacks.math.columbia.edu/tag/09DF).

Because the torsor grading is the one in (7), descent and affine pushforward give

$$
\operatorname{Ext}_U^i(L_U,\mathcal O_U)_k
\simeq\operatorname{Ext}_Y^i(\mathcal E_A,A^k).
\tag{12}
$$

This can be computed weight by weight on finite-free resolutions; it does not require exchanging an unrestricted direct sum with derived Hom. Apply $R\operatorname{Hom}_Y(-,A^k)$ to (11). Its degree-one segment is

$$
H^1(Y,A^k)\longrightarrow
\operatorname{Ext}_Y^1(\mathcal E_A,A^k)
\longrightarrow\operatorname{Ext}_Y^1(L_Y,A^k)
\longrightarrow H^2(Y,A^k).
\tag{13}
$$

Equations (8), (10), and (12) prove (2), including weight zero. In degree two the precise assertion is

$$
T_R^2(k)\simeq
\ker\!\left[
\operatorname{Ext}_Y^2(L_Y,A^k)
\xrightarrow{\eta_A\,lrcorner\,}H^3(Y,A^k)
\right],
\tag{14}
$$

where the arrow is Yoneda composition with $\eta_A$. For $k>0$ the last group vanishes, and this is the whole $\operatorname{Ext}^2$ group. For $k\le0$ the kernel condition must be retained. Thus (2) does not justify replacing every cone obstruction group by $H^2(Y,T_Y\otimes A^k)$ or by the whole $\operatorname{Ext}_Y^2(L_Y,A^k)$.

## Construction of the source map

The differential $Lf^*L_Y\to L_X=\Omega_X^1$, duality, and $Rf_*\mathcal O_X\simeq\mathcal O_Y$ define

$$
\kappa:Rf_*T_X\longrightarrow
R\mathcal Hom_Y(L_Y,\mathcal O_Y).
\tag{15}
$$

Twisting by $A^k$ and taking degree-one hypercohomology gives (3) via (2). Its degree-zero sheaf map is the isomorphism

$$
f_*T_X\simeq T_Y.
\tag{16}
$$

Indeed extension of reflexive two-forms gives $f_*\Omega_X^2=\Omega_Y^{[2]}$, and compatible volume forms identify these sheaves with $f_*T_X$ and $T_Y$. The extension input is [Greb–Kebekus–Kovács–Peternell, Theorem 1.4](https://arxiv.org/abs/1003.2913); its use for the present contraction is recorded in [the locally trivial cutoff](nef-big-locally-trivial-weight-cutoff.md#cartier-descent-and-tangent-pushforward).

To see directly that this is a map of geometric deformation tangent spaces, put

$$
P=\operatorname{Spec}_X\!\left(\bigoplus_{n\in\mathbf Z}\mathcal O_X(nH)\right)
=X\times_YU.
$$

The scheme $P$ is smooth. Its ordinary Atiyah sequence and the analogues of (8) on $X$ give

$$
H^1(P,T_P)_k\simeq H^1(X,T_X(kH)).
\tag{17}
$$

The map $g:P\to U$ is the base change of $f$, so $Rg_*\mathcal O_P=\mathcal O_U$. Its deformations can therefore be pushed down to $U$. The naturality of the cotangent transitivity triangle and the identity $f^*A=H$ show that the tangent map obtained this way is (15), after (12)–(13).

Equivalently, let $h:P\to C$ be the canonical affinization map. We have $\Gamma(P,\mathcal O_P)=R$ and $H^1(P,\mathcal O_P)=0$. Since $C$ is affine and $h$ is quasi-compact and separated, these imply

$$
h_*\mathcal O_P=\mathcal O_C,
\qquad R^1h_*\mathcal O_P=0.
\tag{18}
$$

[Cynk–van Straten, *Small Resolutions and Non-Liftable Calabi–Yau Threefolds*, Theorem 3.1](https://arxiv.org/pdf/0804.0668#page=2) pushes any Artinian deformation of $P$ to a preferred deformation of $C$: on each affine open, take functions on its inverse image. Vanishing of $R^1h_*\mathcal O_P$ gives flatness. The theorem does not require $h$ to be proper. Restricting this construction to $U$ recovers the pushdown along $g$, so (10) identifies its tangent map uniquely with $\beta_k$. The construction is functorial for the grading and hence preserves weights. This verifies that the comparison is with the actual cone deformation problem, rather than just with an abstract Ext group.

## The exact source kernel

Write

$$
\mathcal M=R^1f_*T_X,
\qquad
\mu=\mathcal H^1(\kappa):\mathcal M\longrightarrow\mathcal T_Y^1,
\qquad
\mathcal K=\ker\mu.
\tag{19}
$$

For every integer $k$ there is an exact sequence

$$
\boxed{
0\longrightarrow H^0(Y,\mathcal K\otimes A^k)
\longrightarrow H^1(X,T_X(kH))
\xrightarrow{\beta_k}T_R^1(k).
}
\tag{20}
$$

To prove it, take the homotopy fibre $\mathcal F_f=\operatorname{Cone}(\kappa)[-1]$. Both sides of (15) have no negative cohomology, and (16) is an isomorphism. Consequently

$$
\mathcal H^j(\mathcal F_f)=0\quad(j\le0),\qquad
\mathcal H^1(\mathcal F_f)=\mathcal K.
$$

Thus $\mathbb H^1(Y,\mathcal F_f\otimes A^k)=H^0(Y,\mathcal K\otimes A^k)$. The global degree-zero map induced by (15) is also an isomorphism, so the triangle for $\mathcal F_f$ gives precisely (20). Transitivity also identifies $\mathcal F_f$ with $Rf_*R\mathcal Hom_X(L_{X/Y},\mathcal O_X)$, but no smoothness or local complete intersection assertion about $Y$ is needed for this argument.

## Semismall injection

Suppose every fibre has dimension at most one. Relative cohomological dimension gives $R^2f_*\Omega_X^1=0$. Positive-twist Leray and Serre vanishing then give $H^2(X,\Omega_X^1(mH))=0$ for $m\gg0$. Serre duality on $X$ yields

$$
H^1(X,T_X(-mH))=0\quad(m\gg0).
\tag{21}
$$

It follows from (20) that $\mathcal K$ has no nonzero zero-dimensional subsheaf. Otherwise such a subsheaf would have a nonzero global section after every twist by $A^{-m}$, contradicting (21).

Let $\mathcal P\subset\mathcal M$ be its maximal zero-dimensional subsheaf. The [semismall cotangent direct-image theorem](semismall-cotangent-direct-image.md) identifies

$$
\mathcal M/\mathcal P\simeq
\bigoplus_i(\nu_i)_*\omega_{C_i},
\qquad g(C_i)=q(\widetilde E_i).
\tag{22}
$$

This includes monodromy and special points of the image curves. Since $\mathcal K\cap\mathcal P=0$, it gives an injection

$$
\mathcal K\hookrightarrow
\bigoplus_i(\nu_i)_*\omega_{C_i}.
\tag{23}
$$

Under (5), every line bundle $\omega_{C_i}\otimes\nu_i^*A^{-m}$ has negative degree, so has no global section. Equations (20) and (23) prove (6).

The argument also proves, without the low-genus hypothesis, the sheaf injection

$$
\boxed{\mu|_{\mathcal P}:\mathcal P\hookrightarrow\mathcal T_Y^1.}
\tag{24}
$$

Thus the zero-dimensional part of $R^1f_*T_X$ is not killed by blowdown. Eventual source vanishing forces any source kernel to live entirely in the curve part; the low-genus assumption removes its negatively twisted global sections. No length bound for $\mathcal P$ is used.

## The remaining local-to-global term

The local-to-global spectral sequence for $R\mathcal Hom_Y(L_Y,A^{-m})$ gives

$$
0\longrightarrow H^1(Y,T_Y\otimes A^{-m})
\longrightarrow T_R^1(-m)
\longrightarrow H^0(Y,\mathcal T_Y^1\otimes A^{-m})
\xrightarrow{\delta_m}H^2(Y,T_Y\otimes A^{-m}).
\tag{25}
$$

This sequence is valid without a local complete intersection assumption. If $Y$ is a local complete intersection, its cotangent complex has amplitude $[-1,0]$ and there are no local cotangent cohomology sheaves in degree at least two. In that case (25) continues through $\operatorname{Ext}_Y^2(L_Y,A^{-m})$, $H^1(Y,\mathcal T_Y^1\otimes A^{-m})$, and $H^3(Y,T_Y\otimes A^{-m})$. The middle group in this continuation is the full $Y$-Ext group; the cone obstruction group is the kernel specified in (14).

For the actual minimum selector with $V=H^3\ge137$, $c=c_2(X)\cdot H\le2V+24$, and the generic representative with $q(\widetilde E_i)\le1$, the [uniform source cutoff](nef-big-negative-weight-uniform-vanishing.md) gives

$$
H^1(X,T_X(-mH))=0\quad(m\ge7).
\tag{26}
$$

Together, (6) and (26) place any nonzero geometric source class in an actual nonzero cone tangent space of weight $-1,\ldots,-6$. They do not force such a class to exist. The [locally trivial cutoff](nef-big-locally-trivial-weight-cutoff.md) also gives $H^1(Y,T_Y\otimes A^{-m})=0$ for $m\ge7$, so in that range the exact remaining whole-cone assertion is

$$
\boxed{T_R^1(-m)=\ker\delta_m\quad(m\ge7).}
\tag{27}
$$

A local section of $\mathcal T_Y^1\otimes A^{-m}$, including a section supported at a special point, gives a cone first-order deformation exactly when $\delta_m$ annihilates it. There is a further useful refinement. Naturality of the Leray and cotangent local-to-global spectral sequences under (15) gives, up to the common convention for spectral-sequence signs,

$$
\delta_m\circ H^0(\mu\otimes A^{-m})
=d_2:H^0(Y,\mathcal M\otimes A^{-m})
\longrightarrow H^2(Y,T_Y\otimes A^{-m}).
\tag{28}
$$

Under the low-genus condition, (22) gives $H^0(Y,\mathcal M\otimes A^{-m})=H^0(Y,\mathcal P\otimes A^{-m})$ for every $m\ge1$. When the source vanishes as in (26), the Leray exact sequence makes $d_2$ injective. Thus $\delta_m$ is injective on all sections of the subsheaf $\mu\mathcal P\subset\mathcal T_Y^1$. Equations (24), (27), and the quotient sequence give

$$
\boxed{
T_R^1(-m)\hookrightarrow
H^0\!\left(Y,(\mathcal T_Y^1/\mu\mathcal P)\otimes A^{-m}\right)
\quad(m\ge7)
}
\tag{29}
$$

in the actual generic range. This removes from the residual tangent calculation the point-supported local deformation directions that come from $R^1f_*T_X$. It does not assert that $\mu\mathcal P$ is all the zero-dimensional torsion of $\mathcal T_Y^1$; the quotient in (29) can retain such torsion.

For each fixed ring, finite generation of $T_R^1$ implies eventual vanishing of its negative graded pieces, but this supplies no uniform threshold across the family under investigation. Controlling the remaining $\ker\delta_m$, or proving a sufficiently strong extension theorem using the source image alone, remains separate work.
