# Period normalization on a product ALE bubble

Date: 2026-10-28. Status: conditional normalization theorem, quantitative period transport, and explicit failure of weaker hypotheses. The extraction of these hypotheses from an arbitrary noncollapsed Ricci-flat CY3 sequence remains open here.

## Result

A complete product bubble \(\mathbf C\times Y\), where \(Y\) is a smooth nontrivial ALE hyperkähler surface, does normalize inherited transverse periods if the rescaled holomorphic projection has a nonconstant globally Lipschitz limit. Such a limit is necessarily an affine multiple of the product coordinate. Compact root cycles then inherit the parallel hyperkähler period data, and a root with zero ambient Kähler period has nonzero inherited holomorphic period.

There are three separate hypotheses: the complete product bubble, survival of the particular root cycle on its smooth ALE factor, and a noncollapsing Lipschitz limit of the actual projection. None is replaced by knowing the tangent cone \(\mathbf C\times(\mathbf C^2/\Gamma)\). A counterexample below has an exactly complete and totally geodesic ALE central fiber in an exactly Ricci-flat product, yet its inherited holomorphic root period vanishes because the projection has unbounded differential.

## A Lipschitz harmonic function on an ALE surface

**Lemma 1.** Let \((Y,g_Y)\) be a smooth complete Ricci-flat ALE four-manifold with group at infinity \(\Gamma\subset SU(2)\), where \(\Gamma\ne\{1\}\). Every globally Lipschitz real harmonic function on \(Y\) is constant.

**Proof.** Fix \(o\in Y\), normalize \(u(o)=0\), and let \(L\) be a global Lipschitz constant. For \(R\to\infty\), consider

\[
(Y,R^{-2}g_Y,o),\qquad u_R=R^{-1}u.
\tag{1}
\]

The pointed spaces converge to the ALE asymptotic cone \(\mathbf R^4/\Gamma\). On compact annuli this is smooth convergence in ALE coordinates. The functions have the common Lipschitz bound \(L\), are zero at the base point, and converge subsequentially to a globally Lipschitz function \(u_\infty\), harmonic away from the vertex and satisfying \(u_\infty(0)=0\). Its pullback to \(\mathbf R^4\setminus\{0\}\) is bounded near the origin, hence the singularity is removable. The resulting entire harmonic function has growth at most one. Interior Euclidean derivative estimates make it affine. Its linear part is \(\Gamma\)-invariant, and every nonidentity element of \(SU(2)\) fixes no nonzero real vector. Hence \(u_\infty=0\).

Every subsequential blowdown therefore has zero function limit. Compactness gives

\[
\sup_{B(o,R)}|u|=o(R).
\tag{2}
\]

The usual interior gradient estimate for harmonic functions on a complete manifold with nonnegative Ricci curvature gives, for any fixed \(p\),

\[
|\nabla u|(p)\le \frac{C}{R}\sup_{B(p,2R)}|u-u(p)|=o(1).
\tag{3}
\]

