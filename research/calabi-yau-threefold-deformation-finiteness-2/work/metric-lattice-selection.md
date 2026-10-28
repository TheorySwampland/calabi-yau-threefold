# A controlled fourth-homology carrier bounds primitive degree

Date: 2026-10-28. Status: new conditional metric and topological deductions, awaiting independent review. These statements do not establish unrestricted deformation finiteness.

## Result

For a Picard-number-one member of the problem's class, a uniformly bounded-mass integral four-cycle with nonzero real homology class already bounds the primitive ample cube. Such a cycle can be obtained from a compact metric core if the complementary fillings have vanishing second cohomology. Consequently, a degree-divergent sequence cannot have both a uniformly controlled core and only complete-intersection Milnor fillings.

The point is a homology-carrier condition, not a pointwise curvature estimate or a bound for all diffeomorphism types. It permits uncontrolled third homology inside the fillings. A concrete canonical cone smoothing below has nonzero second cohomology in its Milnor fiber, showing why this hypothesis cannot be omitted.

No supplied abundance or minimal-model theorem is needed for the arguments of this note.

## Integral mass gap

Let \(X\) be a smooth strict projective Calabi–Yau threefold of Picard number one. Let \(H\) be a positive primitive generator of \(\operatorname{Pic}(X)/\operatorname{torsion}\), and put

\[
d=H^3,\qquad [\omega]=d^{-1/3}H,\qquad
\int_X\omega^3=1.
\tag{1}
\]

The metric need only be Kähler in this class for the argument below; it may in particular be the Ricci-flat metric. Its Riemannian volume is \(1/6\).

Strictness gives \(b_2(X)=1\). Integral Poincaré duality identifies the free part of \(H_4(X,\mathbf Z)\) with \(\mathbf Z\operatorname{PD}(H)\). For every integral Lipschitz four-cycle \(Z\) with nonzero real homology class, write

\[
[Z]=a\operatorname{PD}(H)\quad\text{modulo torsion},
\qquad a\in\mathbf Z\setminus\{0\}.
\]

The Kähler calibration \(\omega^2/2\) yields

\[
\operatorname{Mass}_{g}(Z)
\ge\left|\int_Z\frac{\omega^2}{2}\right|
=\frac{|a|}{2}d^{1/3}
\ge\frac12d^{1/3}.
\tag{2}
\]

Thus a mass bound \(\operatorname{Mass}(Z)\le C\) implies

\[
\boxed{d\le(2C)^3.}
\tag{3}
\]

The [earlier integral-scale note](../../calabi-yau-threefold-deformation-finiteness/work/primitive-integral-scale-collapse.md) already computes the exact stable systoles. In the normalization (1), they are

\[
\operatorname{stsys}_2=d^{-1/3},\qquad
\operatorname{stsys}_4=\frac12d^{1/3},\qquad
\operatorname{stsys}_2\operatorname{stsys}_4=3\operatorname{Vol}_g(X)=\frac12.
\tag{4}
\]

This exact computation is retained rather than counted as a new result. The new step is to provide explicit geometric conditions producing the four-cycle required in (2). Usual stable cup-product inequalities do not provide such a cycle: their product is already fixed in (4). A small stable two-cycle also need not have an integral effective representative of comparable mass.

## A finite simplicial carrier

**Proposition 1.** Suppose a finite simplicial complex \(K\) has at most \(N\) four-simplices, and a continuous map \(f:|K|\to X\) has nonzero image on \(H_4(-,\mathbf R)\). Suppose each restriction of \(f\) to a four-simplex is \(L\)-Lipschitz when that simplex is equipped with a fixed standard Euclidean metric of four-volume at most one. Then

\[
\boxed{
d\le\left[2(N+1)5^{N/2}L^4\right]^3.
}
\tag{5}
\]

No homotopy equivalence between \(K\) and \(X\) is assumed.

**Proof.** Orient the simplices and write \(A\) for the integer matrix of \(\partial_4:C_4(K,\mathbf Z)\to C_3(K,\mathbf Z)\). Each column has at most five entries, all in \(\{0,1,-1\}\), so its Euclidean norm is at most \(\sqrt5\). Let \(r\le N\) be the rank. Choose \(r\) independent columns and \(r\) rows giving an invertible square submatrix \(B\).

For each remaining column, Cramer's rule produces an integral cycle \(z_j\): the coefficient of that column is \(\det B\), and the coefficients on the selected columns are the corresponding signed determinants with one column replaced. These cycles span \(\ker A\) over \(\mathbf Q\). Hadamard's inequality bounds every displayed determinant by \(5^{r/2}\). Hence

