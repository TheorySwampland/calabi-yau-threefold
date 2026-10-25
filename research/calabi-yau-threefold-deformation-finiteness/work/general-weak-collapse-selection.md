# Weak spatial control along a compact Ricci-flat path

Date: 2026-10-25. Status: derived unconditional scalar spatial estimates and weak compactness of normalized matrix logarithms; independent mathematical review remains pending. No bounded-potential, curvature, or regular-collapse hypothesis is imposed. The estimates do not construct a holomorphic kernel or resolve the smooth Euler-zero prime-free selector.

Continuation: [finite Lelong support and background holonomy](general-lelong-holonomy-selection.md) localizes every fixed positive Lelong level on a uniform finite union of rigid curves in the smooth prime-free residual, and excludes metric trace concentration near a fixed proper analytic set. Its holonomy alternative is conditional on decay of a fixed-background derivative of the normalized matrix logarithm; that decay and a holomorphic foliation remain unproved.

## Result

Let \(X\) be a compact Kähler threefold with trivial canonical bundle, \(\alpha\) a nef class of numerical dimension two, and \(H\) a Kähler class. Fix smooth representatives \(\theta\in\alpha\), \(\omega_H\in H\) with \(\omega_H>0\), and write the Ricci-flat metric as

\[
\omega_t=\theta+t\omega_H+dd^c\phi_t,
\qquad
\int_X\phi_t\,d\mu=0,
\qquad 0<t\le t_0<1,
\tag{1}
\]

where \(\mu\) is the fixed normalized holomorphic volume measure. Put \(v_t=t\partial_t\phi_t\). There are constants \(\lambda,C>0\), independent of \(t\), such that

\[
\boxed{\int_Xe^{\lambda|v_t|}\,d\mu\le C.}
\tag{2}
\]

Moreover, with spatial gradient measured using the moving metric,

\[
\boxed{
\sup_t\int_X|\nabla v_t|_{g_t}^p\,d\mu<\infty
\quad(1\le p<2),
}
\tag{3}
\]

and, for every \(\delta>0\),

\[
\boxed{
\sup_t\int_X
\frac{|\nabla v_t|_{g_t}^2}
{\log^{1+\delta}(e+|\nabla v_t|_{g_t})}\,d\mu<\infty.
}
\tag{4}
\]

These estimates do not assume \(\sup_t\|\phi_t\|_\infty<\infty\). Thus they apply to the general prime-free proportional-square residual without importing the bounded Green potentials available in the earlier quotient route.

There is also a global positive weak candidate. Fix a smooth Kähler metric \(g_0\), let \(h_t=g_0^{-1}g_t\), and set

\[
L_t=\log(1/t),\qquad
K_t=-L_t^{-1}\log h_t.
\tag{5}
\]

For every finite \(p\ge1\),

\[
\|(K_t)_-\|_{L^p(\mu,g_0)}=O_p(L_t^{-1}),
\qquad
\operatorname{tr}K_t=1+O(L_t^{-1}).
\tag{6}
\]

The fields \(K_t\) have weak subsequential limits which are positive Hermitian endomorphisms of trace one. With the same fixed background, two ample approaches of equal \(\alpha^2\)-degree satisfy

\[
\|K_t(H_0)-K_t(H_1)\|_{L^2(\mu,g_0)}
=O\!\left(\frac{\sqrt t}{\log(1/t)}\right).
\tag{7}
\]

This does not assert uniqueness of the subsequential limit, rank one, or spatial regularity of that endomorphism.

## Scalar equation

Write \(k_t=\alpha+tH\), \(V_t=k_t^3/6\), and

