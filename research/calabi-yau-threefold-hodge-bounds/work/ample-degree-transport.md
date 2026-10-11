# Ample degree transport

Research date: 2026-10-12. This note studies the polarization in the original toric boundary-curve blowup class at a degree-two component. It gives an unconditional sign-sensitive charge inequality, records the exact scalar transport at an elementary-transform interface, and constructs actual projective interfaces where the logarithmic charge stays fixed while their polarized surface degrees grow without bound.

The last construction shows that neither the degree of the triple-boundary candidate nor the area of the double surface can be bounded using only the charges of its two adjacent components. It does not supply a closed semistable degeneration. The global completion problem remains essential.

The component geometry and Chern-cycle inputs are established in [degree-two-centre-normal.md](degree-two-centre-normal.md) and [toric-curve-charge.md](toric-curve-charge.md). The projective interface used below is constructed in [elementary-transform-interface.md](elementary-transform-interface.md). The degree identities and the fixed-charge consequence are deductions here.

## Endpoint degree

Let \(V\to\overline V\) be a degree-two component in the original class. Each centre \(\Gamma\simeq\mathbb P^1\) meets exactly the two bad endpoint divisors, once each, and is contained in a different toric boundary divisor, its host. In the notation of the centre-normal calculation,

\[
N_{\Gamma/\overline V}=\mathcal O\oplus\mathcal O(-k),
\qquad
v_++v_-=k v_D.
\tag{1}
\]

Use the convention that \(\mathbb P_{\mathrm{lines}}\) parametrizes one-dimensional subspaces. The exceptional divisor, its host section, and its charge section are

\[
\begin{aligned}
E_\Gamma&=\mathbb P_{\mathrm{lines}}
  (\mathcal O\oplus\mathcal O(-k)),\\
G_\Gamma&=\mathbb P_{\mathrm{lines}}(\mathcal O),\\
\Sigma_\Gamma&=\mathbb P_{\mathrm{lines}}(\mathcal O(-k)).
\end{aligned}
\tag{2}
\]

The last curve is the effective logarithmic \(c_2\) contribution. Write \(f_\Gamma\) for a fibre of \(E_\Gamma\to\Gamma\). Each of the two endpoint surfaces intersects \(E_\Gamma\) in one such fibre: these are exactly the exceptional curves of its induced point blowup.

Let \(H\) be an integral ample divisor on \(V\). Then the two endpoint exceptional curves have the same positive integer degree

\[
\boxed{
\varepsilon_\Gamma=H\cdot f_\Gamma.
}
\tag{3}
\]

This equality uses linear equivalence of fibres inside the exceptional ruled surface. It requires no global ruling of either \(V\) or its toric predecessor, no identification between its two endpoint surfaces, and no matching of the exceptional systems across another component.

## Sign-sensitive charge

The two sections in (2) are disjoint and have self-intersections

\[
G_\Gamma^2=-k,
\qquad
\Sigma_\Gamma^2=k.
\]

Consequently

\[
\Sigma_\Gamma=G_\Gamma+k f_\Gamma
\quad\text{in }\operatorname{Pic}(E_\Gamma).
\tag{4}
\]

For example, the coefficient of \(G_\Gamma\) is one because both classes have fibre intersection one; intersecting their difference with \(G_\Gamma\) then gives the coefficient \(k\) of the fibre. Put

\[
d_\Gamma=H\cdot\Sigma_\Gamma,
\qquad
t_\Gamma=H\cdot G_\Gamma.
\]

Both are positive integers, and (4) gives the exact identity

\[
\boxed{
d_\Gamma=t_\Gamma+k\varepsilon_\Gamma.
}
\tag{5}
\]

Suppose the component has \(N\) centres and logarithmic charge

\[
q=c_2(T_V(-\log B))\cdot H
  =\sum_\Gamma d_\Gamma.
\]

For a centre with \(k>0\), equation (5) gives \(k\varepsilon_\Gamma\le d_\Gamma-1\). Every other centre still has \(d_\Gamma\ge1\). Therefore

\[
\boxed{
\sum_{\Gamma:\,k_\Gamma>0}
k_\Gamma\varepsilon_\Gamma\le q-N.
}
\tag{6}
\]

In particular, the saturated case \(q=N\) permits no positive \(k_\Gamma\). If every centre has \(k_\Gamma>0\), (6) bounds the sum of all endpoint exceptional degrees by \(q-N\).

