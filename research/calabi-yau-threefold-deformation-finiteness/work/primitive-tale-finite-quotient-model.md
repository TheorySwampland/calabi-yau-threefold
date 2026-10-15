# A simply connected quartic TALE threefold from an elliptic quotient

Date: 2026-10-16. Batch 32 exploration. Status: a new application of a published existence theorem, with the topology and primitive obstruction calculated below; awaiting independent review.

There are nonflat simply connected complete Ricci-flat Kähler threefolds with a global parallel holomorphic volume form and a full TALE end of cone dimension four. An explicit construction resolves the three isolated singularities of

\[
X_0=(\mathbb C^2\times E_\zeta)/\langle\zeta\rangle,
\qquad
\zeta=\exp(2\pi i/3),
\qquad
E_\zeta=\mathbb C/(\mathbb Z+\mathbb Z\zeta),
\tag{1}
\]

where the generator multiplies all three complex coordinates by \(\zeta\). The construction has three compact exceptional \(\mathbb P^2\)'s and therefore fails the original condition that \(j:H_c^2(M;\mathbb R)\to H^2(M;\mathbb R)\) vanishes. Consequently, finite fundamental group cannot be excluded using TALE asymptotics and the global volume form alone. The primitive condition is essential.

## The complex manifold

Give \(\mathbb C^2\times E_\zeta\) its flat product metric. The action in (1) is isometric and preserves

\[
\Omega_0=dz_1\wedge dz_2\wedge dw,
\tag{2}
\]

because \(\zeta^3=1\). A point is fixed only if \(z_1=z_2=0\) and \((1-\zeta)w\in\mathbb Z+\mathbb Z\zeta\). The latter equation has three solutions on the elliptic curve, since multiplication by \(1-\zeta\) has degree three. Thus \(X_0\) has exactly three singular points, all of type \(\frac13(1,1,1)\).

The local quotient \(\mathbb C^3/\langle\zeta I\rangle\) is the affine cone over the third Veronese embedding of \(\mathbb P^2\). Blowing up its vertex gives the total space of \(\mathcal O_{\mathbb P^2}(-3)\). This is crepant, as its canonical bundle is

\[
\pi^*\bigl(K_{\mathbb P^2}\otimes\mathcal O_{\mathbb P^2}(3)\bigr)
\cong\mathcal O.
\tag{3}
\]

Blow up the three vertices to obtain a smooth projective-over-\(X_0\) crepant resolution \(M\to X_0\), with disjoint exceptional surfaces \(D_1,D_2,D_3\cong\mathbb P^2\), each of normal bundle \(\mathcal O(-3)\). The form (2) extends to a nowhere-vanishing holomorphic three-form on \(M\).

## Complete metric and full TALE estimates

