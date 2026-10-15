# Finite monodromy gives no neck image

Date: 2026-10-16. Status: a uniform image-diameter theorem for actual horizontal period maps on finite-order collars. The proof starts from the accepted small boundary-loop images and small collar energy, but does not identify flags from energy alone. A local holomorphic-curve area bound supplies the missing image control. A fixed small cutoff already gives precompact relative symplectic normalizations of the two adjacent components.

## Annulus theorem

Let \(D\) be the weight-three period domain of Hodge type \((1,1,1,1)\), with a fixed invariant Hermitian metric \(g_D\). Thus

\[
D=G/H,\qquad G=\operatorname{Sp}_4(\mathbf R),\qquad
H=\mathrm U(1)\times\mathrm U(1).
\]

There are constants \(E_0,C>0\), depending only on this metric, with the following property. Let \(A\) be a compact connected annulus with smooth boundary circles \(\partial_-A,\partial_+A\). Suppose \(F\) is holomorphic on a neighborhood of \(A\), takes values in \(D\), and satisfies

\[
\operatorname{diam}_D F(\partial_-A)\le b,
\qquad
\operatorname{diam}_D F(\partial_+A)\le b,
\qquad E(F;A)<E_0.
\tag{1}
\]

Then

\[
\boxed{\quad
\operatorname{diam}_D F(A)
\le C\bigl(b+\sqrt{E(F;A)}\bigr).
\quad}
\tag{2}
\]

Here \(E=\tfrac12\int|dF|^2\) is Dirichlet energy. A holomorphic map from a Riemann surface into a Hermitian manifold is weakly conformal, so this is its parametrized area, including multiplicity. Different fixed conventions for horizontal Hodge energy only change \(C\). The area argument itself does not require horizontality or a Kähler target metric; horizontality enters the collar energy and Schwarz estimates used later.

## Uniform coordinate chart

Choose a holomorphic chart around one reference point of \(D\), with a Euclidean coordinate ball whose closure lies in the chart. On a slightly smaller ball its metric is uniformly comparable with the Euclidean Hermitian metric:

\[
\Lambda^{-1}g_{\mathrm E}\le g_D\le\Lambda g_{\mathrm E}.
\tag{3}
\]

The real group \(G\) acts transitively by holomorphic isometries. Transporting this one chart therefore gives the same coordinate radius and comparison constant at every point of \(D\). In particular, the constants do not deteriorate when the period image escapes every fixed compact subset.

There are consequently \(r_0,c_0>0\) such that, whenever a holomorphic curve passes through a point \(y\) and a coordinate ball of radius \(r\le r_0\) has preimage compactly contained in the source interior, its energy in that preimage is at least \(c_0r^2\). The next argument proves the Euclidean input directly.

## Local area lower bound

Let \(f\) be a nonconstant holomorphic map from a Riemann surface to \(\mathbf C^n\), passing through the origin. Suppose \(f^{-1}(\overline{B_s})\) is compact and avoids the source boundary. Let

\[
A(r)=\int_{f^{-1}(B_r)}f^*\omega_{\mathrm E},\qquad 0<r\le s.
\]

The induced metric is nonsingular away from isolated branch points. Write \(\rho=|f|\). For a regular radius, Stokes' theorem for

\[
\lambda=\frac12\sum_{a=1}^n(x_a\,dy_a-y_a\,dx_a),
\qquad d\lambda=\omega_{\mathrm E},
\]

and the complex orientation give

\[
A(r)=\frac r2\int_{\rho=r}|\nabla\rho|\,ds.
\tag{4}
\]

The coarea formula gives

\[
A'(r)=\int_{\rho=r}\frac1{|\nabla\rho|}\,ds.
\tag{5}
\]

Since \(|\nabla\rho|\le1\), equations (4)–(5) show

\[
A'(r)\ge\frac{2A(r)}r.
\tag{6}
\]

Thus \(A(r)/r^2\) is nondecreasing. At a preimage of the origin, a local expansion \(f(z)=az^m+O(z^{m+1})\), with \(a\ne0\), gives density \(m\pi\). Hence

\[
A(r)\ge\pi r^2.
\tag{7}
\]

Critical radii are handled by approximation; isolated branch points have zero area and do not change Stokes' formula. Several preimages or components only add area. Combining (7) with the metric comparison (3) proves the uniform local bound asserted above.

## From area to image diameter

Set \(B=F(\partial A)\). For any \(y\in F(A)\), let \(d=d_D(y,B)\). A sufficiently small coordinate ball about \(y\), of radius comparable with \(\min(d,r_0)\), misses \(B\). Its inverse image is compact in the interior of \(A\), because \(A\) is compact. Unless \(F\) is constant, the preceding area bound therefore gives

