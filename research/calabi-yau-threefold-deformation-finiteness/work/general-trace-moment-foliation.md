# Trace moment and removable foliation defect

Date: 2026-10-25. Status: derived an \(L^5\) weak-defect estimate, a global degree-based projection extraction theorem, and a removable determinant-defect theorem for an \(L^p\) transverse current with \(p>4\). Together they exclude the stated uniform metric configuration in the prime-free residual. Independent mathematical review remains pending. The required metric bounds are not proved, so no unconditional rational selector or deformation-finiteness conclusion is obtained.

Continuation: [cofactor mass and spectral collision](general-cofactor-collision-selection.md) bounds collision-region cofactor mass by \(O_\delta(\sqrt t)\) along the actual compact Ricci-flat path in numerical dimension two, without a trace bound. A uniform \(L^p\) trace bound with \(p>3\) gives weighted convergence of the smallest eigenline to the limiting rank-one cofactor direction, but no holomorphic extraction or degree bound. Its flat local model exhibits a collision-charge obstruction without asserting a compact realization.

## Conditional exclusion

Let \(X\) be a smooth projective Calabi–Yau threefold in the reduced branch

\[
\alpha\in\operatorname{Nef}(X),\qquad
\nu(\alpha)=2,\qquad
\alpha^2=\kappa c_2(X),\quad\kappa>0,
\qquad c_2(X)E>0\text{ for every prime divisor }E.
\tag{1}
\]

Retain the residual hypothesis that there is no nonzero rational nef Chern-zero class. Assume the restricted holonomy is \(\mathrm{SU}_3\). Fix a Ricci-flat metric \(g_0\) and a Kähler class \(H\); let \(g_t\) be Ricci-flat in \(\alpha+tH\). Use the fixed probability measure \(\mu=dV_0/V_0\), and write

\[
h_t=g_0^{-1}g_t,\qquad
0<\lambda_1\le\lambda_2\le\lambda_3,\qquad
T_t=\operatorname{tr}h_t,\qquad
d_t=\det h_t=V_t/V_0\asymp t.
\tag{2}
\]

The following two bounds cannot hold simultaneously for every sufficiently small \(t>0\):

\[
\boxed{
\lambda_2(t,x)\ge a>0\quad\text{for every }x\in X,
\qquad
\sup_{0<t<t_0}\|T_t\|_{L^5(\mu)}<\infty.
}
\tag{3}
\]

The lower bound in (3) is global in space and holds on a connected parameter interval. It is not merely a bound on a moving gap region. The proof produces an actual saturated holomorphic line \(\mathcal F\subset T_X\), identifies it with the kernel of an \(L^5\) representative of \(\alpha\), and proves

\[
c_1(\mathcal F^*)\alpha^2=0.
\tag{4}
\]

This contradicts the [established determinant Chern gap](general-prime-free-null-selection.md), which gives \(c_2(X)c_1(\mathcal F^*)>0\) for every proper saturated line in \(T_X\) under these residual hypotheses.

The Euler number is not used. This applies, in particular, to the Euler-zero residual for which the earlier index selectors do not suffice.

## Weak defect from a fifth trace moment

Let
\[
B_t=D_t'-D_0'
\in\Gamma(\mathcal V),\qquad
\mathcal V=\Omega_X^1\otimes\operatorname{End}T_X,
\]
and let \(F_t,F_0\) denote the two Chern curvatures. The [relative-connection estimate](general-projector-energy-selection.md) supplies
\[
\bar\partial B_t=F_t-F_0,\qquad H^0(X,\mathcal V)=0,\qquad
\int_X|\operatorname{Rm}(g_t)|_{g_t}^2\,d\mu\le C.
\tag{5}
\]
The last bound uses \(c_2(X)\alpha=0\) and \(V_t\asymp t\). The pointwise norm conversion is
\[
|d_tF_t|_{g_0}
\le C\sqrt{d_t}\,\lambda_3^2\sqrt{\lambda_2}
|\operatorname{Rm}(g_t)|_{g_t}
\le C\sqrt{d_t}\,T_t^{5/2}|\operatorname{Rm}(g_t)|_{g_t}.
\tag{6}
\]
Cauchy–Schwarz gives
\[
\|d_t(F_t-F_0)\|_{L^1(g_0,\mu)}
\le C\left(d_t\int_X\lambda_3^4\lambda_2\,d\mu\right)^{1/2}+Cd_t
\le C\left(t\int_XT_t^5\,d\mu\right)^{1/2}+Ct.
\tag{7}
\]

