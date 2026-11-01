# A uniform solver through Li's critical fiber

Date: 2026-11-01. Status: a positive model deduction from an actual published Ricci-flat construction and the classical weighted estimate. It does not supply a potential or a holomorphic chart on a general unpolarized GH approximant.

## Result

The [critical-lift obstruction](metric-edge-critical-lift.md) rules out uniformly controlled holomorphic products on fixed rescaled balls in Yang Li's complete Calabi–Yau metric on \(\mathbf C^3\). The same metric nevertheless admits uniform local \(\bar\partial\) solvers on domains containing those balls. Its critical fiber causes no loss in the estimate.

The sufficient geometric input is an actual Kähler potential with uniformly bounded oscillation on actual pseudoconvex domains. Li's construction supplies this input explicitly. It also supplies a finite branched projection of degree two, so the local analytic model can retain its discriminant instead of requiring an axial submersion.

Let

\[
q(x)=x_1^2+x_2^2+x_3^2,
\qquad H=\sum_j|x_j|^2,
\qquad \eta=|q|^2,
\qquad g_R=R^{-2}g,
\tag{1}
\]

where \(g\) is Li's actual complete Calabi–Yau metric. Define

\[
D_R=\left\{\frac{\eta}{R^2}+\frac{H}{R^4}<1\right\}.
\tag{2}
\]

**Theorem 1.** There are constants \(c,C,C_\partial>0\), independent of all sufficiently large \(R\), such that

\[
B_g(0,cR)\subset D_R\subset B_g(0,CR),
\tag{3}
\]

and every distributionally closed \(f\in L^2_{0,1}(D_R,g_R)\) has a solution

\[
\bar\partial u=f,
\qquad
\|u\|_{L^2(D_R,g_R)}
\le C_\partial\|f\|_{L^2(D_R,g_R)}.
\tag{4}
\]

There is also a uniform positive weighted degree-one Neumann gap for the bounded weights constructed below. Both estimates include the critical point of \(q\) and the region converging to the singular line of the product cone.

## The bounded potential

