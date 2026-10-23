# Rational displacement in a radical face

Date: 2026-10-23.

Status: a new finite-wall-support theorem for rational directions in the radical movable face, a rational-direction dimension bound, a unique linear movable lift in the one-divisor canonical reduction, and transfer of zero first volume slope through that lift. These results do not prove attainment or deformation finiteness. Independent mathematical review remains pending.

Subsequent update: [the single movable-ray theorem](general-movable-lift-attainment.md) proves that the whole radical movable face is \(\mathbb R_{\ge0}D\), with no rational-rank assumption. This removes the one-exceptional-prime restriction from uniqueness of movable lifts. A common-resolution argument transfers zero first volume slope through the full finite divisorial reduction; target nef attainment remains open.

## Result

Retain the smooth source-side setup of [the global cone theorem](general-global-chamber-selection.md). Let \(0\ne D\) be nonbig and closed movable, with finite full second negative-wall energy and

\[
\operatorname{vol}(D+tH)=o(t).
\tag{1}
\]

Let \(B=B_D\) be the canonical limiting bilinear form, so \(D\in\operatorname{rad}B\). Put

\[
G=\overline{\operatorname{Mov}}(X)\cap\operatorname{rad}B,
\qquad S=\operatorname{span}_{\mathbb R}G,
\tag{2}
\]

and let \(W\) be the smallest rational linear subspace containing \(D\), of dimension \(r(D)\). Write \(V_{\mathbb Q}=N^1(X)_{\mathbb Q}\) and \(\rho=\rho(X)\).

**Rational-displacement theorem.** For every \(E\in S\cap V_{\mathbb Q}\), only finitely many actual \(D\)-negative wall lines have \(E\beta\ne0\). Consequently the actual quadratic intersection form

\[
(U,V)\longmapsto E_{Y_t}U_{Y_t}V_{Y_t}
\tag{3}
\]

is independent of \(t\) on all sufficiently late smooth models \(Y_t\) selected by \(D+tH\). On those models it satisfies

\[
E_{Y_t}\,W\,N^1(Y_t)_{\mathbb R}=0.
\tag{4}
\]

In particular,

\[
\boxed{\dim_{\mathbb Q}(S\cap V_{\mathbb Q})\le\rho-r(D).}
\tag{5}
\]

No assumption that \(W\) contains an ample class is needed. If \(D\) has full rational rank, the linear span of its radical movable face contains **no nonzero rational direction**. This is stronger than saying that the cone itself has no nonzero rational point: it also excludes rational differences between two irrational points of that cone.

If the negative wall set is infinite, \(D\) does not belong to the real span of \(S\cap V_{\mathbb Q}\). Hence there is also the bound

\[
\dim_{\mathbb Q}(S\cap V_{\mathbb Q})\le\dim S-1.
\tag{6}
\]

These source-side statements do not require finite birational group. That hypothesis is used in the following application through the preceding radical-face contraction theorem.

**One-divisor canonical application.** Suppose \(\operatorname{Bir}(X)\) is finite, \(D\) has full rational rank, and [the finite radical-face reduction](general-radical-face-attainment.md) contracts exactly one prime divisor. Write its last step, after the preceding finite small modifications, as

\[
f:Y\longrightarrow T,
\tag{7}
\]

with exceptional prime \(E_0\). Let \(F_T\) be the entire descended radical face; the preceding result makes it closed movable and devoid of nonzero actually effective classes. Then every class of \(F_T\) has a **unique** closed movable lift to the source radical face. The lift is the restriction of a linear isomorphism between the real spans of the two movable faces. Moreover,

\[
P_\sigma(f^*U)=f^*U-\sigma_{E_0}(f^*U)E_0
\qquad(U\in F_T)
\tag{8}
\]

is that lift, and the exceptional coefficient \(U\mapsto\sigma_{E_0}(f^*U)\) is linear on \(F_T\). At the distinguished contact it is strictly positive. If the precontraction source \(Y\) is smooth and belongs to the marked smooth-model system, as in a reduction realized by smooth flops before this first divisorial step, then for every ample target class \(A\),