Thus \(du=0\). The gradient-estimate consequence that sublinear harmonic functions are constant is recalled in the introduction of [Li, *Harmonic functions of linear growth on Kähler manifolds with nonnegative Ricci curvature*, 1995](https://archive.intlpress.com/site/pub/files/_fulltext/journals/mrl/1995/0002/0001/MRL-1995-0002-0001-a008.pdf). The ALE blowdown argument above supplies the required sublinear growth. ∎

This proof uses the metric ALE convergence, not a claim that an arbitrary bounded subharmonic function is constant. That latter claim is false in the dimensions at issue.

## A bounded projection is the product coordinate

Let \(Y\) now carry its hyperkähler complex structure \(I\), Kähler form \(\omega_I\), and compatible parallel holomorphic form

\[
\sigma=\omega_J+i\omega_K.
\]

Put the product Calabi–Yau structure on

\[
M=\mathbf C_s\times Y,\qquad
g_M=|ds|^2+g_Y,\qquad
\Omega_M=ds\wedge\sigma.
\tag{4}
\]

**Lemma 2.** Every globally Lipschitz holomorphic map \(F:M\to\mathbf C\) is

\[
F(s,y)=a s+b,\qquad a,b\in\mathbf C.
\tag{5}
\]

**Proof.** For fixed \(y\), the entire function \(s\mapsto F(s,y)\) has bounded derivative, so it is affine:

\[
F(s,y)=a(y)s+b(y).
\]

Both coefficient functions are holomorphic on \(Y\). For any tangent vector \(v\) to \(Y\), the bound

\[
|s\,da(v)+db(v)|\le L|v|\qquad\text{for every }s\in\mathbf C
\]

forces \(da=0\). The real and imaginary parts of \(b\) are globally Lipschitz harmonic functions on \(Y\), hence are constant by Lemma 1. ∎

If \(F\) is nonconstant, then \(a\ne0\). Its relative form is exactly \(a^{-1}\sigma\):

\[
\Omega_M=dF\wedge(a^{-1}\sigma).
\tag{6}
\]

Thus the period normalization follows from the differential bound on the actual limiting projection. There is no assumption that the finite-scale transverse fibers themselves have complete ALE metrics.

## Quantitative transport of a surviving root

Let \((X_i,g_i,I_i,\Omega_i)\) be Ricci-flat Calabi–Yau threefolds, with \(\Omega_i\) normalized to one fixed metric norm. They may be compact. Let \(r_i>0\) be blow-up length scales, and choose phases so that on an exhaustion of \(M=\mathbf C\times Y\), embeddings \(\Phi_i\) give smooth convergence

\[
\Phi_i^*(r_i^{-2}g_i,I_i,r_i^{-3}\Omega_i)
\longrightarrow(g_M,I_M,ds\wedge\sigma).
\tag{7}
\]

Suppose the neighborhoods in question carry actual holomorphic maps \(\pi_i\) to a curve. In local target coordinates centered at \(\pi_i(p_i)\), let \(t_i\) denote those maps. Choose nonzero complex normalizing constants \(c_i\) and set

\[
f_i=c_i^{-1}t_i.
\tag{8}
\]

Assume the maps pulled back by \(\Phi_i\) converge smoothly on compact sets to a nonconstant globally Lipschitz holomorphic map \(F\) on \(M\). By Lemma 2, after translating \(s\),

\[
F=a s,\qquad a\ne0.
\tag{9}
\]

A convenient sufficient input for the convergence assumption is a common Lipschitz bound for \(f_i\) in the rescaled metrics on domains exhausting \(M\), together with a base-point value bound and a positive lower bound for \(|df_i|\) at one point whose geometry converges smoothly. Local harmonic estimates then give subsequential smooth convergence and keep the limit nonconstant. The lower bound is separate from the upper bound.

Fix a root \(\alpha\in H_2(Y,\mathbf Z)\), represented by a compact smooth singular cycle \(\gamma\), and assume its corresponding root class in the fiber \(t_i=0\) is represented by compact cycles \(\gamma_i\) converging in the above charts to \(\{0\}\times\gamma\), with bounded mass. Smooth graph correction supplies such cycles when the fiber root marking agrees with the product marking: \(f_i\to as\) and \(a\ne0\) allow the implicit-function construction on a compact neighborhood of \(\gamma\). The agreement of the root marking is an explicit topological input.

Let \(\tau_i\) denote the actual inherited relative form, with

\[
\Omega_i=dt_i\wedge\tau_i.
\]

Then its correctly rescaled form is

\[
\widehat\tau_i=c_i r_i^{-3}\tau_i,
\qquad r_i^{-3}\Omega_i=df_i\wedge\widehat\tau_i.
\tag{10}
\]

Consequently, on the corresponding fibers,

\[
\widehat\tau_i\longrightarrow a^{-1}\sigma,
\qquad
c_i r_i^{-3}\int_{\gamma_i}\tau_i
\longrightarrow a^{-1}\int_\gamma\sigma.
\tag{11}
\]

The formula follows by contracting \(r_i^{-3}\Omega_i\) with a vector field \(V_i\) satisfying \(df_i(V_i)=1\). One can choose \(V_i\to a^{-1}\partial_s\) on every compact subset. Only the restriction of the contraction to the fiber is needed.

If the actual Kähler periods vanish, then

\[
0=r_i^{-2}\int_{\gamma_i}\omega_i
\longrightarrow\int_\gamma\omega_I=0.
\tag{12}
\]

Kronheimer's necessary nondegeneracy condition for smooth ALE hyperkähler metrics gives

\[
p_\alpha:=\int_\gamma\sigma\ne0.
\tag{13}
\]

The precise condition is that the three real Kähler periods cannot all vanish on any root; see [Yan, arXiv:2310.10979v2, §2.1, Theorem 2.4](https://arxiv.org/html/2310.10979v2#S2.SS1), recalling Kronheimer's Theorem 1.2. Therefore (11) proves \(\int_{\gamma_i}\tau_i\ne0\) for all sufficiently large \(i\).

For an explicit error statement, identify the corrected cycle with a fixed parametrized cycle \(\gamma\) of mass \(A\). If the pullback of the two-form in (10) differs from \(a^{-1}\sigma\) on its tangent two-planes by at most \(\varepsilon_i\) in comass, then

\[
\left|c_i r_i^{-3}\int_{\gamma_i}\tau_i-a^{-1}p_\alpha\right|
\le A\varepsilon_i,
\tag{14}
\]

and hence

\[
\left|\int_{\gamma_i}\tau_i\right|
\ge\frac{r_i^3}{|c_i|}
\left(\frac{|p_\alpha|}{|a|}-A\varepsilon_i\right).
\tag{15}
\]

The error bound is substantive only relative to the nonzero root period at this scale. In the natural base-length normalization \(c_i=r_i\), the unscaled lower bound is of order \(r_i^2\). For a fixed smooth ALE limit and a fixed finite ADE root system, one can choose compact representatives for all roots and take the minimum of the finitely many positive ratios \(|p_\alpha|/(|a|A_\alpha)\). A varying family approaching a root hyperplane need not have a common positive minimum.

## A complete ALE fiber does not itself normalize the form

Here is an explicit stronger version of the distortion issue in [the local period note](ade-period-regularity.md). Take the smooth affine quadric

\[
Y_r=\{z_1^2+z_2^2+z_3^2=r^2\},\qquad r>0,
\]

with its complete exact ALE hyperkähler metric in the smoothing complex structure. Scale its compatible parallel holomorphic form to be the standard residue \(\sigma_r\). Its real vanishing sphere \(\gamma_r\) has

\[
\int_{\gamma_r}\omega_I=0,\qquad
\int_{\gamma_r}\sigma_r=2\pi r.
\]

Give \(M=\mathbf C_s\times Y_r\) the exact product metric and parallel volume form \(ds\wedge\sigma_r\). For \(a>0\), define the global holomorphic submersion

\[
\pi(s,z)=s e^{-iaz_3}.
\tag{16}
\]

It is a submersion because its \(s\)-derivative never vanishes. Its central fiber \(s=0\) is exactly complete ALE and totally geodesic. Nevertheless

\[
ds\wedge\sigma_r=d\pi\wedge(e^{iaz_3}\sigma_r),
\qquad
\int_{\gamma_r}e^{iaz_3}\sigma_r=\frac{2\pi}{a}\sin(ar).
\tag{17}
\]

For \(ar=\pi\), the inherited holomorphic root period is zero. The first identity uses \(dz_3\wedge\sigma_r=0\) on the complex surface. Every fiber is the graph \(s=t e^{iaz_3}\) over \(Y_r\); its induced metric dominates \(g_Y\), so it is complete, and its Kähler class differs from \([\omega_I]\) by an exact term. Thus all root Kähler periods remain zero. Only the central induced metric is asserted to be Ricci-flat ALE.

This is compatible with Lemma 2: \(d\pi\) is unbounded, already along the central fiber, because \(|\partial_s\pi|=|e^{-iaz_3}|\) is unbounded on \(Y_r\). The required bounded differential is not a decorative regularity assumption. The example also shows that complete ALE geometry and total geodesy of one fiber do not suffice without normalizing the transverse base coordinate.

## Why the tangent cone is not the product theorem

Yang Li constructed a complete Ricci-flat Kähler metric on \(\mathbf C^3\) with maximal volume growth and tangent cone at infinity

\[
\mathbf C\times(\mathbf C^2/\mathbf Z_2).
\tag{18}
\]

See [Li, *A new complete Calabi–Yau metric on \(\mathbf C^3\)*, Inventiones Mathematicae 217 (2019), abstract and main construction](https://archive.ymsc.tsinghua.edu.cn/pacm_download/452/10507-Li2019_Article_ANewCompleteCalabiYauMetricOnM.pdf), also [arXiv:1705.07026](https://arxiv.org/abs/1705.07026). The complete manifold cannot be \(\mathbf C\times Y\) for a nontrivial ALE hyperkähler surface \(Y\): its second homology is zero, whereas \(H_2(Y)\) is a nonzero root lattice. This is an obstruction to the inference from a split asymptotic cone to a split bubble. It does not claim that this example occurs in a normalized noncollapsed rank-one compact degeneration.

The known general polarized bubble theorem also does not automatically supply (7)–(12). [Sun, *Bubbling of Kähler-Einstein metrics*, arXiv:2303.11309v2, §1 and §5.2](https://arxiv.org/html/2303.11309v2) proves finite termination for a fixed noncollapsed polarized setting and explicitly discusses the additional difficulties without that polarization control. Even in its setting, finite termination is not a theorem that every relevant bubble splits as \(\mathbf C\times\mathrm{ALE}\), or that every chosen transverse root survives in one smooth product factor.

## Exact remaining condition

To rule out an alleged zero inherited period in the closed-tube argument, it would be enough to prove the following extraction statement for every sequence of roots with zero period: after choosing a point and a scale, the root survives as a root in a smooth complete ALE factor of a product bubble, while the actual projections have a nonconstant Lipschitz limit on that product. Equations (11)–(13) would then be a contradiction.

One scale may leave smaller roots collapsed into orbifold points. Passing to a further scale is useful only if it retains the chosen root marking and the normalized projection map. Pointwise curvature bubbling, finite root rank, or finite termination of an unrelated bubble tree does not by itself give those identifications. The missing theorem is therefore a root-specific extraction and map-control statement, not an assumption that every finite-scale transverse fiber is complete ALE.

## A current enhancement model

[Langlais–Majewski, arXiv:2609.08978v1, 8 September 2026](https://arxiv.org/pdf/2609.08978v1), Theorems A/B on p. 3, constructs complete Calabi–Yau metrics on the two small conifold resolutions, with infinity cone \(\mathbf C\times A_1\), degenerating to a conically singular conifold metric; Proposition 5.14 on pp. 54–55 proves polynomial convergence to the Stenzel cone at the node. Section 6.1, pp. 55–56, motivates this by compact gluing data

\[
\eta_s=s\,d\theta+\operatorname{Re}\alpha,
\qquad \alpha\in H^0(\Sigma,K_\Sigma).
\tag{19}
\]

For \(g(\Sigma)>1\), a generic \(\alpha\) has simple zeros. The smooth gluing regime has \(s\ne0\); compact singular gluing at \(s=0\) is an expectation in that paper. Section 6.2, pp. 56–57, uses full hyperkähler McKay data and an equivariant universal family, so the compatible period normalization is supplied by construction. It does not extract that datum from every Gromov–Hausdorff limit.

Here is a local deduction identifying the corresponding cap topology, separate from the paper's metric theorem. In the normalized \(A_1\) family, the Weyl-invariant smoothing parameter is the square of the root period, up to a nonzero constant: the direct residue calculation gives \(P(t)=2\pi\sqrt t\). If a root period in a local base coordinate \(u\) has a zero of order \(m\), write \(P(u)=2\pi u^m v(u)\), with \(v(0)\ne0\). After changing \(u\) holomorphically, the total hypersurface is

\[
z_1^2+z_2^2+z_3^2-u^{2m}=0.
\tag{20}
\]

For \(m=1\) this is an ordinary double point. Every \(m\ge1\) gives an isolated hypersurface singularity of complex dimension three; its Milnor smoothing has the homotopy type of a bouquet of three-spheres, hence has \(H^2=0\), by [Milnor, *Singular Points of Complex Hypersurfaces*, Theorem 6.5](https://www.jstor.org/stable/j.ctt1bd6kvv). The Jacobian algebra has dimension \(2m-1\), so there are \(2m-1\) spheres. Thus normalized root-period zeros can lead to caps satisfying the favorable vanishing-cohomology condition used by the carrier argument. This conclusion requires the actual hypersurface smoothing cap; it does not apply to a small-resolution cap, and it does not derive the normalized model (20) from a generic transverse tangent cone.