The ordinary source is [Yang Li, *A new complete Calabi–Yau metric on* \(\mathbf C^3\), Inventiones mathematicae 217 (2019), 1–34](https://doi.org/10.1007/s00222-019-00861-w). Its main ansatz (13), correction lemmas 6.2–6.3, equation (22), and Theorem 6.6 give

\[
\begin{split}
a&=(\eta+\sqrt{H+1})^{1/2},\\
\phi&=\tfrac12\eta+\sqrt{H+a},\\
\Phi&=\phi-(b+\mathfrak b)\chi_0+\psi,
\qquad \omega=\sqrt{-1}\partial\bar\partial\Phi.
\end{split}
\tag{5}
\]

Here \(\chi_0\) is the one fixed cutoff used to construct the metric, and \(\psi\) is smooth and bounded. The cutoff parameter in the source is fixed; it is not the rescaling parameter \(R\) in (1). The source's correction bounds are

\[
b=\frac1a\widetilde b(H/a),
\quad \widetilde b(s)=O(\log s),
\qquad
\mathfrak b=\frac1{a^2}\widetilde{\mathfrak b}(H/a),
\quad \widetilde{\mathfrak b}(s)=O(s^{-1/2}).
\tag{6}
\]

Because \(a\ge(H+1)^{1/4}\), the cut-off correction in (5) is globally bounded and tends to zero at infinity. Thus \(\Phi-\phi\) is bounded.

On \(D_R\), one has \(\eta<R^2\), \(H<R^4\), and \(a\le C_0R\) for \(R\ge1\). Consequently

\[
-C_1\le\Phi\le C_2R^2,
\qquad
\operatorname{osc}_{D_R}(R^{-2}\Phi)\le M,
\tag{7}
\]

with \(M\) independent of \(R\). Set

\[
\varphi_R=R^{-2}\Phi.
\]

Then

\[
\sqrt{-1}\partial\bar\partial\varphi_R=\omega_R,
\qquad \omega_R=R^{-2}\omega.
\tag{8}
\]

The equality in (8) is an actual potential identity on the smooth approximant. It is stronger than convergence of potentials on regular parts of the limiting cone.

## The domain and the full graph estimate

The defining function

\[
\rho_R=\eta/R^2+H/R^4
\]

is strictly plurisubharmonic on \(\mathbf C^3\), because its second summand has positive definite complex Hessian. Its real radial derivative is

\[
\left.\frac{d}{ds}\rho_R(sx)\right|_{s=1}
=4\eta/R^2+2H/R^4>0
\quad\text{on }\partial D_R.
\tag{9}
\]

Thus \(D_R\) is smoothly bounded and strongly pseudoconvex for every \(R\). No uniform lower bound for its boundary Levi eigenvalues in \(g_R\) is asserted or needed.

Li's Lemma 5.1 and the metric comparison in §6 give, outside one fixed compact set,

\[
d_g(0,x)\asymp |q(x)|+H(x)^{1/4}.
\tag{10}
\]

Inside that compact set the distance is uniformly bounded. The inequalities defining \(D_R\), together with (10), prove the second inclusion in (3). Conversely, (10) gives \(|q|\le C'cR\) and \(H^{1/4}\le C'cR\) on \(B_g(0,cR)\), apart from harmless compact-set constants. Choosing \(c\) small and then \(R\) large proves the first inclusion.

Use the maximal Dolbeault operators on \(D_R\), with Hilbert adjoints for \(g_R\) and the weight \(e^{-\varphi_R}\). A normalized parallel holomorphic volume form identifies scalar \((0,1)\)-forms with \((3,1)\)-forms without changing their norms or Dolbeault energy. The weighted Bochner–Kodaira identity, including the Neumann boundary term, then gives

\[
\begin{split}
Q_R(v)
&:=\|\bar\partial v\|_{\varphi_R}^2
+\|\bar\partial^*_{\varphi_R}v\|_{\varphi_R}^2\\
&\ge \int_{D_R}
\left\langle[\sqrt{-1}\partial\bar\partial\varphi_R,\Lambda_{\omega_R}]v,v\right\rangle
e^{-\varphi_R}dV_{g_R}\\
&=\|v\|_{\varphi_R}^2.
\end{split}
\tag{11}
\]

In the middle line the form is understood as a \((3,1)\)-form. The boundary contribution is nonnegative because \(D_R\) is pseudoconvex; the discarded derivative term is also nonnegative. The last equality uses (8): the curvature operator is the identity in this bidegree. These are the classical Kähler weighted identities; see [Demailly, *Complex Analytic and Differential Geometry*, Chapter VIII](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf), and [Haslinger, the weighted boundary identity and estimate in §5–§7](https://www.mat.univie.ac.at/~has/dbar/dbar1.pdf#page=55).

The estimate holds first for smooth forms satisfying the Neumann normal condition and then on the full joint graph domain by its standard density theorem. This uses the actual boundary term. It does not infer a Neumann estimate from compactly supported tests.

The Hilbert-complex solvability argument in [the local Neumann note](metric-local-neumann.md#the-operator-domain) now gives

\[
\bar\partial u=f,
\qquad \|u\|_{\varphi_R}\le\|f\|_{\varphi_R}.
\tag{12}
\]

By (7), weighted and unweighted norms differ by the same degree-independent bounded scalar factors. Hence

\[
\|u\|_2\le
e^{\frac12\operatorname{osc}_{D_R}\varphi_R}\|f\|_2
\le e^{M/2}\|f\|_2.
\tag{13}
\]

This proves (4) with \(C_\partial=e^{M/2}\), and (11) proves the weighted gap. ∎

In particular, smooth approximate holomorphic functions with \(L^2\)-small \(\bar\partial\) error on these domains can be corrected by an \(L^2\)-small amount. If the approximate functions also have uniformly bounded \(L^2\) norms and converge smoothly to a fixed cone function on regular compact subsets, the corrected functions converge uniformly on each smaller metric ball. The proof uses interior elliptic estimates on regular subsets, followed by harmonic mean-value and gradient estimates, exactly as in [the cone-function lifting argument](metric-local-neumann.md#lifting-an-actual-cone-function). No submersion hypothesis enters this correction.

## A finite branched chart

The model also has an explicit holomorphic description retaining its critical fiber. Set

\[
t=\frac{q(x)}R,
\qquad \xi_j=\frac{x_j}{R^2}.
\tag{14}
\]

The graph map is a biholomorphism from \(\mathbf C^3\) onto

\[
X_R=\{\xi_1^2+\xi_2^2+\xi_3^2=R^{-3}t\}
\subset\mathbf C_t\times\mathbf C_\xi^3.
\tag{15}
\]

Its restriction identifies \(D_R\) with \(X_R\cap\{|t|^2+|\xi|^2<1\}\). Projection to \((t,\xi_1,\xi_2)\) is finite of degree two, because the remaining coordinate satisfies the monic relation

\[
\xi_3^2=R^{-3}t-\xi_1^2-\xi_2^2.
\tag{16}
\]

It restricts to a proper finite map

\[
D_R\longrightarrow\Omega_R,
\quad
\Omega_R=
\left\{|t|^2+|\xi_1|^2+|\xi_2|^2
+|R^{-3}t-\xi_1^2-\xi_2^2|<1\right\}.
\tag{17}
\]

Indeed, \(|\xi_3|^2=|R^{-3}t-\xi_1^2-\xi_2^2|\), so the two sheets have the same defining-function value and \(D_R\) is exactly the preimage of \(\Omega_R\). Properness follows from that equality and the global finite map. The discriminant is

\[
\{R^{-3}t=\xi_1^2+\xi_2^2\},
\tag{18}
\]

with ramification locus \(\xi_3=0\). The graph limit of (15) is \(\mathbf C\times\{\sum_j\xi_j^2=0\}\), the product cone in Li's theorem. Branching is therefore compatible with the actual analytic degeneration, while an everywhere nondegenerate axial coordinate is not.

## Scope

This example separates three properties: a uniformly comparable biholomorphic product fails through the shrinking critical region; a uniform full-domain weighted solver holds there; and a finite branched analytic chart is explicit. The positive estimate comes from (8), not from the finite projection alone or from GH convergence.

The potential and the proper holomorphic functions are supplied by this one complete affine model. Neither has been constructed here on a general neighborhood of a compact unpolarized Calabi–Yau limit. In particular, a neighborhood containing compact holomorphic curves cannot have a Kähler potential satisfying (8), by integration over those curves. Such neighborhoods require a weaker positive form, a contraction, or another operator mechanism. This model does not settle that general local realization problem or the deformation-finiteness proposition.
