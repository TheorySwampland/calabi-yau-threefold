# Affine bubble cohomology and square integrable forms

Date: 2026-11-01. Status: a topological strengthening and a conditional analytic consequence, awaiting independent review. No uniform estimate on the original compact threefolds follows here.

## Result

The semismall affine contraction in [metric-bubble-algebraization.md](metric-bubble-algebraization.md) forces the entire ordinary rational cohomology of a smooth shrinking bubble to vanish above degree three:

\[
H^k(B,\mathbf Q)=0\quad(k>3),
\qquad H_c^k(B,\mathbf Q)=0\quad(k<3).
\tag{1}
\]

In particular, \(H^4(B,\mathbf R)=H_4(B,\mathbf R)=H_c^2(B,\mathbf R)=0\). This is stronger than the previously obtained vanishing of the particular classes \([\Omega^2]\) and \(c_2(B)\). It does not say that \(H^2(B)\) vanishes or that the Kähler form is exact.

If the actual bubble has a smooth conical end, in the metric-comparison sense specified below, its square-integrable harmonic forms vanish in every degree other than three. The end hypothesis is additional; a Gromov–Hausdorff asymptotic cone with a possibly singular link is not sufficient for the analytic theorem used here.

## Topological vanishing

**Proposition 1.** Let \(B\) be a smooth complex algebraic threefold and let

\[
\pi:B\longrightarrow A
\]

be a proper birational algebraic morphism to a normal affine threefold. Suppose every fiber has complex dimension at most one. Then (1) holds. The bubble algebraization theorem supplies precisely this algebraic setting.

**Proof.** A proper birational morphism to a normal variety has connected fibers, so

\[
R^0\pi_*\mathbf Q_B=\mathbf Q_A.
\]

The locus \(E\subset A\) of positive-dimensional fibers is closed and has dimension at most one. Indeed, a proper birational morphism to a normal target is an isomorphism over the generic point of every prime divisor. Proper base change and the fiber-dimension assumption imply

\[
R^q\pi_*\mathbf Q_B=0\quad(q>2),
\qquad
\operatorname{Supp}R^q\pi_*\mathbf Q_B\subset E\quad(q=1,2).
\tag{2}
\]

These are constructible sheaves. Artin's affine vanishing theorem gives \(H^p(A,\mathcal F)=0\) for \(p>\dim\operatorname{Supp}\mathcal F\) for such a sheaf: apply the theorem on its closed affine support. Thus the Leray spectral sequence

\[
E_2^{p,q}=H^p(A,R^q\pi_*\mathbf Q_B)
\Longrightarrow H^{p+q}(B,\mathbf Q)
\tag{3}
\]

has no nonzero term with \(p+q>3\). For \(q=0\), one has \(p\le3\); for \(q=1,2\), one has \(p\le1\). This proves the ordinary-cohomology assertion without assuming degeneration of (3).

