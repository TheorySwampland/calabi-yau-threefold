# Regular locus periods and a metric one form gap

Date: 2026-11-01. Status: new deduction using an ordinary 2025 topology preprint; independent review remains pending. No analytic realization or diameter selection is proved.

## Result

The one-form gap needed for the curvature correction can be obtained without assuming an analytic realization of the metric limit. The additional input is the local regular-locus homology theorem of Sun–Wang–Zhang, stated precisely below. It makes the real first homology of the regular locus vanish when that of the whole compact limit vanishes.

**Theorem 1.** Fix \(D<\infty\). For the smooth strict CY threefolds in the [specified class](../input/56-calabi-yau-threefold-deformation-finiteness.md), equipped with Ricci-flat Kähler metrics satisfying

\[
\int_X\omega^3=1,\qquad \operatorname{diam}(X,g)\le D,
\tag{1}
\]

there is \(\lambda(D)>0\) such that every smooth real or complex one-form \(u\) satisfies

\[
\|du\|_2^2+\|d^*u\|_2^2\ge\lambda(D)\|u\|_2^2.
\tag{2}
\]

This theorem uses the stated local-homology result as an ordinary literature input. The source discrepancy identified at the end of this note concerns a different, unused remark. The proof here does not assume a general identification of RCD analytic and topological first cohomology.

The complex structure is used only to give \(b_1(X)=2h^1(X,\mathcal O_X)=0\). The argument below stays in the Ricci-flat, noncollapsed setting with smooth convergence on the Einstein regular locus; it does not assert the full Hodge–Betti continuity conjecture for arbitrary bounded-Ricci limits.

## Source input

