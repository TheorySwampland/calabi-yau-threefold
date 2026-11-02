# A flat harmonic kernel jump with an interior buffer

Date: 2026-11-01. Status: explicit local-domain example with proof; new deductions await independent review. This is not a counterexample on GH-conical balls or to the compact strict-CY finiteness problem.

## Result

Uniformly bounded harmonic functions can have \(\bar\partial\)-error tending to zero while staying a definite distance from the holomorphic functions, even on every fixed inner buffer. This occurs on smoothly converging, noncollapsed, flat Kähler domains of complex dimension three whose ambient canonical bundle is trivial.

The obstruction is a degree-one holomorphic mode appearing only at the limit. It is produced by varying unitary monodromy over an elliptic curve; it does not use high harmonic modes, curvature concentration, a nonsmooth boundary, or failure of scalar harmonic convergence. The nonzero first homology and nonconical limit are essential boundaries of this example.

## Flat domain

Let \(E=\mathbf C/(\mathbf Z+i\mathbf Z)\), with area one. For \(t>0\), form the quotient of \(\mathbf C_z\times\mathbf C_w\times\mathbf C_\zeta\) by

\[
T_1(z,w,\zeta)=(z+1,e^{it}w,e^{-it}\zeta),
\qquad T_2(z,w,\zeta)=(z+i,w,\zeta).
\tag{1}
\]

The action is free, properly discontinuous, holomorphic and isometric. The quotient \(M_t\) is a complete flat Kähler threefold, the total space of \(L_t\oplus L_t^{-1}\to E\), where \(L_t\) is a unitary flat holomorphic line bundle. The form \(dz\wedge dw\wedge d\zeta\) is invariant, so \(K_{M_t}\) is trivial.

Take the smooth relatively compact domain

\[
D_t=\{|w|^2+|\zeta|^2<1\}\subset M_t,
\qquad
D_{t,\rho}=\{|w|^2+|\zeta|^2<\rho^2\},
\quad0<\rho<1.
\tag{2}
\]

Each inner domain has distance at least \(1-\rho\) from the outer boundary: the fiber norm is a one-Lipschitz function on the ambient flat quotient. Choose a sequence \(t_j\to0\) with \(t_j/(2\pi)\) irrational, for example \(t_j=2\pi\sqrt2/j\). Then \(L_{t_j}\) has infinite order in \(\operatorname{Pic}^0(E)\).

There is an explicit smooth trivialization over the fixed manifold \(E\times\mathbf C^2\): on the universal cover, with \(z=x+iy\), put

\[
w=e^{itx}v,\qquad \zeta=e^{-itx}\xi.
\tag{3}
\]

The transformation law in (1) makes (3) well-defined on the quotient. In this trivialization the metric is

\[
g_t=|dz|^2+|dv+itv\,dx|^2+|d\xi-it\xi\,dx|^2.
\tag{4}
\]

Both \(g_t\) and its compatible complex structure converge smoothly on the closed fiber ball to the product structure at \(t=0\). The volume form is exactly \(dA_E\,dA_v\,dA_\xi\). Thus the domains converge smoothly, and their ambient geometries are uniformly noncollapsed at any fixed sufficiently small radius. Their limit is \(E\times B^2\), not a cone ball.

## The holomorphic kernel

For irrational \(t/(2\pi)\), every holomorphic function on \(D_t\) is invariant under the circle action

\[
R_s(z,w,\zeta)=(z,e^{is}w,e^{-is}\zeta).
\tag{5}
\]

To see this, expand a lifted function near the zero section:

\[
h(z,w,\zeta)=\sum_{p,q\ge0}a_{pq}(z)w^p\zeta^q.
\]

Invariance under (1) makes \(a_{pq}\) a holomorphic section of the degree-zero flat bundle with character \(e^{-i(p-q)t}\) on the real period and character one on the imaginary period. If \(p\ne q\), this character is nontrivial, and its holomorphic sections vanish. Indeed, integrating the flat Bochner identity for a holomorphic section over the compact elliptic curve makes the section parallel, and nontrivial holonomy excludes a nonzero parallel section. If \(p=q\), the coefficient is a holomorphic function on \(E\), hence constant. The resulting local series is invariant under (5), and analytic continuation proves the assertion on \(D_t\).

At \(t=0\), the additional functions \(v\) and \(\xi\) are holomorphic. Thus the degree-one part of the holomorphic kernel increases at the limit, although the underlying domains, metrics and complex structures converge smoothly.

## Bounded harmonic approximation

Define the entire function

\[
I_1(s)=\sum_{k=0}^{\infty}\frac{(s/2)^{2k+1}}{k!(k+1)!}.
\]

On the cover, write \(w=re^{i\vartheta}\) and set

\[
f_t(z,w,\zeta)
=e^{-itx}e^{i\vartheta}\frac{I_1(tr)}{I_1(t)}.
\tag{6}
\]

At \(w=0\), interpret this by its smooth power series in \(w\) and \(|w|^2\). Formula (1) shows that \(f_t\) descends to \(D_t\). Positivity of the series coefficients gives \(|f_t|\le1\) there.