\[
\|z_j\|_{\ell^1}\le(r+1)5^{r/2}
\le(N+1)5^{N/2}.
\tag{6}
\]

If \(r=0\), use the individual four-simplices; the same bound holds. Since the \(z_j\) span all rational four-cycles and the induced map on real fourth homology is nonzero, some \(f_*z_j\) has nonzero real homology class. Its mass is at most \(L^4\|z_j\|_{\ell^1}\). Apply (3). ∎

The hypothesis can arise from a quantitative good-cover construction, but merely bounding the number of metric balls does not produce it. One also needs a carrier map with controlled Lipschitz constants and a verified nonzero image in fourth homology. Gromov–Hausdorff precompactness alone supplies neither condition near a singular limit.

## A compact metric core

**Proposition 2.** Let \((X_i,g_i,\omega_i,H_i)\) satisfy (1), with \(d_i=H_i^3\). Suppose a fixed compact smooth six-manifold \(K\) with boundary, a fixed metric \(h\) on \(K\), and smooth embeddings

\[
f_i:K\hookrightarrow X_i
\]

satisfy

\[
f_i^*g_i\le L^2h
\tag{7}
\]

for one finite \(L\). If \((f_i)_*:H_4(K,\mathbf R)\to H_4(X_i,\mathbf R)\) is nonzero for every \(i\), then \(d_i\) is bounded.

**Proof.** Choose finitely many integral Lipschitz cycles \(Z_1,\ldots,Z_s\) representing a basis of the free part of \(H_4(K,\mathbf Z)\). Their \(h\)-masses have a finite maximum \(M_K\). For each \(i\), some image \(f_i(Z_j)\) is nonzero in real homology. Equation (7) gives mass at most \(L^4M_K\), so

\[
d_i\le(2L^4M_K)^3.
\tag{8}
\]

The argument also follows from Proposition 1 after choosing a smooth finite triangulation of \(K\). ∎

Only an upper metric bound is required to control these masses. Smooth convergence of the metrics on a fixed compact regular core supplies (7). The embeddings need not be holomorphic.

There is a useful contrapositive. If \(d_i\to\infty\), then for every fixed core satisfying (7),

\[
(f_i)_*:H_4(K,\mathbf R)\longrightarrow H_4(X_i,\mathbf R)
\quad\text{is zero for all sufficiently large }i.
\tag{9}
\]

This follows by applying (2) to the same finite basis. It is stronger than failure to identify a primitive generator: no nonzero real fourth-homology class can survive through that controlled core.

## The topology of the complement

Assume \(K_i=f_i(K)\) is a codimension-zero submanifold and let

\[
W_i=\overline{X_i\setminus\operatorname{int}(K_i)}.
\]

Suppose the common boundary is smooth and collared, so that \(W_i\) is a compact oriented six-manifold with boundary. It may be disconnected.

**Theorem 3.** If

\[
H^2(W_i,\mathbf R)=0
\qquad\text{for every }i,
\tag{10}
\]

then the primitive degrees \(d_i\) are bounded under the metric-core hypothesis (7).

**Proof.** Excision and Poincaré–Lefschetz duality give

\[
H_4(X_i,K_i;\mathbf R)
\simeq H_4(W_i,\partial W_i;\mathbf R)
\simeq H^2(W_i,\mathbf R)=0.
\tag{11}
\]

The exact sequence of the pair therefore makes

\[
H_4(K_i,\mathbf R)\longrightarrow H_4(X_i,\mathbf R)
\]

surjective. Its target is one-dimensional and nonzero. Proposition 2 applies. ∎

More generally, if \(d_i\to\infty\), equations (9) and the pair sequence inject

\[
\mathbf R\simeq H_4(X_i,\mathbf R)
\hookrightarrow H_4(X_i,K_i;\mathbf R)
\simeq H^2(W_i,\mathbf R)
\tag{12}
\]

for all sufficiently large \(i\). Hence some complementary component must have nonzero second cohomology. The theorem places no bound on \(H^3(W_i)\), the number of vanishing three-spheres, or the curvature inside \(W_i\).

## Consequence for Milnor filling