[Santoro, Theorems 1.1 and 1.2](https://arxiv.org/pdf/0902.0595v3#page=2) give complete Ricci-flat Kähler metrics on crepant resolutions of complete Calabi–Yau varieties whose singularities are compactly supported and whose regular ends have bounded sectional curvature and polynomial growth. For an \(\mathrm{ALF}_k\) end in complex dimension \(n\), Theorem 1.2 gives a potential with leading term \(Cr^{2+k-2n}\), with a remainder whose derivatives have strictly faster polynomial decay. The theorem was published in [Communications in Contemporary Mathematics 16 (2014), 1450003](https://doi.org/10.1142/S0219199714500035). Here \(k\) denotes the real fiber dimension; the source's terminology differs from the usual four-dimensional labels.

The hypotheses hold directly for (1). The singular set is finite; the regular end is flat; unit balls have a uniform volume lower bound outside a compact set; and large balls have volume comparable to \(R^4\). Its cross-section is

\[
Y=(S^3\times E_\zeta)/\langle\zeta\rangle
\longrightarrow S^3/\langle\zeta\rangle,
\tag{4}
\]

a smooth flat two-torus bundle. The scalar action on \(S^3\) is free. Thus this is the \(n=3,k=2\) case of the theorem, with flat reference metric \(g_0\). Applying the stated potential asymptotics gives

\[
|\nabla_0^a(g-g_0)|_{g_0}=O(r^{-4-a}),
\qquad
|\nabla_0^a\operatorname{Rm}(g)|_g=O(r^{-6-a}),
\qquad a\ge0.
\tag{5}
\]

The Monge–Ampère construction fixes the volume to a constant multiple of \(\Omega_0\wedge\overline{\Omega_0}\), so the extended holomorphic volume form is parallel. Completeness follows from the existence theorem, or from uniform equivalence to the complete reference end together with smoothness on the compact core.

For clarity, (5) implies the full Chen–Li TALE hypotheses, including short-loop holonomy. Choose a fixed sufficiently small \(\kappa>0\). A loop based at radius \(r\) of length at most \(\kappa r\) stays in a comparable-radius annulus. A lift to the product cover cannot connect a point to its nontrivial \(\mu_3\)-translate: the base displacement of such a translate is \(\sqrt3\,r\), up to uniformly controlled metric comparison. Thus the loop's endpoint transformation is a pure torus translation, whose reference holonomy is the identity. The connection difference has norm \(O(r^{-5})\), and integration along the loop gives holonomy error \(O(r^{-4})\). Curvature satisfies the TALE bound with \(K(r)=Cr^{-4}\), which has finite logarithmic integral. The tangent cone is \(\mathbb R^4/\mu_3\), and volume growth is quartic.

## The fundamental group is trivial

Put \(\Lambda=\mathbb Z+\mathbb Z\zeta\). On the universal affine cover \(\mathbb C^3\), the orbifold group is

\[
\Gamma=\Lambda\rtimes\mu_3,
\qquad
(\lambda,\zeta^a)(z_1,z_2,w)
=(\zeta^az_1,\zeta^az_2,\zeta^aw+\lambda).
\tag{6}
\]

The fixed-point set of nonidentity elements is discrete. Its complement in \(\mathbb C^3\) is simply connected, so the fundamental group of the regular locus of \(X_0\) is \(\Gamma\). Each singular-point link is \(S^5/\mu_3\). Replacing its cone by a neighborhood of the exceptional \(\mathbb P^2\) kills the corresponding stabilizer subgroup: the replacement retracts to the simply connected \(\mathbb P^2\).

Every affine element \((\lambda,\zeta)\) has a fixed point, namely

\[
(z_1,z_2,w)=\left(0,0,\frac{\lambda}{1-\zeta}\right).
\tag{7}
\]

All these stabilizers occur as conjugates of the three local stabilizers. Van Kampen therefore kills every \((\lambda,\zeta)\). In particular, it kills \((0,\zeta)\), and then

\[
(\lambda,1)=(\lambda,\zeta)(0,\zeta)^{-1}
\tag{8}
\]

shows that all translations are killed. Hence \(\pi_1(M)=1\). The manifold is nonflat: a complete simply connected flat six-manifold is Euclidean and has sextic, rather than quartic, volume growth.

The linear torus monodromy in (4) still has order three. Thus the end local system does not extend across this simply connected core. This is an actual geometric realization of nonextendible finite end monodromy, rather than merely an abstract topological possibility.

## Why the primitive condition excludes the model

Let \(e_i\in H_c^2(M;\mathbb Z)\) be the compactly supported Thom class of \(D_i\), and let \(\ell_j\subset D_j\) be a projective line. The normal bundle calculation gives

\[
\int_{\ell_j}j(e_i)
=D_i\cdot\ell_j
=-3\delta_{ij}.
\tag{9}
\]

Therefore the image of \(j\) over \(\mathbb R\) has dimension at least three. In particular, the original primitive hypothesis fails, without passing to any cover. The compact exceptional surfaces supply the topology through which the order-three end local system fails to extend.

This example settles the existence question with finite fundamental group when \(j=0\) is omitted. It does not supply a primitive finite-group example or exclude a more general filling with \(j=0\). [The holomorphic-filling note](primitive-tale-holomorphic-quotient-filling.md) proves that projective resolutions of finite quotients with compact singular set necessarily contain a compact exceptional divisor. It also proves a broader conditional exclusion: a proper holomorphic extension of the actual torus end fibration to any normal complex surface forces virtually \(\mathbb Z^2\) fundamental group when compact divisors are absent. The remaining primitive finite-group case therefore requires a filling for which that holomorphic extension fails or is unavailable.
