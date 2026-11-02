# Fixed-domain iteration and the local correction gap

Date: 2026-11-01. Status: an exact energy-space iteration, an interior gain for harmonic data, and explicit limits of the resulting estimates. New deductions await independent review. No uniform holomorphic-coordinate construction is claimed.

## Result

The mixed correction in [radial local coercivity](metric-radial-local-coercivity.md) can be iterated on one fixed domain for exact data. The scalar corrections converge to the original function minus its weighted Bergman projection. Thus loss of radius is not an existential obstruction to this iteration.

Its quantitative limitation remains: the available estimate sums the squares of the correction norms, whereas a small total correction requires more. A flat Hartogs example below shows that the canonical correction can be large even on a fixed inner ball while the input error remains bounded. This example does not have the bounded harmonic input supplied by the intended geometric construction.

For that harmonic input there is a useful gain: its \(\bar\partial\)-error is an unweighted harmonic one-form, so Ricci-flat Bochner estimates improve small \(L^2\) error to small \(L^\infty\) error on an inner ball. This does not, by itself, bound the localized spectral inverse.

## The energy-space iteration

Let \(D\) be a smooth complex domain with weight \(\psi\), and assume the compact-test estimate

\[
\ell(v,v):=\|\delta_\psi v\|_2^2+\|\bar\partial v\|_2^2
\ge\lambda\|v\|_2^2,
\qquad v\in C_c^\infty(D,\Lambda^{0,1}),
\tag{1}
\]

where all norms and pairings use \(e^{-\psi}dV\). In the radial application, \(\lambda\ge ca\) provided \(a\|e\|_3\) is sufficiently small.

Let \(V\) be the completion of these tests in the energy inner product \(\ell\). The inequality embeds \(V\) continuously in \(L^2_{0,1}\). Define bounded operators

\[
C:V\longrightarrow L^2_{0,0},\quad Cv=\delta_\psi v,
\qquad
B:V\longrightarrow L^2_{0,2},\quad Bv=\bar\partial v.
\tag{2}
\]

Their adjoints in this section use the \(V\) inner product on the source. Therefore

\[
C^*C+B^*B=I_V,
\qquad K:=B^*B=I_V-C^*C,
\qquad 0\le K\le I_V.
\tag{3}
\]

Let \(G:L^2_{0,1}\to V\) be the Riesz operator characterized by

\[
\ell(G\alpha,v)=\langle\alpha,v\rangle,
\qquad
\|G\alpha\|_V\le\lambda^{-1/2}\|\alpha\|_2.
\tag{4}
\]

This construction uses the compact-test closure. It does not change that closure into a Neumann graph domain.

**Proposition 1.** Suppose \(f\in\operatorname{Dom}\bar\partial_{\max}\subset L^2(D)\) and \(\alpha=\bar\partial f\in L^2\). Put

\[
v_0=G\alpha=C^*f,
\qquad
v_k=K^kv_0,
\qquad
U_N=\sum_{k=0}^N Cv_k.
\tag{5}
\]

Then, writing \(P_\psi\) for the weighted Bergman projection on \(D\),

\[
U_N=\bigl[I-(I-CC^*)^{N+1}\bigr]f
\longrightarrow f-P_\psi f
\quad\text{strongly in }L^2(D).
\tag{6}
\]

The residual converges to zero in \(V^*\), and

\[
\|U_N\|_2\le\|f\|_2,
\qquad
\sum_{k=0}^\infty\|Cv_k\|_2^2
\le\|G\alpha\|_V^2
\le\lambda^{-1}\|\alpha\|_2^2.
\tag{7}
\]

**Proof.** Distributional adjointness against the defining compact tests gives \(G\alpha=C^*f\). The identity

\[
CK=(I-CC^*)C
\]

and the geometric-series identity give the equality in (6). The operator \(CC^*\) is a positive contraction on scalar \(L^2\). Its kernel is \(\ker C^*\), which consists precisely of distributionally holomorphic \(L^2\) functions: testing \(C^*f=0\) against compact degree-one forms says \(\bar\partial f=0\). The spectral theorem proves strong convergence and the first estimate in (7).

Let \(L:V\to V^*\) denote the Riesz isometry. In \(V^*\),

\[
\bar\partial Cv=L(I-K)v,
\qquad
\alpha-\bar\partial U_N=LK^{N+1}v_0.
\tag{8}
\]

Since \(v_0=C^*f\) is perpendicular to \(\ker C=\ker(I-K)\), the last expression tends to zero in \(V^*\).

Finally let \(\mu\) be the spectral measure of \(K\) associated with \(v_0\). Then

\[
\sum_{k=0}^\infty\|CK^kv_0\|_2^2
=\int_{[0,1)}\frac{1-t}{1-t^2}\,d\mu(t)
\le\|v_0\|_V^2,
\tag{9}
\]

