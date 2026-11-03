# Harmonic projection and mass spreading along an edge

Date: 2026-11-01. Status: an explicit absolute-harmonic projection and blowup calculation, awaiting independent review. It identifies a concentration obstruction, not a failure of local primitiveness on the singular limit.

## Result

A nonzero local harmonic projection of the Kähler form can be arbitrarily small without producing a nonzero globally square-integrable harmonic two-form on a complete bubble after normalization.

On a shrinking Eguchi–Hanson factor times a fixed complex disk, the projection can be computed exactly. Blowing up the transverse scale gives the complete Ricci-flat product \(\operatorname{EH}_1\times\mathbf C\), with all outer boundaries tending to infinity. A normalization retaining a nonzero local limit produces the transverse harmonic form tensored with the constant function on \(\mathbf C\); this limit is not globally \(L^2\). The normalization preserving the global rescaled \(L^2\) norm instead converges to zero on every compact set.

Thus even a vanishing theorem for globally \(L^2\) harmonic two-forms on every complete smooth bubble would need an additional argument preventing this spreading of mass along the singular stratum. The example uses the actual harmonic projection \(P_2\omega\), not only a formally harmonic radial error.

## The specified projection

Use the notation and normalization of [the radial bolt calculation](metric-radial-bolt-residue.md). On the Eguchi–Hanson surface \(E_a\), \(r\ge a\), write

\[
s=\frac{a^4}{r^4},
\qquad F=1-s,
\qquad
\omega_{E_a}=e^0\wedge e^3+e^1\wedge e^2,
\]

and let

\[
\varepsilon_a
=s(e^1\wedge e^2-e^0\wedge e^3)
=\omega_{E_a}-\frac14d(r^2F\sigma_3).
\tag{1}
\]

This is a smooth closed and coclosed two-form across the bolt. On

\[
D_a=\{a\le r<1\}\times\{|z|<1\}
\subset E_a\times\mathbf C,
\qquad
\omega_a=\omega_{E_a}+\omega_{\mathbf C},
\tag{2}
\]