The series satisfies \(s^2I_1''+sI_1'-(s^2+1)I_1=0\). The Euclidean Laplacian of (6) is therefore

\[
e^{-itx}e^{i\vartheta}
\left(A_t''+r^{-1}A_t'-r^{-2}A_t-t^2A_t\right)=0,
\qquad A_t(r)=I_1(tr)/I_1(t).
\tag{7}
\]

Thus \(f_t\) is harmonic, including at \(w=0\) by smoothness. Its antiholomorphic base derivative is \(\partial_{\bar z}f_t=-itf_t/2\); its antiholomorphic fiber derivative is \(O(t^2)\), uniformly on the closed domain. In particular,

\[
\|\bar\partial f_t\|_{L^2(D_t)}=O(t)\longrightarrow0.
\tag{8}
\]

Under (3), the function becomes

\[
f_t(v,\xi)=b_t(|v|)v,
\qquad b_t(r)=\frac{I_1(tr)}{r I_1(t)}=1+O(t^2).
\]

The expansion is smooth in \(t\) and \(|v|^2\), so \(f_t\to v\) in every fixed smooth norm on the closed domain. The \(\bar\partial\)-error also tends to zero in every fixed smooth norm under this identification. This is a low-mode kernel jump, not a loss of control of the harmonic functions.

## Bergman projection and the buffer

Let \(P_t\) be orthogonal projection in \(L^2(D_t)\) onto its closed holomorphic subspace. All holomorphic functions are invariant under (5), whereas

\[
f_t\circ R_s=e^{is}f_t.
\]

The domain and volume form are invariant under this action. Averaging the inner product against \(R_s\) therefore gives \(f_t\perp\operatorname{Hol}(D_t)\), and

\[
P_tf_t=0.
\tag{9}
\]

For every fixed \(0<\rho<1\), smooth convergence and the exact volume form yield

\[
\lim_{t\to0}\|f_t-P_tf_t\|_{L^2(D_{t,\rho})}^2
=\int_{E\times B^2_\rho}|v|^2
=\frac{\pi^2\rho^6}{6}>0.
\tag{10}
\]

The same orthogonality holds for the Bergman projection formed on \(D_{t,\rho}\) itself. In fact, for every \(h_t\in\operatorname{Hol}(D_{t,\rho})\cap L^2(D_{t,\rho})\),

\[
\|f_t-h_t\|_{L^2(D_{t,\rho})}^2
=\|f_t\|_{L^2(D_{t,\rho})}^2+\|h_t\|_{L^2(D_{t,\rho})}^2.
\tag{11}
\]

Thus no choice of holomorphic functions on the inner domains approximates \(f_t\) there. An interior buffer does not remove this degree-one obstruction, and no uniform estimate multiplying the error in (8) can force such approximation.

## Scope of the obstruction

The domains retract to \(E\), so \(H_1(D_t,\mathbf Z)=\mathbf Z^2\). Their unitary characters can vary continuously toward the trivial character. If the relevant first homology instead has a common finite exponent \(N\), every character takes values in the \(N\)-th roots of unity. Characters sufficiently close to the identity are then trivial. Such a bounded-torsion hypothesis eliminates this particular continuously varying-character mechanism; it does not prove stability of the full holomorphic kernel.

These domains are not GH-conical balls. They retain a macroscopic compact elliptic zero section, and their limit has nonzero first homology. On sufficiently small simply connected coordinate subdomains, ordinary local holomorphic coordinates exist and this monodromy obstruction disappears. In particular, the example does not refute the buffered estimate in the locally conical, bounded-torsion setting, the local Sun–Zhang question, or the strict compact CY finiteness proposition.

What it rules out is a proof relying only on smooth noncollapsed Ricci-flat convergence, bounded harmonic functions, arbitrarily strong smallness of their \(\bar\partial\)-errors, and an inner buffer. A further input must ensure that the relevant finite collection of limiting holomorphic modes is realized in the actual domains. The calculations above are elementary and independent of the earlier compact-test versus Neumann-domain obstruction.

## A flat buffered extension formula

The obstruction above is distinct from the high-frequency cost of extending a small closed error. On an exact Euclidean ball that cost has a sharp diagonal formula, extending the single-mode calculation in [the cutoff note](metric-cutoff-capacity.md).

Let \(n\ge2\), let \(f\in\mathcal H_{p,q}\) be a harmonic bihomogeneous polynomial on \(\mathbf C^n\), and put

\[
k=p+q,\qquad q\ge1,\qquad N=n+k-1,\qquad \alpha=\bar\partial f.
\]

Among globally \(L^2\), distributionally \(\bar\partial\)-closed forms \(\beta\) agreeing with \(\alpha\) on \(B_\rho\), the minimum norm is

\[
\inf_\beta\|\beta\|_{L^2(\mathbf C^n)}
=\sqrt{\frac Nq}\,\rho^N\|\alpha\|_{L^2(B_1)}.
\tag{12}
\]

Here \(0<\rho<1\). One explicit extension is \(\beta=\bar\partial U_\rho\), where

\[
U_\rho=
\begin{cases}
f,&r\le\rho,\\
\rho^{2N}r^{-2N}f,&r\ge\rho.
\end{cases}
\tag{13}
\]

The continuous piecewise smooth scalar \(U_\rho\) is locally \(W^{1,2}\); hence its derivative is closed without an interface delta term. To compute its norm, use the Euclidean real metric, so \(|\bar\partial r|^2=1/2\), and write \(F=\int_{S^{2n-1}}|f|^2\). Integration by parts and bihomogeneity give

\[
\|\alpha\|_{L^2(B_\rho)}^2=qF\rho^{2N}.
\]

For \(U=A(r)f\), the radial energy is

\[
\|\bar\partial U\|_2^2
=F\int_0^\infty
\left(2NqA^2+2qrAA'+\tfrac12r^2(A')^2\right)r^{2N-1}\,dr.
\]

The first two terms integrate to \(qF[r^{2N}A^2]_0^\infty=0\). Substituting the coefficient in (13) gives \(NF\rho^{2N}\), proving the upper bound in (12).

For sharpness, let \(P\) be the orthogonal projection of \(L^2_{0,1}(\mathbf C^n)\) onto its closed forms, \(E_\rho\) extension by zero from \(B_\rho\), and \(R_\rho\) restriction. The Fourier description of \(P=\bar\partial\Delta_{\bar\partial}^{-1}\bar\partial^*\), or its scalar radial equation, gives

\[
R_\rho PE_\rho\alpha=\frac qN\alpha.
\tag{14}
\]

Indeed, for a radial cutoff \(\chi(s)\), \(s=r^2\), the scalar equation for \(u=A(s)f\) is
\(sA''+(n+k)A'=q\chi'\).
Regularity at zero and decay at infinity give the interior constant \(A=q/N\) whenever \(\chi=1\) inside and vanishes outside. Approximation gives (14) for the characteristic function of \(B_\rho\). For any admissible \(\beta\),

\[
\|\alpha\|_{B_\rho}^2
=\langle\beta,PE_\rho\alpha\rangle
\le\|\beta\|_2\sqrt{q/N}\,\|\alpha\|_{B_\rho},
\]

which proves the lower bound.

Different spaces \(\bar\partial\mathcal H_{p,q}\) are orthogonal on concentric balls: Green's identity reduces their inner product to the spherical inner product of the original harmonic polynomials. Their minimal extensions are also orthogonal by (14) and self-adjointness of \(P\). Consequently (12) gives a bounded extension operator for every \(\alpha=\bar\partial f\in L^2(B_1)\) with \(f\) harmonic, with exact operator norm

\[
\|T_\rho\|
=\sup_{\substack{k\ge1\\1\le q\le k}}
\sqrt{\frac{n+k-1}{q}}\,\rho^{n+k-1}
=\sup_{k\ge1}\sqrt{n+k-1}\,\rho^{n+k-1}<\infty.
\tag{15}
\]

The part with \(k\) above a cutoff tends to zero exponentially as the cutoff grows. At \(\rho=1\), the \(q=1\) sector is unbounded.

This is a theorem on the exact flat model. It removes the high-mode extension cost after buffering, but does not construct representatives of its holomorphic modes on varying domains. It also concerns the unweighted coclosed error \(\bar\partial f\) of a harmonic scalar; it does not identify a weighted-coclosed mixed residual with this data class.

## A complete extension criterion

[Chiu, *Subquadratic harmonic functions on Calabi–Yau manifolds with maximal volume growth*, Theorem 1.2](https://onlinelibrary.wiley.com/doi/full/10.1002/cpa.22182) proves the following: on a complete noncompact Ricci-flat Kähler manifold with Euclidean volume growth, every real harmonic function satisfying \(|u|\le C(1+r)^s\) for some \(s<2\) is the real part of a global holomorphic function. Here “Calabi–Yau” means Ricci-flat Kähler; the theorem does not impose simple connectedness.

Suppose \(f=u+iv\) is harmonic on \(B_2(p)\), and \(u\) has such a global harmonic extension on a complete ambient manifold satisfying Chiu's hypotheses. Choose the resulting holomorphic function \(H=u+ig\). The Cauchy–Riemann equation gives

\[
|d(g-v)|\le C|\bar\partial f|.
\]

The form \(\bar\partial f\) is Hodge-harmonic on \(B_2\). Ricci-flat Bochner and the local mean-value estimate give
\(\sup_{B_1}|\bar\partial f|\le C\|\bar\partial f\|_{L^2(B_2)}\),
with a constant controlled by local noncollapse. Normalize the imaginary additive constant at \(p\), and integrate along minimizing radial geodesics to obtain

\[
\|H-f\|_{L^\infty(B_1)}
\le C\|\bar\partial f\|_{L^2(B_2)}.
\tag{16}
\]

This produces a holomorphic lift without a local Neumann estimate under the stated global extension and growth hypothesis. Those hypotheses have not been produced from a local GH splitting map. In the flat family above, (6) does extend to a global harmonic function on \(M_t\), but its Bessel factor grows exponentially for every \(t>0\); moreover the ambient quotient lacks Euclidean volume growth. Thus it does not fall in this positive sector.
