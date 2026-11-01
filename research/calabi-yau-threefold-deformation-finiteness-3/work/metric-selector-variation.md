# Spectral variation and the curvature cost of classwise collapse

Date: 2026-11-01. Status: a quantitative curvature restriction and a precise spectral stationarity condition; new deductions await independent review. No uniform diameter representative, curvature representative, or spectral maximizer is produced.

## Result

The classwise selector in [metric-class-collapse.md](metric-class-collapse.md) permits every complex structure and every volume-normalized Ricci-flat Kähler class in one exact deformation class. Two restrictions on possible approaches to this selector are available.

* If a closed real six-manifold has nonnegative Ricci curvature and nonzero Euler characteristic, then
  \[
  \operatorname{diam}_g M
  \le C_6\operatorname{Vol}_g(M)
  \bigl(\sup_M|\sec_g|\bigr)^{5/2}.
  \tag{1}
  \]
  Thus unavoidable large diameter in an entire fixed-volume deformation class forces large maximal sectional curvature for every representative in that class. The Euler-zero sector is outside this argument.
* A smooth interior maximum of the first scalar eigenvalue in Ricci-flat metric moduli satisfies a finite-dimensional projected stress balance. It does not supply the eigenmap identity available when one may vary all Riemannian metrics. In the rigid Picard-one case, the unit-volume Ricci-flat tangent space is zero, and this first-order condition is vacuous.

The first assertion strengthens, in its additional nonzero-Euler sector, the inherited diameter-normalized curvature escape. The second identifies the actual variational equation and its relative scale. Neither assertion establishes a universal lower bound for the best first eigenvalue available in each class.

## Attribution and inherited boundary

