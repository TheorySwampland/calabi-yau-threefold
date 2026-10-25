# Harmonic variation and independence of the ample approach

Date: 2026-10-25. Status: derived an unconditional comparison theorem for compact Ricci-flat metrics; independent mathematical review remains pending. It controls variation of the ample regularization direction, but does not construct a holomorphic kernel, an invariant tensor, or a rational nef selector.

Continuation: [weak spatial control](general-weak-collapse-selection.md) gives exponential logarithmic-velocity moments and moving-metric gradient \(L^p\) bounds for every \(p<2\), with a logarithmic endpoint estimate, without assuming bounded potentials. Normalized matrix logarithms also have positive trace-one weak cluster limits shared by matched ample approaches. Hessian energy, a holomorphic kernel and rational selection remain open.

## Result

Let \(X\) be a compact Kähler threefold with trivial canonical bundle, and let \(\alpha\) be nef of numerical dimension two. For a Kähler class \(H\), write \(g_{t,H}\) for the Ricci-flat metric in \(\alpha+tH\). Normalize the volume form supplied by a nowhere-vanishing holomorphic three-form to a probability measure \(\mu\).

For two positive Hermitian forms on the same tangent space, use the invariant distance

\[
\delta(A,B)^2
=\operatorname{tr}\!\left(\log(A^{-1/2}BA^{-1/2})^2\right),
\qquad
\mathfrak d_2(g_0,g_1)^2=\int_X\delta(g_0,g_1)^2\,d\mu.
\tag{1}
\]

The expression is independent of the frame used to write the matrices.

Suppose \(H_0,H_1\) satisfy

\[
\alpha^2H_0=\alpha^2H_1=A>0.
\tag{2}
\]

Then

\[
\boxed{\mathfrak d_2(g_{t,H_0},g_{t,H_1})=O(\sqrt t).}
\tag{3}
\]

For every fixed smooth background metric,

\[
\boxed{\|g_{t,H_0}-g_{t,H_1}\|_{L^{2/3}(\mu)}=O(\sqrt t).}
\tag{4}
\]

Thus the difference tends to zero in measure and in every \(L^p(\mu)\) with \(0<p<1\). If additionally

\[
\alpha(H_1-H_0)^2=0,
\tag{5}
\]

both bounds improve to \(O(t)\).

No curvature bound, limiting chart, foliation, rationality, Euler assumption, or pointwise positivity of a harmonic representative is required. When \(\alpha^2=\kappa c_2(X)\), condition (2) means exactly that the two ample directions have the same \(c_2\)-degree. Arbitrary ample directions can be compared after this positive scalar normalization.

## Mixed harmonic identity

Set \(k=\alpha+tH\), \(V=k^3/6\), and let \(\eta_D\) be the harmonic representative of a real \((1,1)\)-class \(D\) for \(g_{t,H}\). Differentiating the Ricci-flat metric in the class direction \(D\) gives precisely \(\eta_D\): the variation is closed and has constant trace by differentiation of

\[
dV_g=V\mu.
\tag{6}
\]

