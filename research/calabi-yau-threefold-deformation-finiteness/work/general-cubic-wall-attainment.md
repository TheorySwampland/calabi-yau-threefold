# Cubic Hodge bound for divergent wall energy

Date: 2026-10-23.

Status: new geometric bounds and a restriction on the entire accumulation face, derived from the established actual-wall identities and local chamber theorem. Independent mathematical review remains pending. The unrestricted deformation-finiteness problem remains unresolved.

Subsequent update: the [finite-energy cubic construction](general-finite-energy-wall-selection.md) has integral cubic and Chern transport, all line-bundle Riemann–Roch congruences, full Hodge signature along its approaching sector, and finite second energy, but its zero Chern infimum is unattained. It is a formal model without global effective or nef chamber geometry. Thus the finite-energy branch needs further geometric input beyond these numerical constraints.

Follow-up: [divisorial reduction at divergent energy](general-divergent-face-reduction.md) extends the supporting normal to the entire pseudoeffective cone. When the actual second wall moment diverges and the birational group is finite, a finite crepant program contracts every actual prime in the contact face, leaving an entirely movable face with no nonzero actually effective class. Zero Chern infimum additionally makes the limiting form descend. The result does not force attainment or reduce the remaining face to a single ray.

## Result

Fix a smooth strict projective Calabi–Yau threefold \(Z\), an integral ample class \(H\), and a nonzero nonbig class \(D\in\overline{\operatorname{Mov}}(Z)\). For its actual negative walls set

\[
a_\beta=-D\beta>0,\qquad h_\beta=H\beta>0,
\qquad
M_H(D)=\sum_{\beta\in J_D}W_\beta a_\beta h_\beta^2.
\tag{1}
\]

The full ambient Hodge index theorem constrains this energy more strongly than concavity of a single volume function.

**Theorem.** Suppose \(M_H(D)=\infty\). The finite-energy subspace

\[
E_D=\left\{U\in N^1(Z)_{\mathbb R}:
\sum_{\beta\in J_D}W_\beta a_\beta(U\beta)^2<\infty\right\}
\tag{2}
\]

is a hyperplane containing \(D\). For every \(U\in E_D\),

\[
\boxed{
\sum_{\beta\in J_D}W_\beta(-D\beta)(U\beta)^2
\le -D_ZU^2.}
\tag{3}
\]

The limiting corrected quadratic form on \(E_D\) is negative semidefinite, with \(D\) in its radical. The hyperplane and that form are invariant under every finite change of smooth marked model.

Moreover, \(E_D\) supports the common closed movable cone. Its exposed face

\[
F_D=E_D\cap\overline{\operatorname{Mov}}(Z)
\tag{4}
\]

contains no big class. If \(\operatorname{Bir}(Z)\) is finite, then

\[
\boxed{F_D\cap\operatorname{Eff}(Z)=\{0\},}
\tag{5}
\]

where \(\operatorname{Eff}\) means the unclosed cone of actually effective real divisor classes. In particular the whole face \(F_D\), not just the selected class \(D\), has no nonzero rational movable point.

