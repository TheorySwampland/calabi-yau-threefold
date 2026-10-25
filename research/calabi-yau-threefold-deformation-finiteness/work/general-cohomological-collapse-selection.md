# Fixed cohomology and determinant concentration

Date: 2026-10-25. Status: derived a global variation estimate and its local determinant consequence; independent mathematical review remains pending. The estimate excludes the preceding flat divisor-defect model inside an actual compact linear-class path. Existence of a regular collapsing locus, control of its complement, and rational selection remain unproved.

Continuation: [harmonic variation and independence of the ample approach](general-harmonic-approach-selection.md) compares two ample regularization directions with equal \(\alpha^2\)-degree. Their Ricci-flat metrics have relative logarithmic matrix \(L^2\) distance \(O(\sqrt t)\), improving to \(O(t)\) in the stated degenerate direction. This unconditional comparison does not construct the regular kernel or rational selector left open here.

## Result

Let \(X\) be a compact Kähler threefold with trivial canonical bundle. Fix a nef class \(\alpha\) of numerical dimension two and a Kähler class \(H\). Let \(\omega_t\) be the Ricci-flat metric in \(\alpha+tH\), for \(0<t\le1\), and set

\[
V(t)=\int_X\frac{\omega_t^3}{3!}
=at+bt^2+ct^3,
\quad
a=\frac{\alpha^2H}{2}>0,\quad
b=\frac{\alpha H^2}{2},\quad
c=\frac{H^3}{6}.
\tag{1}
\]

The fixed cohomology path gives the exact global identity

