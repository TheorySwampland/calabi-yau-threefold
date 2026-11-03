# Period transport along an ALE edge

Date: 2026-11-01. Status: a conditional period constraint, a weak-coordinate construction, and a precise trace obstruction, awaiting independent review. No actual ALE fibration is produced from a general metric edge, and no new local \(L^2\) primitive theorem is claimed.

## Result

An actual family of transverse ADE surfaces carries stronger information than a collection of unrelated ALE bubbles. Closedness of the total Kähler form makes its transported real two-periods constant. A holomorphic three-form makes the corresponding complex period one-forms holomorphic. After finite marking, bounded normalized periods have only finite-order zeros at an endpoint. In particular:

* compact exceptional root curves in one transported family cannot have areas tending to zero;
* if a spanning set of transported cycles does have metric masses tending to zero, all real Kähler periods vanish;
* in a normalized hyperkähler family, bounded complex periods tending to zero have finitely many power-law root scales, rather than arbitrarily oscillating vanishing behavior.

The metric estimates already retained in this unit produce harmonic approximate base coordinates near an edge cone, with small antiholomorphic error in \(W^{1,p}\), \(p<4\). They do not yet produce the family, cycle transport, or estimates on the error restricted to the two-cycles. The codimension-four trace calculation below explains this particular gap.

## An actual cycle family

Let

\[
\pi:M\longrightarrow\Delta^*
\tag{1}
\]

be a holomorphic submersion from a complex threefold to a punctured disc. The fibers may be noncompact. Assume separately that their compact two-cycle classes form a local system \(\Lambda\), and that local flat sections can be represented by smooth compact cycles transported through compact cylinders. A noncompact submersion alone does not imply this hypothesis; a genuine locally trivial family with controlled ALE ends is one sufficient source.

Suppose \(M\) carries a closed real \((1,1)\)-form \(\omega\) and a holomorphic three-form \(\Omega\). For a local coordinate \(z\) on the base, write

\[
\Omega=dz\wedge\sigma_z
\tag{2}
\]

in relative forms. The restriction of \(\sigma_z\) to a fiber is well-defined: two lifts of \(\partial_z\) differ vertically, and a complex three-form vanishes on three vertical vectors because the fiber has complex dimension two.

**Proposition 1.** For every flat compact cycle \(\alpha_z\),

\[
a_\alpha(z)=\int_{\alpha_z}\omega
\quad\text{is locally constant},
\tag{3}
\]

and

\[
\lambda_\alpha=b_\alpha(z)\,dz,
\qquad
b_\alpha(z)=\int_{\alpha_z}\sigma_z,
\tag{4}
\]

is a closed holomorphic one-form on the base, with values in the dual cycle local system.

**Proof.** The cylinder swept out by a cycle along a path gives (3) by Stokes and \(d\omega=0\). For (4), integrate \(\Omega\) over the moving two-cycle. Fiber integration over a compact cycle family commutes with exterior differentiation; a four-chain over a small base rectangle and Stokes give \(d\lambda_\alpha=0\). Holomorphicity of \(\pi\) and type \((3,0)\) of \(\Omega\) make this one-form type \((1,0)\). Thus

\[
0=d(b_\alpha dz)
=\partial_{\bar z}b_\alpha\,d\bar z\wedge dz,
\]

so \(b_\alpha\) is holomorphic. Changing the base coordinate changes \(\sigma\) by the inverse Jacobian, leaving \(\lambda_\alpha\) invariant. ∎

In a flat marking this is the exact period equation

\[
d a=0,
\qquad \bar\partial b=0.
\tag{5}
\]

It is the two-real-dimensional period constraint suggested by the special-holonomy fibration picture. Its proof uses an actual relative complex structure. Torsion-free \(SU(3)\) on a six-manifold does not, by itself, provide the submersion (1) or make arbitrary harmonic-map fibers hyperkähler.

## The ADE interpretation and its normalization

For a marked hyperkähler ALE surface of ADE type, the compact intersection lattice is the negative ADE root lattice. Its three Kähler classes give the parameter

\[
\zeta=(\zeta_1,\zeta_2,\zeta_3),
\qquad
\zeta_\mathbf C=\zeta_2+i\zeta_3.
\tag{6}
\]

Kronheimer's period description identifies these components with the real and complex symplectic periods. The full metric discriminant is

\[
\bigcup_{\alpha\in\Phi}
\{\alpha(\zeta_1)=\alpha(\zeta_2)=\alpha(\zeta_3)=0\}.
\tag{7}
\]

