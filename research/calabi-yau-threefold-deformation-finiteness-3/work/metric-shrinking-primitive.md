# Bounded approximate primitives on shrinking metric neighborhoods

Date: 2026-11-01. Status: a new shrinking-scale approximation theorem, awaiting independent review. An exact local primitive on one fixed neighborhood is not produced.

## Result

Let \(Z\) be a compact noncollapsed GH limit of volume-normalized, bounded-diameter Ricci-flat strict Calabi–Yau threefolds. Write \(U=Z^{\rm reg}\), \(S=Z\setminus U\), and let \(\omega\) be the parallel limiting Kähler form on \(U\). No analytic realization is assumed.

**Theorem 1.** Fix \(p\in Z\) and a sequence \(r_j\downarrow0\) for which

\[
(Z,r_j^{-1}d,p)\longrightarrow(C(Y),d_C,o)
\tag{1}
\]

is a tangent-cone convergence. After a subsequence and a slow diagonal choice, there are smooth regular one-forms \(A_j\), supported in \(B_{4r_j}(p)\cap U\), such that

\[
\|A_j\|_\infty\le Cr_j,
\tag{2}
\]

\[
\left\|\nabla A_j-\frac12\omega\right\|_{L^4(B_{r_j}(p)\cap U)}
=o(r_j^{3/2}).
\tag{3}
\]

In (3), \(\omega\) is viewed as the skew covariant two-tensor \((X,Y)\mapsto\omega(X,Y)\). Consequently,

\[
\|d_UA_j-\omega\|_{L^4(B_{r_j})}
+\|d_U^*A_j\|_{L^4(B_{r_j})}
=o(r_j^{3/2}),
\tag{4}
\]

and

\[
\|d_UA_j-\omega\|_{L^2(B_{r_j})}
+\|d_U^*A_j\|_{L^2(B_{r_j})}
=o(r_j^3).
\tag{5}
\]

The construction allows singular links. It supplies actual approximate primitives on neighborhoods of the actual limit, not just a formula on its tangent cone. The domains shrink with \(j\); this is not approximation by exact forms on one fixed domain.

The same construction applies to smooth approximating manifolds along a chosen pointed convergence to a Kähler cone. All tolerances are chosen on that fixed cone before taking the approximating index sufficiently large. No uniform modulus over all possible tangent cones is claimed.

## Critical cutoff on the cone

