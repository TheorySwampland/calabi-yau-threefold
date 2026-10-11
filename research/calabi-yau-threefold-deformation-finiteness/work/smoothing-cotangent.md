# Chern-class extension in a Stanley–Reisner smoothing

Date: 2026-10-12. Scope: the proposed use of relative cotangent complexes or singular Riemann–Roch to force integral extension of \(c_2(T_X)\) in a projective smoothing of a Stanley–Reisner 3-sphere. This note uses the integral specialization calculation in [smoothing-integral.md](smoothing-integral.md).

## Result

Gorenstein, Cohen–Macaulay, and semi-log-canonical central fibers do not force \(c_2(T_X)\), or even \(12c_2(T_X)\), to come from integral central cohomology. This fails in an actual Stanley–Reisner smoothing with Picard number one and primitive hyperplane class. The counterexample has

\[
H^3=13,\qquad c_2(X)H=58,
\]

and the image of \(c_2(X)\) in the free specialization cokernel has order 13.

An lci smoothing does have the proposed extension property: its perfect relative cotangent complex supplies an integral virtual tangent class. The Gorenstein and Cohen–Macaulay hypotheses do not supply that class. The primitive counterexample below therefore prevents applying this lci argument to arbitrary Stanley–Reisner smoothings.

## Primitive counterexample

Let \(K=P^7_4\) be the triangulated 3-sphere with Stanley–Reisner ideal

\[
I_K=(x_5x_7,\ x_1x_2x_5,\ x_1x_2x_6,\ x_3x_4x_6,\ x_3x_4x_7)
\subset\mathbf C[x_1,\ldots,x_7],
\tag{1}
\]