The accessible author source is [Nakajima, *A convergence theorem for Einstein metrics and the ALE spaces*, §3, Theorems 3.2–3.3 and the period discussion, printed pp. 12–13](https://member.ipmu.jp/hiraku.nakajima/TeX/ale.pdf#page=13). It also describes the semiuniversal ADE deformation after the Weyl cover and the simultaneous resolution. The original inputs are Kronheimer, *The construction of ALE spaces as hyper-Kähler quotients*, JDG **29** (1989), 665–683, Proposition 2.8 and Proposition 4.1, and *A Torelli-type theorem for gravitational instantons*, ibid., 685–697. The original PDF pages were not directly accessible in this search; the proposition pins are also reproduced in [Dwivedi–Platt–Walpuski, Remark 2.15](https://link.springer.com/article/10.1007/s00220-023-04716-7) and [Lyu–Xu, Lemmas 2.13–2.15](https://arxiv.org/pdf/2410.18761v1#page=6).

The use of (6) requires additional normalization. The restriction of an ambient Kähler metric to a holomorphic surface need not be Ricci-flat. Also, the relative two-form in (2) need not be the normalized parallel symplectic form of a selected ALE metric. For the assertions involving \(\zeta_\mathbf C\) below, assume an actual hyperkähler ALE family for which \(\omega|_{M_z}=\omega_{1,z}\), and a relative holomorphic symplectic framing agrees with \(\omega_{2,z}+i\omega_{3,z}\), up to a nowhere-zero holomorphic base scalar. Periods of an arbitrary \(\Omega\) alone do not justify this identification.

The lattice automorphism group is finite: it permutes the finite spanning root system faithfully. Hence a finite cover of \(\Delta^*\) kills the homological monodromy. For a standard fixed ADE deformation this is the Weyl marking cover; an arbitrary family can also have finite diagram monodromy. In what follows use a coordinate \(s\) after such a cover. The transported relative symplectic framing is retained when changing coordinates; the coefficient of a period one-form and the normalized symplectic period are not silently identified across a vanishing base Jacobian.

## Endpoint constraint

**Proposition 2.** Suppose the normalized complex period vector is holomorphic and bounded on the marked punctured disc. Then, after shrinking, every root has either

\[
b_\alpha(s)\equiv0,
\quad\text{or}\quad
b_\alpha(s)=s^{m_\alpha}u_\alpha(s),
\qquad u_\alpha(0)\ne0,
\tag{8}
\]

where \(m_\alpha\ge0\) is an integer. In particular, no nonpersistent root period vanishes at a nonzero point of a sufficiently small punctured disc.

**Proof.** Boundedness gives removable holomorphic singularities at zero. Apply the identity theorem and finite-order factorization to each of the finitely many roots, then choose one common smaller disc on which every nonzero unit is nonvanishing. ∎

The condition \(b_\alpha=0\) is a complex root wall, not by itself a singularity of the ALE metric: a nonzero real period can support an exceptional holomorphic curve of positive area there. It also does not, by itself, identify a critical point of the total projection.

There is a direct metric test for the boundedness premise before ALE normalization. For an actual holomorphic submersion and a bounded-norm total volume form, choose the orthogonal \((1,0)\) lift \(H_z\) with \(dz(H_z)=1\). Its norm is a fixed-convention multiple of \(|dz|_g^{-1}\), so

\[
|b_\alpha(z)|
\le C\|\Omega\|_\infty
\int_{\alpha_z}|dz|_g^{-1}\,d\operatorname{Area}_g.
\tag{8a}
\]

Uniform control of this weighted cycle area is sufficient. A gradient upper bound for the base coordinate does not control its inverse in (8a), especially near a critical fiber. If the relative form requires an additional base normalization to match the ALE form, that factor must also be controlled.

**Proposition 3.** In one actual transported ADE family with total Kähler form \(\omega\), compact holomorphic exceptional root curves have a positive area lower bound whenever any such curves occur. Consequently their areas cannot tend to zero along a sequence approaching the endpoint.

**Proof.** Every such oriented curve has a root class \(\alpha\) and area

\[
\operatorname{Area}_g(C)=\int_C\omega=a_\alpha>0.
\tag{9}
\]

By (3), the numbers \(a_\alpha\) are fixed in the marking. There are finitely many roots, so the positive numbers among them have a positive minimum. ∎

This lower bound is specific to one transported family. It is neither uniform across different families nor a consequence of merely having finitely many possible ADE types.

Conversely, suppose a spanning set of flat classes \(\alpha_j\) has actual representatives \(C_{j,s}\) with

\[
\operatorname{Mass}_g(C_{j,s})\longrightarrow0
\quad\text{as }s\to0.
\tag{10}
\]

The comass of \(\omega\) is fixed, so (3) and (10) imply \(a_{\alpha_j}=0\) and hence \(\zeta_1=0\). Thus a truly shrinking tracked family can occur only in the zero-real-period sector. This conclusion needs actual mass control; moving representatives into small metric balls is insufficient.

If in addition the holomorphic vector \(\zeta_\mathbf C\) tends to zero and is not identically zero, then

\[
\zeta_\mathbf C(s)=s^m v(s),
\quad v(0)\ne0,
\qquad
\|\zeta_\mathbf C(s)\|^{1/2}\asymp |s|^{m/2}.
\tag{11}
\]

Each nonpersistent root has its own scale \(|b_\alpha(s)|^{1/2}\asymp |s|^{m_\alpha/2}\). These are finitely many power-law period scales. Equation (11) concerns the ALE parameter scale, which scales as length under metric homothety; it does not by itself identify a full metric bubble tree or give uniform bounds on the integers \(m_\alpha\). The families \(b(s)=s^m\) already allow arbitrarily large order across different families.

## Weak base coordinates that are available

Suppose smooth Ricci-flat Kähler balls converge to an edge cone

\[
\mathbf C_z\times(\mathbf C^2/\Gamma).
\tag{12}
\]

The axial coordinate \(z\) is globally Lipschitz and harmonic. Apply the retained Honda harmonic-lift construction separately to its real and imaginary parts, on a smaller ball. It gives complex-valued harmonic functions \(f_i\), with

\[
\|df_i\|_\infty\le C,
\qquad f_i\longrightarrow z
\text{ uniformly and smoothly on regular compact subsets}.
\tag{13}
\]

Cheeger–Naber's scalar Hessian estimate and the small-volume complement argument give

\[
\|\bar\partial f_i\|_{W^{1,p}}\longrightarrow0
\qquad(1\le p<4).
\tag{14}
\]

This is exactly the local scalar argument already proved in [metric-harmonic-map-transfer.md](metric-harmonic-map-transfer.md#harmonic-coordinate-lift), with the axial cone function as input. Its primary pins are Honda, Corollary 1.3, and Cheeger–Naber, Theorem 7.20. It is actual weak base-coordinate production; it does not assume an algebraic realization of the cone vertex or of the approximating ball.

Neither (13) nor (14) gives a submersion in the shrinking transverse core. The actual [Li critical-lift example](metric-edge-critical-lift.md) excludes such a general inference even for holomorphic approximations to the axial coordinate. A family can instead have critical fibers, but controlling their location, cycle transport, and endpoint behavior requires more data than (13)–(14).

## The period trace gap

There is a precise reason why (14) does not establish approximate period equations. In a fixed smooth six-manifold take a compact smooth real two-surface \(C\), and tubular coordinates with four normal directions. Choose \(e_\varepsilon\) equal to one on \(C\), supported in its \(\varepsilon\)-tube, with \(|de_\varepsilon|\le C\varepsilon^{-1}\). Then

\[
\|e_\varepsilon\|_{L^p}=O(\varepsilon^{4/p}),
\qquad
\|de_\varepsilon\|_{L^p}=O(\varepsilon^{4/p-1}).
\tag{15}
\]

For every \(p<4\), both quantities tend to zero, while the restriction to the cycle remains identically one. Multiplying a fixed smooth two-form by \(e_\varepsilon\) gives the same failure for period integrals. Thus smallness of a tensor in the entire range \(W^{1,p}\), \(p<4\), and a uniform pointwise bound do not control its restriction to these two-cycles. This is a trace obstruction for the proposed inference, not a counterexample to a geometric estimate with additional structure.

Likewise, a merely smooth real submersion and chosen cycle transport give closed fiber-integrated one-forms from \(d\Omega=0\), but they need not have type \((1,0)\). Without vertical complex invariance, changing horizontal transport also interacts with the vertical three-form component of \(\Omega\). One cannot impose the Cauchy–Riemann equation in (5) just by naming the limiting axis a complex line.

The next geometric input would therefore have to control the actual cycle transport and the trace of the complex-structure defect, or establish an exact relative complex structure across the shrinking cores. Once that input exists, (5), (8), and (10) provide a concrete finite-dimensional period mechanism. They do not currently manufacture the local \(L^2\) primitive required by the latest selector theorem.

## Stronger harmonic input

The subsequent [weighted harmonic-period argument](metric-harmonic-period-transport.md) uses the interior Bochner gain from [metric-fixed-domain-iteration.md](metric-fixed-domain-iteration.md): for the actual harmonic lifts, \(\|\bar\partial f_i\|_\infty\to0\). Thus the generic trace counterexample above does not obstruct restricting this particular defect to a cycle. The new lemma estimates period type error by that sup norm times weighted cycle transport involving the smallest singular value of \(df_i\), and estimates representative dependence through weighted three-chain masses. Those inverse-gradient and transport costs, rather than the trace of \(\bar\partial f_i\) alone, are the remaining production requirement for this route.
