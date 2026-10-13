# Graded one-form connection

Research date: 2026-10-14. Status: complete derived argument, with independent review of the full statement and its inputs pending. This note strengthens the section-count restriction in [Tensor section trigger](tensor-section-trigger.md). It does not produce a twisted differential, prove nef semiampleness, or resolve unrestricted Hodge boundedness.

## Result

Let \(X\) be a smooth connected projective complex threefold with

\[
K_X\simeq\mathcal O_X,
\qquad
H^1(X,\mathcal O_X)=0.
\]

Let \(N\) be a nef Cartier divisor with \(\nu(N)=1\). If \(N\) is not semiample, then

\[
\boxed{
\dim_{\mathbf C}\bigoplus_{k\geq1}
H^0\bigl(X,\Omega_X^1\otimes\mathcal O_X(kN)\bigr)
\leq1.
}
\tag{1}
\]

Thus at most one positive twist has a nonzero one-form, and that space has dimension one. Equivalently, two linearly independent one-forms of the same positive twist, or nonzero one-forms of two distinct positive twists, force semiampleness.

For a nef rational Cartier divisor \(N\), the same assertion holds for the sum over positive integers \(k\) for which \(kN\) is Cartier. Indeed, if \(r\) is the least positive integer with \(rN\) Cartier, these integers are precisely the positive multiples of \(r\); apply (1) to \(rN\). Semiampleness and numerical dimension are unchanged by this replacement.

No assumption on \(c_2(X)N\) or simple connectedness is needed.

## Input

Write \(L=\mathcal O_X(N)\). Nonsemiampleness gives

\[
H^0(X,L^m)=0
\qquad(m>0).
\tag{2}
\]

Indeed, an effective positive multiple of a nef divisor on this threefold is semiample by threefold log abundance: for a nonzero effective divisor \(A\sim mN\) and sufficiently small positive rational \(\epsilon\), the klt pair \((X,\epsilon A)\) has nef adjoint divisor \(K_X+\epsilon A\sim_{\mathbf Q}\epsilon mN\). A nowhere-vanishing section would instead make \(L^m\) trivial, contradicting \(\nu(N)=1\).

We also use the established “Divisorial zero” statement in [Tensor section trigger](tensor-section-trigger.md): every nonzero section of an effective tensor representation \(E\) of \(\Omega_X^1\), twisted by \(L^m\) with \(m>0\), has no divisorial zero. Here it is needed only for \(E=\Omega_X^1\) and \(E=\Omega_X^2\).