There is no analogous bound for nonpositive \(k\) from the exceptional surface alone. When \(k=0\), the two section degrees coincide and (5) does not involve \(\varepsilon\). When \(k=-a<0\), the charge section is the negative section of \(\mathbb F_a\). On that surface the divisor

\[
D_\varepsilon
=\varepsilon\Sigma+(a\varepsilon+1)f
\]

has degrees

\[
D_\varepsilon\cdot\Sigma=1,
\quad D_\varepsilon\cdot f=\varepsilon,
\quad D_\varepsilon\cdot G=1+a\varepsilon,
\]

and is ample for every positive integer \(\varepsilon\). The next section realizes the \(k=0\) phenomenon with very ample divisors on actual original-class components and their projective gluing, so the lack of a bound is not only a numerical possibility on an isolated ruled surface.

## Fixed-charge interface

Fix \(n\ge1\) and the surface and line bundles from [elementary-transform-interface.md](elementary-transform-interface.md):

\[
\begin{aligned}
S&=\operatorname{Bl}_{p_1,\ldots,p_n}
  (\mathbb P^1\times\mathbb P^1),\\
N_L&=-s-f,\\
N_R&=-s-f+\sum_iE_i,\\
N_L+N_R&=K_S=-C.
\end{aligned}
\tag{7}
\]

The points lie on one toric section and on distinct ruling fibres. The two toric point blowdowns have exceptional systems

\[
E_i^L=E_i,
\qquad E_i^R=F_i=f-E_i.
\]

With the quotient convention for projective bundles, the actual threefold components are

\[
p_\alpha:V_\alpha
=\mathbb P_S(\mathcal O\oplus N_\alpha)
\longrightarrow S,
\qquad \alpha=L,R.
\tag{8}
\]

They are obtained from smooth projective toric threefolds by the allowed disjoint boundary-curve blowups. Their selected quotient-\(N_\alpha\) sections are glued to form \(X=V_L\cup_SV_R\). The equality in (7) is the logarithmic interface normal equation.

Choose any fixed integral ample divisor \(H_0\) on \(S\). For sufficiently large integers \(m\), set

\[
A_{\alpha,m}
=\mathcal O_{V_\alpha}(1)
 \otimes p_\alpha^*\mathcal O_S(mH_0-N_\alpha).
\tag{9}
\]

The restrictions to the selected sections agree:

\[
A_{L,m}|_S=A_{R,m}|_S=\mathcal O_S(mH_0).
\tag{10}
\]

For a direct projective realization, use

\[
q_W:W=
\mathbb P_S(\mathcal O\oplus N_L^{-1}\oplus N_R^{-1})
\longrightarrow S.
\]

As in the interface construction, the two coordinate projective-line subbundles form \(X\subset W\). The line bundle

\[
A_{W,m}=\mathcal O_W(1)\otimes q_W^*\mathcal O_S(mH_0)
\tag{11}
\]

restricts to (9). For \(m\) sufficiently large, all three line bundles

\[
\mathcal O_S(mH_0),\qquad
\mathcal O_S(mH_0-N_L),\qquad
\mathcal O_S(mH_0-N_R)
\]

are very ample. The tautological line bundle of their direct sum is then very ample: the combined evaluation maps separate base points and their tangent vectors, while the independent summands embed each projective fibre. Hence (11), its restriction to the actual SNC union \(X\), and both bundles in (9) are very ample.

Every centre here has \(k=0\). The exceptional divisor associated with the \(i\)-th centre on side \(\alpha\) is

\[
p_\alpha^{-1}(E_i^\alpha)
\simeq E_i^\alpha\times\mathbb P^1,
\]

since \(N_\alpha\cdot E_i^\alpha=0\) and \(E_i^\alpha\simeq\mathbb P^1\). Its blowdown to the original centre projects onto the second factor. The charge section \(\Sigma_i^\alpha\) of that blowdown ruling is therefore a projective-line fibre of \(p_\alpha\), over a point of \(E_i^\alpha\). This also follows from the constant-direction normal splitting of the fibre centre in the original projective bundle.

The tautological bundle has degree one on that fibre and all pulled-back base bundles have degree zero. It follows that

\[
\boxed{
A_{\alpha,m}\cdot\Sigma_i^\alpha=1,
\qquad
q_\alpha(m)
=c_2(T_{V_\alpha}(-\log B_\alpha))\cdot A_{\alpha,m}
=n.
}
\tag{12}
\]

These charges are independent of \(m\). In contrast, (10) gives

