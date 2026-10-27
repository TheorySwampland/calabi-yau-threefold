# Moment compensation for an involutive vertical field

Date: 2026-10-27. Status: finite root mass forces holomorphicity on the active locus for a continuous direction with finitely many holomorphic modes in one vertical coordinate. The field need not commute with vertical translation. A separate argument derives full root annihilation from the Bedford–Taylor cofactor for arbitrary continuous families of holomorphic fiber flows. Neither result constructs this structure for the general measurable limiting direction. Independent mathematical review remains pending.

The [previous compensation lemma](general-cofactor-root-compensation.md) used translations preserving a shear coefficient. The argument here replaces that regularization by exact moments of the original root. Positivity gives square-integrable averaged mixed coefficients, and closedness cancels the derivative of the moment matrix. This permits nonlinear vertical dependence without a root-trace \(L^2\) assumption or transverse differentiability of the field.

## The finite-mode statement

Use coordinates \((z,w,u)\) on a polydisk, and write \(s=(z,w)\). Fix linearly independent holomorphic functions \(f_0,\ldots,f_m\) on the connected \(u\)-disk. Let

\[
V=\partial_z+a(s,u)\partial_u,
\qquad
a(s,u)=\sum_{k=0}^m a_k(s)f_k(u),
\qquad
a_k\in C^0.
\tag{IR1}
\]

For example, \(f_k(u)=u^k\) allows arbitrary fixed polynomial degree, including nonlinear vertical flows. The coefficient functions are not initially assumed holomorphic in \(z\) or \(w\).

Let

\[
\beta=i\partial\overline\partial\phi\ge0,
\qquad
\phi\in C^0,
\qquad
\iota_V\beta=0
\quad\text{as a matrix-valued measure.}
\tag{IR2}
\]

The contraction is meaningful because \(V\) is continuous. A later section supplies (IR2) from the cofactor and root equations in a fiber-holomorphic flow box.

Choose a nonnegative \(\chi\in C_c^\infty(\Delta_u)\). For each \(s\), let \(\nu_s=i\partial_u\overline\partial_u\phi(s,\cdot)\), with a fixed harmless normalization suppressed when identifying this measure with the \(u\overline u\) coefficient. Set

\[
c(s)=\int\chi\,d\nu_s,
\qquad
\mathcal O_\chi=\{s:c(s)>0\}.
\tag{IR3}
\]

Then \(c\) is continuous, \(\mathcal O_\chi\) is open, and

\[
\boxed{
a_0,\ldots,a_m\text{ are holomorphic on }\mathcal O_\chi.
}
\tag{IR4}
\]

Thus \(V\) is holomorphic on \(\mathcal O_\chi\times\Delta_u\). The proof uses only finite local root mass, the continuous potential, and the exact annihilation equation. It does not use a pointwise lower bound for the cofactor density.

## An averaged positivity estimate

Write the coefficient measures of \(\beta\) as

\[
\begin{aligned}
C&=\beta_{u\overline u},&
A&=\beta_{z\overline u},&
E&=\beta_{z\overline z},\\
D&=\beta_{w\overline u},&
Q&=\beta_{w\overline z},&
N&=\beta_{w\overline w}.
\end{aligned}
\tag{IR5}
\]

Full annihilation and positivity give

\[
A=-aC,\qquad
E=|a|^2C,\qquad
\overline Q=-a\,\overline D.
\tag{IR6}
\]

All these are equalities of measures. No product with the rough cofactor density occurs.

Let \(\pi(s,u)=s\). For every smooth compactly supported vertical test \(h(u)\),

\[
\pi_*(hC)(s)
=
\int \phi(s,u)\,\partial_u\partial_{\overline u}h(u)\,dA(u)
\tag{IR7}
\]

up to the same normalization. Consequently this pushforward is a continuous locally bounded function of \(s\). This also proves the stated continuity of \(c\).

The following consequence of matrix positivity is useful independently of the finite-mode hypothesis:

\[
\boxed{
\pi_*(hD),\ \pi_*(hQ)\in L^2_{\rm loc}(ds).
}
\tag{IR8}
\]

Here the bound depends on the test, a local bound for the potential and for \(a\), and the first root-mass moment. To see it, choose a smooth nonnegative cutoff \(\chi_0\) equal to one on the support of \(h\). Push forward the positive \(2\times2\) matrix measure obtained from the \((w,u)\) block by multiplying its first row by \(h\) and its first column by \(\overline h\), and then by \(\chi_0\). Its entries are