The [first-unit curvature-collapse note](../../calabi-yau-threefold-deformation-finiteness/work/primitive-collapse-curvature.md#uniform-volume-obstruction) already uses Fang–Rong to show that diameter-divergent, fixed-volume, finite-fundamental-group symplectic sequences satisfy

\[
D_i^2\sup|\operatorname{Rm}_{g_i}|\longrightarrow\infty.
\tag{2}
\]

That result is retained, not reproved here. The [compact Kähler symmetry note](../../calabi-yau-threefold-deformation-finiteness/work/primitive-compact-kahler-symmetry-gap.md#4-what-einstein-analyticity-does-and-does-not-extend) already proves that compact Ricci-flat manifolds with finite fundamental group have no nonzero exact local Killing fields, and distinguishes those fields from symmetries of a nearby invariant metric. The present note does not claim either observation as new.

The new curvature estimate (1) has a different scale: under the extra assumption \(\chi\ne0\), it forces \(\sup|\sec_g|\to\infty\) in the fixed-volume normalization itself. It uses no bound for the fundamental group and applies in arbitrary Picard rank. The old estimate (2) also covers Euler-zero cases under its stated hypotheses, so neither statement subsumes the other in all sectors.

## A thick point from nonzero Euler characteristic

**Proposition 1.** For every \(n\ge2\), there is \(C_n>0\) such that every closed connected Riemannian \(n\)-manifold with \(\operatorname{Ric}_g\ge0\) and \(\chi(M)\ne0\) satisfies

\[
D\le C_n V K^{(n-1)/2},
\qquad
D=\operatorname{diam}_g M,
\quad V=\operatorname{Vol}_g M,
\quad K=\sup_M|\sec_g|.
\tag{3}
\]

**Proof.** The case \(K=0\) is impossible, since a compact flat manifold has Euler characteristic zero. Set \(\widehat g=Kg\). Then

\[
|\sec_{\widehat g}|\le1,
\qquad \widehat D=\sqrt K D,
\qquad \widehat V=K^{n/2}V.
\tag{4}
\]

[Cheeger–Gromov, *Collapsing Riemannian manifolds while keeping their curvature bounded II*, Theorem 0.1, printed p. 269](https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/369.pdf#page=1), gives a dimensional \(\varepsilon_n>0\) such that a closed manifold with \(|\sec|\le1\) and injectivity radius smaller than \(\varepsilon_n\) everywhere carries a positive-rank \(F\)-structure. Equivalently, use the theorem's decomposition into the \(F\)-structure region and its complementary region: a point of the latter has a dimensional injectivity-radius lower bound under the global curvature bound. A closed manifold with a positive-rank \(F\)-structure has zero Euler characteristic; this consequence is explicitly recorded in [Part I, printed p. 310](https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/347.pdf#page=2).

Consequently some \(p\in M\) has \(\operatorname{inj}_{\widehat g}(p)\ge\varepsilon_n\). Put \(r_n=\min\{\varepsilon_n/2,1/2\}\). Rauch–Günther comparison on the embedded radius-\(r_n\) ball, using \(\sec_{\widehat g}\le1\), gives

\[
\operatorname{Vol}_{\widehat g}B(p,1)
\ge v_n:=|S^{n-1}|\int_0^{r_n}\sin^{n-1}s\,ds>0.
\tag{5}
\]

In particular \(\widehat V\ge v_n\). The annular Bishop–Gromov argument of [metric-class-collapse.md](metric-class-collapse.md#one-thick-ball-bounds-the-diameter), with dimension \(n\) in place of six, gives

\[
\widehat D
\le2+\frac4{(1+v_n/\widehat V)^{1/n}-1}.
\tag{6}
\]

The right side exceeds two, so this also covers \(\widehat D\le2\). For \(0<x\le1\),

\[
(1+x)^{1/n}-1\ge\frac{2^{1/n-1}}n x.
\]

Since \(v_n/\widehat V\le1\), (6) yields

\[
\widehat D
\le\frac{2+4n\,2^{1-1/n}}{v_n}\widehat V.
\tag{7}
\]

Rescaling by (4) proves (3). ∎

Let \(\mathcal G(\mathfrak c)\) denote all actual Ricci-flat Kähler metrics of fixed volume \(V\), allowing both complex and Kähler variation in one exact deformation class. Set

\[
\Delta(\mathfrak c)=\inf_{g\in\mathcal G(\mathfrak c)}D(g),
\qquad
\mathcal K(\mathfrak c)=\inf_{g\in\mathcal G(\mathfrak c)}\sup|\sec_g|.
\]

**Corollary 2.** If \(\chi(\mathfrak c)\ne0\), then

\[
\mathcal K(\mathfrak c)
\ge\left(\frac{\Delta(\mathfrak c)}{C_6V}\right)^{2/5}.
\tag{8}
\]

Indeed, every allowed \(g\) has \(D(g)\ge\Delta(\mathfrak c)\), and (3) applies separately to every such metric. This preserves the full-class quantifier; no infimum attainment is required.

For the normalization \(\int\omega^3=1\), take \(V=1/6\). The condition \(\chi\ne0\) is \(h^{1,1}\ne h^{2,1}\). In particular the hypothetical rigid Picard-one case has \(\chi=2\). Neither (8) nor the topological thick-point theorem supplies a uniformly bounded-curvature choice. It would be an additional global input. The converse implication from large best curvature to large best diameter is not asserted.

## First variation inside Ricci-flat moduli

Let \(g\) be a compact Ricci-flat metric, and let \(\mathcal T_g\) be the finite-dimensional tangent space of an actual smooth local family of fixed-volume Ricci-flat metrics, modulo diffeomorphisms. Use transverse-traceless representatives:

\[
\delta_g h=0,
\qquad \operatorname{tr}_g h=0.
\tag{9}
\]

In Ebin gauge, the linearized scalar-flat equation makes \(\operatorname{tr}h\) harmonic; fixed volume makes its constant value zero. The formulas below concern any actual smooth Ricci-flat family for which these tangent directions are realized.

For holonomy \(SU(3)\), the infinitesimal Ricci-flat deformations are integrable and have the usual splitting

\[
\mathcal T_g\simeq
\mathcal H^{1,1}_{\mathbf R,\mathrm{prim}}
\oplus H^{2,1}_{\mathbf R},
\qquad
\dim_{\mathbf R}\mathcal T_g
=h^{1,1}+2h^{2,1}-1.
\tag{10}
\]

The precise ordinary source is [Dai–Wang–Wei, *On the stability of Riemannian manifolds with parallel spinors*, §3, Lemma 3.2 and its proof, printed pp. 9–10](https://web.math.ucsb.edu/~wei/paper/dww.pdf#page=10). The full-kernel interpretation of (10) is used only in this \(SU(3)\) sector, not silently for every strict CY quotient.

Put \(\lambda=\lambda_1(g)>0\), and let \(E=\ker(\Delta_g-\lambda)\) be its real eigenspace for the nonnegative scalar Laplacian. For \(h\in\mathcal T_g\), define the symmetric form on \(E\)

\[
B_h(u,v)=-\int_M h(\nabla u,\nabla v)\,dV_g.
\tag{11}
\]

The general metric variation formula has additional terms involving \(\operatorname{tr}h\); (9) removes them. The analytic branch derivatives in this eigenvalue cluster are the eigenvalues of \(B_h\). Since \(\lambda_1\) is the first eigenvalue in its positive cluster,

\[
\left.\frac{d}{dt}\right|_{0+}\lambda_1(g_t)
=\min\operatorname{spec}B_h,
\qquad
\left.\frac{d}{dt}\right|_{0-}\lambda_1(g_t)
=\max\operatorname{spec}B_h.
\tag{12}
\]

See [El Soufi–Ilias, *Laplacian eigenvalue functionals and metric deformations on compact manifolds*, arXiv:math/0701777v1, Theorem 2.1(iii), printed p. 5, and Lemma 2.1, printed p. 7](https://arxiv.org/pdf/math/0701777v1#page=5). Analytic paths can be used in the local integrable moduli; the one-sided first-order formulas depend only on \(h\).

**Proposition 3.** Let \(P_{\mathcal T}\) be the \(L^2\)-orthogonal projection of symmetric two-tensors onto \(\mathcal T_g\). If \(g\) is a local maximum of \(\lambda_1\) in the stated fixed-volume Ricci-flat family, then

\[
0\in\operatorname{conv}
\left\{P_{\mathcal T}(du\otimes du):u\in E,\ \|u\|_2=1\right\}.
\tag{13}
\]

Equivalently there are at most \(\dim\mathcal T_g+1\) eigenfunctions \(u_j\in E\) such that

\[
\sum_j\|u_j\|_2^2=1,
\qquad
P_{\mathcal T}\left(\sum_jdu_j\otimes du_j\right)=0.
\tag{14}
\]

**Proof.** A local maximum requires \(\min\operatorname{spec}B_h\le0\le\max\operatorname{spec}B_h\) for every allowed \(h\), by (12). If zero lies outside the compact convex hull in (13), finite-dimensional strict separation gives an \(h\in\mathcal T_g\) pairing with every tensor in that set with the same strict sign. Then \(B_h\) is definite, contradicting the required inequality. Conversely (13) prevents definiteness of every \(B_h\), and is therefore equivalent to this first-order one-sided condition. Carathéodory's theorem gives the number of tensors in a convex combination; absorbing the nonnegative coefficients into the eigenfunctions gives (14). ∎

The converse here concerns only first-order stationarity; it does not imply a local maximum. The projection in (14) cannot be dropped. Its orthogonal complement in the space of smooth symmetric tensors is infinite-dimensional, and the condition does not establish \(\sum du_j\otimes du_j=cg\) or a minimal eigenmap into a sphere. No eigenvalue-multiplicity bound follows from the displayed argument.

For \(h^{1,1}=1\), \(h^{2,1}=0\) in (10), the tangent space is zero. Hence (13) is automatically satisfied for every first eigenspace. This is the precise variational obstruction in the rigid Picard-one case; existence of such a threefold is not asserted here.

## Relative ascent, not absolute stationarity

Every eigenvalue branch in (12) satisfies

\[
|\lambda'|\le\|h\|_{\mathrm{op},\infty}\lambda,
\tag{15}
\]

because \(\int|du|^2=\lambda\int u^2\). Thus absolute approximate stationarity is automatic when \(\lambda\to0\) and the permitted tangent tensors have bounded pointwise operator norm. A quantitative escape argument must control a relative increase such as \(d\log\lambda_1\), not merely a lower bound for \(|d\lambda_1|\).

For a fixed-volume Ricci-flat path expressed in a TT horizontal gauge, integration of (15), including eigenvalue crossings, gives

\[
\left|\log\frac{\lambda_1(g_1)}{\lambda_1(g_0)}\right|
\le\int_0^1\|\dot g_t\|_{\mathrm{op},\infty}\,dt.
\tag{16}
\]

This is a distortion length on metric moduli. It is not the Weil–Petersson length, and no uniform comparison with Weil–Petersson distance is assumed. Raising a very small eigenvalue to a fixed positive number requires a path whose right side is at least the corresponding logarithmic ratio. The entire deformation class may contain such long paths; (16) places no upper bound on the available variation.

## Remaining geometric requirement

The results isolate two inputs that a new selector mechanism would have to supply. In the nonzero-Euler sector, bounded maximal curvature on one chosen representative would suffice for bounded diameter by (3), but no such curvature selection is available. A spectral argument would need controlled relative ascent or a quantitative bound at an actual optimizer, and would also need to handle classes with no nontrivial fixed-volume Ricci-flat tangent directions.

Collapse theory alone supplies neither input. The inherited exact-Killing obstruction requires finite fundamental group, whereas strictness \(H^1(\mathcal O)=H^2(\mathcal O)=0\) alone does not imply that condition. More generally the local actions in Cheeger–Gromov II, Remark 0.3, preserve a nearby invariant metric; that metric need not be Ricci-flat. Their rescaling is not automatically a path in the moduli space used in (9)–(16).

No smooth interior maximizer has been produced. The inherited classwise algebraic GH completion can attain an infimum at a singular boundary point, where the smooth tangent calculation does not apply. The universal diameter selector, and hence the unrestricted finiteness conclusion, remains unresolved.
