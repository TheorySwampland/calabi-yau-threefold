# Rank-one smoothing specialization

This note continues the primitive Stanley–Reisner smoothing route without modifying its frozen predecessor. Let \(Z_K=\operatorname{Proj}\mathbb C[K]\), where \(K\) is a simplicial three-sphere with \(n=f_0(K)\), \(d=f_3(K)\), and let an actual projective smoothing have strict Calabi–Yau general fiber \(X\). Assume \(\rho(X)=1\) and that the inherited polarization \(L\) is primitive in \(H^2(X,\mathbb Z)/\mathrm{tors}\).

## Provenance

The integral specialization defect, central integral cohomology, degree-four vanishing-cycle torsion, and maximal unipotence were already established in the input-referenced predecessor unit:

* [Integral vanishing cycle of a hypothetical smoothing](../../calabi-yau-threefold-deformation-finiteness/work/smoothing-integral.md).
* [Smoothing topology](../../calabi-yau-threefold-deformation-finiteness/work/smoothing-topology.md).
* [Chern-class extension in a Stanley–Reisner smoothing](../../calabi-yau-threefold-deformation-finiteness/work/smoothing-cotangent.md).

In particular the previous work already gives

\[
\operatorname{im}\bigl(H^4(Z_K,\mathbb Z)\to
H^4(X,\mathbb Z)/\mathrm{tors}\bigr)=\mathbb ZL^2,
\qquad
H^4(X,\mathbb Z)/(\mathrm{tors}+\operatorname{im}\operatorname{sp}_4)
\cong\mathbb Z/d.
\]

The actual cokernel of \(\operatorname{sp}_4\) is finite, injects into the integral vanishing-cycle group \(V^4=\mathbb H^4(Z_K,R\Phi_f\mathbb Z)\), and has a quotient \(\mathbb Z/d\). Thus \(V^4\) contains an element of order \(d\). If \(H^4(X,\mathbb Z)\) is torsion-free, then \(\mathrm{tors}\,V^4\cong\mathbb Z/d\). These are inherited results, not new progress here.

## Current integral invariant-cycle theorem

