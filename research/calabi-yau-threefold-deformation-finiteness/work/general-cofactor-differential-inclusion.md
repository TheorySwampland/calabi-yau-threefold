# Closed-root concentration and weak holomorphicity

Date: 2026-10-27. Status: the singular polar of the closed root, a classical interface rigidity lemma, and two exact local models are established below. They identify which differential information the Fisher estimate supplies and which it does not. No fixed-background weak holomorphic-line theorem is proved; independent mathematical review remains pending.

This continues the intrinsic energy estimate in [the energy-defect note](general-cofactor-energy-defect.md). Global continuation is a separate problem and is not considered here.

## The differential inclusion

Retain the notation of that note. On a holomorphic volume coordinate ball with coordinates \((z,w_1,w_2)\),

\[
G_t=g_t|_{\ker dz},\quad
\sigma_t=\det G_t,\quad
q_t=d_t/\sigma_t,\quad
\mathcal R_t=d_tG_t^{-1},
\tag{DI1}
\]

and \(v_t\) is the \(g_t\)-normal vector to \(\ker dz\), normalized by \(dz(v_t)=1\). Its transverse antiholomorphic derivative is \(B_t=\overline\partial_Ev_t\). The available estimate is

\[
\int_K\sigma_t^{2+\eta}
\left(|B_t|_{G_t}^2+\eta\mathcal F_t\right)d\mu
\le C_{K,\eta}d_t^a,
\qquad
\mathcal F_t=\sigma_t^{-3}
\mathcal R_t(\partial_E\sigma_t,\overline\partial_E\sigma_t),
\tag{DI2}
\]

after enlarging the constant for small \(d_t\), with \(a=1-\eta/(r-2)\in(1/2,1)\). The full intrinsic antiholomorphic derivative obeys the analogous estimate. The root has bounded trace mass, the cofactors have a uniform \(L^r\) bound for \(r>2\), and the root potentials converge uniformly.

Kähler closedness supplies more than positivity of \(G_t\). In a unitary frame diagonalizing \(G_t\), with eigenvalues \(\lambda_1,\lambda_2\), symmetry of the complex second fundamental form gives

\[
\lambda_i(B_t)^i_{\overline j}
=\lambda_j(B_t)^j_{\overline i}.
\tag{DI3}
\]

Consequently

\[
|B_t|_{G_t}^2
=\sum_{i,j}\frac{\lambda_i}{\lambda_j}
|(B_t)^i_{\overline j}|^2
=\sum_{i,j}(B_t)^i_{\overline j}
\overline{(B_t)^j_{\overline i}}
=\operatorname{tr}(B_t\overline B_t).
\tag{DI4}
\]

The last expression is invariant under complex changes of frame for the antilinear endomorphism \(B_t\). It is nonnegative on the constrained matrices in (DI3), but is not a coercive quadratic form on arbitrary coefficient matrices.

Indeed, for \(M\to\infty\),

\[
G_M=
\begin{pmatrix}M&0\\0&M^{-1}\end{pmatrix},
\qquad
B_M=
\begin{pmatrix}0&M^{-2}\\1&0\end{pmatrix},
\tag{DI5}
\]

satisfy (DI3), \(\det G_M=1\), and

\[
|B_M|_{G_M}^2=2M^{-2}\longrightarrow0,
\qquad
B_M\longrightarrow
\begin{pmatrix}0&0\\1&0\end{pmatrix}\ne0.
\tag{DI6}
\]

Thus a nonzero nilpotent antilinear coefficient is a precise possible limit of the noncoercive algebraic constraint. A fixed positive limiting metric would exclude it. The issue is whether the closed root and its bounded mass exclude concentration of this mode without assuming such metric convergence.

## The singular polar of the root

There is a rigorous measure-level constraint. In holomorphic coordinates let \(V=\Lambda_{\mathbf R}^{1,1}\), and regard the exterior derivative as a constant-coefficient first-order operator on \(V\)-valued measures. Its wave cone is

\[
\Lambda_d
=\left\{c\,i\,\xi^{1,0}\wedge\overline{\xi^{1,0}}:
c\in\mathbf R,\ \xi\in(\mathbf R^6)^*\right\}.
\tag{DI7}
\]

To see this, \(\xi\wedge H=0\) first gives \(H=\xi\wedge\theta\). The condition that \(H\) has real type \((1,1)\) then forces \(\theta\) modulo \(\xi\) to be a multiple of \(J\xi\). The kernel of the symbol has real dimension one for every \(\xi\ne0\), so the restricted operator also has constant rank.

