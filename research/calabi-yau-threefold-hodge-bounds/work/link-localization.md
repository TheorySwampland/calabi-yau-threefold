# Localization for a two-boundary K3 link

Date: 2026-10-12. Status: automatic torus action and fixed-locus formula derived below. The later [divisor budget](link-divisor-budget.md) bounds these fixed-locus contributions without a boundary-blowup classification; the [conic bound](link-conic-bound.md) provides a complementary route.

## Hypothesis

Let \(V\) be a smooth projective complex threefold with two disjoint smooth K3 divisors \(D_0,D_\infty\), and suppose

\[
K_V+D_0+D_\infty\sim0.
\]

Assume also that \(V\) is birational to a \(\mathbb P^1\)-bundle over a K3 surface. This birational description is an explicit hypothesis here. It gives

\[
h^{1,0}(V)=0,\qquad h^{2,0}(V)=1.
\]

Write \(D=D_0+D_\infty\).

## Automatic multiplicative group action

Choose a nonzero logarithmic volume form \(\Omega\), with simple poles on \(D\) and no zeros, and a nonzero holomorphic two-form \(\sigma\) on \(V\). Since

\[
T_V(-D)\simeq T_V\otimes K_V\simeq\Omega_V^2,
\]

the equation

\[
\iota_v\Omega=\sigma
\]

defines a global vector field \(v\) vanishing pointwise on \(D\). Moreover

\[
h^0(V,T_V(-D))=h^{2,0}(V)=1.
\]

The restriction \(\sigma|_{D_i}\) is nonzero for both \(i=0,\infty\). To see this, use

\[
0\longrightarrow K_V\longrightarrow\mathcal O_V
\longrightarrow\mathcal O_{D_0}\oplus\mathcal O_{D_\infty}
\longrightarrow0.
\]

Here \(H^2(V,K_V)=H^1(V,\mathcal O_V)^*=0\). The resulting restriction map identifies \(H^2(V,\mathcal O_V)\) with the kernel of

\[
H^2(D_0,\mathcal O_{D_0})\oplus H^2(D_\infty,\mathcal O_{D_\infty})
\longrightarrow H^3(V,K_V).
\]

The latter map is Serre dual to restriction of constants and is nonzero on each summand. Its one-dimensional kernel projects nontrivially to each summand. Hodge theory gives the claimed nonvanishing for \(\sigma\).

Locally along a boundary component, write

\[
\Omega=\frac{dx}{x}\wedge dy\wedge dz,\qquad
\sigma=f\,dy\wedge dz+dx\wedge(a\,dy+b\,dz).
\]

Then

\[
v=xf\,\partial_x-xb\,\partial_y+xa\,\partial_z.
\]

The derivative of \(v\) on the normal line of the boundary is multiplication by \(f|_{x=0}\). This is the ratio of two nowhere-zero holomorphic two-forms on the K3, hence is a nonzero constant.

Let \(G\) be the identity component of the algebraic automorphism subgroup fixing \(D\) pointwise. Its Lie algebra is \(H^0(T_V(-D))\), so \(\dim G=1\). The action on a boundary normal line gives a character \(G\to\mathbb G_m\) whose differential is nonzero. A connected one-dimensional algebraic group with such a character is \(\mathbb G_m\). Thus \(V\) carries a faithful algebraic \(\mathbb C^*\)-action fixing both boundaries, and \(v\) generates it up to a nonzero scalar.

Holomorphic forms on a smooth projective variety are closed. Cartan's formula gives

\[
\mathcal L_v\Omega=d(\iota_v\Omega)=d\sigma=0
\]

on \(V\setminus D\), hence meromorphically on \(V\). Therefore the action preserves \(\Omega\).

## Fixed component and weight