\[
\begin{aligned}
\varepsilon_i^\alpha(m)
&=m(H_0\cdot E_i^\alpha)\longrightarrow\infty,\\
(A_{\alpha,m}|_S)\cdot C
&=m(H_0\cdot C)\longrightarrow\infty,\\
(A_{\alpha,m}|_S)^2
&=m^2H_0^2\longrightarrow\infty.
\end{aligned}
\tag{13}
\]

Thus fixed logarithmic charge, distinct toric blowdown systems, the full logarithmic normal equation, and a common actual very ample polarization do not bound any of the three quantities in (13) at a single interface. The example even has the minimum possible charge \(q_\alpha=n\) on each component.

The union still has remaining logarithmic boundary, including both unglued opposite sections. Its unadorned deformation sheaf is \(\mathcal T_X^1|_S=\mathcal O_S(-C)\); the boundary \(C\) has not been supplied by additional components. Therefore (12) is a sum of component logarithmic charges, not a claimed Chern number of a smooth Calabi–Yau fibre.

## Elementary-transform transport

There is an extra scalar constraint when the two exceptional systems at an interface are complementary fibres. State this as an explicit geometric hypothesis: on the common double surface \(S_j\), suppose the point blowdown systems are paired so that

\[
e_{j,a}^{+}+e_{j+1,\sigma_j(a)}^{-}=f_j
\quad\text{in }\operatorname{NS}(S_j),
\tag{14}
\]

where \(f_j\) is the common ruling-fibre class and \(\sigma_j\) is a bijection of the centres. The elementary-transform interface above satisfies this hypothesis. Equation (14) is not assumed for arbitrary distinct toric blowdowns.

Let a finite cycle of components carry a common integral ample line bundle. For the \(a\)-th centre of component \(V_j\), equation (3) identifies its degrees on the preceding and following endpoint surfaces; denote the common value by \(\varepsilon_{j,a}\). Intersecting (14) with the common polarization gives

\[
\boxed{
\varepsilon_{j,a}
+\varepsilon_{j+1,\sigma_j(a)}
=a_j,
\qquad a_j=H|_{S_j}\cdot f_j.
}
\tag{15}
\]

In particular \(a_j\ge2\). Following a centre through the bijections yields disjoint finite lifted cycles. On one such cycle, write (15) as

\[
\varepsilon_\ell+\varepsilon_{\ell+1}=a_\ell,
\qquad \ell\in\mathbb Z/r\mathbb Z.
\tag{16}
\]

If \(r\) is even, a necessary condition is

\[
a_1-a_2+\cdots-a_r=0.
\tag{17}
\]

Once (17) holds, all solutions are determined by one integer \(\varepsilon_1\), and positivity imposes the explicit inequalities obtained from the recursion \(\varepsilon_{\ell+1}=a_\ell-\varepsilon_\ell\). These inequalities must admit an integer solution.

If \(r\) is odd, there is a unique possible solution over \(\mathbb Q\), with

\[
2\varepsilon_1=a_1-a_2+\cdots+a_r.
\tag{18}
\]

The cyclic rotations of (18) must all be positive even integers. These are necessary polarization constraints. They are not sufficient for a global ample line bundle, compatible normal gluing, or smoothing.

For more general interfaces the cross-intersection matrix replaces (14). If \(\pi_L:S\to T_L\) has exceptional system \(E_i\), write

\[
H=\pi_L^*\overline H-\sum_i\varepsilon_iE_i.
\]

For an exceptional curve \(F_b\) of the other model, which is not also an \(E_i\), put \(M_{ib}=E_i\cdot F_b\). Then

\[
\boxed{
H\cdot F_b+\sum_i M_{ib}\varepsilon_i
=\overline H\cdot\pi_{L*}F_b.
}
\tag{19}
\]

Here \(M_{ib}\ge0\), but the right side need not be a single common fibre degree. Replacing (19) by (15) without establishing complementary-fibre geometry would discard precisely the more general blowdown systems left open by the degree-two analysis.

## Scope

The unconditional information is endpoint equality (3), the signed charge identity (5), and the positive-coefficient bound (6). Formula (15) adds a cycle constraint only under the displayed complementary-fibre hypothesis. The fixed-charge projective interface proves that arbitrary ample surface degrees cannot be converted into charge bounds locally, even within the original class and even with very ample divisors.

A global argument must therefore use additional compatibility among the remaining boundary surfaces, the whole cycle, or the smoothing. Neither this note nor the feasible interface identifies every degree-two component with a global scroll.