The compact Milnor fiber of a complex three-dimensional isolated complete-intersection singularity has the homotopy type of a bouquet of three-spheres. This is [Hamm, *Lokale topologische Eigenschaften komplexer Räume*, Satz 1.7](https://doi.org/10.1007/BF01578709); the precise ICIS statement is also recalled in the introduction of the primary research article [*Kato–Matsumoto-type results for disentanglements*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/DEDD0EBBFA71F6D5AD54302C9EED4D53/S0308210519000763a.pdf/katomatsumototype_results_for_disentanglements.pdf). In particular, its second real cohomology vanishes.

Consequently, Theorem 3 applies if all components of \(W_i\) have the topology of such Milnor fibers. Their Milnor numbers may vary and need not be bounded for the argument.

For example, suppose a noncollapsed Ricci-flat sequence has a compact limit with finitely many singular points, the complements of fixed neighborhoods of those points embed into \(X_i\) with smooth metric convergence, and the resulting complementary domains are actual ICIS Milnor fibers. Then its primitive degree cannot diverge. Nonflat ordinary-double-point cones are included by this conditional statement; no critical \(L^3\) curvature bound is used.

The local topology is a separate hypothesis. A tangent cone, the word “canonical,” or Gromov–Hausdorff closeness to a singular cone does not identify the nearby filling with its Milnor fiber. Nor is a common algebraic smoothing of all \(X_i\) assumed: the argument only needs the displayed core embeddings and the actual topology of their complements.

## A canonical smoothing with nonzero local second cohomology

The vanishing in (10) is not automatic for an isolated canonical Gorenstein singularity. Here is a complete geometric construction.

Let

\[
V=(\mathbf P^1)^3,\qquad
A=\mathcal O_V(1,1,1),\qquad
S\in|A|\text{ smooth}.
\]

Since \(K_V=-2A\), adjunction gives \(-K_S=A|_S\) and \(K_S^2=A^3=6\). Thus \(S\) is an anticanonically embedded del Pezzo surface of degree six.

Let \(\ell\) be the linear function on the affine cone \(C(V,A)\) corresponding to the section defining \(S\). The morphism

\[
\ell:C(V,A)\longrightarrow\mathbf A^1
\tag{13}
\]

has central fiber \(C(S,-K_S)\). The section-ring identification follows from \(H^1(V,(m-1)A)=0\) for \(m\ge0\), by Künneth. The cone coordinate ring is a domain, hence torsion-free and flat over \(\mathbf C[\ell]\). Its nonzero fiber is

\[
\ell^{-1}(1)\simeq U:=V\setminus S.
\tag{14}
\]

Indeed, on each cone line over a point of \(V\setminus S\) there is a unique vector where \(\ell=1\). The fiber is smooth and affine. The section defining \(S\) trivializes \(A\) on \(U\), so \(K_U\simeq\mathcal O_U\).

The cone over \(S\) is an isolated Gorenstein canonical singularity. Its blowup at the vertex is \(\operatorname{Tot}(K_S)\), which is smooth with trivial canonical bundle and gives a crepant resolution. This is a classical degree-six cone smoothing, within the toric deformation framework of [Altmann, *The versal deformation of an isolated toric Gorenstein singularity*, the hexagon example](https://arxiv.org/pdf/alg-geom/9403004v2). The explicit family (13) is sufficient here; no classification of all its smoothing components is used.

The Gysin sequence for the smooth divisor \(S\subset V\) gives

\[
H^0(S,\mathbf R)\xrightarrow{\;1\mapsto[A]\;}
H^2(V,\mathbf R)\longrightarrow H^2(U,\mathbf R)
\longrightarrow H^1(S,\mathbf R)=0.
\]

Since \(H^2(V,\mathbf R)=\mathbf R^3\) and \([A]\ne0\),

\[
\boxed{b_2(U)=2.}
\tag{15}
\]

Positive scaling on the cone identifies the compact fiber \(\ell^{-1}(t)\cap\overline B_\epsilon\) with a large compact truncation of \(\ell^{-1}(1)\), for sufficiently small \(t\ne0\). The squared Euclidean norm on the smooth affine fiber is proper and semialgebraic; its critical-value set is finite by semialgebraicity and Sard's theorem. A sufficiently large truncation therefore has the homotopy type of \(U\). Thus (15) is also the second Betti number of the compact local Milnor fiber.

This example realizes the local cohomology allowed by (12). It is not a compact Picard-number-one Calabi–Yau threefold or an asserted metric bubble in one. It shows that replacing “ICIS Milnor filling” by “canonical Gorenstein smoothing” would discard a necessary hypothesis.

## Remaining metric input

The new criterion isolates two possible failures for a degree-divergent sequence:

* A regular region carrying nonzero fourth homology fails to remain uniformly controlled in the metric.
* Every controlled core loses that homology to complementary regions with nonzero second cohomology.

Bounding diameter and using a finite metric-ball cover do not by themselves exclude either possibility. A useful continuation is to obtain a controlled fourth-homology carrier from Ricci-flat geometry, or to restrict the topology and Kähler pairing of the local second-cohomology classes forced by (12). Neither conclusion has been established for arbitrary normalized rank-one CY3 metrics here.
