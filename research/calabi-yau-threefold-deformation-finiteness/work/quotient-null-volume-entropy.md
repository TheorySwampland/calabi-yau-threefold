# A common absolutely continuous measure of maximal entropy

Date: 2026-10-16. Status: new derived dynamical consequence of the full-pencil theorem. In the one-point quotient case, one fixed restriction of Calabi–Yau volume is a measure of maximal entropy for every loxodromic element of the actual group. Its complex Lyapunov spectrum has one zero exponent, and the measured null line is precisely that zero-exponent line. No ergodicity, uniqueness of the maximal-entropy measure, or full-volume assertion is included.

## Input and statement

Let \(X\) be the accepted residual projective Calabi–Yau threefold and \(G\) its countable non-elementary automorphism group. Fix a nowhere-vanishing holomorphic three-form \(\Omega\), and normalize its smooth positive volume measure to a probability \(m\). An automorphism satisfies

\[
g^*\Omega=\kappa_g\Omega,\qquad |\kappa_g|=1,
\qquad g^*m=m.
\tag{1}
\]

The modulus follows by integration over compact \(X\).

Assume the continuous quotient is a point. The [full-pencil theorem](quotient-null-full-pencil.md) supplies a measurable set \(E\), with \(m(E)>0\), on which the density of the linear family \(L(W)\) is nondegenerate:

\[
\ell_x(M)=A_xMA_x^*,
\qquad \operatorname{rank}_{\mathbf C}A_x=2.
\tag{2}
\]

Off \(E\) the entire pencil vanishes, modulo a volume-null set. Every actual Green current and the common curve current \(R_*\) have trace measure equivalent to \(m|_E\). Equivariance of \(L\) makes \(E\) invariant modulo null sets. Since \(G\) is countable, remove one invariant null set and use an invariant measurable version of \(E\).

Define

\[
\nu=\frac{\mathbf1_E\,m}{m(E)}.
\tag{3}
\]

This is an absolutely continuous \(G\)-invariant probability measure.

**Theorem.** Let \(g\in G\) be loxodromic, with expanding Green eigenvalue \(\lambda_g>1\). Then at \(\nu\)-almost every point the complex Lyapunov spectrum of \(Dg\), with complex multiplicity, is

\[
\boxed{\quad
\left(\frac12\log\lambda_g,\ 0,\ -\frac12\log\lambda_g\right).
\quad}
\tag{4}
\]

The common measured null line equals the zero-exponent Oseledets line. Moreover,

\[
\boxed{\quad h_\nu(g)=h_{\mathrm{top}}(g)=\log\lambda_g.\quad}
\tag{5}
\]

In particular, the same measure (3) is a measure of maximal entropy for all loxodromic \(g\in G\), including all their inverses. Countability permits all the almost-everywhere assertions in (4) to hold simultaneously on one full-\(\nu\)-measure set.

## A recurrence lemma for a measurable metric

We first isolate why no logarithmic integrability of a measurable coframe or its inverse is needed.

**Lemma.** Let \(f\) preserve a probability measure, and let \(C\) be an invertible linear cocycle with integrable logarithms of its norm and inverse. Suppose a measurable invariant complex line \(\mathcal A\) has a finite, positive measurable Hermitian norm \(|\cdot|_q\) satisfying

\[
|C_xv|_{q,fx}=e^a|v|_{q,x}.
\tag{6}
\]

Then its Lyapunov exponent in a background norm is \(a\), almost everywhere. If the cocycle is the restriction of an ambient integrable cocycle, the line is contained in the ambient Oseledets subspace for exponent \(a\).

**Proof.** Relative to the background norm on this line, write \(|v|_{q,x}=b(x)|v|_x\), where \(0<b(x)<\infty\). The sets

\[
K_j=\{j^{-1}\le b(x)\le j\}
\tag{7}
\]

exhaust the space modulo a null set. Almost every point in each \(K_j\) returns to \(K_j\) infinitely often in positive and negative time.

