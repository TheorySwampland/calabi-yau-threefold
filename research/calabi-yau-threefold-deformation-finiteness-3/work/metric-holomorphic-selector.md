# Holomorphic section transfer and a nef volume selector

Date: 2026-11-01. Status: new conditional theorem with a complete analytic construction, awaiting independent review. Uniform diameter selection and general analytic realization remain unproved.

## Result

The curvature correction can be followed by a correction of the pulled-back projective coordinate sections. The resulting holomorphic sections have no common zero. Thus the integral class is nef and big on the original smooth threefold, without a Picard-rank restriction or a change of birational model.

**Theorem 1.** Let \(X_i\) be smooth projective members of the [specified class](../input/56-calabi-yau-threefold-deformation-finiteness.md), with arbitrary Picard number, equipped with Ricci-flat Kähler metrics satisfying

\[
\int_{X_i}\omega_i^3=1,
\qquad \operatorname{diam}(X_i,g_i)\le D.
\tag{1}
\]

Suppose a compact GH limit has an actual realization as a compact normal Kähler complex space \(Y\), compatibly with the complex structure on the smooth Kähler convergence region. Then, for all sufficiently large \(i\), there are globally generated holomorphic line bundles \(L_i\) on the original \(X_i\) such that

\[
0<L_i^3\le C.
\tag{2}
\]

In particular they are integral nef and big, and \(\eta(X_i)\le C\). The constant may depend on this one limiting realization and a chosen embedding of it; it is independent of \(i\) along the converging sequence.

The theorem does not infer the analytic or Kähler realization from a tangent cone, nor supply a uniformly bounded-diameter representative in every deformation class. It removes the higher-rank nefness gap once those geometric inputs have been supplied.

## Input from the limit and the form correction

By [the canonical-realization theorem](metric-canonical-realization.md), the supplied \(Y\) is projective. Fix one embedding

\[
F:Y\hookrightarrow\mathbf P^N,
\qquad [\Omega]=c_1(\mathcal O_{\mathbf P^N}(1)),
\]

