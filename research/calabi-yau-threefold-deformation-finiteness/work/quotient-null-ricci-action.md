# Positive Monge–Ampère action and logarithmic velocity decay

Date: 2026-10-14. Status: new estimates for the actual collapsing Ricci-flat family. The proof gives finite Dirichlet action over logarithmic parameter time, convergence of the logarithmic potential velocity in every finite ambient \(L^p\) norm, and uniform decay of its negative part. It does not control the acceleration's spatial Hessian or prove a splitting.

The positive mixed Monge–Ampère energy has a useful convexity defect: its second derivative is the positive Dirichlet energy of the parameter derivative, plus a uniformly bounded remainder. The energy itself vanishes to first order with the cohomological volume. Convexity at this finite endpoint makes the positive second derivative integrable. This supplies decay beyond the boundedness established in [the parameter note](quotient-null-ricci-parameter.md).

## Setting

Retain the family and normalization of [the Ricci energy note](quotient-null-ricci-energy.md):
\[
\omega_t=\theta_D+t\theta_H+dd^c\varphi_t>0,
\qquad \omega_t^3=Q(t)\mu,
\qquad \int_X\varphi_t\,d\mu=0,
\tag{1}
\]
where \(\mu\) is a fixed smooth probability measure, \(\theta_H>0\), and
\[
D^3=0,\qquad a=D^2H>0,\qquad b=DH^2,\qquad c=H^3,
\]
\[
Q(t)=3at+3bt^2+ct^3.
\tag{2}
\]
The established estimate is \(\|\varphi_t\|_\infty\le M\) for \(0<t\le t_0\). All parameter derivatives below are smooth for \(t>0\).

Fix a closed positive current
\[
P=\theta_D+dd^c\psi\ge0
\tag{3}
\]
with bounded potential \(\psi\). Such a current already exists in the residual setting. Alternatively, it follows directly by taking an \(L^1\) convergent subsequence of the uniformly bounded, uniformly quasi-plurisubharmonic potentials \(\varphi_t\): the limit remains bounded and satisfies (3).

Put
\[
\Omega_t=P+t\theta_H,\qquad
\chi_t=\varphi_t-\psi,\qquad
\omega_t=\Omega_t+dd^c\chi_t.
\tag{4}
\]
Both currents in (4) are positive and have bounded potentials; \(\|\chi_t\|_\infty\le M_1\). All their mixed products below are Bedford–Taylor products. Their masses are cohomological:
\[
\int_X\Omega_t^j\wedge\omega_t^{3-j}=Q(t),\qquad 0\le j\le3.
\tag{5}
\]

