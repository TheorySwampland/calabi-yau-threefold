# Curvature barrier and finite cofactor mass

Date: 2026-10-27. Status: an exterior-square curvature inequality, a local cofactor estimate from a plurisubharmonic curvature barrier, and a finite-curve concentration theorem under a fixed uniform curvature bound. No higher metric-trace moment is assumed. The actual normalized curvature \(L^2\) estimate has not supplied the required barrier or a fixed open curvature bound, so nonvanishing of the ordinary finite cofactor part remains unresolved. Independent mathematical review remains pending.

The [global concentration theorem](general-cofactor-global-integrability.md) constructs \(T=F+D\), where \(F\) is the ordinary finite cofactor moment and \(D\) is positive and closed. The [null-current theorem](general-null-current-numerical-ray.md) places both numerical classes on the same rational ray. The estimate below instead compares cofactor density with the singularities of a local potential. Its input is an upper bound on the actual bundle curvature on an open set, or a plurisubharmonic majorant of that curvature there.

## Setting

Let \(\omega_t\in\alpha+tH\) be the Ricci-flat metrics on the compact Calabi–Yau threefold, with \(\alpha\) nef of numerical dimension two. Fix \(\omega_0\in H\), and write

\[
h_t=g_0^{-1}g_t,\qquad
S_t=\operatorname{adj}h_t,\qquad
\rho_t=\operatorname{tr}S_t,\qquad
T_t=\frac{\omega_t^2}{2},\qquad
K_t=|\operatorname{Rm}(g_t)|_{g_t}.
\tag{FM1}
\]

Cohomology gives uniform first moments of \(h_t\) and \(S_t\). Choose a global smooth representative \(\chi\in\alpha\) and normalized potentials

\[
\omega_t=\chi+t\omega_0+dd^c\varphi_t,
\qquad \sup_X\varphi_t=0.
\tag{FM2}
\]

The family is uniformly quasi-plurisubharmonic and bounded in \(L^1\). On a coordinate ball \(B\), take local smooth potentials for \(\chi+t\omega_0\). After subtracting one fixed constant, this gives

\[
\omega_t=dd^c u_t,
\qquad u_t\le0\text{ on }B,
\qquad u_t\longrightarrow u\text{ in }L^1_{\mathrm{loc}}(B)
\tag{FM3}
\]

along a subsequence, with \(u\) plurisubharmonic and not identically \(-\infty\). Statements using this limit concern the chosen subsequence. The bounded smooth changes between these potentials and \(\varphi_t\) do not affect their singularity exponents.

Use \(dd^c=i\partial\overline\partial\) in the local curvature calculation. Normalize the complex curvature norm so that \(K_t\) bounds the Griffiths curvature norm of \(T_X\) relative to \(g_t\); using a different full-curvature norm only inserts a fixed dimensional constant in the bounds below.

## Exterior-square inequality

In the coordinate frame \(e_i=\partial/\partial z_i\), put

\[
\widehat\rho_t
=\sum_{i<j}|e_i\wedge e_j|_{\wedge^2g_t}^2
=\sigma_2\bigl((g_{t,i\overline j})\bigr).
\tag{FM4}
\]

On relatively compact coordinate balls, \(\widehat\rho_t\) is uniformly comparable with \(\rho_t\). Regard the three bivectors in (FM4) as one nowhere-zero holomorphic section of \((\wedge^2T_X)^{\oplus3}\).

The induced curvature on \(\wedge^2T_X\) is the sum of the curvature actions on the two factors. Its upper Griffiths bound is therefore \(2K_t\omega_t\). The logarithmic norm formula for a holomorphic section gives

