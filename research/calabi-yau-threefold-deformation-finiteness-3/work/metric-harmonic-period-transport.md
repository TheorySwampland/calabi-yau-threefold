# Weighted period transport for a harmonic base map

Date: 2026-11-01. Status: an approximate-period lemma using the stronger harmonic defect estimate, with explicit limitations, awaiting independent review. The weighted transport costs are not yet bounded for arbitrary GH edge approximants.

## Result

The [fixed-domain note, Proposition 2](metric-fixed-domain-iteration.md#harmonic-input-has-a-stronger-interior-error-estimate), proves that harmonic approximate axis functions satisfy

\[
\delta_i:=\|\bar\partial f_i\|_{L^\infty(B_1)}\longrightarrow0.
\tag{1}
\]

Indeed, \(\bar\partial f_i\) is an unweighted harmonic one-form, so Ricci-flat Bochner and the interior mean-value estimate upgrade the small \(L^2\) defect. Thus the generic \(W^{1,p}\), \(p<4\), trace counterexample in [the ALE period note](metric-ale-period-transport.md) is not an obstruction to tracing this particular defect: its sup norm is already small.

The remaining factors are geometric. On regular fibers, let \(\sigma_i\) be the smallest **real** singular value of \(df_i\). For an actual transported compact two-cycle, the antiholomorphic part of its period one-form is bounded by

\[
C\delta_i\int_{\gamma_{i,z}}
\bigl(\sigma_i^{-2}+\sigma_i^{-1}|V_i|\bigr)\,dA.
\tag{2}
\]

Here \(V_i\) is the vertical drift of the chosen cycle transport relative to the orthogonal horizontal lift. Changing representatives through a vertical three-chain changes the period one-form by an exact differential whose scalar primitive is bounded by

\[
C\delta_i\int_{W_{i,z}}\sigma_i^{-1}\,dV_3.
\tag{3}
\]

These estimates permit inverse gradients to blow up. Suitable averaged bounds on the displayed costs suffice for weak holomorphic period limits. Neither a uniform submersion bound nor pointwise complex fibers is assumed in the lemma.

## Linear algebra on a regular fiber

Let \(M\) be a Hermitian complex threefold with a closed \((3,0)\)-form \(\Omega\), of norm at most \(C_\Omega\). Let \(f:M\to\mathbf C\) be smooth. Work on its real-rank-two locus, and put

\[
\mathcal V=\ker df,
\qquad \sigma=s_{\min}(df)>0,
\qquad \delta=\|\bar\partial f\|_\infty.
\tag{4}
\]

The metric-orthogonal right inverse of \(df\) defines horizontal lifts \(H_x,H_y\) of the Euclidean coordinate fields on \(\mathbf C\). Set \(H_{\bar z}=(H_x+iH_y)/2\). There is a dimensional constant such that

\[
\begin{split}
|H_x|+|H_y|&\le C\sigma^{-1},\\
|\Omega|_{\Lambda^3\mathcal V}&\le C C_\Omega\delta\sigma^{-1},\\
\left|\iota_{H_{\bar z}}\Omega\right|_{\Lambda^2\mathcal V}
&\le C C_\Omega\delta\sigma^{-2}.
\end{split}
\tag{5}
\]

**Proof.** The first bound is the norm bound for a pseudoinverse. Let \(q=|\partial f|\), with a fixed Hermitian convention. If \(q\) dominates \(\delta\) by a sufficiently large dimensional factor, \(df\) is a small perturbation of the complex-linear map \(\partial f\). Its singular values are comparable to \(q\). The real vertical plane is within angle \(C\delta/q\) of the complex plane \(\ker\partial f\), and the horizontal pseudoinverse differs from the complex-linear one by at most \(C\delta/q^2\). These follow either by choosing a unitary coframe with \(\partial f=q\,dz_1\), or from the formula \(A^*(AA^*)^{-1}\) for a surjective real linear map \(A\).

The form \(\Omega\) vanishes on three vectors in the complex two-plane \(\ker\partial f\), and contraction with the complex-linear \((0,1)\) horizontal lift is zero. The two perturbation bounds give the last two estimates in (5). If \(q\le C\delta\), then \(\sigma\le C'\delta\); the trivial bounds \(|\Omega|\le C_\Omega\) and \(|H_{\bar z}|\le C\sigma^{-1}\) give those same inequalities. Thus (5) holds on the entire regular locus, including points arbitrarily close to criticality. ∎

For a nonholomorphic map, \(\sigma\) cannot be replaced by the total norm \(|df|\). A differential can have a bounded norm and an arbitrarily small second singular value.

## An actual moving cycle

Let \(B\subset\mathbf C\) be an open set of regular values, and let

\[
F:\Sigma\times B\longrightarrow M,
\qquad f(F(s,z))=z,
\tag{6}
\]

be a smooth family of compact oriented closed immersed two-surfaces. Finite sums of such families and smooth singular chains are treated by linearity. Write \(\gamma_z=F(\Sigma,z)\), counting multiplicity. Decompose the transport velocities as

\[
F_*\partial_x=H_x+V_x,
\qquad
F_*\partial_y=H_y+V_y,
\qquad V_x,V_y\in\mathcal V,
\tag{7}
\]

and set \(|V|=|V_x|+|V_y|\). Define

\[
\lambda=\int_\Sigma F^*\Omega,
\tag{8}
\]

where the integral is fiber integration, so \(\lambda\) is a one-form on \(B\).

**Proposition 1.** The form \(\lambda\) is closed and satisfies

\[
\begin{split}
|\lambda|&\le C C_\Omega
\int_{\gamma_z}(\sigma^{-1}+|V|)\,dA,\\
|\lambda^{0,1}|&\le C C_\Omega\delta
\int_{\gamma_z}(\sigma^{-2}+\sigma^{-1}|V|)\,dA.
\end{split}
\tag{9}
\]

If two cycle families are joined by a smooth compact vertical three-chain family \(W_z\), with boundary \(\gamma'_z-\gamma_z\), then

\[
\lambda'-\lambda=dg,
\qquad
g(z)=\int_{W_z}\Omega,
\qquad
|g(z)|\le C C_\Omega\delta
\int_{W_z}\sigma^{-1}\,dV_3.
\tag{10}
\]

**Proof.** Fiber integration over the closed two-surface commutes with exterior differentiation, so \(d\lambda=0\). The transport velocity for \(\partial_{\bar z}\) is \(H_{\bar z}+(V_x+iV_y)/2\). Apply (5) to its horizontal and vertical parts to obtain (9). Cartan's formula and Stokes on the three-chain family give \(d\int_{W_z}\Omega=\lambda'-\lambda\), because \(d\Omega=0\). The three tangent vectors of \(W_z\) are vertical, so the second estimate in (5) gives the last inequality in (10). ∎

The scalar bound in (10) does not assert a small pointwise bound for \(dg\). It is enough to control representative dependence in distributions. If \(f\) is holomorphic, \(\delta=0\), and (9)–(10) recover exact type \((1,0)\) and exact representative independence.

## A weak limit criterion

Apply Proposition 1 to a sequence of actual cycle families over a common regular-value patch \(B\). Assume \(C_{\Omega_i}\) is bounded and (1) holds. It is sufficient that, on every compact base patch,

\[
\int_B\int_{\gamma_{i,z}}(\sigma_i^{-1}+|V_i|)\,dA\,dA_z\le C,
\tag{11}
\]

and

\[
\delta_i\int_B\int_{\gamma_{i,z}}
(\sigma_i^{-2}+\sigma_i^{-1}|V_i|)\,dA\,dA_z
\longrightarrow0.
\tag{12}
\]

Then a subsequence of \(\lambda_i\) converges distributionally to a holomorphic one-form. Indeed, (11) gives local weak compactness as measures, (12) eliminates the \((0,1)\) component, and closedness gives \(\bar\partial\lambda=0\). The distributional Cauchy–Riemann equation makes the remaining coefficient holomorphic. If the corresponding three-chain costs in (10), multiplied by \(\delta_i\), tend to zero locally in base \(L^1\), the limit is independent of those representative changes.

This is an averaged criterion, so it does not require uniform control of every individual inverse gradient. It still requires actual cycle families, their transport, and their marked comparison. No common regular-value patch spanning a critical endpoint is supplied by the harmonic estimate alone.

## What closedness of the Kähler form does force

Let \(\omega\) be any smooth closed two-form on the actual total domain. Along an actual compact cylinder transporting cycles, \(\int_{\gamma_z}\omega\) is constant. More strongly, if a cycle genuinely dies at a critical value by bounding a compact vanishing thimble in that total domain, then

\[
\int_\gamma\omega=0.
\tag{13}
\]

This is Stokes, or the ordinary de Rham pairing with a null-homologous cycle, and does not require a holomorphic map or a quantitative area estimate. Thus a cycle with positive Kähler period cannot die in this precise sense. A critical value alone does not imply a vanishing thimble: the cycle can instead persist as a nontrivial cycle in the critical fiber, or the necessary transporting chain can leave the controlled domain.

Coarea supplies a different quantity. For a smooth map to a real two-dimensional base it controls the integrated four-volume of its fibers through \(\int J_2f\,dV\). It does not identify compact two-cycle representatives or give the weighted two- and three-dimensional costs in (11)–(12). The next examples illustrate limits that remain even for genuine harmonic maps.

## Genuine harmonic limits of the inference

On a fixed flat unit ball in \(\mathbf C^3\), set

\[
f_\varepsilon(z)=z_1^2+z_2^2+z_3^2+\varepsilon\bar z_1.
\tag{14}
\]

These functions are harmonic, uniformly bounded, and have uniformly bounded gradients. Their antiholomorphic defects are the parallel forms \(\varepsilon d\bar z_1\), so they satisfy the strongest error estimate (1). Nevertheless their real critical set is

\[
z_2=z_3=0,
\qquad |z_1|=\varepsilon/2.
\tag{15}
\]

Indeed, any nonzero coefficient in the \(z_2\) or \(z_3\) directions makes the real differential surjective. With those coefficients zero, the real determinant of \(v\mapsto2z_1v+\varepsilon\bar v\) is \(4|z_1|^2-\varepsilon^2\). The critical values are the non-discrete curve

\[
\frac{\varepsilon^2}{4}e^{2i\theta}
+\frac{\varepsilon^2}{2}e^{-i\theta}.
\tag{16}
\]

Thus even a bounded harmonic function with a uniformly tiny parallel type error can have a real curve of critical values in a shrinking core. This does not disprove the averaged criterion; it shows why a holomorphic-style discrete discriminant cannot be assumed before the complex structure of the family is obtained.

There is also no general bound for the weighted period coefficient from harmonicity, flatness, and bounded gradients alone. Take the holomorphic harmonic map

\[
f(z)=z_1^4+z_2^4+z_3^4,
\qquad \Omega=dz_1\wedge dz_2\wedge dz_3.
\tag{17}
\]

For real \(t>0\), its fiber contains the compact real two-sphere

\[
\gamma_t=\{x\in\mathbf R^3:x_1^4+x_2^4+x_3^4=t\}.
\]

With its positive boundary orientation, the relative form \(\Omega/df\) restricts to \(dA/|\nabla_{\mathbf R^3}f|\), up to a fixed convention factor. Scaling \(x=t^{1/4}y\) gives

\[
\int_{\gamma_t}\frac{\Omega}{df}
=c\,t^{-1/4},
\qquad c>0.
\tag{18}
\]

The weighted two-cycle mass therefore diverges although the map is exactly holomorphic and the ambient metric is flat. Its real Kähler period is zero, since \(\gamma_t\subset\mathbf R^3\) is Lagrangian, consistently with (13). This is not an ADE family, nor an edge-limit counterexample. It establishes that the geometric ALE and weighted-transport hypotheses cannot be replaced merely by harmonicity and the ambient Ricci-flat estimates. The period one-form and its coefficient relative to a chosen base coordinate must also be distinguished under a branched base change.

The available sup defect is therefore a real improvement: it removes the earlier generic trace problem for \(\bar\partial f_i\) itself and yields (9). The unproved input is now the weighted cycle/chain transport in (11)–(12), together with coverage of the relevant local classes through critical regions. No uniform inverse-gradient bound, actual ALE fibration, or local \(L^2\) primitive is inferred from the present lemma.