which proves the remaining estimate. ∎

The square-sum bound in (7) is not an \(\ell^1\) bound for the corrections. In particular it does not prove

\[
\|f-P_\psi f\|_{L^2(D_0)}
\le C\|\bar\partial f\|_{L^2(D)}
\qquad(D_0\Subset D).
\tag{10}
\]

The construction only requires the subsequent residuals to lie in \(V^*\); it does not assume that a residual operator is bounded on all of \(L^2(D)\).

The iteration converges to a pre-existing canonical primitive, since exactness was assumed. Its usefulness for a small-error coordinate construction depends on a quantitative estimate such as (10), or on a different normalization adapted to the inner domain. For nonexact closed data, \(G\alpha\) may have a component in \(\ker C\), and even the residual conclusion in Proposition 1 does not follow.

## Agmon decay and finite available width

Suppose the radial estimate has \(\lambda\ge ca\), and let \(h\) satisfy

\[
\bar\partial h=0,
\qquad\delta_\psi h=0
\tag{11}
\]

on a ball. Applying compact coercivity to \(\chi h\) gives

\[
a\|\chi h\|_2^2
\le C\int|d\chi|^2|h|^2e^{-\psi}dV.
\tag{12}
\]

For concentric \(B_r\Subset B_R\), use collars of width \(L/\sqrt a\), with \(L\) fixed sufficiently large. Each such collar reduces the interior norm by a fixed factor. Consequently

\[
\|h\|_{L^2_\psi(B_r)}
\le C\exp\!\bigl(-c\sqrt a(R-r)\bigr)
\|h\|_{L^2_\psi(B_R)}.
\tag{13}
\]

This strengthens a single interior reduction. It does not give infinitely many fixed-factor reductions in finite total width at fixed \(a\). With summable radius losses \(\delta_k\), eventually \(\sqrt a\,\delta_k\) is too small to guarantee contraction. Maintaining a fixed factor would require \(a_k\gtrsim\delta_k^{-2}\to\infty\), incompatible with the established condition \(a_k\|e\|_3\le\varepsilon_0\) on a fixed approximant with nonzero error.

The residual's boundary loss is also visible with an exactly positive weight. Use Euclidean conventions in which \(d\bar z_j\) is orthonormal and \(\delta_\psi=-\sum_j(\partial_{z_j}-\psi_{z_j})\,\iota_j\). On a bounded half-cylinder \(-1<x_1<0\) in \(\mathbf C^3\), with \(\psi=a|z|^2\), set

\[
h_\kappa=e^{\kappa z_1+a|z_2|^2}d\bar z_2,
\qquad
\eta_\kappa=
-\frac{e^{\kappa z_1+a|z_2|^2}}{\kappa-a\bar z_1}
d\bar z_1\wedge d\bar z_2.
\tag{14}
\]

Direct differentiation gives \(\bar\partial h_\kappa=\delta_\psi h_\kappa=0\) and \(\delta_\psi\eta_\kappa=h_\kappa\). The denominator never vanishes there. Writing \(\tau=-x_1\), integration of \(e^{-2\kappa\tau}\tau^{2s}\) gives, for fixed \(a\) and \(0\le s<1\),

\[
\frac{\|\tau^s h_\kappa\|_\psi}{\|\eta_\kappa\|_\psi}
\asymp\kappa^{1-s}.
\tag{15}
\]

Thus no improvement below one boundary-distance power follows just from \(h=\delta_\psi\eta\) and (11). These forms have no Neumann boundary condition; the example concerns the interior residual estimate, not failure of every local solver.

## A fixed-inner obstruction for the canonical iteration

There is an explicit obstruction to (10) on an arbitrary domain, even with an exactly positive Gaussian Levi form. Put

\[
D=\left(
\{|z|<1,\tfrac14<|w|<1\}
\cup\{|z|<\tfrac14,|w|<1\}
\right)\times\Delta_\zeta\subset\mathbf C^3.
\tag{16}
\]

Equip it with the flat metric and any fixed weight \(\psi=a(|z|^2+|w|^2+|\zeta|^2)\), \(a\ge1\). Choose radial smooth cutoffs \(\chi_z,\chi_w\), both equal to one for modulus at most \(1/3\), supported respectively in modulus \(<5/12\) and \(<1/2\). Define

\[
p_N(z)=-2\sum_{k=0}^N(2z)^k,
\qquad
f_N=\frac{(\chi_z\chi_w-1)p_N(z)}w.
\tag{17}
\]

At points of \(D\) with \(w=0\), one has \(|z|<1/4\), and the numerator vanishes on a neighborhood. Thus \(f_N\) is smooth and \(L^2\). Every derivative of the cutoffs sees \(|z|\le5/12\), where \(p_N\) is uniformly bounded; its support also has \(|w|\ge1/4\). Hence

