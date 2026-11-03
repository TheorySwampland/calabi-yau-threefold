# Square integrable two forms with a singular asymptotic link

Date: 2026-11-01. Status: a verified vanishing sector and a precise boundary for available end theorems. Vanishing for every semismall affine Ricci-flat bubble remains unproved.

## Result

The smooth-link condition in the existing [scattering-end vanishing theorem](metric-bubble-cohomology.md#actual-conical-end) can be replaced by genuine QALE geometry in the quotient-cone sector. Carron's theorem covers crepant resolutions of \(\mathbf C^3/G\), for every finite \(G\subset SU(3)\), and gives

\[
\mathcal H^2_{(2)}(B)\simeq H_c^2(B,\mathbf R).
\tag{1}
\]

Thus the retained vanishing \(H_c^2(B)=0\) excludes square-integrable harmonic two-forms in this sector even when the asymptotic link is singular.

This is not a theorem for every complete Euclidean-volume-growth Ricci-flat Kähler threefold with a semismall contraction to an affine variety. The actual end geometry and its relationship to a quotient resolution remain hypotheses. Polynomial Gromov–Hausdorff convergence to a cone does not by itself supply them.

## Carron's quotient-end theorem

Let \(G\subset SU(3)\) be finite and let

\[
\pi:B\longrightarrow\mathbf C^3/G
\tag{2}
\]

be a smooth crepant resolution equipped with a QALE metric in Joyce's sense. This means actual asymptotic charts and metric control near the quotient strata, not merely that the metric tangent cone is \(\mathbf C^3/G\). Away from singular directions the model is the regular quotient cone; near a singular direction the end charts use finite quotients of products involving transverse ALE resolutions. The geometry is described in §5 of the source below.

[Carron, *Cohomologie \(L^2\) des variétés QALE*, arXiv:math/0501290v3, Theorem 6.10, printed p. 45](https://arxiv.org/pdf/math/0501290v3#page=45), states

\[
\mathcal H^k_{(2)}(B)\simeq
\begin{cases}
H_c^2(B,\mathbf R),&k=2,\\
H^4(B,\mathbf R),&k=4,\\
0,&k\ne2,4.
\end{cases}
\tag{3}
\]

The source also identifies the nonzero terms with the corresponding compact-support-to-ordinary images. The theorem appears as Theorem 7.12 in the published numbering, as recorded by [Kottke–Rochon, *\(L^2\)-cohomology of quasi-fibered boundary metrics*, the paragraph following Corollary 5.9](https://arxiv.org/pdf/2103.16655v3#page=26). Equation (3) here uses the explicitly checked arXiv version and numbering.

The group \(G\) need not act freely on \(S^5\). In particular, (3) includes the quotient edges that make the link singular.

**Corollary 1.** Suppose a smooth shrinking bubble in the retained rank-one sector has the actual geometry (2), with a QALE metric, and \(H_4(B,\mathbf R)=0\). Then

\[
\mathcal H^2_{(2)}(B)=0.
\tag{4}
\]

**Proof.** Poincaré duality on the complete oriented six-manifold gives \(H_c^2(B,\mathbf R)\simeq H_4(B,\mathbf R)=0\). Apply (3). ∎

The same conclusion holds if the given metric is uniformly comparable, under an actual diffeomorphism, with a metric to which (3) applies. Uniform comparison makes the norms on forms equivalent, preserves the distributional exterior complex, and preserves the closure defining reduced \(L^2\) cohomology. Completeness then identifies that reduced cohomology with harmonic forms. No derivative comparison is needed for this last observation.

## Why the general QAC theorem does not fill the gap

QAC geometry requires a compactification by a manifold with fibered corners and prescribed metric models. [Kottke–Rochon, Theorem 5.6](https://arxiv.org/pdf/2103.16655v3#page=24), identifies reduced cohomology of depth-two QAC metrics with an image between weighted cohomologies, under Assumptions 5.1 and 5.5. These impose transverse topology and kernel conditions for boundary Hodge operators with coefficients in transverse \(L^2\) harmonic forms; they supply additional weighted decay.

There is a relevant borderline case. For a one-dimensional boundary base, Corollary 5.8 requires its coefficient-valued Hodge operator to have zero kernel. The paragraph after Corollary 5.9 explicitly says that this argument does not recover Carron's three-dimensional quotient theorem when that kernel is nonzero. Transverse ALE harmonic two-forms with invariant sections around a circular base matter here. This limits that general theorem, not the truth of vanishing: Carron's specific argument still handles the quotient case.

The [Sun–Zhang algebraization input retained in this unit](metric-bubble-algebraization.md) provides a proper crepant morphism to an affine threefold and polynomial GH convergence to an asymptotic cone. It has not been used to construct a QAC compactification with the required metric comparison, much less verify all the weighted Hodge hypotheses. Its affine target also need not be the asymptotic cone itself. The already recorded [Li example on \(\mathbf C^3\)](metric-edge-critical-lift.md) has a singular quotient cone at infinity; its affine complex manifold is not thereby a crepant resolution of that quotient cone.

## The remaining Kähler energy step

There is a useful reduction that does not require an end model. Let \(B\) be a complete Ricci-flat Kähler threefold of infinite volume, and let \(\alpha\) be a real \(L^2\) harmonic two-form. Complete-manifold Kähler identities preserve its type decomposition. The \((2,0)\) and \((0,2)\) pieces vanish by the holomorphic Bochner formula and cutoff integration: Ricci curvature is zero, so an \(L^2\) holomorphic form is parallel and must vanish on an infinite-volume space. Likewise \(\Lambda\alpha\) is an \(L^2\) harmonic scalar function and vanishes. Hence \(\alpha\) is primitive of type \((1,1)\), and

\[
*\alpha=-\alpha\wedge\omega,
\qquad
\|\alpha\|_2^2=-\int_B\alpha\wedge\alpha\wedge\omega.
\tag{5}
\]

If \(H^4(B,\mathbf R)=0\), the closed form \(\alpha\wedge\omega\) is exact in ordinary de Rham cohomology. This alone does not justify discarding the boundary term in (5). A sufficient analytic statement would be

\[
\alpha\wedge\omega\in
\overline{d\Omega_c^3(B)}^{\,L^2}.
\tag{6}
\]

Indeed, \(\alpha\wedge\omega\) is itself \(L^2\) harmonic by the Kähler identities. A harmonic form in the closure in (6) is zero, and (5) then gives \(\alpha=0\). The missing assertion is precisely passage from ordinary exactness to reduced \(L^2\) exactness, or a controlled primitive that implies it.

For example, an ordinary smooth primitive \(d\gamma=\alpha\wedge\omega\) supplies (6) if, along some \(R_j\to\infty\),

\[
R_j^{-2}\int_{\{R_j<r<2R_j\}}|\gamma|^2\,dV\longrightarrow0.
\tag{7}
\]

Indeed, cutoffs with \(|d\chi_{R_j}|\le C/R_j\) make \(d(\chi_{R_j}\gamma)\to\alpha\wedge\omega\) in \(L^2\). Ordinary exactness places no such bound on \(\gamma\).

One known sufficient control is a linear-growth primitive for the Kähler form: if \(\omega=d\beta\) and \(|\beta|\le C(1+r)\), the Jost–Zuo argument gives vanishing outside the middle degree; see [Hitchin, *\(L^2\)-cohomology of hyperkähler quotients*, Theorems 1–2](https://arxiv.org/pdf/math/9909002v1#page=2). Here \(\gamma=\beta\wedge\alpha\) satisfies (7) because the normalized annular integral is bounded by an \(L^2\) tail of \(\alpha\). Linear pointwise growth of an arbitrary \(\gamma\) would not suffice. The present bubble hypotheses allow nonzero ordinary Kähler periods and do not supply \(\beta\). Applying the argument to exact \(\omega^2\) does not help: primitiveness already gives \(\alpha\wedge\omega^2=0\).

Thus the algebraic vanishing of ordinary fourth cohomology is exactly useful once (6) or an applicable end theorem is supplied, but it is not itself an \(L^2\) Hodge theorem.

## Relation to concentration

The result (4) rules out a nonzero global \(L^2\) harmonic two-form on an actual qualifying QALE bubble. It does not show that a small harmonic projection on a shrinking domain produces such a form after normalization. That separate step must preserve a bounded total \(L^2\) norm on exhausting rescaled domains and retain nonzero mass on some fixed compact set; it must also send domain boundaries to infinity or control their boundary conditions.

The [harmonic-projection dilution analysis](metric-harmonic-projection-dilution.md) treats that extraction issue separately. No general vanishing theorem for every semismall affine EVG Ricci-flat threefold, and no universal concentration alternative, is claimed here.
