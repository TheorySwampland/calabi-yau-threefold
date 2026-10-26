# Direct cofactor compactness and holomorphic selection

Date: 2026-10-27. Status: derived rank-one cofactor compactness from a direct cofactor integrability hypothesis, without a metric-trace moment. A recent numerical criterion for the complex Hessian equation, combined with Hessian stability, also retains a continuous-potential Kähler root under the same hypothesis in the prime-free residual. A derivative-free integrated Bochner inequality survives with one scalar covariance defect. Independent mathematical review remains pending. Neither the cofactor integrability hypothesis nor a global meromorphic direction is proved.

This continues [cofactor mass and spectral collision](general-cofactor-collision-selection.md) and [cofactor entropy and global extension](general-cofactor-global-extension.md). The [twistor current example](general-directed-current-obstruction.md) shows why a theorem using only rank one, closedness and coefficient regularity would discard essential information. The compactness result below preserves more of the actual Kähler path.

## Result

Let \(X\) be a compact Kähler threefold, let \(\alpha\) be nef with \(\nu(\alpha)=2\), and fix a Kähler form \(\omega_0\) with class \(H\). Let \(t_j\downarrow0\) and let \(\omega_j\in\alpha+t_jH\) be smooth Kähler forms. Write

\[
h_j=\omega_0^{-1}\omega_j,
\qquad S_j=\operatorname{adj}(h_j),
\qquad \mu=\frac{\omega_0^3}{\int_X\omega_0^3}.
\tag{HC1}
\]

Suppose that

\[
\sup_j\|S_j\|_{L^r(\mu)}<\infty
\quad\text{for some }r>1.
\tag{HC2}
\]

After a subsequence, \(\omega_j\) converges weakly to a positive closed current \(\beta\in\alpha\), and \(S_j\) converges weakly in \(L^r\) to a positive tensor \(S\). Let \(B\) denote the absolutely continuous coefficient matrix of \(\beta\), relative to \(\omega_0\). Then

\[
\boxed{
\operatorname{rank}B\le2,
\qquad \operatorname{rank}S\le1,
\qquad BS=0
\quad\text{almost everywhere.}
}
\tag{HC3}
\]

Moreover, \(S=0\) almost everywhere on \(\{\operatorname{rank}B\le1\}\). Thus on the positive-density set of \(S\), the matrix \(B\) has rank two and the direction of \(S\) is exactly \(\ker B\).

Let \(\rho_j\) be the largest eigenvalue of \(S_j\), and choose a measurable rank-one orthogonal projection \(P_j\) onto its eigenspace. Write \(S=\rho P\), choosing \(P\) arbitrarily where \(\rho=0\). Then

\[
\int_X\rho_j|P_j-P|_{\mathrm{HS}}^2\,d\mu\longrightarrow0,
\qquad
S_j-\rho_jP\longrightarrow0
\quad\text{in }L^q\quad(1\le q<r).
\tag{HC4}
\]

The limiting current associated with \(S\) is positive, closed, belongs to \(\alpha^2/2\), and has positive mass. Neither Ricci-flatness nor a metric-trace \(L^p\) bound is used in this part. Uniform integrability of the cofactors is the essential hypothesis; the stated \(L^r\) condition is a convenient sufficient condition.

If, in addition,

\[
\alpha H[D]>0\quad\text{for every prime divisor }D,
\tag{HC5}
\]

and \(r>3/2\), the potentials of \(\omega_j\) have a uniformly convergent subsequence. Consequently \(\beta\) has continuous local potentials and

\[
\boxed{
\omega_j^2/2\longrightarrow\beta^2/2,
\qquad
\omega_j^3\longrightarrow\beta^3=0,
}
\tag{HC6}
\]

where these are Bedford–Taylor products. This second assertion uses the numerical Hessian theorem of Fu–Zhang–Zhang and the stability theorem of Pang–Sun–Wang–Zhou, both cited below. The root \(\beta\) is a current with continuous potentials; no coefficient \(W^{2,p}\) or smoothness assertion is made.

## The absolutely continuous kernel

Cohomology gives the uniform first-moment bound

\[
\int_X\operatorname{tr}h_j\,d\mu\le C.
\tag{HC7}
\]

Hence a subsequence of the positive currents \(\omega_j\) converges to a positive current \(\beta\in\alpha\). The nef mass inequality gives

