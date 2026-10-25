# Finite Lelong support and fixed-background holonomy

Date: 2026-10-25. Status: derived a uniform finite-curve localization theorem, nonconcentration of metric trace near fixed analytic sets, and a quantitative holonomy alternative; independent mathematical review remains pending. These results constrain the smooth prime-free residual but do not produce a rational selector or a holomorphic foliation.

Follow-up: [relative connection energy](general-projector-energy-selection.md) gives unconditional weighted estimates for the smallest metric eigenspace along Ricci-flat classes \(\alpha+tH\) with \(\nu(\alpha)=2\). Under \(\alpha^2=\kappa c_2(X)\) and full \(\mathrm{SU}_3\) holonomy, a uniform \(L^{15}\) metric-trace bound also makes the one-sided derivative vanish on the separated-eigenvalue region with the middle eigenvalue bounded below. Neither that trace bound nor a holomorphic subsheaf has been obtained.

## Setting and result

Let \(X\) be a smooth projective strict Calabi–Yau threefold, and suppose

\[
\alpha\in\operatorname{Nef}(X),\qquad
\nu(\alpha)=2,\qquad
\alpha^2=\kappa c_2(X),\quad\kappa>0,
\qquad c_2(X)E>0\text{ for every prime divisor }E.
\tag{1}
\]

Write \(\mathcal P(\alpha)\) for all positive closed \((1,1)\)-currents in \(\alpha\). The [existing null-curve theorem](general-null-holonomy-selection.md) makes every \(\alpha\)-null curve Chow-rigid. Fix an integral ample class \(H\), set \(A=\alpha^2H\), and choose a sufficiently positive smooth form \(u\) satisfying the tautological curvature condition in Demailly's self-intersection theorem. Put \(B=\alpha^2[u]\).

For every \(c>0\), define

\[
\delta(c)=\frac{c^3}{c^2+B},
\qquad
Z_c=\bigcup_{\substack{C\text{ an integral curve}\\\alpha C=0,\ HC\le A/\delta(c)^2}}C.
\tag{2}
\]

Then \(Z_c\) is a finite union of rigid curves and

\[
\boxed{E_c(T):=\{x:\nu(T,x)\ge c\}\subset Z_c
\quad\text{for every }T\in\mathcal P(\alpha).}
\tag{3}
\]

The same finite set works for every current in the class and includes pointwise jumps of the Lelong number.

There is a different uniform statement for coefficient mass. For every fixed proper analytic subset \(Z\subset X\), every fixed Kähler form \(\omega_0\), and its metric neighborhoods \(N_r(Z)\),

\[
\boxed{
\lim_{r\downarrow0}\sup_{T\in\mathcal P(\alpha)}
\int_{N_r(Z)}T\wedge\omega_0^2=0.
}
\tag{4}
\]

The same conclusion holds for the actual Ricci-flat family \(\omega_t\in\alpha+tH\), \(0<t\le t_0\). This controls metric trace mass, not curvature or Hessian energy.

Finally, choose a Ricci-flat background \(g_0\) of full restricted \(\mathrm{SU}_3\) holonomy, as supplied by the [residual holonomy reduction](general-holonomy-inertia-selection.md), and use the matrix logarithm

\[
K_t=-\frac{\log(g_0^{-1}g_t)}{\log(1/t)}.
\tag{5}
\]

If \(\|\bar\partial K_t\|_{L^2(g_0)}\to0\), then \(K_t\to I/3\) strongly in \(L^2(g_0)\), and a definite amount of metric trace mass concentrates on sets of volume tending to zero. By (4), that concentration cannot be confined to shrinking neighborhoods of a fixed proper analytic set. The argument does not prove that this derivative tends to zero.

## Divisorial exclusion and curve degree

If \(T\in\mathcal P(\alpha)\) had a divisorial Siu term \(a[E]\), \(a>0\), then \(\alpha-aE\) would be pseudoeffective. Nefness of \(\alpha\) would give

\[
0\le\alpha^2(\alpha-aE)
=-a\kappa c_2(X)E<0,
\tag{6}
\]

a contradiction. Thus every current in \(\mathcal P(\alpha)\) has zero divisorial Siu part.

Use [Demailly, *Regularization of closed positive currents and intersection theory*, Theorems 1.7 and 7.2, manuscript pages 5 and 35](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/regularization.pdf). Its auxiliary condition is that the tautological curvature plus the pullback of \(u\) is nonnegative; a sufficiently large multiple of an ample form provides such \(u\).

Since there is no divisorial Lelong component, the first two jumping thresholds are zero. The degree-two self-intersection current therefore lies in \(\alpha^2\) and dominates

\[
\sum_C\nu(T,C)^2[C],
\tag{7}
\]

where the sum runs over curves with positive generic Lelong number. Pairing with \(\alpha\) and then \(H\) yields

\[
\alpha C=0,
\qquad
\sum_C\nu(T,C)^2 HC\le A.
\tag{8}
\]