\[
dd^c\log|s|^2
=\frac{|\nabla's|^2}{|s|^2}
-\frac{|\langle\nabla's,s\rangle|^2}{|s|^4}
-\frac{\langle i\Theta s,s\rangle}{|s|^2},
\]

where the first two terms form a nonnegative \((1,1)\)-form. Hence, along the actual metrics,

\[
\boxed{
dd^c\log\widehat\rho_t\ge-2K_t\omega_t.
}
\tag{FM5}
\]

This is an inequality of \((1,1)\)-forms in fixed holomorphic coordinates. It is distinct from the scalar inequality \(d_t\Delta_{g_t}\log\rho_t\ge-C\rho_t\) used for logarithmic tail cutoffs. Its curvature term is the actual variable \(K_t\omega_t\).

Suppose for the moment that

\[
K_t\le M\quad\text{on the fixed ball }B
\tag{FM6}
\]

for all sufficiently small \(t\), where \(M>0\). Equations (FM3) and (FM5) imply

\[
dd^c\bigl(\log\widehat\rho_t+2Mu_t\bigr)\ge0.
\]

The exponential of a plurisubharmonic function is plurisubharmonic. Thus

\[
v_t=\widehat\rho_t e^{2Mu_t}
\quad\text{is nonnegative and plurisubharmonic on }B.
\tag{FM7}
\]

Since \(u_t\le0\), its \(L^1\) norm is bounded by the cohomological cofactor mass. The Euclidean submean inequality therefore gives, for \(B'\Subset B\),

\[
\boxed{
\sup_{B'}\widehat\rho_t e^{2Mu_t}\le C_{B',B},
\qquad
\rho_t\le C_{B',B}e^{-2Mu_t}\text{ on }B'.
}
\tag{FM8}
\]

The argument requires no lower bound for \(u_t\), no bounded oscillation of \(u_t\), and no metric-trace moment above \(L^1\). A uniform upper normalization of the potential and the first cofactor moment suffice for the submean step.

## Singularity exponent criterion

For a compact set \(A\Subset B'\), define

\[
c_A(u)=\sup\{c\ge0:e^{-2cu}\text{ is integrable on a neighborhood of }A\}.
\tag{FM9}
\]

If \(p>0\) satisfies

\[
pM<c_A(u),
\tag{FM10}
\]

then [Demailly–Kollár, Main Theorem 0.2](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/exponent_rev131113.pdf), applies to (FM3): \(e^{-2pMu_t}\) converges in local \(L^1\) near \(A\). Combining this with (FM8) proves

\[
\boxed{
\sup_t\int_A\rho_t^p\,d\mu<\infty
\quad\text{whenever }pM<c_A(u).
}
\tag{FM11}
\]

In particular:

* If \(c_A(u)>M\), some exponent \(p>1\) is available, so there is no cofactor concentration near \(A\).
* If \(c_A(u)>2M\), some exponent \(p>2\) is available, giving the cofactor moment required by the [weighted energy theorem](general-cofactor-energy-defect.md) near \(A\).
* If \(u\) has zero Lelong number at every point of \(A\), Skoda integrability gives \(c_A(u)=\infty\), and every finite power is available locally.

The last statement uses compactness of \(A\) to pass from the pointwise local integrability to a neighborhood of \(A\). It does not assert that zero Lelong numbers give bounded potentials.

The estimate also gives an explicit tail bound on each such compact set:

\[
\boxed{
\int_{A\cap\{\rho_t>N\}}\rho_t\,d\mu
\le C_{A,p}N^{1-p}
\quad(p>1\text{ satisfying (FM10)}).
}
\tag{FM12}
\]

Consequently the ordinary finite current \(F\) agrees with \(T\) on the open region where this local criterion holds. Unlike the global logarithmic boundary estimate, (FM12) actually bounds the discarded mass there.

## Finite-curve concentration

Now impose the prime-free proportional-square hypotheses

\[
\alpha^2=\kappa c_2(X),\qquad \kappa>0,
\qquad c_2(X)E>0\text{ for every prime divisor }E.
\tag{FM13}
\]

For every positive closed \((1,1)\)-current \(\beta\in\alpha\), a divisorial Siu term \(a[E]\), \(a>0\), would contradict

\[
0\le\alpha^2(\alpha-aE)
=-a\kappa c_2(X)E<0.
\]

The stronger [finite Lelong-support theorem](general-lelong-holonomy-selection.md#local-exponential-improvement) supplies the following uniform statement: for every \(\lambda>0\), there is a finite union \(Z_\lambda\) of actual \(\alpha\)-null curves such that

\[
\sup_t\int_A e^{-\lambda\varphi_t}\,d\mu<\infty
\quad\text{for every compact }A\Subset X\setminus Z_\lambda.
\tag{FM14}
\]

The finite exceptional set is independent of the potential subsequence. This previously established result includes pointwise Lelong jumps; it does not identify the entire unbounded locus of a potential with \(Z_\lambda\).

Let \(U\subset X\) be a fixed open set on which (FM6) holds. Combining (FM8) on coordinate balls with (FM14), at \(\lambda=2pM\), gives

\[
\boxed{
\sup_t\|S_t\|_{L^p(A)}<\infty
\quad\text{for every finite }p>1
\text{ and }A\Subset U\setminus Z_{2pM}.
}
\tag{FM15}
\]

Bounded smooth local changes between \(u_t\) and \(\varphi_t\) only change the constant. In particular, choosing \(p=2\) shows

\[
\operatorname{supp}(D|_U)\subseteq Z_{4M}\cap U.
\tag{FM16}
\]

Because \(D\) is positive and closed, the support theorem makes its restriction there a nonnegative linear combination of the local curve-integration currents. Isolated point support does not carry a positive closed current of bidimension \((1,1)\).

If the curvature bound is global, this becomes a finite global decomposition

\[
\boxed{
T=F+\sum_{j=1}^N a_j[C_j],
\qquad a_j\ge0,
\qquad \alpha C_j=0,
\qquad C_j\subset Z_{4M}.
}
\tag{FM17}
\]

Thus, under a global uniform curvature bound, the concentration defect is an algebraic curve current rather than a general positive closed current. If there are no actual \(\alpha\)-null curves, every set \(Z_\lambda\) in (FM14) is empty. Then (FM15) gives a global bound in every finite \(L^p\), in particular \(D=0\) and \(F=T\ne0\). In the prime-free residual, null curves are rigid but have not been excluded. The [null numerical ray](general-null-current-numerical-ray.md) allows every \([C_j]\) in (FM17) to be proportional to \(c_2(X)\), so numerical equality does not force any \(a_j\) to vanish.

Equation (FM17) is a conditional consequence of a global pointwise curvature bound. It is not asserted for the merely curvature-truncated currents \(W_M\) in the concentration theorem, whose defining regions can move with \(t\).

## Variable-curvature barrier

The fixed upper bound in (FM6) can be replaced by a genuinely variable majorant. Suppose on \(B\) there are plurisubharmonic functions \(\psi_t\), bounded above uniformly, with a finite \(L^1_{\mathrm{loc}}\) limit \(\psi\), and

\[
dd^c\psi_t\ge K_t\omega_t.
\tag{FM18}
\]

Then (FM5) makes \(\widehat\rho_t e^{2\psi_t}\) plurisubharmonic. The same submean proof gives

\[
\boxed{
\rho_t\le C_{B',B}e^{-2\psi_t}\text{ on }B',
\qquad
\sup_t\|S_t\|_{L^p(A)}<\infty
\text{ whenever }p<c_A(\psi).
}
\tag{FM19}
\]

If a finite coordinate cover has such barriers with limiting exponents strictly greater than one on smaller balls covering \(X\), one can choose a common \(p>1\). This gives global uniform integrability and hence \(F=T\ne0\). Exponents strictly greater than two give a common cofactor \(L^{2+\epsilon}\) bound. This is a criterion on curvature majorants and their singularity exponents; it does not require an \(L^p\) bound for \(\operatorname{tr}h_t\).

An equivalent sufficient implementation is a global quasi-plurisubharmonic family with

\[
C\omega_0+dd^c\psi_t\ge K_t\omega_t,
\tag{FM20}
\]

for a fixed \(C\), together with the same subcritical singularity-exponent condition. Add a bounded smooth local potential of \(C\omega_0\) to obtain (FM18). The added potential does not change a local singularity exponent.

## Remaining global estimate

The actual hypotheses give \(K_t\) bounded in \(L^2(\mu)\), and [curvature compactness](general-cofactor-curvature-saturation.md) gives convergence in measure and fixed-background BV bounds for bounded curvature functions. They do not supply (FM6) on a fixed open set. A moving sublevel set \(\{K_t\le M\}\) is not a domain on which (FM7) can be used with a uniform interior submean estimate.

Nor has (FM20) been derived. For example, pairing it with \(\omega_0^2\) would already imply the additional actual estimate

\[
\int_XK_t\omega_t\wedge\omega_0^2
\le C\int_X\omega_0^3.
\tag{FM21}
\]

The barrier requirement contains more information than this scalar integral inequality, including positivity in all complex directions and control of potential singularities. Establishing such a majorant is a concrete remaining route to finite mass.

A recent related method does not presently close this step. [Scheffler, *Auxiliary Hessian Equations*, Assumption 5 and Theorem 6](https://arxiv.org/html/2610.15866v1#S2.SS2.SSS2), gives a mean-value theorem for the linearized \((n-1)\)-Hessian operator under an \(L^q\) bound, \(q>2\), for its normalized Hessian density. For the actual threefold metric that density is proportional to \(\rho_t\), so this assumption is the missing cofactor moment itself. Its auxiliary-equation technique may still help construct a barrier, but no application here removes that hypothesis.

The new estimates are (FM5), (FM8), and (FM12): a curvature-form inequality, a potential-weighted pointwise cofactor bound, and a quantitative mass-tail estimate when the potential is subcritical. Together with the prime-free finite Lelong theorem they give (FM17). They do not yet force nonzero finite cofactor mass for the unrestricted compact Chern-null path.