\[
\begin{pmatrix}
\pi_*(\chi_0|h|^2N)&\pi_*(hD)\\
\overline{\pi_*(hD)}&\pi_*(\chi_0C)
\end{pmatrix}\ge0.
\tag{IR9}
\]

The bottom-right entry is a bounded function by (IR7). Positivity therefore eliminates the singular part of the off-diagonal entry and yields

\[
\int_K|\pi_*(hD)|^2\,ds
\le
\|\pi_*(\chi_0C)\|_{L^\infty(K)}
\int_{\pi^{-1}(K)}\chi_0|h|^2\,dN.
\tag{IR10}
\]

For \(Q\), use the \((w,z)\) block. Its bottom-right pushforward is bounded because \(E=|a|^2C\) and \(a\) is locally bounded. This proves (IR8). The individual unaveraged mixed coefficients need not belong to \(L^2\).

## The moment matrix

Define

\[
\psi_j(u)=\overline{f_j(u)}\,\chi(u),
\qquad
M_{jk}(s)=\pi_*(f_k\psi_jC),
\qquad
b_j(s)=\pi_*(\psi_jA).
\tag{IR11}
\]

The matrix \(M\) is Hermitian positive semidefinite and continuous by (IR7). Equation (IR6) gives the exact finite-dimensional relation

\[
b=-M\mathbf a,
\qquad
\mathbf a=(a_0,\ldots,a_m)^{\mathsf t}.
\tag{IR12}
\]

Thus \(b\) is continuous as well.

The matrix is positive definite at every point of \(\mathcal O_\chi\). Indeed, a continuous subharmonic function of one complex variable has an atom-free Laplacian. For a nonzero vector \(v\),

\[
v^*M(s)v
=
\int\left|\sum_{k=0}^m v_k f_k(u)\right|^2\chi(u)\,d\nu_s(u).
\tag{IR13}
\]

The nonzero holomorphic function in this integral has a discrete zero set, which has zero \(\nu_s\)-mass. Since \(c(s)>0\), the integral is strictly positive. Continuity of \(M\) then supplies a uniform positive lower eigenvalue on each compact subset of \(\mathcal O_\chi\). No uniform lower bound for the original coefficient measure is required.

Commutation of weak Hessian derivatives gives

\[
\begin{aligned}
\partial_{\overline w}M_{jk}
&=-\pi_*\!\left(f_k\,\partial_{\overline u}\psi_j\,\overline D\right),&
\partial_{\overline w}b_j
&=-\pi_*\!\left(\partial_{\overline u}\psi_j\,\overline Q\right),\\
\partial_{\overline z}M_{jk}
&=-\pi_*\!\left(f_k\,\partial_{\overline u}\psi_j\,\overline A\right),&
\partial_{\overline z}b_j
&=-\pi_*\!\left(\partial_{\overline u}\psi_j\,E\right).
\end{aligned}
\tag{IR14}
\]

The absence of a \(\partial_{\overline u}f_k\) term is precisely where holomorphicity of the fixed modes is used. The first row belongs to \(L^2_{\rm loc}\) by (IR8). The second row belongs to \(L^\infty_{\rm loc}\): the absolute values of \(A,E\) are bounded by a constant times \(C\), and (IR7) bounds a smooth larger cutoff average of \(C\).

Since \(M,b\) are continuous and all their \(\overline\partial\)-derivatives in the two complex parameter variables belong to \(L^2\), interior ellipticity of \(\overline\partial\) gives

\[
M,b\in W^{1,2}_{\rm loc}(\Delta_z\times\Delta_w).
\tag{IR15}
\]

This step supplies ordinary weak derivatives before any product or quotient rule involving \(\mathbf a\).

Using (IR6) in (IR14), and factoring the continuous coefficients \(a_k(s)\) through the vertical pushforward, gives

\[
\partial_{\overline s_\ell}b
=
-\bigl(\partial_{\overline s_\ell}M\bigr)\mathbf a,
\qquad
s_\ell\in\{z,w\}.
\tag{IR16}
\]

For \(\overline z\), this uses \(E=-a\overline A\); for \(\overline w\), it uses \(\overline Q=-a\overline D\). These identities are already well defined in \(L^2\).