The zero pairing in the first assertion uses \(\alpha^3=0\), positivity of the residual current, and nefness of \(\alpha\).

## Pointwise jump control

Fix \(x\in X\) with \(a=\nu(T,x)>0\), and let \(b\) be the supremum of the generic Lelong numbers of curves through \(x\), with value zero if there are none. In the localized theorem with \(\Xi=\{x\}\), the thresholds are

\[
b_1=b_2=0,\qquad b_3=b,\qquad b_4=a.
\tag{9}
\]

If \(a>b\), its degree-three current lies in \(\alpha^2(\alpha+b[u])\) and dominates \(a^2(a-b)[x]\). If \(a=b\), the following inequality is automatic. In either case,

\[
a^2(a-b)\le\alpha^3+b\alpha^2[u]=bB,
\qquad
b\ge\frac{a^3}{a^2+B}.
\tag{10}
\]

In particular \(b>0\). It is achieved by a curve through \(x\): the analytic set \(E_{b/2}(T)\) has finitely many curve germs there, and every curve with generic Lelong number greater than \(b/2\) is among them. The increasing function on the right of (10), together with (8), proves the degree bound in (2) whenever \(a\ge c\).

There are only finitely many \(\alpha\)-null integral curves of bounded \(H\)-degree. Indeed the relevant Chow spaces are projective and of finite type, while an integral cycle in a positive-dimensional family would contradict Chow rigidity. Irreducibility is open at an integral cycle, so each such point belongs to a zero-dimensional component. This proves finiteness of \(Z_c\) and (3).

The theorem localizes positive Lelong numbers. It does not assert that the entire unbounded locus of a potential, or every energy defect, is contained in \(Z_c\).

## Analytic-set trace nonconcentration