\[
\sup_N\|\bar\partial f_N\|_{L^2_\psi(D)}<\infty.
\tag{18}
\]

Every holomorphic function on \(D\) has zero negative \(w\)-Laurent coefficients. Indeed, on the annular part those coefficients are holomorphic in \((z,\zeta)\); they vanish for \(|z|<1/4\), where the function extends across \(w=0\), and therefore vanish identically. But \(f_N\) has only angular mode \(-1\) in \(w\). The fibers, cutoffs, and weight are rotation invariant in \(w\), so angular integration proves

\[
P_\psi f_N=0.
\tag{19}
\]

Take the fixed Euclidean ball \(D_0\) centered at \((2/3,2/3,0)\) with radius \(1/24\). Its closure lies in \(D\). On it \(\chi_w=0\) and \(|z|>5/8\). The geometric-series formula for \(p_N\) gives

\[
\|f_N-P_\psi f_N\|_{L^2_\psi(D_0)}
=\|f_N\|_{L^2_\psi(D_0)}
\ge c_a(5/4)^N.
\tag{20}
\]

Equations (18)–(20) disprove (10) under compact coercivity alone. This is a nonpseudoconvex Hartogs domain, not a GH-conical metric ball. Moreover \(f_N\) is not uniformly bounded on the larger domain, and its error is neither Hodge harmonic nor supported compactly inside \(D\). In fact the error vanishes on \(D_0\), where the zero function is another local primitive. The example specifically obstructs the canonical normalization supplied by the fixed-domain series; it does not obstruct local solvability or the bounded harmonic-lift route.

The same canonical obstruction survives harmonicization. Using unweighted pairings, solve \(v_N\in H_0^1(D)\) by \(\langle\bar\partial v_N,\bar\partial w\rangle=\langle\bar\partial f_N,\bar\partial w\rangle\) for every \(w\in H_0^1(D)\). Dirichlet Poincaré and the scalar Kähler identity give \(\|v_N\|_2\le C\|\bar\partial f_N\|_2\le C\). Then \(h_N=f_N-v_N\) is scalar harmonic and \(\|\bar\partial h_N\|_2\le\|\bar\partial f_N\|_2\), so its error is Hodge harmonic. Since \(P_\psi f_N=0\), one has \(h_N-P_\psi h_N=f_N-(I-P_\psi)v_N\). Bounded comparison with the fixed Gaussian weight and contractivity of \(I-P_\psi\) show that its norm on \(D_0\) is at least \(c_a(5/4)^N-C_a\). Thus harmonic data alone do not imply the localized canonical estimate on arbitrary domains. The \(h_N\) are still not uniformly bounded on the larger \(D\), which is not a GH metric ball; the example does not rule out a different holomorphic approximation chosen only on a smaller domain.

## Harmonic input has a stronger interior error estimate

**Proposition 2.** Let \(f\) be a complex harmonic function on \(B(p,2r)\) in a smooth Ricci-flat Kähler threefold, and put \(\alpha=\bar\partial f\). Then \(\alpha\) is an unweighted Hodge-harmonic one-form. Under noncollapse at scale \(r\),

\[
\sup_{B(p,r)}|\alpha|
\le C\left(\fint_{B(p,2r)}|\alpha|^2\,dV\right)^{1/2}
\le C' r^{-3}\|\alpha\|_{L^2(B(p,2r))}.
\tag{21}
\]

**Proof.** Kähler identities give

\[
\bar\partial\alpha=0,
\bar\partial^*\alpha=\Box_{\bar\partial}f=0,
\Delta_d\alpha=2\Box_{\bar\partial}\alpha=0.
\tag{22}
\]

The one-form Weitzenböck formula and Ricci-flatness give \(\nabla^*\nabla\alpha=0\), hence

\[
\Delta|\alpha|^2=2|\nabla\alpha|^2\ge0.
\tag{23}
\]

The scalar mean-value estimate on a noncollapsed Ricci-flat ball proves (21). No bound for the full Riemann curvature tensor is needed. ∎

Thus an \(L^2\)-small Cauchy–Riemann defect of a harmonic lift is uniformly small on a smaller ball, including regions with small curvature scale. This is stronger data control than that used in the compact-test estimate. It also supplies all finite \(L^p\) bounds there. The statement is unweighted; it does not identify the later weighted residual with the original harmonic datum.

The next issue is to connect these bounded harmonic data to uniform control of the near-unit spectrum of \(K\) after interior restriction. The iteration identities, the square-sum estimate, and Agmon decay do not establish that connection. A frequency-dependent interior estimate, an appropriate local normalization, or a controlled closed extension could supply it. None has been proved here, so neither a full local \(\bar\partial\) solver nor actual singular-link holomorphic coordinates follow.
