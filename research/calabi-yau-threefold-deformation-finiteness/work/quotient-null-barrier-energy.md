# Weighted energy against a supported hypersurface

Date: 2026-10-14. Status: new derived compatibility equation and quantitative leakage bound for the entire residual curve current. Independent review remains pending. The estimate is not a pointwise continuity or global foliation theorem.

A supported Green hypersurface constrains every part of the laminar orbit square, including the portions represented by other supported pairs. Its logarithmic defining function is harmonic for the curve current in the distributional sense. Moderation removes the boundary term at the hypersurface and gives an inverse-power weighted estimate for the normal component of the measured tangent line. For a transverse supported pair, this yields a quantitative integrated angle bound around its intersection curve.

## Input and normalization

Use the accepted orbit current and measured direction from [quotient-null-transversality.md](quotient-null-transversality.md):
\[
R=P^2,\qquad \mu=R\wedge\omega\ne0,\qquad
\ell_x\subset T_xX.
\tag{1}
\]
The local potentials of \(P\) are Hölder, \(P^3=0\), and \(\mu\) is locally moderate and charges no proper analytic subset. The current \(R\) has rank-one tangent density in direction \(\ell\), almost everywhere for \(\mu\).

Fix a relatively compact graph box on which a uniformly laminar hypersurface subcurrent of an orbit Green current has the representation
\[
T=\int_A[H_a]\,d\nu(a),\qquad
H_a=\{w=f_a(z_1,z_2)\},\qquad 0\le T\le C P.
\tag{2}
\]
Use compact graph subfamilies and smaller boxes, as in the accepted exhaustion. They suffice to cover the selected supported plaques countably. The current \(T\) has locally bounded potentials. Normalize
\[
F_a(z,w)=c\bigl(w-f_a(z)\bigr),\qquad
u_a=\log|F_a|\le-1
\tag{3}
\]
with one constant \(c>0\) on a slightly larger graph box. A supported plaque means \(a\in\operatorname{supp}\nu\). Constants below may depend on the chosen nested boxes and graph family, but not on its supported parameter \(a\).

Take the usual normalization \(dd^c\log|F_a|=[H_a]\). Fixed normalization factors in the energy and tangent-norm formulas are absorbed into constants.

## Uniform logarithmic moment

**Lemma.** On each smaller box \(U\), there are \(\sigma>0\) and \(C<\infty\) such that
\[
\sup_{a\in A}\int_U e^{-\sigma u_a}\,d\mu
=\sup_{a\in A}\int_U|F_a|^{-\sigma}\,d\mu\le C.
\tag{4}
\]
In particular all finite logarithmic moments are bounded uniformly in \(a\). The map \(a\mapsto u_a\) is continuous into \(L^1(U,\mu)\).

**Proof.** The graph functions form a bounded compact holomorphic family on a larger box. The functions \(u_a\) are psh, uniformly bounded above, and form a relatively compact family in local \(L^1\) with respect to ambient volume. They cannot tend identically to \(-\infty\): the coefficient of \(w\) in \(F_a\) is the same nonzero constant for every \(a\), and integration in the transverse \(w\)-disk gives a uniform lower bound for their local \(L^1\) normalization. Local moderateness of \(\mu\) applied to this family gives (4).

If \(a_n\to a\), then \(F_{a_n}\to F_a\) uniformly on smaller boxes. Since \(F_a\) is a nonzero holomorphic function, its zero set is a proper local analytic hypersurface and has zero \(\mu\)-mass. Thus \(u_{a_n}\to u_a\) almost everywhere for \(\mu\). Equation (4) gives uniform integrability, proving \(L^1(\mu)\) convergence. \(\square\)

Local analytic nonconcentration here follows directly from the bounded-potential Bedford–Taylor product defining \(\mu\); the hypersurface need not extend to a global divisor.

## A supported plaque is distributionally null

**Proposition.** Every supported parameter satisfies
\[
dd^c(u_aR)=0
\quad\text{on the smaller graph box}.
\tag{5}
\]

**Proof.** By (4), the product \(u_aR\) is well defined. Since \(u_a\) is psh and \(R\) is positive and closed, \(dd^c(u_aR)\) is a positive measure. For example, approximate \(u_a\) from above by the smooth psh functions \(\tfrac12\log(|F_a|^2+\varepsilon^2)\); convergence in \(L^1(\mu)\) identifies the distributional limit.

