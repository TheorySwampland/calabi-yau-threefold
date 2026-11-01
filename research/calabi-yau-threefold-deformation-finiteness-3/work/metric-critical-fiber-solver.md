# A weighted solver through critical fibers

Date: 2026-11-01. Status: a conditional local operator mechanism, with its curvature calculation proved below; awaiting independent review. The proper holomorphic map in the hypothesis remains geometric input.

## Result

The [critical-edge example](metric-edge-critical-lift.md) rules out producing a uniformly nondegenerate axial coordinate throughout every approximating ball. Some local correction problems nevertheless tolerate critical fibers: errors obtained by differentiating a cutoff pulled back through a proper holomorphic map have the same degeneracy as a natural semipositive weight.

Let \((D,\omega)\) be a smooth Ricci-flat Kähler threefold, and let

\[
F=(F_1,\ldots,F_N):D\longrightarrow B\subset\mathbf C^N
\tag{1}
\]

be a proper holomorphic map. Assume that \(B\) is bounded and has a smooth plurisubharmonic exhaustion. In particular, a bounded pseudoconvex domain is an admissible base. The map need not be finite, surjective, or a submersion. The metric \(\omega\) need not be complete, and no boundary regularity of \(D\) is assumed.

All \(\bar\partial\) operators below have their maximal distributional meaning. For a smooth weight \(\psi\), write \(\|\cdot\|_\psi\) for the norm in \(L^2(D,e^{-\psi}dV_\omega)\).

**Theorem 1.** Fix \(a>0\), and put \(\psi=a|F|^2\). Suppose that \(\alpha\in L^2_{0,1}(D,e^{-\psi}dV_\omega)\) is distributionally closed and that it admits measurable coefficients satisfying

\[
\alpha=\sum_{j=1}^N b_j\,d\overline{F_j},
\qquad
\int_D\sum_j|b_j|^2e^{-\psi}dV_\omega<\infty.
\tag{2}
\]

Then there is \(u\in L^2(D,e^{-\psi}dV_\omega)\) with

\[
\bar\partial u=\alpha,
\qquad
\|u\|_\psi^2\le\frac1a\int_D\sum_j|b_j|^2e^{-\psi}dV_\omega.
\tag{3}
\]

The constant contains no inverse differential of \(F\), no degree of a finite map, and no lower bound for its rank. Thus (3) can hold uniformly while critical fibers develop. The separate assumption \(\alpha\in L^2\) is retained because boundedness of \(F\) alone does not bound its differential in the possibly incomplete metric.

Since the weight is bounded, (3) also gives

\[
\|u\|_2^2\le
\frac{\exp\!\bigl(a\operatorname{osc}_D|F|^2\bigr)}a
\int_D\sum_j|b_j|^2dV_\omega.
\tag{4}
\]

For example, if \(F(D)\subset\{|z|<R\}\), choosing \(a=R^{-2}\) gives the bound \(eR^2\) in (4). These constants are uniform for a family with the same image bound, irrespective of the complexity of its critical set.

## Analytic input and domain