Let \(Z\) be a compact noncollapsed GH limit of the metrics in (1), and write \(U=Z^{\rm reg}\), \(S=Z\setminus U\). The usual Einstein-limit package gives smooth metric convergence on compact subsets of \(U\), zero volume of \(S\), and \(\dim_{\rm H}S\le2\). In particular \(S\) has zero \(2\)-capacity, as in [the retained capacity argument](metric-projective-limit.md#bounded-holomorphic-functions-become-lipschitz).

The topology input is [Sun–Wang–Zhang, *On the local topology of non-collapsed Ricci bounded limit spaces*, arXiv:2505.02630v1, 2025-05-05](https://arxiv.org/html/2505.02630v1). Their \(\mathcal M(n,v)\) assumes a two-sided Ricci bound and a uniform lower volume ratio on local balls. Their results supply:

* Theorem 1.1: fixed \(t,N>0\) bound the exponent of the image of \(H_1(B_t(p)\cap U,\mathbf Z)\) in \(H_1(B_1(p)\cap U,\mathbf Z)\).
* Lemma 2.5: regular endpoints can be joined by a minimizing geodesic in the effective regular locus.
* Lemma 3.6: a null-homologous loop in an effective regular set decomposes, in regular-locus homology, into finitely many loops lying in balls of radius \(16\delta/\ell\), where \(\ell>0\) is fixed and the effective scale \(\delta\) may be made arbitrarily small.

The last assertion retains the source's null-homology hypothesis and does not require every regular loop to be null-homotopic. Only these three statements are used from that preprint.

[Pan–Wei, arXiv:1904.06877v2, Theorem A](https://arxiv.org/pdf/1904.06877v2#page=1), makes \(Z\) semi-locally simply connected. Thus its ordinary and revised fundamental groups agree. [Sormani–Wei, Theorem 1.1](https://web.math.ucsb.edu/~wei/paper/Sormani-Wei2001.pdf#page=2), then gives a surjection

\[
\pi_1(X_i)\twoheadrightarrow\pi_1(Z)
\tag{3}
\]

for all sufficiently late members of the converging sequence. Consequently \(H_1(Z,\mathbf Z)\) is a quotient of the finite group \(H_1(X_i,\mathbf Z)\), and in particular is torsion. No uniform bound for its order is needed below.

## Torsion on the entire regular locus

**Lemma 2.** In the setting above,

\[
H_1(U,\mathbf R)=0.
\tag{4}
\]

**Proof.** Rescale all distances by one fixed factor so that \(\operatorname{diam}Z<1/4\). Ricci-flatness is unchanged, and Bishop–Gromov comparison plus the fixed positive volume supply a number \(v>0\) for which the rescaled pointed spaces lie in \(\mathcal M(6,v)\). Every unit ball centered on \(Z\) is now the whole space. This rescaling is only for the topology argument.

Let \(\gamma\) be a loop in \(U\). Its compact image lies in an effective regular set \(\mathcal R_{\epsilon,\delta_0}\) for some \(\delta_0>0\). By (3), its image in \(H_1(Z,\mathbf Z)\) is torsion. Choose an integer \(m>0\) for which the repeated loop \(m\gamma\) is null-homologous in \(Z=B_1(p)\).

Let \(t,C\) be given by the local-homology theorem, and take \(N=\operatorname{lcm}(1,\ldots,\max\{1,\lceil C\rceil\})\). This common integer annihilates every group whose exponent is at most \(C\). Choose \(0<\delta\le\delta_0\) sufficiently small that

\[
16\delta/\ell<t,
\]

and satisfy the other upper bound on \(\delta\) in Lemma 3.6. Apply that lemma to \(m\gamma\); the whole loop lies in some \(B_r(p)\) with \(r<1\), since the diameter is below \(1/4\). It gives a finite homology identity in \(U\),

\[
m[\gamma]=\sum_j[\gamma_j],
\qquad \gamma_j\subset B_t(q_j)\cap U.
\tag{5}
\]

Theorem 1.1 kills each image \([\gamma_j]\in H_1(U,\mathbf Z)\) by the same integer \(N\), because \(B_1(q_j)=Z\). Multiplying (5) gives \(Nm[\gamma]=0\). Thus every integral loop class is torsion. The regular locus is path connected by the regular-geodesic statement, so its first homology is generated by loop classes. Tensoring with \(\mathbf R\) proves (4). ∎

The proof does not infer \(H_1(U)=0\) integrally and does not require a surjection \(\pi_1(U)\to\pi_1(Z)\). It only uses that each regular loop has a torsion image in the whole space and that null-homology can be moved to small regular loops.

## A bounded parallel form has a harmonic primitive

**Lemma 3.** Every bounded parallel real one-form \(\sigma\) on \(U\) is zero.

**Proof.** The form is closed. By (4) and ordinary de Rham theory on the smooth manifold \(U\), it has a globally defined smooth primitive \(f\), with \(df=\sigma\). The regular-geodesic property gives, for \(x,y\in U\),

\[
|f(x)-f(y)|\le\|\sigma\|_\infty d_Z(x,y).
\tag{6}
\]

Indeed, both regular endpoints belong to some common effective regular scale, and the cited minimizing geodesic stays in \(U\). Since \(U\) is dense, \(f\) extends to a Lipschitz function on compact \(Z\).

Parallelness also gives \(d^*\sigma=0\), so \(f\) is harmonic on \(U\). Let \(\chi_j\) be the capacity cutoffs vanishing near \(S\), with \(\|d\chi_j\|_2\to0\). Testing the harmonic equation with \(\chi_j\varphi\), for a Lipschitz test function \(\varphi\), introduces an error bounded by

\[
\|\varphi\|_\infty\|df\|_2\|d\chi_j\|_2\longrightarrow0.
\]

Thus \(f\) is weakly harmonic on all of \(Z\). Taking \(f\) itself as a test function yields \(\int_Z|df|^2=0\). Hence \(f\) is constant and \(\sigma=0\). ∎

The same argument applies to bounded closed and coclosed regular one-forms whenever the stated smooth regular-locus and capacity package is available. Only parallel forms are needed for the Ricci-flat sequence below. No local analytic coordinates, holomorphic differential extension, or RCD de Rham comparison is invoked.

## Proof of the uniform gap

If Theorem 1 failed, choose a sequence satisfying (1) and real first eigenforms \(u_i\), normalized by \(\|u_i\|_2=1\), with eigenvalues \(\lambda_i\to0\). The fixed volume and diameter give noncollapse and a compact GH subsequence.

On a Ricci-flat manifold the one-form Hodge Laplacian is the connection Laplacian. Therefore

\[
\|\nabla u_i\|_2^2=\lambda_i\longrightarrow0.
\tag{7}
\]

Kato domination of its heat semigroup by the scalar heat semigroup, together with the uniform scalar heat bounds from (1), gives \(\|u_i\|_\infty\le C(D)\). One may apply the time-one heat operator to the eigenvalue equation, exactly as in [the earlier gap proof](metric-form-correction.md#a-one-form-gap-at-the-supplied-analytic-limit).

Smooth convergence on regular compact subsets and elliptic estimates then give a smooth limiting parallel one-form \(\sigma\) on \(U\). It is bounded. It is also nonzero: a compact regular core has complement of arbitrarily small limiting volume, and the uniform supremum bound prevents the unit \(L^2\)-mass from escaping into that complement. This contradicts Lemma 3. The contradiction proves (2). ∎

Thus the Dirac iteration and regularity-scale summation already proved in [metric-form-correction.md](metric-form-correction.md) may use (2) in place of the realization-specific spectral gap. For forms \(\alpha_i\) with the previously stated boundedness and small type-error properties, their \(L^q\) curvature correction, \(1<q<4\), no longer needs an analytic realization merely to control one-forms. Constructing the required global projective map or positive integral class still needs its own geometric input.

## Source discrepancy and scope

The 2025 source is an ordinary preprint, not one of the three specially authorized inputs. Its Theorem 1.1 and Lemmas 2.5 and 3.6 are used as stated; this note does not independently reprove them.

There is a specific error in an unused part of that source. Remark 4.3, printed p. 13, equation (4.11), asserts nonzero real first cohomology for the regular part of the standard Kummer quotient \(T^4/\{\pm1\}\). In fact the free double cover

\[
T^4\setminus T^4[2]\longrightarrow (T^4/\{\pm1\})^{\rm reg}
\]

identifies the downstairs real first cohomology with the invariant part of \(H^1(T^4\setminus T^4[2],\mathbf R)=\mathbf R^4\). The involution acts as minus the identity, so that invariant part is zero. The PDF contains the same assertion as the HTML; this is not a rendering issue. The error does not enter the three source statements used in the proof above. In particular, the positive-Ricci hypothesis of the source's Corollary 1.5 is not silently applied to the Ricci-flat sequence.

The new bridge removes analytic realization from this one-form estimate. It does not establish local \(\partial\bar\partial\)-exactness of the Kähler form, which concerns degree-two periods, nor a normal analytic or Kähler structure on every GH limit. It also does not choose bounded-diameter representatives across all deformation classes. The global finiteness proposition therefore remains unresolved.
