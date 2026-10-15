# Integral polarization and the missing noncollapse scale

Date: 2026-10-16. Batch 34 exploration. Status: an exact stable-systole calculation, a precise injectivity-scale restriction, and a comparison family showing the limit of an upper Chern-budget argument. The new quotient calculation has not undergone a separate independent review. The comparison polarization is not very ample. This note does not construct or exclude a sequence with very ample primitive \(H\), exactly \(c_2H=12\), and \(H^3\to\infty\).

## Conclusion

For a compact Kähler threefold with \(b_2=1\) and primitive integral Kähler class \([\omega]=H\), the exact stable systoles are

\[
\operatorname{stsys}_2(g)=1,
\qquad
\operatorname{stsys}_4(g)=\frac{H^3}{2}.
\tag{1}
\]

These control cycles with nonzero global real homology class. They permit small local torus cycles that are zero in global real homology.

There is a concrete comparison family of smooth projective Calabi–Yau threefolds with

\[
b_1=0,\quad b_2=1,\quad \pi_1=\mathbb Z/5,
\quad [\omega]=H\text{ primitive integral},
\quad H^3=1,\quad c_2H=10,
\tag{2}
\]

for which

\[
\sup_{p\in X_j}\operatorname{Vol}_{g_j}B(p,r)\longrightarrow0
\qquad\text{for every fixed }r>0.
\tag{3}
\]

In particular, primitive integral ampleness and the energy upper bound \(c_2H\leq12\) do not guarantee a noncollapsed basepoint at the integral scale. The comparison family (2) lacks three hypotheses of the target: very ampleness, the exact value twelve, and degree divergence. No conclusion about their combined force is claimed here.

## Exact stable systole

Put \(d=H^3\), and ignore torsion in the stable homology lattice. Since \(H\) is primitive and \(b_2=1\), there is a generator \(A\in H_2(X;\mathbb Z)/\mathrm{torsion}\) with \(\langle H,A\rangle=1\). The Kähler calibration gives

\[
\operatorname{mass}(T)\geq\left|\int_T\omega\right|
\]

for every real two-cycle, hence \(\|A\|_{\mathrm{st}}\geq1\).

For sufficiently large \(k\), two general divisors in \(|kH|\) intersect in a smooth complex curve \(C_k\). Its homology class and area are

\[
[C_k]=k^2dA,
\qquad
\operatorname{Area}(C_k)=k^2d.
\]

Thus the real cycle \(C_k/(k^2d)\) represents \(A\) with mass one. This proves the first equality in (1), without asserting that \(A\) is represented by an integral complex curve of degree one.

Likewise, \(B=\operatorname{PD}(H)\) generates the free part of \(H_4(X;\mathbb Z)\). Calibration by \(\omega^2/2\) gives \(\|B\|_{\mathrm{st}}\geq d/2\). A smooth divisor \(D_k\in|kH|\), divided by \(k\) as a real cycle, gives the matching upper bound.

Consequently an integral two-cycle of area less than one is zero in \(H_2(X;\mathbb R)\). An integral four-cycle of volume less than \(d/2\) is zero in \(H_4(X;\mathbb R)\). Neither statement controls the diameter of a bounding chain or requires a small loop to be trivial in a local fundamental group.

