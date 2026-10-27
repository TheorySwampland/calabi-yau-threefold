# Global cofactor concentration

Date: 2026-10-27. Status: an unconditional logarithmic cutoff estimate and a positive closed decomposition of every cofactor limit. The ordinary finite part is identified exactly with the cofactor moment of the metric Young measure and has rank at most one. The actual Chern-null curvature estimate places every curvature-escape component inside the cofactor concentration defect. Curvature compactness also makes bounded curvature weights of the finite part closed. Neither vanishing of the concentration defect nor the requested cofactor \(L^{2+\epsilon}\) estimate is proved. Independent mathematical review remains pending.

The [energy estimate](general-cofactor-energy-defect.md) assumes direct cofactor \(L^r\) control with \(r>2\). The result below precedes that hypothesis: cofactor mass that escapes every finite coefficient level forms a positive closed current in the limit. The construction uses the global logarithmic Chern–Lu inequality, not an assumed bound for a derivative of the limiting direction.

## Result

Let \(X\) be a compact Calabi–Yau threefold, let \(H\) be a Kähler class, and let \(\alpha\ne0\) be nef with numerical dimension two. Choose a Ricci-flat reference metric \(\omega_0\in H\), and let \(\omega_t\in\alpha+tH\) be the Ricci-flat metrics. Set

\[
\mu=\frac{\omega_0^3}{3!},\qquad
h_t=g_0^{-1}g_t,\qquad
d_t=\det h_t\asymp t,
\qquad S_t=\operatorname{adj}h_t,
\qquad \rho_t=\operatorname{tr}S_t,
\qquad T_t=\frac{\omega_t^2}{2}.
\tag{GI1}
\]

The determinant is constant on \(X\). Via the fixed volume form, the positive \((2,2)\)-form \(T_t\) is represented by the cofactor tensor \(S_t\), with fixed normalization factors understood. Cohomology gives

\[
\sup_t\int_X\operatorname{tr}h_t\,d\mu<\infty,
\qquad
\sup_t\int_X\rho_t\,d\mu<\infty.
\tag{GI2}
\]

Choose a smooth nonincreasing function \(\theta:\mathbb R\to[0,1]\) equal to one on \(( -\infty,1]\) and zero on \([2,\infty)\). For \(R\ge1\), define

\[
\theta_R(s)=\theta(s/R),
\qquad
T_{t,R}=\theta_R(\log\rho_t)T_t,
\qquad
m_t(R)=\int_{\{\rho_t>e^R\}}\rho_t\,d\mu.
\tag{GI3}
\]

Then

\[
\boxed{
\left\|dT_{t,R}\right\|_{L^1(g_0)}
\le\frac{C}{\sqrt R}\,m_t(R)
\le\frac{C}{\sqrt R}.
}
\tag{GI4}
\]

Here \(dT_{t,R}\) is the exterior derivative, whereas \(d_t\) in (GI1) is the determinant. The constant is independent of \(t\) and \(R\).

After a subsequence, let \(T=\lim T_t\) as currents. There are positive closed \((2,2)\)-currents \(F\) and \(D\) such that

\[
\boxed{
T=F+D,\qquad
F\in L^1(\mu),\qquad
\operatorname{rank}F\le1\text{ almost everywhere},
\qquad
\alpha\cdot[F]=\alpha\cdot[D]=0.
}
\tag{GI5}
\]

The current \(F\) is the ordinary finite part: in fixed unitary frames, if \(\nu_x\) is the ordinary Young measure of \(h_t\), its coefficient tensor is exactly

\[
\boxed{
S_F(x)=\int\operatorname{adj}A\,d\nu_x(A).
}
\tag{GI6}
\]

It may be zero. The positive closed current \(D\) records concentration missed by this ordinary moment. It need not be singular with respect to \(\mu\); thus (GI5) is not asserted to be the Lebesgue decomposition of \(T\).

If also \(c_2(X)\cdot\alpha=0\), the actual normalized curvature estimate gives a further positive closed decomposition