Thus divergent wall energy can occur in only one curve direction. Under finite birational group, its entire contact face must be noneffective. The theorem supplies no bound for the remaining energy in that one direction and does not address an infinite wall set with finite full energy, such as the numerical possibility isolated by the preceding [rank-four lattice model](general-zero-envelope-attainment.md#a-higher-rank-lattice-obstruction).

## The intersection form along the chamber path

Use the primitive effective seed orientations and positive cubic weights from [the actual-wall theorem](general-chern-chamber-selection.md#an-envelope-from-actual-flop-lines). For a positive generic \(t\), the big movable class

\[
L_t=D+tH
\]

is ample on a smooth marked model \(X_t\). The model's intersection form, transported to the common divisor space, is

\[
Q_t(U,V)=L_{t,Z}UV+S_t(U,V),
\tag{6}
\]

\[
S_t(U,V)=\sum_{a_\beta>th_\beta}
W_\beta(a_\beta-th_\beta)(U\beta)(V\beta).
\tag{7}
\]

Formula (6) is the polarization of the established cubic flop transformation. The correction is positive semidefinite. Each \(S_t\) is a finite sum, and the matrices increase in positive-semidefinite order as \(t\downarrow0\).

Hodge index on the smooth projective model \(X_t\) gives signature \((1,\rho(Z)-1)\) for \(Q_t\). Only its assertion that there are at most one positive direction will be used. The forms and their one-sided limits at the locally finite positive wall parameters preserve that assertion.

Choose a Euclidean norm on the finite-dimensional divisor space. The seed forms \(L_{t,Z}UV\) have uniformly bounded operator norm for \(0<t\le t_0\), say by \(C_0\). If \(S_t\) had two eigenvalues greater than \(C_0\), their two-dimensional eigenspace would be positive definite for \(Q_t\), contradicting Hodge index. Therefore

\[
\lambda_2(S_t)\le C_0,
\tag{8}
\]

where eigenvalues are in decreasing order. Every eigenvalue except possibly the largest is uniformly bounded.

## The finite-energy hyperplane

The set in (2) is a vector subspace: the inequality \((x+y)^2\le2x^2+2y^2\) handles addition. Since the seed wall orientations are effective and \(H\) is ample, the classes \(\beta/h_\beta\) lie in a compact slice of the seed's closed curve cone. Consequently finite \(M_H(D)\) is equivalent to convergence of the entire matrix series in (2). Under the standing divergent hypothesis, \(H\notin E_D\), and the largest eigenvalue of \(S_t\) tends to infinity.

Choose unit top eigenvectors \(u_{t_j}\) along a sequence \(t_j\downarrow0\), and pass to a convergent subsequence with limit \(u\). For \(U\perp u\), choose \(U_j\perp u_{t_j}\) with \(U_j\to U\). For a fixed \(s>0\) and all large \(j\), monotonicity and (8) give

\[
S_s(U_j,U_j)\le S_{t_j}(U_j,U_j)
\le C_0\lVert U_j\rVert^2.
\]

Let \(j\to\infty\), and then \(s\downarrow0\). This proves \(u^\perp\subseteq E_D\). Since \(H\notin E_D\), equality holds. Thus \(E_D\) is exactly a hyperplane, and its normal line is independent of the chosen subsequence.

The nonbig volume identity gives

\[
D_Z^3+\sum_{\beta\in J_D}W_\beta a_\beta^3=0.
\tag{9}
\]

Because \(D\beta=-a_\beta\), this convergent series puts \(D\) in \(E_D\).

## The transverse cubic budget

On \(E_D\), Cauchy–Schwarz makes the following bilinear series convergent:

\[
Q_E(U,V)=D_ZUV+
\sum_{\beta\in J_D}W_\beta a_\beta(U\beta)(V\beta).
\tag{10}
\]

It is the limit of \(Q_t|_{E_D}\). We claim it is negative semidefinite.

Choose \(U\in E_D\) and \(V\notin E_D\). Then \(S_t(V,V)\to\infty\), while

\[
\frac{S_t(U,V)}{\sqrt{S_t(V,V)}}\longrightarrow0.
\tag{11}
\]

To prove (11), split off any finite set of walls. Its cross contribution divided by the denominator tends to zero. Cauchy–Schwarz bounds the remaining quotient by the square root of the tail of the convergent \(U\)-energy. That tail can be made arbitrarily small before taking the limit.

If \(Q_E(U,U)>0\), the determinant of \(Q_t\) on \(\operatorname{span}(U,V)\), divided by \(S_t(V,V)\), tends to \(Q_E(U,U)>0\). Both diagonal entries are eventually positive. This would give two positive directions for \(Q_t\), contrary to Hodge index. Therefore \(Q_E\le0\), proving (3).

Equation (9) says \(Q_E(D,D)=0\). A null vector of a negative-semidefinite form is in its radical, so

\[
Q_E(D,U)=0\qquad(U\in E_D).
\tag{12}
\]

The convergent first wall moment also defines a functional on the whole divisor space,

\[
\ell_D(U)=D_Z^2U-
\sum_{\beta\in J_D}W_\beta a_\beta^2(U\beta).
\tag{13}
\]

Absolute convergence follows from \(|U\beta|\le C_Uh_\beta\) and the first-moment estimate. By (12), \(\ell_D\) annihilates \(E_D\). When it is nonzero, its line is therefore the unique divergent covariance direction. It can vanish identically; numerical dimension cannot be inferred from the hyperplane alone.

## A canonical limiting curve direction

Normalize the normal functional of \(E_D\) by \(\xi_D(H)=1\). The bounded lower eigenvalues and uniqueness of the normal line imply

\[
\frac{S_t}{S_t(H,H)}\longrightarrow\xi_D\otimes\xi_D.
\tag{14}
\]

In particular,

\[
\frac{S_t(H,-)}{S_t(H,H)}\longrightarrow\xi_D.
\tag{15}
\]

The left side is a positive weighted average of effective curve vectors \(\beta/h_\beta\). Hence \(\xi_D\) lies in the closed curve cone of the seed. Later we will also show that it is nonnegative on the entire common movable cone.

This concentration is weighted by the cubic wall energy. It does not imply that every individual large wall vector approaches \(\xi_D\), or that the differently weighted Chern sums have the same normalized limit. Arbitrarily small energy contributions can remain outside the main direction.

## Invariance under a seed change

A finite flop path changes only finitely many effective wall orientations. Removing or adding finitely many quadratic summands does not change the finite-energy subspace \(E_D\).

The form \(Q_E\) itself is unchanged. For one wall \(\beta\) with cubic weight \(W\), the seed form changes by

\[
D_{Z'}UV=D_ZUV-W(D\beta)(U\beta)(V\beta).
\tag{16}
\]

If \(D\beta<0\), the old energy sum contains exactly the compensating term \(-W(D\beta)(U\beta)(V\beta)\), and the new orientation removes it. If \(D\beta>0\), the opposite orientation adds the term that compensates (16). If \(D\beta=0\), both corrections vanish. Iteration proves invariance under every finite seed change.

This allows the cubic budget to be used on a model selected by a second divisor, rather than only on the original seed.

## Every controlled class in the hyperplane stops the path

Suppose that \(U\ne0\) belongs to \(E_D\cap\overline{\operatorname{Mov}}(Z)\), and that a finite flop path makes \(U\) nef on a smooth model \(Y\). Use that model as seed. Since \(D_Y\) is pseudoeffective and \(U_Y\) is nef,

\[
D_YU_Y^2\ge0.
\]

Invariance and (3) now give

\[
0\le D_YU_Y^2
\le D_YU_Y^2+
\sum_{\beta\in J_{D,Y}}W_\beta(-D_Y\beta)(U_Y\beta)^2
\le0.
\tag{17}
\]

All terms are nonnegative. Therefore every negative \(D_Y\)-wall satisfies

\[
U_Y\beta=0.
\tag{18}
\]

For a new ample seed class \(H_Y\), the chambers of \(D_Y+tH_Y\) are obtained by crossing finite subsets of these walls. They are all \(U_Y\)-trivial flops, so \(U\) remains nef on every resulting model. Equivalently, the actual-wall nefness criterion shows that changing these zero-pairing orientations cannot create a negative wall for \(U\).

The infinite wall set gives infinitely many distinct marked ample chambers, all having \(U\) in their nef closures. Every neighborhood of \(U\) meets each of their ample interiors. Thus any local chamber-finiteness theorem at \(U\) contradicts the divergent-energy hypothesis.

## The exposed face

If \(U\) is big movable, finite big-class descent makes it nef, and local chamber finiteness inside the big cone applies without any group assumption. The preceding argument therefore proves

\[
E_D\cap\overline{\operatorname{Mov}}(Z)\cap\operatorname{Big}(Z)
=\varnothing.
\tag{19}
\]

No strict-positivity assertion about \(D_YU_Y^2\) is needed; (17) and local chamber finiteness suffice.

The movable cone is full-dimensional and convex, and its interior consists of big movable classes. The hyperplane \(E_D\) contains the nonzero movable class \(D\) and misses that interior by (19). It is therefore a supporting hyperplane. The normalization \(\xi_D(H)=1\) selects the supporting orientation, proving

\[
\xi_D\in\overline{\operatorname{Mov}}(Z)^\vee,
\qquad
F_D=\overline{\operatorname{Mov}}(Z)\cap\xi_D^\perp.
\tag{20}
\]

Now assume \(\operatorname{Bir}(Z)\) is finite. A nonzero rational movable \(U\in F_D\) reaches a nef model by the accepted rational descent theorem; accepted numerical semiampleness supplies its contraction. The [local fibration theorem](general-chern-chamber-selection.md#result) gives local chamber finiteness at \(U\). Equation (18) contradicts that finiteness.

The same reasoning covers actually real-effective movable \(U\). The [real-effective descent and abundance argument](general-wall-attainment.md#actual-real-effectivity) makes it real semiample on a smooth nef model. If it is big, (19) already excludes it. Otherwise its contraction has positive-dimensional base of dimension at most two, and the local theorem again applies because the absolute finite birational group contains the relevant fibrewise subgroup. This proves (5).

The new conclusion concerns every class in the exposed face \(F_D\). The prior local results excluded \(D\) from individual controlled fibration faces; the cubic budget makes any controlled class anywhere in \(F_D\) obstruct the entire infinite path.

## The remaining energy

There are now two distinct possibilities for an unattained real movable class.

* If the full second energy is finite, the covariance limit exists on the whole divisor space. The negative-semidefinite hyperplane argument does not apply. The preceding rank-four lattice model shows that Chern integrality and common-cone positivity alone do not eliminate this possibility; it still lacks a Calabi–Yau realization.
* If the full second energy is infinite, its divergence is confined to the canonical normal direction \(\xi_D\), while every direction in \(E_D\) satisfies the actual cubic budget (3). Under finite birational group, the entire supporting face has no nonzero actually effective class. No general mechanism has yet supplied such a class or bounded the remaining longitudinal energy.

The cubic and Chern weights cannot be identified without further input. Local flop length at most six does not give \(W_\beta\le36w_\beta\) in the global primitive lattice: if the local curve has class \(a\beta\), the established [local root-support calculation](general-high-degree-flop.md#the-local-support-condition-has-a-normalization-gap) only gives the scaled bound \(W_\beta\le36a^2w_\beta\). The new argument needs no bound on that divisibility.

On a rational two-plane, Hodge index reduces to the already used inequality \(3ff''-2(f')^2\le0\), so it does not produce an additional scalar regularity estimate there. The new transverse budget has content in higher dimension. Neither it nor the absence of effective points in \(F_D\) proves the first mixed moment finite, forces the critical volume upper bound, or identifies an unattained infimum with a Chern-zero class on one fixed model. Those remain the required geometric steps toward model finiteness.
