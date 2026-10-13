# Plaque constancy and current splitting for null metric potentials

Subsequent result (2026-10-14): the [extremal-current decomposition](quotient-null-extremal.md) turns these closed level-set splittings into constancy on every extreme component. Almost every component of the moderate barycenter simultaneously charges no proper analytic subset, but full support and ambient determination remain unproved.

Date: 2026-10-14. Status: new derived potential-rigidity theorem and quantitative estimate. They strengthen harmonicity to constancy for differences of global metric potentials and identify a precise transverse obstruction to uniqueness. They do not prove that an interior null class has a unique positive representative or establish nonvanishing. Independent review remains pending.

Two positive metrics in the same null class induce the same flat connection along almost every woven plaque: their logarithmic ratio is constant on that plaque. More strongly, every bounded Borel function of this ratio reweights the woven second-Chern current to another closed current. Thus variation of the ratio produces an actual decomposition of that current on the same cohomological ray. For the collapsing Ricci-flat family, the corresponding tangential Dirichlet energy is \(O(\varepsilon)\).

The key addition to the earlier harmonicity argument is that globally defined potential differences can be truncated while preserving positivity and their cohomology class. Compactness then removes their tangential energy.

## Setting

Use the residual threefold and currents of [quotient-null-foliation.md](quotient-null-foliation.md), [quotient-null-lamination.md](quotient-null-lamination.md), and [quotient-null-moderate.md](quotient-null-moderate.md). In particular,
\[
W=\ker(c_2(X)\cdot-),\qquad
R=T_+\wedge T_-,\qquad [R]=\kappa c_2(X),\quad \kappa>0.
\tag{1}
\]
The current \(R\) is positive, closed, woven, and locally moderate. Every positive closed \((1,1)\)-current \(Q\) whose class lies in \(W\) satisfies
\[
Q\wedge R=0.
\tag{2}
\]
The product in (2) is the potential-defined product, including when \(Q\) has unbounded potentials.

Fix positive currents \(P_1,P_2,P_3\) with Hölder potentials whose classes \(D_1,D_2,D_3\) form a basis of \(W\), and put
\[
P_0=P_1+P_2+P_3,\qquad D_0=D_1+D_2+D_3.
\tag{3}
\]
The class \(D_0\) is integral and lies in the relative interior of the null face. Let \(\omega\) be a fixed Kähler form, and write
\[
\sigma_R=R\wedge\omega,\qquad M_\omega=\int_XR\wedge\omega.
\tag{4}
\]

## A compact Dirichlet principle