and put \(Z=\operatorname{Proj}\mathbf C[K]\). [Fausk, *Pfaffian Calabi–Yau threefolds, Stanley–Reisner schemes and mirror symmetry*, §3.7, Lemma 3.7.1 and Proposition 3.7.2, printed pp. 49–51](https://arxiv.org/pdf/1205.4871), gives a Pfaffian smoothing whose general fiber \(X\subset\mathbf P^6\) is a smooth Calabi–Yau threefold with

\[
(h^{1,1}(X),h^{1,2}(X))=(1,61).
\]

The construction deforms a \(5\times5\) skew matrix with quadrics in its first row and column and linear forms elsewhere. Its Pfaffian resolution has shifts

\[
0\longrightarrow\mathcal O(-7)
\longrightarrow\mathcal O(-5)\oplus4\mathcal O(-4)
\longrightarrow\mathcal O(-2)\oplus4\mathcal O(-3)
\longrightarrow\mathcal O
\longrightarrow\mathcal O_X\longrightarrow0.
\tag{2}
\]

Taking a general curve through the Stanley–Reisner parameter and shrinking the base gives a projective flat Gorenstein smoothing over a smooth curve. The codimension-three Pfaffian resolution supplies the Cohen–Macaulay and Gorenstein properties.

The following checks and consequences are independent of the Hodge-number computation. Enumerating the faces allowed by (1) gives

\[
f(K)=(7,20,26,13),\qquad h(K)=(1,3,5,3,1).
\tag{3}
\]

In particular \(Z\) is the reduced union of thirteen coordinate \(\mathbf P^3\)'s, and flatness gives \(H^3=13\). The sphere condition makes its Stanley–Reisner ring Gorenstein and Cohen–Macaulay. Its normalization is the disjoint union of those \(\mathbf P^3\)'s; the conductor on each is its full coordinate boundary. This normalization pair is log canonical, and the scheme is seminormal and has ordinary double crossings in codimension one. Thus \(Z\) is semi-log-canonical.

The central fiber is genuinely non-lci. On the chart \(x_1=1\), at the coordinate point where all other coordinates vanish, its local ideal is

\[
(x_5x_7,\ x_2x_5,\ x_2x_6,\ x_3x_4x_6,\ x_3x_4x_7).
\]

These five monomials are minimal generators of an ideal of height three.

The Hilbert series from (3), or the resolution (2), gives \(\chi(\mathcal O_X(H))=7\). Calabi–Yau Riemann–Roch then yields

\[
7=\frac{H^3}{6}+\frac{c_2(X)H}{12}
=\frac{13}{6}+\frac{c_2(X)H}{12},
\qquad c_2(X)H=58.
\tag{4}
\]

Moreover, \(H\) is primitive modulo torsion: if \(H=jh\) with \(h\) integral and primitive, then \(j^3\mid H^3=13\), so \(j=1\).

Write \(L_4=H^4(X,\mathbf Z)/\mathrm{tors}\). Since \(h^{1,1}(X)=1\), integral Poincaré duality gives a generator \(g\in L_4\) with \(\int_XHg=1\). Thus

\[
\overline{H^2}=13g,\qquad \overline{c_2(X)}=58g.
\tag{5}
\]

The central calculation in [smoothing-integral.md](smoothing-integral.md#specialization-image) applies to every triangulated 3-sphere and gives

\[
\operatorname{im}\bigl(H^4(Z,\mathbf Z)\xrightarrow{\operatorname{sp}_4}L_4\bigr)
=\mathbf Z\overline{H^2}=13\mathbf Zg.
\tag{6}
\]

Here \(H^4(Z,\mathbf Z)=\mathbf ZH^2\oplus\mathbf Z^6\), not a rank-one group. The additional summand has weight two and specializes trivially in the free target, which is pure of weight four. Its possible torsion image does not affect (6).

Equations (5)–(6) show that the free specialization cokernel is \(\mathbf Z/13\), and the Chern-class image is \(58\bmod13=6\), of order 13. In particular

\[
c_2(X),\ 12c_2(X)\notin
\operatorname{im}\bigl(H^4(Z,\mathbf Z)\to H^4(X,\mathbf Z)\bigr).
\tag{7}
\]

No torsion-freeness of \(H^4(X,\mathbf Z)\) is assumed. In the full integral specialization cokernel, and hence in the integral vanishing-cycle group, the order of the Chern-class image is divisible by 13; only its image in the free-lattice quotient is asserted to have order exactly 13.

## Sufficient extension hypothesis

Let \(f:\mathcal X\to\Delta\) be a projective flat lci morphism, smooth over \(\Delta^*\), with central fiber \(Z\) and smooth fiber \(X\). The relative cotangent complex \(L_f\) is perfect of Tor-amplitude \([-1,0]\); see [Stacks Project, Proposition 92.14.4](https://stacks.math.columbia.edu/tag/08SH). Its derived dual defines a perfect \(K\)-class, hence an integral Chern class

\[
\gamma=c_2(L_f^\vee)\in H^4(\mathcal X,\mathbf Z).
\]

The restriction of \(L_f^\vee\) to a smooth fiber is \(T_X\). Naturality of restriction and specialization therefore gives

\[
\operatorname{sp}_4(\gamma|_Z)=c_2(T_X).
\tag{8}
\]

The same argument works whenever \([T_X]\) extends to any perfect \(K\)-class on the total space. In the counterexample, (7) rules out such a perfect tangent extension. An ambient locally free resolution of \(\mathcal O_{\mathcal X}\), such as the Pfaffian resolution, is not a replacement for a perfect relative tangent class.

Combining (8) with the general specialization image (6) gives the necessary condition

\[
H^3\mid c_2(X)H
\tag{9}
\]

for an lci smoothing of a Stanley–Reisner 3-sphere to a strict Calabi–Yau threefold. This divisibility statement does not require Picard number one: extension itself places the free Chern class in \(\mathbf Z\overline{H^2}\). For the present \(K_r\), \(H^3=210+42r>12=c_2H\), so the lci extension hypothesis cannot hold. This does not exclude the arbitrary Gorenstein Cohen–Macaulay smoothings under investigation.

## Homological specialization

[Baum–Fulton–MacPherson, *Riemann–Roch for singular varieties*, printed pp. 102–104 and Chapter IV, §2](https://www.numdam.org/article/PMIHES_1975__45__101_0.pdf), constructs a homology Todd class. Its flat-family specialization goes from the general fiber to the central fiber. It does not provide an integral cohomology class on the central fiber whose specialization is \(c_2(T_X)\). The paper explicitly allows singular Todd classes that are not cap products of cohomology classes with the fundamental class.

For a Stanley–Reisner 3-sphere with \(d\) tetrahedra, the distinction is visible integrally. The same incidence calculation used in [smoothing-integral.md](smoothing-integral.md#integral-central-cohomology) gives \(H_2(Z,\mathbf Z)=\mathbf Z\ell\), where \(\ell\) is the class of a line in any component. Writing \([Z]\) as the sum of the component fundamental classes gives

\[
H^2\cap[Z]=d\ell.
\]

The weight-two summand of \(H^4(Z,\mathbf Z)\) restricts trivially to each component and therefore caps to zero. Consequently

\[
\operatorname{im}\bigl(H^4(Z,\mathbf Z)\xrightarrow{\cap[Z]}H_2(Z,\mathbf Z)\bigr)
=d\mathbf Z\ell.
\tag{10}
\]

The degree-13 smoothing can specialize an integral Chern cycle of degree 58 to a homology class \(58\ell\) on \(Z\). Equation (10) shows precisely why that homology class need not be the cap product of any integral degree-four cohomology class. Singular Riemann–Roch and the specialization obstruction are compatible.

## Remaining low-Chern question

The example proves that primitive polarization, Picard number one, and Gorenstein Cohen–Macaulay semi-log-canonical Stanley–Reisner geometry do not force integral Chern-class extension. It also rules out every proposed universal extension multiple not divisible by 13, including 12.

It does not rule out all possible uniform multiples in the primitive case, and it does not bound vanishing-cycle torsion under the additional condition \(c_2H=12\). Without primitivity, the edgewise quintic sequence in [smoothing-integral.md](smoothing-integral.md#unbounded-torsion-under-edgewise-subdivision) already rules out every fixed universal multiple. The outstanding obstruction for \(K_r\) would have to use its fixed low Chern intersection or further geometry, beyond the extension properties disproved here.