The Kähler identities then imply harmonicity. The one-parameter version was established in the [preceding note](general-cohomological-collapse-selection.md#global-harmonic-variation); harmonic Kähler variations are also discussed in [Wilson, introduction, pages 2–3](https://arxiv.org/pdf/math/0307260).

Let \(A_D=g^{-1}\eta_D\). The mixed pointwise wedge identity and integration give

\[
\operatorname{tr}A_D=\frac{Dk^2}{2V},
\qquad
\int_X\operatorname{tr}(A_DA_E)\,d\mu
=\frac{(Dk^2)(Ek^2)}{4V^2}-\frac{DEk}{V}.
\tag{7}
\]

All products on the right are cohomological intersection numbers. In particular, this formula holds for classes whose harmonic representatives are indefinite.

Define \(S_D=tA_D\), \(A=\alpha^2H\), and

\[
r_D=\frac{\alpha^2D}{A},\qquad U_D=D-r_DH.
\tag{8}
\]

Since \(\alpha^2U_D=0\), equation (7) implies

\[
\boxed{
\|S_D-r_DS_H\|_{L^2(\mu,g)}^2
=-\frac{2t}{A}\,\alpha U_D^2+O(t^2).
}
\tag{9}
\]

The leading coefficient is nonnegative, as also follows from the limiting Hodge index inequality. If \(\alpha U_D^2=0\), the norm in (9) is \(O(t)\). More generally,

\[
\int_X\operatorname{tr}(S_DS_E)\,d\mu
=r_Dr_E+O(t).
\tag{10}
\]

Thus the normalized harmonic map from the finite-dimensional space of classes has a rank-one limiting Gram form. In the proportional-square residual its limiting functional is \(D\mapsto c_2D/c_2H\).

## Metric comparison

Take the straight Kähler path \(H_s=H_0+sD\), where \(D=H_1-H_0\). Put \(k_s=\alpha+tH_s\), \(V_s=k_s^3/6\), and \(g_s=g_{t,H_s}\). The class velocity is \(tD\), so

\[
\partial_s\omega_{t,H_s}=t\eta_{D,s}.
\]

Using \(\alpha^2D=0\) in (7),

\[
\begin{aligned}
\int_X|g_s^{-1}\partial_sg_s|^2\,d\mu
&=t^2\left(\frac{(Dk_s^2)^2}{4V_s^2}-\frac{D^2k_s}{V_s}\right)\\
&=-\frac{2t}{A}\alpha D^2+O(t^2).
\end{aligned}
\tag{11}
\]

The error is uniform for \(s\in[0,1]\), since the path is compact in the Kähler cone and the right side is an explicit rational function of the intersection numbers with denominator \(V_s\sim At/2\). No uniform elliptic estimate is being inferred here.

Pointwise length in the space of positive Hermitian forms, followed by Minkowski's inequality, yields

\[
\mathfrak d_2(g_0,g_1)
\le\int_0^1
\left(\int_X|g_s^{-1}\partial_sg_s|^2\,d\mu\right)^{1/2}ds.
\tag{12}
\]

Equations (11)–(12) prove (3) and its improvement under (5). The same argument works along any compact smooth Kähler path with constant \(\alpha^2H_s\).

For (4), let \(|\cdot|_0\) and \(\operatorname{tr}_0\) denote a fixed background matrix norm and trace. The positive-matrix geodesic from \(A\) to \(B\) has speed \(\delta(A,B)\) and is bounded above by its arithmetic interpolation. Hence

\[
|B-A|_0
\le\frac{\operatorname{tr}_0A+\operatorname{tr}_0B}{2}\,\delta(A,B).
\tag{13}
\]

The traces of \(g_{t,H_i}\) have uniformly bounded integrals against \(\mu\): this follows from equivalence of smooth fixed volume measures and the cohomological bound on \((\alpha+tH_i)\omega_0^2\). Hölder's inequality in (13) therefore gives

\[
\left(\int_X|g_{t,H_1}-g_{t,H_0}|_0^{2/3}\,d\mu\right)^{3/2}
\le C\mathfrak d_2(g_{t,H_0},g_{t,H_1}).
\tag{14}
\]

Interpolation with the uniform \(L^1\) bound proves convergence for all \(p<1\).

## Sharp rate

The \(\sqrt t\) rate in (3) is sharp for the theorem in this generality. On a complex three-torus with constant Hermitian forms, take

\[
\alpha=\operatorname{diag}(0,1,1),\qquad
H_0=I,\qquad
H_c=
\begin{pmatrix}
1&c&0\\
c&1+c^2&0\\
0&0&1
\end{pmatrix},\quad c\ne0.
\tag{15}
\]

Both classes have the same \(\alpha^2\)-degree, and their Ricci-flat metrics are the constant matrices \(g_{t,H_i}=\alpha+tH_i\). The nontrivial block of the relative matrix \(g_{t,H_0}^{-1/2}g_{t,H_c}g_{t,H_0}^{-1/2}\) is

\[
\begin{pmatrix}
1&c\sqrt{t/(1+t)}\\
c\sqrt{t/(1+t)}&1+c^2t/(1+t)
\end{pmatrix}.
\tag{16}
\]

It has determinant one and eigenvalues \(e^{\pm q_t}\), where

\[
\cosh q_t=1+\frac{c^2t}{2(1+t)}.
\]

Consequently \(\mathfrak d_2^2=2q_t^2=2c^2t+O(t^2)\). This is a compact global example, but its \(c_2\) is zero; it is not an example of the unresolved prime-free residual.

## Consequence for selection

Equations (9)–(10) concern rank in the space of cohomology classes. They do not make \(S_H\) a rank-one projection on the tangent bundle. Indeed the leading trace, quadratic, cubic, and determinant identities are compatible with a two-point algebraic distribution: weight \(2/3\) on spectrum \((1/2,1/2,0)\), and weight \(1/3\) on spectrum \(((1+\sqrt3)/2,(1-\sqrt3)/2,0)\). The trace is one at each point, the averaged second and third power traces are one, and the determinant is zero, yet neither matrix is a projection. This distribution is only a check on what the moment identities imply; it is not asserted to arise from Ricci-flat metrics.

The metric comparison also does not establish uniqueness of weak current limits. Uniform \(L^1\) control together with convergence in measure permits concentration, including diffuse singular mass. No spatial derivative bound follows from (7) or (11).

The new conclusion is therefore a global independence statement for normalized ample approaches and a rank-one asymptotic harmonic Gram form. Producing a holomorphic invariant subbundle or removing singular concentration remains additional work; the Euler-zero prime-free selector is still unresolved.
