# A Green hypersurface carrier for every bounded metric

Date: 2026-10-14. Status: new derived exhaustion theorem. The bounded potential of the canonical current suffices; neither continuity nor moderation of that current is assumed. The result gives one Green hypersurface through almost every point of a mixed product. It does not give two Green hypersurfaces through almost every point of the canonical square.

Later development (2026-10-14): for a bounded positive null class, [saturated restriction and conditional surface wovenness](quotient-null-mixed-lamination.md) strengthen this mixed-carrier result to laminarity inside a fixed Green family, including countable compatibility. [Dynamical contraction](quotient-null-mixed-contraction.md) treats mixed products on a Green axis. Neither theorem gives full canonical-square carrier coverage.

## Result

Use the accepted residual setting and the quantitative Green graph approximation of [quotient-null-transversality.md](quotient-null-transversality.md). Let \(U\) be one of the orbit Green currents. On relatively compact charts, its piecewise uniformly laminar subcurrents \(U_{r,Q}\le U\) satisfy
\[
\sum_Q\int_Q(U-U_{r,Q})\wedge\omega^2\le Cr^2,
\tag{1}
\]
uniformly under generic translations of the grid. Each difference is positive and closed inside its cell. Here \(\omega\) is a fixed Kähler form.

**Theorem.** Let \(P\) be any positive closed \((1,1)\)-current with locally bounded potentials. Then the products
\[
U_{r,Q}\wedge P
\tag{2}
\]
exhaust \(U\wedge P\) in trace mass on compact subsets, after taking inner cells and suitable translated grids. Consequently \(U\wedge P\wedge\omega\)-almost every point lies on a supported hypersurface plaque of one of the selected local uniformly laminar subcurrents of \(U\).

In particular, this applies to every canonical Ricci-flat boundary current \(\mathsf P_D\), including real classes in its stated domain. It is a statement about the actual measure \(U\wedge\mathsf P_D\wedge\omega\), not a transfer of regularity based on its cohomology class.

