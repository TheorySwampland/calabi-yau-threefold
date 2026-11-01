# Boundary projection and a four dimensional carrier

Date: 2026-11-01. Status: new conditional carrier theorem and relative smoothing argument, awaiting independent review. A controlled extension of the boundary projection remains a geometric hypothesis.

## Result

The interior bundle hypothesis in [the closed-edge carrier theorem](metric-edge-four-cycle.md) can be removed. Keep a fixed controlled regular core whose boundary components are oriented rational-homology-three-sphere bundles over closed oriented surfaces. If the boundary Kähler class is nonzero on each component, it suffices that each boundary projection extend to a uniformly Lipschitz map on the corresponding filling.

The extension may have arbitrary critical fibers. The filling need not have an ADE topology, be a bundle, or have vanishing second or fourth cohomology. Rank one makes its fourth-homology image in the whole threefold zero directly. Smooth regular level sets of an extension then supply four-dimensional caps, and coarea bounds their mass.

The result gives a bounded-mass nonzero integral four-cycle and hence a bound for the primitive ample cube. It is a weaker sufficient geometric condition, not a production of the projection extensions from a general Ricci-flat limit.

## A supported class vanishes globally

**Lemma 1.** Let \(X\) be a closed oriented smooth six-manifold with \(b_2(X)=1\). Let \(W\subset X\) be a compact codimension-zero submanifold with boundary \(V\). If a class \(u\in H^2(X,\mathbf R)\) has nonzero restriction to \(V\), then

\[
H_4(W,\mathbf R)\longrightarrow H_4(X,\mathbf R)
\quad\text{is zero}.
\tag{1}
\]

**Proof.** Poincaré–Lefschetz duality identifies \(H_4(W,\mathbf R)\) with \(H^2(W,V;\mathbf R)\). Under duality on \(X\), the homology inclusion corresponds to extension by zero

\[
j_!:H^2(W,V;\mathbf R)\longrightarrow H^2(X,\mathbf R).
\tag{2}
\]

Every class in its image restricts to zero on \(V\). For example, represent a relative class by a closed form supported away from the boundary and extend that form by zero. The restriction map from the one-dimensional space \(H^2(X,\mathbf R)\) to \(H^2(V,\mathbf R)\) is injective, because it does not kill \(u\). Thus (2) is zero, proving (1). ∎

In particular, this lemma does not assert \(H_4(W)=0\). Its conclusion only concerns the image in the compact manifold. No property of the topology or intersection form inside \(W\) is used.

## A Lipschitz extension supplies a controlled cap

**Lemma 2.** Fix a closed Riemannian surface \((\Sigma,h_\Sigma)\). Let \((W,g)\) be any compact smooth Riemannian six-manifold with boundary \(V\), and let \(p:V\to\Sigma\) be smooth. Suppose \(p\) extends to an \(L\)-Lipschitz map \(\pi:W\to\Sigma\), using the intrinsic Riemannian distance on \(W\). There is a smooth extension \(\widetilde\pi\), equal to \(p\) composed with normal projection on a boundary collar, such that

\[
|d\widetilde\pi|_{\rm op}\le C_\Sigma(L+1).
\tag{3}
\]

The constant is independent of the geometry of \(W\), the radius of its collar, and its topology. The collar radius may depend on \(W\).

**Proof.** Choose a sufficiently narrow inward normal collar \(V\times[0,\delta]\) such that its projection \(P\) to \(V\), equipped with the induced boundary metric, satisfies \(|dP|\le2\). Put \(q=p\circ P\). Since \(p\) is the boundary restriction of \(\pi\), \(|dp|\le L\), so \(|dq|\le2L\).

Fix a smooth embedding \(e:\Sigma\hookrightarrow\mathbf R^N\) and a smooth tubular retraction \(R\) to \(\Sigma\). All constants associated to these fixed choices depend only on the target. If \(t\) is inward normal distance, the original extension and the constant-normal extension satisfy

\[
|e\pi-eq|\le C_\Sigma Lt.
\tag{4}
\]

