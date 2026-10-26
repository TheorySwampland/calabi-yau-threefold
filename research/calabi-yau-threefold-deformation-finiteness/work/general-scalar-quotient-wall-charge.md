# A fixed wall charge on a scalar quotient target

Date: 2026-10-27. Status: a positive relative orbifold Chern charge for a genuine small wall issuing from a threefold with isolated scalar quotient singularities; a fixed extremal wall gives a denominator-independent lower bound when its negative curve degree stays bounded away from zero. A sharp DVR lattice estimate is also recorded. The result does not assert orbifold monotonicity from an arbitrary later target or supply the missing global budget comparison for every real limiting history. These deductions await independent mathematical review.

## Result

Consider projective small crepant contractions
\[
g:Y\longrightarrow Z,
\qquad
g^+:Y^+\longrightarrow Z
\tag{SW1}
\]
giving a nontrivial directed flop between normal projective \(\mathbb Q\)-factorial threefolds with Cartier trivial canonical divisor. Assume \(Y\) has only smooth points and isolated scalar \(\frac13(1,1,1)\) quotient points, and \(Y^+\) is canonical. Let \(D,D^+\) correspond, with \(-D\) relatively ample for \(g\) and \(D^+\) relatively ample for \(g^+\).

Put
\[
\mathcal W_Y=\operatorname{Sym}^{[3]}\Omega_Y^{[1]},
\qquad
\mathcal W_{Y^+}=\operatorname{Sym}^{[3]}\Omega_{Y^+}^{[1]},
\tag{SW2}
\]
using the common canonical-volume trivialization. The first sheaf is an actual rank-ten vector bundle. The second is viewed as an orbifold vector bundle on the quotient locus, which contains the complement of a set of codimension at least three. Both have trivial orbifold determinant, and
\[
-\widehat{\operatorname{ch}}_2(\mathcal W_V)
=15\widehat c_2(V)
\quad (V=Y,Y^+).
\tag{SW3}
\]
For the old actual bundle, its orbifold and ordinary Chern characters agree in codimension two.

Define the relative wall functional
\[
\varepsilon(D)=
-\operatorname{ch}_2(\mathcal W_Y)D
+\widehat{\operatorname{ch}}_2(\mathcal W_{Y^+})D^+.
\tag{SW4}
\]
Then
\[
\boxed{
\varepsilon(D)
=15\left(\widehat c_2(Y)D-
\widehat c_2(Y^+)D^+\right)>0.
}
\tag{SW5}
\]
More precisely, if \(C_i^+\) are the reduced irreducible new exceptional curves, there are fixed numbers
\[
q_i\in\frac1{|G_i|}\mathbb Z_{\ge0},
\qquad \text{not all }q_i=0,
\tag{SW6}
\]
such that
\[
\boxed{\varepsilon(D)=\sum_iq_i(D^+C_i^+).}
\tag{SW7}
\]
Here \(G_i\subset\mathrm{SL}_2(\mathbb C)\) is the generic transverse Du Val group along \(C_i^+\), and \(|G_i|=1\) when \(Y^+\) is smooth there. Thus a nonzero local coefficient is at least \(1/|G_i|\). The coefficients concern the fixed birational wall and do not depend on the denominator of \(D\).

## The relative orbifold surface charge