where \(\Omega\) is the normalized Fubini–Study form. Let \(U\) be the regular metric convergence region. The [map-transfer construction](metric-projective-limit.md#transfer-to-a-smooth-approximant), applied along an exhaustion of \(U\), gives smooth maps \(F_i:X_i\to\mathbf P^N\) with uniformly bounded derivative, converging smoothly on each fixed regular core to \(F\). Put

\[
E_i=F_i^*\mathcal O(1),
\qquad \alpha_i=F_i^*\Omega.
\tag{3}
\]

Initially \(E_i\) is a smooth Hermitian line bundle with the pulled-back unitary connection \(\nabla_i^0\), whose curvature is \(-2\pi i\alpha_i\). The maps \(F_i\) need not be holomorphic.

The forms \(\alpha_i\) are closed, integral, and uniformly bounded. The antiholomorphic differential of \(F_i\), and the \((0,2)\)-part \(\varepsilon_i=\alpha_i^{0,2}\), tend to zero in every finite \(L^p\). The same is true of the negative eigenvalue part of

\[
a_i=\alpha_i^{1,1}.
\tag{4}
\]

These assertions follow from smooth convergence to a holomorphic map on each fixed core and the uniform derivative bound on a complement of arbitrarily small volume. On every fixed compact regular core \(K\), the forms \(a_i\) are eventually uniformly positive definite, because \(F\) is an embedding there.

Use [the form-correction theorem](metric-form-correction.md) to choose

\[
\bar\partial\beta_i=\varepsilon_i,
\qquad \bar\partial^*\beta_i=0,
\qquad
\theta_i=\alpha_i-d(\beta_i+\overline{\beta_i}).
\tag{5}
\]

Its conclusions include

\[
\|\beta_i\|_\infty\longrightarrow0,
\qquad \|\theta_i-\alpha_i\|_3\longrightarrow0,
\qquad \Lambda\theta_i=\Lambda\alpha_i,
\tag{6}
\]

with \(\theta_i\) real, closed and of type \((1,1)\). In particular \(|\Lambda\theta_i|\le C\). This step uses the actual realization to obtain the one-form estimate; no general six-dimensional Hodge spectral-stability assertion is being assumed.

Modify the connection on the same Hermitian bundle by

\[
\nabla_i=\nabla_i^0+2\pi i(\beta_i+\overline{\beta_i}).
\tag{7}
\]

It remains unitary and has curvature \(-2\pi i\theta_i\). Since this curvature has no \((0,2)\)-part, \(\nabla_i^{0,1}\) is an integrable Dolbeault operator. Write \(L_i\) for the resulting holomorphic line bundle, with its original pulled-back Hermitian metric. Its Chern connection is (7), and \(c_1(L_i)=[\alpha_i]\). All section norms below use this same metric; no uncontrolled metric change is involved.

## A bundle gap from positivity on a large core

For an \(L_i\)-valued \((0,1)\)-form \(u\), put

\[
Q_i(u)=\|\bar\partial_{L_i}u\|_2^2
+\|\bar\partial_{L_i}^*u\|_2^2.
\]

**Lemma 2.** For all sufficiently large \(i\), there is one \(\lambda>0\) such that

\[
Q_i(u)\ge\lambda\|u\|_2^2
\tag{8}
\]

for every smooth \(L_i\)-valued \((0,1)\)-form. Consequently \(H^{0,1}(X_i,L_i)=0\).

**Proof.** Put

\[
e_i=\theta_i-a_i,
\qquad \nu_i=\max\{-\lambda_{\min}(a_i),0\}.
\]

The preceding construction gives \(\|e_i\|_3+\|\nu_i\|_3\to0\), while \(|a_i|\le A\). The twisted Dolbeault–Dirac Weitzenböck identity, with scalar curvature zero, has a twisting-curvature endomorphism bounded in norm by a dimensional multiple of \(|\theta_i|\). Therefore

\[
\|\nabla_i u\|_2^2
\le2Q_i(u)+C A\|u\|_2^2
+C\|e_i\|_3\|u\|_3^2.
\tag{9}
\]

The canonical spin connection contributes no curvature term because the metric is Ricci-flat. Equivalently, one may combine the bundle-valued one-form Bochner formula with the twisted Kähler identities. The full Riemann curvature tensor is not required to be bounded. The standard twisted Dirac identity is, for example, [Melrose, *The Atiyah–Patodi–Singer Index Theorem*, Proposition 8.27](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/melrose.pdf).

The metrics in (1) have a uniform scalar Sobolev inequality in real dimension six. Kato's inequality and (9) absorb the last term for large \(i\), giving

\[
\|u\|_3^2\le C_S\bigl(Q_i(u)+\|u\|_2^2\bigr).
\tag{10}
\]

Crucially, \(C_S\) does not depend on the regular core selected next.

A normalized parallel holomorphic volume form identifies \(u\) with an \(L_i\)-valued \((3,1)\)-form, preserving its norm and Dolbeault energy. The Bochner–Kodaira–Nakano identity then gives

\[
Q_i(u)\ge2\pi\int_{X_i}\lambda_{\min}(\theta_i)|u|^2.
\tag{11}
\]

Here the curvature endomorphism on \((3,1)\)-forms has the eigenvalues of the normalized line-bundle curvature, multiplied by \(2\pi\). See [Demailly, *Analytic Methods in Algebraic Geometry*, (4.6)–(4.8)](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/analmeth_book.pdf).

Choose a compact regular core \(K\) whose complement has so little limiting volume that, eventually,

\[
C_S\operatorname{Vol}(X_i\setminus K_i)^{1/3}<1/4.
\tag{12}
\]

On this fixed core, \(a_i\ge c_K\omega_i\) for some \(c_K>0\) and all large \(i\). Globally,

\[
\lambda_{\min}(\theta_i)
\ge c_K\mathbf1_{K_i}-\nu_i-|e_i|.
\]

Combining (10)–(12), Hölder, and (11) yields

\[
Q_i(u)\ge2\pi c_K\|u\|_{L^2(K_i)}^2
-2\pi(\|\nu_i\|_3+\|e_i\|_3)
C_S\bigl(Q_i(u)+\|u\|_2^2\bigr),
\tag{13}
\]

while

\[
\|u\|_{L^2(X_i\setminus K_i)}^2
\le\operatorname{Vol}(X_i\setminus K_i)^{1/3}\|u\|_3^2
<\tfrac14\bigl(Q_i(u)+\|u\|_2^2\bigr).
\tag{14}
\]

After increasing the starting index so the error coefficient in (13) is sufficiently small compared with \(c_K\), these inequalities rearrange to (8). The constant may depend on this core and the embedding, which are fixed for the sequence. This proves the lemma. ∎

The argument needs positivity of the limiting embedding on arbitrarily large regular cores, not pointwise positivity of \(\theta_i\) on all of \(X_i\). The \(L^3\)-small negative error is absorbed at the Sobolev exponent, and (14) prevents a normalized near-kernel from hiding near the singular set.

## A supremum estimate for scalar bundle sections

**Lemma 3.** Let \(L\) be a holomorphic Hermitian line bundle on one of the manifolds in (1), with normalized Chern form \(\theta\) satisfying \(|\Lambda\theta|\le T\). For every fixed \(s>6\) and every smooth section \(u\),

\[
\|u\|_\infty\le C(D,T,s)
\bigl(\|u\|_2+\|\bar\partial_Lu\|_s\bigr).
\tag{15}
\]

The full curvature norm need not be bounded.

**Proof.** Write \(\mathscr D_L=\sqrt2(\bar\partial_L+\bar\partial_L^*)\). On scalar sections the twisted Kähler identity gives

\[
\mathscr D_L^2=2\Delta_{\bar\partial,L}
=\nabla_L^*\nabla_L-2\pi\Lambda\theta.
\tag{16}
\]

Indeed, on sections \(\nabla_L^*\nabla_L=\Delta_\partial+\Delta_{\bar\partial}\), and \([i\Theta_L,\Lambda]\) is multiplication by \(-i\Lambda\Theta_L=-2\pi\Lambda\theta\). This is the degree-zero specialization of Demailly's identities (4.5)–(4.6) cited above.

Put \(f=\mathscr D_Lu=\sqrt2\bar\partial_Lu\), choose \(\tau>0\), and set

\[
k=\|f\|_s+\tau,
\qquad B=(|u|^2+k^2)^{1/2}.
\]

Test the connection-Laplacian equation obtained from (16) against \(B^{p-2}u\), \(p\ge2\). Formal self-adjointness and the Clifford Leibniz bound for \(\mathscr D_L\), followed by Young's inequality, give

\[
\int|dB^{p/2}|^2
\le C p^2\left(
\int |f|^2B^{p-2}+(1+T)\int B^p
\right).
\tag{17}
\]

The curvature contribution is only the bounded scalar term in (16). No derivative of \(f\) or choice of a uniformly controlled connection gauge enters (17).

Since \(B\ge k\), the first right-hand term is at most \(\int W B^p\), where \(W=|f|^2/k^2\) has \(L^{s/2}\)-norm at most one and \(s/2>3\). The uniform scalar Sobolev inequality, Hölder, and interpolation absorb this term and give the usual iteration inequality

\[
\|B\|_{3p/2}\le(Cp^a)^{1/p}\|B\|_p,
\]

for constants depending only on \(D,T,s\). Iteration from \(p=2\) yields \(\|B\|_\infty\le C\|B\|_2\). Letting \(\tau\downarrow0\) proves (15). This regularization also covers \(f=0\), when \(u\) can be a nonzero holomorphic section. ∎

## Correction of the projective coordinate sections

Let \(z_0,\ldots,z_N\) be the standard holomorphic coordinate sections of \(\mathcal O(1)\), equipped with its Fubini–Study metric. Their pullbacks

\[
s_{ia}=F_i^*z_a\in C^\infty(X_i,E_i)
\]

satisfy

\[
\sum_{a=0}^N|s_{ia}|^2=1
\tag{18}
\]

everywhere. Their errors for the new holomorphic structure are

\[
v_{ia}=\bar\partial_{L_i}s_{ia}
=(\nabla_i^0)^{0,1}s_{ia}+2\pi i\beta_i s_{ia}.
\tag{19}
\]

The first term is bounded by a fixed multiple of \(|\bar\partial F_i|\), because the target sections are holomorphic with bounded covariant derivative on the compact target. The second tends uniformly to zero by (6). Consequently

\[
\|v_{ia}\|_p\longrightarrow0
\qquad\text{for every finite }p.
\tag{20}
\]

Integrability of the new Dolbeault operator gives \(\bar\partial_{L_i}v_{ia}=0\) exactly. Lemma 2 and compact Hodge theory therefore give minimal solutions

\[
\bar\partial_{L_i}u_{ia}=v_{ia},
\qquad \|u_{ia}\|_2\le\lambda^{-1/2}\|v_{ia}\|_2.
\tag{21}
\]

For example, take \(u_{ia}=\bar\partial_{L_i}^*G_i^L v_{ia}\); the gap on degree one bounds its norm as in (21). No uniform gap on scalar sections orthogonal to an unknown holomorphic section space is separately assumed.

The trace bound from (6) permits Lemma 3. Fix any \(s>6\), and combine (15), (20), and (21) to obtain

\[
\|u_{ia}\|_\infty\longrightarrow0.
\tag{22}
\]

The corrected sections \(\widehat s_{ia}=s_{ia}-u_{ia}\) are holomorphic. By (18),

\[
\left(\sum_a|\widehat s_{ia}|^2\right)^{1/2}
\ge1-\left(\sum_a|u_{ia}|^2\right)^{1/2}>0
\]

for all sufficiently large \(i\), uniformly on \(X_i\). Thus they have no common zero and generate \(L_i\). This is an actual holomorphic basepoint-free system on the original smooth threefolds, not only a numerical semiampleness statement.

## Volume and the finiteness consequence

The topological class has not changed during the connection and section corrections. Hence

\[
L_i^3=\int_{X_i}\alpha_i^3.
\tag{23}
\]

The uniformly bounded forms \(\alpha_i\) converge smoothly on regular cores to \(F^*\Omega\). The complement has arbitrarily small volume, so

\[
\int_{X_i}\alpha_i^3\longrightarrow
\int_UF^*\Omega^3>0.
\tag{24}
\]

The last integral is finite because \(F\) is Lipschitz in the limiting metric, and is positive because it is an embedding on a nonempty regular open set. Uniform boundedness of \(\alpha_i\) and the fixed total volume give a uniform upper bound in (23). Since \(L_i\) is globally generated, it is nef; its positive cube makes it big. This proves Theorem 1. ∎

In fact, the integer cubes in (23) converge, so they are eventually constant. Only their finite positive upper bound is needed here. The number \(N+1\) of generating sections and all constants may depend on the one chosen limit; no family-uniform embedding of all possible limits has been assumed.

**Corollary 4.** Suppose a collection of exact smooth deformation classes admits one representative per class with unit-volume Ricci-flat metric and a common diameter bound. Suppose every sequence of these representatives has a subsequence with an actual compact normal Kähler analytic limit of the stated kind. Then \(\eta\) is uniformly bounded on the chosen representatives. Via the inherited \(\eta\)-to-deformation-finiteness bridge, the collection contains only finitely many of the specified deformation classes.

**Proof.** Otherwise choose representatives with \(\eta(X_i)\to\infty\). The assumed compactness and realization provide one converging subsequence to which Theorem 1 applies, contradicting (2). Constants depending on that subsequence's limit are sufficient. ∎

The actual Kähler realization and the classwise diameter selection are still missing globally. This result therefore does not decide the unrestricted proposition. It does show that, once those two geometric inputs are supplied, neither higher Picard rank nor the nef chamber of the original smooth model is an additional obstruction in this metric route.