For a point \(x\in K_j\) with such returns \(n_k\to+\infty\), equation (6) yields

\[
\frac1{n_k}\log\frac{|C_x^{n_k}v|_{f^{n_k}x}}{|v|_x}
=a+\frac{\log b(x)-\log b(f^{n_k}x)}{n_k}
\longrightarrow a.
\tag{8}
\]

Oseledets' theorem gives the full forward limit, so it equals this subsequential limit. The negative-time return argument gives the same exponent when the logarithmic growth is divided by negative time. At an ambient Oseledets regular point, a vector with nonzero components in several distinct Oseledets subspaces has forward rate equal to their largest exponent and negative-time rate equal to their smallest exponent. Since both rates are \(a\), only the exponent-\(a\) component can occur. \(\square\)

The comparison function \(b\) in this proof may be unbounded and may have nonintegrable \(\log b\). Recurrence uses only its finiteness and positivity.

## The Green covector line determines the exponent

Fix \(g\) and abbreviate \(\lambda=\lambda_g\). Its two Green currents satisfy

\[
g^*T_+=\lambda T_+,\qquad
g^*T_-=\lambda^{-1}T_-.
\tag{9}
\]

By (2), their densities are positive rank-one forms at almost every point of \(E\), and their covector lines are distinct there. Write measurably

\[
T_+(x)=i\,a_+(x)\wedge\overline{a_+(x)},\qquad
T_-(x)=i\,a_-(x)\wedge\overline{a_-(x)}.
\tag{10}
\]

The local choices \(a_\pm\) are determined up to phase. Declaring each \(a_\pm(x)\) to have norm one therefore gives an intrinsic measurable Hermitian norm on its covector line \(\mathcal A_\pm\).

Use the forward cotangent cocycle

\[
C_x=(Dg_x^{-1})^*:
T_x^{*\,1,0}X\longrightarrow T_{gx}^{*\,1,0}X.
\tag{11}
\]

The first identity in (9) says

\[
Dg_x^*a_+(gx)=\lambda^{1/2}e^{i\theta_+(x)}a_+(x).
\tag{12}
\]

Thus (11) preserves \(\mathcal A_+\) and scales its measurable norm by \(\lambda^{-1/2}\). Similarly it preserves \(\mathcal A_-\) and scales its norm by \(\lambda^{1/2}\).

The ambient cocycle (11) and its inverse are bounded in any fixed smooth metric, because \(g\) is a diffeomorphism of compact \(X\). The recurrence lemma therefore applies to both lines and gives the distinct cotangent exponents

\[
-\frac12\log\lambda,\qquad \frac12\log\lambda.
\tag{13}
\]

The complex determinant cocycle has zero exponent by (1). Consequently the third complex cotangent exponent is zero. The tangent cocycle has the negatives of the cotangent exponents, giving exactly (4). Complex linearity makes every complex exponent occur twice in the underlying real tangent bundle.

Let \(E^0_g\) be the zero-exponent tangent line. The invariant tangent–cotangent pairing shows that an Oseledets covector of exponent \(a\) annihilates tangent subspaces whose exponent differs from \(-a\): apply the pairing in positive and negative time and use the corresponding exponential rates. Both lines in (13) therefore annihilate \(E^0_g\). Their common annihilator has complex dimension one by (2), so

\[
E^0_g
=\ker a_+\cap\ker a_-
=\ker T_+\cap\ker T_-
=\ker\ell
\quad \nu\text{-almost everywhere}.
\tag{14}
\]

The last line is the direction of \(R_*\), by the geometric product and common-carrier conclusions of the full-pencil theorem. Thus all the loxodromic elements have the same measured zero-exponent line, although their stable and unstable lines can differ.

## Entropy and the cohomological upper bound

