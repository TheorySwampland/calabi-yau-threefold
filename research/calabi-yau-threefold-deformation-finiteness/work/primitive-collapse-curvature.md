# Diameter escape requires curvature blowup

Date: 2026-10-14. Status: a uniform exclusion of bounded-sectional-curvature collapse, derived from Fang–Rong; a conditional local fundamental-group consequence; a compact product-tube obstruction; and an exact integral-cohomology calculation. These results do not bound the diameter or degree in the remaining unbounded-curvature regime.

## Setup

Retain the primitive Calabi–Yau threefold setting of [the diameter-escape theorem](primitive-diameter-escape.md):

\[
K_X\cong\mathcal O_X,\quad h^1(\mathcal O_X)=h^2(\mathcal O_X)=0,
\quad \operatorname{Pic}(X)/\operatorname{tors}=\mathbf Z[H],
\quad H\text{ ample},\quad c_2(X)H=12.
\]

Write \(d=H^3\), and let \(g\) be Ricci-flat Kähler with \([\omega]=H/d^{1/3}\). Thus \(\int_X\omega^3=1\), \(\operatorname{Vol}_gX=1/6\), and \(b_2(X)=1\). For a degree-divergent sequence, the preceding theorem gives

\[
d_i\to\infty,\qquad D_i:=\operatorname{diam}(X_i,g_i)\to\infty.
\]

Diameter normalization is

\[
\widehat g_i=D_i^{-2}g_i,\qquad
\operatorname{diam}(X_i,\widehat g_i)=1,\qquad
\operatorname{Vol}_{\widehat g_i}X_i=\frac1{6D_i^6}\to0.
\tag{1}
\]

## The fundamental group is finite

