# Uniform decay of period energy on a shrinking neck

Date: 2026-10-14. This analytic estimate uses the horizontal Schwarz lemma to rule out diffuse collar energy for polarized variations of fixed Hodge type. It applies without any restriction on the neck monodromy. The global component application is developed separately in [the component-energy argument](period-component-energy.md).

## Pointwise estimate

Let \(U\) be a hyperbolic Riemann surface carrying a polarized real VHS of a fixed Hodge type, and let \(\Phi:\widetilde U\to D\) be its lifted period map. Fix the curvature-minus-one metric \(g_U\) on \(U\) and a group-invariant Hermitian metric \(g_D\) on the period domain. After one constant normalization depending only on the Hodge type,

\[
\Phi^*g_D\le g_U.
\tag{1}
\]

This is [Griffiths, *Periods of integrals on algebraic manifolds, III*, Theorem 10.1, printed p. 158](https://www.numdam.org/item/PMIHES_1970__38__125_0.pdf), applied on the universal covering disc. Its hypotheses are holomorphicity and horizontality; integrality, fixed global monodromy, and a compact arithmetic quotient are unnecessary.

For the normalization used in the preceding notes, write the positive Higgs-energy measure as

\[
d\mu_H=\frac{i}{2\pi}\operatorname{tr}(\theta\wedge\theta^\dagger).
\]

The trace norm and the horizontal restriction of \(g_D\) are fixed invariant positive quadratic forms on a finite-dimensional homogeneous vector bundle. Comparing them at one flag and transporting by the real group gives a uniform constant \(C_H\), depending only on the Hodge type and the energy normalization, such that

\[
\boxed{d\mu_H\le C_H\,dA_U.}
\tag{2}
\]

The same estimate holds for each separate consecutive-arrow energy, since each is a nonnegative summand of \(d\mu_H\). It also holds, after a fixed change of constant, for the Dirichlet energy of the harmonic projection to the symmetric space.

For the CY chain the harmonic projection has zero Hopf differential, because \(\operatorname{tr}(\theta^2)=0\). Nevertheless, no conformality or harmonic-map neck theorem is needed for (2): the stronger pointwise horizontal Schwarz bound is already available.

## Exact cylinder estimate

Let

\[
A_L=(-L,L)\times\bigl(\mathbf R/2\pi\mathbf Z\bigr)
\]

be a conformal cylinder with coordinates \((t,\vartheta)\). Its complete curvature-minus-one metric is

\[
g_L=\lambda_L(t)^2(dt^2+d\vartheta^2),\qquad
\lambda_L(t)=\frac{\pi}{2L}\sec\!\left(\frac{\pi t}{2L}\right).
\tag{3}
\]

Any VHS on this cylinder satisfies (2) for its intrinsic complete metric, irrespective of whether the cylinder sits in a larger curve. For \(0<R<L\), integrating (3) gives

\[
\begin{aligned}
\mu_H\bigl((-L+R,L-R)\times S^1\bigr)
&\le4\pi C_H\frac{\pi}{2L}
\cot\!\left(\frac{\pi R}{2L}\right)\\
&\le\frac{4\pi C_H}{R}.
\end{aligned}
\tag{4}
\]

The last inequality is \(x\cot x\le1\) for \(0<x<\pi/2\). Formula (3) can also be read from the plumbing-annulus metric in [Obitsu–Wolpert, §2, equation (2)](https://arxiv.org/pdf/0704.3169).

Suppose \(L_n\to\infty\) and let \(\varepsilon_n\) be the supremum of the energies of all strips of width at most one, including strips adjacent to the two ends. If \(\varepsilon_n\to0\), then for every fixed \(R>0\),

\[
\mu_{H,n}(A_{L_n})
\le2\lceil R\rceil\varepsilon_n+\frac{4\pi C_H}{R}.
\tag{5}
\]

First let \(n\to\infty\), then \(R\to\infty\). The entire cylinder energy tends to zero. Thus a sequence of VHS maps cannot carry fixed positive diffuse energy on longer and longer cylinders.

Vanishing on each fixed strip centered near \(t=0\) would be a weaker and insufficient hypothesis. For example, the conformal harmonic map

\[
(t,\vartheta)\longmapsto
(x,y)=(\vartheta,t+L+1)\in\mathbf H^2
\]

is equivariant under the parabolic translation \(x\mapsto x+2\pi\). With standard Dirichlet normalization its total energy is

\[
2\pi\int_{-L}^{L}\frac{dt}{(t+L+1)^2}
=2\pi\left(1-\frac{1}{2L+1}\right),
\]

while every fixed central strip has energy tending to zero. The retained energy lies near the moving left end; it is excluded by the supremum condition in (5). This example does not produce diffuse neck energy.

## Hyperbolic collar and cusp

An embedded hyperbolic collar about a closed geodesic of length \(\ell\) has Fermi-coordinate metric

\[
dr^2+\ell^2\cosh^2(r)\,d\vartheta^2,
\qquad\vartheta\in\mathbf R/\mathbf Z.
\]

Truncate both sides where the parallel circle has length \(\delta>\ell\). Thus \(\ell\cosh r_\delta=\delta\), and the area of the central collar is exactly

\[
\int_{-r_\delta}^{r_\delta}\ell\cosh r\,dr
=2\sqrt{\delta^2-\ell^2}\le2\delta.
\tag{6}
\]

For \(\delta\) sufficiently small these collars are embedded and disjoint for all pinched geodesics. A cusp truncated at a horocycle of length \(\delta\) has area exactly \(\delta\): in coordinates \((x,y)\in(\mathbf R/\mathbf Z)\times[Y,\infty)\) with metric \(y^{-2}(dx^2+dy^2)\), both the boundary length and area are \(Y^{-1}\).

Combining with (2), each shrinking neck has energy at most \(2C_H\delta\), and each original cusp tail has energy at most \(C_H\delta\). These estimates are invariant under arbitrary twist at a node. They do not require the period map to have a single-valued lift on the collar; the energy density is invariant under its isometric monodromy action.

## Stable degeneration and complement area

Suppose finite-type hyperbolic surfaces \(U_n\) of type \((g,p)\) tend to a stable pointed curve with \(q\) nodes and punctured normalization \(\bigsqcup_v U_v\). Stability makes every \(U_v\) hyperbolic. Choose a small \(\delta>0\), and let \(K_\delta\) be the compact subset of the normalization obtained by deleting the cusp regions bounded by horocycles of length \(\delta\) at all \(p+2q\) punctures.

There are embeddings \(\iota_n:K_\delta\hookrightarrow U_n\) for which the pulled-back complex structures and hyperbolic metrics converge smoothly. A precise plumbing source, allowing primary punctures, component parameters, and complex node parameters, is [Obitsu–Wolpert, Theorem 4 and the construction preceding Theorem 6, pp. 11–15](https://arxiv.org/pdf/0704.3169). Away from node neighborhoods their grafted metric is the component metric, and Theorem 4 gives convergence in the intrinsic \(C^1\) norm. Local elliptic regularity for the curvature equation \(\Delta u=e^{2u}\), in smoothly varying conformal charts, upgrades it to smooth convergence on compact subsets. The complex plumbing parameter includes the twist; no bound on a chosen lifted twist coordinate is needed.

Gauss–Bonnet gives

\[
\operatorname{Area}(U_n)
=2\pi(2g-2+p)
=\sum_v\operatorname{Area}(U_v).
\]

Since each deleted limiting cusp has area \(\delta\), smooth compact convergence proves the useful exact asymptotic formula

\[
\boxed{
\operatorname{Area}\bigl(U_n\setminus\iota_n(K_\delta)\bigr)
=(p+2q)\delta+o_n(1).
}
\tag{7}
\]

This argument avoids matching the limiting horocycles to exact equidistant collar boundaries on \(U_n\). For the particular partition into a main sphere with thirteen punctures and a tail sphere with three punctures, \(p=14\), \(q=1\), and the total area is \(24\pi\). Thus

\[
\operatorname{Area}(K_\delta)=24\pi-16\delta,
\qquad
\operatorname{Area}\bigl(U_n\setminus\iota_n(K_\delta)\bigr)
=16\delta+o_n(1).
\tag{8}
\]

In particular, all fourteen original cusps are included in the energy estimate; they are not silently filled in.

## Conservation consequence

Assume that, after independent real polarization-preserving normalizations on the components, the period maps converge smoothly on every compact subset to period maps on \(U_v\). The normalizations are target isometries, so they preserve energy. Smooth convergence gives convergence of total and separate-arrow energy measures on \(K_\delta\), while (2) and (7) give

\[
\mu_{H,n}\bigl(U_n\setminus\iota_n(K_\delta)\bigr)
\le C_H\bigl((p+2q)\delta+o_n(1)\bigr).
\tag{9}
\]

Taking the limit in \(n\) and then exhausting the normalization as \(\delta\downarrow0\) proves

\[
\lim_{n\to\infty}\mathcal E(U_n)
=\sum_v\mathcal E(U_v),
\tag{10}
\]

whenever the limit on the left is fixed or exists. The same equality holds separately for every consecutive Higgs arrow. A subsequential formulation applies otherwise. No energy can be lost in a neck, an original cusp, or a shrinking disc in the thick part, since the last also has hyperbolic area tending to zero.

The hypothesis here is compact-subset convergence of the normalized period maps. The estimate itself does not identify the possible component representations or prove that a particular algebraic representation limit comes from a VHS. Those are the distinct tasks addressed by [the component-energy argument](period-component-energy.md). It does eliminate the previously proposed positive energy defect once such polarized component limits are obtained.