The usual stable-systolic cup-product framework, for example [Bangert–Katz](https://arxiv.org/abs/math/0204181), therefore supplies no new local volume bound here. In fact these particular calibrated norms satisfy the identity

\[
\operatorname{stsys}_2\operatorname{stsys}_4
=\frac d2=3\operatorname{Vol}(X,g).
\tag{4}
\]

## Injectivity scale

There is a precise positive restriction on bounded-curvature collapse. Suppose \(\iota_j=\operatorname{inj}_{g_j}(p_j)\to0\) and \(|\sec|\leq1\) on \(B(p_j,1)\). Then the metrics \(\iota_j^{-2}g_j\) have a complete flat Calabi–Yau limit with injectivity radius one. Its compact flat soul has real dimension between one and three.

The upper bound is the integrality part of [Zhang, Lemma 3.2, §3](https://doi.org/10.4467/20843828AM.17.005.7081), also available in [the preprint](https://arxiv.org/abs/0911.1028). Compact two-periods in the limit have the form

\[
\int_\Sigma\omega_\infty
=\lim_j\iota_j^{-2}n_j,
\qquad n_j\in\mathbb Z,
\]

so they vanish. On a finite torus cover of the flat soul, the restricted parallel two-form must therefore vanish; its tangent space is isotropic. This argument does not need Zhang's extra nonvanishing \(\Omega\)-period condition. That extra condition is used for the opposite dimension bound and the special Lagrangian fibration in Theorem 1.1.

This controls the soul of this particular flat limit. It does not bound every multiscale nilpotent rank or supply a lower bound for the original-scale limit dimension. In particular, an exact invariant two-form on a nilmanifold need not vanish, so one cannot silently replace the flat torus in this argument by an arbitrary nilpotent orbit.

## A collapsing comparison below cost twelve

Consider the Fermat family of smooth quintics

\[
Q_s=\left\{Z_0Z_1Z_2Z_3Z_4+e^{-s}\sum_{i=0}^4Z_i^5=0\right\}\subset\mathbb P^4,
\qquad s\longrightarrow\infty.
\tag{5}
\]

Let \(\widehat g_s\) be its Ricci-flat metric in \(c_1(\mathcal O_{Q_s}(1))\). In [Yang Li's published paper](https://doi.org/10.4310/ACTA.2022.v229.n1.a1), the working class is \(s^{-1}[\Delta]\), with \([\Delta]=aH\) for a fixed \(a>0\). Theorem 5.10 and Proposition 5.12 give a nontrivial bounded-diameter limit along a subsequence. Therefore

\[
\widehat g_s=(s/a)g_{\mathrm{CY},s},
\qquad
\operatorname{diam}(Q_s,\widehat g_s)\asymp\sqrt s.
\tag{6}
\]

Corollary 5.8 and Theorem 5.14 show on the regular regions that the integral-scale curvature is \(O(s^{-1})\), the injectivity radius is comparable to \(s^{-1/2}\), and the collapsing fibers are special Lagrangian three-tori. The stated numbers refer to the published version, pp. 48–51, rather than the earlier preprint numbering.

Here is the direct quotient calculation that reduces the Chern cost. Let \(\zeta\) be a primitive fifth root of unity and let \(a\) act by

\[
[Z_0:Z_1:Z_2:Z_3:Z_4]
\longmapsto
[Z_0:\zeta Z_1:\zeta^2Z_2:\zeta^3Z_3:\zeta^4Z_4].
\tag{7}
\]

The polynomial in (5) is invariant. Every nonidentity power of \(a\) has distinct projective eigenlines, so its fixed locus consists of the coordinate points. None lies on (5). The action is free. Its determinant is \(\zeta^{10}=1\), so it preserves the residue holomorphic volume form.

The natural linearization on \(\mathcal O(1)\) descends this bundle to an ample line bundle \(H_s\) on

\[
X_s=Q_s/\langle a\rangle.
\]

It is primitive because its pullback is the primitive hyperplane class. Lefschetz and passage to invariants give \(b_1(X_s)=0\), \(b_2(X_s)=1\), and \(\pi_1(X_s)=\mathbb Z/5\). The holomorphic forms in degrees one and two vanish, and the degree-three form descends.

On a quintic, adjunction gives \(c_2(TQ_s)=10H^2\) and \(H^3=5\). Dividing the intersection numbers by the étale covering degree gives

\[
H_s^3=1,
\qquad
c_2(X_s)H_s=10.
\tag{8}
\]

The degree-one equality also proves primitivity directly: if the free integral class of \(H_s\) were \(mH'_s\), then \(m^3\) would divide \(H_s^3=1\).

However, Riemann–Roch and Kodaira vanishing give

\[
h^0(X_s,H_s)=\chi(X_s,H_s)
=\frac{H_s^3}{6}+\frac{c_2(X_s)H_s}{12}
=\frac16+\frac{10}{12}=1.
\tag{8a}
\]

Thus \(H_s\) is not very ample. This is an additional failure of a hypothesis in the original primitive very ample residual, not a feature that can be omitted when applying this comparison.

Ricci-flat uniqueness makes \(\widehat g_s\) invariant, so it descends to the Ricci-flat metric in the actual integral class \(H_s\). Its total curvature energy is the same fixed universal Chern–Weil constant times ten for every \(s\).

## Uniform collapse at every basepoint

For completeness, one can deduce uniform collapse from (6) by an elementary comparison argument; no control near the singular part of the special Lagrangian fibration is needed.

Let \((M^n,g)\) be compact with \(\operatorname{Ric}\geq0\), volume \(V\), and diameter \(D\). For every \(p\), choose \(q\) with \(L=d(p,q)\geq D/2\). If \(0<r<D/4\), then

\[
B(p,r)\subset B(q,L+r)\setminus B(q,L-r).
\]

Bishop–Gromov comparison gives

\[
\begin{aligned}
\operatorname{Vol}B(p,r)
&\leq\left[1-\left(\frac{L-r}{L+r}\right)^n\right]V\\
&\leq\frac{4nr}{D}V.
\end{aligned}
\tag{9}
\]

For \((Q_s,\widehat g_s)\), one has \(V=5/6\) and \(D\to\infty\). Hence every fixed-radius ball collapses, uniformly in its center. A ball downstairs in \(X_s\) is the image of a ball with the same radius centered at any chosen lift, by lifting minimizing paths. Its volume is at most the volume upstairs, so (3) follows for the quotient as well.

This example preserves the strict Betti conditions, finite fundamental group, primitive integral ample polarization, Ricci-flat Kähler geometry, and a positive global curvature-energy budget smaller than twelve. Its polarization is not very ample, its degree is fixed, and its cost is ten rather than twelve. It therefore invalidates only an extraction argument using the preserved hypotheses; it does not show that the target primitive very ample sequence cannot admit the desired extraction.

The comparison degenerates complex structures within a deformation family. It does not rule out choosing a different metric or complex representative in each deformation class. Such a choice remains relevant when the intended conclusion is finiteness of deformation classes.

## The unresolved scale parameter

The comparison and the flat-soul restriction identify a concrete missing parameter. At points where \(Q_j=|\mathrm{Rm}|(p_j)\), compare the curvature radius \(Q_j^{-1/2}\) with the injectivity radius:

\[
\eta_j=\sqrt{Q_j}\,\operatorname{inj}(p_j).
\tag{10}
\]

Under suitable curvature control on growing neighborhoods, a positive lower bound for \(\eta_j\) permits smooth nonflat extraction at the curvature scale. If \(\eta_j\to0\), the injectivity scale can be much smaller; when the rescaled curvature tends to zero there, normalizing injectivity yields a flat limit with isotropic soul, rather than the desired nonflat limit.

Neither (1), the positivity of \(c_2H\), nor the upper budget \(c_2H\leq12\) supplies a lower bound for (10). A successful extraction for the target sequence may still use very ampleness, the exact equality \(c_2H=12\), and \(d\to\infty\), or a new scale comparison that excludes this collapse alternative. These additional hypotheses are not jointly tested by the comparison family. No quartic-growth, full-TALE, or weaker holomorphic-end conclusion follows from the estimates established here.
