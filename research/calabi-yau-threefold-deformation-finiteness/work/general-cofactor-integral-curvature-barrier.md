# An integral curvature-barrier obstruction

Date: 2026-10-27. Status: a compact Chern-null obstruction to obtaining a useful full-curvature plurisubharmonic majorant from the available integral estimates alone. The example satisfies the normalized curvature and weighted tensor-derivative estimates, and its cofactors are uniformly integrable with a smooth nonzero limit. Nevertheless every full-curvature majorant with a finite potential limit acquires a divisorial pole whose singularity exponent defeats that majorant argument. A bound for all exterior-square sections also encounters the critical exponent two. The example has reduced holonomy and fully null prime divisors; it does not settle the strict prime-free residual. Independent mathematical review remains pending.

The [finite-mass criterion](general-cofactor-finite-mass.md#variable-curvature-barrier) would follow from local plurisubharmonic majorants of \(K_t\omega_t\) having sufficiently mild singularities. The new result below shows that the full norm majorant can be strictly stronger than the desired cofactor conclusion, even on an actual compact Ricci-flat path. The [weighted curvature-orbit estimate](general-cofactor-curvature-orbit.md) does not prevent this obstruction.

## Normalization and statement

Use

\[
dd^c=\frac{i}{\pi}\partial\overline\partial,
\qquad
dd^c\log|u|=[u=0].
\tag{IB1}
\]

Thus \(\log|u|\) has Lelong number one along the smooth divisor \(u=0\). For a plurisubharmonic function \(\psi\), its complex singularity exponent is

\[
c_x(\psi)=\sup\{c\ge0:e^{-2c\psi}\text{ is locally integrable at }x\}.
\tag{IB2}
\]

Normalize the scalar curvature norm \(K_t\) by a fixed dimensional factor so that the holomorphic-section inequality on \(T_X\) reads

\[
dd^c\log|s|_{g_t}^2\ge-K_t\omega_t.
\tag{IB3}
\]

This fixed rescaling does not change any of the available \(L^2\), weighted derivative, or compactness hypotheses. It makes the coefficient in (IB3) exactly one; the exponent obstruction below is unchanged if that coefficient is instead retained explicitly.

There is a compact projective Calabi–Yau threefold \(X\) and an actual Ricci-flat path \(\omega_t\in\alpha+tH\) such that

\[
\nu(\alpha)=2,
\qquad c_2(X)\alpha=0,
\qquad \alpha^2=\kappa c_2(X),\quad \kappa>0,
\qquad c_3(X)=0,
\tag{IB4}
\]

and all of

\[
\begin{aligned}
\sup_t\int_X\operatorname{tr}_{g_0}g_t\,d\mu&<\infty,\\
\sup_t\int_XK_t^2\,d\mu&<\infty,\\
\sup_t\int_X\frac{|\nabla\operatorname{Rm}(g_t)|_{g_t}^2}{(1+K_t)^2}\,d\mu&<\infty
\end{aligned}
\tag{IB5}
\]

hold. Its cofactor current satisfies

\[
T_t=\omega_t^2/2\longrightarrow T_\infty\ne0
\quad\text{strongly in coefficient }L^1,
\qquad T_\infty\text{ is smooth}.
\tag{IB6}
\]

Let \(D\) be any exceptional divisor specified below, and let \(B\) be a coordinate ball meeting a smooth point of \(D\). Suppose positive closed \((1,1)\)-currents \(P_t\) on \(B\) satisfy

\[
P_t\ge K_t\omega_t
\tag{IB7}
\]

and have a locally finite weak limit \(P\). Then

\[
\boxed{\nu(P,D\cap B)\ge1.}
\tag{IB8}
\]

In particular, if \(P_t=dd^c\psi_t\) with plurisubharmonic potentials having a finite \(L^1_{\mathrm{loc}}\) limit \(\psi\), then at a generic point of \(D\cap B\),

\[
\boxed{c_x(\psi)\le1.}
\tag{IB9}
\]

The full-norm cofactor argument bounds \(\rho_t\) by \(Ce^{-2\psi_t}\) and requires \(c_x(\psi)>p\) to obtain a cofactor \(L^p\) estimate. Equation (IB9) prevents that argument from producing any \(p>1\) across \(D\), even though (IB6) gives actual cofactor uniform integrability.

## The compact path

Let

\[
\pi:S\longrightarrow A/\{\pm1\}
\]

be the Kummer resolution of a projective abelian surface, let \(a\) be the pullback of an ample orbifold class, and let \(E\) be an elliptic curve. Choose Kähler classes \(h\) on \(S\) and \(e\) on \(E\), and set

\[
X=S\times E,
\qquad
\alpha=p_S^*a,
\qquad
H=p_S^*h+p_E^*e.
\tag{IB10}
\]

Let \(\eta_t\in a+th\) be Ricci-flat on \(S\), and let \(\eta_E\in e\) be flat. The unique Ricci-flat metric in \(\alpha+tH\) is

\[
\omega_t=p_S^*\eta_t+t p_E^*\eta_E.
\tag{IB11}
\]

Since \(c_2(X)=p_S^*c_2(S)\), the four relations in (IB4) hold, with \(\kappa=a^2/24\). This is the actual compact path used for a different purpose in [the earlier cofactor example](general-cofactor-global-extension.md#compact-trace-obstruction).

Fix a smooth Ricci-flat \(\eta_0\) on \(S\), independently of \(t\), and use the product reference metric

\[
\omega_0=p_S^*\eta_0+p_E^*\eta_E.
\]

There are spatially constant numbers \(A_t\to A_0>0\) such that

\[
\eta_t^2=A_t\eta_0^2.
\tag{IB12}
\]

The determinant of \(g_t\) relative to \(g_0\) is \(d_t=tA_t\asymp t\). The trace bound in (IB5) is cohomological. Surface Chern–Weil, applied to the K3 factor, gives

\[
\int_X K_t^2\,d\mu=\frac{c_*}{A_t},
\qquad c_*>0,
\tag{IB13}
\]

with a fixed constant depending on the stated norm normalization and reference volume. Thus the normalized curvature energy stays bounded and has a positive limit. The [tensor Bochner estimate](general-cofactor-curvature-orbit.md#weighted-tensor-estimate) applies to this Ricci-flat path and proves the last line of (IB5).

The K3 metrics converge smoothly off the sixteen exceptional curves to the pullback of the flat orbifold metric; see [Tosatti, *Limits of Calabi–Yau metrics when the Kähler class degenerates*, Section 5, printed page 770](https://ems.press/content/serial-article-files/31676#page=16). Consequently \(K_t\to0\) smoothly off the divisors

\[
D_j=C_j\times E,
\tag{IB14}
\]

and hence almost everywhere for the fixed smooth measure. The normalized curvature orbit has the flat limit almost everywhere, while (IB13) retains a nonzero energy defect. The additional weighted tensor-derivative bound does not eliminate that defect.

## Smooth cofactor limit

The product formula gives exactly

\[
T_t
=\frac{A_t}{2}p_S^*\eta_0^2
+t p_S^*\eta_t\wedge p_E^*\eta_E.
\tag{IB15}
\]

The second term is positive and its fixed-background \(L^1\) mass is \(O(t)\) by cohomology. Therefore

\[
T_\infty=\frac{A_0}{2}p_S^*\eta_0^2
\tag{IB16}
\]

is the strong coefficient \(L^1\) limit. In the notation of the concentration theorem, \(F=T_\infty\) and the cofactor concentration defect vanishes. No cofactor \(L^p\) estimate with \(p>1\) on an exceptional divisor is claimed here.

There is also an exact scalar cancellation. Put \(\tau_t=\operatorname{tr}_{\eta_0}\eta_t\). The eigenvalues of the threefold metric relative to \(g_0\) consist of the two K3 eigenvalues and \(t\), so

\[
\rho_t=\operatorname{tr}\operatorname{adj}(g_0^{-1}g_t)
=A_t+t\tau_t,
\qquad \int_X\tau_t\,d\mu\le C.
\tag{IB17}
\]

Since \(A_t\) is bounded below,

\[
\boxed{
\|\log\rho_t-\log A_t\|_{L^1(\mu)}
=\int_X\log\left(1+\frac{t\tau_t}{A_t}\right)d\mu
\le Ct.
}
\tag{IB18}
\]

In particular \(dd^c\log\rho_t\to0\) as distributions. The scalar cofactor logarithm does not retain the divisorial pole that will be forced on the full-curvature majorant.

## A normal holomorphic section

Work near one exceptional curve. Choose linear coordinates \((z_1,z_2)\) on the local orbifold cover in which the flat metric is Euclidean. In one resolution chart write

\[
z_1=u^{1/2},\qquad z_2=u^{1/2}w,
\qquad C=\{u=0\}.
\tag{IB19}
\]

Include an elliptic coordinate \(v\), so \(D=\{u=0\}\) in \((u,w,v)\). The vector field \(n=\partial_u\) is a nowhere-zero holomorphic section of \(T_X\) on this chart. Set

\[
b_t=|n|_{g_t}^2.
\tag{IB20}
\]

Smooth convergence off \(D\) gives

\[
b_t\longrightarrow b_\infty
=\frac{1+|w|^2}{4|u|},
\qquad
\log b_\infty
=-\log|u|+\log(1+|w|^2)-\log4.
\tag{IB21}
\]

The convergence of these logarithms is also in \(L^1\) across \(D\). To see this without imposing a higher trace moment, let \(G_t\) be the K3 metric matrix in \((u,w)\) and let \(q_t=\operatorname{tr}G_t\). The holomorphic symplectic form is a nonzero constant multiple of \(du\wedge dw\), so (IB12) gives a uniform positive lower bound for \(\det G_t\) on a smaller chart. Therefore

\[
\frac{c}{q_t}\le b_t\le q_t,
\qquad
\int q_t\,d\mu\le C.
\tag{IB22}
\]

For each finite \(p\), the elementary logarithmic growth bound implies

\[
|\log b_t|^p\le C_p(1+q_t).
\tag{IB23}
\]

Thus the logarithms are uniformly bounded in \(L^p\) for every finite \(p\). Their almost-everywhere convergence off \(D\), together with any choice \(p>1\), proves

\[
\log b_t\longrightarrow\log b_\infty
\quad\text{in }L^1_{\mathrm{loc}}.
\tag{IB24}
\]

Only the first K3 trace moment and its noncollapsing determinant were used in this step.

## Forced divisorial pole

The section inequality (IB3), applied to \(n\), gives

\[
K_t\omega_t+dd^c\log b_t\ge0.
\tag{IB25}
\]

Consequently every majorant in (IB7) satisfies \(P_t+dd^c\log b_t\ge0\). Passing to the current limit by (IB24) gives

\[
P+dd^c\log(1+|w|^2)-[D]\ge0.
\tag{IB26}
\]

The second term is smooth. Nonnegativity of the divisorial Siu coefficient of the left-hand positive current therefore forces \(\nu(P,D)\ge1\), proving (IB8).

If \(P=dd^c\psi\), its Siu decomposition allows one to subtract \([D]\) and retain a positive current. Locally \(\psi-\log|u|\) is therefore plurisubharmonic up to an additive constant, and is bounded above on a smaller chart. Hence

\[
\psi\le\log|u|+C,
\qquad
e^{-2p\psi}\ge C^{-1}|u|^{-2p}.
\tag{IB27}
\]

The normal-disk integral diverges for \(p\ge1\). This proves (IB9), including the critical endpoint for this divisorial lower bound. In particular, a family of bounded-potential full-curvature majorants is impossible across \(D\).

The conclusion is invariant under curvature conventions. If (IB3) is written with \(-aK_t\omega_t\) instead, then (IB26) applies to \(aP\), forcing \(\nu(P,D)\ge1/a\) and \(c_x(\psi)\le a\). The corresponding cofactor bound is \(\rho_t\le Ce^{-2a\psi_t}\), which would require \(ap<c_x(\psi)\). Again no \(p>1\) can result.

Equation (IB25) also gives an actual concentration statement for the mixed curvature density. Test it with nonnegative \((2,2)\)-forms supported in shrinking tubes around a fixed compact piece of \(D\), and use (IB24) before shrinking the tube. The smooth term in (IB26) has vanishing mass there, whereas \([D]\) does not. Thus

\[
\boxed{
\lim_{r\downarrow0}\liminf_{t\downarrow0}
\int_{N_r(D)\cap B}K_t\omega_t\wedge\omega_0^2>0
}
\tag{IB28}
\]

after choosing the chart and its compact divisor piece once. These tubes have fixed-background volume tending to zero. Therefore the density proportional to \(K_t\operatorname{tr}_{g_0}g_t\) is not uniformly integrable. No assertion that its total \(L^1\) norm diverges is needed or made.

## The all-section threshold

There is a related obstruction even if the full scalar norm majorant is replaced by a positive closed Griffiths curvature majorant \(B_t\) for \(\wedge^2T_X\). Such a majorant has the property

\[
B_t+dd^c\log|s|_{\wedge^2g_t}^2\ge0
\quad\text{for every local nonzero holomorphic section }s.
\tag{IB29}
\]

Take \(s=n\wedge\partial_v\). Product orthogonality gives

\[
|s|_{\wedge^2g_t}^2=c_Et\,b_t,
\tag{IB30}
\]

where \(c_E>0\) is constant in the chosen flat elliptic coordinate. The term \(\log(c_Et)\) has zero spatial \(dd^c\). Therefore the same proof as (IB26) forces every locally finite limit \(B\) to satisfy

\[
\nu(B,D)\ge1.
\tag{IB31}
\]

If \(B_t=dd^c\zeta_t\), the all-section estimate makes \(\log\widehat\rho_t+\zeta_t\) plurisubharmonic, by applying the logarithmic norm formula to the direct sum of the coordinate bivectors. Its submean consequence is \(\rho_t\le Ce^{-\zeta_t}\). But a limiting potential has \(c_x(\zeta)\le1\), so the singularity-exponent argument requires

\[
p<2c_x(\zeta)\le2.
\tag{IB32}
\]

Thus an all-section exterior-square majorant cannot provide the desired exponent \(2+\epsilon\) through this argument in the example. This does not rule out an exponent between one and two from a sharper all-section construction.

## Consequence for the residual route

The example satisfies the compact Ricci-flat equation, numerical dimension two, proportional square, Chern-nullity, Euler zero, first trace bounds, normalized curvature \(L^2\), and the weighted covariant derivative estimate. Its curvature orbit tends to the flat orbit almost everywhere. Those analytic and numerical premises alone nevertheless allow the pole in (IB8).

It fails the strict prime-free assumptions: restricted holonomy is \(\mathrm{SU}(2)\), the nef class is rational, and each \(C_j\times E\) is fully \(\alpha\)-null. A barrier theorem in the remaining residual would therefore have to use additional geometry, or avoid dominating curvature on all tangent or exterior-square sections.

A scalar majorant designed only to make \(\log\rho_t\) quasi-plurisubharmonic is not refuted by this argument. Equation (IB18) shows the relevant cancellation: the scalar cofactor logarithms converge to a constant in \(L^1\), although the normal holomorphic section forces a pole in every full-curvature majorant. This does not by itself construct a uniformly controlled scalar majorant; it explains why signed curvature compensation specific to \(\rho_t\) can be weaker than an all-section bound.

No claim of nonzero finite cofactor mass or uniform integrability for the unrestricted strict prime-free path follows. The new compact obstruction rules out treating the available integral estimates as an automatic source of a useful full-curvature barrier.