The integration-by-parts input is [Boucksom–Eyssidieux–Guedj–Zeriahi, *Monge–Ampère equations in big cohomology classes*, Theorem 1.14, with empty exceptional set](https://arxiv.org/pdf/0812.3674#page=14). For a bounded difference \(u\) of bounded quasi-plurisubharmonic functions and a positive closed curve current \(R\), it gives
\[
\int_Xdu\wedge d^cu\wedge R
=-\int_Xu\,dd^cu\wedge R.
\tag{5}
\]
The left side is a well-defined positive Bedford–Taylor energy measure integrated over \(X\). The local chain rule and Cauchy–Schwarz used below are the bounded-potential calculus in the same paper, Lemma 1.9 and the proof of Theorem 1.14.

**Lemma.** Let \(P\) be a positive closed \((1,1)\)-current with locally bounded potentials, and suppose
\[
[P]\cdot[R]=0.
\]
For every positive current \(Q\) in the same class, write
\[
Q=P+dd^c\varphi
\tag{6}
\]
with the global difference of metric potentials \(\varphi\) normalized so that \(\varphi\le0\). Then, for every bounded Borel function \(F:\mathbb R\cup\{-\infty\}\to\mathbb R\),
\[
d\bigl(F(\varphi)R\bigr)=0.
\tag{7}
\]
The multiplication uses the Borel representative supplied by the potentials.

**Proof.** Write \(P=\theta+dd^c\psi\), where \(\theta\) is smooth and \(\psi\) is bounded. A quasi-psh potential for \(Q\) is bounded above on the compact manifold, so \(\varphi\) is bounded above and the normalization is possible.

For integers \(k\ge1\), set
\[
\varphi_k=\max\{\varphi,-k\},\qquad
Q_k=P+dd^c\varphi_k.
\tag{8}
\]
This is a positive current in \([P]\), with locally bounded potentials. Indeed, in local psh potentials \(P=dd^cp\) and \(Q=dd^cq\), its potential is
\[
p+\varphi_k=\max\{q,p-k\}.
\tag{9}
\]
Positivity, cohomology, and compactness give
\[
P\wedge R=Q_k\wedge R=0.
\tag{10}
\]
The function \(\varphi_k\) is the difference of two bounded global quasi-psh functions, namely \(\psi+\varphi_k\) and \(\psi\). Applying (5),
\[
\int_Xd\varphi_k\wedge d^c\varphi_k\wedge R=0.
\tag{11}
\]
Thus its positive energy measure is zero. Cauchy–Schwarz and the local chain rule imply
\[
d\bigl(f(\varphi_k)R\bigr)=0
\tag{12}
\]
for every smooth function \(f\) on a neighborhood of \([-k,0]\).

Put \(u=e^\varphi\in[0,1]\), assigning \(u=0\) where \(\varphi=-\infty\). For any continuous function \(h\) on \([0,1]\), smooth approximation and (12) make \(h(e^{\varphi_k})R\) closed. Bounded convergence then makes \(h(u)R\) closed. The class of bounded functions \(h\) for which \(h(u)R\) is closed is stable under uniformly bounded pointwise convergence. A monotone-class argument therefore includes every bounded Borel \(h\). Since the exponential identifies \(\mathbb R\cup\{-\infty\}\) with \([0,\infty)\), with the present range contained in \([0,1]\), this is (7). \(\square\)

This proof does not assume that \(Q\) has bounded potentials or positive Lelong numbers. It also does not differentiate an arbitrary unbounded potential directly, or require cancellation of boundaries in a woven representation.

## Global metric differences are constant on plaques

**Theorem.** Let \(P,Q\) satisfy the lemma, and suppose that \(R\) is the residual current (1). In every prescribed local closed graphical subcurrent
\[
S=\int[\Gamma_a]\,d\nu(a)\le R|_U,
\tag{13}
\]
the restriction \(\varphi|_{\Gamma_a}\) is finite and constant for almost every plaque. The assertion holds simultaneously for any prescribed countable family of such metric differences.

**Proof.** The moderateness theorem gives integrability of all the local potentials. Equation (2), positivity, and \(S\le R\) give harmonic restrictions of the local potentials of \(P\) and \(Q\) to almost every plaque. Their difference \(\varphi|_{\Gamma_a}\) is therefore harmonic and finite.

There is a direct way to strengthen this to constancy. For every rational number \(t\), the current
\[
P+dd^c\max\{\varphi,t\}
\tag{14}
\]
is positive in the same class, by the local maximum formula (9). Apply the same harmonic-restriction theorem to this countable family. On a common full-measure set of plaques, both \(\varphi\) and \(\max\{\varphi,t\}\) are harmonic for every rational \(t\).

A nonconstant harmonic function on a connected disk has an interval in its range. Choose a rational \(t\) in the interior of that interval. Then \(\max\{\varphi,t\}\) equals the constant \(t\) on a nonempty open subset but exceeds it elsewhere. It cannot be harmonic, by unique continuation. Hence \(\varphi\) is constant. Intersecting the full-measure sets proves the countable-family statement. \(\square\)

For an integral class, the local metric weights themselves remain harmonic and need not be constant. The new assertion concerns their globally defined difference. Consequently all positive metrics in that class restrict to the same flat connection along these plaques, with only the multiplicative metric constant allowed to depend on the plaque. No coherent ambient connection or foliation is asserted.

## Extension to every class of the null face

Use (3) to choose the linear Hölder reference
\[
\mathcal P(\alpha)=\sum_{i=1}^3a_iP_i
\quad\text{when}\quad
\alpha=\sum_{i=1}^3a_iD_i\in W.
\tag{15}
\]
The reference need not be positive. For any positive current \(Q\) of class \(\alpha\), there is a global potential difference
\[
Q=\mathcal P(\alpha)+dd^c\varphi_Q.
\tag{16}
\]
It is bounded above, after adding a constant, because the reference potentials are bounded.

Choose \(\delta>0\) sufficiently small that \(1-\delta a_i>0\) for all \(i\), and put
\[
S_\alpha=\sum_i(1-\delta a_i)P_i.
\]
Then
\[
\delta Q+S_\alpha=P_0+dd^c(\delta\varphi_Q)
\tag{17}
\]
is positive of class \(D_0\). The lemma and theorem applied to (17) show:

* \(\varphi_Q\) is constant on almost every plaque of (13).
* \(F(\varphi_Q)R\) is closed for every bounded Borel \(F\).
* These statements about plaque restrictions hold simultaneously for any prescribed countable family of \(Q\)'s.

Thus the potential freedom in the entire null face is transverse to the measured disks. The assertion does not exchange a supremum over all metrics with an integral over plaques.

## A level set gives a second-Chern current

For a Borel set \(B\subset\mathbb R\cup\{-\infty\}\), define
\[
R_B=\mathbf1_{\{\varphi_Q\in B\}}R.
\tag{18}
\]
The lemma makes \(R_B\) positive and closed, and
\[
0\le R_B\le R.
\]
Each bounded positive current \(P_i\) in (3) satisfies
\[
0\le P_i\wedge R_B\le P_i\wedge R=0.
\tag{19}
\]
Its cohomology class therefore annihilates \(W\). Since \(H^2(X,\mathbb R)=N^1(X)_{\mathbb R}\) and \(W\) is a hyperplane, Poincaré duality gives
\[
[R_B]=t_B[R],\qquad
t_B=\frac{\sigma_R(\{\varphi_Q\in B\})}{M_\omega}\in[0,1].
\tag{20}
\]

If \(\varphi_Q\) is not constant \(\sigma_R\)-almost everywhere, choose \(B\) with \(0<t_B<1\). Then
\[
R=R_B+(R-R_B)
\tag{21}
\]
is a decomposition into nonzero positive closed currents, neither proportional to \(R\) as a current, although their classes lie on the same ray.

This identifies an exact obstruction to the desired uniqueness argument. If \(R\) were an extremal positive closed current, every potential difference (16) would have to be constant \(\sigma_R\)-almost everywhere. Even that conclusion does not identify two ambient currents unless this trace measure determines the potentials. For example, domination of a smooth volume measure by \(\sigma_R\) would suffice; for continuous potential differences, full support would suffice. Neither extremality nor such a determination property has been established in the residual setting.

The cohomological fact that \([R]\) spans a ray is not current extremality. In particular, uniqueness of the positive currents on the expanding and contracting eigenrays does not supply the missing assertion for their mixed product.

## Quantitative energy near the face

The same integration-by-parts argument controls almost-positive representatives.

**Proposition.** Suppose \(P\) has bounded potentials, \([P]\in W\), and
\[
Q=P+dd^c\varphi\ge-\varepsilon\omega,
\qquad -C\le\varphi\le0.
\tag{22}
\]
Then
\[
\int_Xd\varphi\wedge d^c\varphi\wedge R
\le C\varepsilon M_\omega.
\tag{23}
\]

**Proof.** The current \(Q+\varepsilon\omega\) is positive with bounded local potentials, and its product with \(R\) has total mass
\[
\int_X(Q+\varepsilon\omega)\wedge R
=\varepsilon M_\omega.
\]
Since \(P\wedge R=0\), equation (5) gives
\[
\begin{aligned}
\int_Xd\varphi\wedge d^c\varphi\wedge R
&=-\int_X\varphi(Q+\varepsilon\omega)\wedge R
  +\varepsilon\int_X\varphi\,\omega\wedge R\\
&\le C\varepsilon M_\omega.
\end{aligned}
\tag{24}
\]
All potentials involved in this integration by parts are bounded. \(\square\)

For a uniform family of graphs \(\iota_a:\Delta\to U\) representing (13), fix \(0<r<1\). The disk Poincaré inequality and disintegration of the bounded-potential Dirichlet energy imply
\[
\int\left[
\int_{\Delta_r}
\left|\varphi\circ\iota_a-
\operatorname{av}_{\Delta_r}(\varphi\circ\iota_a)\right|^2dA
\right]d\nu(a)
\le C_r C\varepsilon M_\omega.
\tag{25}
\]
The average and \(dA\) use the fixed disk parameter. This is an averaged \(L^2\) variation estimate; it is not a supremum norm or pointwise oscillation estimate on disks. For a prescribed sequence with uniformly bounded \(C\) and summable \(\varepsilon\), Tonelli's theorem makes these plaque variances tend to zero almost everywhere.

For the Ricci-flat metrics already constructed in the classes \(D_0+\varepsilon[\omega]\), write
\[
\omega_\varepsilon=P_0+\varepsilon\omega+dd^c\psi_\varepsilon.
\tag{26}
\]
The uniform potential theorem in [quotient-null-foliation.md](quotient-null-foliation.md#uniform-potential-in-the-collapsing-ricci-flat-family), together with boundedness of the reference potential of \(P_0\), gives a uniform bound for \(\operatorname{osc}\psi_\varepsilon\). Subtract a constant to put these differences in \([-C,0]\). Taking \(Q=\omega_\varepsilon-\varepsilon\omega\) in (23) yields
\[
\int_Xd\psi_\varepsilon\wedge d^c\psi_\varepsilon\wedge R
=O(\varepsilon).
\tag{27}
\]
Thus the Ricci-flat potentials become constant along the measured disks in the averaged sense (25), with an explicit energy rate.

## Remaining interior rigidity

The current calculations prove that all residual null metrics have the same tangential behavior on the woven disks. Their remaining freedom is encoded by transverse potential values, and those values split the global curve current through (18). The Ricci-flat estimate controls approach to this transverse regime.

A proof of ambient uniqueness would still have to eliminate the decomposition (21), or establish a different mechanism controlling these transverse values and any portion of the ambient manifold invisible to the current. Boundary Green-current uniqueness, the absence of effective null divisors, and vanishing Lelong numbers do not by themselves establish either missing assertion. The averaging result in [quotient-null-interior-average.md](quotient-null-interior-average.md) and the non-elementary construction in [quotient-null-markov.md](quotient-null-markov.md) provide canonical currents and contraction of averaged potentials; they do not assert that the full positive-current fiber is a singleton.