\[
S_t=tg_t^{-1}\partial_tg_t,
\quad
m_t=\frac{tV_t'}{V_t},
\quad
M_t=\int_X\operatorname{tr}(S_t^2)\,d\mu
=-t^2(\log V_t)'',
\quad
u_t=t^2\partial_t^2\phi_t.
\tag{8}
\]

The [global harmonic identity](general-cohomological-collapse-selection.md#global-harmonic-variation) gives \(m_t=1+O(t)\) and \(M_t=1+O(t^2)\). Differentiate \(\omega_t^3/6=V_t\mu\). For the nonpositive-spectrum operator \(\Delta_t=\Lambda_{\omega_t}dd^c\),

\[
\Delta_tv_t=m_t-r_t,
\qquad r_t=t\operatorname{tr}_{\omega_t}\omega_H\ge0,
\qquad \int_Xr_t\,d\mu=m_t,
\tag{9}
\]

and

\[
\Delta_t\nu_t=f_t-M_t,
\qquad f_t=\operatorname{tr}(S_t^2)\ge0.
\tag{10}
\]

Both \(v_t\) and \(\nu_t\) have zero \(\mu\)-mean.

Ricci-flatness and the [uniform diameter theorem of Tosatti, Theorem 3.1](https://ems.press/content/serial-article-files/31676#page=5) allow the normalized Poisson estimate already proved in [the parameter note](quotient-null-ricci-parameter.md#a-normalized-poisson-estimate-through-collapse): if \(\Delta u=q-\int q\), \(q\ge0\), and \(\int u=0\), then

\[
\sup u\le C\operatorname{diam}(g_t)^2\int q\,d\mu.
\tag{11}
\]

The estimate uses normalized volume and does not require noncollapse. Apply it to \(-v_t\) and \(\nu_t\), respectively. Equations (8)–(10) yield

\[
v_t\ge-C_0,
\qquad \nu_t\le C_1.
\tag{12}
\]

The bounded-potential assumption in the older quotient setting is not used in these two inequalities.

## Exponential velocity bound

Since \(\omega_t>0\) and the smooth backgrounds in (1) stay bounded, there is a fixed Kähler form \(\omega_0\) and constant \(B\) such that

\[
dd^c\phi_t\ge-B\omega_0.
\]

Normalized quasi-plurisubharmonic compactness and uniform exponential integrability therefore give

\[
\sup_X\phi_t\le C_2,
\qquad
\int_Xe^{-a\phi_t}\,d\mu\le C_3
\tag{13}
\]

for some fixed \(a>0\). The inputs are [Guedj–Zeriahi, Proposition 2.7 and Remark 5.10](https://www.math.univ-toulouse.fr/~guedj/fichierspdf/JGA05.pdf#page=20); the latter gives a uniform exponential sublevel-volume bound. Changing from a fixed Kähler volume to the smooth positive measure \(\mu\), and from supremum to mean normalization, only changes the constants.

Let \(s=-\log t\), \(\Phi(s)=\phi_{e^{-s}}\), and \(v(s)=v_{e^{-s}}\). Then

\[
\partial_s\Phi=-v,
\qquad
\partial_sv=-v-\nu\ge-v-C_1.
\tag{14}
\]

Integrating the second inequality forward over one unit of logarithmic time gives

\[
v(s+r)\ge e^{-r}v(s)-C_1(1-e^{-r}),
\qquad 0\le r\le1.
\]

Consequently,

\[
\Phi(s)-\Phi(s+1)
=\int_0^1v(s+r)\,dr
\ge(1-e^{-1})v(s)-C_1e^{-1}.
\tag{15}
\]

Combine this with the upper bound in (13):

\[
v(s)\le C_4-\frac{\Phi(s+1)}{1-e^{-1}}.
\tag{16}
\]

The exponential bound in (13), at time \(s+1\), now bounds an exponential moment of \((v(s))_+\). Its negative part is bounded by (12). This proves (2).

## Spatial gradient estimate

Put \(W_t=v_t+C_0\ge0\). Fix the gradient convention by writing

\[
\Gamma_t(u)=\tfrac12\bigl(\Delta_t(u^2)-2u\Delta_tu\bigr).
\]

It differs from the squared real gradient norm only by a fixed numerical factor. Test (9) with \(e^{-bW_t}\), \(b>0\), and integrate by parts:

\[
b\int_Xe^{-bW_t}\Gamma_t(v_t)\,d\mu
=\int_Xe^{-bW_t}(m_t-r_t)\,d\mu
\le m_t.
\tag{17}
\]

By (2), \(\int e^{\lambda W_t}\,d\mu\le C\), after decreasing \(\lambda\) if necessary. For \(1\le p<2\), choose \(b=\lambda(2-p)/p\). Hölder's inequality gives

\[
\int_X\Gamma_t(v_t)^{p/2}\,d\mu
\le
\left(\frac{m_tp}{\lambda(2-p)}\right)^{p/2}
\left(\int_Xe^{\lambda W_t}\,d\mu\right)^{(2-p)/2}.
\tag{18}
\]

This proves (3). For \(1\le p<2\), the right side is at most \(C/(2-p)\). Integrate the estimates for \(p=2-\varepsilon\), \(0<\varepsilon<1\), against \(\varepsilon^\delta d\varepsilon\). For large \(z\),

\[
\int_0^1\varepsilon^\delta z^{2-\varepsilon}\,d\varepsilon
\asymp_\delta\frac{z^2}{\log^{1+\delta}z}.
\tag{19}
\]

Fubini's theorem proves (4). A further useful tail estimate, obtained by a truncated test in (9), is

\[
\mu\{\,|\nabla v_t|_{g_t}>R\,\}
\le C\frac{\log(e+R)}{R^2}.
\tag{20}
\]

Indeed the energy on \(\{W_t\le K\}\) is at most \(CK\), while (2) bounds \(\mu\{W_t>K\}\) exponentially; choose \(K\) proportional to \(\log(e+R)\).

There is a separate one-sided Hessian estimate. Set \(N_t=g_t^{-1}dd^cv_t\) and \(P_t=tg_t^{-1}\omega_H\ge0\). Then \(N_t=S_t-P_t\), so eigenvalue monotonicity gives

\[
\int_X|(N_t)_+|^2\,d\mu\le M_t,
\qquad
\int_X|N_t|\,d\mu\le\sqrt{M_t}+m_t.
\tag{21}
\]

The negative Hessian part is controlled here only in \(L^1\). Neither (18) nor (21) bounds \(N_t\) in \(L^2\).

## Positive logarithmic limit

For (5), let \(T_t=\operatorname{tr}_{g_0}g_t\). Positivity and bounded cohomology give \(\int_XT_t\,d\mu\le C\). Therefore

\[
\mu\{\log^+T_t>z\}\le Ce^{-z},
\qquad
\|\log^+T_t\|_{L^p(\mu)}\le C_p.
\tag{22}
\]

Each negative eigenvalue of \(K_t\) has magnitude at most \(L_t^{-1}\log^+T_t\), proving the first part of (6). The Ricci-flat volume equation gives

\[
\det h_t=tF_t(x),\qquad 0<c\le F_t(x)\le C.
\tag{23}
\]

Taking the logarithm proves the trace statement in (6). For small \(t\), define

\[
Q_t=\frac{(K_t)_+}{\operatorname{tr}(K_t)_+}.
\tag{24}
\]

Its denominator is at least \(1/2\). Thus \(0\le Q_t\le I\), \(\operatorname{tr}Q_t=1\), and

\[
\|K_t-Q_t\|_{L^p(\mu,g_0)}=O_p(L_t^{-1}).
\tag{25}
\]

A weak-* subsequence of the uniformly bounded fields \(Q_t\) has a positive trace-one limit. Equation (25) identifies it with the weak \(L^p\) limits of \(K_t\), for every finite \(p\ge1\).

For completeness, matrix logarithms contract the invariant positive-matrix distance:

\[
|\log A-\log B|_{\mathrm{HS}}\le\delta(A,B).
\tag{26}
\]

To prove this, write a positive-matrix path as \(h(s)=\exp X(s)\) and diagonalize \(X\) at a given parameter. The \((i,j)\) coefficient of \(h^{-1/2}h'h^{-1/2}\) equals \(X'_{ij}\) times

\[
\frac{\sinh((x_i-x_j)/2)}{(x_i-x_j)/2}\ge1,
\]

with value one on the diagonal. Integrate the resulting inequality \(|X'|_{\mathrm{HS}}\le|h^{-1/2}h'h^{-1/2}|_{\mathrm{HS}}\) and use a minimizing positive-matrix geodesic. Now combine (26) with the [ample-approach comparison](general-harmonic-approach-selection.md#metric-comparison) to obtain (7). Its stronger \(O(t/L_t)\) version holds when \(\alpha(H_1-H_0)^2=0\).

All statements in this section use one fixed background \(g_0\). They do not identify the endomorphisms obtained by changing that background, and they do not prove convergence of the whole parameter family.

## Remaining energy threshold

The logarithmic loss in (4) cannot be removed using only exponential integrability and the positive-source structure in (9). On a fixed compact Kähler manifold with a smooth divisor \(D\), let \(s_D\) be its defining section with a smooth Hermitian metric and put

\[
w_\varepsilon=-a\log(|s_D|^2+\varepsilon)
-\int_X-a\log(|s_D|^2+\varepsilon)\,d\mu.
\tag{27}
\]

These smooth functions have a uniform lower bound, a uniform exponential moment for sufficiently small exponent, and \(\Delta w_\varepsilon\le C\). Choosing a fixed \(m\ge C\) yields \(r_\varepsilon=m-\Delta w_\varepsilon\ge0\) and \(\int r_\varepsilon=m\). Nevertheless \(\int|\nabla w_\varepsilon|^2\) grows like \(\log(1/\varepsilon)\), as the normal disk calculation shows. This is an example for the scalar estimates; it is not asserted to arise from a Ricci-flat cohomology path.

Likewise, the proportional-square and Euler identities alone do not forbid normalized curvature concentration. For a Kummer K3 resolution \(S\to A/\{\pm1\}\), let \(a\) be the pullback of an ample orbifold class. On \(S\times E\), the split path based on \(\alpha=\operatorname{pr}_S^*a\) satisfies \(\alpha^2=(a^2/24)c_2\) and Euler zero. The K3 factors converge to the flat orbifold metric away from the sixteen exceptional curves by [Tosatti, §5, printed page 770](https://ems.press/content/serial-article-files/31676#page=16). Their curvature energy stays positive by the K3 Chern number. Hence all normalized curvature mass concentrates on those curves times \(E\). This product is not a strict CY threefold and its concentration divisors are Chern-null; it does not satisfy the residual hypotheses.

The unconditional gain is scalar spatial control just below the Dirichlet-energy endpoint and a positive weak logarithmic candidate. To reach selection, a further argument must control the Hessian or matrix spatial derivatives, identify a holomorphic subbundle, or turn concentration into a Chern-null divisor or another rational selector. None of those conclusions is established here.