The measure \(\nu\) is absolutely continuous relative to smooth volume, and \(g\) is smooth. Pesin's entropy formula applies without an ergodicity assumption. A primary proof with precisely the absolutely continuous hypothesis is [Mañé, *A proof of Pesin's formula*, pp. 95–96](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/99FF7E606E946F18BE42244090483E70/S0143385700001188a.pdf/div-class-title-a-proof-of-pesin-s-formula-div.pdf#page=1). Equation (4), with real multiplicities, gives

\[
h_\nu(g)
=\int_E 2\left(\frac12\log\lambda\right)d\nu
=\log\lambda.
\tag{15}
\]

For completeness, the matching upper bound needs only the accepted residual cohomological spectrum and Gromov's graph-volume estimate. Replace \(g\) by a positive power if needed to arrange the spectrum

\[
\lambda,\lambda^{-1},1,1
\quad\text{on }H^{1,1}(X,\mathbf R).
\tag{16}
\]

This power reduction does not affect the conclusion, since both metric and topological entropy scale by that power, as do the Lyapunov exponents and \(\log\lambda\).

For a Kähler class \(H\), decompose

\[
H=H_++H_-+H_0,\qquad
g^*H_\pm=\lambda^{\pm1}H_\pm,\qquad
g^*H_0=H_0.
\]

Write \(\Gamma_n\) for the \(n\)-step orbit graph. The class induced on it by the product Kähler form is

\[
S_n=\sum_{j=0}^{n-1}(g^j)^*H
=a_nH_++b_nH_-+nH_0,
\qquad
a_n=O(\lambda^n),\quad b_n=O(1).
\tag{17}
\]

Invariance of triple intersection under \(g^*\) kills every triple product whose eigenvalue product is not one. In particular the only possible contributions to \(S_n^3\) are the terms \(H_+H_-H_0\) and \(H_0^3\). Hence

\[
\operatorname{Vol}(\Gamma_n)
=O(n\lambda^n+n^3).
\tag{18}
\]

The harmless factorial depends on the convention for Kähler volume. [Gromov, *On the entropy of holomorphic maps*, §§1–3](https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/1024.pdf#page=4), bounds topological entropy by the exponential growth rate of these orbit-graph volumes. Therefore

\[
h_\nu(g)\le h_{\mathrm{top}}(g)
\le \limsup_{n\to\infty}\frac1n
       \log\operatorname{Vol}(\Gamma_n)
\le\log\lambda.
\tag{19}
\]

Together with (15), this proves (5). Equivalently, the accepted dynamical degrees are \(d_1(g)=d_2(g)=\lambda\), and the usual Gromov–Yomdin formula gives the same upper bound.

## Scope of the dynamical bridge

The measure (3) has a constant positive density on \(E\) and zero density on its complement. It is equivalent to the trace of \(R_*\), but it is constructed from ambient Calabi–Yau volume, not by declaring a Kähler trace of \(R_*\) invariant. The latter declaration would generally be incorrect.

Neither (4) nor (5) shows that \(m(X\setminus E)=0\), that \(E\) contains an open set, or that \(\nu\) is ergodic. An ergodic decomposition of \(\nu\) consists almost everywhere of maximal-entropy measures for a fixed \(g\), by entropy affinity and (5); its individual components need not be absolutely continuous. The statement that the same \(\nu\) is maximal for every loxodromic element does not imply a common ergodic decomposition for the whole group.

The zero exponent in (4) is essential. This is not a hyperbolic measure in the sense requiring every exponent to be nonzero. It supplies no uniform partial hyperbolicity, compact center leaf, holomorphic center foliation, or algebraic quotient. Surface Kummer-rigidity theorems cannot be applied to this threefold solely from (5).

What has changed is the available dynamical input: the residual measured null structure now carries a common absolutely continuous maximal-entropy probability, an explicit Lyapunov spectrum, and a common measurable center line. A rigidity theorem that handles this center direction and the non-elementary group action would directly address the remaining null obstruction without first proving global coefficient continuity of the pencil.