Locally, \(T\) has the logarithmic potential \(\int_Au_a\,d\nu(a)\), up to a pluriharmonic term. The moment estimate permits Fubini against \(R\). Positivity and (2) give
\[
0\le T\wedge R\le C P\wedge P^2=0,
\qquad
T\wedge R=\int_A dd^c(u_aR)\,d\nu(a).
\tag{6}
\]
All the measures in the integral are nonnegative, so they vanish for \(\nu\)-almost every parameter. By the lemma, \(a\mapsto dd^c(u_aR)\) is weakly continuous. Testing against any nonnegative compactly supported smooth function therefore propagates this vanishing to \(\operatorname{supp}\nu\). This proves (5). \(\square\)

The equality is for the full current \(R\), not just the product involving the particular subcurrent \(T\). It is also consistent with the supported-plaque incidence theorem: almost every curve plaque either avoids \(H_a\) or lies in it, and the latter case has zero trace mass. Equation (6) supplies a distributional proof that includes the hypersurface itself.

## Removal of the boundary term

Fix a supported parameter and suppress its subscript. Thus \(u=\log|F|\), \(dd^c(uR)=0\), and (4) holds. On the complement of \(H=\{F=0\}\), define
\[
d\mathcal E_u=du\wedge d^cu\wedge R.
\tag{7}
\]
This is a positive measure there. The estimates below prove that its indicated weighted extensions across \(H\) have finite mass and acquire no boundary term.

Choose smooth convex truncations \(u_L\ge u\) that equal \(u\) when \(u\ge-L+1\), are constant when \(u\le-L\), and have \(0\le du_L/du\le1\). They are globally smooth in the graph box, including near \(H\), and are psh. Put
\[
m_L=dd^cu_L\wedge R\ge0.
\tag{8}
\]
The measure is supported in the transition strip \(-L<u<-L+1\). For a nonnegative cutoff \(\chi\), equal to one on a fixed compact set and supported in a slightly larger box, (5) and integration by parts give
\[
\begin{aligned}
\int\chi\,dm_L
&=\int (u_L-u)\,dd^c\chi\wedge R\\
&\le C_\chi\int_{\{u<-L+1\}}(-u-L+2)\,d\mu
\le C_\chi e^{-\sigma L}.
\end{aligned}
\tag{9}
\]
The last estimate follows from (4), with constants enlarged to account for the unit transition width. This is the quantitative removal of the possible concentration on \(H\).

For \(0<\delta<\sigma\), the smooth chain rule reads
\[
dd^c(e^{-\delta u_L}R)
=\delta^2e^{-\delta u_L}
du_L\wedge d^cu_L\wedge R
-\delta e^{-\delta u_L}m_L.
\tag{10}
\]
On the transition strip, the absolute mass of the second term on compact sets is at most
\[
C_\delta e^{\delta L}e^{-\sigma L}\longrightarrow0.
\tag{11}
\]
The left side converges distributionally to \(dd^c(e^{-\delta u}R)\), because \(0\le e^{-\delta u_L}\le e^{-\delta u}\) and the latter is locally integrable by (4). Testing (10) against a cutoff first gives a uniform local bound for its positive energy term.