\[
0\le\int_X\beta_{\mathrm{ac}}^3\le\alpha^3=0.
\tag{HC8}
\]

This is [Boucksom, *On the volume of a line bundle*, Lemma 4.4, manuscript page 13](https://arxiv.org/pdf/math/0201031#page=13), applied to the arbitrary positive current \(\beta\) in the nef class. In particular, it does not require bounded potentials or continuity of a Monge–Ampère product. Since \(B\) is positive semidefinite, (HC8) proves \(\operatorname{rank}B\le2\) almost everywhere.

Work in finitely many smooth unitary frames and extract a Young measure \(\nu_x\) for the positive Hermitian matrices \(h_j\). Equation (HC7) implies tightness in the matrix variable, so \(\nu_x\) is a probability measure almost everywhere. The needed compactness is the [fundamental theorem for Young measures of Ball](https://people.maths.ox.ac.uk/ball/Articles%20in%20Conference%20Proceedings%20and%20Books/Ball%20-%20Version%20of%20the%20Fundamental%20Theorem%20for%20Young%20Measures.pdf). The following truncation argument keeps track of possible concentration of \(h_j\), which is not assumed uniformly integrable.

Define

\[
M(x)=\int A\,d\nu_x(A).
\tag{HC9}
\]

Positive compactly supported truncations of \(A\), followed by monotone convergence, give the matrix-measure inequality

\[
M\,d\mu\le\beta,
\quad\text{and hence}\quad
M\le B\quad\text{almost everywhere},
\tag{HC10}
\]

with the harmless fixed normalization between matrix measures and \((1,1)\)-currents understood. More explicitly, test against a nonnegative scalar function and a fixed vector, pass to the Young measure for a bounded truncation of \(v^*Av\), and then remove the truncation. Positivity allows only a nonnegative concentration defect. Comparing absolutely continuous parts gives the second inequality.

For almost every \(x\), if \(v\in\ker B(x)\), then

\[
0\le\int v^*Av\,d\nu_x(A)=v^*M(x)v\le v^*B(x)v=0.
\tag{HC11}
\]

Thus \(Av=0\) for \(\nu_x\)-almost every \(A\). Every finite matrix in the Young measure has the common kernel \(\ker B(x)\). This conclusion is stronger than knowing separately that the matrices in the Young measure are singular.

The cofactor expectation does not acquire a concentration term. Indeed, (HC7), Hölder's inequality and (HC2) give

\[
\begin{aligned}
\mu\{\operatorname{tr}h_j>R\}&\le C/R,\\
\int_{\{\operatorname{tr}h_j>R\}}|S_j|\,d\mu
&\le C R^{-(1-1/r)}.
\end{aligned}
\tag{HC12}
\]

Apply Young-measure convergence to a compactly supported truncation of \(A\mapsto\operatorname{adj}A\), then let \(R\to\infty\). Equation (HC12) proves

\[
S(x)=\int\operatorname{adj}A\,d\nu_x(A).
\tag{HC13}
\]

When \(B(x)\) has rank two, every \(A\) in this integral annihilates the same complex line. Its adjugate is therefore a nonnegative multiple of the projection onto that line. When \(B(x)\) has rank at most one, every such \(A\) has rank at most one and its adjugate vanishes. This proves (HC3).

The argument does not assert \(S=\operatorname{adj}B\). The first moment in (HC10) can lose concentration, and the scalar cofactor density in (HC13) can retain oscillation. Only the direction is identified here.

## Strong convergence of the direction

Since \(P\) is bounded and \(S_j\rightharpoonup\rho P\) in \(L^r\),

\[
\int_X\operatorname{tr}((I-P)S_j)\,d\mu\longrightarrow0.
\tag{HC14}
\]

Positivity and \(S_j\ge\rho_jP_j\) give

\[
\rho_j|P_j-P|_{\mathrm{HS}}^2
=2\rho_j\operatorname{tr}((I-P)P_j)
\le2\operatorname{tr}((I-P)S_j),
\tag{HC15}
\]

which proves the first assertion of (HC4). Also

\[
0\le\operatorname{tr}S_j-\rho_j
\le\operatorname{tr}((I-P)S_j).
\tag{HC16}
\]

For a positive Hermitian matrix, the off-diagonal blocks relative to \(P\) have norm bounded by a fixed multiple of

\[
\sqrt{\operatorname{tr}S_j\,
\operatorname{tr}((I-P)S_j)}.
\]

Cauchy–Schwarz and (HC14)–(HC16) imply \(S_j-\rho_jP\to0\) in \(L^1\). Interpolating with the uniform \(L^r\) bound proves the second assertion of (HC4). In particular \(\rho_j\rightharpoonup\rho\) in \(L^r\).

Closedness and the limiting class follow directly from \(d(\omega_j^2)=0\) and cohomology. The limiting trace mass is a fixed positive multiple of \(\alpha^2H\), so \(S\) is not the zero tensor.

## A fixed Hessian background

The numerical condition (HC5) already follows from the absence of a fully \(\alpha\)-null prime divisor. Indeed, the restriction of \(\alpha\) to the normalization of each prime divisor is a nonzero nef class, while the restriction of \(H\) is ample, so their intersection is strictly positive. Equivalently, on a resolution of the divisor, the pullback of \(H\) is nef and big; its intersection with a nonzero nef class cannot vanish by the surface Hodge index theorem. This does not require \(\alpha^2[D]>0\). In the narrower proportional-square situation where \(\alpha^2[D]=\kappa c_2(X)[D]>0\), the stronger inequality

\[
(\alpha H[D])^2\ge\alpha^2[D]\,H^2[D]>0.
\tag{HC17}
\]

gives the same conclusion directly.

Since also \(\alpha^2H>0\) and \(\alpha H^2>0\), [Fu–Zhang–Zhang, *A Numerical Criterion for the 2-Hessian Equation on Compact Kähler Manifolds*, Theorem 1.5](https://arxiv.org/html/2607.11296v1#S1.Thmtheorem5) supplies a smooth closed representative \(\chi\in\alpha\) which is strictly \(\Gamma_2\)-admissible relative to \(\omega_0\). Thus

\[
\chi\wedge\omega_0^2>0,
\qquad
\chi^2\wedge\omega_0>0.
\tag{HC18}
\]

This is weaker than semipositivity of \(\chi\). No smooth semipositive representative is being asserted.

Write

\[
\omega_j=\chi+t_j\omega_0+dd^c\varphi_j,
\qquad \sup_X\varphi_j=0.
\tag{HC19}
\]

Its complex 2-Hessian equation has right-hand side

\[
\omega_j^2\wedge\omega_0=f_j\omega_0^3,
\qquad f_j=\tfrac13\operatorname{tr}S_j.
\tag{HC20}
\]

The forms \(\chi+t\omega_0\), \(0\le t\le1\), range through a compact family strictly inside \(\Gamma_2\). For \(r>3/2\), [Pang–Sun–Wang–Zhou, *Degenerate Complex Hessian type equations on compact Hermitian manifolds and Applications*, Theorem 7.7](https://arxiv.org/html/2512.07084v1#S7.Thmtheorem7) bounds the oscillation of these solutions using \(\|f_j\|_{L^r}\). Its [Theorem 8.1](https://arxiv.org/html/2512.07084v1#S8.Thmtheorem1) gives, for a common strictly admissible background \(\chi_t\),

\[
\sup_X(v-u)\le C\|(v-u)_+\|_{L^1}^{\gamma},
\qquad \gamma>0,
\tag{HC21}
\]

when \(u\) has the bounded Hessian density and \(v\le0\) is another bounded admissible potential. Its constants depend on a positive number \(a\) with \(\chi_t-a\omega_0\in\Gamma_2\), upper smooth bounds for the backgrounds, and the stated density and potential bounds. These quantities can all be chosen uniformly here.

For completeness, the moving-background comparison can be made explicit. Choose \(a>0\) with \(\chi-a\omega_0\in\Gamma_2\). For \(s\ge t\), put

\[
\delta=\frac{s-t}{s+a}.
\]

If \(\varphi_s\) is the potential at parameter \(s\), then

\[
\chi+t\omega_0+dd^c[(1-\delta)\varphi_s]
=(1-\delta)\omega_s+\delta(\chi-a\omega_0)
\in\Gamma_2.
\tag{HC22}
\]

Conversely, \(\varphi_t\) is admissible for \(\chi+s\omega_0\), since adding \((s-t)\omega_0\) preserves positivity. Applying (HC21) in the two directions, and using the uniform \(L^\infty\) bound and \(\delta\le a^{-1}|s-t|\), gives

\[
\boxed{
\|\varphi_s-\varphi_t\|_{L^\infty}
\le C\bigl(\|\varphi_s-\varphi_t\|_{L^1}+|s-t|\bigr)^\gamma.
}
\tag{HC23}
\]

The normalized potentials form a uniformly quasi-plurisubharmonic family, so they have an \(L^1\)-convergent subsequence. Equation (HC23) upgrades that subsequence to uniform convergence. The limit is continuous. Local uniform convergence of the plurisubharmonic local potentials now gives convergence of all Bedford–Taylor powers. Since \(\int_X\omega_j^3=(\alpha+t_jH)^3\to0\), their positive limiting top-degree measure is zero. This proves (HC6).

This argument establishes the convergence needed for the square root, without asserting a spatial Hölder estimate. It also avoids importing the smooth semipositivity premise of [Scheffler's separate Hessian-ray estimate](https://arxiv.org/html/2610.15866v1#S2.SS2.SSS1), which is not a consequence of (HC18).

## An integrated Ricci-flat identity

Return to the actual compact Ricci-flat path and take \(\omega_0\) Ricci-flat. Put \(d_j=\det h_j\). Ricci-flatness and the fixed holomorphic volume form make \(d_j\) constant on \(X\), and \(d_j\asymp t_j\). Let \(A_j\) be the real symmetric tensor corresponding to the Hermitian tensor \(S_j\). Define

\[
L_j=d_j\Delta_{g_j},
\qquad
\Gamma_j(f,g)=A_j(df,dg).
\tag{HC24}
\]

The operator \(L_j\) is symmetric for the fixed measure \(\mu\). Kähler closedness, or equivalently the divergence-free cofactor identity, gives

\[
L_j f=\operatorname{tr}(A_j\nabla_0^2f).
\tag{HC25}
\]

There are no derivatives of \(A_j\) in the right side. The scaled Ricci-flat Bochner formula in real dimension six gives \(\Gamma_{2,j}(f)\ge(L_jf)^2/6\). Testing with any smooth \(\phi\ge0\) and integrating by parts twice yields

\[
\boxed{
\int_X\left[
\frac12\Gamma_j(f,f)L_j\phi
+(L_jf)\Gamma_j(f,\phi)
+\frac56\phi(L_jf)^2
\right]d\mu\ge0.
}
\tag{HC26}
\]

All coefficient dependence in (HC26) is quadratic in the cofactor. In particular, strong \(L^2\) convergence of \(S_j\) passes this inequality directly to the limit. No curvature tensor, inverse cofactor density, or derivative of a spectral projection occurs in this formulation.

For a local holomorphic function \(F\), take \(f=\operatorname{Re}F\) and support \(\phi\) in that coordinate neighborhood. Then \(L_jf=0\), so (HC26) reduces to the corresponding holomorphic-function Bochner inequality

\[
\int_X\Gamma_j(f,f)L_j\phi\,d\mu\ge0.
\tag{HC27}
\]

Thus that test is already included in (HC26). The Bochner formula for a local holomorphic 2-form involves \(\operatorname{adj}S_j\otimes S_j\), which has cubic cofactor growth. A bound in \(L^{2+\epsilon}\) alone does not control that expression.

## The scalar covariance defect

Assume now \(r>2\). By (HC4),

\[
S_j-\rho_jP\longrightarrow0\quad\text{in }L^2,
\]

and, after a further subsequence,

\[
\rho_j^2\rightharpoonup\vartheta\quad\text{in }L^{r/2},
\qquad
S_j\otimes S_j\rightharpoonup\vartheta P\otimes P.
\tag{HC28}
\]

To justify the second limit, use the strong convergence in \(L^{r'}\), where \(r'=r/(r-1)<r\), against the uniform \(L^r\) bound. Weak lower semicontinuity and positivity give

\[
\vartheta\ge\rho^2,
\qquad
\vartheta=0\quad\text{almost everywhere on }\{\rho=0\}.
\tag{HC29}
\]

For the second assertion, \(\int_{\{\rho=0\}}\rho_j\to0\); interpolation with the uniform \(L^r\) bound makes the squared integral there tend to zero.

Let \(P_{\mathbb R}\) be the real rank-two projection corresponding to \(P\), and abbreviate

\[
\Gamma_P(f,g)=P_{\mathbb R}(df,dg),
\qquad
L_Pf=\operatorname{tr}(P_{\mathbb R}\nabla_0^2f).
\]

Passing (HC26) to the limit gives exactly

\[
\int_X\vartheta\left[
\frac12\Gamma_P(f,f)L_P\phi
+(L_Pf)\Gamma_P(f,\phi)
+\frac56\phi(L_Pf)^2
\right]d\mu\ge0.
\tag{HC30}
\]

One cannot replace \(\vartheta\) by \(\rho^2\) from weak convergence alone. Nor should \(\sqrt\vartheta P\) be declared a closed cofactor current: closedness has only been proved for \(\rho P\). Equation (HC30) is an algebraic integrated inequality for the indicated coefficients, not an unproved symmetry assertion for a newly weighted generator.

There is a simple illustration of the remaining scalar freedom. On a complex three-torus with flat coordinates, choose \(0<b<1\) and set

\[
\beta_j=(1+b\cos(2\pi j\operatorname{Re}z_2))\,
i\,dz_2\wedge d\overline z_2
+i\,dz_3\wedge d\overline z_3.
\tag{HC31}
\]

These are smooth closed semipositive forms of rank two in a fixed class, with uniformly convergent potentials. Their cofactors are \(\rho_jP\), where \(P\) is the fixed \(z_1\)-direction and \(\rho_j=1+b\cos(2\pi j\operatorname{Re}z_2)\). Thus \(\rho_j\rightharpoonup1\) but \(\rho_j^2\rightharpoonup1+b^2/2\). The degenerate generators \(\rho_j\Delta_{z_1}\) have flat leaf metrics and satisfy the leafwise Bochner inequality. This example is not the compact positive Ricci-flat path under investigation. It shows that closedness, a retained Kähler root and the surviving degenerate Bochner inequality do not by themselves identify the scalar second moment.

## Consequence for the residual

The direct target can now be stated without a high metric-trace moment. If the prime-free proportional-square residual satisfies

\[
\sup_{0<t\le1}\|\operatorname{adj}(g_0^{-1}g_t)\|_{L^{2+\epsilon}}<\infty,
\tag{HC32}
\]

then a subsequence produces a nonzero positive closed rank-one \(L^{2+\epsilon}\) cofactor current in \(\alpha^2/2\). Its direction converges strongly in cofactor weight, is the kernel of the absolutely continuous rank-two part of a positive current \(\beta\in\alpha\), and the current is actually \(\beta^2/2\) with continuous local potentials. The integrated Ricci-flat information (HC30) is retained as well.

If this direction has a global meromorphic continuation, the [cofactor entropy theorem](general-cofactor-global-extension.md#result) gives zero determinant degree. The established determinant Chern gap then contradicts the residual hypotheses.

Two substantive steps remain: proving (HC32) from the actual Ricci-flat path, and promoting the measurable direction to a global meromorphic line. The new compactness result removes the high trace moment from current and direction extraction; it does not establish holomorphic transverse variation. The smooth twistor example is outside the Calabi–Yau setting and has no compatible local Kähler root, so it does not refute this strengthened residual target. Conversely, the continuous-potential root obtained here is still far below the regularity required by the classical smooth Monge–Ampère foliation theorem. No unconditional selector or deformation-finiteness theorem follows yet.

Continuation on 2026-10-27: [the root-foliation theorem](general-calabi-yau-root-foliation.md) shows that a smooth rank-one cofactor with a continuous-potential square root and the retained almost-everywhere rank condition has locally holomorphic direction once its canonical leaf metric is flat; compactness supplies completeness and flatness on the nonzero locus. Smoothness of the root is unnecessary. [The Ricci-flat Schur identity](general-ricci-flat-cofactor-rigidity.md) uses the actual normalized Chern-null curvature bound and proves local holomorphicity under C¹ cofactor convergence. The unresolved nonnegative transverse derivative defect, regularity upgrade and global extension are explicit there; an L^(2+ε) bound alone has not supplied them.

Continuation on 2026-10-27, thirty-seventh batch: The [energy-defect theorem](general-cofactor-energy-defect.md) now proves quantitative weighted twist and Fisher vanishing under the same direct cofactor L^r hypothesis with r>2. It removes the derivative defect as a separate uncontrolled term, while preserving the distinction between intrinsic weighted estimates and fixed-background holomorphic compactness.
