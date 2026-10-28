# A local potential beyond a smooth tangent link

Date: 2026-10-28. Status: primary-source extraction and a new consequence of an explicit metric construction; awaiting independent review. Earlier metric notes remain frozen.

## Result

The isolated Ricci-flat metrics constructed by Székelyhidi on

\[
V_p=\{z^p+x_1^2+x_2^2+x_3^2=0\}\subset\mathbf C^4,
\qquad p>4,
\tag{1}
\]

have an **actual bounded local Kähler potential**, although their metric tangent cone is \(\mathbf C\times(\mathbf C^2/\{\pm1\})\) and has singular link. The potential is explicit before the Monge–Ampère correction, and the constructed correction tends to zero. Thus the [bounded-potential obstruction](metric-isolated-potential.md) applies to a compact normalized limit with finitely many isolated ends carrying these actual model metrics, or their pullbacks and constant homotheties.

This is a strict extension of the [smooth-link criterion](metric-global-extraction.md#a-smooth-link-criterion). It does not infer the model metric from its tangent cone, or from the analytic equation (1) alone.

## The constructed potential

Use the setup of [Székelyhidi, *Degenerations of \(\mathbf C^n\) and Calabi–Yau metrics*, arXiv:1706.00357v2, Theorem 2 and §8](https://arxiv.org/pdf/1706.00357v2). Let \(V_0=f^{-1}(0)\subset\mathbf C^n\) be an isolated weighted hypersurface Calabi–Yau cone, with \(f\) of cone degree \(d\), and let \(p>d\). The metric is constructed on a punctured neighborhood in

\[
X_1=\{z^p+f(x)=0\}.
\]

Immediately before Proposition 26, §8 defines

\[
\begin{aligned}
\Psi(z,x)
={}&|z|^2+\gamma_1(R\rho^{-a})r^2\\
&+\gamma_2(R\rho^{-a})|z|^{2p/d}
\phi(z^{-p/d}\cdot x),
\qquad 1<a<p/d,
\end{aligned}
\tag{2}
\]

and sets \(\omega_0=i\partial\bar\partial\Psi\). Here \(\phi\) is the smoothing-model potential, \(r\) its cone-radius extension, \(R\) the ambient homogeneous radius, \(\rho^2=|z|^2+R^2\), and \(\gamma_1+\gamma_2=1\) are the specified cutoffs. The text gives \(\Psi\sim |z|^2+r^2\) at the origin. Proposition 26 makes \(\omega_0\) Kähler sufficiently near the puncture.

The final paragraphs of §8 solve the Calabi–Yau equation with

\[
\omega_{\mathrm{CY}}=\omega_0+i\partial\bar\partial u,
\qquad
u\in C^{2,\alpha}_{\delta,\tau},
\quad \delta>2p/d,
\quad \tau<0\text{ sufficiently near }0.
\tag{3}
\]

The same passage explicitly establishes

\[
\rho^\delta w^\tau\le C\rho^2w^2,
\qquad 0<w\le1,
\tag{4}
\]

and the resulting metric is uniformly equivalent to \(\omega_0\).

**Deduction.** The zeroth-order term of the weighted norm in (3), together with (4), gives \(|u|\le C\rho^2\). Since \(r\) and \(R\) are comparable homogeneous radii, (2) gives \(|\Psi|\le C\rho^2\) after shrinking. Therefore

\[
\boxed{\omega_{\mathrm{CY}}=i\partial\bar\partial\Phi,
\qquad \Phi=\Psi+u,
\qquad |\Phi|\le C\rho^2,}
\tag{5}
\]

on the **actual punctured neighborhood** in \(X_1\). Define \(\Phi(0)=0\); then \(\Phi\) is continuous and bounded. Its plurisubharmonic extension across the normal isolated point also follows from the removable-singularity theorem for locally bounded psh functions, but the metric cutoff argument only needs the bounded smooth function on the punctured neighborhood.

For (1), the Calabi–Yau normalization gives each transverse coordinate weight \(2\), hence \(d=4\). Thus every integer \(p\ge5\) is covered. No uniform constant over all \(p\) is asserted or needed for finitely many ends in one fixed compact limit.

The conclusion (5) is obtained from the constructed metric, not from the formula \(i\partial\bar\partial r^2\) on its singular tangent cone. This distinction permits use of the new cutoff criterion even though the smooth-link radial argument is unavailable.

## Stability of the useful premise

The bounded-potential premise survives biholomorphic pullback, multiplication of the Kähler form by a fixed positive constant, and addition of \(i\partial\bar\partial v\) with \(v\) bounded on the punctured neighborhood. Consequently the actual-model premise may be weakened to

\[
\omega_\infty=\lambda F^*\omega_{\mathrm{CY}}
+i\partial\bar\partial v,
\qquad \lambda>0,\quad v\in L^\infty,
\tag{6}
\]

where \(F\) is a biholomorphism of the punctured neighborhoods and the right side is Kähler.

[Chiu–Székelyhidi, arXiv:2202.11083v1, Theorem 1.2](https://arxiv.org/pdf/2202.11083v1) gives such a potential comparison near the corresponding \(A_{p-1}\) germ, with a stronger vanishing estimate, **for a noncollapsed limit of polarized Kähler–Einstein manifolds**. It therefore supplies (6) in that theorem's scope. It does not identify an arbitrary unpolarized metric on (1) with the constructed model.

## Source boundary for an arbitrary isolated end

| Source | Actual positive input | Unavailable inference |
| --- | --- | --- |
| [Liu–Székelyhidi, arXiv:1804.08567v2, Theorem 1.4](https://arxiv.org/pdf/1804.08567v2) | An almost Euclidean relatively compact ball, with sufficiently small Ricci lower bound after scaling, has holomorphic coordinates and an actual potential \(\omega=i\partial\bar\partial\varphi\) close to squared distance. No polarization is used in this local theorem. | It controls regular balls. It does not produce one potential on a whole neighborhood of a metric singular point. |
| [Liu–Székelyhidi, arXiv:1903.04390v2, §2 and Theorem 1](https://arxiv.org/pdf/1903.04390v2) | Tangent cones of unpolarized noncollapsed Kähler limits are affine algebraic, and the cone form has its homogeneous potential. | A cone potential is not a potential of the original limiting metric on a neighborhood. |
| [Donaldson–Sun, arXiv:1507.05082v1, Remark 2.15](https://arxiv.org/pdf/1507.05082v1) | In the polarized pointed class \(\mathcal K(n,\kappa)\), the actual limit has a weak Kähler–Einstein metric with continuous local potentials. The preceding argument uses potentials \(-k^{-1}\log|s_i|^2\) from nonvanishing sections of the integral polarization. | Existence of arbitrary ample bundles on the approximants does not put the normalized metrics in this class. |
| [Zhang, arXiv:2407.07382v1, §3](https://arxiv.org/pdf/2407.07382v1) | An isolated limit point with quadratic curvature growth has a normal analytic neighborhood and the two-step degeneration theory, without polarization. Proposition 3.1 provides psh functions close to squared distance and strictly psh on appropriate annuli. | The psh barrier in Proposition 3.1 is not asserted to satisfy \(i\partial\bar\partial u=\omega\). Mere normal analyticity does not supply a metric potential. |
| [Sun–Zhang, arXiv:2610.29891v1, §5.1, Question 5.1](https://arxiv.org/pdf/2610.29891v1) | The global weighted estimate applies on complete Euclidean-growth Ricci-flat Kähler manifolds. | The source explicitly asks for a local analogue on noncollapsed bounded-Ricci GH limits; its known global argument uses completeness. It provides no general neighborhood-potential theorem. |

The existing [polarization scale argument](metric-local-cap-extraction.md#primitive-polarization-scale) can activate the pointed polarized result at sufficiently small scales tied to the primitive integral class. It does not yield its local potentials on the macroscopic unpolarized limit.

## The scope of Zhang's potential argument

Zhang's Lemma 5.4 is printed inside §5, which assumes equality of the intermediate cone \(W\) and metric cone \(\mathcal C\). Its conclusion is an actual near-quadratic local potential. Reading the proof gives a slightly sharper dependency statement.

The proof uses the weak conical diffeomorphism (5.3), radial exactness of \(\omega\), the rough ambient comparison of Lemma 5.3, a weighted Hörmander estimate, and elliptic estimates. Equality \(W=\mathcal C\) enters Lemma 5.2's stronger diffeomorphism, which is used only after Lemma 5.4. The proof of the rough comparison is the local counterpart of [Sun–Zhang, arXiv:2208.05098v3, Proposition 3.5](https://arxiv.org/pdf/2208.05098v3); that argument uses the two-step embeddings and near-diagonal transition matrices before equality of the cones is proved.

Thus the local potential proof can be extracted under the isolated quadratic-curvature, equivalently smooth-link, package already used in §3. This is a deduction from the displayed proof dependencies, not an additional theorem stated separately by the author. It supplies no extension to an isolated point whose tangent cones all have singular link. In the present project that entire smooth-link sector is already covered by the simpler radial primitive argument.

## What pluripotential theory supplies

There is another positive source with genuinely nonintegral classes, but it starts from an analytic Kähler space and a prescribed global equation. [Eyssidieux–Guedj–Zeriahi, *Singular Kähler–Einstein metrics*, Theorem 7.5](https://arxiv.org/pdf/math/0603431) constructs a bounded-potential Ricci-flat current in a smooth Kähler class on a compact \(\mathbf Q\)-Calabi–Yau Kähler space. Its boundedness assertion is not restricted to integral polarizations. If the metric on the actual GH regular locus is identified with this solution, its bounded local potentials are available to the cutoff criterion.

[Guedj–Guenancia–Zeriahi, arXiv:2012.02018v2, Theorem 3.4](https://arxiv.org/pdf/2012.02018v2) improves the existing Kähler–Einstein potential to continuity at an isolated singularity, without requiring the class there to be rational. Definition 3.3 starts with a solution in a prescribed compact Kähler class. Theorem A also solves the bounded Dirichlet problem on a strongly pseudoconvex domain in a locally irreducible Stein space for an \(L^p\) density, \(p>1\), and continuous boundary data.

These statements do not identify an arbitrary Ricci-flat form on the punctured regular locus with the produced solution. Specifying an analytic germ, a holomorphic volume form, and the Ricci-flat equation alone does not remove the need to establish a potential and the relevant solution class. In particular, invoking uniqueness of bounded Monge–Ampère solutions before proving that the given metric has such a potential is circular.

## A precise elementary \(\partial\bar\partial\) reduction

There is a useful cohomological reduction that keeps the remaining analytic issue visible.

**Lemma.** Let \(V\) be a complex manifold with \(H^1(V,\mathcal O_V)=0\). If a real closed \((1,1)\)-form \(\omega\) is de Rham exact, then \(\omega=i\partial\bar\partial\varphi\) for a smooth real function \(\varphi\) on \(V\).

**Proof.** Write \(\omega=d\beta\) with \(\beta\) real. The absence of a \((0,2)\)-part gives \(\bar\partial\beta^{0,1}=0\). Dolbeault vanishing gives \(\beta^{0,1}=\bar\partial f\), and reality gives \(\beta^{1,0}=\partial\bar f\). Hence

\[
\omega=\partial\bar\partial(f-\bar f)
=i\partial\bar\partial(2\operatorname{Im}f).
\]

Take \(\varphi=2\operatorname{Im}f\). ∎

Neither de Rham exactness nor boundedness follows from the proof. On a sufficiently small punctured Stein representative of an isolated Cohen–Macaulay threefold germ, the cohomological vanishing is supplied by the depth/local-cohomology sequence. Rational or klt singularities give that Cohen–Macaulay condition. The missing hypotheses remain \([\omega]=0\) in the punctured neighborhood and a bounded or otherwise flux-controlled choice of \(\varphi\).

Even a rational isolated threefold singularity need not have \(H^2\) of its punctured neighborhood equal to zero: the ordinary double point has link \(S^2\times S^3\). Thus rationality does not justify dropping the exactness premise. This topological observation is not a counterexample to bounded potentials for the particular GH metric; it identifies an omitted inference that an extraction theorem must address.

## Remaining geometric input

The explicit family (1) now supplies a substantive singular-link sector for the bounded-potential criterion. What remains is to show that arbitrary isolated ends of the relevant unpolarized limit admit an actual bounded potential, a suitable finite-energy potential, or a direct primitive with vanishing flux. Analyticity, tangent-cone algebraicity, and finiteness of local algebraic invariants alone do not yet supply these data.