The tangent cone is itself a noncollapsed Ricci-flat limit of real dimension six. On every bounded region its singular set has finite \(\mathcal H^2\)-measure, by [Jiang–Naber, *L² curvature bounds on manifolds with bounded Ricci curvature*, arXiv:1605.05583v2, Theorem 1.15(2)](https://arxiv.org/pdf/1605.05583v2#page=6). The paper was [published in Annals of Mathematics 193 (2021)](https://annals.math.princeton.edu/2021/193-1/p02). The local volume upper bound is \(\mu_C(B_s(x))\le Cs^6\).

These give critical \(W^{1,4}\)-capacity zero on bounded pieces of the singular set. The endpoint construction is the nested-cutoff averaging argument in [metric-bounded-transgression.md](metric-bounded-transgression.md#critical-capacity-of-the-singular-set): finite \(\mathcal H^2\) gives uniformly bounded fourth-power cutoff energies, disjoint nested gradient supports permit averaging, and the averaged energies tend to zero. This uses finite measure, not just the inequality \(\dim_{\rm H}S_C\le2\).

Choose smooth regular cutoffs \(0\le\chi_k\le1\) near \(\overline B_{5/2}(o)\), vanishing near the cone singular set there, with

\[
\chi_k\to1\text{ on }C(Y)^{\rm reg},
\qquad
\|d\chi_k\|_{L^4(B_{5/2})}\to0.
\tag{6}
\]

The cone vertex can be removed with an ordinary radial cutoff; its fourth-power cost tends to zero in dimension six. Singular directions in the link require the critical construction.

## The cone one-form

After taking a subsequence, the rescaled complex structures and Kähler forms converge smoothly on every compact regular subset of the cone. Let \(\omega_C\) be that parallel Kähler form and \(R=r\partial_r\) the Euler vector field. On the smooth regular cone,

\[
\nabla R=\mathrm{id},
\qquad
\alpha_C=\frac12\iota_R\omega_C.
\tag{7}
\]

Parallelness gives

\[
\nabla\alpha_C=\frac12\omega_C,
\qquad
d\alpha_C=\omega_C,
\qquad
d^*\alpha_C=0,
\qquad
|\alpha_C|=\frac r2.
\tag{8}
\]

For example, \((\nabla_X\alpha_C)(Y)=\frac12\omega_C(X,Y)\); alternation and trace give the next two identities. These calculations are pointwise on the regular stratum and do not require a smooth link.

Take a smooth radial cutoff \(\rho\), equal to one on \(B_2(o)\), supported in \(B_{5/2}(o)\), and put

\[
\alpha_k=\rho\chi_k\alpha_C.
\tag{9}
\]

Each \(\alpha_k\) is smooth and compactly supported in the cone regular locus, with one uniform supremum bound. On \(B_{3/2}(o)\),

\[
\nabla\alpha_k-\frac12\omega_C
=\frac12(\chi_k-1)\omega_C+d\chi_k\otimes\alpha_C.
\tag{10}
\]

Dominated convergence handles the first term and (6) handles the second. Thus the left side tends to zero in \(L^4\). The outer radial cutoff creates no error on this inner region. Its support was placed outside it deliberately.

This endpoint estimate is specific to the cut-off cone one-form. It does not assert a general \(L^4\) estimate for inverse regularity radius, curvature, or derivatives of arbitrary one-forms.

## Transfer into an actual shrinking neighborhood

Work first in the rescaled spaces of (1), with Kähler forms \(\omega_j'=r_j^{-2}\omega\). Fix \(k\). Smooth Einstein convergence on compact regular subsets gives embeddings containing the support of \(\alpha_k\), under which the metrics, complex structures and their derivatives converge. Push \(\alpha_k\) forward through such an embedding and extend it by zero. Compactness of its regular support makes the extension smooth on \(U\). Denote it by \(a_{j,k}\).

The support lies in the rescaled \(B_4(p)\) for large \(j\), and

\[
\|a_{j,k}\|_\infty\le C
\tag{11}
\]

with \(C\) independent of \(k\) once the corresponding index is sufficiently large. On each fixed regular compact core, the covariant derivative defect converges to the one in (10).

To control the part outside the transferred core, choose a larger regular compact core whose omitted volume inside \(B_{3/2}(o)\) is arbitrarily small. Noncollapsed measured convergence and smooth volume convergence on this core bound the omitted volume in the rescaled actual \(B_1(p)\). Outside the support of the transferred form its derivative is zero, while \(\omega_j'\) has fixed pointwise norm. Its contribution to the fourth-power defect is therefore bounded by a fixed constant times that omitted volume.

It follows that

\[
\lim_{k\to\infty}\limsup_{j\to\infty}
\left\|\nabla a_{j,k}-\frac12\omega_j'\right\|_{L^4(B_1(p))}=0.
\tag{12}
\]

Choose \(k=k(j)\to\infty\) sufficiently slowly that the support embeddings and all fixed-core estimates apply. Then \(a_j=a_{j,k(j)}\) has the bound (11) and the defect in (12) tends to zero. This is a sequential diagonal, not an interchange of the two limits.

Return to the original metric and set

\[
A_j=r_j^2 a_j.
\]

The one-form norm acquires a factor \(r_j\), while the norm of its covariant derivative as a two-tensor is unchanged. Six-dimensional volume acquires a factor \(r_j^6\). Thus (11)–(12) give (2)–(3), and alternation and trace give (4). Finally, Hölder and \(\mu(B_{r_j})\le Cr_j^6\) give (5). This proves Theorem 1. ∎

The regular-core argument can equally be performed on smooth approximants to the chosen cone. No topology is transported through the omitted singular region, and no integrals are evaluated on a singular link slice.

## The remaining harmonic obstruction

The distinction between (4) and an exact primitive is substantive. A one-form gap or local vanishing of real \(H_1\) controls a primitive after the degree-two obstruction has been removed; it does not remove that obstruction.

On a smooth compact domain with boundary, Hodge–Morrey theory decomposes a closed two-form as

\[
\omega=dA+h,
\qquad h=P_{\mathcal H_N^2}\omega,
\tag{13}
\]

with \(\mathcal H_N^2\) the space of absolute harmonic two-forms. The term \(h\), rather than a degree-one kernel, detects its periods. See [Shonkwiler, §2.1.2](https://arxiv.org/pdf/0909.1967#page=10) for the relevant Hodge–Morrey–Friedrichs decomposition.

The explicit Ricci-flat test in [metric-radial-bolt-residue.md](metric-radial-bolt-residue.md) is decisive at the approximating scale. On \(\mathrm{EH}_a\times\mathbf C\), the parallel Kähler form has arbitrarily small but nonzero exceptional-sphere period. The radial Poisson construction has a bounded, primitive, harmonic \((1,1)\) residual tending to zero in every finite \(L^q\) on a fixed-size domain, while that period remains nonzero for every \(a>0\). A compactly supported closed Thom four-form pairs nontrivially with \(\omega\), ruling out even a distributional primitive on a domain containing the sphere. Thus near-cone geometry and arbitrarily small derivative defects do not imply exactness on the approximating domain.

The quotient-cone limit in that example does have an exact local Kähler form. It is therefore a counterexample to uniform transfer of exactness from cone closeness, not a counterexample to the local primitive statement on a fixed singular limit.

There is also a useful limitation on concentration arguments. Suppose on a converging collection of smooth domains that \(|\omega_i|\le C\), \(h_i=P_i\omega_i\), and \(\|h_i\|_2\ge\delta>0\). Put \(v_i=h_i/\|h_i\|_2\). Orthogonality gives

\[
\langle\omega_i,v_i\rangle_{L^2}=\|h_i\|_2\ge\delta.
\tag{14}
\]

The contribution of any region \(E_i\) of volume at most \(\varepsilon\) is at most \(C\sqrt\varepsilon\). Consequently, if regular compact cores omit arbitrarily small volume, a positive part of (14) remains on one such core. Interior elliptic compactness then gives a nonzero regular-locus harmonic two-form with nonzero pairing against the limiting \(\omega\). A harmonic projection with a fixed positive \(L^2\) size cannot disappear entirely into vanishing-volume bubbles.

This does not dispose of projections whose norms tend to zero. Such a projection can still be nonzero and prevent exactness at every index or at every shrinking scale. Theorem 1 gives small defects on shrinking domains; it neither supplies a closed-range argument on one fixed neighborhood nor rules out an infinite sequence of small nonzero local periods.

## Boundary of the production result

The construction proves

\[
\text{tangent cone and critical capacity}
\Longrightarrow
\text{bounded approximate local primitives at selected shrinking scales}.
\]

It does not prove

\[
\text{one fixed neighborhood admits }A\in L^2\text{ with }d_UA=\omega.
\]

The latter remains the input of [metric-cech-class.md](metric-cech-class.md) and the arbitrary-rank selector in [metric-approximate-polarization-selector.md](metric-approximate-polarization-selector.md). Converting a defect tending to zero on moving domains into exactness on a fixed domain still requires a new argument controlling the degree-two obstruction.

The related topology distinction is recorded in [metric-edge-period-escape.md](metric-edge-period-escape.md): two-dimensional end classes can disappear into singular directions without producing an excluded compact four-cycle. Neither that observation nor the present approximation theorem constructs an actual infinite bubble accumulation. The existence or exclusion of such an accumulation in the general six-dimensional Ricci-flat limit remains open here.