The bounded-potential integration by parts used here is [Boucksom–Eyssidieux–Guedj–Zeriahi, *Monge–Ampère equations in big cohomology classes*, Theorem 1.14, p.14](https://arxiv.org/pdf/0812.3674#page=14), with empty exceptional set. It applies to bounded differences of quasi-plurisubharmonic functions against each positive closed mixed current appearing below.

## The positive action

For an admissible bounded potential \(\chi\), define the unnormalized Monge–Ampère energy
\[
\mathcal E_t(\chi)
=\frac14\sum_{j=0}^3
\int_X\chi\,\Omega_t^j\wedge(\Omega_t+dd^c\chi)^{3-j}.
\tag{6}
\]
Along the solution, set
\[
F(t)=\mathcal E_t(\chi_t)-Q(t)\int_X\chi_t\,d\mu.
\tag{7}
\]
This expression is invariant under adding a spatial constant to \(\chi_t\). Equation (1), factorization of the cubic difference, and integration by parts give the exact positive formula
\[
\boxed{
F(t)=\frac14\int_Xd\chi_t\wedge d^c\chi_t\wedge
\bigl(\Omega_t^2+2\Omega_t\wedge\omega_t+3\omega_t^2\bigr)\ge0.
}
\tag{8}
\]
Indeed,
\[
\Omega_t^3+\Omega_t^2\omega_t+\Omega_t\omega_t^2-3\omega_t^3
=(\Omega_t-\omega_t)
(\Omega_t^2+2\Omega_t\omega_t+3\omega_t^2),
\]
and \(\Omega_t-\omega_t=-dd^c\chi_t\). Here juxtaposition of forms denotes wedge product.

The boundedness of \(\chi_t\) and the positive masses (5) also show
\[
\boxed{0\le F(t)\le2M_1Q(t)=O(t).}
\tag{9}
\]
Thus \(F\) extends continuously to \(F(0)=0\).

## The second derivative

For fixed \(\chi\), abbreviate \(\omega=\Omega_t+dd^c\chi\). Direct differentiation of (6), together with integration by parts, gives
\[
\begin{split}
D_\chi\mathcal E_t(\chi)[h]
&=\int_Xh\,\omega^3,\\
\partial_t\mathcal E_t(\chi)
&=\int_X\chi\,\theta_H\wedge
(\Omega_t^2+\Omega_t\wedge\omega+\omega^2),\\
\partial_t^2\mathcal E_t(\chi)
&=3\int_X\chi\,\theta_H^2\wedge(\Omega_t+\omega),\\
D_\chi\partial_t\mathcal E_t(\chi)[h]
&=3\int_Xh\,\theta_H\wedge\omega^2.
\end{split}
\tag{10}
\]
The parameter derivative \(h=\dot\chi_t=\dot\varphi_t\) is smooth. Consequently these identities require no differentiation of a singular potential: \(P\) is fixed, \(\partial_t\Omega_t=\theta_H\), and derivatives of \(\omega_t\) are smooth. Each differentiation reduces to a finite polynomial of mixed currents with bounded coefficients; integration by parts is justified by the preceding bounded-potential theorem. This also proves that \(F\) is twice continuously differentiable for \(t>0\).

The first identity in (10) and the volume equation cancel the terms containing \(\dot\chi_t\) in the first derivative of (7). Differentiating once more gives
\[
F''(t)=R(t)+
\int_X\dot\varphi_t\,
\bigl(3\theta_H\wedge\omega_t^2-Q'(t)\mu\bigr),
\tag{11}
\]
where
\[
R(t)=3\int_X\chi_t\,\theta_H^2\wedge(\Omega_t+\omega_t)
-Q''(t)\int_X\chi_t\,d\mu.
\tag{12}
\]
Differentiating (1) gives
\[
3\bigl(\theta_H+dd^c\dot\varphi_t\bigr)\wedge\omega_t^2
=Q'(t)\mu.
\]
Substitution into (11) and integration by parts prove
\[
\boxed{
F''(t)=3\mathcal A(t)+R(t),\qquad
\mathcal A(t)=\int_Xd\dot\varphi_t\wedge d^c\dot\varphi_t\wedge\omega_t^2\ge0.
}
\tag{13}
\]

The remainder is uniformly bounded. Indeed, positivity and cohomology give
\[
\int_X\theta_H^2\wedge(\Omega_t+\omega_t)=2(b+ct),
\qquad Q''(t)=6(b+ct).
\]
Therefore
\[
|R(t)|\le12M_1(b+ct)\le C_0.
\tag{14}
\]

## The endpoint and finite action

Let
\[
G(t)=F(t)+\frac{C_0}{2}t^2,\qquad G(0)=0.
\tag{15}
\]
Equations (13)–(14) make \(G\) convex, and (9) gives \(0\le G(t)\le Ct\) near zero. Hence its right endpoint derivative exists and is finite. More explicitly, the secant slopes \(G(t)/t\) are nondecreasing and bounded, while convexity bounds the interior derivatives between suitable secant slopes. Thus
\[
\ell:=\lim_{t\downarrow0}F'(t)
=\lim_{t\downarrow0}\frac{F(t)}t
\quad\text{exists and belongs to }[0,\infty).
\tag{16}
\]
Integrating (13) from \(\varepsilon\) to \(T\), then letting \(\varepsilon\downarrow0\), yields
\[
\boxed{
3\int_0^T\mathcal A(t)\,dt
=F'(T)-\ell-\int_0^TR(t)\,dt<\infty.
}
\tag{17}
\]
In particular, this nonnegative integral tends to zero as \(T\downarrow0\).

Use the Laplacian convention \(\Delta_t=\Lambda_tdd^c\) and define
\[
v_t=t\dot\varphi_t,\qquad
\mathcal D_t(v_t)=-\int_Xv_t\Delta_tv_t\,d\mu.
\]
Since \(\mu=\omega_t^3/Q(t)\),
\[
\mathcal D_t(v_t)=\frac{3t^2}{Q(t)}\mathcal A(t).
\tag{18}
\]
The ratio \(Q(t)/t\) stays bounded above and below by positive constants. Combining (17)–(18) proves the finite logarithmic-time action:
\[
\boxed{
\int_0^{t_0}\mathcal D_t(v_t)\,\frac{dt}{t}<\infty,
\qquad
\lim_{T\downarrow0}\int_0^T\mathcal D_t(v_t)\,\frac{dt}{t}=0.
}
\tag{19}
\]
The portion away from zero is finite by smooth parameter dependence. No rate for the tail in (19) is asserted.

## Velocity decay at every parameter

The Ricci-flat metrics have nonnegative Ricci curvature and uniformly bounded diameter. Their normalized Poincaré constants are therefore uniformly bounded:
\[
\int_X|h-\mathbb Eh|^2\,d\mu\le C\mathcal D_t(h).
\tag{20}
\]
For completeness, the normalized heat-kernel minorization proved in [the parameter note](quotient-null-ricci-parameter.md#a-normalized-poisson-estimate-through-collapse) writes the heat operator at one fixed positive time as \(a\Pi+(1-a)\mathcal R_t\), with \(a>0\) independent of \(t\) and \(\mathcal R_t\) a probability-preserving Markov operator. Its \(L^2\) contraction gives a uniform spectral gap and hence (20). This uses no lower volume bound.

The normalization in (1) gives \(\mathbb Ev_t=0\). Consequently (19) and (20) imply
\[
\int_0^{t_0}\|v_t\|_{L^2(\mu)}^2\,\frac{dt}{t}<\infty.
\tag{21}
\]

The parameter note also proves
\[
\|v_t\|_\infty\le C,\qquad
\|u_t\|_{L^1(\mu)}\le C,
\qquad u_t=t^2\ddot\varphi_t.
\tag{22}
\]
Set \(s=\log t\) and \(g(s)=\mathbb E(v_{e^s}^2)\). Then
\[
\partial_sv_{e^s}=v_{e^s}+u_{e^s},\qquad
|g'(s)|\le
2\|v_{e^s}\|_\infty
\bigl(\|v_{e^s}\|_1+\|u_{e^s}\|_1\bigr)\le C.
\tag{23}
\]
Thus \(g\) is nonnegative, uniformly Lipschitz, and integrable on \(( -\infty,\log t_0]\) by (21). It must tend to zero at the negative end: a sequence of values bounded below by a positive number would, by the Lipschitz bound, produce disjoint intervals of uniformly positive integral. Interpolating with the uniform \(L^\infty\) bound in (22) proves
\[
\boxed{
t\dot\varphi_t\longrightarrow0
\quad\text{in }L^p(\mu)\text{ for every }1\le p<\infty.
}
\tag{24}
\]
This conclusion holds for the whole family as \(t\downarrow0\).

There is also a one-sided uniform conclusion. The first-variation equation is
\[
\Delta_tv_t=m(t)-r_t\le m(t)\le C,
\qquad r_t=t\operatorname{tr}_{\omega_t}\theta_H\ge0.
\tag{25}
\]
Let \(P_{t,\tau}=e^{\tau\Delta_t}\). Positivity of the heat operator gives
\[
v_t=P_{t,\tau}v_t-\int_0^\tau P_{t,\sigma}\Delta_tv_t\,d\sigma
\ge P_{t,\tau}v_t-C\tau.
\tag{26}
\]
The normalized six-dimensional heat-kernel bound, with a common diameter upper bound \(L\), gives \(\|P_{t,\tau}\|_{L^1\to L^\infty}\le C(1+L^6\tau^{-3})\). For times larger than the individual squared diameter, the Markov contraction continues the bound from that time. Thus no lower diameter bound is needed, and \(\|P_{t,\tau}\|_{L^1\to L^\infty}\le C\tau^{-3}\) for \(0<\tau\le1\), after changing constants. Hence
\[
\|v_t^-\|_\infty\le C\bigl(\tau^{-3}\|v_t\|_1+\tau\bigr).
\]
Optimizing for sufficiently small \(\|v_t\|_1\), or taking limits first in \(t\) and then in \(\tau\), yields
\[
\boxed{
\|v_t^-\|_\infty\le C\|v_t\|_1^{1/4}\longrightarrow0,
\qquad v_t^-:=\max\{-v_t,0\}.
}
\tag{27}
\]

There is a fixed-current consequence. Since \(\mu\) is a fixed smooth positive volume measure, (24) with \(p=1\) implies distributional convergence
\[
\boxed{
b_t=t\dot\omega_t=t\theta_H+dd^cv_t\longrightarrow0.
}
\tag{28}
\]
Consequently the harmonic representative \(\alpha_t=\omega_t-b_t\) of \(D\) has exactly the same distributional cluster currents as \(\omega_t\). Every such cluster is a positive current in \(D\) with bounded potential. This is stronger than the vanishing of the cohomology classes \([b_t]=tH\).

## The selected boundary maximizer

There is a variational selection statement for every potential cluster, without an additional regularity assumption. Define the mixed Hessian energy
\[
\mathcal E_{2,t}(\chi)
=\frac13\int_X\chi\,\theta_H\wedge
\bigl(\Omega_t^2+\Omega_t\wedge(\Omega_t+dd^c\chi)
+(\Omega_t+dd^c\chi)^2\bigr),
\]
\[
a_t=(D+tH)^2H=Q'(t)/3,
\qquad
J_t(\chi)=\mathcal E_{2,t}(\chi)-a_t\int_X\chi\,d\mu.
\tag{29}
\]
At \(t=0\) its admissible domain consists of bounded potentials \(\chi\) such that \(P+dd^c\chi\ge0\). The first derivative computation already made in (10)–(11) reads
\[
\boxed{F'(t)=3J_t(\chi_t),\qquad
\lim_{t\downarrow0}J_t(\chi_t)=\ell/3.}
\tag{30}
\]

**Proposition.** Every \(L^1\) cluster \(\varphi_\infty\) of the normalized potentials satisfies
\[
\boxed{
J_0(\varphi_\infty-\psi)
=\max_{\substack{\chi\ \mathrm{bounded}\\P+dd^c\chi\ge0}}J_0(\chi)
=\ell/3.
}
\tag{31}
\]

**Proof.** First fix any bounded admissible boundary potential \(\chi\), and write \(P'=P+dd^c\chi\ge0\). It is admissible for every positive \(t\). The functional
\[
\chi\longmapsto\mathcal E_t(\chi)-Q(t)\int_X\chi\,d\mu
\]
is concave, and (1) makes \(\chi_t\) stationary. Consequently \(\chi_t\) maximizes it. The argument uses only the segment joining \(\chi_t\) to \(\chi\); its second derivative is the negative Dirichlet integral against a positive square current.

Every positive measure \(P^j\wedge P'^{3-j}\) has mass \(D^3=0\), hence is zero. It follows that \(\mathcal E_0(\chi)=0\). Expanding the fixed-potential polynomial at zero using (10) gives
\[
\lim_{t\downarrow0}\frac{
\mathcal E_t(\chi)-Q(t)\int_X\chi\,d\mu}{t}
=3J_0(\chi).
\]
The maximizing inequality and (16) therefore imply
\[
3J_0(\chi)\le\ell
\quad\text{for every bounded admissible }\chi.
\tag{32}
\]

For the reverse inequality at a cluster, choose \(t_j\downarrow0\) such that \(\varphi_{t_j}\to\varphi_\infty\) in \(L^1\). Put
\[
w_j=\left(\sup_{k\ge j}\varphi_{t_k}\right)^*.
\tag{33}
\]
These functions are uniformly bounded and \((\theta_D+t_j\theta_H)\)-plurisubharmonic: each term in the supremum has that property because \(t_k\le t_j\) and \(\theta_H>0\). The upper semicontinuous regularization preserves it. Hartogs' lemma and \(L^1\) convergence imply \(w_j\downarrow\varphi_\infty\), with the upper semicontinuous representative of the limit.

The derivative of \(\mathcal E_{2,t}\) in a potential direction \(h\) is
\[
D_\chi\mathcal E_{2,t}(\chi)[h]
=\int_Xh\,\theta_H\wedge(\Omega_t+dd^c\chi)^2.
\]
It is nonnegative when \(h\ge0\). Since \(w_j\ge\varphi_{t_j}\), this monotonicity gives
\[
\mathcal E_{2,t_j}(\varphi_{t_j}-\psi)
\le\mathcal E_{2,t_j}(w_j-\psi).
\tag{34}
\]
Bounded decreasing Bedford–Taylor continuity yields
\[
\mathcal E_{2,t_j}(w_j-\psi)
\longrightarrow\mathcal E_{2,0}(\varphi_\infty-\psi).
\tag{35}
\]
To see that the varying background causes no problem, choose local smooth potentials \(\rho_D,\rho_H\) for \(\theta_D,\theta_H\), adding a constant so that \(\rho_H\ge0\). The bounded local plurisubharmonic functions
\[
\rho_D+t_j\rho_H+w_j,
\qquad
\rho_D+t_j\rho_H+\psi
\]
decrease to the local potentials of the two limiting currents. Their mixed products, including their bounded potential weights, converge by that continuity theorem. A finite partition of unity gives (35). The fixed bounded weight \(\psi\) is included as a constant sequence in the same mixed bounded-potential continuity statement.

The linear term in (29) converges by \(L^1(\mu)\) convergence and \(a_{t_j}\to a\). Thus (30), (34), and (35) imply
\[
\ell/3\le J_0(\varphi_\infty-\psi).
\]
Together with (32), this proves (31). \(\square\)

This proposition identifies all clusters as maximizers of one fixed boundary functional. The required strict concavity and fixed-metric coercivity are proved in [quotient-null-hessian-coercivity.md](quotient-null-hessian-coercivity.md#the-actual-ricci-flat-boundary-limit). Together they give a unique normalized boundary potential and strong \(W^{1,2}\) convergence of the whole family. Those conclusions use the additional numerical criterion there; they are not assumed in (31).

## Remaining estimate

The finite action (19) and all-parameter decay (24) are estimates for the actual Monge–Ampère solution. The special identity \(D^2=\kappa c_2(X)\) is not needed for their proof; the relevant cohomological input is the first-order volume collapse in (2).

These estimates still do not bound
\[
\operatorname{Var}_\mu(\operatorname{tr}B_t^2)
=\|\omega_t^{-1}dd^cu_t\|_{L^2(\mu)}^2,
\qquad B_t=t\omega_t^{-1}\dot\omega_t.
\tag{36}
\]
In particular, (19) supplies integrability, rather than pointwise decay, of the moving Dirichlet energy. Equation (24) controls the ambient fixed measure \(\mu\), and (27) controls only the negative part in supremum norm. Neither permits integration of \(v_t\) against arbitrary varying mixed Monge–Ampère measures without an additional uniform-integrability argument. The missing acceleration-Hessian estimate, or comparable uniform coercivity through collapse, remains separate.

## Subsequent development

The boundary limit selected here is now [canonical](quotient-null-canonical.md): on the stated bounded-representative domain it is independent of the Kähler approach, homogeneous, and automorphism-equivariant. [Canonical square](quotient-null-canonical-square.md) identifies its whole-family square limit; [woven square](quotient-null-woven-square.md) gives woven structure when the null class is integral or rational. These conclusions do not supply transverse regularity or equality with the orbit square.

Using that selected limit and the additional boundary energy control, [Ricci multiplier](quotient-null-ricci-multiplier.md) strengthens the integrability statement above to moving Dirichlet-energy decay along the whole family. It also constructs positive approximate multipliers with vanishing complementarity: bounded mass yields a generalized finite multiplier along a subsequence, while unbounded mass yields a normalized positive closed current on the \(c_2\) ray. [Boundary obstacle](quotient-null-boundary-obstacle.md) states the constrained variational inequality, and [boundary regularity](quotient-null-boundary-regularity.md) proves that the limiting multiplier source is necessarily nonzero for every Kähler approach form. A uniform multiplier mass bound and the acceleration-Hessian estimate remain open.
