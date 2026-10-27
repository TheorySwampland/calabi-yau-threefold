# The null Mori ray and positive current

Date: 2026-10-27. Status: a numerical synthesis of the excluded null-contraction theorem, the unique pseudoeffective supporting ray, and the new analytic current decomposition. The deductions await independent mathematical review. They identify the numerical class of every positive closed null current in the prime-free branch, without proving regularity, eliminating concentration, or obtaining a rational nef selector. Unrestricted deformation finiteness remains unresolved.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, and suppose

\[
\alpha\text{ is nef},\qquad \nu(\alpha)=2,\qquad
\alpha^2=\kappa c_2(X),\quad \kappa>0,\qquad
c_2(X)E>0\quad\text{for every prime divisor }E.
\tag{NR1}
\]

The entire exposed face of the closed cone of curves is one rational ray:

\[
\boxed{
\overline{\operatorname{NE}}(X)\cap\alpha^\perp
=\mathbb R_{\ge0}\alpha^2
=\mathbb R_{\ge0}c_2(X).
}
\tag{NR2}
\]

In particular every actual \(\alpha\)-null curve has class on this ray. The ray need not have an actual curve representative, and it is not asserted to admit a contraction. The [earlier rigidity theorem](general-null-holonomy-selection.md) excludes every elementary projective \(\alpha\)-null contraction and makes any actual null curve Chow-rigid.

For every positive closed \((2,2)\)-current \(Q\) with \(\alpha\cdot[Q]=0\), and every fixed ample Kähler form \(\omega_H\) of class \(H\),

\[
\boxed{
[Q]_{\mathrm{num}}
=\frac{\int_XQ\wedge\omega_H}{\alpha^2H}\,\alpha^2.
}
\tag{NR3}
\]

No assumption about absolute continuity or divisor mass is needed in (NR3). The statement is formulated numerically: the class denotes the functional on divisor classes obtained by pairing the current with smooth representatives.

This applies to the finite part and the concentration defect in the [global cofactor decomposition](general-cofactor-global-integrability.md), to every positive closed subcurrent of the limiting cofactor, and to the curvature disintegration in [the saturation theorem](general-cofactor-curvature-saturation.md). Thus numerical splitting alone cannot distinguish the finite part from concentration.

## A cone-theoretic passage

The first step is a general observation. Let \(X\) be smooth projective with \(K_X\equiv0\), and let \(a\) be nef. Assume no elementary projective contraction has contracted ray annihilated by \(a\). Then

\[
\overline{\operatorname{NE}}(X)\cap a^\perp
\subseteq
\overline{\operatorname{Eff}}(X)^\vee.
\tag{NR4}
\]

Here the right side is the cone of numerical curve functionals nonnegative on all pseudoeffective divisors. The conclusion concerns the entire closed face, including classes not represented by actual curves.

Suppose \(0\ne\gamma\in\overline{\operatorname{NE}}(X)\) satisfies \(a\gamma=0\), and that some prime \(E\) has \(E\gamma<0\). Choose a positive rational \(\epsilon\) so small that \((X,\epsilon E)\) is klt. Fix an ample rational \(H\), and choose rational \(\delta>0\) with

\[
(\epsilon E+\delta H)\gamma<0.
\tag{NR5}
\]