\[
\boxed{
T=F+(W-F)+(T-W),
\qquad 0\le F\le W\le T.
}
\tag{GI7}
\]

The current \(W\) is obtained by taking limits at finite curvature levels and then increasing the curvature level. Thus \(T-W\), the curvature-escape current, satisfies

\[
0\le T-W\le D.
\tag{GI8}
\]

Every summand in (GI7) has zero pairing with \(\alpha\). The middle summand allows cofactor concentration that is already present at finite curvature levels; no argument here eliminates it.

## Logarithmic energy

Define

\[
L_t=d_t\Delta_{g_t},
\qquad
\Gamma_t(u)=S_t(\partial u,\overline\partial u).
\tag{GI9}
\]

Kähler closedness makes \(L_t\) symmetric for the fixed measure \(\mu\); in particular \(\int_X L_tu\,d\mu=0\). Harmless normalization factors for the real gradient can be absorbed into constants.

For the holomorphic identity map \((X,g_t)\to(X,g_0)\), its energy density is

\[
u_t=\operatorname{tr}_{g_t}g_0=\rho_t/d_t.
\]

The domain is Ricci-flat and the target has a fixed upper bound for holomorphic bisectional curvature. The Chern–Lu formula, together with the Cauchy–Schwarz bound for the derivative of the energy density, gives

\[
\Delta_{g_t}\log u_t\ge-Cu_t.
\]

Equivalently,

\[
\boxed{L_t\log\rho_t\ge-C\rho_t.}
\tag{GI10}
\]