Its input is [Lazić–Peternell, Theorem 2.10 and Theorem 6.1](https://epiga.episciences.org/4276/pdf). If a section has nonzero divisorial zero \(A\), its saturated line is \(\mathcal O_X(A-mN)\subset E\). Since \(\det E\simeq\mathcal O_X\), generic semipositivity makes \(mN-A\) pseudoeffective. The decomposition

\[
mN=A+(mN-A)
\]

then forces an effective rational numerical representative in numerical dimension one. Since \(H^1(X,\mathcal O_X)=0\), numerical equivalence of rational divisors upgrades to rational linear equivalence after clearing torsion. This contradicts (2). The argument excludes divisorial zeros, but allows a zero scheme of codimension at least two.

## Weighted differential identity

Suppose

\[
0\neq\alpha\in H^0(X,\Omega_X^1\otimes L^a),
\qquad
0\neq\beta\in H^0(X,\Omega_X^1\otimes L^b),
\qquad a,b>0.
\]

Choose local trivializations of \(L\) such that the coefficient one-forms satisfy

\[
\alpha_i=g_{ij}^{a}\alpha_j,
\qquad
\beta_i=g_{ij}^{b}\beta_j.
\tag{3}
\]

The usual Frobenius expressions glue to sections

\[
\alpha\wedge d\alpha\in H^0(X,K_X\otimes L^{2a}),
\qquad
\beta\wedge d\beta\in H^0(X,K_X\otimes L^{2b}).
\]

Both vanish by (2). There is also a weighted cross expression

\[
\Xi_i=a\alpha_i\wedge d\beta_i
+b\beta_i\wedge d\alpha_i.
\tag{4}
\]

Under (3), the additional terms are

\[
ab\,g_{ij}^{a+b}
\left(
\alpha_j\wedge d\log g_{ij}\wedge\beta_j
+\beta_j\wedge d\log g_{ij}\wedge\alpha_j
\right)=0.
\]

Consequently \(\Xi_i=g_{ij}^{a+b}\Xi_j\), so (4) defines a global section of \(K_X\otimes L^{a+b}\). Again (2) gives

\[
\alpha_i\wedge d\alpha_i=0,
\qquad
\beta_i\wedge d\beta_i=0,
\qquad
a\alpha_i\wedge d\beta_i+b\beta_i\wedge d\alpha_i=0.
\tag{5}
\]

## Independent pair

Assume first that \(\alpha\) and \(\beta\) are independent at the generic point. Their wedge is a nonzero section of

\[
\Omega_X^2\otimes L^{a+b}.
\]

By the divisorial-zero input, its zero set \(Z\) has codimension at least two. On \(U=X\setminus Z\), the coefficient forms \(\alpha_i,\beta_i\) are pointwise independent.

Locally on \(U\), complete them to a holomorphic coframe \(\alpha_i,\beta_i,\gamma_i\). The first two identities in (5) give holomorphic functions \(P,Q,R,S\) with

\[
d\alpha_i=P\alpha_i\wedge\beta_i+Q\alpha_i\wedge\gamma_i,
\qquad
d\beta_i=R\alpha_i\wedge\beta_i+S\beta_i\wedge\gamma_i.
\]

The third identity in (5) is exactly \(aS=bQ\). Hence

\[
\eta_i=\frac{R}{b}\alpha_i-\frac{P}{a}\beta_i-\frac{Q}{a}\gamma_i
\tag{6}
\]

satisfies

\[
d\alpha_i=a\eta_i\wedge\alpha_i,
\qquad
d\beta_i=b\eta_i\wedge\beta_i.
\tag{7}
\]

It is unique: the difference between two choices would wedge to zero with both independent one-forms \(\alpha_i\) and \(\beta_i\), and must therefore vanish. Thus (6) is independent of the auxiliary coframe and glues within each trivializing open subset of \(U\).

Differentiating (3) and using (7) shows that \(\eta_j+d\log g_{ij}\) satisfies both equations for the \(i\)-th trivialization. Uniqueness therefore gives

\[
\eta_i=\eta_j+d\log g_{ij}.
\tag{8}
\]

Each \(\eta_i\) is a holomorphic one-form away from \(Z\). Since \(X\) is smooth and \(\operatorname{codim}Z\geq2\), Hartogs extension applied to its coordinate coefficients extends it uniquely across \(Z\). The transition identity (8) persists by holomorphic continuation.

With the coefficient convention (3), the local operators

\[
\nabla_i=d-\eta_i
\]

therefore define a holomorphic connection on \(L\) over all of \(X\). Its curvature is the global closed holomorphic two-form \(-d\eta_i\). Chern–Weil theory represents \(c_1(L)_{\mathbf C}\), up to the conventional factor \(2\pi i\), by this form. Consequently

\[
c_1(L)_{\mathbf C}\in H^{2,0}(X)\cap H^{1,1}(X)=0.
\tag{9}
\]

This is the line-bundle case of [Atiyah, *Complex analytic connections in fibre bundles*, Theorem 4, p. 192](https://www.ams.org/journals/tran/1957-085-01/S0002-9947-1957-0086359-5/S0002-9947-1957-0086359-5.pdf), *Transactions of the American Mathematical Society* 85 (1957), 181–207. Equivalently, (8) makes the Čech cocycle \(\{d\log g_{ij}\}\) a coboundary in \(H^1(X,\Omega_X^1)\), so its first Chern class vanishes directly.

Only vanishing of the complex or rational first Chern class is asserted; integral torsion is immaterial. It implies numerical triviality of \(N\), contradicting \(\nu(N)=1\). Thus an independent pair cannot occur. In the stated threefold setting, Serre duality and Hodge symmetry also give \(H^0(X,\Omega_X^2)=0\), so this connection would actually be flat.

## Collinear pair

Assume instead that \(\alpha\) and \(\beta\) generate the same line at the generic point. Their corresponding injections are

\[
L^{-a}\longrightarrow\Omega_X^1,
\qquad
L^{-b}\longrightarrow\Omega_X^1.
\tag{10}
\]

Both images are saturated. To check the point that involves codimension two, trivialize the source locally and write its image generator as a vector \(s\) of holomorphic functions. A section of the saturation has the form \(fs\), with \(f\) meromorphic. If \(fs\) is holomorphic, the absence of a divisorial zero of \(s\) excludes every divisorial pole of \(f\). Normality then makes \(f\) holomorphic. This proves saturation on all of the open set, including the zero scheme of \(s\).

A saturated subsheaf of a torsion-free sheaf is determined by its generic subspace. Thus the two images in (10) coincide, giving

\[
L^{-a}\simeq L^{-b},
\qquad
L^{a-b}\simeq\mathcal O_X.
\tag{11}
\]

If \(a\ne b\), then (11) contradicts \(\nu(N)=1\). Hence \(a=b\). The two maps in (10) now differ by an automorphism of the same line bundle, which is a nonzero global holomorphic function on connected projective \(X\), hence a constant. The forms are therefore linearly dependent over \(\mathbf C\).

Every pair of nonzero homogeneous elements of the direct sum in (1) is consequently in the same degree and proportional. This proves (1).

## Scope

The previous tensor-section argument allowed two independent sections of a fixed positive twist of the rank-three cotangent bundle. The weighted identity and the resulting holomorphic connection exclude that possibility and also exclude two occupied positive degrees. The proof does not use the canonical-singularity, algebraic-integrability, or transverse-classification deductions in the foliation notes.

The residual possibility is a single one-dimensional space in a single positive degree, or complete vanishing. Neither alternative supplies the sections needed for semiampleness, so the original Hodge-boundedness problem remains open in this route.