On compact subsets of \(\mathcal O_\chi\), the matrix inverse in (IR12) and the Sobolev chain rule yield \(\mathbf a=-M^{-1}b\in W^{1,2}\). Differentiating (IR12) there and comparing with (IR16) gives

\[
M\,\partial_{\overline s_\ell}\mathbf a=0,
\qquad
\partial_{\overline s_\ell}\mathbf a=0.
\tag{IR17}
\]

The Weyl lemma proves (IR4). This is an exact cancellation for the original root, without a regularization commutator. It includes coefficients depending on both \(z\) and \(w\), and a field with nonzero bracket with \(\partial_u\).

## Annihilation along a nonlinear holomorphic fiber flow

This section does not require finite-mode dependence. Assume \(a(z,w,u)\) is continuous jointly and holomorphic in \((z,u)\) for every fixed \(w\). Let

\[
V=\partial_z+a(z,w,u)\partial_u.
\]

Suppose \(\beta=i\partial\overline\partial\phi\ge0\), \(\phi\in C^0\), and

\[
T=\frac{\beta^2}{2},\qquad
\beta^3=0,\qquad
S_T=\rho\,V\otimes\overline V,
\qquad
\rho\in L^1_{\rm loc},\quad
\rho>0\text{ almost everywhere}.
\tag{IR18}
\]

The root products are Bedford–Taylor products, and \(S_T\) is the cofactor matrix for the standard holomorphic volume form. An \(L^r\) density is permitted, but the proof needs only \(L^1\). Positive density throughout a local box is an additional hypothesis here, not a conclusion about the general limit.

The holomorphic ODE in each fixed-\(w\) fiber gives, on a common smaller box,

\[
\partial_zF(z,b,w)=a(z,w,F(z,b,w)),
\qquad
F(0,b,w)=b.
\tag{IR19}
\]

The solution is holomorphic in \((z,b)\), continuous in \(w\), and \(F_b\ne0\). The needed uniform bounds for its fiber derivatives follow from Cauchy estimates on smaller fiber disks. Therefore

\[
\Phi(w,z,b)=(z,w,F(z,b,w))
\tag{IR20}
\]

is a continuous family of fiberwise biholomorphisms. Integration can be changed fiber by fiber, with real Jacobian \(|F_b|^2\), without differentiating \(\Phi\) in \(w\).

The \(z\)-column of the closed-cofactor equation and its conjugate give

\[
\partial_z\rho+\partial_u(a\rho)=0,
\qquad
\partial_{\overline z}\rho+
\partial_{\overline u}(\overline a\rho)=0.
\tag{IR21}
\]

Under (IR20), these continuity equations say

\[
\widetilde\rho(w,z,b)
=
\rho\bigl(z,w,F(z,b,w)\bigr)|F_b(z,b,w)|^2
=
r(w,b).
\tag{IR22}
\]

They involve only fiber derivatives, so the change of coordinates is justified by Fubini and the smooth fiber maps. The Jacobian factor in (IR22) is essential for a nonlinear flow.

The well-defined Bedford–Taylor identity is

\[
dd^c(\phi T)=0.
\tag{IR23}
\]

In the coordinates (IR20), it gives

\[
r(w,b)\,
\partial_z\partial_{\overline z}
\phi\bigl(z,w,F(z,b,w)\bigr)=0
\tag{IR24}
\]

in the parameterwise distributional sense. To justify parameter-dependent tests, pull back a compactly supported product test and then smooth only its \(w\)-dependence. The function and every fiber derivative used by (IR23) converge uniformly. No \(w\)-derivative of \(a\), \(F\), or the pulled-back test appears in the operator.

For each \((w,b)\), the restricted potential in (IR24) is continuous and subharmonic in \(z\). Its interior Laplacian mass is locally uniformly bounded. Since \(r>0\) almost everywhere, positivity and Fubini imply that the restriction is harmonic for almost every parameter. Continuity of \(\phi\) and \(F\) then makes it harmonic for every parameter.

For each fixed \(w\), the function \(\phi\circ\Phi\) is psh in the two fiber variables \((z,b)\). Its \(z\overline z\) Hessian coefficient vanishes, so matrix positivity eliminates the entire \(z\)-row and column of that fiber Hessian. Returning to \((z,u)\), and disintegrating the vertical Hessian coefficients by Fubini in \(w\), gives