\[
E(F;A)\ge c\min(d,r_0)^2.
\tag{8}
\]

Choose \(E_0\) below the positive threshold in (8) for \(d\ge r_0\). Then every image point satisfies

\[
d_D(y,B)\le C\sqrt{E(F;A)}=:\rho.
\tag{9}
\]

The image lies in the union of the closed \(\rho\)-neighborhoods of the two boundary images. Each neighborhood has diameter at most \(b+2\rho\). The image is connected and meets both boundary images, so these two neighborhoods must meet along the image. Consequently

\[
\operatorname{diam}_D F(A)\le2b+4\rho.
\tag{10}
\]

This is (2). It controls excursions into the target as well as separation between the two ends. The constant-map case is immediate.

## Actual finite-order collar

Let \(\Phi_j\) be actual horizontal period maps on degenerating plumbing collars. Assume their exact monodromies satisfy

\[
T_j^q=I
\tag{11}
\]

for one fixed positive integer \(q\). On the degree-\(q\) cyclic cover, the period map is single-valued into \(D\). The energy is multiplied by \(q\); the boundary-loop length estimate is multiplied by at most \(q\). These factors are uniform.

Let \(A_j(\delta)\) be the compact covered collar cut off by the two chosen \(\delta\)-horocycles. Suppose the accepted Schwarz and [collar-energy estimates](period-no-neck-energy.md) give

\[
\limsup_j\max_{\pm}
\operatorname{diam}_D\Phi_j(\partial_\pm A_j(\delta))
\le b(\delta),
\]

\[
\limsup_j E(\Phi_j;A_j(\delta))\le e(\delta),
\qquad b(\delta),e(\delta)\longrightarrow0
\quad(\delta\longrightarrow0).
\tag{12}
\]

The finite-cover factors may be incorporated into \(b,e\). Applying (2) gives the image version of no neck:

\[
\boxed{
\lim_{\delta\to0}\limsup_j
\operatorname{diam}_D\Phi_j(A_j(\delta))=0.}
\tag{13}
\]

No target normalization or convergence of the image was assumed. Uniform charts supplied by homogeneity make the conclusion valid in an escaping sequence of real symplectic frames.

## Bounded relative normalization

For applications that only transfer a disappearing monodromy between component frames, a fixed cutoff suffices. Choose one sufficiently small \(\delta\) such that the limiting covered collar energy is below \(E_0\). Equation (2) gives a uniform bound on its entire image diameter. For this fixed \(\delta\), paths from the two component core basepoints to their cutoff circles have uniformly bounded hyperbolic length. Schwarz therefore bounds their image lengths. Thus the images of the two core basepoints have uniformly bounded distance in one common flat frame.

Let \(g_j\) and \(h_j\) be real symplectic normalizations for these two core flags, each taking its flag into a fixed compact subset of \(D\). Then

\[
\boxed{\quad h_jg_j^{-1}\text{ lies in a precompact subset of }G.\quad}
\tag{14}
\]

Indeed, the invariant Riemannian metric on the homogeneous space is complete and its bounded closed balls are compact. The action of \(G\) on \(G/H\) is proper because \(H\) is compact. Bounded distance and the two compact sets of normalized flags therefore put the relative group elements in a compact set. Equivalently, project to \(G/\mathrm U(2)\): bounded displacement bounds the Cartan singular values, and the remaining compact factors cannot escape.

The common flat identification can be chosen by paths crossing the covered annulus. A different deck lift introduces only a power of the finite monodromy in (11). There are at most \(q\) possibilities. Each power moves a cutoff flag within the uniformly bounded covered boundary image, so properness of the group action bounds these powers in a frame normalized at that flag. A fixed core-to-cutoff path gives the same bound in either component normalization. They do not affect (14).

Consequently, if an integral operator or monodromy tends to zero or to the identity in one component frame, the same is true in the other frame after this flat identification. This conclusion follows from actual image control and compact stabilizers. It does not assume that independently specified component flags already glue. It also requires no choice of a cutoff \(\delta_j\) depending on \(j\).

## Scope

The hypothesis is exact finite monodromy before taking the limit, with uniformly bounded order. A finite semisimplified boundary obtained by contracting a nonzero nilpotent part does not satisfy (11) and is not covered. The local holomorphic area proof gives full period-domain image control; for the relative-frame consequence alone, bounded displacement in the symmetric-space projection would already suffice.

The application to a finite order-six node and an external disappearing integral transvection is recorded separately in [the exterior finite-node exclusion](period-exterior-finite-node-exclusion.md).
