# A branched pencil with singular amplitude

Date: 2026-10-16. Status: an explicit local model and a noncompact volume-preserving group action. The full closed positive conic pencil can have Hölder potentials and fail ambient \(L^2\) regularity. For the double-branch model its common square is smooth and nonvanishing, and its null direction has trivial derivative scaling. This does not give a counterexample to the existence of an open smooth patch.

## Construction

Fix an integer \(m\ge2\), put \(\beta=1/m\), and work on
\[
Y=\mathbf C_z\times\mathbb H_w\times\mathbf C_t,
\qquad
\Omega=dz\wedge dw\wedge dt,
\tag{1}
\]
where \(\mathbb H\) is the upper half-plane. For this local calculation use \(dd^c=i\partial\bar\partial\). A different positive normalization only rescales the currents.

For \(M\in\operatorname{Sym}_2(\mathbf R)\), set
\[
\begin{aligned}
q_M(w)&=M_{11}+2M_{12}\operatorname{Re}w+M_{22}|w|^2,\\
u_M(z,w,t)&=|z|^{2\beta}q_M(w),\\
L(M)&=dd^cu_M.
\end{aligned}
\tag{2}
\]
These are single-valued real potentials. They are locally \(C^{2\beta}\), with the Lipschitz interpretation when \(m=2\).

On a simply connected region with \(z\ne0\), choose a branch and write
\[
F=\begin{pmatrix}z^\beta\\z^\beta w\end{pmatrix},
\qquad u_M=F^*MF.
\tag{3}
\]
Changing the branch multiplies both entries by the same unit complex number. Consequently the potential and pencil are independent of the branch.

For \(M\ge0\), the potential is plurisubharmonic off \(z=0\) by (3), and its continuous extension across \(z=0\) is plurisubharmonic. Equivalently, a positive rank-one matrix \(qq^{\mathsf T}\) gives
\[
u_{qq^{\mathsf T}}
=|z|^{2\beta}|q_1+q_2w|^2;
\]
the logarithm is plurisubharmonic where defined, and exponentiation and continuous extension give the same conclusion. Decomposition of a positive matrix into rank-one matrices handles every \(M\ge0\). Thus \(L\) is a linear pencil of closed currents, positive on the full positive-semidefinite cone.

Define on \(z\ne0\)
\[
a=\beta z^{\beta-1}dz,\qquad
b=\beta wz^{\beta-1}dz+z^\beta dw.
\tag{4}
\]
Then
\[
L(M)
=iM_{11}a\wedge\bar a
 +iM_{12}(a\wedge\bar b+b\wedge\bar a)
 +iM_{22}b\wedge\bar b.
\tag{5}
\]
The two covectors are complex linearly independent there, because
\[
a\wedge b=\beta z^{2\beta-1}dz\wedge dw.
\tag{6}
\]
Thus (5) is a nondegenerate congruence pencil almost everywhere, with common kernel \(\mathbf C\partial_t\).

Every coefficient in (5) is locally integrable across \(z=0\). The worst order is \(|z|^{2\beta-2}\), whose planar integral is finite for \(\beta>0\). Differentiating (2) distributionally gives exactly these densities: the boundary flux of \(|z|^{2\beta}\) across \(|z|=\varepsilon\) tends to zero with \(\varepsilon^{2\beta}\), and the lower-order mixed derivatives are integrable. In particular, the currents have absolutely continuous coefficients and no divisor term.

## The square and the amplitude

