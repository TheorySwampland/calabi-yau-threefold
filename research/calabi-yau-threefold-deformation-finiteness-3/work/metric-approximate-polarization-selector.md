# A selector from approximate integral polarization

Date: 2026-11-01. Status: new peak-section adaptation and conditional selector theorem, awaiting independent review. The local primitive and inherited topology-source assumptions are retained explicitly.

## Result

The [approximate polarization](metric-cech-polarization.md) can be followed by a cone peak construction even though its curvature is not pointwise positive. The critical \(L^3\) error supplies a global bundle-valued solver; the stronger \(L^p\) control, \(p>3\), supplies the section gradient estimate. Together they permit transfer of a nonzero section value from a regular cone point to the actual centre.

**Theorem 1.** Let \(X_i\) be smooth projective strict CY threefolds with normalized Ricci-flat volume and uniformly bounded diameter, converging to a compact noncollapsed metric limit \(Z\). Assume the local \(L^2\)-primitive hypothesis and the inherited realization-free one-form gap used in [metric-cech-polarization.md](metric-cech-polarization.md#result). Then \(\eta(X_i)\) is bounded along this sequence.

No analytic realization of \(Z\), initial holomorphic map, or pointwise positivity of the approximate curvature is assumed. The conclusion concerns the original smooth varieties. This does not prove the local primitive hypothesis or the unrestricted finiteness proposition.

The proof uses a pointed peak lemma and a common-power argument. The latter matters because separately chosen rational approximations need not define powers of one fixed line bundle.

## A pointed peak lemma

Consider smooth compact Ricci-flat Kähler threefolds \((Y_i,h_i,p_i)\) with one scalar Sobolev constant

\[
\|f\|_3^2\le S(\|df\|_2^2+\|f\|_2^2),
\tag{1}
\]

and uniform noncollapse on every fixed-radius ball. Their total volumes and diameters need not be bounded above. Let \(L_i\) be Hermitian holomorphic line bundles, with normalized Chern forms \(\theta_i\), satisfying, for one fixed \(3<p<4\),

\[
\theta_i=\omega_{h_i}+e_i,\qquad
\|e_i\|_3+\|e_i\|_p\longrightarrow0,\qquad
|\Lambda_{h_i}\theta_i|\le T.
\tag{2}
\]

**Lemma 2.** After a subsequence, there are constants \(K,B,b>0\), independent of \(i\), and integers \(1\le k_i\le K\) with holomorphic sections

\[
s_i\in H^0(Y_i,L_i^{k_i}),\qquad
\|s_i\|_{L^2(k_i h_i)}\le B,\qquad
|s_i(p_i)|\ge b.
\tag{3}
\]

The constants may depend on the pointed limit and one tangent cone. No global upper volume bound is used.

For each fixed integer \(k\), the curvature error of \(L_i^k\), measured in \(kh_i\), has norms

\[
\|ke_i\|_{L^3(kh_i)}=k\|e_i\|_3,\qquad
\|ke_i\|_{L^p(kh_i)}=k^{3/p}\|e_i\|_p.
\tag{4}
\]

Thus the [global bundle gap](metric-cech-polarization.md#the-bundle-gap-is-uniform-after-rescaling) and [section gradient theorem](metric-section-gradient.md) apply eventually to every fixed finite collection of powers, with common positive gap and gradient constants. The Sobolev lower-order coefficient improves under this rescaling. Write these constants as \(\lambda>0\) and \(C_\nabla\).

Pointed compactness first gives a complete noncollapsed Ricci-flat metric limit \((W,p)\). This first limit need not be a cone. Choose a tangent cone \(C(Y)\) at \(p\), using further integer metric scalings \(k_\nu\to\infty\). On compact regular subsets, the Kähler metrics and complex structures converge smoothly as \(\nu\to\infty\). The fixed annulus, cutoff and holonomy power bound below determine a geometric tolerance \(\delta>0\). Choose one sufficiently large \(k_\nu\) meeting that tolerance, and keep it fixed thereafter. The corresponding embeddings into \(Y_i\) have error at most \(C\delta+o_i(1)\) from the cone data; they converge to the selected region of \(k_\nu W\), not exactly to the cone.

The remaining construction is described below. Its geometric cutoff and finite-power framework is the one in [Donaldson–Sun, §§3.2.1–3.2.3](https://arxiv.org/pdf/1206.2609v1#page=9). The changes needed for \(L^p\) curvature error are made explicit rather than applying their exactly polarized theorem directly.

## Connection control on the full annulus

Fix a compact smooth annular domain in the regular cone, with angular domain \(Y_\varepsilon\Subset Y^{\rm reg}\). Smooth the corners, or work with a slightly larger domain. The model Gaussian line bundle is trivial and has normalized Chern form \(\omega_C\). Its holomorphic frame has norm \(\exp(-c r^2)\), where \(c>0\) is the fixed curvature-normalization constant.

Pull back a candidate bundle and its connection from \(Y_i\). On a fixed enlarged annulus \(V\), the difference from the model curvature has \(L^p\) norm at most \(C\delta+o_i(1)\): the chosen cone approximation bounds the metric contribution, and (4) controls the remaining error.

Here is the required gauge argument. On a fixed compact smooth domain, the de Rham classes of closed forms have a norm bounded by their \(L^p\) norm. The image of integral cohomology modulo torsion is a lattice. Therefore a sufficiently small curvature difference has zero real cohomology class. Hodge theory on this fixed domain supplies a smooth real one-form \(a_i\) with

\[
da_i=\theta_i^{\rm pullback}-\omega_C,\qquad
\|a_i\|_{W^{1,p}(V)}
\le C_V\|\theta_i^{\rm pullback}-\omega_C\|_{L^p(V)}.
\tag{5}
\]

The boundary condition and harmonic normalization can be fixed once on \(V\). The actual curvatures are smooth; the estimate is uniform in their \(L^p\) size. Subtracting \(a_i\), with the corresponding normalization factor, leaves a flat connection on the difference bundle.

Since \(p>3\) in real dimension six, choose

\[
6<s<\frac{6p}{6-p}.
\]

Equation (5) gives \(\|a_i\|_{L^s(V)}\le C_V\delta+o_i(1)\). The flat connection is classified by

\[
\operatorname{Hom}(H_1(Y_\varepsilon,\mathbf Z),U(1)),
\]

a finite group times a finite-dimensional torus. A fixed power kills the finite factor; a finite pigeonhole argument makes some further bounded power as close to the identity as prescribed on the torus. These bounds depend on the fixed angular domain and the prescribed closeness, not on \(i\).

To preserve the model curvature after taking a power \(t\), pull back by the cone dilation
\(\mu_t(z)=t^{-1/2}z\).
The model satisfies \(\mu_t^*(t\omega_C)=\omega_C\). Choose the power bound \(m\) first on the angular domain, and enlarge only the inner radial interval so that all \(\mu_t\), \(1\le t\le m\), are defined. This does not change \(H_1\). A flat connection has the same character under these radial identifications. The nonflat error becomes \(t\mu_t^*a_i\), still small in \(L^s\), because the finitely many dilations are fixed smooth maps.

Consequently, for some \(t_i\le m\), a unitary bundle identification makes the connection of the pulled-back power \(L_i^{k_\nu t_i}\) as close to the Gaussian connection in \(L^s\) as needed. Write \(\eta>0\) for the prescribed flat-character tolerance, measured by the resulting connection norm on the original annulus. The full connection error is at most \(\eta+C_V\delta+o_i(1)\). Choose \(\eta\) first, hence \(m\) and \(V\), and then choose the geometric tolerance \(\delta\). The metrics and complex structures are simultaneously close on the fixed regular support. All power bounds remain fixed as \(i\to\infty\).

This full-dimensional argument is necessary: an \(L^p\) curvature bound on \(V\) does not justify restricting the curvature to a link slice or controlling its integral along each radial ray. Neither such operation is used in (5).

## Correction and the singular centre

The cone Gaussian section \(\sigma_0\) has a uniformly bounded \(L^2\) norm. Choose a regular point \(u_*\) at distance \(\rho\) from the vertex, where \(\rho>0\) is small enough for the final gradient estimate, and then a fixed regular ball \(D\ni u_*\).

There is a smooth cutoff \(\beta\), supported in a fixed regular annulus, equal to one near \(\overline D\), such that

\[
\sigma=\beta\sigma_0,\qquad
\|\sigma\|_2\le B_0,\qquad
|\sigma(u_*)|>3/4,\qquad
\|\bar\partial\sigma\|_2<\epsilon,
\qquad \bar\partial\sigma=0\text{ near }\overline D.
\tag{6}
\]

The cutoff uses the Gaussian at large radius, an ordinary small-radius cutoff at the vertex, and the zero two-capacity of the singular link. The error \(\epsilon\) can be made arbitrarily small after \(D\) has been fixed. This is the cone construction in Donaldson–Sun, Proposition 3.5 and Lemma 3.6.

Use the preceding unitary identification to transplant \(\sigma\) and extend it by zero to \(Y_i\), obtaining \(\sigma_i\) in the power \(L_i^{k_i}\), where
\(k_i=k_\nu t_i\le K:=k_\nu m\).
In the metric \(k_i h_i\), closeness on the regular support gives

\[
\|\sigma_i\|_2\le B_0+C\delta+o_i(1),\qquad
|\sigma_i(x_i)|>3/4,\qquad
\|\bar\partial\sigma_i\|_2<\epsilon+C\eta+C\delta+o_i(1),\qquad
\|\bar\partial\sigma_i\|_{L^s(D_i)}\le C\eta+C\delta+o_i(1).
\tag{7}
\]

The last estimate uses \(L^s\) connection closeness and the fact that the model section is holomorphic near \(D\). There is no requirement that the cutoff error be small in \(L^s\) near the singular cutoffs.

The global degree-one gap gives a minimal scalar correction

\[
\bar\partial u_i=\bar\partial\sigma_i,\qquad
\|u_i\|_2\le\lambda^{-1/2}(\epsilon+C\eta+C\delta+o_i(1)).
\tag{8}
\]

This is an equation on the smooth compact approximant. Integrability makes the datum exactly closed. Localizing the scalar bundle estimate from [metric-holomorphic-selector.md](metric-holomorphic-selector.md#a-supremum-estimate-for-scalar-bundle-sections) gives

\[
|u_i(x_i)|
\le C_D\left(\|u_i\|_{L^2(D_i)}
+\|\bar\partial u_i\|_{L^s(D_i)}\right).
\tag{9}
\]

Only the bounded curvature trace, scalar Sobolev inequality, and a fixed inner buffer in \(D_i\) enter this estimate. It avoids any need to prove an elliptic point-evaluation estimate by perturbing the connection in the uniform norm.

Choose \(\epsilon\) and then the flat-character and geometric tolerances sufficiently small that the right side of (9) is eventually less than \(1/4\). Then \(s_i=\sigma_i-u_i\) is holomorphic, has \(\|s_i\|_2\le B\) for one fixed \(B\), and satisfies \(|s_i(x_i)|\ge1/2\). A coarse choice such as \(B=B_0+1\) is available before choosing \(\rho\), by imposing an additional fixed smallness bound on these errors.

The [section gradient estimate](metric-section-gradient.md) gives

\[
|d|s_i||\le|\nabla s_i|\le C_\nabla B.
\tag{10}
\]

The regular point \(x_i\) has distance at most \(4\rho\) from \(p_i\) in the final metric \(k_i h_i\), by the cone approximation and the dilation. Initially choose \(\rho\) so that \(4\rho C_\nabla B<1/4\). Integration of (10) along a minimizing geodesic in the smooth approximant gives \(|s_i(p_i)|\ge1/4\). This proves Lemma 2.

The order of choices is the same as in the cone construction: the uniform gradient bound fixes \(\rho\); the regular ball fixes the local correction constant; the cutoff fixes its \(L^2\) error; finite holonomy powers and sufficiently close regular-core embeddings are then chosen. The outer scale and the eventual index may depend on this cone. None is asserted uniform over all possible limits.

## The common-power contradiction

Suppose Theorem 1 fails, and pass to a subsequence with \(\eta(X_i)\to\infty\). Put

\[
M_\nu=\operatorname{lcm}(1,2,\ldots,\nu).
\]

The freely chosen diagonal in [the approximate-polarization theorem](metric-cech-polarization.md#integral-approximation-and-rescaling) gives \(i_\nu\), \(q_\nu\to\infty\), and actual Hermitian holomorphic line bundles \(L_\nu\) such that

\[
\Theta_\nu=q_\nu\omega_{i_\nu}+E_\nu,\qquad
\|E_\nu\|_3+\|E_\nu\|_p\to0,\qquad
\|\Lambda E_\nu\|_\infty\to0,
\tag{11}
\]

\[
0<L_\nu^3\le2q_\nu^3,\qquad
\eta(X_{i_\nu})>2(M_\nu q_\nu)^3.
\tag{12}
\]

The choice of \(q_\nu\) and its simultaneous integral approximation precedes the choice of \(i_\nu\). Convergence of the real approximation and divergence of \(\eta\) then permit both (11) and (12).

There must be a point \(p_\nu\in X_{i_\nu}\) at which every section of every \(L_\nu^k\), \(1\le k\le\nu\), vanishes. Otherwise, at each point choose one such nonzero section. Raising it to the integer power \(M_\nu/k\) gives a section of \(L_\nu^{M_\nu}\) nonzero at that point. The complete finite-dimensional section space would therefore generate \(L_\nu^{M_\nu}\) globally. This line bundle would be nef and big, and

\[
\eta(X_{i_\nu})
\le (L_\nu^{M_\nu})^3
\le2(M_\nu q_\nu)^3,
\]

contradicting (12).

Rescale the metrics by \(h_\nu=q_\nu g_{i_\nu}\), retaining the same bundles and the chosen points. The original volume and diameter normalization gives a common scalar Sobolev inequality after rescaling and uniform noncollapse on every fixed-radius ball. For the curvature error,

\[
\|E_\nu\|_{L^3(h_\nu)}=\|E_\nu\|_{L^3(g_{i_\nu})}\to0,\qquad
\|E_\nu\|_{L^p(h_\nu)}
=q_\nu^{3/p-1}\|E_\nu\|_{L^p(g_{i_\nu})}\to0.
\]

The normalized curvature trace stays bounded. Thus Lemma 2 supplies a fixed \(K\), powers \(k_\nu\le K\), and sections nonzero at \(p_\nu\). For \(\nu\ge K\), this contradicts the defining common-zero property. Theorem 1 follows. ∎

Only a fixed finite set of powers is eventually used in the peak argument. Therefore convergence for each fixed power suffices; a stronger diagonal controlling every power \(k\le\nu\) is available but unnecessary here.

## Remaining input

The implication proved here is

\[
\text{local \(L^2\) primitives and the retained one-form gap}
\Longrightarrow
\text{approximate integral polarization}
\Longrightarrow
\text{bounded \(\eta\) on the given bounded-diameter sequence}.
\]

It does not infer nefness directly from a small negative curvature part. Nefness enters only after actual sections generate a common tensor power in the contradiction. The theorem also does not supply uniformly bounded-diameter representatives across all deformation classes, nor remove the local primitive or inherited topology-source boundary.
