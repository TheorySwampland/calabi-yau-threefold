# Radial coercivity and supported local correction

Date: 2026-11-01. Status: a compact-test estimate from the produced radial weight, an exact description of its mixed solution, and a stronger correction theorem for compactly supported errors in the original compact strict Calabi–Yau sequence. New deductions await independent review. No full local Neumann estimate or holomorphic coordinate production is claimed.

## Result

The [radial Poisson construction](metric-radial-poisson-weight.md) produces smooth weights \(\varphi_i\) on GH-conical Ricci-flat threefold balls with

\[
i\partial\bar\partial\varphi_i=\omega_i+e_i,
\qquad \|e_i\|_{L^3}\longrightarrow0.
\tag{1}
\]

Spinor Bochner and scalar Sobolev estimates absorb this error on compactly supported forms, in both degrees one and two. The resulting coercivity gives a mixed equation by Hahn–Banach. For closed data its extra component is an interior harmonic residual; compact support of the data does not by itself remove that component.

There is a separate positive conclusion in the actual compact strict CY setting. A closed error supported compactly inside a local ball can be extended by zero and solved globally using \(H^{0,1}=0\). Scalar Sobolev–Poincaré gives a uniform estimate at the local rescaled radius, and a local iteration gives uniform smallness of the correction when the rescaled data are small. This needs neither the radial weight nor a one-form spectral gap.

For a general local approximate coordinate, its error need not have the required compact support. Cutting off the coordinate introduces an additional term that is not controlled by its original \(\bar\partial\)-defect. That extension problem remains explicit below.

## The compact-test estimate

Let \(D\) be an open subset of a smooth Ricci-flat Kähler threefold. Assume the scalar inequality

\[
\|f\|_3^2\le S\bigl(\|df\|_2^2+\|f\|_2^2\bigr),
\qquad f\in C_c^\infty(D),
\tag{2}
\]

with a prescribed constant \(S\). The noncollapsed balls in the companion note have such a uniform constant. Let \(\varphi\) be real and smooth, and put

\[
e=i\partial\bar\partial\varphi-\omega,
\qquad \varepsilon=\|e\|_{L^3(D)}.
\tag{3}
\]

The norm of \(e\) is taken relative to \(\omega\). Fix \(a\ge1\), set \(\psi=a\varphi\), and let \(\delta_\psi\) denote the formal weighted adjoint of \(\bar\partial\). Define

\[
|v|_a=e^{-\psi/2}|v|_\omega,
\qquad
\|v\|_{p,a}=\biggl(\int_D|v|_a^p\,dV_\omega\biggr)^{1/p},
\]

and

\[
Q_{q,a}(v)=\|\bar\partial v\|_{2,a}^2+
\|\delta_\psi v\|_{2,a}^2.
\tag{4}
\]

Thus \(p=2\) uses the usual density \(e^{-\psi}dV_\omega\); for other exponents the definition is the norm of the pointwise bundle length, which is what the scalar Sobolev inequality controls.

**Proposition 1.** There are constants \(\varepsilon_0,c,C>0\), depending only on \(S\) and the dimension, such that

\[
a\varepsilon\le\varepsilon_0
\tag{5}
\]

implies, for \(q=1,2\) and every \(v\in C_c^\infty(D,\Lambda^{0,q})\),

\[
Q_{q,a}(v)\ge ca\|v\|_{2,a}^2,
\qquad
\|v\|_{3,a}^2\le C Q_{q,a}(v).
\tag{6}
\]

For every fixed \(a\), the produced sequence (1) satisfies (5) eventually. No estimate uniform for arbitrarily increasing \(a\) at a fixed nonzero \(\varepsilon\) is inferred.

**Proof.** Regard the weight as the Hermitian metric on a trivial holomorphic line bundle. Let \(\nabla_a\) be the induced unitary connection on its Dolbeault spinor bundle. Its twisting curvature is \(a(\omega+e)\). Since the metric is Ricci-flat, the untwisted scalar-curvature and canonical-curvature terms vanish. The twisted Lichnerowicz identity and the algebraic curvature bound give