Let
\[
R=L(E_{11})\wedge L(E_{22}).
\]
On \(z\ne0\), direct calculation gives
\[
\boxed{
R=\beta^2|z|^{4\beta-2}
 (i\,dz\wedge d\bar z)\wedge(i\,dw\wedge d\bar w).
}
\tag{7}
\]
This coefficient is locally integrable across \(z=0\). Formula (7) is also the global Bedford–Taylor product on \(Y\). Indeed the potentials are locally bounded, so their products put no mass on the analytic divisor; their restriction off that divisor already equals (7). The bounded-potential construction and its relation to non-pluripolar products are recalled in [Boucksom–Eyssidieux–Guedj–Zeriahi, §1.2](https://arxiv.org/pdf/0812.3674#page=4).

For every \(M,N\in\operatorname{Sym}_2(\mathbf R)\), polarization gives
\[
\begin{aligned}
L(M)^2&=2\det(M)\,R,\\
L(M)\wedge L(N)
&=(M_{11}N_{22}+M_{22}N_{11}-2M_{12}N_{12})R.
\end{aligned}
\tag{8}
\]
The same identities across the divisor follow by the bounded-potential product and linearity. In particular, every positive rank-one member has zero square. The quadratic form in (8) is the usual Lorentz determinant form on \(\operatorname{Sym}_2(\mathbf R)\).

Use the flat coordinate Hermitian metric to define the amplitude
\[
\begin{aligned}
f&=\operatorname{tr}L(I)=|a|^2+|b|^2\\
 &=\beta^2(1+|w|^2)|z|^{2\beta-2}+|z|^{2\beta}.
\end{aligned}
\tag{9}
\]
On every compact \(w\)-region,
\[
f\asymp |z|^{2\beta-2}
\quad\text{as }z\longrightarrow0.
\]
The planar radial integral therefore proves the exact threshold
\[
\boxed{
f\in L^p_{\mathrm{loc}}\text{ across }z=0
\quad\Longleftrightarrow\quad
p<\frac1{1-\beta}=\frac m{m-1},
}
\tag{10}
\]
for positive finite \(p\). Equality at the threshold gives logarithmic divergence. In particular, \(f\notin L^2_{\mathrm{loc}}\) for every \(m\ge2\).

For the double-branch case \(m=2\), formula (7) becomes
\[
R=\frac14
(i\,dz\wedge d\bar z)\wedge(i\,dw\wedge d\bar w),
\tag{11}
\]
which is smooth and nonvanishing on all of \(Y\). Thus even a smooth full-support common square does not force the pencil amplitude into \(L^2\).

This does not contradict the conditioning-truncation estimate in [quotient-null-pencil-amplitude.md](quotient-null-pencil-amplitude.md). If \(\lambda_1\ge\lambda_2>0\) are the nonzero eigenvalues of \(L(I)\) off the divisor, then
\[
\lambda_1\lambda_2
=|a\wedge b|^2
=\beta^2|z|^{4\beta-2},
\qquad
\frac{\lambda_1\lambda_2}{f^2}\asymp |z|^2.
\tag{12}
\]
Since \(\lambda_1/f\to1\), it follows that \(\lambda_2/f\asymp|z|^2\). The normalized shape approaches a rank-one degeneration at the divisor, and each fixed nondegeneracy truncation excludes a neighborhood of it. The actual \(L^2\) estimate on those truncations is fully compatible with (10).

All the hypotheses used to prove the [weighted fractional estimate](quotient-null-pencil-besov.md) hold locally here. Consequently that estimate and its almost-everywhere quadratic-mean rate also coexist with the amplitude singularity.

## Volume-preserving congruence dynamics

For
\[
C=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in SL_2(\mathbf R),
\]
define
\[
\boxed{
g_C(z,w,t)=
\left(
z(a+bw)^m,\;
\frac{c+dw}{a+bw},\;
t(a+bw)^{2-m}
\right).
}
\tag{13}
\]
The denominator never vanishes on \(\mathbb H\), and the exponents are integers. Hence these are holomorphic automorphisms of \(Y\), with inverse \(g_{C^{-1}}\). Direct substitution gives \(g_C\circ g_D=g_{CD}\).

The complex Jacobian determinant is
\[
(a+bw)^m\cdot(a+bw)^{-2}
\cdot(a+bw)^{2-m}=1.
\]
Therefore
\[
g_C^*\Omega=\Omega.
\tag{14}
\]
The potential identity is equally direct:
\[
u_M\circ g_C=u_{C^{\mathsf T}MC}.
\]
It follows that
\[
\boxed{
g_C^*L(M)=L(C^{\mathsf T}MC),
\qquad g_C^*R=R.
}
\tag{15}
\]
This is exact congruence covariance for the full real pencil. In particular, it is available for non-elementary subgroups of \(SL_2(\mathbf R)\); no arbitrary measurable rescaling has been inserted.

For \(C=\operatorname{diag}(\lambda,\lambda^{-1})\), \(\lambda>1\), one obtains
\[
g_C(z,w,t)=(\lambda^m z,\lambda^{-2}w,\lambda^{2-m}t)
\tag{16}
\]
and
\[
g_C^*L(E_{11})=\lambda^2L(E_{11}),
\quad
g_C^*L(E_{22})=\lambda^{-2}L(E_{22}),
\quad
g_C^*L(E_{12}+E_{21})=L(E_{12}+E_{21}).
\tag{17}
\]
For \(m=2\), the derivative on the common null line \(\mathbf C\partial_t\) is exactly the identity for the entire action (13), not just for this diagonal element. Thus the double-branch model retains smooth common square, invariant smooth holomorphic volume, zero null-direction scaling, and the expanding and contracting Lorentz eigenvalues, while its pencil density fails \(L^2\) at the divisor.

## What this model excludes

The model rules out an unconditional ambient \(L^2\) conclusion from local closedness, the full positive Veronese pencil, Hölder potentials, zero null squares, and absolute continuity. The double-branch case shows that adding a smooth common square and the local volume-preserving congruence action does not repair that conclusion.

It does not rule out the existence of a smooth nondegenerate open patch: the pencil is smooth on \(z\ne0\). Nor does it realize the compact residual Calabi–Yau hypotheses, the global cohomology constraints, or the exclusion of effective null divisors. The model is noncompact, its smooth invariant volume has infinite total mass, and its degeneration occurs on the explicit invariant divisor \(z=0\).

Accordingly, the open-patch problem remains separate. The new angular-cone theorem handles arbitrary amplitude once whole-neighborhood angular control is available. Neither this model nor the weighted fractional estimate settles whether the actual compact setting must provide such a neighborhood.