Interpolate between \(eq\) and \(e\pi\) with a smooth cutoff that changes from zero to one on a collar of width comparable to \(\delta\). The derivative of the cutoff is \(O(\delta^{-1})\), while (4) is \(O(L\delta)\) there. Thus the derivative of the interpolated map is bounded by \(C_\Sigma L\), uniformly in \(\delta\). Choose \(\delta\) small enough that the interpolation remains in the fixed tubular neighborhood, and compose with \(R\). This gives a Lipschitz map \(\Psi:W\to\Sigma\) that equals \(q\) near the boundary and has derivative bound \(C_\Sigma L\).

It remains to smooth in the interior while retaining the boundary collar. Cover the region requiring smoothing by sufficiently small coordinate balls in which the metric is uniformly comparable with the Euclidean metric. Mollify the Euclidean components of \(e\Psi\), keeping the already smooth function unchanged on a smaller collar. Local derivative bounds are at most a fixed multiple of the Lipschitz bound. For a smooth partition of unity \((\rho_b)\), choose the local approximation errors \(\varepsilon_b\) so small that

\[
\sum_b |d\rho_b|\varepsilon_b\le1.
\tag{5}
\]

This is possible regardless of how small the charts are or how many occur. If \(f_b\) are the local approximations, the identity

\[
d\!\left(\sum_b\rho_bf_b\right)
=\sum_b\rho_b\,df_b
+\sum_b d\rho_b\,(f_b-e\Psi)
\tag{6}
\]

gives a uniform derivative bound. Choose the approximation errors also small enough to remain inside the tubular neighborhood. Composing with \(R\) gives (3), while preserving \(q\) on the smaller collar. ∎