Only an \(L^1\) inverse estimate is needed here. Since the fixed operator has no holomorphic kernel,
\[
R=(\bar\partial^*\bar\partial)^{-1}\bar\partial^*
\]
satisfies \(R\bar\partial B=B\) for smooth sections of \(\mathcal V\). Its local kernel is of order \(-1\), bounded by \(C\operatorname{dist}(x,y)^{-5}\), plus a smooth term. That kernel is uniformly integrable in the first variable on this compact real six-manifold. Fubini yields
\[
\|R\eta\|_{L^1}\le C\|\eta\|_{L^1},\qquad
\boxed{
\|d_tB_t\|_{L^1}
\le C\left(t\int_XT_t^5\,d\mu\right)^{1/2}+Ct.
}
\tag{8}
\]
Thus the scalar condition
\[
t\int_X T_t^5\,d\mu\longrightarrow0
\tag{9}
\]
already suffices for \(d_tB_t\to0\) in \(L^1\). The exact weaker moment in the first line of (7) can replace (9). A uniform \(L^5\) trace bound gives rate \(O(\sqrt t)\). A uniform weak \(L^q\) trace bound for any \(q>5\) also suffices, since the fixed measure is finite and then the strong \(L^5\) norm is bounded. No assertion is made at the weak \(L^5\) endpoint.

Fix \(0<\delta<1\), and let \(P_t\) project onto the smallest eigenline on
\[
\Omega_{t,\delta,a}=\{\lambda_1<\delta\lambda_2,\ \lambda_2\ge a\}.
\]
Put \(Q_t=I-P_t\) and \(\mathcal B_t=Q_t\bar\partial P_t\). The coefficient estimate and angular estimate from the preceding note give
\[
|\mathcal B_t|_{g_0}\le C_{a,\delta}|d_tB_t|_{g_0},
\qquad
\|\mathcal B_t\|_{L^2(\Omega_{t,\delta,a})}\le C_{a,\delta}.
\tag{10}
\]
Under (9), the zero extension of this defect tends to zero in \(L^1\), hence strongly in every \(L^r\), \(1\le r<2\), and weakly in \(L^2\). Under a uniform \(L^5\) trace bound, interpolation gives
\[
\|\mathbf1_{\Omega_{t,\delta,a}}\mathcal B_t\|_{L^r}
=O\!\left(t^{1/r-1/2}\right),\qquad 1\le r<2.
\tag{11}
\]
This improves the earlier \(L^{15}\) sufficient condition for direct strong \(L^2\) decay. Weak \(L^2\) decay is enough for extraction once the full projection has a global Sobolev bound.

## Degree supplies projection compactness