\[
\|\nabla_a v\|_{2,a}^2
\le 2Q_{q,a}(v)+C_0a\|v\|_{2,a}^2
+C_0a\int_D|e|\,|v|_a^2\,dV_\omega.
\tag{7}
\]

This is the same spinor identity used in [the global section correction](metric-holomorphic-selector.md#a-bundle-gap-from-positivity-on-a-large-core); its ordinary reference is [Melrose, *The Atiyah–Patodi–Singer Index Theorem*, Proposition 8.27](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/melrose.pdf). Here all forms have compact support, so no boundary term is being discarded.

Kato, (2), and Hölder imply

\[
\begin{split}
\|v\|_{3,a}^2
&\le S\bigl(\|\nabla_a v\|_{2,a}^2+\|v\|_{2,a}^2\bigr)\\
&\le C_1\bigl(Q_{q,a}(v)+a\|v\|_{2,a}^2\bigr)
+C_1a\varepsilon\|v\|_{3,a}^2.
\end{split}
\tag{8}
\]

The first choice of \(\varepsilon_0\) absorbs the last term and yields

\[
\|v\|_{3,a}^2
\le C_2\bigl(Q_{q,a}(v)+a\|v\|_{2,a}^2\bigr).
\tag{9}
\]

A local unit parallel canonical form identifies scalar \((0,q)\)-forms with weighted \((3,q)\)-forms. The identity is intrinsic because the canonical connection is flat. Equivalently one can use the inverse canonical bundle, whose curvature is zero. The Bochner–Kodaira–Nakano identity now gives

\[
Q_{q,a}(v)
\ge qa\|v\|_{2,a}^2
-C_3a\int_D|e|\,|v|_a^2\,dV_\omega.
\tag{10}
\]

The curvature operator in degree \((3,q)\) has the sums of \(q\) Levi eigenvalues; see [Demailly, *Analytic Methods in Algebraic Geometry*, (4.6)–(4.8)](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/analmeth_book.pdf). Combining (9) and (10),

\[
\bigl(1+C_4a\varepsilon\bigr)Q_{q,a}(v)
\ge a\bigl(q-C_4a\varepsilon\bigr)\|v\|_{2,a}^2.
\tag{11}
\]

A smaller \(\varepsilon_0\), common to \(q=1,2\), proves the first estimate in (6). Substitute it in (9) for the second. ∎

The estimate extends to the closure of compact tests in the joint norm \(\|v\|_{2,a}^2+Q_{q,a}(v)\). This is the specified operator domain of Proposition 1. On a smooth boundary it has full zero trace; it is not the maximal Dolbeault complex with its Neumann adjoint.

## The interior estimate retains a collar term

Let \(D_0\Subset D_1\Subset D\), and choose a real cutoff \(\chi\in C_c^\infty(D_1)\), equal to one on \(D_0\), with \(|d\chi|\le L\). For any form \(v\) whose distributional \(\bar\partial v\) and formal \(\delta_\psi v\) are locally \(L^2\), interior elliptic regularity and approximation permit applying (6) to \(\chi v\). The two first-order Leibniz rules give

\[
\|v\|_{L^2_a(D_0)}^2
\le\frac C a\left(
\|\bar\partial v\|_{L^2_a(D_1)}^2+
\|\delta_\psi v\|_{L^2_a(D_1)}^2
+L^2\|v\|_{L^2_a(\operatorname{supp}d\chi)}^2
\right).
\tag{12}
\]

In particular, this applies after an interior cutoff to a form in the full Neumann graph domain, if that domain is defined on a chosen outer domain. Formula (12) controls its interior mass, but leaves its mass in the outer collar. It cannot rule out boundary concentration by itself.

## The mixed Hahn–Banach solution

**Proposition 2.** Under (5), every \(\alpha\in L^2_{0,1}(D,e^{-\psi}dV_\omega)\) admits \(u\in L^2_{0,0}\) and \(\eta\in L^2_{0,2}\), with the same weight, such that

\[
\bar\partial u+\delta_\psi\eta=\alpha
\quad\text{in distributions},
\qquad
\|u\|_{2,a}^2+\|\eta\|_{2,a}^2
\le\frac C a\|\alpha\|_{2,a}^2.
\tag{13}
\]

If \(\bar\partial\alpha=0\), the residual

\[
h=\delta_\psi\eta=\alpha-\bar\partial u
\tag{14}
\]

is smooth in the interior and satisfies

\[
\bar\partial h=0,
\qquad \delta_\psi h=0,
\qquad \Box_\psi h=0.
\tag{15}
\]

For the cutoff in (12), it has the further interior bound

\[
\|h\|_{L^2_a(D_0)}
\le2\bigl\||d\chi|\eta\bigr\|_{2,a}
\le\frac{CL}{\sqrt a}\|\alpha\|_{2,a}.
\tag{16}
\]

**Proof.** On compact degree-one tests define

\[
Av=(\delta_\psi v,\bar\partial v).
\]

Proposition 1 makes the functional \(Av\mapsto\langle\alpha,v\rangle_\psi\) well-defined and bounded by \(C a^{-1/2}\|\alpha\|_{2,a}\). Hahn–Banach and Riesz produce a pair \((u,\eta)\) with that norm bound. Testing against all compact \(v\) gives (13).

For closed \(\alpha\), applying \(\bar\partial\) to (14) gives the first equation in (15). The identity \(\delta_\psi^2=0\) gives the second. These identities are valid distributionally. The weighted Dolbeault Laplacian is elliptic with smooth coefficients on the smooth domain \(D\), so \(h\) is smooth locally, even if its initial expression (14) was only a distribution.

There is a direct estimate of this particular residual using \(\eta\), without a bound for derivatives of the coefficients. The compact test \(\chi^2h\) is legitimate, and weighted adjointness gives

\[
\begin{split}
\|\chi h\|_{2,a}^2
&=\langle\delta_\psi\eta,\chi^2h\rangle_\psi\\
&=\langle\eta,\bar\partial(\chi^2h)\rangle_\psi\\
&=2\langle\eta,\chi\bar\partial\chi\wedge h\rangle_\psi\\
&\le2\bigl\||d\chi|\eta\bigr\|_{2,a}\,\|\chi h\|_{2,a}.
\end{split}
\tag{17}
\]

Here the third equality uses \(\bar\partial h=0\). Division, followed by (13), proves (16). ∎

This is a controlled approximate scalar correction on a smaller domain. The residual need not vanish. Estimate (16) loses distance to the outer boundary; it supplies no contraction on the whole original domain and no convergent repeated correction on a fixed inner domain without additional extension estimates. Increasing \(a\) indefinitely also violates (5) for a fixed nonzero Levi error.

Compact support of \(\alpha\) alone does not remove this issue. The retained [flat torus minus a ball example](metric-local-neumann.md#compact-tests-do-not-suffice) has compact-test coercivity and a smooth compactly supported closed datum with no scalar primitive. It isolates the operator inference, rather than serving as a counterexample to the present GH-conical or strict CY hypotheses. No new claim about that example is required here.

## The exact scalar criterion

For specified data \(\alpha\), a scalar solution with \(\|u\|_{2,a}\le M\) exists if and only if

\[
|\langle\alpha,v\rangle_\psi|
\le M\|\delta_\psi v\|_{2,a}
\quad\text{for every }v\in C_c^\infty(D,\Lambda^{0,1}).
\tag{18}
\]

Necessity is distributional adjointness. Conversely the functional \(\delta_\psi v\mapsto\langle\alpha,v\rangle_\psi\) is well-defined by (18); extend it and apply Riesz. This gives \(\bar\partial u=\alpha\) against all compact tests.

The distinction from (6) is the absence of \(\|\bar\partial v\|\) on the right. It cannot be omitted merely because \(\alpha\) is closed.

More explicitly, let \(T=\bar\partial_{\max}\) on scalar functions. Compact tests are a core for its adjoint \(T^*\) in the **single-adjoint graph norm**: this is the minimal closure of the formal operator \(\delta_\psi\). On a smooth boundary it imposes only the complex-normal condition. Compact tests are generally not a core for the **joint** graph domain \(\operatorname{Dom}T^*\cap\operatorname{Dom}\bar\partial_{\max}\). The latter contains forms with nonzero tangential trace. Proposition 1 controls the compact-test closure in the joint norm, whereas (18) concerns only the single-adjoint norm.

For exact data one can formulate a smaller target than full degree-one coercivity. Put

\[
\mathcal E=\overline{\operatorname{ran}T}.
\]

A uniform estimate

\[
\|v\|_{2,a}\le C\|T^*v\|_{2,a},
\qquad v\in\mathcal E\cap\operatorname{Dom}T^*,
\tag{19}
\]

is equivalent to closed range of scalar \(T\). Orthogonal projection to \(\mathcal E\) preserves \(\operatorname{Dom}T^*\) and preserves \(T^*v\), because \(\mathcal E^\perp=\ker T^*\). It need not preserve the full zero trace of compact tests. Applying (6) after that projection would therefore be an unjustified domain change. Using the minimal Dolbeault complex for compactly supported data produces a relative boundary condition instead; its permitted complex-normal trace likewise need not vanish fully.

## A supported-error theorem on the compact strict CY sequence

The original compact geometry gives a better result for a genuine support condition. This argument is separate from Proposition 2.

**Theorem 3.** Let \((X_i,g_i)\) be smooth compact Ricci-flat Kähler threefolds with

\[
\operatorname{Vol}(X_i)=1,
\qquad\operatorname{diam}(X_i)\le D_* ,
\qquad H^{0,1}(X_i)=0.
\tag{20}
\]

Choose \(0<r_i\le1\), points \(p_i\), and a fixed \(A>0\). Let \(\alpha_i\) be an \(L^2\), distributionally closed \((0,1)\)-form defined near \(\overline{B(p_i,Ar_i)}\), whose support is compactly contained in that ball. Extend it by zero to \(X_i\). There is a unique mean-zero scalar solution

\[
\bar\partial u_i=\alpha_i,
\qquad\int_{X_i}u_i\,dV_{g_i}=0.
\tag{21}
\]

With \(\widehat g_i=r_i^{-2}g_i\), it satisfies, for each fixed \(R>0\),

\[
\|u_i\|_{L^2(B_{\widehat g_i}(p_i,R))}
\le C(D_*,R)\|\alpha_i\|_{L^2(X_i,\widehat g_i)}.
\tag{22}
\]

For \(s>6\), if the data also lie in \(L^s\) on the indicated ball, then

\[
\|u_i\|_{L^\infty(B_{\widehat g_i}(p_i,1))}
\le C(D_*,s)\left(
\|\alpha_i\|_{L^2(X_i,\widehat g_i)}
+\|\alpha_i\|_{L^s(B_{\widehat g_i}(p_i,2))}
\right).
\tag{23}
\]

In particular, uniformly bounded rescaled \(L^\infty\) data whose rescaled \(L^2\) norm tends to zero have corrections tending uniformly to zero on the rescaled unit ball.

**Proof.** The support condition makes zero extension closed; no boundary distribution is introduced. The vanishing in (20) gives (21) by compact Dolbeault theory. The scalar Kähler identity and the mean-zero normalization give

\[
\|du_i\|_2^2=2\|\bar\partial u_i\|_2^2
=2\|\alpha_i\|_2^2,
\qquad
\|u_i\|_3\le C(D_*)\|\alpha_i\|_2.
\tag{24}
\]

The second inequality is the uniform scalar Sobolev–Poincaré estimate from Ricci nonnegativity, volume one, and the diameter bound. These are the scalar estimates already used in [the form-correction note](metric-form-correction.md#a-dirac-estimate-for-the-solution-itself); no one-form spectral gap is involved.

By Hölder and the Bishop–Gromov volume upper bound,

\[
\|u_i\|_{L^2(B(p_i,Rr_i))}
\le\operatorname{Vol}(B(p_i,Rr_i))^{1/6}\|u_i\|_3
\le C(D_*,R)r_i\|\alpha_i\|_2.
\tag{25}
\]

The scaling factors in real dimension six are

\[
\|u_i\|_{L^2(\widehat g_i)}=r_i^{-3}\|u_i\|_{L^2(g_i)},
\qquad
\|\alpha_i\|_{L^2(\widehat g_i)}=r_i^{-2}\|\alpha_i\|_{L^2(g_i)}.
\tag{26}
\]

Thus (25) becomes (22), with exactly the required local scale.

For (23), work in \(\widehat g_i\). Local noncollapse and scalar Sobolev constants on fixed-radius balls are uniform under (20). The equation \(\bar\partial u_i=\alpha_i\) implies a scalar divergence-form Poisson equation for each real component of \(u_i\), with forcing vector bounded by a dimensional multiple of \(|\alpha_i|\). The local scalar iteration therefore gives

\[
\|u_i\|_{L^\infty(B_1)}
\le C(D_*,s)\bigl(
\|u_i\|_{L^2(B_2)}+\|\alpha_i\|_{L^s(B_2)}
\bigr),
\qquad s>6.
\tag{27}
\]

For clarity, this uses no derivative of \(\alpha_i\). With \(k=\|\alpha_i\|_{L^s(B_2)}\), \(B=(|u_i|^2+k^2)^{1/2}\), and an interior cutoff \(\zeta\), the scalar Dirac equation or the divergence-form equation gives

\[
\int|d(\zeta B^{p/2})|^2
\le Cp^2\left(
\int|d\zeta|^2B^p+
\int\zeta^2|\alpha_i|^2 B^{p-2}
\right),\qquad p\ge2.
\tag{28}
\]

Since \(s/2>3\), Hölder and interpolation absorb the forcing term in the six-dimensional Sobolev iteration on nested balls. This proves (27), exactly as in the localized version of the linked scalar/Dirac iteration. An arbitrary positive regularization handles \(k=0\). Apply (22) with \(R=2\) to obtain (23).

Finally, interpolation gives

\[
\|\alpha_i\|_s
\le\|\alpha_i\|_\infty^{1-2/s}\|\alpha_i\|_2^{2/s},
\tag{29}
\]

so the final assertion follows from (23). ∎

## What the supported estimate does and does not produce

If a local smooth function \(f_i\) is already holomorphic on an outer collar, its error \(\bar\partial f_i\) may satisfy Theorem 3's support condition. When its rescaled errors satisfy the smallness assumptions, \(f_i-u_i\) is an actual holomorphic function on the local domain and is uniformly close to \(f_i\) on the inner ball. Neither the collar nor such approximate functions have been produced here from singular-link GH geometry.

The support condition is stronger than smallness of \(\bar\partial f_i\) on a ball. A scalar cutoff gives

\[
\bar\partial(\chi_i f_i)
=\chi_i\bar\partial f_i+f_i\bar\partial\chi_i.
\tag{30}
\]

The second term may remain of order one at the rescaled radius. If \(\chi_i f_i\) is globally defined on the compact \(X_i\) and all of (30) is corrected globally, the resulting global holomorphic function is constant. This rules out using Theorem 3 to claim a coordinate merely by cutting off an arbitrary approximate coordinate.

A more general sufficient interface is a bounded closed extension: extend the small local error to a global closed form \(\beta_i\), agreeing with it on the inner ball, with a comparably small global rescaled \(L^2\) norm and the local \(L^s\) control needed for (23). Theorem 3's argument then applies to \(\beta_i\). Producing this extension is itself an unresolved operator problem; (30) does not provide it with the required bound.

The theorem is deliberately stated on the smooth approximants. Transplanting regular-supported data from the limit need not preserve exact closedness, so a passage-to-limit solvability assertion would require an additional closedness correction. None is presumed here.

For a bounded local weight, one may compare Theorem 3's estimates with weighted norms, but the comparison costs an exponential factor in the weight oscillation, such as \(e^{a\operatorname{osc}\varphi/2}\). This is not a uniform estimate for the nonconstant weights and growth conditions needed to construct peak functions. In particular it does not answer [Sun–Zhang's local Hörmander Question 5.1](https://arxiv.org/html/2610.29891v1#S5.SS1), despite that question being phrased using compactly supported forms.

Thus the produced radial weight gives genuine compact-test coercivity and the mixed local correction (13), while the compact strict CY ambient gives an exact scalar correction for the supported-error sector. General boundary-domain control, a suitable closed extension of arbitrary small local errors, and actual local holomorphic function production remain open.
