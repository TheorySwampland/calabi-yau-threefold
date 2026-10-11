# Analytic route: a diameter obstruction inside one deformation class

Status: a derived obstruction to a proposed proof strategy, not a counterexample to deformation finiteness. The argument combines established metric degeneration results with elementary properties of smooth quintics. Recorded 2026-10-12.

## Main result

There is a sequence of smooth projective Calabi–Yau threefolds in one smooth projective deformation class such that the infimum of the Ricci-flat diameter over **all integral ample polarization classes** tends to infinity. The polarization degree can nevertheless stay equal to \(5\). Thus a uniform diameter estimate for a suitably chosen integral polarization on **every** threefold is already false inside the quintic class.

This does not exclude uniform geometric bounds on **one selected representative from each deformation class**. It distinguishes that potentially useful quantifier from an unnecessarily strong pointwise metric estimate.

## Explicit family

Consider the Fermat degeneration

\[
X_t=\left\{Z_0Z_1Z_2Z_3Z_4+t\sum_{i=0}^{4}Z_i^5=0\right\}\subset\mathbf P^4,
\qquad t\longrightarrow0.
\]

Put

\[
B=\mathbf A^1_{\mathbf C}\setminus\left(\{0\}\cup\{t:(5t)^5=-1\}\right).
\]

The displayed equation defines a smooth projective family over the connected smooth quasi-projective curve \(B\). Here is an elementary smoothness check. For \(t\ne0\), a singular point cannot have a zero coordinate: the remaining partial derivatives would force every coordinate to vanish. If all coordinates are nonzero and \(P=Z_0\cdots Z_4\), the singularity equations imply

\[
P+5tZ_i^5=0\quad\text{for every }i,
\]

and multiplying them yields \((5t)^5=-1\). Removing those parameters therefore suffices.

Adjunction gives \(K_{X_t}\simeq\mathcal O_{X_t}\). The hypersurface exact sequence gives \(H^1(X_t,\mathcal O)=H^2(X_t,\mathcal O)=0\). Hence all fibers belong to the class in the research question, and they are equivalent under its precise smooth projective deformation relation.

Let \(H_t=\mathcal O_{\mathbf P^4}(1)|_{X_t}\). Then \(H_t^3=5\). Integral weak Lefschetz, followed by the exponential sequence and the preceding vanishing, gives

\[
\operatorname{Pic}(X_t)=\mathbf Z[H_t].
\]

Every ample line bundle is consequently \(H_t^{\otimes k}\) for an integer \(k\ge1\).

## Metric normalization

Let \(\widehat\omega_t\in c_1(H_t)\) denote the Ricci-flat Kähler form. Li–Tosatti's Theorem 1.1 treats instead the rescaled form

\[
\omega_t=\frac{\widehat\omega_t}{|\log|t||}.
\]