Let \(P_j\) be globally smooth \(g_0\)-orthogonal rank-one projections, and let \(L_j=\operatorname{im}P_j\) be their smooth complex line subbundles. Suppose
\[
(I-P_j)\bar\partial P_j\rightharpoonup0
\quad\text{in }L^2(g_0),\qquad
\deg_0 L_j:=\int_Xc_1(L_j)\frac{\omega_0^2}{2}\ge-D.
\tag{12}
\]
Set \(A_j=(I-P_j)D_0'P_j\) and \(C_j=(I-P_j)\bar\partial P_j\). Chern–Weil for the projected unitary connection, and \(i\Lambda_0F_0=0\), give
\[
2\pi\deg_0 L_j=\|C_j\|_{L^2(dV_0)}^2-\|A_j\|_{L^2(dV_0)}^2.
\tag{13}
\]
The two off-diagonal blocks of \(\bar\partial P_j\) are \(C_j\) and the adjoint of \(A_j\). Therefore
\[
\|\bar\partial P_j\|_2^2
=2\|C_j\|_2^2-2\pi\deg_0L_j\le C.
\tag{14}
\]

Since the projections are Hermitian and uniformly bounded, this bounds their full \(W^{1,2}\) norm. A subsequence converges weakly in \(W^{1,2}\), strongly in \(L^2\), and almost everywhere to \(P\). The limit remains a Hermitian rank-one projection. Boundedness upgrades strong convergence to every finite \(L^q\).

For a smooth test tensor, strong convergence of \(P_j\) and weak convergence of their derivatives pass the product in (12) to the limit. Hence
\[
P=P^*=P^2,\qquad (I-P)\bar\partial P=0.
\tag{15}
\]
The [Uhlenbeck–Yau theorem in Popovici's formulation, Theorem 0.1.1](https://arxiv.org/pdf/math/0311031#page=2), produces a coherent rank-one subsheaf; taking its saturation gives \(\mathcal F\subset T_X\) with projection \(P\) off an analytic set of complex codimension at least two.

For actual spectral projections, global simplicity throughout one connected parameter interval makes \(L_t\) a smooth line bundle on \(X\times(0,t_0)\). Its first Chern class and degree are constant. Under the first hypothesis of (3),
\[
\frac{\lambda_1}{\lambda_2}
=\frac{d_t}{\lambda_2^2\lambda_3}
\le\frac{d_t}{a^3}\longrightarrow0.
\tag{16}
\]
Thus the spectral gap is global for every sufficiently small \(t\), its degree is fixed, and (10)–(15) apply. Projections defined only on moving gap regions do not yet satisfy this argument: their degree identity has boundary terms, and no bound for those terms has been obtained.

## Identification of the nef current

Under (3), pass to a subsequence so that \(h_t\rightharpoonup b\) in \(L^5\) and \(P_t\to P\) strongly in every finite \(L^q\). The associated form \(\beta\) is closed and semipositive, represents \(\alpha\), and has \(L^5\) coefficients.

Since \(\lambda_1\le d_t/a^2\le Ct\), one has \(h_tP_t=\lambda_1P_t\to0\) uniformly. Hölder and strong convergence give
\[
\|h_t(P_t-P)\|_{L^1}
\le\|T_t\|_{L^5}\|P_t-P\|_{L^{5/4}}\longrightarrow0.
\]
Consequently \(bP=0\). Passing \(h_t\ge a(I-P_t)\) to the weak limit gives
\[
\boxed{\beta P=0,\qquad \beta\ge a(I-P).}
\tag{17}
\]
Thus \(\beta\) has rank two almost everywhere, and its kernel is precisely the extracted holomorphic line \(\mathcal F\). The subsheaf is tied to the original nef class.

## Removable determinant defect

Here is the new compact extension statement, independent of the Ricci-flat approximation.

Suppose \(X\) is a smooth compact Kähler threefold with a nowhere-vanishing holomorphic volume form. Let \(\beta\) be a closed semipositive \((1,1)\)-form with \(L^p\) coefficients for some \(p>4\), representing \(\alpha\). Suppose its almost-everywhere kernel is a saturated holomorphic line \(\mathcal F\subset T_X\), and
\[
\beta\ge a(I-P_{\mathcal F}),\qquad a>0.
\tag{18}
\]
Then
\[
\boxed{c_1(\mathcal F^*)\alpha^2=0.}
\tag{19}
\]

Saturation in a locally free sheaf makes \(\mathcal F\) reflexive; on smooth \(X\), a rank-one reflexive sheaf is a line bundle. Its inclusion into \(T_X\) may still vanish on an analytic set \(S\) of complex codimension at least two. The argument does not assume that the singularity is removable as a foliation.

On \(X\setminus S\), \(\beta\) induces a measurable positive metric on \(N=T_X/\mathcal F\), hence a determinant metric \(h\) on \(\det N\simeq\mathcal F^*\). The isomorphism uses the fixed volume form. If \(v\) is a local holomorphic generator of \(\mathcal F\), then, up to a smooth positive factor,
\[
h(v^*,v^*)=
\frac{\det(\beta|_{v^\perp})}{|v|_{g_0}^2}.
\tag{20}
\]
The numerator lies between \(a^2\) and \(C(\operatorname{tr}_{g_0}\beta)^2\). The logarithm of the norm of a nonzero holomorphic vector of functions has every finite local moment, including near its zero set. Since \(\operatorname{tr}\beta\in L^p\), the same is true for its positive logarithm. For any smooth reference metric \(h_{\rm ref}\) on \(\mathcal F^*\), it follows that
\[
u:=-\log(h/h_{\rm ref})\in L^q(X)
\quad\text{for every finite }q.
\tag{21}
\]

The ordinary coefficient wedge \(\beta^2\) belongs to \(L^{p/2}\), is closed, and represents \(\alpha^2\). To justify this, write globally \(\beta=\theta+dd^c\phi\) with \(\theta\) smooth. Elliptic regularity gives \(\phi\in W^{2,p}\). Smooth approximation in that space makes the coefficient squares converge strongly in \(L^{p/2}\), preserving closedness and the square cohomology class.

Define the global top-degree distribution
\[
\mathscr R
=c_1(\mathcal F^*,h_{\rm ref})\wedge\beta^2
+dd^c(u\beta^2).
\tag{22}
\]
This definition uses the integrable product \(u\beta^2\), rather than multiplying a distributional curvature by a nonsmooth current.

## Basic identity on the regular locus

Take a regular holomorphic flow box with \(\mathcal F=\langle\partial_z\rangle\), transverse coordinates \(w_1,w_2\), and volume form
\[
\Omega=f\,dz\wedge dw_1\wedge dw_2,
\qquad f\text{ holomorphic and nowhere zero}.
\]
The kernel equation says that \(\beta\) has only transverse coefficients. Closedness then gives both \(\partial_z\beta=0\) and \(\bar\partial_z\beta=0\) distributionally. Its transverse matrix \(G\) therefore depends only on \(w,\bar w\). In this frame,
\[
h=\frac{\det G}{|f|^2}.
\tag{23}
\]
The reference-metric terms in (22) cancel, giving the well-defined local distribution
\[
\mathscr R=-dd^c(\log h\,\beta^2).
\tag{24}
\]
Now \((\log\det G)\beta^2\) is already a top-degree transverse current on a complex two-dimensional space, with coefficients independent of \(z\). Its \(dd^c\) is zero by degree. The other term also has zero \(dd^c\), because \(\log|f|^2\) is smooth and pluriharmonic and \(\beta^2\) is closed. Hence
\[
\mathscr R=0\quad\text{on }X\setminus S.
\tag{25}
\]
This proves the local basic-curvature identity at the available regularity; no smooth transverse determinant metric is assumed.

## Cutoff across the singular set

Choose \(r\) with \(2<r<p/2\). By (21), Hölder gives \(u\beta^2\in L^r\), so
\[
\mathscr R\in W^{-2,r},\qquad
\operatorname{supp}\mathscr R\subset S.
\tag{26}
\]
Let \(q=r/(r-1)<2\). There are smooth functions \(\chi_k\), equal to one near \(S\), with
\[
\|\chi_k\|_{W^{2,q}}\longrightarrow0.
\tag{27}
\]

An elementary construction suffices. The compact analytic set \(S\) has complex dimension at most one. Its isolated points and the singular points of its reduced curve part form a finite set. Cutoffs on radius-\(\rho\) balls around these points have \(W^{2,q}\) norm tending to zero, with highest-order scale \(\rho^{6/q-2}\). For each fixed \(\rho\), the remaining curve portion is compact and smooth. In finitely many normal-coordinate charts, a radius-\(\varepsilon\) cutoff has derivative-of-order-\(j\) \(L^q\) norm \(O(\varepsilon^{4/q-j})\), for \(j=0,1,2\); these all tend to zero because \(q<2\). Combine the point and curve cutoffs, first choose \(\varepsilon\) sufficiently small for fixed \(\rho\), and then let \(\rho\downarrow0\). Product-derivative constants are finite at the first step, giving (27).

For any smooth test function \(\psi\), support in \(S\) and (26) yield
\[
\langle\mathscr R,\psi\rangle
=\langle\mathscr R,\chi_k\psi\rangle\longrightarrow0.
\]
Hence \(\mathscr R=0\) globally. This is also the supported-distribution criterion in [Hewett–Moiola, Theorem 2.12(i)](https://arxiv.org/pdf/1507.02698#page=8), since \(\dim_{\rm H}S\le2<6-2q\). Pairing (22) with the constant function one proves (19).

If \(S\) consists only of isolated points, the ball-cutoff argument works for \(q<3\); the same conclusion then requires only \(p>3\). No assertion is made at the endpoint exponent.

Applying (19) to (17) proves (4), and the determinant Chern gap proves the exclusion (3).

## Scope of the trace condition

A more flexible exclusion follows from the same proof. Retain a global lower bound for \(\lambda_2\) on a connected interval. It is enough to assume, along a sequence tending to zero,
\[
\sup_j\|T_{t_j}\|_{L^p}<\infty\quad\text{for some }p>4,
\qquad
t_j\int_XT_{t_j}^5\,d\mu\longrightarrow0.
\tag{28}
\]
The moment gives weak defect decay, the global gap fixes the projection degree, and the \(L^p\) bound gives the current regularity needed in (26). These hypotheses are unproved in the residual.

In particular, if \(\lambda_2\ge a\) holds globally for all sufficiently small parameters, the \(L^5\) trace norms must tend to infinity: a bounded subsequence would already contradict the argument. Conversely, a uniform \(L^5\) trace bound forces the second eigenvalue to become arbitrarily small somewhere along a sequence. This is a necessary degeneracy alternative, not an unconditional construction of a fibration.

## Why a degree bound is substantive

Even on the same projective threefold, vanishing one-sided defect and strong projection convergence alone do not supply a weakly holomorphic limit.

Choose an ample line bundle \(L\), \(m_0\gg0\), and generic sections \(a,b\in H^0(T_X\otimes L^{m_0})\) whose dependency locus has complex codimension at least two. Choose \(s_0,s_1\in H^0(L)\) with no common divisorial zero and nonconstant ratio; replace \(L\) by a sufficiently positive power if necessary. The sections
\[
\sigma_j=s_0^j a+s_1^j b
\in H^0(T_X\otimes L^{m_0+j})
\tag{29}
\]
have no divisorial zero. Their saturated image lines are \(\mathcal F_j\simeq L^{-(m_0+j)}\). Their orthogonal projections belong to \(W^{1,2}\), are smooth off codimension two, and have exactly zero one-sided defect; this direction is also recorded in [Popovici's introductory remark](https://arxiv.org/pdf/math/0311031#page=2).

Almost everywhere, their projections converge to the line of \(a\) where \(|s_0|>|s_1|\), and to the line of \(b\) on the opposite region. Boundedness gives strong convergence in every finite \(L^q\). Rescale \(s_1\) so the interface has a regular point where \(a,b\) are independent. The limit has a genuine jump there and is not \(W^{1,1}_{\rm loc}\). Meanwhile
\[
\deg_0\mathcal F_j
=-(m_0+j)c_1(L)[\omega_0]^2/2\longrightarrow-\infty.
\]
This is an actual compact holomorphic-sheaf construction, not a spectral construction from the Ricci-flat path. It explains why the degree or full-energy condition in the extraction theorem cannot be omitted.

## Pointwise curvature threshold

A purely algebraic improvement of the factor in (6) is unavailable. In a \(g_t\)-unitary frame, the real bihomogeneous quartic
\[
\operatorname{Re}\left[
z_3\bar z_1\left(|z_3|^2-\frac25|z|^2\right)
\right]
\tag{30}
\]
is complex-harmonic: the two Laplacians before subtraction are \(2z_3\bar z_1\) and \(5z_3\bar z_1\). Its fourth derivatives define a Ricci-trace-free Kähler algebraic curvature tensor with a nonzero \(R_{3\bar1\,3\bar3}\) component. For relative eigenvalues
\[
(\lambda_1,\lambda_2,\lambda_3)=(d/L^2,L,L),
\]
the corresponding \(F^1_{3,3\bar3}\) coefficient has fixed-background amplification \(L^{5/2}/\sqrt d\). This realizes the norm-comparison order in (6) within the Ricci-flat Kähler curvature subspace. It is an algebraic curvature example, not a compact metric counterexample. Further threshold improvement must use spatial structure, integral cancellation, or another compact geometric input.

## Remaining target

The new result closes the projection-to-Chern-null step under a precise global metric configuration, including the determinant defect at singularities of the extracted foliation. The remaining analytic target is to prove enough trace moment control while preventing global collapse of the second eigenvalue, or to replace that eigenvalue condition by a controlled global projection construction through the collision set. None of these inputs is established here, and the original deformation-finiteness question remains unresolved.