Arapura–Greer–Zhang, [*Failure of the invariant cycle theorem over \(\mathbb Z\)*, arXiv:2602.07302v2](https://arxiv.org/pdf/2602.07302v2), 15 May 2026, Theorem 1.4/4.2 proves the integral local invariant-cycle theorem in degree two for semistable projective degenerations whose smooth fiber has \(q=0\). It includes torsion classes. Their Proposition 4.1 gives a sufficient criterion in degree \(k\): \(H^{k-1}(X_t,\mathbb Q)=0\) and torsion-freeness of the specified central homology group. Their Theorem 1.5 supplies semistable counterexamples to integral invariant cycles in general.

The degree-two theorem applies after semistable reduction of the Calabi–Yau smoothing. It does not apply directly to the original Stanley–Reisner model, whose total space need not be smooth and whose central fiber need not be a normal-crossing divisor. Nor does Proposition 4.1 cover degree four here: its vanishing condition would require \(H^3(X,\mathbb Q)=0\), whereas a strict Calabi–Yau threefold has \(b_3\geq2\).

Applying the degree-two result to a relative hyperplane surface, then using its Gysin map, does not by itself force saturation in degree four of the threefold. The next calculation isolates the missing integral statement.

## Invariant Gysin obstruction

Take a smooth surface \(i:S\hookrightarrow X\) in \(|mL|\), with \(m\geq1\) chosen so the linear system supplies such a surface. Put \(A=L|_S\). Integral weak Lefschetz makes the inclusion of free degree-two lattices saturated, so \(A\) remains primitive: the relevant relative group \(H^3(X,S;\mathbb Z)\) is torsion-free, as also recorded in Arapura–Greer–Zhang, Lemma A.1. The free intersection pairing on \(H^2(S,\mathbb Z)\) is unimodular. Therefore

\[
\Lambda=H^2(S,\mathbb Z),\qquad
\varphi:\Lambda\longrightarrow\mathbb Z,\quad
\alpha\longmapsto\int_S A\alpha
\]

is surjective. Torsion classes lie in its kernel and cause no ambiguity. If \(g\) denotes the positive generator of \(H^4(X,\mathbb Z)/\mathrm{tors}\) dual to \(L\), the projection formula gives

\[
i_*(\alpha)\bmod\mathrm{tors}=\varphi(\alpha)g,
\qquad
A^2=md.
\tag{1}
\]

Let \(\Gamma\) be any monodromy group acting on this surface cohomology and fixing \(A\). It can be the cyclic local monodromy group of a degeneration, or the fundamental group of the smooth locus of a pencil. Set \(P=\ker\varphi\). Taking invariants of the exact sequence

\[
0\longrightarrow P\longrightarrow\Lambda
\xrightarrow{\varphi}\mathbb Z\longrightarrow0
\]

gives

\[
\Lambda^\Gamma\xrightarrow{\varphi}\mathbb Z
\xrightarrow{\delta}H^1(\Gamma,P).
\tag{2}
\]

Define \(\varepsilon=\delta(1)\). For a chosen lift \(\alpha\) of \(1\), it is represented by the cocycle

\[
\gamma\longmapsto\gamma\alpha-\alpha.
\]

Since \(A\) is invariant and \(\varphi(A)=md\), equation (2) proves

\[
md\,\varepsilon=0,\qquad
\varphi(\Lambda^\Gamma)=\operatorname{ord}(\varepsilon)\,\mathbb Z,
\qquad
\operatorname{ord}(\varepsilon)\mid md.
\tag{3}
\]

Here the order of the zero class is one. Invariant classes have primitive Gysin image exactly when \(\varepsilon=0\). An integral invariant-cycle theorem says that invariant classes lift to a total or central fiber. It does not say that the extension (2) splits, and it therefore does not remove \(\varepsilon\).

For the local monodromy representation of \(\Gamma=\mathbb Z\), with generator acting by \(T\), this obstruction has the concrete form

\[
\varepsilon=[(T-I)\alpha]\in P/(T-I)P.
\tag{4}
\]

Thus a degree-four saturation argument via a surface must control the torsion class (4), in addition to proving integral lifting in degree two.

## Actual pencil realizing the whole index

This distinction occurs in an actual projective construction for each fixed \(X\) under consideration. Choose a Lefschetz pencil in \(|mL|\) with smooth base curve, and let \(\widetilde X\to\mathbb P^1\) be the blowup resolving the pencil. The blowup formula gives

\[
H^2(\widetilde X,\mathbb Q)
=H^2(X,\mathbb Q)\oplus\mathbb Q[E].
\]

Its restriction to a smooth surface fiber has image \(\mathbb QA\): the first summand restricts to that line, while \(E|_S\) is the base-curve class \(mA\). The rational global invariant-cycle theorem, in the form recalled in Arapura–Greer–Zhang §8, identifies the rational invariant subspace with this image. Consequently the free integral invariant lattice is exactly \(\mathbb ZA\), because \(A\) is primitive. The ambient class itself supplies an integral lift of its generator.

Nevertheless (1) gives

\[
i_*(\Lambda^\Gamma)\bmod\mathrm{tors}
 =md\,\mathbb Zg,
\qquad
\operatorname{ord}(\varepsilon)=md.
\tag{5}
\]

This is a geometric realization of the nonzero extension obstruction, not merely an abstract lattice compatible with some Hodge numbers. It does not construct new threefolds, assume that \(d\) is unbounded, or identify pencil monodromy with the monodromy of a Stanley–Reisner smoothing. It shows precisely that even full integral lifting of the invariant divisor lattice on a surface does not provide primitive degree-four classes on the ambient threefold.

For the fixed canonical-surface choice \(m=121\), the index in (5) is \(121d\). The further canonical embedding changes the presentation of the surface; it does not change this lattice calculation. The main route develops that application in [Rank-one smoothing lattice](rank-one-smoothing-lattice.md).

## Remaining geometric condition

The new source check adds no uniform bound on \(d\), on the torsion of \(V^4\), or on \(n\). The earlier implication \(d\leq6n\) is not strengthened here.

A successful integral route would need a property of the actual Stanley–Reisner smoothing that controls its degree-four specialization defect or forces a suitable surface obstruction \(\varepsilon\) to vanish. The integral degree-two invariant-cycle theorem does neither. Semistable reduction also changes the central fiber, so classes that lift on the semistable model cannot be assumed to descend to \(Z_K\).

The alternative of extending an integral virtual tangent class is already excluded in general by the predecessor's primitive Picard-one degree-\(13\) smoothing: its \(c_2\) image has order divisible by \(13\) in the specialization cokernel. Gorenstein and Cohen–Macaulay hypotheses do not provide a perfect relative cotangent complex. Thus that extension would be an additional geometric theorem, not a consequence of the present assumptions.