The convention for \(\widehat{\operatorname{ch}}_2\) is the usual untwisted orbifold Chern character: on a finite smooth quotient chart of degree \(N\), integration of its pullback is divided by \(N\). It is not a stringy Chern character or an orbifold Riemann–Roch expression with twisted-sector corrections. Restriction to a general complete-intersection surface computes its intersection with the corresponding divisor class. The finite-cover construction and surface restriction of these classes are recalled, for example, in [Gachet, *Positivity of the cotangent sheaf of singular Calabi–Yau varieties*, Section 2.3](https://cecilegachet.github.io/articles/c2-singchern.pdf#page=8).

Choose a general surface
\[
S^+\in|mD^++(g^+)^*H|
\tag{SW8}
\]
for sufficiently divisible \(m\) and sufficiently positive \(H\) on \(Z\). It avoids the finitely many nonquotient points and all other special points on the new exceptional curves. Away from its finite intersections with those curves it lies in the common isomorphism locus and is smooth. At an intersection with a generically singular curve, it has the transverse Du Val quotient singularity. Its old strict transform \(S\) is integral and contains every old contracted curve, since
\[
SC=mDC<0.
\tag{SW9}
\]
No normality assertion about \(S\) is required.

At a point \(x\in S^+\cap C_i^+\), take the smooth uniformizing chart
\[
u:(\mathbb A^2,0)\longrightarrow(S^+,x),
\qquad \deg u=|G_i|.
\tag{SW10}
\]
Here and below an analytic bidisc may replace \(\mathbb A^2\). Resolve the rational map from this chart to \(Y\) by point blow-ups:
\[
\pi_x:T_x\longrightarrow\mathbb A^2,
\qquad h_x:T_x\longrightarrow Y.
\tag{SW11}
\]
Because \(\mathcal W_Y\) is locally free, \(B_x=h_x^*\mathcal W_Y\) is a vector bundle. The orbifold pullback of \(\mathcal W_{Y^+}\) to the smooth chart is another vector bundle \(V_x\), trivial after shrinking. The two agree canonically off the exceptional curves of \(\pi_x\), as rational symmetric differentials. Their determinants agree under this identification.

The [surface-chain charge theorem](general-reflexive-flop-discriminant.md#a-chain-of-surface-blow-ups) therefore gives an integer
\[
e_x:=\deg\left(
-\operatorname{ch}_2(B_x)+
\pi_x^*\operatorname{ch}_2(V_x)
\right)\in\mathbb Z_{\ge0}.
\tag{SW12}
\]
The integrality follows from the trivial relative determinant: the relative negative second Chern character is the integral relative second Chern class. All intermediate width and height contributions in the point-blow-up chain are retained. Moreover,
\[
e_x=0\quad\Longrightarrow\quad
B_x\simeq\pi_x^*V_x
\tag{SW13}
\]
by the equality case; an exceptional line-bundle twist has zero determinant and hence vanishes on this point-blow-up chain.

The relative orbifold charge at \(x\) is, by definition,
\[
q_x=\frac{e_x}{|G_i|}.
\tag{SW14}
\]
This agrees with the local contribution to the ordinary old minus orbifold new Chern number. To check compatibility, start from any resolution of the surface graph over \((S^+,x)\), take the normalized fiber product with the uniformizing chart, and resolve it. The new surface maps generically with degree \(|G_i|\) to the old graph resolution. Operational projection for the pulled-back old vector bundle multiplies its relative Chern number by \(|G_i|\), while the defining quotient-chart convention does the same for the new orbifold bundle. Further point blow-ups change neither number. Thus (SW14) is independent of the graph resolution and of a refinement of the uniformizing chart.

At the generic point of each \(C_i^+\), this relative charge is constant on a nonempty open subset. One may compute it over the function field of the curve; the finite lengths in the surface-chain calculation specialize to those same lengths on an open set. Monodromy of the Du Val diagram does not change this numerical charge. Denote the generic value by \(q_i\). A sufficiently general \(S^+\) meets only those open subsets.

The global difference of the two surface Chern numbers is the sum of these local charges, since the sheaves agree away from the exceptional locus. The number of intersections with \(C_i^+\) is
\[
S^+C_i^+=mD^+C_i^+.
\]
Operational projection on the old side, the orbifold restriction formula on the new side, and cancellation of the divisor pulled back from \(Z\) therefore give
\[
m\varepsilon(D)
=\sum_{x\in S^+\cap\operatorname{Exc}(g^+)}q_x
=m\sum_iq_i(D^+C_i^+).
\tag{SW15}
\]
This proves (SW6)–(SW7) except for strictness.

## Why the canonical wall charge cannot vanish

Suppose every \(q_i\) vanishes. Equation (SW13) makes the pulled-back old bundle trivial on every exceptional curve of every covered surface graph. Because (SW9) puts every old contracted curve in the strict surface, each such curve is covered by one of these exceptional rational curves. Pullback to a finite \(\mathbb P^1\)-cover then makes its normalized bundle restriction trivial. As in the [zero-wall descent argument](general-reflexive-zero-wall-descent.md#from-surface-equality-to-numerical-flatness), the splitting degrees on the normalization are all zero. Thus \(\mathcal W_Y\) and its dual are \(g\)-nef.

The common target \(Z\) is klt. The [Greb–Kebekus–Peternell–Taji bundle-descent theorem](https://arxiv.org/pdf/1711.08159#page=14) supplies a vector bundle \(\mathcal W_Z\) with
\[
\mathcal W_Y\simeq g^*\mathcal W_Z.
\tag{SW16}
\]
Away from the finite contraction points, \(g\) is an isomorphism and this bundle agrees with \(\operatorname{Sym}^{[3]}\Omega_Z^{[1]}\). Reflexive uniqueness identifies them everywhere. The canonical divisor of \(Z\) is Cartier and trivial: the common volume form gives a trivial reflexive canonical sheaf across the complement of codimension at least two.

The [scalar-cotangent criterion](general-scalar-cotangent-quotient.md) now says that \(Z\) has only isolated scalar \(\frac13(1,1,1)\) quotient points or smooth points. In particular \(Z\) is \(\mathbb Q\)-factorial. But a nontrivial projective small birational morphism onto a normal \(\mathbb Q\)-factorial target is impossible: a relatively ample Cartier divisor upstairs is the pullback of its \(\mathbb Q\)-Cartier pushforward, since their difference would have to be supported on exceptional divisors. It would have degree zero on every contracted curve, a contradiction.

Thus some \(q_i>0\). Relative ampleness makes every \(D^+C_i^+\) positive, proving (SW5).

This argument concerns a small contraction of the canonical target \(Y\) itself. It does not assign positive cost to an arbitrary first smooth flop on a crepant resolution of \(Y\); such a smooth step can have zero cost and can be reversed by the subsequent exceptional-divisor program.

## A fixed negative margin

Assume now that the fixed wall has relative Picard number one. Fix an old contracted curve \(C\) and a corresponding rational directed class \(A,A^+\), and set
\[
\lambda_g=
\frac{\varepsilon(A)}{-AC}>0.
\tag{SW17}
\]
Both the relative Chern difference and the curve degree vanish on classes pulled back from \(Z\). The relative divisor space is one-dimensional, so for every real directed class \(D\),
\[
\boxed{\varepsilon(D)=\lambda_g(-DC).}
\tag{SW18}
\]
In particular,
\[
DC\le-\eta<0
\quad\Longrightarrow\quad
\varepsilon(D)\ge\lambda_g\eta>0.
\tag{SW19}
\]
The constant depends on the fixed geometric contraction but is independent of the denominator of \(D\). This suffices for any rational approximation whose members can all be started with this same canonical-target wall and whose global budget pays its full relative orbifold decrement.

Formula (SW7) gives explicit quantization of the fixed-wall constant. If \(A^+\) is Cartier and directed, then each \(A^+C_i^+\) is a positive integer. Writing \(M_g=\max_i|G_i|\), one has
\[
\varepsilon(A)\ge\frac1{M_g},
\qquad
\lambda_g\ge\frac1{M_g(-AC)}.
\tag{SW20}
\]
This is a bound for the fixed wall. It does not claim that the group orders, degree ratios, or the resulting constants are uniform over all possible later targets.

## A sharp lattice defect

There is a separate sharp numerical form of the DVR step in [canonical cotangent rigidity](general-scalar-cotangent-rigidity.md#rigidity-of-the-canonical-cotangent-lattice). Let a graph divisor dominate a product of two curves whose generic points are smooth on the two models. With the common canonical volume, let the relative cotangent elementary divisors be
\[
\lambda_1,\lambda_2,\lambda_3\in\mathbb Z,
\qquad \lambda_1+\lambda_2+\lambda_3=0.
\tag{SW21}
\]
They are nonzero, since equality of cotangent lattices would make the two differential images on the graph divisor equal, contradicting the rank-two differential of its generically finite map to the product of curves.

The ten elementary divisors \(\mu\) of the normalized symmetric cube are
\[
3\lambda_1,\ 3\lambda_2,\ 3\lambda_3,
\quad \lambda_i-\lambda_j\ (i\ne j),
\quad0.
\tag{SW22}
\]
Their sum is zero. Hence the two one-sided lattice colengths are equal and satisfy
\[
\begin{aligned}
\ell\bigl(M/(M\cap N)\bigr)
&=\ell\bigl(N/(M\cap N)\bigr)\\
&=\frac12\sum_\mu|\mu|\\
&=\frac32\sum_{i=1}^3|\lambda_i|
+2\bigl(\max_i\lambda_i-\min_i\lambda_i\bigr)\\
&\boxed{\ge7.}
\end{aligned}
\tag{SW23}
\]
Also,
\[
\boxed{\sum_\mu\mu^2
=15\sum_{i=1}^3\lambda_i^2\ge30.}
\tag{SW24}
\]
Both minima are attained exactly by a permutation of \((-1,0,1)\). Indeed, a nonzero integral triple of sum zero has absolute-value sum at least two and range at least two; equality forces that triple. The formulas in (SW23)–(SW24) follow by using \(2\lambda_i+\lambda_j=\lambda_i-\lambda_k\).

The ordinary Atiyah flop realizes the minimum. On its common blow-up, in coordinates \((r,s,t)\), the two cotangent lattices are
\[
\langle dt,dr,r\,ds\rangle,
\qquad
\langle r\,dt,dr,ds\rangle,
\]
with relative exponents \((1,0,-1)\).

This integer gap alone cannot replace (SW19). For that same fixed ordinary flop, take directed real classes with \(P_tC=-t\). The canonical symmetric-cotangent cost is \(30t\), which tends to zero although both lattice colengths remain seven. Thus vanishing class-weighted charge does not imply eventual canonical lattice equality on a fixed surface without a lower bound for the relevant curve weight.

## The remaining global comparison

The fixed-wall theorem proves a genuine quantitative bridge once a single canonical-target contraction with \(DC<0\) is available. To apply it to rational classes \(D_n\to D\) with \(\widehat c_2(Y)D_n\to0\), two additional facts must be established:

* The same contraction can be used for all sufficiently large \(n\), with \(-D_nC\) bounded below by a positive constant.
* The remaining contribution on \(Y^+\), or the rest of the chosen complete history, is nonnegative in a way that pays the full decrement in (SW5).

The second point cannot be inferred by simply iterating this note: \(Y^+\) may have codimension-two Du Val singularities, and its canonical rank-ten sheaf need not be an actual vector bundle. The proof above uses actual local freeness on the source when pulling the bundle to the covered graph surface. It supplies no unproved general orbifold transport theorem from an arbitrary later source.

Nor does rational integrality alone remove these requirements. A test surface built from a multiple clearing the denominator of \(D_n\) has an integer charge, but division by that growing multiple can make the corresponding class-weighted charge tend to zero. The fixed negative margin in (SW19), not that integrality by itself, is the relevant quantitative input.

The subsequent [real first-wall theorem](general-real-scalar-quotient-selection.md) settles the first requirement: every nonnef real closed movable class has a fixed small negative extremal contraction selected at a big nef threshold. Combined with the completed [all-quotient positivity theorem](general-canonical-escape-cost.md), it excludes every selected target having only quotient singularities. Any remaining scalar equality failure would produce a rational big movable class with negative orbifold Chern degree on one adjacent target containing an isolated nonquotient point. The [explicit canonical flop](general-scalar-flop-nonquotient-example.md) shows that appearance of such a point is locally possible, with exact fixed-wall coefficient \(\lambda_g=90\); it supplies no compact Chern-zero counterexample.