\[
\boxed{
\int_X|\partial_t\omega_t|_{\omega_t}^2
\frac{\omega_t^3}{3!}
=\frac{V'(t)^2}{V(t)}-V''(t)
=\frac at+b+O(t).
}
\tag{2}
\]

This identity requires neither a limiting form nor a foliation.

There is a consequential local statement. Suppose on a fixed holomorphic chart \(U\), the metrics converge in \(C^0\) to a rank-two semipositive Hermitian form whose kernel is a regular holomorphic line \(F\), and their ambient curvature is uniformly bounded on \(U\). On every smaller chart \(U'\Subset U\), the induced kernel metric satisfies

\[
c_{U'}t\le |\partial_z|_{\omega_t}^2\le C_{U'}t
\tag{3}
\]

in a holomorphic frame \(F=\mathcal O\partial_z\). The orthogonal quotient metric stays uniformly nondegenerate. Furthermore the curvature of \(F^*\), after an irrelevant scalar normalization by \(t\), has locally uniformly bounded potentials. Its subsequential limits have no divisorial component in \(U'\).

Thus the [flat shear from the preceding batch](general-collapse-defect-selection.md#flat-local-countermodel) cannot occur on a fixed regular chart in an actual compact path with classes \(\alpha+tH\). That local example did not satisfy the global variation constraint (2). The statement does not assert existence of the chart \(U\) in the prime-free residual.

## Global harmonic variation

Normalize a positive volume form \(\mu\) obtained from the holomorphic volume form so that \(\int_X\mu=1\). Ricci-flatness and uniqueness give

\[
dV_t=\frac{\omega_t^3}{3!}=V(t)\mu.
\tag{4}
\]

Write \(h_t=\partial_t\omega_t\). Differentiating (4) yields the pointwise equality

\[
\Lambda_{\omega_t}h_t=\frac{V'}V.
\tag{5}
\]

The form \(h_t\) is closed and has constant trace, so the Kähler identities imply that it is harmonic. Its cohomology class is \(H\). This is the standard harmonic description of fixed-volume Kähler variations, discussed in [Wilson, introduction, pages 2–3](https://arxiv.org/pdf/math/0307260); here the varying scalar volume is retained.

For a real \((1,1)\)-form in complex dimension three, diagonalization gives

\[
h_t^2\wedge\omega_t
=\left((\Lambda_{\omega_t}h_t)^2-|h_t|_{\omega_t}^2\right)dV_t.
\tag{6}
\]

Because the class path is linear,

\[
\int_Xh_t^2\wedge\omega_t
=H^2(\alpha+tH)=V''(t).
\tag{7}
\]

Equations (4)–(7) prove (2). In particular there is a fixed \(C\) such that its left side is at most \(C/t\). No pointwise positivity of \(h_t\) is used or inferred.

## A general local shear estimate

Choose coordinates \((z,w_1,w_2)\) on a relatively compact chart where \(F=\mathcal O\partial_z\). Write the Hermitian matrix of the metric in Schur form,

\[
g_t
=m_t|dz|^2+
\left\langle C_t(dw+q_t\,dz),dw+q_t\,dz\right\rangle,
\tag{8}
\]

where \(C_t\) is a positive Hermitian \(2\times2\) matrix, \(q_t\) is a column of two smooth complex-valued functions, and \(m_t>0\). In particular the induced squared norm on \(F\) is

\[
a_t=m_t+q_t^*C_tq_t.
\tag{9}
\]

The assumed \(C^0\) limit, with kernel \(F\), implies that \(C_t\) and \(C_t^{-1}\) are uniformly bounded and that \(q_t\to0\) uniformly on smaller fixed charts. Equation (4), expressed in coordinate volume \(d\lambda\), reads

\[
m_t\det C_t=V(t)\rho,
\tag{10}
\]

for a fixed smooth positive function \(\rho\). Hence \(m_t\asymp t\).

Differentiating the Schur form and taking its norm in the current metric gives the pointwise identity

\[
|\partial_tg_t|_{g_t}^2
=\left|\frac{\dot m_t}{m_t}\right|^2
+\operatorname{tr}\left((C_t^{-1}\dot C_t)^2\right)
+\frac{2\dot q_t^*C_t\dot q_t}{m_t}.
\tag{11}
\]

One way to verify it is to conjugate the derivative matrix by the triangular matrix in (8), followed by \(\operatorname{diag}(m_t^{-1/2},C_t^{-1/2})\). The diagonal blocks become \(\dot m_t/m_t\) and \(C_t^{-1/2}\dot C_tC_t^{-1/2}\); the off-diagonal blocks become \(C_t^{1/2}\dot q_t/\sqrt{m_t}\) and its adjoint. All three terms in (11) are nonnegative.

Multiplying its last term by \(dV_t=m_t\det C_t\,d\lambda\), using uniform positivity of \(C_t\), and applying (2), gives

\[
\|\dot q_t\|_{L^2(U)}\le Ct^{-1/2}.
\tag{12}
\]

The integral from zero converges in \(L^2\), and \(q_t\to0\). Therefore

\[
\|q_t\|_{L^2(U)}\le C\sqrt t.
\tag{13}
\]

Combining (9), (10), and (13), one obtains

\[
a_t/t\ge c>0,\qquad
\int_U a_t/t\,d\lambda\le C.
\tag{14}
\]

Up to this point, no curvature bound has been used. The coefficients \(q_t\) are not assumed holomorphic.

## Bounded determinant potential on the regular locus

Now use the assumed ambient curvature bound on \(U\). The Gauss formula for the holomorphic line subbundle gives

\[
T_t:=c_1(F^*,g_t|_F^{-1})
=\frac{i}{2\pi}\partial\bar\partial\log a_t
\ge-C\omega_t.
\tag{15}
\]

The second-fundamental-form term has the positive sign in the dual line. Since \(g_t\) has a bounded \(C^0\) limit on the chart, the right side is bounded below by \(-C'\omega_{\mathrm{ref}}\) for a fixed Euclidean Kähler form.

Put

\[
u_t=\log(a_t/t).
\tag{16}
\]

The scalar \(t\) has no spatial derivative. Thus \(u_t\) has a uniform lower bound on its complex Hessian. Equation (14) gives \(u_t\ge\log c\) and a uniform \(L^1\) upper bound. Adding a fixed quadratic function makes \(u_t\) plurisubharmonic. The submean inequality then yields

\[
\|u_t\|_{L^\infty(U')}\le C_{U'}
\quad\text{for every }U'\Subset U.
\tag{17}
\]

This proves (3), and also improves (13) to the pointwise estimate \(|q_t|\le C_{U'}\sqrt t\).

Every subsequential \(L^1\) limit of these uniformly bounded quasi-plurisubharmonic potentials is locally bounded. Its curvature current has zero Lelong number at every point, so there is no divisorial component. The relevant potential and divisorial-current facts are the Jensen–Lelong formula and Siu decomposition; see [Demailly, Chapter III, §§6–8](https://www-fourier.ujf-grenoble.fr/~demailly/source_files/analgeom/agbook.pdf). The argument obtains the bounded potentials from (2); it does not assume determinant removability.

The orthogonal quotient metric in the coordinate classes of \(\partial_{w_1},\partial_{w_2}\) is

\[
Q_t=C_t-\frac{C_tq_tq_t^*C_t}{a_t}.
\tag{18}
\]

Cauchy–Schwarz for \(C_t\) gives

\[
Q_t\ge\frac{m_t}{a_t}C_t\ge c_{U'}I,
\tag{19}
\]

and \(Q_t\le C_t\) gives the upper bound. This excludes the degenerating Schur complement in the preceding flat countermodel.

Uniform nondegeneracy does not imply that \(Q_t\) converges to \(C_0\). Likewise, bounded determinant potentials need not be transverse to \(F\), and the argument does not eliminate diffuse second-fundamental-form energy.

## Exact flat model and a stronger curvature condition

For comparison, consider an exact model on a fixed polydisc,

\[
g_t=m(t)|dz|^2+|dw+f_t(z)\,dz|^2+|du|^2,
\qquad f_t\longrightarrow0,
\tag{20}
\]

where \(f_t\) is holomorphic in \(z\). Compatibility with (4) requires \(m(t)=c_0V(t)\) in these coordinates, so \(m(t)\asymp t\).

In its parallel orthonormal coframe, the variation has matrix

\[
\begin{pmatrix}
V'/V&\dot f_t/\sqrt m&0\\
\overline{\dot f_t}/\sqrt m&0&0\\
0&0&0
\end{pmatrix}.
\tag{21}
\]

Consequently (2) gives \(\|\dot f_t\|_{L^2}\le Ct^{-1/2}\), then \(\|f_t\|_{L^2}\le C\sqrt t\). Holomorphic interior estimates give

\[
\|f_t/\sqrt m\|_{C^k(U')}\le C_{k,U'}.
\tag{22}
\]

For a fixed-profile shear \(f_t(z)=\delta(t)z\), this forces \(\delta(t)=O(\sqrt t)\). The regime \(t/\delta(t)^2\to0\), which produced the previous divisorial defect, is therefore impossible in a fixed chart of the compact path.

There is more if ambient curvature is bounded on all of \(X\). Harmonicity of \(h_t\) and the Weitzenböck formula give

\[
\int_X|\nabla h_t|^2dV_t
\le C\|\mathrm{Rm}(g_t)\|_\infty
\int_X|h_t|^2dV_t
\le C/t.
\tag{23}
\]

Indeed the curvature term in the harmonic two-form Weitzenböck formula is bounded by a dimensional constant times \(|\mathrm{Rm}|\,|h_t|^2\); integration has no boundary term.

In the parallel coframe of (20), the spatial derivative of the off-diagonal entry in (21) gives, up to a fixed positive norm-convention constant,

\[
\int_U|\nabla h_t|^2dV_t
\ge \frac{c_1}{m(t)}
\|\partial_z\dot f_t\|_{L^2(U)}^2.
\tag{24}
\]

Equations (23)–(24) imply \(\|\partial_z\dot f_t\|_2\le C\). Integration and holomorphic interior estimates then yield \(\partial_zf_t=O(t)\) in every spatial \(C^k\) norm on smaller charts. Thus

\[
\frac{m(t)|\partial_zf_t|^2}{(m(t)+|f_t|^2)^2}=O(t).
\tag{25}
\]

This is the determinant-curvature coefficient, and also the local second-fundamental-form energy density up to a fixed factor. Both tend to zero. Constant shears of size \(O(\sqrt t)\) may remain but contribute no such curvature.

For the exact nonconstant critical profile \(f_t=\sqrt t\,f_0(z)\), (24) instead shows that any compact realization must satisfy \(\|\mathrm{Rm}(g_t)\|_\infty\ge c/t\). Since the model chart itself is flat, that curvature blowup would have to occur elsewhere. No compact realization of this profile is asserted.

## Prime-free implication and remaining geometry

Return to the proportional-square residual,

\[
\alpha^2=\kappa c_2(X),\qquad
c_2(X)E>0\text{ for every prime }E.
\tag{26}
\]

The [quantized energy theorem](general-collapse-defect-selection.md#quantized-subbundle-energy) still gives a positive limiting total second-fundamental-form energy for every fixed proper saturated tangent-tensor subsheaf. The present result says that this cannot be explained by the preceding artificial divisor defect within a fixed regular holomorphic collapse chart with bounded curvature. The energy may still remain diffuse there or concentrate where these local hypotheses fail.

There is also a conditional direct divisor observation. If a globally smooth closed semipositive form \(\beta\in\alpha\) has a holomorphic rank-one kernel generically, any invariant prime divisor \(E\) satisfies

\[
\alpha^2E=\int_E\beta^2=0.
\tag{27}
\]

At a general point of \(E\), its tangent plane contains the kernel, so the restriction of \(\beta\) has rank at most one. Equation (26) therefore forbids invariant prime divisors. This needs neither compact leaves nor a determinant-current extension. It does not exclude transverse defects at the genuine bad locus.

None of the arguments constructs a rank-two limiting form or a holomorphic foliation. Neither (2) nor its moment consequences make \(\partial_t\omega_t\) semipositive. Control across the boundary of the regular locus and elimination of diffuse nontransverse determinant curvature remain necessary for an application of the earlier removability criterion or a rational selector. The unrestricted finiteness question remains unresolved.