The proof adapts the one-factor energy estimate in [Dujardin, *Laminar currents and birational dynamics*, proof of Theorem 5.2, p. 17 of the arXiv version](https://arxiv.org/pdf/math/0409557#page=17). The extra smooth factor \(\omega\) gives the needed threefold trace estimate. The weighted smooth approximation required in that estimate is proved below by a local cutoff argument. It requires no nefness, null-class condition, or global Bergman construction.

## Local weighted smooth approximation

Let \(\Omega\) be a coordinate ball, let \(p\) be a locally bounded plurisubharmonic function there, and put \(T=U\wedge\omega\). Fix compact sets \(K\Subset K'\Subset\Omega\), with the first contained in the interior of the second. Choose a nonnegative smooth cutoff \(\eta\), compactly supported in \(\Omega\), equal to one on a neighborhood of \(K'\).

On a neighborhood of \(\operatorname{supp}\eta\), choose standard smooth radial convolutions
\[
p_m\downarrow p,\qquad v_m=p_m-p\ge0.
\tag{3}
\]
Convolution preserves plurisubharmonicity. Monotonicity follows from monotonicity of radial means of a subharmonic function as the radius increases, with convolution radii decreasing to zero. The functions \(v_m\) are uniformly bounded on the fixed compact neighborhood and converge pointwise to zero, using the upper semicontinuous representative of \(p\).

The bounded-potential identity
\[
dd^c(v_m^2)=2dv_m\wedge d^cv_m+2v_mdd^cv_m
\]
and integration by parts against the compactly supported cutoff give
\[
\begin{aligned}
0\le\int\eta\,dv_m\wedge d^cv_m\wedge T
&=\frac12\int v_m^2\,dd^c\eta\wedge T
  -\int\eta v_m\bigl(dd^cp_m-dd^cp\bigr)\wedge T\\
&\le C\int_{\operatorname{supp}\eta}v_m^2\,T\wedge\omega
  +\int\eta v_m\,dd^cp\wedge T
\longrightarrow0.
\end{aligned}
\tag{4}
\]
Here \(|dd^c\eta|\le C\omega\), and the omitted term is nonpositive because \(\eta,v_m\ge0\) and \(dd^cp_m\ge0\). Both remaining integrals tend to zero by bounded convergence against fixed finite measures. In particular \(dd^cp\wedge T\) is the bounded-potential product with a positive closed current, so its mass is finite on the compact support in question.

All identities use the usual energy calculus for bounded differences of plurisubharmonic functions; no product of arbitrary distributional derivatives is introduced. Since \(\eta=1\) near \(K'\), (4) proves
\[
\boxed{\int_{K'}d(p_m-p)\wedge d^c(p_m-p)\wedge U\wedge\omega\longrightarrow0.}
\tag{5}
\]
Thus the local bounded potential has smooth approximants in the relevant weighted Dirichlet seminorm. This does not assert continuity of \(p\) or any stronger regularity of the canonical potential.

## Exhaustion by one hypersurface family

Work on a relatively compact chart, where \(P=dd^cp\) with \(p\) bounded and plurisubharmonic. Use the fixed larger compact set \(K'\) in the preceding argument so that all relevant cells lie inside it for small \(r\). Put
\[
E_{r,Q}=U-U_{r,Q}\ge0.
\]
For a fixed inner-cell factor \(0<t<1\), choose \(0\le\chi_Q\le1\), supported in \(Q\), equal to one on \(tQ\), with \(|d\chi_Q|\le C_t/r\). Integration by parts and Cauchy–Schwarz, first on each cell and then over their disjoint union, give
\[
\begin{aligned}
\sum_Q\int_Q\chi_Q E_{r,Q}\wedge P\wedge\omega
&=-\sum_Q\int_Qd\chi_Q\wedge d^cp\wedge E_{r,Q}\wedge\omega\\
&\le
\left(\sum_Q\int_Qdp\wedge d^cp\wedge E_{r,Q}\wedge\omega\right)^{1/2}
\left(\sum_Q\int_Qd\chi_Q\wedge d^c\chi_Q\wedge E_{r,Q}\wedge\omega\right)^{1/2}\\
&\le C_t
\left(\sum_Q\int_Qdp\wedge d^cp\wedge E_{r,Q}\wedge\omega\right)^{1/2}.
\end{aligned}
\tag{6}
\]
The final factor involving the cutoffs is bounded because (1) cancels its \(r^{-2}\) derivative cost. Bounded-potential energy calculus justifies the integration by parts; alternatively, pass to it through the energy approximation (5). Only cellwise closedness is needed because every cutoff is supported inside its cell.

Denote the last energy seminorm by \(\|p\|_{E_r\wedge\omega}\). For a fixed smooth convolution \(p_j\), domination by \(U\) gives
\[
\|p\|_{E_r\wedge\omega}
\le\|p-p_j\|_{U\wedge\omega}
 +\|p_j\|_{E_r\wedge\omega}.
\tag{7}
\]
The first term, computed over the fixed larger compact region, becomes arbitrarily small by (5), independently of the grid. Once \(j\) is fixed, boundedness of \(dp_j\) and (1) give
\[
\|p_j\|_{E_r\wedge\omega}=O_j(r).
\tag{8}
\]
First choosing \(j\), then letting \(r\downarrow0\), proves that (6) tends to zero. This order of choices avoids any need for a quantitative approximation rate.

It remains to control the collars. Average the grid translation against the fixed finite measure \(U\wedge P\wedge\omega\). Taking \(t\) close to one makes the total collar mass arbitrarily small, uniformly in the scale; generic translations also make the boundaries null. The estimate (1) and the preceding argument hold uniformly in that translation. After fixing \(t\), take \(r\) small in (6). Positivity and domination of (2) by \(U\wedge P\) finish the exhaustion theorem. \(\square\)

## Meaning of the carrier

On a graph box write
\[
U_{r,Q}=\int[H_a]\,d\nu(a).
\]
Since \(p\) is bounded, its restrictions to the holomorphic hypersurfaces are locally bounded plurisubharmonic functions. Fubini and distributional differentiation give
\[
U_{r,Q}\wedge P
=\int (\iota_a)_*dd^c(p|_{H_a})\,d\nu(a).
\tag{9}
\]
Thus this product is carried by the supported \(U\)-hypersurfaces. Applying the exhaustion with a sequence of errors tending to zero and a countable chart cover yields the asserted full-measure carrier for \(U\wedge P\).

When \(P\) is a bounded positive null current, the companion [real mixed woven construction](quotient-null-real-woven.md) supplies woven structure for \(U\wedge P\). This additional geometric conclusion is restricted to the null setting; the preceding one-factor exhaustion has no such class restriction. In a local closed graphical subcurrent of this mixed product, any supported curve plaque that meets a supported \(U\)-hypersurface must be contained in it as a germ. The persistence-of-proper-intersection argument applies because
\[
U\wedge(U\wedge P)=0.
\tag{10}
\]
Indeed the orbit Green current has \(U^2=0\), and all products are defined by bounded potentials. A proper meeting would persist on positive-measure parameter neighborhoods and force positive mass in (10).

Combining (9), the exhaustion, and this incidence statement shows that almost every woven mixed-product plaque point has a supported Green hypersurface containing its curve germ. This is geometric containment in a surface. It does not yet supply a second transverse Green hypersurface.

## Remaining comparison

For the canonical current, the theorem controls
\[
\mathsf P_D\wedge U,
\]
not \(\mathsf P_D^2\). It proves neither absolute continuity of the canonical-square trace with respect to the orbit-square trace nor concentration of the canonical square on the Green transverse-pair carrier. Equality of their second-Chern cohomology classes and their common null products does not make that transfer. Independence of \(\mathsf P_D^2/\kappa_D\) from \(D\) also remains unproved.