[De Philippis–Rindler, Theorem 1.1](https://arxiv.org/pdf/1601.06543#page=1) applies to the closed positive root \(\beta\). Therefore the polar of its singular part has complex rank one at \(|\beta|_{\mathrm s}\)-almost every point. Positivity fixes the positive sign in (DI7). This describes the matrix direction of singular root mass; it does not assert that the singular support is a hypersurface or that the kernel has a distributional derivative which is a measure.

The recent [Scalabrino preprint, Proposition 11.4](https://arxiv.org/pdf/2610.22560#page=43), gives a compatible concentration statement. Use the coercive convex gauge \(G(H)=\sum_i|\lambda_i(H)|\) on all Hermitian matrices. On positive matrices it is exactly the trace, whose mass converges. The rank-one positive polars are exposed points of its unit ball, so singular concentration angles are elementary.

In this application the last conclusion already has an elementary proof. If a probability measure on positive trace-one matrices has barycenter \(P\), a rank-one projection, then testing against \(I-P\) shows that every matrix in its support has range in \(\operatorname{im}P\); trace one then makes that matrix equal to \(P\). The new preprint does not give an additional estimate for derivatives of the cofactor direction here. Its conclusion concerns root values at the singular part of the root measure.

## A classical interface cannot change the direction

The following statement addresses a definite concentration mechanism.

Let \(H=\{r=0\}\) be a smooth real hypersurface, \(dr\ne0\), and let \(u\) be continuous and plurisubharmonic, with \(C^2\) one-sided extensions \(u_+\) and \(u_-\). Write \(\beta=dd^cu\), with \(dd^c=i\partial\overline\partial\), and assume \(\beta^3=0\). At any interface point where both one-sided Levi forms have rank two, their kernel lines coincide. If moreover \(\beta^2\) is absolutely continuous, the normal first-derivative jump vanishes at every interface point where either one-sided Levi form has rank at least two.

Here is a proof which also accounts for curvature of the real hypersurface. Continuity gives

\[
du_+-du_-=h\,dr\quad\text{on }H,
\qquad h\ge0,
\tag{DI8}
\]

where positivity of the singular part of \(\beta\) gives the sign. Put \(N=dr\wedge d^cr=i\partial r\wedge\overline\partial r\).

First suppose \(h>0\). Locally \(u=\max(u_+,u_-)\) for smooth extensions of the branches, and \(f=u_+-u_-\) has \(df=h\,dr\) on \(H\). The two-branch maximum formula gives the singular term

\[
(\beta^k)_{\mathrm s}
=h\,\delta(r)N\wedge
\sum_{j=0}^{k-1}\beta_+^j\wedge\beta_-^{k-1-j}.
\tag{DI9}
\]

For this formula, see [Bedford–Ma‘u, Theorem 1](https://arxiv.org/pdf/math/0607609#page=2). It can also be read directly from the regularization
\(u_-+\chi_\varepsilon(f)\): its Hessian is
\((1-s)\beta_-+s\beta_++\chi_\varepsilon''(f)\,df\wedge d^cf\), where \(s=\chi_\varepsilon'(f)\). Integrating the term containing \(\chi_\varepsilon''\) over \(s\in[0,1]\) gives (DI9). Adding a common large smooth strictly psh function permits the use of smooth extensions which are not themselves psh; polynomial expansion removes this addition. Approximation in \(C^2\) gives the stated regularity.

Let \(E=T^{1,0}H=\ker\partial r\), and let \(G_\pm=\beta_\pm|_E\). These are positive semidefinite two-dimensional Hermitian forms. For a curved hypersurface \(G_+\) and \(G_-\) need not be equal; (DI9) avoids assuming that equality.

The vanishing of the \(k=3\) expression gives

\[
G_+^2+G_+\wedge G_-+G_-^2=0.
\tag{DI10}
\]

Every summand is nonnegative. If \(\beta_\pm\) have rank two, each \(G_\pm\) has rank at least one; (DI10) then makes them rank one with the same kernel. Positivity implies that a vector in \(\ker G_\pm\subset E\) is also in \(\ker\beta_\pm\). Both latter kernels are lines, so they agree.

Under the stronger assumption that \(\beta^2\) is absolutely continuous, its singular term gives

\[
G_++G_-=0.
\tag{DI11}
\]

Thus \(G_+=G_-=0\), and positivity makes each full one-sided Levi form have rank at most one. This contradicts a nonzero rank-two trace and proves the asserted absence of a positive gradient jump there.

Finally suppose \(h=0\) at the point. Since \(h\ge0\), its tangential derivative vanishes there. The second jet of \(u_+-u_-\) is consequently a multiple of \(dr\otimes dr\), and

\[
\beta_+-\beta_-=cN
\tag{DI12}
\]

for some real \(c\). If \(c\ge0\), positivity gives
\(\ker\beta_+=\ker\beta_-\cap\ker N\); if \(c<0\), interchange the signs. Equal rank two makes the two kernels equal.

This proves an interface theorem, not a structure theorem for an arbitrary continuous-potential root. The actual hypotheses supply neither piecewise \(C^2\) traces nor a measure bound for the projective derivative. A general singular or diffuse concentration defect cannot yet be reduced to (DI9).

## A Ricci-flat realization of the nilpotent mode

The algebraic degeneration (DI5) can be realized by exact local Ricci-flat metrics. This model fails the root mass and potential bounds, so it is not a counterexample to the actual path.

Fix a bounded polydisk, let \(\varepsilon\downarrow0\), and put

\[
D_\varepsilon=1-\varepsilon^2|z|^2,
\qquad
u_\varepsilon=
\frac{\varepsilon^{-1}|w_1|^2+\varepsilon|w_2|^2
-\varepsilon(\overline z w_1w_2+z\overline w_1\overline w_2)}
{D_\varepsilon}.
\tag{DI13}
\]

For \(D_\varepsilon>0\), the form \(dd^cu_\varepsilon\) is positive semidefinite of rank two. Define

\[
\omega_\varepsilon
=dd^cu_\varepsilon
+\varepsilon^2D_\varepsilon^2\,i\,dz\wedge d\overline z.
\tag{DI14}
\]

The added form is closed and positive. Its potential is
\(\varepsilon^2(|z|^2-\frac{\varepsilon^2}{2}|z|^4+\frac{\varepsilon^4}{9}|z|^6)\).
Direct differentiation gives

\[
G_\varepsilon
=D_\varepsilon^{-1}
\begin{pmatrix}\varepsilon^{-1}&0\\0&\varepsilon\end{pmatrix},
\quad
\sigma_\varepsilon=D_\varepsilon^{-2},
\quad
\det g_\varepsilon=\varepsilon^2.
\tag{DI15}
\]

Thus the metric is Ricci-flat. Its normalized normal vector is

\[
v_\varepsilon=\partial_z+
\frac{\varepsilon^2(\overline w_2-\overline z w_1)}{D_\varepsilon}\partial_{w_1}
+\frac{\overline w_1-\varepsilon^2\overline z w_2}{D_\varepsilon}\partial_{w_2}.
\tag{DI16}
\]

The transverse twist and Fisher terms are

\[
B_\varepsilon=D_\varepsilon^{-1}
\begin{pmatrix}0&\varepsilon^2\\1&0\end{pmatrix},
\qquad
|B_\varepsilon|_{G_\varepsilon}^2
=\frac{2\varepsilon^2}{D_\varepsilon^2},
\qquad
\mathcal F_\varepsilon=0.
\tag{DI17}
\]

In particular, the intrinsic antiholomorphic energy tends to zero on every fixed compact subset.

The curvature also remains uniformly bounded on such subsets. Let \(g_*\) be the metric (DI14) with \(\varepsilon=1\), in coordinates \((Z,W_1,W_2)\). Then

\[
g_\varepsilon=F_\varepsilon^*g_*,
\qquad
F_\varepsilon(z,w_1,w_2)
=(\varepsilon z,\varepsilon^{-1/2}w_1,\varepsilon^{1/2}w_2).
\tag{DI18}
\]

The fixed metric \(g_*\) is invariant under the holomorphic maps

\[
(W_1,W_2)\longmapsto
(W_1+c_1+Z\overline c_2,\ W_2+c_2+Z\overline c_1).
\tag{DI19}
\]

Indeed, in the real transverse coordinates
\(b_1=(W_1-Z\overline W_2)/(1-|Z|^2)\),
\(b_2=(W_2-Z\overline W_1)/(1-|Z|^2)\),
the rank-two root is \(i\sum db_a\wedge d\overline b_a\), and (DI19) translates \(b\) by \(c\). Every point can be moved to \(W=0\) without changing \(Z\). Curvature is therefore uniformly bounded for \(|Z|\le1/2\), independently of \(W\), which proves the assertion for (DI18).

Nevertheless the cofactors converge smoothly to a nonholomorphic line:

\[
\begin{aligned}
S_\varepsilon
&=\sigma_\varepsilon v_\varepsilon\otimes\overline v_\varepsilon
+\mathcal R_\varepsilon,\\
\mathcal R_\varepsilon
&=D_\varepsilon
\begin{pmatrix}\varepsilon^3&0\\0&\varepsilon\end{pmatrix}
\quad\text{on }E^*,\\
S_\varepsilon&\longrightarrow v_0\otimes\overline v_0,
\qquad
v_0=\partial_z+\overline w_1\partial_{w_2}.
\end{aligned}
\tag{DI20}
\]

The derivative \(\partial_{\overline w_1}v_0=\partial_{w_2}\) is not parallel to \(v_0\). The missing actual input is explicit:

\[
\operatorname{tr}_{g_0}g_\varepsilon
\ge \varepsilon^{-1}D_\varepsilon^{-1}.
\tag{DI21}
\]

The root trace mass diverges on every fixed open set, and the displayed root potentials are unbounded there. No pluriharmonic normalization can create uniformly bounded local potentials on a smaller fixed ball: their Laplacian masses already diverge, whereas bounded psh potentials have bounded interior Laplacian mass.

Thus closedness, constant determinant, a strong cofactor bound, bounded normalized curvature, and Fisher/twist vanishing do not themselves exclude the nilpotent mode. Bounded root mass or its potential consequence must enter the proposed weak-selection argument essentially.

## What a determinant cutoff controls

For a smooth cutoff \(\chi_\delta\) supported in a determinant transition region \(\delta\le\sigma_t\le2\delta\), with \(|\chi_\delta'|\le C/\delta\), (DI2) gives

\[
\int_K
\mathcal R_t(\partial_E\chi_\delta(\sigma_t),
\overline\partial_E\chi_\delta(\sigma_t))\,d\mu
\le C_\delta d_t^a,
\qquad
C_\delta\le C\delta^{-1-\eta}.
\tag{DI22}
\]

Since \(\operatorname{tr}\mathcal R_t=d_t\operatorname{tr}G_t/\sigma_t\), the root trace bound also gives the transverse flux estimate

\[
\|\mathcal R_t\,\partial_E\chi_\delta(\sigma_t)\|_{L^1(K)}
\le C d_t^{(1+a)/2}\delta^{-(2+\eta)/2}.
\tag{DI23}
\]

These are useful quantitative consequences. They do not control the full cofactor flux \(S_t\,d\chi_\delta(\sigma_t)\), which has an additional leaf component.

An exact flat example demonstrates the distinction while preserving the bounded root mass and potential inputs. Put

\[
W_a=e^z w_a,\qquad
\beta=i\sum_{a=1}^2dW_a\wedge d\overline W_a,
\qquad
\omega_t=\beta+d_t e^{-4\operatorname{Re}z}\,
i\,dz\wedge d\overline z.
\tag{DI24}
\]

The holomorphic map
\(Z_t=-\frac{\sqrt{d_t}}2e^{-2z}\), \(W_a=e^zw_a\)
has constant Jacobian determinant \(\sqrt{d_t}\), and \(\omega_t\) is its pullback of the flat metric. Thus \(\det g_t=d_t\) and the curvature is zero. Also

\[
\sigma=e^{4\operatorname{Re}z},
\qquad
v=\partial_z-w_1\partial_{w_1}-w_2\partial_{w_2},
\qquad
B=\mathcal F=0.
\tag{DI25}
\]

The cofactors converge smoothly and all local trace and potential bounds hold. But for a nonconstant cutoff meeting this range,

\[
d\!\left(\chi_\delta(\sigma)\,\frac{\beta^2}{2}\right)
=d\chi_\delta(\sigma)\wedge\frac{\beta^2}{2}
\ne0
\tag{DI26}
\]

on a suitable open set, independently of \(t\). Hence Fisher control alone cannot justify a full current-boundary estimate for determinant truncation.

This does not obstruct the algebraic cancellation
\((\chi V)\wedge\overline\partial(\chi V)
=\chi^2 V\wedge\overline\partial V\).
A scalar cutoff derivative is parallel to the vector and disappears from the projective defect. The point is that this cancellation must be retained explicitly; it cannot be replaced by a nonexistent estimate for the full cutoff-current boundary.

## The unresolved weak passage

The closed-root constraint now supplies a definite singular-polar theorem and excludes classical interface changes of a nonzero rank-two kernel. The nilpotent model shows exactly why the bounded root mass cannot be omitted. The cutoff calculation isolates the transverse flux that Fisher control actually makes small.

The remaining issue is still a concentration statement for derivatives. Neither the singular-polar theorem nor elementary concentration of root values gives a Radon-measure bound for the projective derivative, continuity of the necessary root–derivative pairing, or a reduction of arbitrary concentration to the classical interface case. No such product is assumed to exist here merely because the root has a Bedford–Taylor square.

A successful weak lemma must use bounded root mass and closedness to exclude the nilpotent derivative defect through the high-condition-number set, while retaining the scalar cancellation in the projective equation. The current estimates do not yet provide that lemma.

## Further consequence in the thirty-ninth batch

Date: 2026-10-27. The [finite-root shear theorem](general-cofactor-root-compensation.md) now excludes the displayed continuous nilpotent shear on the active open set when its direction is independent of the two leaf variables and admits the specified continuous-potential finite positive closed root. Partial convolution turns finite root mass into L² mixed coefficients, and the weak closedness identities force holomorphicity. The full root-annihilation passage and an additional inverse-coefficient removability criterion are recorded explicitly. This does not settle a general measurable direction, remove every zero-coefficient set, or construct a nonzero finite cofactor part.
