# ADE root periods and the volume-form normalization

Date: 2026-10-28. Status: explicit local obstruction and fixed-unit regularity theorem, awaiting independent review.

## Result

A smooth ADE fiber with zero Kähler periods on its root lattice need not have nonzero root periods for an arbitrary nowhere-zero holomorphic two-form. This already fails for the \(A_1\) smoothing. The failure can be placed inside a coordinate neighborhood of any compact Calabi–Yau threefold, using its actual holomorphic three-form and its actual Kähler metric.

For a fixed analytic unit extending across the central \(A_1\) singularity, nonvanishing is recovered after sufficiently small shrinking. The necessary shrinking depends on that unit. A sequence of nowhere-zero units can make a root period vanish at smooth fibers with parameters tending to the discriminant.

Thus a global argument using root periods to force enhancement points needs a normalization or a uniform comparison of the inherited volume form with the standard relative residue. Smoothness and nonvanishing of the inherited form alone do not supply it.

## The exact \(A_1\) calculation

Put

\[
q(z)=z_1^2+z_2^2+z_3^2,
\qquad F_t=\{q=t\}\subset\mathbf C^3,
\qquad t\ne0.
\]

Let \(\sigma_t\) be the standard residue form, with convention

\[
dq\wedge\sigma_t=dz_1\wedge dz_2\wedge dz_3.
\tag{1}
\]

This determines its restriction to tangent vectors of \(F_t\). For \(t=r^2>0\), the real sphere

\[
\gamma_r=\{x\in\mathbf R^3:|x|=r\}\subset F_{r^2}
\]

is the vanishing root cycle. If \(E=\sum z_j\partial_{z_j}\), then on \(F_{r^2}\)

\[
\sigma_{r^2}=\frac1{2r^2}\iota_E(dz_1\wedge dz_2\wedge dz_3),
\qquad
\sigma_{r^2}|_{\gamma_r}=\frac1{2r}\,dA_r.
\tag{2}
\]

In particular, its standard period is \(2\pi r\).

For \(a>0\), multiply by the entire nowhere-zero unit

\[
u_a(z)=e^{iaz_3}.
\]

Direct integration gives

\[
\begin{aligned}
P_a(r^2)
&=\int_{\gamma_r}e^{iaz_3}\sigma_{r^2}\\
&=\frac1{2r}\int_{\gamma_r}e^{iax_3}\,dA_r\\
&=\frac{2\pi}{a}\sin(ar).
\end{aligned}
\tag{3}
\]

At \(r=\pi/a\), this period is zero. The surface \(F_{r^2}\) is smooth, the multiplier has no zero, and \(u_a\sigma_{r^2}\) is a nowhere-zero holomorphic two-form. The standard ambient Kähler form is exact, so its period on \(\gamma_r\), and hence on the entire rank-one root lattice, is zero.