The [Beauville decomposition theorem](https://math.univ-cotedazur.fr/~beauvill/pubs/jdg.pdf), *J. Differential Geometry* **18** (1983), 755–782, gives a finite étale cover splitting into a complex torus and simply connected Ricci-flat factors. In complex dimension three, infinite fundamental group leaves only two possibilities:

* A complex three-torus cover. Then \(c_2(X)=0\) in real cohomology, contradicting \(c_2(X)H>0\).
* A cover \(E\times S\), with \(E\) elliptic and \(S\) a K3 surface. On the universal cover, the flat and nonflat de Rham factors are intrinsic and are preserved by the deck group. The two factor Kähler forms therefore descend to independent parallel real two-forms on \(X\). They are harmonic and linearly independent in cohomology, so \(b_2(X)\ge2\), a contradiction.

Consequently

\[
|\pi_1(X)|<\infty.
\tag{2}
\]

No uniform bound on its order is asserted or needed. The argument uses \(c_2H>0\), rather than the particular value 12.

## Uniform volume obstruction

[Fang–Rong, *Fixed point free circle actions and finiteness theorems*](https://doi.org/10.1142/S0219199700000062), *Communications in Contemporary Mathematics* **2** (2000), 75–86, **Theorem 1.3**, proves the following: for a compact symplectic real \(n\)-manifold with finite fundamental group, bounds

\[
\lambda\le\sec_g\le\Lambda,\qquad \operatorname{diam}(M,g)\le A
\]

imply \(\operatorname{Vol}_gM\ge v(n,\lambda,\Lambda,A)>0\). The constant does not depend on the order of the fundamental group. [The original page 76](https://citeseerx.ist.psu.edu/document?doi=10e18520ad07b349ce2d9e649ce43442ecbdd0b3&repid=rep1&type=pdf) contains the theorem; [Rong's author survey, Theorem 3.8](https://arxiv.org/pdf/math/0304267#page=9), states the corresponding exclusion of bounded-curvature, bounded-diameter collapse.

**Corollary.** In the sequence above,

\[
\boxed{\sup_{X_i}|\operatorname{Rm}_{\widehat g_i}|
=D_i^2\sup_{X_i}|\operatorname{Rm}_{g_i}|
\longrightarrow\infty.}
\tag{3}
\]

Indeed, a subsequence with bounded left side would have a uniform two-sided sectional-curvature bound. Equations (1), (2), and the Kähler symplectic structure would then contradict Fang–Rong's volume bound. Norms of the curvature tensor and sectional curvature are equivalent up to dimension-dependent constants.

This conclusion holds for any diameter-divergent, fixed-volume sequence of compact Ricci-flat Kähler threefolds with \(b_2=1\) and \(c_2H>0\); degree divergence is one sufficient source of diameter divergence here.

## The characteristic number detects the fixed Chern pairing

Theorem 1.1 of the same Fang–Rong paper has an exact topological hypothesis: a compact real \(2n\)-manifold with finite fundamental group admits a **fixed-point-free smooth circle action**. It then forces

\[
\big\langle c^{\,n-2m}L_m(TM),[M]\big\rangle=0
\quad\text{for every }c\in H^2(M),\quad 0\le m\le\lfloor n/2\rfloor.
\tag{4}
\]

The action need not preserve a symplectic form. The theorem is about a global action, not merely local approximate Killing fields or local torus fibrations.

For our real six-manifold, take \(n=3\) and \(c=c_1(H)\). Since \(c_1(TX)=0\),

\[
L_1(TX)=\frac13p_1(TX)
=\frac13(c_1(TX)^2-2c_2(TX))=-\frac23c_2(TX).
\]

Therefore the two relevant numbers are

\[
\langle H^3,[X]\rangle=d>0,\qquad
\boxed{\langle H L_1(TX),[X]\rangle=-8.}
\tag{5}
\]

Either obstructs the action in (4). The second records the integral content of \(c_2H=12\) directly. We use Fang–Rong's Theorem 1.3 for the passage from bounded-curvature collapse to a volume obstruction; (4) alone is not applied to an unspecified local collapse structure.

## Why total curvature does not close the remaining regime

With the fixed Chern–Weil normalization constant \(a_{\rm CW}>0\), rescaling in real dimension six gives

\[
\int_{X_i}|\operatorname{Rm}_{\widehat g_i}|^2\,dV_{\widehat g_i}
=D_i^{-2}\int_{X_i}|\operatorname{Rm}_{g_i}|^2\,dV_{g_i}
=\frac{12a_{\rm CW}}{D_i^2d_i^{1/3}}\longrightarrow0.
\tag{6}
\]

Thus (3) coexists with vanishing total \(L^2\) curvature. The volume-normalized average is instead

\[
\frac{\int|\operatorname{Rm}_{\widehat g_i}|^2}{\operatorname{Vol}_{\widehat g_i}X_i}
=72a_{\rm CW}\frac{D_i^4}{d_i^{1/3}},
\tag{7}
\]

whose behavior is not determined by the present hypotheses. In particular, (6) is not a pointwise curvature estimate on a collapsing six-manifold.

## A local rank obstruction over a smooth limit

[Naber–Zhang, *Topology and epsilon-regularity theorems on collapsed manifolds with Ricci curvature bounds*](https://arxiv.org/pdf/1412.1326#page=4), *Geometry & Topology* **20** (2016), 2575–2664, **Theorem 1.1**, supplies a precise conditional regularity statement. Its Euclidean case is enough here: for an Einstein real \(n\)-manifold, a ball sufficiently Gromov–Hausdorff close to a \(k\)-dimensional Euclidean ball has uniformly bounded curvature on its inner ball if the almost-nilpotent group

\[
\Gamma_{\delta,r}(x)
=\operatorname{Image}\!\left[
\pi_1(B(x,\delta r))\longrightarrow\pi_1(B(x,2r))
\right]
\tag{8}
\]

has maximal nilpotency rank \(n-k\). Here \(\delta>0\) is the theorem's dimensional constant, the metric is rescaled by \(r^{-2}\), and the resulting estimate is \(\sup_{B(x,r)}|\operatorname{Rm}|\le C(n)r^{-2}\). Local completeness is automatic for our closed manifolds. This is the \(\ell=0\) case of the theorem, so no issue concerning a higher-dimensional singular factor is hidden in the application.

Suppose a subsequence of \((X_i,\widehat g_i)\) converges to a compact smooth Riemannian \(k\)-manifold without boundary. Choose a fixed sufficiently small \(r>0\) so that all limit \(2r\)-balls are uniformly close, after rescaling, to Euclidean balls. If (8) had rank \(6-k\) at every point of \(X_i\) for all large \(i\), the theorem would give a global curvature bound \(C(6)r^{-2}\), contradicting (3). Consequently, for all sufficiently large \(i\), some point has

\[
\operatorname{rank}\Gamma_{\delta,r}(x_i)<6-k.
\tag{9}
\]

This is conditional on the stated smooth limit and fixed-scale rank comparison. Global finiteness of \(\pi_1(X_i)\), or \(b_1(X_i)=0\), does not control (8): a loop may survive inside \(B(x,2r)\) while contracting elsewhere in \(X_i\).

## A compact product tube is impossible

There is a separate obstruction to an actual product tube over a closed curve, including tubes whose transverse two-cycle is Lagrangian.

**Lemma.** Let \(X\) be an oriented compact six-manifold with \(H^2(X,\mathbf R)=\mathbf R H\) and \(\int_XH^3>0\). Let \(U\) be an oriented smooth four-manifold containing a closed oriented embedded surface \(S\) with negative self-intersection \(S\cdot_U S=q<0\). Let \(C\) be a closed connected oriented surface. There is no orientation-preserving embedding of a neighborhood of \(S\times C\) in \(U\times C\) into \(X\) for which

\[
\int_{\{s\}\times C}H>0.
\tag{10}
\]

**Proof.** The embedded closed four-manifold \(D=S\times C\) has oriented normal bundle pulled back from \(N_{S/U}\). Write \(\alpha=\operatorname{PD}_X[D]\). The self-intersection formula gives

\[
\int_X\alpha^2H
=\int_D e(N_{D/X})\,H|_D
=q\int_{\{s\}\times C}H<0.
\tag{11}
\]

The last equality follows by integration over \(S\); the restrictions to the homologous slices \(\{s\}\times C\) have the same period. But \(\alpha=aH\) for some real \(a\), so the left side of (11) is \(a^2\int_XH^3\ge0\), a contradiction. \(\square\)

For application, an ALE four-manifold containing a negative compact two-sphere cannot occur in such an unwrapped product tube over a closed \(H\)-positive curve. Nonflat hyperkähler ALE four-manifolds supply such spheres: their underlying resolutions have the negative ADE intersection form, as recalled in [Wright, §2](https://arxiv.org/pdf/1102.2442#page=3) from [Kronheimer's classification](https://doi.org/10.4310/jdg/1214443067). The lemma itself only needs the displayed negative self-intersection. It does not require \(S\) to be holomorphic: it therefore also applies when that sphere is a Lagrangian vanishing cycle. Positivity in (10) holds, for example, if the slice \(C\) is a positively oriented holomorphic curve, or if an actual product tube converges smoothly as a Kähler tube with positive area on that slice.

The embedding and global product cycle are essential hypotheses. An open base patch does not give a closed \(D\). Nontrivial monodromy on the ALE two-cycle lattice can destroy the class \(S\times C\); passing to a finite cover does not automatically produce a nonzero descended class, because the orbit sum can vanish. Thus this lemma excludes a specific compact unwrapped transverse-bubble model, not all collapsed codimension-four phenomena.

## A short integral class

The integral pairing gives another exact escape certificate, independent of a geometric representative. Let \(\eta\) generate \(H^4(X,\mathbf Z)/\operatorname{tors}\), chosen so that \(\int_XH\eta=1\). Poincaré duality and primitivity give

\[
H^2=d\eta,\qquad \eta=d^{-1/3}[\omega^2],\qquad c_2(X)=12\eta
\quad\text{modulo torsion}.
\]

The parallel forms \(\omega\) and \(\omega^2\) are harmonic. The Kähler identities \(*\omega=\omega^2/2\), \(*\omega^2=2\omega\), together with \(\int\omega^3=1\), imply

\[
\boxed{\|\eta\|_{L^2(g)}^2=2d^{-2/3},\qquad
\|H\|_{L^2(g)}^2=\frac12d^{2/3}.}
\tag{12}
\]

Here the norms mean norms of harmonic representatives. Thus the primitive integral degree-four lattice develops a short vector as \(d\to\infty\). A uniform lower bound for that vector's norm would itself be a degree bound; it is not supplied by control of the degree-three period lattice alone. No compactness statement for a moduli space is inferred from (12).

The established new restriction is therefore curvature blowup during diameter-normalized collapse, with the additional local rank defect in the smooth-limit case. Eliminating unbounded-curvature collapse remains necessary for an unconditional degree bound.

## A finite monodromy model

Finite monodromy can genuinely remove the transverse class used in the product-tube lemma. Consider the affine quadric

\[
Y=\{z_1^2+z_2^2+z_3^2=1\}\subset\mathbf C^3
\]

with its Stenzel, or rotated Eguchi–Hanson, metric. It has a global radial Kähler potential, so its Kähler form \(\omega_Y\) is exact. The metric and holomorphic two-form on this quadric are described in [Yang Li, Example 2.1](https://doi.org/10.1007/s00222-019-00861-w). The involution \(\sigma(z)=-z\) is free, preserves the radial metric, and sends the residue two-form \(\Omega_Y\) to \(-\Omega_Y\). Its action on \(H^2(Y,\mathbf R)\simeq\mathbf R\) is multiplication by \(-1\): the quadric retracts equivariantly onto its real vanishing sphere, where \(\sigma\) is antipodal.

Let \(E\) be an elliptic curve, with inversion \(\iota(e)=-e\). The diagonal quotient

\[
U=(Y\times E)/\langle(\sigma,\iota)\rangle
\tag{13}
\]

is smooth because \(\sigma\) is free. The product Kähler form descends, and \(\Omega_Y\wedge\Omega_E\) is invariant, giving a nowhere-zero holomorphic three-form on \(U\). Finite-cover transfer and Künneth give

\[
H^2(Y,\mathbf R)^{\langle\sigma\rangle}=0,
\qquad
H^2(U,\mathbf R)
\simeq
\bigl(H^2(Y,\mathbf R)\oplus H^2(E,\mathbf R)\bigr)^{\langle(\sigma,\iota)\rangle}
\simeq\mathbf R.
\tag{14}
\]

Thus the negative transverse lattice has no nonzero invariant class. The natural linearization of \(\mathcal O_E(0)\) under inversion descends its pullback to an integral line bundle on \(U\). Normalize the flat form on \(E\) to represent \(c_1(\mathcal O_E(0))\); then the descended product Kähler form represents the descended integral class, since \([\omega_Y]=0\). Exactness here concerns the transverse factor \(Y\). The full Kähler form on \(U\) is not exact: the embedded elliptic slice, obtained from \(\{y\}\times E\), has positive area.

This is an explicit noncompact model explaining why the product-tube class need not descend. It supplies neither a compact projective Calabi–Yau threefold nor an embedding into one, and it gives no counterexample to the degree problem. No numerical curvature cost is used.

## A conditional HYM incidence bound

There is a concrete, but still conditional, way to obtain the moving curve required by [the Seshadri formulation](primitive-seshadri-mobility.md). Fix one polarized threefold \((X,H)\) in the target branch and the tangent bundle's topological data. In the compactification of its Hermitian–Yang–Mills moduli problem, an actual ideal limit consists of a polystable reflexive sheaf \(\mathcal F\) and an effective integral curve cycle \(Z\), with

\[
c_2(T_X)=c_2(\mathcal F)+[Z].
\tag{15}
\]

This is the defect-cycle construction in [Greb–Sibley–Toma–Wentworth, Definition 3.15, equation (3.8), and Theorem 3.17](https://arxiv.org/pdf/1810.00025#page=38). Since \(c_1(\mathcal F)=0\), Bogomolov–Gieseker gives

\[
0\le HZ\le c_2(T_X)H=12.
\tag{16}
\]

If the supports of actual defect cycles in this compactification pass through a very general point \(x\in X\), an irreducible component \(C\) through \(x\) has \(HC\le12\). Consequently

\[
\varepsilon(H;x)\le\frac{HC}{\operatorname{mult}_x C}\le12,
\qquad k_0\le13,
\tag{17}
\]

where \(k_0\) is the first generic defective jet order. The last implication uses the already established \(k_0-1\le\varepsilon(H;x)\).

The compactification theorem does not force a nonempty boundary, a nonzero defect cycle, or this incidence condition. In particular, the zero expected deformation index does not force any of them. This construction keeps the complex manifold and its polarization fixed; it does not directly compactify the degree-growing sequence of varying polarized threefolds considered above.

## Choice of a representative

For the primitive very ample branch with \(c_2H=12\), the existence of a universal constant \(D_*\) such that every polarized deformation class has some representative with normalized Ricci-flat diameter at most \(D_*\) is equivalent to boundedness of the primitive degree. One implication is precisely [the diameter theorem](primitive-diameter-escape.md), since the degree is constant in a polarized deformation family. Conversely, bounded degree leaves finitely many Hilbert polynomials

\[
\chi(X,\mathcal O_X(mH))=\frac d6m^3+m.
\]

Very ampleness then places the polarized varieties in finitely many Hilbert schemes of finite type. Their smooth loci have finitely many connected components, so there are finitely many polarized deformation classes. Choosing one representative from each class gives a finite maximum of their normalized diameters.

Thus a uniform representative-selection theorem would be a substantive boundedness theorem, not a normalization available for free. The period results inspected do not supply it: [Bakker–Klingler–Tsimerman](https://arxiv.org/pdf/1810.04801) establish definability using Siegel sets, which still contain cusp directions; [Bakker–Filipazzi–Mauri–Tsimerman, §7.3](https://arxiv.org/html/2508.19215v2#S7.SS3) work with finite-type moduli in the relevant compactification discussion. No uniform period-to-diameter estimate across the unbounded-degree branch was obtained. Rigid components with \(h^{2,1}=0\) also remain in scope and offer no varying complex-structure representative. Requiring thickness of the full integral cohomology lattice would already impose the degree bound by (12).

## Critical-cycle quantization

Under the compactification hypotheses of [Gross, Theorem 2.17](https://arxiv.org/pdf/math/9909015), the critical cycle of the torus fibration represents the Poincaré dual of \(c_2\). If its closed integral surface components have positive \(H\)-periods, the equality \(c_2H=12\) bounds their number, counted with positive integral multiplicity, by twelve. This is a conditional statement about closed components. A critical cylinder over an open discriminant edge is not a closed integral cycle, and its symplectic area need not be an integer. The identity therefore supplies neither an integral charge per edge nor a bound for affine edge length, cell volume, or \(H^3\).

## Twenty-sixth continuation

The [closed ALE quotient theorem](primitive-closed-ale-quotient.md) classifies a specified closed diagonal product model, removes its transverse translation action and quantizes its elliptic Chern cost. Budget 12 bounds the fiber degree by 16; a degree bound additionally requires actual holomorphic realization of a covering fiber family. Arbitrary collapse is not shown to produce that model.
