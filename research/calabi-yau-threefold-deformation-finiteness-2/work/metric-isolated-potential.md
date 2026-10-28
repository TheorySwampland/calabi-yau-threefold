# An isolated potential and a surviving four-cycle

Date: 2026-10-28. Status: new cutoff criterion and bounded-potential degree theorem, with full proofs below and exact source hypotheses; awaiting independent review. The preceding three metric-extraction notes are frozen and are not changed here.

## Result

An actual bounded Kähler potential on every isolated end is enough to extract a compact four-cycle from a normalized Ricci-flat GH limit. Smooth tangent links, radial cone coordinates, projectivity, and an analytic compactification are unnecessary for this implication.

The mechanism is quantitative. A local potential \(\varphi\) satisfies a constant Poisson equation. A local harmonic-gradient estimate gives \(|d\varphi|=O(r^{-1})\) when \(\varphi\) is bounded. Annular cutoffs then have error \(O(r^4)\) in real dimension six. Cutting off the local primitives produces a compactly supported two-class whose pairing with \(\omega^2\) is the positive total volume. The retained [four-period quantization](metric-selector.md#four-period-quantization) bounds the primitive degree.

The potential is required on the actual punctured neighborhood in the limit, with \(dd^c\varphi=\omega\). The cone potential \(r^2/2\), an approximate plurisubharmonic barrier, or a metric potential defined only after rescaling to a tangent cone is not this hypothesis.

This is a strict extension of the earlier smooth-link criterion. Székelyhidi's constructed Ricci-flat metrics on \(z^p+x_1^2+x_2^2+x_3^2=0\), \(p\ge5\), have bounded actual local potentials and tangent cone \(\mathbf C\times(\mathbf C^2/\{\pm1\})\), whose link is singular. The criterion applies when these actual metric models occur as finitely many ends of a limit. The analytic equation or the tangent cone alone does not identify the metric with that model.

## Setup

Let \(X_i\) be smooth strict projective Calabi–Yau threefolds with \(b_2(X_i)=1\), primitive positive classes \(H_i\), and

\[
d_i=H_i^3,\qquad [\omega_i]=d_i^{-1/3}H_i,\qquad
\int_{X_i}\omega_i^3=1,\qquad \operatorname{diam}(X_i,g_i)\le D.
\tag{1}
\]

The metrics are Ricci-flat. Let \(Z\) be a compact noncollapsed GH subsequential limit, and assume its metric singular set \(S\) is finite. The regular locus \(U=Z\setminus S\) has its smooth Ricci-flat Kähler metric \((g,J,\omega)\), with smooth Kähler convergence on compact subsets after taking a compatible subsequence.

Write \(r_p(x)=d_Z(p,x)\). Bishop volume comparison and volume convergence give, for every \(p\in S\) and sufficiently small \(r\),

\[
\operatorname{Vol}_g\bigl(U\cap B_Z(p,r)\bigr)\le C_6r^6,
\qquad 0<\int_U\omega^3<\infty.
\tag{2}
\]

In normalization (1), the last integral equals one. Only its positivity and finiteness are used. Noncollapse identifies the regular six-dimensional measure; no lower injectivity-radius or annular curvature bound is assumed.

Use \(d^c=\tfrac{i}{2}(\bar\partial-\partial)\), so \(dd^c=i\partial\bar\partial\). The real Laplacian convention is \(\Delta=\operatorname{div}\nabla\).

## A cutoff criterion for a local primitive

**Proposition 1.** Suppose that for every \(p\in S\) there is a smooth one-form \(\theta_p\) on an actual punctured metric neighborhood with

\[
d\theta_p=\omega.
\tag{3}
\]

Set \(A_p(r)=\{r<r_p<2r\}\). If

\[
\frac1r\int_{A_p(r)}|\theta_p|_g\,dV_g\longrightarrow0
\quad\text{as }r\to0
\tag{4}
\]

for every \(p\), then \([\omega^2]\ne0\) in \(H^4(U;\mathbf R)\). Consequently a compact integral four-cycle in \(U\) has nonzero \(\omega^2\)-period.

It is enough that (4) hold along a sequence of radii for each of the finitely many ends.

**Proof.** Choose disjoint end neighborhoods and smooth fixed cutoffs \(\chi_p\), equal to one sufficiently near \(p\) and zero outside the chosen neighborhood. Define on \(U\)

\[
F=\sum_p\chi_p\theta_p,
\qquad \eta=\omega-dF.
\tag{5}
\]

The form \(\eta\) is smooth, closed, and compactly supported. Moreover \(dF\wedge\omega^2\) is integrable: sufficiently near each end it is \(\omega^3\), and elsewhere it is smooth on a compact set.

Let \(\zeta_{p,r}\) equal one on \(B_Z(p,r)\), vanish outside \(B_Z(p,2r)\), and satisfy \(|d\zeta_{p,r}|\le C/r\). Distance cutoffs are Lipschitz; weak Stokes, or smooth approximation on their compact annular supports, gives the same calculation. Put \(\tau_r=1-\sum_p\zeta_{p,r}\). The form \(\tau_rF\) is compactly supported in \(U\), and therefore

\[
0=\int_U d(\tau_rF)\wedge\omega^2
=\int_U\tau_r\,dF\wedge\omega^2
-\sum_p\int_Ud\zeta_{p,r}\wedge F\wedge\omega^2.
\tag{6}
\]

For sufficiently small \(r\), \(F=\theta_p\) on the support of \(d\zeta_{p,r}\). Since the norm of the Kähler form and its square is dimensional, the absolute value of the corresponding error is at most

\[
\frac Cr\int_{A_p(r)}|\theta_p|\,dV_g,
\tag{7}
\]

which tends to zero. Dominated convergence in the first term of (6) gives \(\int_UdF\wedge\omega^2=0\). Hence

\[
\boxed{\int_U\eta\wedge\omega^2=\int_U\omega^3>0.}
\tag{8}
\]

If \(\omega^2=d\lambda\), the left side equals \(\int_Ud(\eta\wedge\lambda)=0\), since \(\eta\) has compact support. Thus \([\omega^2]\ne0\). Oriented Poincaré duality \(H_c^2(U;\mathbf R)\simeq H_4(U;\mathbf R)\), followed by the real span of integral homology, gives the claimed compact integral cycle. ∎

This criterion uses no topological trivialization of an annulus and allows arbitrary additional topology at shrinking scales.

## Finite energy is sufficient

Under (2), a local primitive \(\theta_p\in L^q\) for any finite \(q\ge6/5\) satisfies (4). Hölder gives

\[
\frac1r\int_{A_p(r)}|\theta_p|
\le Cr^{5-6/q}\|\theta_p\|_{L^q(A_p(r))}.
\tag{9}
\]

At the endpoint \(q=6/5\), the norm tends to zero by absolute continuity of its integrable power. Above that endpoint the extra power of \(r\) also helps. In particular a primitive of finite local \(L^2\)-energy suffices.

A weaker scale-dependent \(L^2\) condition is

\[
r^4\int_{A_p(r)}|\theta_p|^2\,dV_g\longrightarrow0,
\tag{10}
\]

since the square of the right side of the Cauchy–Schwarz version of (7) is bounded by the left side of (10), up to a constant. These are conditions on an actual primitive of \(\omega\), not on a formal cone primitive or an unrelated finite-energy form.

## A local Poisson-gradient estimate

The needed gradient estimate uses only a Ricci lower bound on an actual smooth ball. The local form of the [Cheng–Yau harmonic-gradient estimate](https://doi.org/10.1002/cpa.3160280303) says that if the doubled ball \(B(q,2s)\) has compact closure in a smooth Riemannian manifold, \(\operatorname{Ric}\ge0\) there, and \(h\) is harmonic, then

\[
|\nabla h|(q)\le\frac{C_m}{s}\operatorname{osc}_{B(q,2s)}h.
\tag{11}
\]

It is a local estimate: compact containment of the doubled ball supplies the minimizing-geodesic and cutoff hypotheses. A global completeness assumption on \(U\) is not needed.

**Lemma 2.** If \(\Delta_g\varphi=c\) on such a ball, then

\[
|\nabla\varphi|(q)
\le C_m\left(\frac{\operatorname{osc}_{B(q,2s)}\varphi}{s}+|c|s\right).
\tag{12}
\]

**Proof.** On the product with a real interval, equipped with \(g+dt^2\), the function

\[
h(x,t)=\varphi(x)-\frac c2t^2
\]

is harmonic and the Ricci lower bound remains nonnegative. A product-metric ball of radius \(2s\) lies in \(B(q,2s)\times(-2s,2s)\), where the oscillation of \(h\) is bounded by \(\operatorname{osc}\varphi+2|c|s^2\). Apply (11) at \((q,0)\). ∎

For a Kähler potential \(dd^c\varphi=\omega\), tracing with the associated metric gives \(\Delta_g\varphi=c_3\), a fixed positive dimensional constant. Thus no derivative of a varying Poisson source appears.

## A bounded-potential degree theorem

**Theorem 3.** In (1), suppose a compact subsequential GH limit has finite metric singular set. Assume that each \(p\in S\) has an actual smooth real potential \(\varphi_p\) on a punctured neighborhood, with

\[
dd^c\varphi_p=\omega.
\tag{13}
\]

Let

\[
\Omega_p(r)=\operatorname{osc}_{\{r/2<r_p<4r\}}\varphi_p.
\]

If \(r^4\Omega_p(r)\to0\) at every end, then the primitive degrees \(d_i\) are bounded along that subsequence. In particular locally bounded potentials suffice.

**Proof.** For \(x\in A_p(r)\), a ball centered at \(x\) of radius a fixed small multiple of \(r\) has compact closure in \(U\) and lies in \(\{r/2<r_p<4r\}\). Finiteness of \(S\) ensures that there are no other singular points in these balls. Apply Lemma 2 to obtain

\[
|d\varphi_p|(x)
\le C\left(\frac{\Omega_p(r)}r+r\right).
\tag{14}
\]

Set \(\theta_p=d^c\varphi_p\). Its norm is bounded by a fixed multiple of \(|d\varphi_p|\), and (2) gives

\[
\frac1r\int_{A_p(r)}|\theta_p|\,dV_g
\le C\bigl(r^4\Omega_p(r)+r^6\bigr)\longrightarrow0.
\tag{15}
\]

Proposition 1 supplies a compact integral four-cycle \(A\subset U\) with \(\int_A\omega^2\ne0\). Its transported periods converge to that nonzero number, while [rank-one quantization](metric-selector.md#four-period-quantization) puts each transported period in \(d_i^{1/3}\mathbf Z\). These periods are eventually nonzero and bounded, which bounds \(d_i\). ∎

A pointwise growth condition \(\varphi_p=o(r_p^{-4})\) is sufficient, though the annular oscillation condition is invariant under adding constants and is more natural. Boundedness gives the explicit error \(O(r^4)\). Neither a common bound among the different ends nor a bound uniform over possible GH limits is needed for this subsequential contradiction argument.

## A genuine singular-link metric sector

[Székelyhidi, arXiv:1706.00357v2, Theorem 2 and §8](https://arxiv.org/pdf/1706.00357v2), constructs Ricci-flat metrics on the punctured isolated threefold germs

\[
V_p=\{z^p+x_1^2+x_2^2+x_3^2=0\},\qquad p\ge5,
\tag{16}
\]

with tangent cone \(\mathbf C\times(\mathbf C^2/\{\pm1\})\). His actual approximate form is \(i\partial\bar\partial\Psi\), with \(\Psi=O(\rho^2)\) in the coordinates of that construction. The final metric is \(i\partial\bar\partial(\Psi+u)\). The weighted correction estimate in the last part of §8 gives \(|u|\le C\rho^2w^2\le C\rho^2\), so \(\Psi+u\) is an actual bounded potential tending to zero. The [source note](metric-isolated-potential-source.md#the-constructed-potential) records the formula and weight estimate.

**Corollary 4.** The degree conclusion of Theorem 3 holds if every singular end of the fixed compact limit carries one of these actual metrics, a biholomorphic pullback and constant homothety of it, or a Kähler metric differing from such a form by \(i\partial\bar\partial v\) with \(v\) bounded. The finitely many integers \(p\) need no separately supplied uniform bound.

Indeed all these operations preserve existence of a bounded potential, so Theorem 3 applies. This does not assert that every Ricci-flat metric on the analytic germ \(V_p\) satisfies the model premise, nor that the local constructions have been realized inside a compact rank-one degeneration. It shows that singular tangent links alone do not evade the new cutoff obstruction.

## An analytic alternative

There is a complementary criterion which does not require a Ricci bound or metric volume comparison. Suppose the actual end is a punctured normal isolated analytic threefold germ, and \(\omega=dd^c\varphi\) there for a plurisubharmonic \(\varphi\) bounded above and below near the missing point. The [potential-flux proposition](metric-potential-flux.md#local-flux-identity) proves

\[
\int_{\partial V_r}d^c\varphi\wedge\omega^2
=\int_{V_r\setminus\{p\}}\omega^3\longrightarrow0.
\tag{17}
\]

Pulling \(\varphi\) to a resolution gives a locally bounded psh function. Bedford–Taylor's Monge–Ampère measure is locally finite and does not charge the exceptional analytic set; its recursive current identity proves (17). On a compact analytic space with finitely many such ends, the same cutoff produces (8). The resolution need not be Kähler or projective, and continuity of \(\varphi\) at the point is unnecessary. This version supplies local volume finiteness from boundedness itself.

The analytic and metric criteria have different premises. The first starts with an analytic compactification and bounded psh potentials. Theorem 3 starts with an isolated Ricci-flat metric limit and an actual bounded potential on its smooth punctured neighborhood; no analytic extension of the neighborhood is used.

## The exact source boundary

The [source companion](metric-isolated-potential-source.md#source-boundary-for-an-arbitrary-isolated-end) records the detailed statements. The following distinctions are needed for the present sequence.

| Primary input | What it supplies | Remaining condition here |
| --- | --- | --- |
| [Liu–Székelyhidi, arXiv:1804.08567v2, Theorem 1.4](https://arxiv.org/pdf/1804.08567v2) | Actual potentials close to squared distance on almost Euclidean balls, without polarization. | These are regular balls; they do not give one potential on a whole singular punctured neighborhood. |
| [Donaldson–Sun, arXiv:1507.05082v1, Remark 2.15](https://arxiv.org/pdf/1507.05082v1) | Continuous local potentials for the actual pointed polarized KE limit, using nonvanishing line-bundle sections. | The normalized rank-one metrics do not have the required integral curvature class. Applying the theorem at the primitive microscopic scale does not transfer its potential to the macroscopic limit. |
| [Zhang, arXiv:2407.07382v1, §3 and Lemma 5.4](https://arxiv.org/pdf/2407.07382v1) | Analytic germs under isolated quadratic curvature growth; a near-quadratic potential argument in the smooth-link setting. | The §3 psh barrier alone is not a metric potential. The source companion separates Lemma 5.4's printed surrounding hypothesis from the weaker dependencies of its proof. No arbitrary singular-link neighborhood potential follows. |
| [Eyssidieux–Guedj–Zeriahi, Theorem 7.5](https://arxiv.org/pdf/math/0603431) | A bounded-potential Ricci-flat current in a prescribed smooth Kähler class on a compact \(\mathbf Q\)-Calabi–Yau Kähler space; the class need not be integral. | One must identify the actual metric limit with that solution. Analyticity of a germ alone does not provide its global class or this identification. |
| [Sun–Zhang, arXiv:2610.29891v1, §5.1, Question 5.1](https://arxiv.org/pdf/2610.29891v1) | A complete-space estimate, with the local bounded-Ricci GH analogue explicitly posed as a question. | No general unpolarized neighborhood-potential theorem is supplied. |

The homogeneous potential on an affine tangent cone gives none of the missing identifications. Likewise local \(\partial\bar\partial\)-solvability without estimates gives no flux bound. The source companion records the limited cohomological reduction: de Rham exactness and \(H^1(V,\mathcal O_V)=0\) give a smooth potential, while boundedness remains a separate analytic requirement.

## Scope of the extraction

Theorem 3 treats isolated metric singularities with arbitrary tangent links and does not assume that the original caps are resolutions or smoothings. It also does not assert that arbitrary unpolarized limits have the potentials (13). Their existence on the whole punctured neighborhood is the remaining geometric input.

The conclusion is conditional on actual potentials or primitives, but its boundary is stronger than a smooth-link requirement: a bounded-diameter unbounded-degree sequence with a finite-singular-set GH limit must fail the bounded-potential premise at at least one singular point. No statement about the dimension of an analytic singular locus follows.

The [actual isolated-resolution cap route](crepant-cap-model.md) concerns a different input: a genuine proper Kähler resolution of an isolated germ supplies a boundary restriction surjection. No inference from a complete affine bubble model to that local-cap hypothesis is made here.
