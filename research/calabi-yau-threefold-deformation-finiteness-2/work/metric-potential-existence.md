# Existence of a primitive at an isolated metric end

Date: 2026-10-28. Status: new primitive-extraction result under a subanalytic metric comparison, quantitative obstruction to a Hodge shortcut, and actual Ricci-flat comparison models; awaiting independent review. No primitive is extracted from the unrestricted hypotheses alone. Frozen metric notes are unchanged.

## Result

The extra rank-one consequence \([\omega^2]=0\) does not presently furnish a controlled primitive of \(\omega\). It has two precise limitations: on many isolated threefold ends it is locally automatic, and an ordinary primitive of \(\omega^2\) is forced to have critical nonintegrable growth by the positive total volume. Thus ordinary exactness cannot be replaced silently by a bounded inverse for a Hodge operator.

There is nevertheless a new geometric extraction condition. If an actual isolated end is smoothly identified with a bounded subanalytic manifold germ and its metric is uniformly comparable to the induced Euclidean metric, Valette's local \(L^\infty\) Poincaré lemma gives a bounded primitive of the Kähler form. This is an existence statement from metric geometry, without a supplied potential, a smooth tangent link, or an analytic compactification. It activates the previous [isolated-end cutoff theorem](metric-isolated-potential.md#a-cutoff-criterion-for-a-local-primitive).

Actual Ricci-flat examples show why the remaining single-point metric-completion hypothesis matters. The resolved conifold has a nonzero Kähler two-period while its square class vanishes on the punctured analytic node, but its metric completion adds a whole \(\mathbf P^1\). A rotated Eguchi–Hanson product is even smooth affine, complete, Ricci-flat, and of Euclidean volume growth, with vanishing square class and a nonzero two-period. Neither is a counterexample under the full compact isolated-point hypotheses.

## The hypothetical sequence

Retain smooth strict projective Calabi–Yau threefolds with

\[
b_2(X_i)=1,\qquad [\omega_i]=d_i^{-1/3}H_i,
\qquad \int_{X_i}\omega_i^3=1,
\qquad \operatorname{diam}(X_i,g_i)\le D,
\qquad d_i\to\infty.
\tag{1}
\]