The scalar smoothing principle used in this construction is also [Azagra–Ferrera–López-Mesas–Rangel, *Smooth approximation of Lipschitz functions on Riemannian manifolds*, Theorem 1](https://arxiv.org/pdf/math/0602051#page=2). The relative collar construction above records why preserving the exact boundary values does not require a uniform collar radius. No uniform curvature or injectivity-radius assumption is inserted into the smoothing step.

**Corollary 3.** Assume in addition that \(W\) and \(\Sigma\) are oriented and that \(p\) is a smooth bundle with closed oriented three-dimensional fiber. There is a compact oriented smooth four-manifold \(F\subset W\), possibly disconnected, such that for some \(y\in\Sigma\),

\[
\partial F=p^{-1}(y),
\qquad
\operatorname{Mass}_g(F)
\le
\frac{C_\Sigma^2(L+1)^2\operatorname{Vol}_g(W)}
{\operatorname{Area}_{h_\Sigma}(\Sigma)}.
\tag{7}
\]

**Proof.** Apply Lemma 2. The smooth map \(\widetilde\pi\) is a submersion on its boundary collar, since it equals \(p\circ P\) there. Every regular value of its interior restriction therefore gives a properly embedded oriented four-manifold

\[
F_y=\widetilde\pi^{-1}(y),
\qquad \partial F_y=p^{-1}(y),
\]

with the compatible boundary orientation. Its interior can contain additional closed components; include all of them in its mass. Sard's theorem gives regular values of full area measure. The smooth coarea formula gives

\[
\int_\Sigma\operatorname{Mass}_g(F_y)\,dA(y)
=\int_W J_2\widetilde\pi\,dV_g
\le C_\Sigma^2(L+1)^2\operatorname{Vol}_g(W).
\tag{8}
\]

Some regular value satisfies (7). No condition on the critical fibers is needed. ∎

In particular, a smooth extension makes every boundary fiber null-homologous in \(W\): one regular fiber bounds directly, and all boundary fibers are homologous through a sweep in the fixed boundary bundle. Lemma 2 therefore gives this conclusion for a Lipschitz extension as well.

## Projection carrier theorem

Let \((X_i,g_i,\omega_i,H_i)\) be smooth projective strict Calabi–Yau threefolds of Picard number one, with \(H_i\) a primitive positive generator modulo torsion, and normalize

\[
d_i=H_i^3,
\qquad [\omega_i]=d_i^{-1/3}c_1(H_i),
\qquad \int_{X_i}\omega_i^3=1.
\tag{9}
\]

The metrics may be Ricci-flat, but the theorem only uses their Kähler property and the stated bounds.

Assume a fixed compact smooth six-manifold \(K\), with metric \(h\), has embeddings \(f_i:K\hookrightarrow X_i\) as codimension-zero cores \(K_i\), with

\[
f_i^*g_i\le L_K^2h.
\tag{10}
\]

Suppose

\[
\partial K=\coprod_{a=1}^{m}V_a,
\qquad
\overline{X_i\setminus\operatorname{int}K_i}
=\coprod_{a=1}^{m}W_{a,i},
\qquad \partial W_{a,i}=f_i(V_a).
\tag{11}
\]

For each \(a\), fix a smooth oriented bundle

\[
L_a^3\longrightarrow V_a\xrightarrow{p_a}\Sigma_a,
\qquad
H_*(L_a,\mathbf Q)\simeq H_*(S^3,\mathbf Q),
\tag{12}
\]

over a closed connected oriented Riemannian surface \(\Sigma_a\). The core marking identifies this fixed bundle with the boundary of \(W_{a,i}\), with compatible boundary and fiber orientations. Assume

\[
[\omega_i]|_{f_i(V_a)}\ne0,
\qquad
p_a\circ f_i^{-1}
\text{ extends to }\pi_{a,i}:W_{a,i}\to\Sigma_a,
\qquad
\operatorname{Lip}(\pi_{a,i})\le L.
\tag{13}
\]

**Theorem 4.** There is a finite constant \(C\), independent of \(i\), and an integral Lipschitz four-cycle \(Z_i\) such that

\[
[Z_i]\ne0\in H_4(X_i,\mathbf R),
\qquad
\operatorname{Mass}_{g_i}(Z_i)\le C.
\tag{14}
\]

Consequently \(d_i\le(2C)^3\).

**Proof.** Strictness and Picard number one give \(b_2(X_i)=b_4(X_i)=1\). If \(H_4(K,\mathbf R)\to H_4(X_i,\mathbf R)\) is nonzero, a member of a fixed finite integral basis gives a nonzero cycle of bounded mass by (10). It remains to treat indices for which this image is zero.

Lemma 1 and the first condition in (13) show, for every \(a\), that

\[
H_4(W_{a,i},\mathbf Q)\longrightarrow H_4(X_i,\mathbf Q)
\quad\text{is zero}.
\tag{15}
\]

The oriented rational-sphere bundle has

\[
H_3(V_a,\mathbf Q)\simeq\mathbf Q,
\tag{16}
\]

generated by a boundary fiber. This follows from its homology spectral sequence: in total degree three only the oriented fiber term survives, because the base has dimension two and the fiber has no rational homology in degrees one or two. Corollary 3 shows that this generator maps to zero in \(H_3(W_{a,i},\mathbf Q)\).

The Mayer–Vietoris sequence, (15), and the vanishing of the core image now give

\[
H_4(X_i,\mathbf Q)
\xrightarrow{\sim}
\ker\left[
\bigoplus_a H_3(V_a,\mathbf Q)
\longrightarrow H_3(K,\mathbf Q)
\right].
\tag{17}
\]

The map to the third homology of the fillings has disappeared because the boundary fibers bound. The kernel on the right is fixed and nonzero. Choose a nonzero rational kernel vector and clear denominators. Choose once and for all an oriented reference fiber \(\Lambda_a\subset V_a\). Multiplying the kernel vector by a fixed integer to kill any resulting torsion in \(H_3(K,\mathbf Z)\), obtain integers \(n_a\), not all zero, and an integral Lipschitz four-chain \(A\) in the fixed core satisfying

\[
\partial A=\sum_a n_a\Lambda_a.
\tag{18}
\]

For each \(a,i\), Corollary 3 supplies an oriented four-manifold \(F_{a,i}\subset W_{a,i}\) whose boundary is the fiber over some \(y_{a,i}\), and

\[
\operatorname{Mass}_{g_i}(F_{a,i})
\le
\frac{C_{\Sigma_a}^2(L+1)^2}
{6\operatorname{Area}(\Sigma_a)}.
\tag{19}
\]

Here \(\operatorname{Vol}_{g_i}(W_{a,i})\le1/6\) follows from (9). In the fixed boundary bundle, sweep the reference fiber to the fiber over \(y_{a,i}\) along a path of bounded length. A fixed smooth bundle connection gives such sweeps of bounded \(h\)-mass: the base, fibers, boundary metric, and connection are all fixed and compact. Their \(g_i\)-masses are bounded by (10). Let \(B_{a,i}\) be the resulting integral four-chain in the marked boundary, oriented so that

\[
\partial B_{a,i}=\partial F_{a,i}-f_i(\Lambda_a).
\tag{20}
\]

Triangulate each smooth fiber and sweep compatibly with its boundary; the number of simplices need not be uniform because their total mass is already bounded. Then

\[
Z_i=f_i(A)+\sum_a n_aB_{a,i}-\sum_a n_aF_{a,i}
\tag{21}
\]

is an integral closed four-chain of uniformly bounded mass. Its connecting class under (17) is, up to the common sign convention, the selected nonzero vector \(\sum_a n_a[\Lambda_a]\). Hence it is nonzero in real fourth homology.

Finally, integral Poincaré duality and rank one imply that any nonzero real class represented by an integral four-cycle is \(m\operatorname{PD}(H_i)\) modulo torsion, with \(m\in\mathbf Z\setminus\{0\}\). The Kähler calibration gives

\[
\operatorname{Mass}_{g_i}(Z_i)
\ge\left|\int_{Z_i}\frac{\omega_i^2}{2}\right|
=\frac{|m|}{2}d_i^{1/3}
\ge\frac12d_i^{1/3}.
\tag{22}
\]

This proves the asserted degree bound. ∎

## A bounded energy variant

The proof requires only uniformly bounded masses for suitable regular level sets. Therefore the Lipschitz-extension condition in (13) may instead be replaced by actual smooth extensions, agreeing with \(p_a\) on the boundary, for which

\[
\int_{W_{a,i}}J_2\pi_{a,i}\,dV_{g_i}\le E_a<\infty.
\tag{23}
\]

The boundary map is already a submersion, so a value regular for the interior also gives a properly embedded four-manifold with the required boundary. Coarea replaces (19) by \(E_a/\operatorname{Area}(\Sigma_a)\).

In particular, (23) follows from a uniform Dirichlet-energy bound

\[
\frac12\int_{W_{a,i}}|d\pi_{a,i}|_{\rm HS}^2\,dV_{g_i}\le E_a,
\tag{24}
\]

because for a map to a surface its two singular values satisfy

\[
J_2\pi=\sigma_1\sigma_2
\le\frac{\sigma_1^2+\sigma_2^2}{2}
=\frac12|d\pi|_{\rm HS}^2.
\]

This variant assumes actual smooth extensions. It does not claim that arbitrary Sobolev maps can be smoothed while preserving their boundary values, homotopy class, and energy.

## Geometric scope

The new theorem retains the fixed controlled boundary bundle and its nonzero Kähler period, while replacing the entire transverse bundle inside each filling by a single controlled map to the surface. Interior singular fibers, changes of fiber topology, and additional interior homology cause no difficulty for this proof. The vanishing of \(H_4\) for complete affine bubbles is not used.

The projection extension remains substantive. A splitting map defined on an outer neck does not automatically extend to all of its filling with bounded Lipschitz constant or energy. The present theorem also does not produce closed surface bases, or identify the required boundary fibration when exceptional strata are present. These remain production questions for a general noncollapsed Ricci-flat limit.

Thus the previous closed-edge theorem has a strictly weaker replacement for its carrier conclusion, with the original note left intact. No general primitive-degree bound or unrestricted deformation-finiteness result is asserted.