For a positive closed \((1,1)\)-current \(T\), its coefficient restriction \(\mathbf1_ZT\) to an analytic set is again positive and closed. This follows from [El Mir, Theorem II.5](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6356-11511_2006_Article_BF02392374.pdf#page=22). The support theorem identifies its codimension-one part with the divisorial Siu part; a current of this bidegree supported in codimension at least two vanishes. Equation (6) consequently gives

\[
(T\wedge\omega_0^2)(Z)=0
\quad\text{for every }T\in\mathcal P(\alpha).
\tag{11}
\]

The set \(\mathcal P(\alpha)\) is weakly compact. If (4) failed, there would be \(r_j\downarrow0\) and \(T_j\to T\) with a fixed positive amount of trace mass in \(N_{r_j}(Z)\). For every fixed closed neighborhood of \(Z\), the upper semicontinuity inequality for weak convergence of measures bounds this mass by the limiting mass of that neighborhood. Shrinking the neighborhood would contradict (11). This proves (4).

For the Ricci-flat path, a sequence with \(t_j\to0\) has a subsequential current limit in \(\mathcal P(\alpha)\); a sequence with \(t_j\to t_*>0\) converges smoothly. The same compactness argument proves the asserted uniform estimate for all \(0<t\le t_0\).

No rate in \(r\) is obtained. The conclusion concerns one fixed analytic set at a time and does not provide uniform integrability over arbitrary measurable sets.

## Local exponential improvement

Let \(\phi_t\) be the normalized potentials and \(v_t=t\phi_t'\) from the [weak-collapse estimate](general-weak-collapse-selection.md). For every \(\lambda>0\), there is a finite union \(Z_\lambda\) of \(\alpha\)-null curves such that, for every compact \(K\Subset X\setminus Z_\lambda\),

\[
\sup_t\int_K e^{-\lambda\phi_t}\,d\mu<\infty,
\qquad
\sup_t\int_K e^{\lambda|v_t|}\,d\mu<\infty.
\tag{12}
\]

Choose \(c>0\) small enough for Skoda integrability at an exponent strictly larger than the desired one, and use (3). Every subsequential potential limit has that local integrability outside \(Z_c\). Normalized quasi-plurisubharmonic compactness and [Demailly–Kollár, Main Theorem 0.2](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/exponent.pdf) then give uniform bounds on each compact subset there. The earlier pointwise estimate

\[
-C\le v_t\le C-\frac{\phi_{t/e}}{1-e^{-1}}
\tag{13}
\]

transfers the conclusion to \(v_t\), after adjusting the exponent and hence the finite exceptional set.

This is an arbitrary-exponent local improvement of the global estimate, with an exponent-dependent exceptional set. It is not a uniform bound on the potentials themselves.

## Fixed holonomy and concentration

Normalize \(\mu=dV_{g_0}/V_0\), and put \(L_t=\log(1/t)\), \(V_t=\int\omega_t^3/6\). Both metrics are Ricci-flat for the same complex structure, so

\[
\det(g_0^{-1}g_t)=V_t/V_0,
\qquad
c_t:=\operatorname{tr}K_t=-\frac{\log(V_t/V_0)}{L_t}\longrightarrow1.
\tag{14}
\]

The trace is spatially constant. Bochner parallelism and the irreducible \(\mathrm{SU}_3\) representation give \(H^0(X,\operatorname{End}_0TX)=0\). The fixed elliptic operator on this trace-free bundle therefore has a positive spectral gap \(\lambda_0\):

\[
\boxed{
\left\|K_t-\frac{c_t}{3}I\right\|_{L^2(\mu,g_0)}^2
\le\lambda_0^{-1}\|\bar\partial K_t\|_{L^2(\mu,g_0)}^2.
}
\tag{15}
\]

Write \(\varepsilon_t=\|\bar\partial K_t\|_2^2\), and define

\[
B_t=\left\{\left|K_t-\frac{c_t}{3}I\right|_{g_0}>\frac1{12}\right\}.
\]

Chebyshev's inequality and (15) give

\[
\mu(B_t)\le\frac{144\varepsilon_t}{\lambda_0}.
\tag{16}
\]

For small \(t\), \(c_t\ge3/4\). On \(X\setminus B_t\), every eigenvalue of \(K_t\) is at least \(1/6\); hence

\[
g_t\le t^{1/6}g_0\quad\text{on }X\setminus B_t.
\tag{17}
\]

Let \(T_t=\operatorname{tr}_{g_0}g_t\). Cohomology gives

\[
\int_XT_t\,d\mu
=\frac{(\alpha+tH)\omega_0^2}{2V_0}\longrightarrow
M:=\frac{\alpha\omega_0^2}{2V_0}>0.
\tag{18}
\]

By (17), at least \(M/2\) of this trace mass lies on \(B_t\) for all sufficiently small \(t\). Consequently, \(\varepsilon_t\to0\) forces concentration on sets of vanishing \(\mu\)-measure. If instead \(\|T_t\|_{L^q(\mu)}\le C_q\) for some \(q>1\), then

\[
\boxed{
\varepsilon_t\ge
\frac{\lambda_0}{144}
\left(\frac{M}{2C_q}\right)^{q/(q-1)}
}
\tag{19}
\]

for all small \(t\). Uniform integrability of \(T_t\) already excludes \(\varepsilon_t\to0\), without a power bound.

Equation (4) rules out the special case \(B_t\subset N_{r_t}(Z)\), \(r_t\to0\), for a fixed proper analytic set \(Z\). It does not rule out diffuse or moving concentration. Nor do the scalar gradient bounds for \(v_t\) imply the derivative hypothesis in (15). A weak holomorphic subbundle argument would have to control its one-sided projection equation; making the entire logarithmic endomorphism holomorphic would give a scalar limit here.

## Zero-Lelong endpoint limitation

The finite-curve theorem does not eliminate the logarithmic loss in the preceding scalar estimate. This can be seen on the same compact \(X\) with the fixed metric \(g_0\), without constructing a Ricci-flat parameter path. Choose a smooth ample divisor \(D\), a defining section with \(q=|s_D|^2\le1\), and a constant \(a_0\) large enough that

\[
\tau_\epsilon=a_0-\log(q+\epsilon)\ge e^2,
\qquad
F(\tau)=\frac{\tau}{\sqrt{\log\tau}},
\qquad
w_\epsilon=F(\tau_\epsilon)-\int_XF(\tau_\epsilon)\,d\mu.
\tag{20}
\]

The inequalities \(F'\ge0\), \(F''\le0\) and \(dd^c\log(q+\epsilon)\ge-C\omega_0\) imply \(dd^cw_\epsilon\le C'\omega_0\). The functions have a uniform lower bound and every exponential moment uniformly bounded. Since \(F(\tau)=o(\tau)\), the limiting quasi-plurisubharmonic function \(-w\) has zero Lelong number at every point, including \(D\).

Near \(D\), the limiting normal-disk calculation gives

\[
|\nabla w|^2\asymp\frac{e^\tau}{\log\tau},
\qquad d\mu\asymp e^{-\tau}d\tau\,dV_D,
\qquad
\log(e+|\nabla w|)\asymp\tau.
\]

Therefore

\[
\int\frac{|\nabla w|^2}{\log^p(e+|\nabla w|)}\,d\mu
\asymp\int^\infty\frac{d\tau}{\tau^p\log\tau},
\tag{21}
\]

which diverges at \(p=1\), and also without the logarithmic denominator. Fatou's lemma gives divergence of the corresponding smooth regularization energies. Rescaling ensures \(\Delta w_\epsilon\le m\) for any prescribed \(m>0\), so \(r_\epsilon=m-\Delta w_\epsilon\ge0\) and \(\int r_\epsilon=m\).

This example retains zero Lelong numbers, all exponential moments, a bounded positive Hessian part, and the positive Poisson-source structure. It is a limitation of those scalar inputs, not an example of the actual \(v_t\) or of a positive current in \(\alpha\).

The new geometric restriction is uniform finite support for positive Lelong thresholds and absence of analytic trace concentration. The remaining route to selection must still control matrix derivatives or diffuse concentration in the actual Ricci-flat family. No such control, rational selector, or resolution of deformation finiteness is claimed.