This is the logarithmic version of the identity used in [the connection estimate](general-cofactor-connection-estimate.md#a-connection-energy-that-survives). In particular, its right-hand side requires only the cohomological first cofactor moment.

Let \(s_t=\log\rho_t\), and choose the smooth convex primitive \(G_R\) with

\[
G_R''=|\theta_R'|^2,
\qquad
G_R'(s)=\int_{-\infty}^s|\theta_R'(a)|^2\,da.
\]

Then \(G_R'\ge0\), it vanishes on \(( -\infty,R]\), and

\[
0\le G_R'\le C/R.
\]

Apply (GI10) and the chain rule, then integrate on \(X\):

\[
\begin{aligned}
0=\int_XL_tG_R(s_t)\,d\mu
&\ge\int_X\Gamma_t(\theta_R(s_t))\,d\mu
-C\int_XG_R'(s_t)\rho_t\,d\mu.
\end{aligned}
\]

Consequently

\[
\boxed{
\int_X\Gamma_t(\theta_R(\log\rho_t))\,d\mu
\le\frac{C}{R}\,m_t(R).
}
\tag{GI11}
\]

Although \(G_R\) is not bounded on the whole real line, its use is legitimate for every \(t>0\): \(\rho_t\) is smooth and strictly positive on the compact manifold. Only its derivative bound enters the uniform estimate.

At a point diagonalize \(S_t\) in a \(g_0\)-unitary frame, with eigenvalues \(s_1,s_2,s_3\). For a real function \(a\), wedging \(da\) with \(T_t\) gives coefficients proportional to \(s_i\partial_i a\). Hence

\[
|da\wedge T_t|_{g_0}^2
\le C\sum_i s_i^2|\partial_i a|^2
\le C\rho_t\Gamma_t(a).
\tag{GI12}
\]

The derivative of \(\theta_R(\log\rho_t)\) is supported where \(\rho_t>e^R\). Since \(dT_t=0\), Cauchy–Schwarz and (GI11) give

\[
\begin{aligned}
\|dT_{t,R}\|_{L^1}
&\le C\left(\int_{\{\rho_t>e^R\}}\rho_t\,d\mu\right)^{1/2}
\left(\int_X\Gamma_t(\theta_R(\log\rho_t))\,d\mu\right)^{1/2}\\
&\le C R^{-1/2}m_t(R).
\end{aligned}
\]

This proves (GI4). The complementary form \((1-\theta_R(\log\rho_t))T_t\) has the opposite derivative and satisfies the same estimate.

## Closed finite part

Take \(R\) through the positive integers. For each fixed \(R\), the coefficients of \(T_{t,R}\) are bounded by \(Ce^{2R}\), so a common subsequence has weak-* \(L^\infty\) limits \(T_R\). The total cofactor mass also gives a positive closed current limit \(T\) of \(T_t\).

The choice of \(\theta\) ensures monotonicity. If \(s>0\), increasing \(R\) decreases \(s/R\), so \(\theta(s/R)\) increases. If \(s\le0\), every cutoff equals one. Thus

\[
0\le T_R\le T_{R+1}\le T.
\tag{GI13}
\]

Write \(F=\lim_{R\to\infty}T_R\). A monotone increasing sequence of absolutely continuous positive matrix measures with bounded total trace has an absolutely continuous limit: each \(\mu\)-null set has zero mass for every term and hence for the limit. Moreover, \(T_R\to F\) in coefficient \(L^1\), because the positive trace differences have masses tending to zero.

By (GI4), the distribution \(dT_R\) is a measure of total variation at most \(C/\sqrt R\). Passing to the limit gives

\[
dF=0.
\tag{GI14}
\]

Since \(F\le T\), the current \(D=T-F\) is positive and closed. This proves the closed decomposition without a prior uniform-integrability assumption.

## Identification of the ordinary moment

The trace bound in (GI2) gives an ordinary probability Young measure \(\nu_x\) for the positive Hermitian matrices \(h_t\), after a further subsequence. This is the same local Young-measure framework used in [the cofactor selection note](general-cofactor-holomorphic-selection.md#the-absolutely-continuous-kernel), based on [Ball's fundamental theorem](https://people.maths.ox.ac.uk/ball/Articles%20in%20Conference%20Proceedings%20and%20Books/Ball%20-%20Version%20of%20the%20Fundamental%20Theorem%20for%20Young%20Measures.pdf).

For fixed \(R\), define on the positive semidefinite cone

\[
\Phi_R(A)=
\theta_R(\log\operatorname{tr}\operatorname{adj}A)
\operatorname{adj}A,
\tag{GI15}
\]

with value zero when \(\operatorname{adj}A=0\). This is continuous, including at those zero-cofactor matrices, and \(|\Phi_R|\le Ce^{2R}\). To justify the ordinary Young-measure limit even when the root matrices are unbounded, first cut off at \(\operatorname{tr}A\le N\). On the complementary root tail,

\[
\int_{\{\operatorname{tr}h_t>N\}}|\Phi_R(h_t)|\,d\mu
\le Ce^{2R}\mu\{\operatorname{tr}h_t>N\}
\le\frac{Ce^{2R}}{N}.
\tag{GI16}
\]

For fixed \(R\), this tends to zero uniformly in \(t\) as \(N\to\infty\). Apply the Young-measure convergence to the bounded-root cutoff and then remove that cutoff. It follows that

\[
S_{T_R}(x)=\int\Phi_R(A)\,d\nu_x(A).
\tag{GI17}
\]

Finally increase \(R\). For each finite matrix \(A\), \(\Phi_R(A)\) increases in the positive semidefinite order to \(\operatorname{adj}A\). Monotone convergence proves (GI6), with a finite trace almost everywhere by the total mass bound.

The order of limits matters: (GI16) is used with \(R\) fixed. It does not assert a uniform estimate for untruncated cofactor mass on the root tail. Escaping root matrices with bounded cofactor cannot create an additional finite part, precisely because their probability tends to zero and the fixed cutoff is bounded.

For the rank assertion, also extract the positive current limit \(\beta=\lim\omega_t\in\alpha\), and write its absolutely continuous coefficient matrix as \(B(x)\). Positivity and truncation give

\[
\int A\,d\nu_x(A)\le B(x)
\quad\text{almost everywhere}.
\tag{GI18}
\]

Since \(\alpha\) is nef with \(\alpha^3=0\), [Boucksom's volume inequality, Lemma 4.4](https://arxiv.org/pdf/math/0201031#page=13), gives \(\det B=0\) almost everywhere. If \(v\in\ker B(x)\), (GI18) and positivity imply \(Av=0\) for \(\nu_x\)-almost every \(A\). Thus all finite root matrices share \(\ker B(x)\). If \(B\) has rank at most one, their cofactors vanish; if \(B\) has rank two, all their nonzero cofactors are directed by the same one-dimensional kernel. Equation (GI6) therefore proves \(\operatorname{rank}F\le1\).

No identity \(F=\beta^2/2\) is asserted. Continuous potentials and convergence of the relevant products have not been established under the unconditional hypotheses of this note.

## Curvature level

Now assume \(c_2(X)\cdot\alpha=0\), and put \(K_t=|\operatorname{Rm}(g_t)|_{g_t}\). The actual Chern–Weil identity gives

\[
\sup_t\int_XK_t^2\,d\mu<\infty.
\tag{GI19}
\]

Indeed, \(c_2(X)\cdot[\omega_t]=t\,c_2(X)\cdot H\) and \(\omega_t^3=d_t\omega_0^3\) with \(d_t\asymp t\); see [the normalized curvature calculation](general-ricci-flat-cofactor-rigidity.md#the-normalized-curvature-bound) and [Tosatti's Chern–Weil formula, page 762](https://ems.press/content/serial-article-files/31676?nt=1#page=8).

Let \(f_M(k)=\theta(k/M)\), with \(M\ge1\). The curvature Kato inequality \(\Delta_{g_t}K_t\ge-CK_t^2\), applied to a convex primitive with second derivative \(|f_M'|^2\), gives

\[
\int_X\Gamma_t(f_M(K_t))\,d\mu
\le\frac{Cd_t}{M}\int_XK_t^2\,d\mu
\le\frac{Cd_t}{M}.
\tag{GI20}
\]

Smooth regularization at the zero set of \(K_t\) justifies this calculation. As in [the curvature-cutoff proof](general-cofactor-connection-estimate.md#curvature-cutoff-with-vanishing-boundary), (GI12) and the cofactor mass bound then give

\[
\boxed{
\|d(f_M(K_t)T_t)\|_{L^1}
\le C\sqrt{d_t/M}.
}
\tag{GI21}
\]

This estimate itself does not use any cofactor \(L^r\) hypothesis. Such a hypothesis was needed in the earlier note to control all discarded cofactor mass.

For each fixed integer \(M\), take the positive current limit

\[
W_M=\lim_t f_M(K_t)T_t.
\tag{GI22}
\]

It is closed by (GI21). The same monotonicity choice as before gives \(W_M\le W_{M+1}\le T\), so \(W=\lim_{M\to\infty}W_M\) is positive and closed.

The joint cutoff has the uniform estimates

\[
\begin{aligned}
\|d(\theta_R(\log\rho_t)f_M(K_t)T_t)\|_{L^1}
&\le\frac{C}{\sqrt R}+C\sqrt{d_t/M},\\
\|\theta_R(\log\rho_t)(1-f_M(K_t))T_t\|_{L^1}
&\le Ce^{2R}\mu\{K_t>M\}
\le\frac{Ce^{2R}}{M^2}.
\end{aligned}
\tag{GI23}
\]

For the second line, the cofactor cutoff bounds the remaining coefficient by \(Ce^{2R}\), and (GI19) bounds the measure of the curvature tail. Thus the estimate controls curvature loss at every fixed finite cofactor level, even without control of the full cofactor tail.

Take common limits \(U_{R,M}\) of the joint cutoffs. They satisfy \(U_{R,M}\le W_M\), and (GI23) implies

\[
\|T_R-U_{R,M}\|_{L^1}\le Ce^{2R}/M^2.
\tag{GI24}
\]

For fixed \(R\), increasing \(M\) therefore recovers \(T_R\) and gives \(T_R\le W\). Increasing \(R\) proves \(F\le W\), hence (GI7)–(GI8). In particular, the curvature-escape defect cannot remove an additional part of the ordinary finite cofactor moment.

## Curvature weight of the finite part

The [curvature compactness note](general-cofactor-curvature-saturation.md) proves, without a cofactor moment assumption, that a further subsequence has

\[
K_t\longrightarrow K_\infty\text{ in measure and in }L^q(\mu)
\quad(1\le q<2),
\qquad K_\infty<\infty\text{ almost everywhere}.
\tag{GI24a}
\]

Its extra ingredient is fixed-background BV compactness: the curvature energy and the first metric-trace moment bound the \(L^1(g_0)\) derivative of \(K_t/(1+K_t)\). This permits an exact identification of the joint limit in (GI24). For fixed \(R,M\), \(f_M(K_t)\to f_M(K_\infty)\) strongly in every finite \(L^p\), while \(T_{t,R}\) is uniformly bounded in \(L^\infty\). Therefore

\[
U_{R,M}=f_M(K_\infty)T_R.
\]

Increase \(R\). The coefficient \(L^1\) convergence \(T_R\to F\) and the first line of (GI23) prove

\[
\boxed{
d\bigl(f_M(K_\infty)F\bigr)=0,
\qquad
0\le f_M(K_\infty)F\le W_M,
\qquad
W_M-f_M(K_\infty)F\text{ is positive and closed}.
}
\tag{GI24b}
\]

The same argument applies to every bounded smooth \(f\) with \(f'\in L^2([0,\infty))\), using the general curvature cutoff estimate. Bounded approximation on finite curvature intervals and dominated convergence with respect to the finite measure \(\operatorname{tr}F\,d\mu\) then give

\[
d\bigl(b(K_\infty)F\bigr)=0
\quad\text{for every bounded continuous }b:[0,\infty)\to\mathbb R.
\tag{GI24c}
\]

Thus the finite part retains actual scalar curvature weights as closed currents. This assertion still allows \(F=0\), and does not identify a curvature weight of the concentration defect by multiplication with \(K_\infty\).

## Global numerical consequence

Every positive closed \((2,2)\)-current \(Q\) has nonnegative pairing with the nef class \(\alpha\), by approximating \(\alpha\) with smooth Kähler representatives. But

\[
\alpha\cdot[T]=\frac12\alpha^3=0.
\tag{GI25}
\]

Applying this to the positive summands proves their asserted zero pairings. In the proportional-square residual,

\[
[F]+[W-F]+[T-W]
=\frac\kappa2c_2(X),
\qquad
\alpha\cdot[F]=\alpha\cdot[W-F]=\alpha\cdot[T-W]=0.
\tag{GI26}
\]

The strict holonomy, Euler-zero, and no-fully-null-prime assumptions are not used in the cutoff theorem. They remain available to constrain the positive closed concentration currents in (GI26).

The desired integrability estimate still requires quantitative control of the mass \(m_t(R)\). For example, for any \(r>1\), the elementary layer formula gives

\[
\int_{\{\rho_t>1\}}\rho_t^r\,d\mu
=\int_{\{\rho_t>1\}}\rho_t\,d\mu
+(r-1)\int_0^\infty e^{(r-1)R}m_t(R)\,dR.
\tag{GI27}
\]

Equation (GI4) controls the boundary of a tail in terms of its mass; it does not provide decay of that mass. A uniform \(L^r\) bound implies \(D=0\), while \(D=0\) alone only gives uniform integrability along the extracted subsequence, not a power moment. Thus excluding the concentration currents would be a substantive step, but the \(L^{2+\epsilon}\) target is stronger.

The resulting global target is concrete: control the positive closed tail components in (GI26), with enough quantitative decay to make (GI27) uniform for some \(r>2\). The current estimate does not yet do so.