\[
\operatorname{vol}_T(D_T+tA)=o(t).
\tag{8a}
\]

This canonical conclusion uses the existing smooth wall system before the reduction. It supplies no new smooth-wall system on \(T\), and does not identify \(B_T\) with the target's second volume derivative.

## A global wall-separation budget

Use the primitive seed-positive actual wall orientations \(\beta\) and their positive weights \(w_\beta,W_\beta\). For every closed movable \(U\),

\[
\sum_{(D\beta)(U\beta)<0}
W_\beta|D\beta|(U\beta)^2
\le B_D(U,U).
\tag{9}
\]

The index set in (9) consists of walls separating \(D\) and \(U\), independently of the chosen orientation.

First make a big movable \(U\) nef on a smooth marked model \(Z\). Invariance of \(B_D\) gives

\[
B_D(U,U)=D_ZU_Z^2+
\sum_{\eta\in J_{D,Z}}W_\eta(-D_Z\eta)(U_Z\eta)^2.
\tag{10}
\]

The first term is nonnegative because \(D_Z\) is pseudoeffective and \(U_Z\) is nef. If \(D\) and \(U\) have opposite signs on a wall, its effective orientation on \(Z\) is the \(U\)-nonnegative orientation; that orientation is \(D\)-negative. Thus its summand in (10) is exactly the corresponding summand in (9).

For a general closed movable \(U\), apply the inequality to \(U+\epsilon H\). Every finite set of strictly separating walls retains its signs for small \(\epsilon\). Pass to the limit on that finite set, and then take the supremum over finite sets. This proves (9).

In particular, if \(U\in G\), then

\[
(D\beta)(U\beta)\ge0
\quad\text{for every actual wall with }D\beta\ne0.
\tag{11}
\]

Thus no actual flop wall places \(D\) and a radical movable class on opposite sides. The assertion is about the actual global wall system, not a formally assigned fan.

## Discreteness gives finite wall support

Let \(E\in S\cap V_{\mathbb Q}\). Since \(G\) is a convex cone, write

\[
E=U-V,\qquad U,V\in G.
\tag{12}
\]