The two boundary divisors are the source and sink of the action. Indeed, a fixed divisor has an open attracting cell for one of the two orientations, and there is only one open attracting cell in either orientation. Their normal weights are \(+1\) and \(-1\), after choosing an orientation of the faithful action. For this standard property of a faithful action with divisorial source and sink, see [Occhetta–Romano–Solá Conde–Wiśniewski, Remark 3.2](https://arxiv.org/pdf/1911.12129#page=12).

There is no fixed surface in \(V\setminus D\): at a point of such a surface, the tangent weights would be \(0,0,a\) with \(a\ne0\), contradicting invariance of the nowhere-zero volume form on the complement.

Every interior fixed curve \(C_j\) is smooth, and its two normal weights sum to zero. They are in fact \(+1,-1\). If they were \(a,-a\) with \(|a|>1\), a nontrivial root of unity would act trivially on the full tangent space at a point of the curve. Finite-order local linearization would make it act trivially near that point and therefore on all of \(V\), contradicting faithfulness.

At an isolated fixed point, the three nonzero tangent weights satisfy

\[
w_1+w_2+w_3=0.
\]

Hence either one or two weights are positive. No claim that isolated fixed points are absent is made. In particular, their possible occurrence must be retained in any topological estimate.

## Exact topological formula

Let \(C_1,\ldots,C_k\) be the interior fixed curves, with genera \(g_1,\ldots,g_k\). Let \(p_1\) and \(p_2\) be the numbers of isolated fixed points with respectively one and two positive tangent weights.

The Białynicki–Birula decomposition, in the homological form recalled in [Occhetta–Romano–Solá Conde–Wiśniewski, Theorem 2.4](https://arxiv.org/pdf/1911.12129#page=6), gives the Poincaré polynomial

\[
P_V(t)
=(1+t^2)P_{\mathrm{K3}}(t)
+\sum_{j=1}^k t^2P_{C_j}(t)
+p_1t^2+p_2t^4.
\]

Since

\[
P_{\mathrm{K3}}(t)=1+22t^2+t^4,
\qquad
P_{C_j}(t)=1+2g_jt+t^2,
\]

Poincaré duality \(b_2(V)=b_4(V)\) implies \(p_1=p_2=:p\). Consequently

\[
\begin{aligned}
b_2(V)&=23+k+p,\\
b_3(V)&=2\sum_{j=1}^k g_j,\\
e(V)&=48+\sum_{j=1}^k(2-2g_j)+2p.
\end{aligned}
\]

The motivic version of the decomposition gives the corresponding direct sum of rational Hodge structures with Tate shifts; see [Brosnan, Theorem 3.5](https://math.umd.edu/~pbrosnan/Papers/bb.pdf). In particular, if \(S\) is either boundary K3, then

\[
h^{1,1}(V)=21+k+p,\qquad
h^{2,1}(V)=\sum_j g_j,\qquad
\rho(V)=\rho(S)+1+k+p.
\]

Thus the relevant complexity is the number \(k+p\) and the total genus \(\sum_jg_j\). The action gives an exact description of where the topology occurs; it does not by itself bound either quantity.

## Boundary normal does not determine topology

There is a simple counterexample to any proposed exact formula for \(e(V)\) using only the two boundary normal classes.

Start with a split \(\mathbb P^1\)-bundle over a projective K3 surface \(S\), with boundary normals \(H\) and \(-H\). Choose smooth curves \(C_1,C_2\subset S\) and a smooth curve \(C\in|C_1+C_2|\).

* Blow up \(C\) in the first boundary once.
* Alternatively, blow up \(C_1\) and then \(C_2\) in the successive strict transforms of that boundary.

Blowing up a curve contained in one boundary preserves the relation \(K_V+D_0+D_\infty=0\). Each strict boundary remains isomorphic to \(S\), because the center is Cartier inside the boundary. The two constructions therefore have the same boundary normal classes

\[
H-C_1-C_2,\qquad -H.
\]

However, the blowup formula and adjunction on a K3 give

\[
e(\operatorname{Bl}_C V)=e(V)+e(C),
\qquad e(C)=-C^2.
\]

Their Euler characteristics differ by

\[
e(V_{\mathrm{two}})-e(V_{\mathrm{one}})
=(C_1+C_2)^2-C_1^2-C_2^2
=2C_1\cdot C_2.
\]

Their second Betti numbers differ by one. For example, one may take \(C_1,C_2\) general in a very ample class \(B\), and \(C\) general in \(|2B|\), so all required smooth curves exist and the Euler difference is \(2B^2>0\).

This example leaves open boundedness for fixed normal data. An effective degree budget can bound the number and genera of centers without determining them uniquely.

## Structural gap

For links obtained by successive smooth boundary-curve blowups of a split bundle, the total effective correction is

\[
E=\sum_i C_i=-N_{D_0/V}-N_{D_\infty/V}
\]

after identifying the two K3 boundaries. A bound on \(A\cdot E\), for a fixed ample class \(A\), controls the number and genera of those centers. The corresponding restricted construction is treated separately in the topology-budget analysis.

A suitable global factorization into boundary blowups and topology-preserving modifications is not proved here. An automatic \(\mathbb G_m\)-action does not supply that factorization on its own.

In particular, one cannot silently assume that every isolated fixed point can be removed by a projective equivariant flop, or that every resulting intermediate model remains in the required smooth projective category. Likewise, the source and sink being isomorphic K3 surfaces does not by itself put the action into the more restrictive “bordism” class or the small-rank classification of the cited paper.

The established result of this note is the action and the fixed-locus formula. The later [divisor-budget proof](link-divisor-budget.md) bypasses the factorization issue: it proves effectivity of the normal defect and bounds extra divisors and fixed-curve genera by its ample degree. Together with bounded final caps, it bounds the smoothing Hodge pairs for arbitrary smooth disjoint-K3 chains containing the specified Bini–Favale end. The [conic-bound proof](link-conic-bound.md) offers another route. These results remain restricted to that chain construction class and do not settle unrestricted Calabi–Yau Hodge boundedness.