Let \(Z\) be a compact noncollapsed Ricci-flat GH limit, assume its metric singular set \(S\) is finite, and write \(U=Z\setminus S\). Smooth Kähler convergence on regular compact sets and the frozen [four-period lemma](metric-selector.md#four-period-quantization) give

\[
[\omega^2]=0\in H^4(U;\mathbf R),
\qquad c_2(U)=0\in H^4(U;\mathbf R).
\tag{2}
\]

Also \(V=\int_U\omega^3>0\), and Bishop comparison gives \(\operatorname{Vol}B_Z(p,r)\le Cr^6\). These are retained conclusions, not new assumptions of an analytic compactification.

If \(S\) is empty, ordinary Stokes already contradicts (2) on the compact smooth limit. In the remaining discussion assume \(S\ne\varnothing\).

Three distinct tasks must be kept separate:

* De Rham exactness \(\omega=d\theta\) on a whole punctured end.
* An integrability estimate for some such \(\theta\), sufficient for cutoff.
* A single-valued real potential \(\omega=i\partial\bar\partial\varphi\), together with growth control for \(\varphi\).

The last implies the first, but neither ordinary exactness nor \([\omega^2]=0\) supplies a norm estimate by definition.

## A necessary concentration of every square primitive

Equation (2) does give a smooth global three-form \(\lambda\) with \(d\lambda=\omega^2\). Its behavior is constrained in the opposite direction to the estimate one would want.

**Proposition 1.** Every such \(\lambda\) satisfies, for all sufficiently small \(r\),

\[
\frac1r\sum_{p\in S}\int_{A_p(r)}|\lambda|\,dV_g\ge c>0,
\qquad A_p(r)=\{r<d_Z(p,\cdot)<2r\}.
\tag{3}
\]

Consequently, for every finite \(q\ge1\),

\[
\|\lambda\|_{L^q(\cup_p A_p(r))}
\ge c_q r^{-5+6/q}.
\tag{4}
\]

In particular no primitive of \(\omega^2\) belongs to \(L^{6/5}(U)\). For \(q=2\), its annular squared norm is at least \(c r^{-4}\).

**Proof.** Let \(\zeta_{p,r}\) equal one on \(B_Z(p,r)\), vanish outside \(B_Z(p,2r)\), and have \(|d\zeta_{p,r}|\le C/r\). Set \(\tau_r=1-\sum_p\zeta_{p,r}\). The form \(\tau_r\omega\wedge\lambda\) has compact support in \(U\), so Stokes gives

\[
\int_U\tau_r\omega^3
=-\int_Ud\tau_r\wedge\omega\wedge\lambda.
\tag{5}
\]

Lipschitz distance cutoffs may be used by weak Stokes, or approximated on the compact annular supports. The left side tends to \(V>0\). The norm of \(\omega\) is dimensional, so the absolute value of the right side is at most the left side of (3), up to a fixed constant. This proves (3).

Hölder and \(\operatorname{Vol}(\cup_p A_p(r))\le Cr^6\) give (4). At \(q=6/5\), the norm on every sufficiently small annulus is bounded below by a positive constant. Taking disjoint annuli with radii \(4^{-j}\) proves divergence of the total \(L^{6/5}\) norm. ∎

Thus a proposed inverse taking the bounded exact four-form \(\omega^2\) to an \(L^{6/5}\) three-form would contradict the hypothetical sequence. The inverse is not supplied by ordinary de Rham exactness: Proposition 1 quantifies the boundary behavior that such an existence theorem would have to rule out.

## Why an intersection-cohomology comparison is insufficient

Even a hypothetical identification of \(L^2\) cohomology with middle-perversity intersection cohomology would not automatically make its map to ordinary \(H^4(U)\) injective. For a six-dimensional pseudomanifold with isolated singularities and links \(L_p\), the truncated extension description gives an exact segment

\[
H^3(U;\mathbf R)\longrightarrow
\bigoplus_pH^3(L_p;\mathbf R)
\longrightarrow IH^4(Z;\mathbf R)
\longrightarrow H^4(U;\mathbf R).
\tag{6}
\]

The local degree-three term can carry a kernel. For example let \(Z\) be the suspension of \(S^2\times S^3\). Its regular locus is \((S^2\times S^3)\times(-1,1)\), so \(H^4(U;\mathbf R)=0\). In (6), \(H^3(U)=\mathbf R\) maps diagonally, up to signs, to the two link groups \(\mathbf R^2\). Hence \(IH^4(Z;\mathbf R)=\mathbf R\). This is a topological comparison example, not a Kähler or Ricci-flat counterexample.

Here (6) is simply the long exact sequence of \(\tau_{\le2}Rj_*\mathbf R_U\to Rj_*\mathbf R_U\), with \(j:U\hookrightarrow Z\); the quotient is supported at the isolated points and has its first nonzero stalk cohomology in degree three. No metric identification of this complex with an \(L^2\) de Rham complex is assumed.

The existing analytic theorems checked here do not remove this issue. [Honda, arXiv:1510.05349v2, Theorem 1.1](https://arxiv.org/pdf/1510.05349v2) treats Hodge spectral convergence for one-forms; Theorem 1.2 concerns the connection Laplacian on general tensors, not the degree-three de Rham Hodge operator. [Sun–Wang–Zhang, arXiv:2505.02630v1, Theorem 1.1](https://arxiv.org/pdf/2505.02630v1) controls the image of local first homology after shrinking. It does not kill local second cohomology or provide a degree-three primitive estimate. The additional class \(c_2(U)=0\) in (2) is not a norm estimate in either statement.

## Local square-vanishing can be automatic

For an isolated hypersurface threefold germ, a sufficiently small punctured representative retracts onto a compact oriented five-dimensional link \(L\). The link is simply connected. Poincaré duality therefore gives

\[
H^4(L;\mathbf R)\simeq H_1(L;\mathbf R)=0.
\tag{7}
\]

Every real two-class on that punctured neighborhood has zero square, whether or not it is zero itself. The ordinary double point has \(L\simeq S^2\times S^3\) and \(H^2(L;\mathbf R)=\mathbf R\). Thus restricting (2) to such an end adds no condition on the Kähler two-class. The global statement in (2) is stronger, but a purely local cup-square implication already fails.

## A Ricci-flat end with a nonzero period

Let \(Y_a\) be the small resolution of the threefold node equipped with the resolved-conifold Ricci-flat Kähler metric, where \(a>0\). Removing the exceptional curve \(E\simeq\mathbf P^1\) identifies the resulting complex manifold with the punctured node. The standard radial expression is

\[
\begin{aligned}
g_a={}&\kappa^{-1}dr^2+\frac{\kappa r^2}{9}\eta^2
+\frac{r^2}{6}g_{S^2,1}
+\frac{r^2+6a^2}{6}g_{S^2,2},\\
\kappa={}&\frac{r^2+9a^2}{r^2+6a^2}.
\end{aligned}
\tag{8}
\]

This is the metric recorded in [Pando Zayas–Tseytlin, arXiv:hep-th/0010088v3, §2](https://arxiv.org/pdf/hep-th/0010088v3), following Candelas–de la Ossa. Its punctured neighborhood has

\[
H^2=\mathbf R,\qquad H^4=0,
\qquad \int_{S^2}\omega_a=4\pi a^2\ne0.
\tag{9}
\]

It is therefore an actual Ricci-flat nonexact Kähler form with exact square on a punctured isolated canonical analytic germ. It also has finite volume near the algebraic puncture. Direct integration of (8) gives

\[
\operatorname{Vol}\{0<r<R\}
=\frac{8\pi^3}{81}R^6
+\frac{8\pi^3a^2}{9}R^4.
\tag{10}
\]

It fails the metric-point premise in a precise way. Projection to the second sphere satisfies \(g_a\ge a^2p^*g_{S^2}\), while normal distance to \(E\) is asymptotic to \(\sqrt{2/3}\,r\). The completion adds the round exceptional sphere of radius \(a\), rather than one point. The shrinking algebraic neighborhoods retain diameter at least \(\pi a\). If that sphere were collapsed by hand to a point, the resulting small balls would have volume of order \(r^4\), contradicting the \(O(r^6)\) volume upper bound required in (1).

Thus isolated analyticity, Ricci-flatness, finite volume, and zero square class do not suffice. The unresolved geometric hypothesis is an actual finite-distance point completion with the Ricci-limit volume structure; (8) does not contradict it.

## Affine bubble algebraicity also leaves a two-period

There is a complete affine comparison model. Start with Eguchi–Hanson's hyperkähler manifold, with Kähler forms \(\omega_I,\omega_J,\omega_K\), and exceptional sphere \(E\) holomorphic for \(I\). Then

\[
\int_E\omega_I=A>0,
\qquad \int_E\omega_J=\int_E\omega_K=0.
\]

For \(I_t=\cos t\,I+\sin t\,J\), \(0<t<\pi/2\), the same metric has Kähler form \(\omega_t=\cos t\,\omega_I+\sin t\,\omega_J\). The rotated complex surface is a smooth affine \(A_1\) quadric; this twistor description is discussed in [Hitchin, *ALE spaces and nodal curves*, arXiv:2402.04021, §2](https://arxiv.org/pdf/2402.04021). Its product with \(\mathbf C\) is a smooth affine Ricci-flat threefold of Euclidean volume growth, with

\[
H^2=\mathbf R,\qquad H^4=0,
\qquad \int_E\omega_t=A\cos t\ne0.
\tag{11}
\]

The sphere \(E\) in (11) is a real two-cycle after rotation, not a compact holomorphic curve in the affine quadric. The asymptotic cone of the product is \(\mathbf C\times(\mathbf C^2/\{\pm1\})\). Hence complete smooth bubble algebraicity, Euclidean growth, and square-vanishing do not imply a global potential on the bubble. This example is noncompact and carries the class through a smooth core and an infinite-distance end. It is not an isolated-point compact-limit counterexample.

## A geometric existence theorem

The following input is different from assuming a primitive or potential.

**Theorem 2.** Suppose that every isolated end in (1) has, after shrinking, a smooth identification

\[
F:E\longrightarrow M\cap B(a,\varepsilon),
\tag{12}
\]

where \(M\subset\mathbf R^N\) is a bounded smooth subanalytic six-manifold, \(a\) is its only boundary point in a sufficiently small neighborhood, and \(F\) extends the missing end point to \(a\). Let \(h\) be the metric induced on \(M\) by Euclidean space. Assume

\[
C^{-1}F^*h\le g\le CF^*h.
\tag{13}
\]

Then \(\omega\) has a smooth bounded primitive on a smaller actual end. Consequently the primitive degrees are bounded; the hypothetical sequence (1) cannot have such ends at all its singular points.

**Proof.** Transfer \(\omega\) by \(F\). Its norm for \(h\) is bounded by (13), since the norm of \(\omega\) for \(g\) is constant. It is a smooth closed form. [Valette, arXiv:2001.05186v1, Lemma 5.5](https://arxiv.org/pdf/2001.05186v1) is a local \(L^p\) Poincaré lemma for sufficiently large \(p\), including \(p=\infty\), on the induced metric of a bounded subanalytic manifold. It therefore gives a bounded primitive. The underlying homotopy identity and boundedness are Propositions 4.5–4.6; Corollary 2.6 identifies weak and smooth \(L^p\) cohomology, so a smooth bounded primitive may be chosen.

Pulling it back gives \(\theta\) with \(d\theta=\omega\) and \(|\theta|_g\le C'\) on the actual end. Its cutoff error satisfies

\[
\frac1r\int_{A_p(r)}|\theta|\,dV_g\le C''r^5\to0.
\tag{14}
\]

The [proved compact-support criterion](metric-isolated-potential.md#a-cutoff-criterion-for-a-local-primitive) produces a compact four-cycle with nonzero \(\omega^2\)-period, contradicting (2). ∎

The map in (12) need not be holomorphic, and no tangent link is required to be smooth. The proof supplies actual local exactness and an estimate simultaneously. Uniform constants across possible limits are unnecessary; constants for each of the finitely many ends of the one limit suffice.

The induced-metric hypothesis is essential to the cited theorem. A normal analytic germ is a subanalytic set, but this does not make its Ricci-flat metric uniformly comparable to its induced Euclidean metric in an embedding. Neither a homeomorphism of germs nor algebraicity of a tangent cone supplies (13). The metric comparison has not been extracted from the unrestricted Ricci-flat GH hypotheses here.

This uses the large-\(p\), in particular \(L^\infty\), local theorem. Valette's separate low-\(p\) comparison with ordinary de Rham cohomology only gives an unspecified interval \(1\le p<p_0\), \(p_0>1\). It does not justify assuming that the critical exponent \(6/5\) in Proposition 1 lies in that interval.

## Current boundary

The square condition exposes a genuine concentration problem; it does not solve it by linear algebra on cohomology. On a punctured Stein representative of an isolated Cohen–Macaulay threefold, \(H^1(\mathcal O)=0\) converts **already known** de Rham exactness of a real \((1,1)\)-form into a single-valued \(\partial\bar\partial\)-potential, as recorded in the frozen [source lemma](metric-isolated-potential-source.md#a-precise-elementary-partialbarpartial-reduction). It still supplies neither that exactness nor boundedness.

No actual Ricci-flat isolated-metric-point end with a nonzero Kähler two-class has been produced here, and no theorem excluding one follows from (2) alone. The new positive geometric target is a comparison or contraction theorem strong enough to provide the local \(L^\infty\) Poincaré property, for example (12)–(13). The genuine unresolved case remains the unpolarized isolated end without such a metric description, with possible topology across nested scales.
