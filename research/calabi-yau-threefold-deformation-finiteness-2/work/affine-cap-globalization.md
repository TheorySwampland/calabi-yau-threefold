# Globalization of a Gross–Siebert degeneration and a degree-one cap

Date: 2026-10-28. Status: exact obstruction for a prescribed polarized germ; a finite-jet obstruction under an explicit local rank hypothesis; no universal cap theorem for a fixed affine intersection complex. The result concerns actual projective families or the projective formal and analytic families supplied by reconstruction.

The [Hodge-cap note](affine-hodge-cap.md) proves that a nonisotrivial semistable family over a complete curve has a compatible one-fiber log Calabi–Yau cap precisely when its base is \(\mathbb P^1\) and its Hodge line has degree one. That result does not settle whether another smoothing of the same central log scheme, or another realization of the same affine complex, admits a cap.

## The quantifier that matters

There are three different requests.

* Preserve the entire polarized formal degeneration, allowing an invertible formal change of its parameter.
* Preserve a prescribed finite-order polarized or logarithmic deformation, while choosing higher terms.
* Preserve only the polarized central log scheme or its affine intersection complex, while choosing a different smoothing germ.

The first request has the moduli obstruction proved below. The second has a bounded-degree jet obstruction in a log-deformation sector with at least two effective moduli directions. Neither result disproves the existence of one favorable smoothing germ for every admissible central log scheme. Still less do they exclude an unrelated proper log Calabi–Yau fourfold pair having the same dual complex.

These distinctions also separate the present result from the base-change example in the previous note. Here the obstruction is fixed by the germ's moduli image or by a finite jet, rather than by an unnecessarily complicated choice of a complete base cover.

## What reconstruction and algebraization supply