For a degeneration with positive-dimensional essential skeleton, it proves that the diameter in this **rescaled** class has upper and positive lower bounds independent of \(t\). The Fermat family is a large complex structure degeneration; its explicit form and normalization are also treated by Yang Li. The sources are [Li–Tosatti, Theorem 1.1](https://arxiv.org/html/2006.13068v2#S1) and [Li, introduction and Theorem 5.10](https://arxiv.org/html/1912.02360v1#S1).

Scaling a Riemannian metric by \(a>0\) multiplies its diameter by \(a^{1/2}\). Therefore, for fixed constants \(0<c\le C<\infty\),

\[
c\sqrt{|\log|t||}\le
\operatorname{diam}(X_t,\widehat\omega_t)
\le C\sqrt{|\log|t||}.
\]

Yau uniqueness implies that the Ricci-flat form in \(c_1(H_t^{\otimes k})\) is \(k\widehat\omega_t\). It follows that

\[
\inf_{L\text{ ample on }X_t}
\operatorname{diam}(X_t,\omega_{\mathrm{RF},L})
=\operatorname{diam}(X_t,\widehat\omega_t)
\longrightarrow\infty.
\]

This argument is unaffected by inserting the conventional fixed factor \(2\pi\) into the curvature/Kähler-class normalization.

There is also no remedy by normalizing total volume to one. In complex dimension three, dividing \(k\widehat\omega_t\) by the cube root of its total volume cancels \(k\); the resulting metric is a fixed constant multiple of \(\widehat\omega_t\), independently of the polarization power. Its diameter still diverges.

Conversely, normalizing diameter to one forces volume to zero. With \(g_t\) the metric of \(\widehat\omega_t\),

\[
\operatorname{Vol}\bigl(X_t,\operatorname{diam}(g_t)^{-2}g_t\bigr)
=\frac{\operatorname{Vol}(X_t,g_t)}{\operatorname{diam}(g_t)^6}
\asymp |\log|t||^{-3}\longrightarrow0.
\]

Thus changing scale exchanges diameter divergence for collapse; it does not produce the noncollapsed metric compactness needed for uniform projective embeddings.

## Consequence for a Sobolev-based approach

For fixed-volume Ricci-flat six-manifolds, a uniform critical Sobolev inequality

\[
\left(\int|u|^3\,dV\right)^{2/3}
\le S\int(|\nabla u|^2+u^2)\,dV
\]

would give a uniform lower volume bound for all metric balls of radius at most one. Indeed, apply it to a Lipschitz cutoff equal to one on \(B(x,r)\), supported in \(B(x,2r)\), with gradient bounded by \(2/r\); smooth approximation allows its use in the inequality. Bishop–Gromov gives \(V(2r)\le2^6V(r)\), so

\[
V(r)^{2/3}\le64S(4r^{-2}+1)V(r),
\qquad
V(r)\ge(320S)^{-3}r^6\quad(0<r\le1).
\]

Packing disjoint balls along a minimizing geodesic then bounds diameter. Consequently **no such uniform \(S\) exists along the fixed-degree quintic family above**. A program that needs this Sobolev estimate for every member cannot derive it merely from the Calabi–Yau condition and bounded degree.

The packing implication has an elementary quantitative version in real dimension \(d\). If total volume is at most \(V\) and

\[
\operatorname{Vol} B(x,r_0)\ge\kappa r_0^d
\]

for every point, take centers spaced \(2r_0\) apart along a diameter-realizing geodesic. Their open \(r_0\)-balls are disjoint, and their number exceeds \(D/(2r_0)\). Hence

\[
D\le\frac{2V}{\kappa r_0^{d-1}}.
\]

This step needs no curvature bound.

## A valid conditional metric bridge

Fix the normalization \([\omega_L]=2\pi c_1(L)\). For any collection \(\mathcal S\) of threefolds in the problem, suppose every member admits an ample line bundle whose Ricci-flat metric has diameter at most \(D\). Then \(\mathcal S\) is algebraically bounded and meets only finitely many of the specified deformation classes.

To see the quantitative input, integrality and Bishop–Gromov give

\[
\frac{(2\pi)^3}{6}
\le \operatorname{Vol}(X,\omega_L)
=\frac{(2\pi)^3}{6}L^3
\le\frac{\pi^3}{6}D^6.
\]

In particular, \(1\le L^3\le D^6/8\). For the upper estimate, fix a point, place the entire manifold in the ball of radius \(D+\varepsilon\), compare to the Euclidean six-ball, and let \(\varepsilon\downarrow0\). There is no separate volume hypothesis here.

[Liu–Székelyhidi, Theorem 1.1](https://arxiv.org/pdf/1804.08567) provides uniform projective embeddings from fixed dimension, a Ricci lower bound, diameter upper bound, positive total-volume lower bound, and a Hermitian polarization with curvature \(-i\omega\). Ricci-flat integral metrics satisfy these assumptions; the same introduction deduces finitely many Hilbert polynomials. This is an available embedding theorem and requires no full-curvature bound. Alternatively, [Donaldson–Sun, Theorem 1.2](https://arxiv.org/pdf/1206.2609) applies after partitioning by the finitely many possible volumes and using Bishop–Gromov for ball noncollapse. Explicitly, for \(0<r\le D\),

\[
\operatorname{Vol}B(x,r)\ge
\frac{r^6}{D^6}\operatorname{Vol}(X)
\ge\frac{(2\pi)^3}{6D^6}r^6.
\]

One then uses the smooth Calabi–Yau Hilbert locus and its universal family, rather than trying to infer deformation equivalence from diffeomorphism alone. [Szendrői, Theorem 1.3, Lemma 1.4 and the following paragraph](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf) give the relevant smoothness and family construction. Finitely many connected smooth quasi-projective Hilbert-locus components provide the required families.

This yields an exact representative-level reformulation of the research question:

\[
\#(\mathcal C/\!\sim_{\mathrm{def}})<\infty
\quad\Longleftrightarrow\quad
\exists D<\infty\ \forall X\in\mathcal C\ \exists Y\sim_{\mathrm{def}}X\ \exists L\text{ ample on }Y:
\operatorname{diam}(Y,\omega_L)\le D.
\]

The forward implication chooses finitely many representatives and their polarizations, then takes a maximum. The reverse implication applies the proved bridge to the chosen representatives. This reformulation does not solve the missing representative-selection problem. The quintic example shows why replacing \(Y\sim_{\mathrm{def}}X\) by \(Y=X\) would make it false.

There is a stronger algebraic shortcut when a polarization-volume bound is already available: [Siu, Theorem 0.1](https://aif.centre-mersenne.org/item/10.5802/aif.1378.pdf) bounds a very-ampleness exponent in terms of dimension, \(L^3\), and \(K_X\cdot L^2\). Here the last term is zero. Thus bounded polarization degree already supplies algebraic boundedness; adding a diameter hypothesis is unnecessary in that situation. The numerical route in this research unit develops that reduction separately.

## Assessment of the cited pluripotential program

[Dat, arXiv:2610.00361v1](https://arxiv.org/html/2610.00361v1) explicitly leaves key uniform estimates open. More specifically, Theorem 3.1 assumes its volume–capacity inequality in hypothesis (iv), and Theorem 4.6 separately assumes the uniform Sobolev estimate. Theorem 5.2 assumes controlled background geometry and regularity of Monge–Ampère data. These are substantive additional inputs, not consequences of the class definition.

There is also a repairable issue in Theorem 5.1: its proof uses Bishop–Gromov in the wrong direction when comparing a large radius \(d_j/2\) to the smaller radius \(r_0\). Its asserted explicit diameter formula therefore does not follow. The qualitative conclusion does follow from the packing argument above. This correction neither supplies a uniform Sobolev constant nor removes the quintic obstruction.

The central research consequence is stronger than the observation that a paper leaves a gap: an all-member uniform noncollapse/diameter strategy is incompatible with an explicit family already contained in a single deformation class. Any viable analytic reduction should select representatives or control collapsing degeneration in a way that bounds components rather than all metric moduli.