The finite decomposition in the [klt cone and contraction theorem, Theorem 16.4(2)–(3)](https://www.iag.uni-hannover.de/fileadmin/iag/homepages/schreieder/BirationalGeometry/Birational-Geometry.pdf#page=75) writes

\[
\gamma=\gamma_0+\sum_{i=1}^s t_i\gamma_i,
\qquad
\gamma_0\in\overline{\operatorname{NE}}(X)_{\epsilon E+\delta H\ge0},
\quad t_i\ge0,
\tag{NR6}
\]

where the \(\gamma_i\) generate \((K_X+\epsilon E)\)-negative extremal rays. By (NR5), at least one coefficient \(t_i\) is positive. Nefness makes every term in

\[
0=a\gamma=a\gamma_0+\sum_i t_i a\gamma_i
\tag{NR7}
\]

nonnegative. Hence every used extremal ray is \(a\)-null. Its projective elementary contraction exists by the same theorem, contrary to the assumption. Thus \(E\gamma\ge0\) for every prime. Linearity and continuity give (NR4).

The finite perturbation in (NR5) is essential to this argument: it gives an exact finite decomposition of the chosen class. No limit of extremal rays with merely asymptotically zero \(a\)-degree is substituted for an attained null ray.

## Identification of the exposed face

Under (NR1), the [null-contraction theorem](general-null-holonomy-selection.md#no-attained-small-null-wall) supplies the hypothesis of (NR4). The [unique supporting-ray theorem](general-square-fiber-rationality.md#the-unique-supporting-ray) gives, for any nef class of numerical dimension two on a smooth projective threefold,

\[
\overline{\operatorname{Eff}}(X)^\vee\cap\alpha^\perp
=\mathbb R_{\ge0}\alpha^2.
\tag{NR8}
\]

Combining (NR4) and (NR8) proves one inclusion in (NR2). Conversely, \(\alpha^2\) lies in the closed cone of curves, by approximation of \(\alpha\) with ample rational classes and complete intersections, and \(\alpha^3=0\). This proves (NR2).

In particular \(\mathbb R_{\ge0}c_2(X)\) is an exposed extremal ray of \(\overline{\operatorname{NE}}(X)\), strictly positive on every prime divisor. Its rationality comes from the Chern class. It does not imply that the cone of supporting nef divisors contains a nonzero rational member: that is exactly the surviving rational-selection problem.

If an irreducible null curve \(C\) exists, then

\[
[C]=\frac{HC}{c_2(X)H}\,c_2(X),
\qquad EC>0\quad\text{for every prime }E.
\tag{NR9}
\]

The coefficient is rational for integral \(H\). All such curves lie on one integral lattice ray after choosing its primitive generator. There is no uniform bound here on their multiples or their ample degrees. They remain Chow-rigid by the preceding theorem; belonging to the closed movable-curve cone does not make an individual curve move.

## Every positive closed null current

For a positive closed \((2,2)\)-current \(Q\), its numerical functional is nonnegative on the nef cone. Indeed, a nef class admits smooth representatives bounded below by \(-\varepsilon\omega_H\); positivity, closedness, and \(\varepsilon\to0\) give the asserted pairing. Duality of the nef cone and the closed cone of curves therefore puts

\[
[Q]_{\mathrm{num}}\in\overline{\operatorname{NE}}(X).
\tag{NR10}
\]

If \(\alpha[Q]=0\), (NR2) makes this class a nonnegative multiple of \(\alpha^2\). Pairing with \(H\) determines the multiple and proves (NR3). If \(Q\ne0\), its \(H\)-mass is positive, so the coefficient is strictly positive.

Let \(T\) be any positive closed current with \([T]_{\mathrm{num}}=\alpha^2/2\), as for the limits of \(\omega_t^2/2\). If \(0\le Q\le T\) and \(Q\) is closed, then \(T-Q\) is also positive closed. Nefness and \(\alpha T=0\) force both summands to be null. Consequently

\[
[Q]_{\mathrm{num}}=\lambda\alpha^2,
\qquad
[T-Q]_{\mathrm{num}}=(1/2-\lambda)\alpha^2,
\qquad 0\le\lambda\le1/2.
\tag{NR11}
\]

This applies whether either current is diffuse or concentrated. It is a numerical assertion about closed summands; a measurable restriction of a closed current is not automatically closed.

## An independent diffuse-current lemma

There is also a useful result requiring neither the Calabi–Yau hypothesis nor the excluded-contraction theorem. Let \(a\) be nef of numerical dimension two on any smooth projective threefold. Suppose a positive closed \((2,2)\)-current \(Q\) satisfies \(a[Q]=0\), and its trace measure gives zero mass to each prime divisor. Then

\[
[Q]_{\mathrm{num}}\in\mathbb R_{\ge0}a^2.
\tag{NR12}
\]

To prove this, fix a prime \(E\), its defining section \(s_E\), and a smooth Hermitian metric on \(\mathcal O_X(E)\), with curvature representative \(\theta_E\). Adopt the normalization of \(dd^c\) for which the Poincaré–Lelong formula is \(dd^c\log|s_E|^2=[E]-\theta_E\). Put

\[
\theta_{E,\eta}
=\theta_E+dd^c\log(|s_E|^2+\eta),\qquad \eta>0.
\tag{NR13}
\]

These are smooth closed representatives of \([E]\). Off \(E\), the chain rule and the nonnegative gradient term give

\[
\theta_{E,\eta}\ge
-C_E\frac{\eta}{|s_E|^2+\eta}\,\omega_H.
\tag{NR14}
\]

The inequality extends across \(E\) by smoothness. Pair with \(Q\). Closedness keeps the left pairing equal to \(E[Q]\), whereas dominated convergence and the zero divisor-mass assumption give

\[
E[Q]\ge
-C_E\int_X\frac{\eta}{|s_E|^2+\eta}Q\wedge\omega_H
\longrightarrow0.
\tag{NR15}
\]

Thus \([Q]_{\mathrm{num}}\) is nonnegative on the pseudoeffective divisor cone, and (NR8), with \(a\) in place of \(\alpha\), proves (NR12). Absolute continuity suffices for the zero divisor-mass hypothesis. No singular product \([E]\wedge Q\) is used.

## Curvature disintegration

Let \(F\) be the absolutely continuous closed finite current in the global cofactor theorem, and let \(K_\infty\) be the almost-everywhere curvature limit in the saturation theorem. That theorem proves

\[
d\bigl(b(K_\infty)F\bigr)=0
\quad\text{for every bounded Borel }b.
\tag{NR16}
\]

For nonnegative \(b\), the weighted current is positive. Define the finite measure on curvature values

\[
m=(K_\infty)_*(F\wedge\omega_H).
\tag{NR17}
\]

Apply (NR3) to these currents, and then subtract positive and negative parts for a signed weight. This yields the exact numerical disintegration

\[
\boxed{
[b(K_\infty)F]_{\mathrm{num}}
=\frac{\int b\,dm}{\alpha^2H}\,\alpha^2.
}
\tag{NR18}
\]

Disintegrate \(F\) against \(m\), normalizing conditional currents to have \(H\)-mass one. Their closedness for almost every curvature value follows from (NR16), as in the saturation note. Apply (NR18) to a finite basis of divisor classes and all Borel subsets. The conditional current \(Q_k\) then satisfies

\[
[Q_k]_{\mathrm{num}}=\frac{\alpha^2}{\alpha^2H}
\quad\text{for }m\text{-almost every }k.
\tag{NR19}
\]

The conditional currents need not be absolutely continuous; this conclusion does not require them to avoid divisors separately. When cofactor uniform integrability holds, \(F=T\), so the same formula describes the full limit. Without that assumption, both \(F\) and \(T-F\) already have the numerical ray by (NR11), but their regularity can differ.

## Remaining geometric content

The result narrows the possible obstruction. All positive closed null pieces, every curvature-level piece, and every actual null curve have one numerical direction. Numerical independence among those pieces cannot produce a new divisor selector, and numerical equality cannot rule out their coexistence.

No argument here gives a nonzero finite part, uniform integrability, a holomorphic direction, a moving null curve, or a rational supporting nef class. The [number-field restriction](general-chern-face-number-field.md) and the [low-rank square-fiber classification](general-square-fiber-rationality.md) still constrain that supporting nef face. The analytic concentration and global continuation problems remain additional geometric questions.

## Further consequence in the thirty-ninth batch

Date: 2026-10-27. The [new wall-separation theorem](general-divisorial-wall-separation.md) uses the entire null Mori-ray equality above, together with a Hessian rank gap on the full nef face. Uniform positive pairing between normalized low-rank pseudoeffective classes and the null ray excludes every primitive divisorial wall from a neighborhood of the proportional-square class. In the high-Picard nonfibered residual, the arithmetic wall alternative therefore consists entirely of infinitely many small walls. On the analytic side, [full-curvature orbit saturation](general-cofactor-curvature-orbit.md) refines the closed numerical disintegration, while [the finite-mass barrier](general-cofactor-finite-mass.md) remains conditional on actual curvature control on a fixed open set.