Alternatively, the fiber bounds say exactly that \(\pi\) is semismall. Then \(R\pi_*\mathbf Q_B[3]\) is perverse, and affine perverse vanishing yields the same assertion with its degree shift. The semismall criterion is [de Cataldo–Migliorini, Proposition 4.2.1](https://arxiv.org/pdf/0712.0349#page=49); the original affine vanishing input is [Beilinson–Bernstein–Deligne, *Faisceaux pervers*, §4.1, especially Theorem 4.1.1](https://publications.ias.edu/sites/default/files/Faisceaux%20pervers.pdf).

The compact-support statement now follows from Poincaré duality on the oriented real six-manifold \(B\), together with the universal coefficient theorem over \(\mathbf Q\):

\[
H_c^k(B,\mathbf Q)\simeq H_{6-k}(B,\mathbf Q)=0
\qquad(k<3).
\tag{4}
\]

Equivalently, properness identifies compactly supported cohomology upstairs with that of the perverse direct image downstairs, and affine perverse vanishing is in negative perverse degrees for compact supports. This is the opposite degree direction from ordinary cohomology. ∎

No decomposition into simple perverse sheaves, integral intersection form, or identification of a fiber with a resolution of a cone is required. The proposition is stated over a field; it makes no assertion that possible integral torsion vanishes.

**Corollary 2.** Every smooth complete noncompact shrinking bubble in the setting of [metric-bubble-algebraization.md](metric-bubble-algebraization.md#setting) satisfies (1).

The proof of the preceding note first obtains the proper crepant morphism from Sun–Zhang and excludes two-dimensional compact fibers using the rank-one four-period lattice. Proposition 1 then applies. This corollary does not add an assumption that the primitive degrees diverge.

## Actual conical end

For the analytic conclusion, assume there are a compact set \(K\subset B\), a closed smooth five-manifold \(L\) with metric \(h\), and a diffeomorphism

\[
B\setminus K\simeq(R,\infty)\times L
\]

such that, under this diffeomorphism,

\[
C^{-1}(dr^2+r^2h)\le g_B\le C(dr^2+r^2h)
\tag{5}
\]

for one finite \(C\). A smooth asymptotically conical metric satisfies (5). The condition only asks for uniform comparison on an actual end; no uniform constant over a collection of different bubbles is assumed.

Choose a smooth complete metric equal to \(dr^2+r^2h\) outside a compact set. Under \(x=1/r\), this is an exact scattering metric on the interior of a compact manifold with boundary. Condition (5), and compactness of the remaining region, make the original and scattering metrics uniformly comparable. The corresponding \(L^2\) de Rham complexes have equivalent norms and the same reduced cohomology. Completeness identifies reduced \(L^2\) cohomology with square-integrable harmonic forms.

The needed formula is [Hausel–Hunsicker–Mazzeo, *Hodge cohomology of gravitational instantons*, arXiv:math/0207169v2, Theorem 1A and §2.1](https://arxiv.org/pdf/math/0207169v2#page=4). For a real \(n\)-dimensional scattering manifold it gives

\[
\mathcal H^k_{(2)}(B)\simeq
\begin{cases}
H_c^k(B,\mathbf R),&k<n/2,\\
\operatorname{im}\bigl(H_c^k(B,\mathbf R)\to H^k(B,\mathbf R)\bigr),&k=n/2,\\
H^k(B,\mathbf R),&k>n/2.
\end{cases}
\tag{6}
\]

In particular, below the middle dimension the answer is compactly supported cohomology itself, not merely its image in ordinary cohomology.

**Corollary 3.** A bubble satisfying Corollary 2 and the actual-end condition (5) has

\[
\mathcal H^k_{(2)}(B)=0\quad(k\ne3),
\qquad
\mathcal H^3_{(2)}(B)\simeq
\operatorname{im}\bigl(H_c^3(B)\to H^3(B)\bigr).
\tag{7}
\]

This follows directly by substituting (1) into (6). In particular there is no nonzero square-integrable harmonic two-form on such a bubble, even though ordinary \(H^2(B)\) may be nonzero.

## Boundary of the conclusion

Sun–Zhang's [Theorem 1.2](https://arxiv.org/html/2610.29891v1#S1.SS2) states a polynomial Gromov–Hausdorff rate to the asymptotic cone. It is not itself the end diffeomorphism and uniform comparison in (5). A smooth-link upgrade through annular Einstein regularity and compatible end gauges would be an additional argument; none is substituted here. In particular, the cone of an Eguchi–Hanson product with \(\mathbf C\) has singular directions, so that example is not automatically in the scattering sector of (6).

The topological proposition applies to any supplied semismall affine contraction. Its production from period quantization in this project is currently specific to rank-one compact sources. Arbitrary-rank bubbles can contain compact exceptional divisors; the present deduction does not exclude them.

Finally, absence of an \(L^2\) harmonic two-form on each qualifying bubble is not a uniform estimate for the compact curvature correction in [metric-integral-nef-obstruction.md](metric-integral-nef-obstruction.md). Such an application would still need a concentration argument showing that failure of the desired estimate produces a nonzero square-integrable harmonic two-form on an actual qualifying smooth bubble, with control of neck loss and of the equation under rescaling. The current correction is not itself asserted to be harmonic, and mass could otherwise escape through the end or a singular limiting region.

Thus (1) strengthens the topology of all currently covered bubbles, while (7) isolates one analytic concentration mode in a further actual-end sector. Neither result supplies a finite bubble tree, general actual-neighborhood algebraization, a compact uniform \(L^3\) estimate, or the unrestricted finiteness assertion.