For every \(\beta\in J_D\), (11) gives \(U\beta\le0\) and \(V\beta\le0\). The [actual Chern-envelope identity](general-chern-chamber-selection.md#an-envelope-from-actual-flop-lines), applied separately to these two movable classes, implies

\[
\sum_{\beta\in J_D}w_\beta(-U\beta)
\le\frac{c_2(X)U}{2},\qquad
\sum_{\beta\in J_D}w_\beta(-V\beta)
\le\frac{c_2(X)V}{2}.
\tag{13}
\]

Choose an integer \(m>0\) with \(mE\) integral. A nonzero \(E\beta\) then has absolute value at least \(1/m\). Combining (12)–(13),

\[
\begin{aligned}
\frac1m\sum_{\substack{\beta\in J_D\\E\beta\ne0}}w_\beta
&\le\sum_{\beta\in J_D}w_\beta|E\beta|\\
&\le\sum_{\beta\in J_D}w_\beta(-U\beta-V\beta)\\
&\le\frac{c_2(X)(U+V)}2.
\end{aligned}
\tag{14}
\]

Every \(w_\beta\) is a positive integer. The exceptional set

\[
\mathcal S_E=\{\beta\in J_D:E\beta\ne0\}
\tag{15}
\]

is therefore finite. The proof uses both ingredients: the global separation budget puts the two pairings on the same side, and Chern transport makes their negative parts summable. Integrality alone would not control the difference.

## Stabilization of an actual intersection form

The cubic transport formula gives, on the model selected by \(D+tH\),

\[
E_{Y_t}UV
=E_XUV-
\sum_{a_\beta>th_\beta}W_\beta(E\beta)(U\beta)(V\beta).
\tag{16}
\]

Only walls in the finite set \(\mathcal S_E\) contribute. Once \(t\) is below their positive thresholds, (16) is the fixed rational quadratic form

\[
q_E(U,V)=E_XUV-
\sum_{\beta\in\mathcal S_E}W_\beta(E\beta)(U\beta)(V\beta).
\tag{17}
\]

Because \(E\in S\subseteq\operatorname{rad}B_D\),

\[
q_E(D,V)=B_D(E,V)=0.
\tag{18}
\]

For rational \(V\), the functional \(q_E(-,V)\) is rational. A rational functional vanishing on \(D\) vanishes on its minimal rational envelope \(W\). Extending in the second variable proves (4).

Choose a rational basis \(E_1,\ldots,E_s\) of \(S\cap V_{\mathbb Q}\). A single sufficiently late model makes all their forms stabilize simultaneously. On that model fix any ample class \(A\). The Hodge form

\[
q_A(U,V)=AUV
\tag{19}
\]

is nondegenerate. Equation (4) puts the independent classes \(E_i\) in \(W^{\perp_{q_A}}\), whose dimension is \(\rho-r(D)\). This proves (5). If \(W\) additionally contains a positive vector for \(q_A\), that orthogonal subspace is negative definite, but this additional assertion is not needed for the dimension bound.

To prove (6), suppose instead that \(D\) belongs to the real span of the \(E_i\). Equation (18) on their common late model then gives \(D_Y^2V=0\) for every \(V\), hence \(D_Y^3=0\). The actual boundary-volume identity reads

\[
0=\operatorname{vol}(D)
=D_Y^3+\sum_{\eta\in J_{D,Y}}W_\eta(-D_Y\eta)^3.
\tag{20}
\]

Every summand is strictly positive. An infinite negative wall set remains infinite after a finite seed change, so (20) is impossible. Thus \(D\) is not in that rational-direction span.

## A rational radical class must keep interacting with the walls

There is a complementary consequence useful for the canonical reduction. Suppose \(D\) has full rational rank, and \(0\ne E\in\operatorname{rad}B_D\cap V_{\mathbb Q}\), without assuming \(E\in S\). Then

\[
\{\beta\in J_D:E\beta\ne0\}\text{ is infinite}.
\tag{21}
\]

Otherwise the stabilization argument (16)–(18) would again make the actual form \(E_Y(-,-)\) annihilate all of \(N^1(Y)_{\mathbb R}\). Choosing an ample \(A\) would give \(q_A(E,-)=0\), and Hodge nondegeneracy would force \(E=0\).

Thus a nonzero rational exceptional divisor in the radical cannot become invisible to the entire remaining wall path after finitely many steps. This is consistent with its failure to lie in the span of the radical movable face in the full-rank case.

## Unique movable lift after one divisorial reduction

Assume now the finite-birational-group hypotheses and exactly one exceptional prime in the preceding reduction. Move the source by the finite small modifications preceding (7), and retain the common marked divisor notation. Both full rational rank and (5) are unchanged.

The map

\[
\pi=f_*:N^1(Y)_{\mathbb R}\longrightarrow N^1(T)_{\mathbb R}
\]

has kernel \(\mathbb R[E_0]\). Let \(G_Y\) denote the source radical movable face and \(S_Y=\operatorname{span}_{\mathbb R}G_Y\). If \(S_Y\) met this kernel nontrivially, it would contain the nonzero rational direction \([E_0]\), contrary to (5) with \(r(D)=\rho\). Therefore

\[
\pi|_{S_Y}\text{ is injective}.
\tag{22}
\]

The preceding radical-face reduction proves \(\pi(G_Y)=F_T\). Hence \(\pi|_{S_Y}\) is a linear isomorphism onto \(\operatorname{span}_{\mathbb R}F_T\), and it identifies \(G_Y\) bijectively with \(F_T\).

For \(U\in F_T\), the pullback \(f^*U\) belongs to the source pseudoeffective radical face. Its divisorial Zariski decomposition has positive part in \(G_Y\), while its negative part is supported on the sole radical prime \(E_0\). Thus (8) is a closed movable lift of \(U\). Uniqueness makes it the inverse of the linear map in (22). Since \(f^*U\) is also linear in \(U\), their difference is linear, proving linearity of the coefficient in (8).

For the distinguished class,

\[
D_Y=f^*D_T-mE_0,
\qquad m=\sigma_{E_0}(f^*D_T)>0.
\tag{23}
\]

The nonnegativity follows from the Zariski decomposition. If \(m=0\), then \(D_Y\) belongs to the proper rational subspace \(f^*N^1(T)_{\mathbb R}\), contradicting full rational rank. Thus a vanishing theorem for this exceptional asymptotic multiplicity would exclude this entire one-prime, full-rank stratum; it is not a consequence of the radical condition alone.

## Zero first volume slope on the target

Assume the smooth-source hypothesis stated for (8a). The finite-energy expansion on \(Y\), together with \(D_Y\in\operatorname{rad}B_D\), gives

\[
\langle D_Y^2\rangle=0.
\tag{24}
\]

More explicitly, the derivative of volume at each big movable \(D_Y+sH_Y\) is computed by the nef cubic on its selected smooth model. Those curve functionals tend to \(B_D(D_Y,-)=0\). The boundary positive product is defined by exactly this inward limit, so (24) concerns the positive product, rather than an ordinary self-intersection on the seed.

Equation (23) and uniqueness give \(P_\sigma(f^*D_T)=D_Y\). Removal of the negative part preserves positive intersection products, including at pseudoeffective boundary classes, by [Lehmann, Proposition 4.13](https://arxiv.org/pdf/1103.0440#page=16). Therefore

\[
\langle(f^*D_T)^2\rangle
=\langle P_\sigma(f^*D_T)^2\rangle
=\langle D_Y^2\rangle=0.
\tag{25}
\]

Fix an ample target class \(A\). The pullback \(f^*A\) is big and nef on the smooth source. The boundary-limit definition permits any big perturbing class, by [Boucksom–Favre–Jonsson, Definition 2.10](https://arxiv.org/pdf/math/0608260#page=14). Thus

\[
\langle(f^*D_T+t f^*A)^2\rangle\longrightarrow0.
\tag{26}
\]

Birational invariance of volume identifies the function in (8a) with

\[
g(t)=\operatorname{vol}_Y(f^*D_T+t f^*A).
\]

For \(t>0\) its argument is big. The derivative formula in [Boucksom–Favre–Jonsson, Theorem A](https://arxiv.org/pdf/math/0608260#page=2) gives

\[
g'(t)=3\langle(f^*D_T+t f^*A)^2\rangle\cdot f^*A\longrightarrow0.
\tag{27}
\]

The contact is nonbig, so \(g(0)=0\). Integrating (27), or bounding its absolute value uniformly for sufficiently small positive \(t\), proves \(g(t)=o(t)\). This establishes (8a) without an estimate for the transverse derivative of the exceptional asymptotic multiplicity. The proof uses the boundary positive product and the volume derivative directly; it does not infer a power-law estimate from a numerical-dimension label.

## What remains unproved

The new bound controls rational directions in the linear span of the source face, rather than only its rational points. In the one-prime full-rank reduction it also removes ambiguity in the movable lift and forces a linear exceptional coefficient on the entire target face.

Linearity along that face does not control the transverse behavior of

\[
\sigma_{E_0}\bigl(f^*(D_T+tA)\bigr)
\]

for an ample target class \(A\). The positive-product argument nevertheless transfers zero first slope under the stated smooth-source hypothesis. It gives neither \(O(t^2)\) target volume growth nor identification of \(B_T\) with the target's volume Hessian. Rationality of the linear lift and production of an effective class in the target face also remain unproved. In particular, (23) prevents replacing the movable lift by ordinary pullback.

The implication from zero Chern infimum to zero first volume slope remains open in the nonattained finite-birational-group stratum. Chern vanishing alone cannot imply it: the already established [Klein example](general-chern-null-boundary.md) contains nef Chern-zero classes of numerical dimension two, with a positive linear term in their inward volume. The distinction between that attained situation and the nonattained stratum is essential; no additional example or formal model is introduced here.