To exclude hidden energy concentration on \(H\), choose \(\delta'\) with \(\delta<\delta'<\sigma\), and apply that bound with \(\delta'\). On \(\{u<-M\}\), for \(L\ge M+2\), one has \(u_L\le-M+1\), so
\[
e^{-\delta u_L}|du_L|_R^2
\le e^{-(\delta'-\delta)(M-1)}
e^{-\delta'u_L}|du_L|_R^2.
\tag{12}
\]
Here the notation abbreviates the corresponding positive energy measures. Their tails therefore tend uniformly to zero as \(M\to\infty\). Away from \(H\), the truncations eventually equal \(u\). Equations (10)–(12) consequently prove the exact distributional identity
\[
\boxed{dd^c(|F|^{-\delta}R)
=\delta^2|F|^{-\delta}\,d\mathcal E_u.}
\tag{13}
\]
The right side denotes extension by zero from the complement of \(H\); it is locally finite and has no mass on \(H\).

The quadratic version follows in the same manner from
\[
dd^c(u_L^2R)=2du_L\wedge d^cu_L\wedge R+2u_Lm_L.
\]
Its second term has mass \(O(Le^{-\sigma L})\), while (12) controls the energy tail. Thus
\[
dd^c(u^2R)=2\,d\mathcal E_u.
\tag{14}
\]
This justifies the logarithmic square identity across the hypersurface, in addition to its immediate validity off \(H\).

## Weighted leakage and a transverse pair

Let \(v_x\) be any measurable \(\omega\)-unit vector spanning \(\ell_x\); the quantities below are independent of its phase. The rank-one tangent description of \(R\) identifies
\[
d\mathcal E_u
\asymp\frac{|dF(v_x)|^2}{|F(x)|^2}\,d\mu(x).
\tag{15}
\]
For every compact \(K\) in the graph box and every \(0<\delta<\sigma\), testing (13) against a cutoff equal to one near \(K\) gives
\[
\boxed{\int_K\frac{|dF_a(v_x)|^2}{|F_a(x)|^{2+\delta}}\,d\mu(x)
\le C_{K,\delta},\qquad a\in\operatorname{supp}\nu.}
\tag{16}
\]
The constant is uniform for the chosen compact graph family. In particular,
\[
\int_{K\cap\{|F_a|<r\}}|dF_a(v_x)|^2\,d\mu(x)
\le C_{K,\delta}r^{2+\delta}.
\tag{17}
\]
The unweighted logarithmic estimate from (14) gives the weaker exponent \(2\); moderation supplies the positive improvement in (17).

Now choose two supported hypersurfaces through a transverse intersection point, with normalized local defining functions \(F_1,F_2\). On a smaller box their differentials stay linearly independent. Let
\[
L_0(x)=\ker dF_1(x)\cap\ker dF_2(x),\qquad
\pi_0(x)=\operatorname{pr}_{L_0(x)}.
\tag{18}
\]
This is the holomorphic direction of the joint level curves of these two fixed defining functions. It agrees with the selected intersection direction on their common zero curve. Uniform transversality implies the linear-algebra estimate
\[
\|\Pi(x)-\pi_0(x)\|^2
\le C\bigl(|dF_1(v_x)|^2+|dF_2(v_x)|^2\bigr).
\tag{19}
\]
Choosing \(\delta\) below both moderation exponents, (17) gives
\[
\boxed{\int_{K\cap\{|F_1|<r,\ |F_2|<r\}}
\|\Pi-\pi_0\|^2\,d\mu\le C_{K,\delta}r^{2+\delta}.}
\tag{20}
\]
For every \(\tau>0\), the mass in this region where the projection discrepancy is at least \(\tau\) is at most \(C_{K,\delta}\tau^{-2}r^{2+\delta}\). These estimates apply to all \(R\)-carriers entering the region, including plaques obtained from other supported pairs.

## Integration over the transverse parameter

The uniform bound can also be integrated against the actual transverse measure. Tonelli's theorem gives
\[
\int_K\int_A
\frac{|dF_a(v_x)|^2}{|F_a(x)|^{2+\delta}}
\,d\nu(a)\,d\mu(x)
\le C_{K,\delta}\nu(A).
\tag{21}
\]
Equivalently, the positive quadratic kernel
\[
\mathcal B_\delta(x)
=\int_A\frac{dF_a(x)^*\otimes dF_a(x)}{|F_a(x)|^{2+\delta}}\,d\nu(a)
\tag{22}
\]
has integrable contraction against the measured tangent projection. The kernel is allowed to have infinite transverse eigenvalues; (21) is the precise finite quadratic assertion. It depends on the chosen graph family and its normalized defining functions, and is not asserted to define a global tensor on \(X\).

## Scope

Equations (5), (13), (16), and (20) are consequences of the actual null-current order, moderation, and supported hypersurface representation. They do not assume a global ambient extension of \(\ell\) or a vanishing transverse CR defect. In particular they provide a compatibility estimate beyond the individual supported-pair carriers of [quotient-null-local-energy.md](quotient-null-local-energy.md).

The bound (20) is not divided by the mass of its shrinking region. No suitable lower bound for that mass, uniform plaque radius, or inverse-angle moment has been obtained here. Consequently this estimate does not prove that \(\ell\) is continuous on \(\operatorname{supp}\mu\), does not make different ambient motion extensions agree off their selected carriers, and does not complete the global coherent-foliation step.

The [local discontinuity construction](quotient-null-barrier-discontinuity.md) shows that this remaining distinction is substantive: even Lipschitz potentials, zero cube, closed laminar square and nonpolar barriers permit essential discontinuity of the measured line. Its rapidly shrinking carrier masses are compatible with the integrated estimate above. No compact orbit realization of that example is claimed.