The ADE topology and the identification of the vanishing sphere with the root lattice are standard; [Ohta–Ono, §1, pp. 575–576](https://ems.press/content/serial-article-files/42843?nt=1) recall the Milnor and resolution descriptions. Formula (3) is the explicit deduction used here.

## The actual compact ambient form

The example is not limited to choosing a convenient unrelated two-form on an affine surface.

Let \(X\) be a compact Calabi–Yau threefold with nowhere-zero holomorphic three-form \(\Omega\), and let \(p\in X\). There are local volume coordinates \(w=(w_1,w_2,w_3)\) in which

\[
\Omega=dw_1\wedge dw_2\wedge dw_3.
\tag{4}
\]

Indeed, if initially \(\Omega=h(z)\,dz_1\wedge dz_2\wedge dz_3\), set \(w_2=z_2\), \(w_3=z_3\), and \(w_1=\int_0^{z_1}h(s,z_2,z_3)\,ds\); the nonzero Jacobian gives local coordinates.

Consider the entire biholomorphism

\[
\Phi_a(z)=\bigl(e^{iaz_3}z_1,z_2,z_3\bigr),
\qquad
\pi_a=q\circ\Phi_a^{-1}.
\tag{5}
\]

The map \(\pi_a\) has one \(A_1\) critical point at the origin. Also

\[
\Phi_a^*\Omega=e^{iaz_3}\,dz_1\wedge dz_2\wedge dz_3.
\tag{6}
\]

Therefore the relative two-form defined by \(\Omega\) and the base coordinate \(t=\pi_a\) pulls back to \(u_a\sigma_t\). Its period on the transported vanishing sphere \(\Phi_a(\gamma_{\pi/a})\) is zero by (3), although that fiber is smooth.

Here is an adapted Milnor domain that makes the local construction precise. Fix a constant \(c>\pi\), put \(R=c/a\), and use

\[
U_a=\Phi_a(B_R)\subset X
\tag{7}
\]

inside the volume-coordinate chart. On \(B_R\), \(|e^{iaz_3}|\le e^c\), so the image lies in a Euclidean ball of radius at most \((e^c+2)c/a\). Taking \(a\) sufficiently large places its closure inside the chart.

For the standard quadratic function \(q\), the fibers \(q=t\) meet \(\partial B_R\) transversely whenever \(|t|<R^2\). Thus the truncated fibers in (7) give an actual Milnor fibration over a sufficiently chosen punctured disk containing

\[
t_a=\pi^2/a^2<R^2.
\]

The vanishing sphere lies inside this adapted domain. No uniform spherical Milnor radius for the distorted function \(\pi_a\) in the \(w\)-coordinates is assumed.

Any ambient Kähler form is exact on the contractible domain \(U_a\). Hence all root Kähler periods in this example vanish for the restriction of the actual Kähler form of \(X\), including a Ricci-flat Kähler form. On a compact Calabi–Yau, \(\Omega\) is parallel for that metric. Therefore ambient parallelness of \(\Omega\) does not repair the false root-period implication.

This is a local fibration near one point, not a construction of a tube over a closed curve, nor a counterexample to the deformation-finiteness problem. It isolates the precise failure of a proposed pointwise step in such a global argument.

## Fixed-unit regularity

There is a positive statement with different quantifiers.

**Proposition.** Let \(u(z,t)\) be holomorphic near \((0,0)\in\mathbf C^3\times\mathbf C\), with \(u(0,0)\ne0\). On the quadratic family \(q=t\), the root period of \(u(z,t)\sigma_t\), viewed on the cover \(t=s^2\), has the form

\[
P_u(s)=2\pi s\,A(s^2),
\qquad A\text{ holomorphic},\qquad A(0)=u(0,0).
\tag{8}
\]

In particular, \(P_u(s)\ne0\) for every sufficiently small \(s\ne0\). The neighborhood may depend on \(u\).

**Proof.** Transport the unit real sphere \(\gamma_1\) by \(z=sx\). The residue scales by \(s\), so

\[
P_u(s)=s\int_{\gamma_1}u(sx,s^2)\sigma_1.
\tag{9}
\]

Expand the holomorphic function into its convergent Taylor series on a common compact neighborhood of this cycle. Integrals of monomials of odd total degree in \(x\) vanish by the antipodal symmetry of the spherical measure. Thus the integral in (9) is a holomorphic function of \(s^2\). Its value at zero is \(2\pi u(0,0)\), proving (8). Nonvanishing follows by continuity. ∎

For positive real \(t\), this reads

\[
P_u(t)=2\pi\sqrt t\bigl(u(0,0)+O(t)\bigr).
\tag{10}
\]

The unit \(u_a=e^{iaz_3}\) extends nonvanishingly across the central singularity for every fixed \(a\). Nevertheless its first positive period zero occurs at \(t_a=\pi^2/a^2\to0\). Thus a common neighborhood cannot be deduced from the condition “the unit extends and never vanishes” alone.

A direct quantitative sufficient condition is

\[
\sup_{\gamma_r}\left|\frac{u(z,r^2)}{u(0,0)}-1\right|\le\varepsilon<1.
\tag{11}
\]

Because the standard residue restricts to a positive multiple of area on \(\gamma_r\), (11) implies

\[
|P_u(r^2)|\ge2\pi r\,|u(0,0)|(1-\varepsilon)>0.
\tag{12}
\]

For a compact family of units extending to one fixed neighborhood with uniform analytic control and a common positive lower bound on the central values, a common shrinking can be obtained. Such control must be supplied by the actual family; it is absent from mere fiber smoothness.

## Scope of a normalized ADE theorem

The usual ADE root-hyperplane criterion concerns a specified normalized period map. In the ALE hyperkähler formulation, it uses the periods of the three compatible parallel symplectic forms. If the Kähler period of a root vanishes, regularity forces at least one of the other two compatible periods to be nonzero. An arbitrary holomorphic multiplier changes those other periods and generally destroys compatibility with the given metric.

For a holomorphic submersion from a Ricci-flat threefold, contraction of the parallel ambient three-form produces a relative holomorphic two-form. The induced metric on a fiber need not be Ricci-flat or totally geodesic, and that relative form need not be the parallel form of any chosen ALE metric on the fiber. Equations (4)–(7) show the failure even when the ambient form is the actual parallel form of a compact Calabi–Yau metric.

No unrestricted general-ADE extension of Proposition (8) is proved here. To use one, it is sufficient to supply a simultaneous-resolution period map on the Cartan cover that is holomorphic at the origin, has nonzero scalar linearization for the chosen extending unit, and vanishes on the corresponding root hyperplanes. Then each root period factors as its root linear form times a holomorphic unit near the origin. The analytic normalization and the neighborhood of validity would remain explicit inputs.

The safe conclusion for the proposed global curve argument is therefore conditional: zeros of inherited root periods force enhancement only after the relevant normalized-period comparison has been established. Without it, smooth fibers can contribute ordinary zeros, as the compact-ambient \(A_1\) construction proves.