\[
\beta(V,\overline V)=0
\quad\text{as a positive measure}.
\tag{IR25}
\]

Positivity of the full ambient coefficient matrix now implies \(\iota_V\beta=0\), including its singular part and mixed coefficients.

Thus arbitrary continuous families of holomorphic fiber flows admit the annihilation passage. Combining this passage with the finite-mode theorem proves holomorphicity on the active locus under (IR18) and the finite-mode form (IR1), provided the initial fiber-holomorphic flow hypothesis holds. The argument never identifies an ordinary coefficient product \(\beta S_T\).

## The general convolution boundary

For a general continuous field \(V\) annihilating a positive matrix-valued root measure, ordinary convolution still gives useful zeroth-order estimates. Let \(\beta_\varepsilon=\beta*\kappa_\varepsilon\), \(V_\varepsilon=V*\kappa_\varepsilon\), and let \(\omega_V\) be a local modulus of continuity. On smaller compact sets,

\[
\begin{aligned}
q_\varepsilon
&=\beta_\varepsilon(V_\varepsilon,\overline V_\varepsilon)
\le
C\omega_V(2\varepsilon)^2
(\operatorname{tr}\beta)*\kappa_\varepsilon,\\
\|\beta_\varepsilon V_\varepsilon\|_{L^1}
&\le
C\omega_V(2\varepsilon)\operatorname{mass}(\beta),\\
\|\nabla q_\varepsilon\|_{L^1}
&\le
C\frac{\omega_V(2\varepsilon)^2}{\varepsilon}
\operatorname{mass}(\beta).
\end{aligned}
\tag{IR26}
\]

The first inequality follows by replacing \(V_\varepsilon(x)\) inside the integral by \(V_\varepsilon(x)-V(y)\), since \(\beta(dy)V(y)=0\). Positivity gives the second; differentiating the same quadratic expression and using \(\|\nabla V_\varepsilon\|_\infty\le C\omega_V(\varepsilon)/\varepsilon\) gives the third, with a harmless enlarged mollifier when its derivative is estimated.

These bounds do not control the required inverse transverse matrix. The corresponding first derivative estimate for the mixed contraction has the linear cost \(\omega_V(\varepsilon)/\varepsilon\), which need not tend to zero. Even a favorable quadratic modulus for \(q_\varepsilon\) does not by itself turn the mixed equation into an unweighted Cauchy–Riemann equation. The moment cancellation above removes this cost because its unknown direction has finitely many fixed holomorphic modes.

Nor does a merely leafwise holomorphic coordinate change preserve positivity. For example,

\[
\Phi(z,w,u)=(z,w,u+z\overline w)
\tag{IR27}
\]

is holomorphic along each fixed-\(w\) fiber, but the pullback of the psh potential \(|u|^2\) is \(|u+z\overline w|^2\). At \(z=w=0\), \(u\ne0\), its \((z,w)\) complex Hessian is

\[
\begin{pmatrix}
0&\overline u\\
u&0
\end{pmatrix},
\tag{IR28}
\]

which has a negative eigenvalue. Consequently pulling a potential through a continuous transverse flow box, smoothing there, and pushing it back cannot be assumed to preserve ambient plurisubharmonicity. The flow argument in the preceding section uses only fiberwise change of variables and never performs that regularization.

## Remaining boundary

If the absolutely continuous root has rank two almost everywhere and is annihilated by \(V\), then \(C_{\rm ac}>0\) almost everywhere. Fubini makes \(\mathcal O_\chi\) a full-measure open subset of the parameter box for a nonzero nonnegative test. Full measure does not remove its complement. The inverse averaged-coefficient condition from [the preceding note](general-cofactor-root-compensation.md#an-inverse-coefficient-removability-criterion) remains an additional possible route; no such bound is asserted here.

The result genuinely treats nonlinear vertical fields and derives weak derivatives from finite root mass. It does not establish a holomorphic first integral \(w\), fiberwise holomorphic dependence, continuity of the actual limiting direction, or finite-mode dependence for the general Ricci-flat degeneration. For infinitely many holomorphic modes, the moment matrices need not have an inverse bound uniform in their dimension; the finite-dimensional proof therefore does not pass to that limit automatically.

The weighted twist and Fisher vanishing in [the energy-defect theorem](general-cofactor-energy-defect.md) has not yet supplied these missing structures or the needed general commutator estimate. General weak holomorphicity and global continuation remain open.