[Gross–Siebert, *From real affine geometry to complex geometry*, Theorem 1.30](https://annals.math.princeton.edu/wp-content/uploads/annals-v174-n3-p01-p.pdf) constructs a formal toric degeneration from a locally rigid positive pre-polarized toric log Calabi–Yau pair with proper components. Positive simple affine data give the relevant local rigidity.

Their Corollary 1.31, on printed page 1331, uses the vanishing of \(H^1(\mathcal O)\) and \(H^2(\mathcal O)\) to extend an ample line bundle and applies Grothendieck existence. Its base is

\[
\operatorname{Spec}\mathbb C[[t]],
\]

not \(\mathbb A^1\) and not \(\mathbb P^1\). The doubled brackets are lost in some extracted PDF text. Projectivity over this complete DVR does not assign a degree to a Hodge line on a complete algebraic curve.

[Ruddat–Siebert, arXiv:1907.03794v1, Theorem 1.9, Theorem 4.4 and §4.3](https://arxiv.org/pdf/1907.03794v1) prove analytic convergence without reparametrization and logarithmic versality for the canonical families in their stated scope. Theorem 4.4 assumes a compact orientable polarized integral affine manifold with simple singularities, nonzero \(c_1(\varphi)\), and empty boundary or an affine boundary. Its conclusion is a proper flat analytic family over \(U\times\Delta\), where \(U\) is a neighborhood in the gluing-parameter torus. This is a local statement; it does not make the canonical parameter a rational function on a complete algebraic curve.

[Artin, *Algebraic approximation of structures over complete local rings*, Corollary 2.2](https://www.numdam.org/item/PMIHES_1969__36__23_0.pdf) approximates an effective formal object, to any specified finite order, on an étale neighborhood of the chosen base point. The approximation need not preserve the entire formal arc. An étale neighborhood of an open subset of \(\mathbb A^1\) also need not compactify to a rational curve.

A simple exact illustration is a smooth projective curve \(C\) of positive genus, a point \(p\), and a nonconstant rational function \(u:C\to\mathbb P^1\) unramified at \(p\). The local base is étale over \(\mathbb A^1\), and its completion is \(\mathbb C[[u-u(p)]]\). Nevertheless, the germ of the identity map to \(C\) cannot come from a nonconstant map from any open subset of \(\mathbb P^1\): properness would extend it to \(\mathbb P^1\to C\), contradicting Riemann–Hurwitz.

Formal smoothness of a versal deformation base has no stronger global consequence. It gives formal affine coordinates near a point; it does not produce a rational curve of prescribed Hodge degree in moduli.

## The moduli image of the full germ is fixed

Fix a finite-type moduli stack \(\mathcal M\) of polarized smooth strict Calabi–Yau threefolds containing the general fibers under consideration, and let \(M\) be its separated coarse moduli space. Fixing the polarization and Hilbert polynomial places the problem in such a finite-type sector.

A projective formal degeneration with smooth generic fiber determines

\[
\gamma:\operatorname{Spec}\mathbb C((t))\longrightarrow M.
\]

Let \(Z\subset M\) be the reduced Zariski closure of its image. On an affine open, \(Z\) is determined by the kernel of the induced homomorphism to \(\mathbb C((t))\). It is therefore unchanged by an isomorphism of polarized formal families, by an invertible reparametrization, or even by a finite ramified extension of the local parameter.

Suppose that the full germ is induced by an algebraic family over an open subset of a smooth complete curve \(C\). Then \(\gamma\) factors through its generic point, and \(Z\) is precisely the image closure of the global moduli map. Consequently:

\[
\dim Z\ge2
\quad\Longrightarrow\quad
\text{no exact globalization over any finite-type algebraic curve}.
\tag{1}
\]

A one-parameter formal or analytic arc can have image closure of dimension at least two: the elementary arc \(t\mapsto(t,e^t)\) in \(\mathbb A^2\) illustrates this distinction. Equation (1) is not a claim that the particular canonical Gross–Siebert ray has such an image; it is an exact test if that image can be determined.

If \(Z\) is a curve, let \(C_Z\) be the normalization of its closure in a projective compactification of \(M\). Every nonconstant algebraic globalization of the same full germ induces a finite morphism

\[
C\longrightarrow C_Z.
\tag{2}
\]

Indeed, its moduli map extends to the projective closure and factors through its normalization. Riemann–Hurwitz now gives

\[
g(C_Z)\ge1
\quad\Longrightarrow\quad
\text{no globalization of this germ over }\mathbb P^1.
\tag{3}
\]

The genus in (3) is that of the actual coarse moduli image. Merely replacing a rational moduli curve by a high-genus covering base does not establish (3).

## Hodge degree on the image curve

There is a canonical compactification suited to this obstruction. [Bakker–Filipazzi–Mauri–Tsimerman, arXiv:2508.19215v2, Corollary 7.9](https://arxiv.org/html/2508.19215v2#S7.SS3) gives a normal projective Hodge compactification \(\overline M=M^{\mathrm{BBH}}\) and a positive integer \(k\) such that a descended \(k\)-th power of the Hodge line extends to an ample line bundle \(A\). For a family with unipotent monodromy over an open curve, the extended moduli map satisfies

\[
\bar\mu^*A\simeq\lambda^{\otimes k}.
\tag{4}
\]

Replacing \(k,A\) by a common positive power, assume that \(A\) is very ample. The integer \(k\) is fixed for this finite-type moduli sector; no uniform bound on it across all Calabi–Yau threefolds is asserted.

For a nonconstant germ with one-dimensional image, write \(\nu:C_Z\to\overline M\) for the normalization map and define

\[
h_Z=\frac{\deg\nu^*A}{k}>0.
\tag{5}
\]

If a semistable globalization factors through (2) with degree \(d\), then (4) gives

\[
\deg\lambda=d\,h_Z.
\tag{6}
\]

Thus a degree-one cap globalization preserving this polarized germ requires

\[
\boxed{
C_Z\simeq\mathbb P^1,\qquad d\,h_Z=1.
}
\tag{7}
\]

If \(h_Z=a/b\) in lowest positive terms, (7) forces \(a=1\) and \(d=b\). In particular \(h_Z>1\), or a reduced numerator greater than one, obstructs degree-one globalization. Since \(A\) is a line bundle, the possible degree \(d\) in (7) divides \(k\).

These necessary conditions are not sufficient: one still has to lift the coarse moduli map to an actual family with its polarization and the required reduced degeneration. Finite covers introduced to obtain such a lift can raise the Hodge degree.

The obstruction is realized for actual smooth projective Calabi–Yau germs, not just abstract formal moduli spaces. Any positive-dimensional polarized Calabi–Yau moduli component of dimension at least two has curves whose image normalizations have positive genus and arbitrarily large \(A\)-degree. One can take high-degree smooth complete-intersection curves on a resolution of its projective compactification, not contained in the exceptional locus or boundary; the map to their image is birational. After a finite cover of the curve, an actual family is obtained from an atlas of the moduli stack, and after semistable reduction it is a projective family. Its smooth-fiber germ has the same high-genus image curve, so (3) applies. Smooth quintic threefolds provide a component of dimension \(101\).

This construction does not assert that those selected boundary germs are positive simple Gross–Siebert degenerations. Its role is to demonstrate, within actual strict Calabi–Yau geometry, why algebraicity and unobstructed local deformation alone cannot imply a degree-one globalization.

## A finite-jet obstruction

The image-curve criterion fixes the entire formal germ. There is also an obstruction detectable at finite order.

Let

\[
H=\operatorname{Hom}_k(\mathbb P^1,\overline M)
\]

denote maps of \(A\)-degree \(k\). This is a scheme of finite type. Indeed, with the product polarization on \(\mathbb P^1\times\overline M\), the graph of such a map is a copy of \(\mathbb P^1\) with Hilbert polynomial

\[
P(m)=(k+1)m+1;
\]

the graph locus is an open subspace of the corresponding finite-type Hilbert scheme. Put \(b=\dim H\), omitting empty components.

Every semistable degree-one cap supplies a point of \(H\), by (4). To form its parametrized \(N\)-jet at a chosen boundary point, one may also choose the point of \(\mathbb P^1\), and an invertible source parameter modulo \(t^{N+1}\). The latter has \(N\) parameters. Hence the set \(J_N^{\mathrm{cap}}\) of all such target jets satisfies

\[
\dim J_N^{\mathrm{cap}}\le b+1+N.
\tag{8}
\]

This estimate includes arbitrary formal reparametrization of the source. Imposing a specified target point or lower-order jet only decreases the dimension.

Now assume that a local polarized deformation chart is a smooth analytic germ \((S,s)\) of dimension \(r\ge2\), and that its classifying map extends holomorphically to

\[
\alpha:(S,s)\longrightarrow(\overline M,z)
\]

with generic rank \(r\). Assume also that the chart contains smoothing arcs transverse to its selected degeneration divisor. These are the explicit hypotheses of the following argument.

Choose such an arc \(\eta_0\) along which some \(r\times r\) Jacobian minor of \(\alpha\) is nonzero, and let its order in \(t\) be \(e\). Fix any prefix of \(\eta_0\) through order \(N_0\). For \(N>N_0\), varying the remaining source coefficients gives \(r(N-N_0)\) parameters.

Over \(\mathbb C[[t]]\), the selected Jacobian matrix has Smith exponents \(e_1,\ldots,e_r\ge0\) with \(\sum e_i=e\). Its action on truncated variations has rank at least

\[
r(N-N_0)-e.
\]

Therefore the corresponding target arc-jet locus has dimension at least this number. Whenever

\[
(r-1)N>b+1+rN_0+e,
\tag{9}
\]

that locus cannot be contained in \(J_N^{\mathrm{cap}}\).

It follows that there are smoothing \(N\)-jets extending the chosen prefix that cannot be completed to any degree-one cap, irrespective of all choices at higher order. Each chosen source jet extends to a convergent arc by choosing polynomial source coordinates. Transversality and smooth general fiber are retained on the relevant open subset of jets.

The proof is finite-dimensional. It does not require counting infinitely many formal arcs, and it does not assert that the jets of bounded-degree maps form a closed set. Finite type and the strict dimension inequality suffice.

## Application to a Gross–Siebert sector

Ruddat–Siebert provide the analytic logarithmically versal family in the scope stated above. For a projective polarized sector with smooth strict Calabi–Yau fibers, its classifying map over the punctured disk is a genuine moduli map. [Bakker–Filipazzi–Mauri–Tsimerman, Theorem 1.9 or Theorem 5.5](https://arxiv.org/html/2508.19215v2#S5.SS1) supplies the holomorphic extension to \(\overline M\): the induced period map is locally liftable because it comes from the family.

If the sector has at least two effective moduli directions, choose a smooth local slice on which the extended classifying map has generic rank equal to the slice dimension \(r\ge2\), and which contains a transverse smoothing arc. The finite-jet argument applies to that slice. Directions inducing isomorphic families are not counted toward \(r\).

Arcs through the same central point retain the chosen central log scheme. Fixing an initial prefix also retains its prescribed finite-order deformation. Thus, in such a sector, an assertion that **every smoothing germ** admits a degree-one cap globalization is false: some finite jets already prevent it.

This concerns arbitrary smoothing arcs in the logarithmically versal Gross–Siebert family, including variation of the gluing parameters with \(t\). It does not show that a specified canonical ray with constant gluing parameters fails to globalize. Nor does it show that every smoothing of the fixed central object fails.

The jet argument constructs projective formal or polarized analytic germs. To replace a selected bad jet by an algebraic family over a finite-type curve, approximation must be applied to a finite-presentation moduli problem retaining the relevant logarithmic data and the map to \(\overline M\). A Hilbert-scheme approximation alone does not automatically retain every divisorial logarithmic structure. [Olsson, *Logarithmic geometry and algebraic stacks*, Theorem 1.1](https://www.numdam.org/article/ASENS_2003_4_36_5_747_0.pdf) gives algebraicity and local finite presentation of the stack of fine log structures; it is not, by itself, a theorem that every divisorial Gross–Siebert deformation problem is represented by the particular global chart required here. No stronger algebraic approximation claim is used.

## The remaining universal-cap question

For a fixed polarized central log scheme, one would need to find at least one rational curve in the appropriate moduli compactification with Hodge degree one, a lift to an actual family, and the prescribed degeneration at one point. Local positivity, simplicity, logarithmic versality, and projective effectivity over \(\mathbb C[[t]]\) do not provide that rational curve.

An affirmative theorem for all central affine data would have to select favorable smoothing directions and higher terms. It cannot be obtained by claiming that every formal smoothing has a rational algebraization or that every analytically convergent canonical coordinate extends algebraically to \(\mathbb P^1\).

Conversely, the obstructions proved here cannot rule out an unrelated cap with the same dual complex, or a different smoothing of the same central log scheme. They isolate the additional global datum that a cap construction must control: the rational curve and its Hodge degree in moduli. The existence of one favorable smoothing for every positive simple polarized three-dimensional affine complex remains unresolved by this argument.