The analytic input is [Demailly, *Complex Analytic and Differential Geometry*, version of 21 June 2012, Chapter VIII, Theorem 6.1, pp. 376–377](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf#page=376): the semipositive \((n,q)\) estimate uses the generalized inverse curvature cost, and the Kähler metric defining the estimate may be incomplete if the manifold admits another complete Kähler metric. The generalized inverse convention is in [VIII §4, p. 371](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf#page=371). [VIII Theorem 5.2, p. 372](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf#page=372) supplies completeness from a smooth psh exhaustion. The scalar conversion through the inverse canonical bundle is also recorded after [VIII Theorem 6.5, formula (6.8), p. 378](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf#page=378).

Here are the relevant hypotheses explicitly. Let \(\rho\ge1\) be a smooth psh exhaustion of \(B\). Properness of \(F\) makes

\[
\tau=\rho\circ F
\tag{5}
\]

a smooth psh exhaustion of \(D\): each sublevel is a closed subset of the inverse image of a compact base sublevel. Consequently

\[
\widehat\omega=\omega+i\partial\bar\partial(\tau^2)
\ge\omega+2i\partial\tau\wedge\bar\partial\tau
\tag{6}
\]

is a complete Kähler metric. Indeed, the right side bounds \(|d\tau|_{\widehat\omega}\), so a finite-length escaping curve would have bounded \(\tau\), contradicting properness. The metric used in (2)–(4) remains \(\omega\), not \(\widehat\omega\).

Use the holomorphic line bundle

\[
E=K_D^{-1}
\tag{7}
\]

with its metric induced by \(\omega\), multiplied by \(e^{-\psi}\). The canonical identification

\[
\Lambda^{0,q}T^*D
\simeq\Lambda^{3,q}T^*D\otimes K_D^{-1}
\tag{8}
\]

is holomorphic and isometric, with consistent exterior-power conventions. Ricci-flatness gives

\[
i\Theta(E,e^{-\psi})
=\operatorname{Ric}(\omega)+i\partial\bar\partial\psi
=a i\sum_j dF_j\wedge d\overline{F_j}\ge0.
\tag{9}
\]

Thus the semipositive line-bundle theorem applies in bidegree \((3,1)\). In the compact Calabi–Yau setting one may equivalently use a parallel holomorphic volume form \(\Omega\), normalized to constant unit norm, and map \(\alpha\) to \(\Omega\wedge\alpha\). The inverse-canonical formulation shows that no global trivialization of \(K_D\) is needed for Theorem 1.

This is an actual solution on all of \(D\). It does not replace the maximal domain by compactly supported test forms, impose a Dirichlet condition on \(u\), or infer a Neumann-domain estimate from a compact-test estimate. Completeness enters through (6) and the cited incomplete-metric theorem, which applies directly to the given \(L^2\) data.

## Curvature calculation

At a point \(x\in D\), define

\[
T_x:\mathbf C^N\longrightarrow\Lambda^{0,1}T_x^*D,
\qquad
T_x b=\sum_jb_j\,d\overline{F_j}(x).
\tag{10}
\]

After the identification (8), the curvature operator in degree \((3,1)\) is

\[
A_x=[i\Theta(E,e^{-\psi}),\Lambda_\omega]
=aT_xT_x^*.
\tag{11}
\]

For any nonnegative Hermitian operator \(A\), define its generalized inverse cost by

\[
\mathcal I_A(\gamma)
=\inf\left\{C\ge0:
|\langle\gamma,v\rangle|^2
\le C\langle Av,v\rangle\text{ for every }v\right\}.
\tag{12}
\]

The value is \(+\infty\) if \(\gamma\) has a nonzero component in \(\ker A\). Otherwise it equals \(\langle A^\dagger\gamma,\gamma\rangle\), where \(A^\dagger\) is the inverse on \(\operatorname{im}A\), extended by zero on its kernel. This extended-value convention is essential; merely assigning zero inverse eigenvalue to the kernel without checking the data would give an incorrect estimate.

If \(\alpha_x=T_xb(x)\), then for every \(v\)

\[
\begin{split}
|\langle\alpha_x,v\rangle|^2
&=|\langle b(x),T_x^*v\rangle|^2\\
&\le|b(x)|^2|T_x^*v|^2\\
&=\frac{|b(x)|^2}{a}\langle A_xv,v\rangle.
\end{split}
\tag{13}
\]

Hence

\[
\mathcal I_{A_x}(\alpha_x)\le a^{-1}|b(x)|^2.
\tag{14}
\]

This calculation holds at rank-deficient points as well. In fact the cost equals \(a^{-1}\) times the squared norm of the least-norm coefficient vector solving \(T_xb=\alpha_x\). It is not estimated by the smallest singular value of \(dF\).

Integrating (14) verifies the curvature-cost hypothesis of the semipositive theorem. Its solution of the \(E\)-valued \((3,1)\) equation, transported back through (8), proves (3). Bounded comparison of the weights proves (4). ∎

## Cutoff error

Let \(\chi\in C_c^\infty(B)\). Suppose \(h\) is holomorphic on a neighborhood of \(F^{-1}(\operatorname{supp}\chi)\). The function

\[
v=(\chi\circ F)h,
\tag{15}
\]

extended by zero, is globally smooth and compactly supported. Its closed error is

\[
\bar\partial v
=\sum_j
h\frac{\partial\chi}{\partial\bar z_j}(F)
\,d\overline{F_j}.
\tag{16}
\]

Theorem 1 produces a correction \(u\), so that \(v-u\) is holomorphic on \(D\), with

\[
\|u\|_\psi^2\le
\frac{\|\bar\partial\chi\|_{\infty,\mathrm{Euc}}^2}{a}
\int_{F^{-1}(\operatorname{supp}\bar\partial\chi)}
|h|^2e^{-\psi}dV_\omega.
\tag{17}
\]

The transition region may meet critical fibers. Their presence does not enlarge (17). Nontriviality or a prescribed approximation property of \(v-u\) still requires the usual comparison between the right side and the size of \(h\) on the region of interest; the estimate alone does not supply that comparison.

## Data supported in a nondegenerate region

There is a complementary consequence for data that need not have a specified expression (2).

**Corollary 2.** In the setting of Theorem 1, suppose \(\alpha\in L^2_{0,1}(D,e^{-\psi}dV_\omega)\) is closed, vanishes almost everywhere outside a measurable set \(U\), and

\[
i\sum_jdF_j\wedge d\overline{F_j}\ge c\omega
\quad\text{on }U,
\qquad c>0.
\tag{18}
\]

Then it has a solution satisfying

\[
\|u\|_\psi^2\le\frac1{ac}\|\alpha\|_\psi^2.
\tag{19}
\]

**Proof.** On \(U\), (11) has \(A\ge acI\), so \(\mathcal I_A(\alpha)\le(ac)^{-1}|\alpha|^2\). Outside \(U\), the cost is zero because the datum is zero. Apply the same semipositive theorem. ∎

The map can have arbitrary critical fibers outside \(U\). This is a support-dependent solution bound, not a full degree-one spectral gap for arbitrary data on \(D\).

## Limitation at branching

The distinction is visible in a fixed smooth example. On the Euclidean polydisc, consider the proper map

\[
F(w_1,w_2,w_3)=(w_1^2,w_2,w_3).
\tag{20}
\]

Its quadratic pullback weight has curvature operator

\[
A=a\,\operatorname{diag}(4|w_1|^2,1,1).
\tag{21}
\]

For the smooth closed datum \(\alpha=d\bar w_1\),

\[
\mathcal I_A(\alpha)=\frac1{4a|w_1|^2}
\tag{22}
\]

away from the branch divisor. This has logarithmically divergent integral across that divisor. Nevertheless \(u=\bar w_1\) is a smooth solution. Therefore the failure of (22) is a limitation of this weight and data representation, not a failure of local solvability. Finite degree and a bounded upper differential do not remove it.

In this exact normal form the base psh function

\[
\Psi(z)=a\bigl(|z_1|+|z_2|^2+|z_3|^2\bigr)
\tag{23}
\]

pulls back to the smooth strictly psh weight \(a|w|^2\), restoring the usual estimate for all closed data. For \(w_1^m\), replace \(|z_1|\) by \(|z_1|^{2/m}\). This observation depends on the actual branch normal form and the metric used above. It supplies no uniform construction or patching of such weights for general branching in varying Ricci-flat domains.

## Remaining geometric input

The theorem needs an actual proper holomorphic map to the indicated base. A holomorphic function approximating one axial cone coordinate generally supplies no such proper map: its fibers inside a metric ball can reach the outer boundary. GH splitting alone supplies neither the proper map nor the psh exhaustion (5).

Once that geometry is given, a correction whose data have the form (2) can cross critical fibers without a product structure, a submersion, or a transverse commutator estimate. Positive-dimensional compact fibers are allowed. For arbitrary data, an integrable generalized inverse cost, a different weight, or a separate operator estimate remains necessary.

Consequently this note gives a concrete replacement for the product assumption in a specified class of local correction problems. It does not prove a full-domain coercivity estimate for all degree-one forms, produce local analytic realization from an unpolarized GH limit, or settle deformation finiteness.