take the maximal de Rham complex and its adjoint, as specified in [the heat-homotopy note](metric-heat-primitive.md#the-specified-exterior-complex). Let \(P_{2,a}\) be orthogonal projection onto \(\ker d_{2,\max}\cap\ker d_{1,\max}^*\).

The outer domain is a product with a corner. Its adjoint boundary condition is the ordinary absolute, or zero normal-trace, condition on both smooth faces. The product Green formula gives this realization directly; the codimension-two corner contributes no boundary integral. The bolt at \(r=a\) is a smooth interior submanifold, not a boundary component.

Define

\[
h_a=\varepsilon_a+a^4\omega_{E_a}.
\tag{3}
\]

Both summands are closed and coclosed. On the radial outer face \(r=1\), its normal component is

\[
\iota_\nu h_a=(a^4-s)e^3=0.
\tag{4}
\]

On the disk boundary it has no normal component because it is pulled back from \(E_a\). Consequently \(h_a\) lies in the actual harmonic kernel defining \(P_{2,a}\).

Writing \(z=x+\sqrt{-1}y\), put

\[
A_a=
\frac{r^2F}{4(1+a^4)}\sigma_3
+\frac{x\,dy-y\,dx}{2}.
\tag{5}
\]

The first coefficient vanishes to the required order at the bolt, so \(A_a\) is smooth globally on the domain. It is bounded, and hence belongs to the maximal exterior-derivative domain. Directly from (1),

\[
dA_a
=\omega_a-\frac{h_a}{1+a^4}.
\tag{6}
\]

Every exact form in the range of \(d_{1,\max}\) is orthogonal to its adjoint kernel. Since the second term in (6) belongs to that kernel, this proves the exact identity

\[
\boxed{\gamma_a:=P_{2,a}\omega_a
=\frac{\varepsilon_a+a^4\omega_{E_a}}{1+a^4}.}
\tag{7}
\]

No identification of harmonic cohomology with topological cohomology on a manifold with corners is needed for this argument. The explicit primitive and normal boundary traces already determine the orthogonal projection.

## A nonzero projection of vanishing norm

The form \(\varepsilon_a\) is pointwise orthogonal to \(\omega_{E_a}\), and \(|\omega_{E_a}|^2=2\). The radial volume density and the unit-disk area give

\[
\operatorname{Vol}(D_a)=\frac{\pi^3}{4}(1-a^4),
\qquad
\|\varepsilon_a\|_2^2
=\frac{\pi^3}{2}(a^4-a^8).
\tag{8}
\]

Hence

\[
\|h_a\|_2^2
=\frac{\pi^3}{2}a^4(1-a^8),
\]

and (7) yields

\[
\boxed{\|P_{2,a}\omega_a\|_2^2
=\frac{\pi^3}{2}a^4\frac{1-a^4}{1+a^4}.}
\tag{9}
\]

The projection is nonzero for every \(a>0\), with norm asymptotic to \((\pi^3/2)^{1/2}a^2\). Its bolt period is

\[
\int_{C_a\times\{0\}}\gamma_a
=\pi a^2
=\int_{C_a}\omega_{E_a}.
\tag{10}
\]

Thus this is exactly the small harmonic projection relevant to the infinite-time heat criterion, with the same nonzero de Rham class as the Kähler form on \(D_a\).

## The complete blowup

Rescale the metric by \(a^{-2}\), and use the dilation

\[
\Phi_a:(\rho,\text{angle},\zeta)
\longmapsto(r=a\rho,\text{angle},z=a\zeta).
\tag{11}
\]

Its source domain is

\[
\widehat D_a
=\{1\le\rho<a^{-1}\}\times\{|\zeta|<a^{-1}\}
\subset E_1\times\mathbf C.
\]

The pulled-back rescaled metric is exactly the product metric \(g_{E_1}+|d\zeta|^2\). These domains exhaust the complete smooth product. In particular, no outer boundary remains at finite distance in this blowup.

The two-form scaling is

\[
\Phi_a^*\varepsilon_a=a^2\varepsilon_1,
\qquad
\Phi_a^*\omega_{E_a}=a^2\omega_{E_1}.
\tag{12}
\]

Under the normalization natural for a rescaled Kähler form,

\[
\beta_a:=a^{-2}\Phi_a^*\gamma_a
=\frac{\varepsilon_1+a^4\omega_{E_1}}{1+a^4}
\longrightarrow\varepsilon_1
\tag{13}
\]

smoothly on every compact subset of \(E_1\times\mathbf C\). The limit is nonzero, closed and coclosed. However,

\[
\int_{E_1}|\varepsilon_1|^2\,dV_{E_1}
=\frac{\pi^2}{2},
\qquad
\int_{E_1\times\mathbf C}|\varepsilon_1|^2\,dV=\infty.
\tag{14}
\]

It is the transverse square-integrable mode times a constant in the axial direction. Formula (9) likewise gives

\[
\|\beta_a\|_{L^2(\widehat D_a)}^2
=a^{-6}\|\gamma_a\|_{L^2(D_a)}^2
=\frac{\pi^3}{2}a^{-2}\frac{1-a^4}{1+a^4}
\longrightarrow\infty.
\tag{15}
\]

The nonzero smooth bubble limit therefore cannot be tested against a theorem about globally \(L^2\) harmonic forms on the complete product.

In this particular complete bubble the vanishing theorem is available: \(E_1\times\mathbf C\) is a genuine QALE crepant resolution of \((\mathbf C^2/\{\pm1\})\times\mathbf C\), and it has \(H_c^2=0\). Hence Carron's theorem, as recorded in [the singular-link \(L^2\) note](metric-singular-link-l2-two-form.md#carrons-quotient-end-theorem), gives \(\mathcal H^2_{(2)}(E_1\times\mathbf C)=0\). The extraction failure thus occurs even where the complete-bubble vanishing statement is known.

Now normalize the original projection to have unit norm:

\[
u_a=\frac{\gamma_a}{\|\gamma_a\|_2}
=\frac{h_a}{\|h_a\|_2}.
\]

For two-forms in real dimension six, changing \(g\) to \(a^{-2}g\) multiplies the squared \(L^2\) norm by \(a^{-2}\). Thus the normalization preserving global unit norm after blowup is

\[
v_a=a\Phi_a^*u_a,
\qquad
\|v_a\|_{L^2(\widehat D_a)}=1.
\tag{16}
\]

But explicitly,

\[
v_a=
\frac{a(\varepsilon_1+a^4\omega_{E_1})}
{(\pi^3/2)^{1/2}\sqrt{1-a^8}}
\longrightarrow0
\tag{17}
\]

smoothly on every compact set. Its mass escapes along the expanding \(\mathbf C\)-direction. For example, the mass on a fixed transverse truncation times a fixed axial disk is \(O(a^2)\), while the available axial disk has radius \(a^{-1}\).

Before rescaling, the normalized mass is concentrated transversely near the bolt but spread over the entire fixed axial disk. A ball of radius comparable to \(a\) captures only \(O(a^2)\) of that mass. There is therefore no definite local mass at the transverse curvature scale from which to extract a nonzero globally \(L^2\) harmonic bubble.

## The missing concentration statement

A complete-bubble vanishing theorem would yield a contradiction if the chosen rescaling simultaneously had the following properties:

* The rescaled domains exhaust a smooth complete Ricci-flat bubble, with no surviving finite-distance boundary condition or singular boundary.
* The rescaled harmonic forms have a uniform global \(L^2\) bound.
* One fixed compact regular region carries a definite positive amount of their \(L^2\) mass.

Smooth local convergence and interior elliptic estimates would then give a nonzero harmonic limit. Fatou's inequality on an exhaustion would make it globally \(L^2\). A vanishing theorem could be applied to that limit.

In the explicit example, the first property holds. The two normalizations (13) and (16) demonstrate the failure to obtain the second and third properties simultaneously. This obstruction is separate from proving \(L^2\)-vanishing on complete bubbles with singular asymptotic links.

The product geometry also explains why a bound for global \(b_2\), or a transverse concentration scale alone, is insufficient: one must control the distribution of the normalized mode along the edge. A singular limit or a finite-distance boundary could introduce further problems in another sequence, but neither is needed for the failure exhibited here.

## Scope

These are actual complete Ricci-flat Kähler metrics and actual maximal-complex harmonic projections on their displayed domains. The domains are uniformly conical at their outer scale as \(a\to0\), and their complete blowup is explicit. An additional overall homothety may make the outer domains shrink as well; the ratio of transverse to axial scales causes the same normalization problem.

The limiting flat quotient-product cone has an exact Kähler form and does satisfy the desired local primitive property. The example does not produce a nonzero \(P_2\omega\) on every shrinking neighborhood of one fixed singular limit, or an infinite accumulation of positive-period cycles there. Its conclusion is narrower: small nonzero harmonic projection and complete-bubble topology do not automatically produce a nonzero globally square-integrable harmonic two-form after blowup.
