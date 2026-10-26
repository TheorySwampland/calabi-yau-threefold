# Boundary rationality from a big-divisor denominator

Date: 2026-10-27. Status: new independent repair of the qualitative canonical-boundary argument, pending separate mathematical review. Finite programs for big divisors and the recorded Cartier-index bound give a common interior denominator. An elementary lattice-convexity lemma then gives the boundary denominator without the disputed prime Chern floor. Under the accepted numerical-semiampleness input, this restores rational nonvanishing and existence of a finite canonical divisor program. It does not restore the Chern-based bound on its length.

## Result

Let $Y$ be a projective $\mathbf Q$-factorial canonical threefold with $K_Y\sim0$, and let

$$
h:X\longrightarrow Y
\tag{1}
$$

be a projective crepant resolution with $X$ a smooth strict projective Calabi–Yau threefold. Put $\rho=\rho(X)$ and retain the common Cartier-index multiplier from [the canonical index argument](canonical-boundary-rationality.md#one-common-cartier-multiplier):

$$
C_\rho=6^{2^{\rho-1}}3^{2^{\rho-1}-1},\qquad
I=\operatorname{lcm}\{1,2,\ldots,C_\rho\}.
\tag{2}
$$

For every rational pseudoeffective divisor $D$ on $Y$, choose $q_0>0$ such that $q_0D$ is an integral Weil divisor. Then

$$
\boxed{q_0I\,\sigma_E(h^*D)\in\mathbf Z_{\ge0}
\quad\text{for every prime divisor }E\subset X.}
\tag{3}
$$

In particular, $N_\sigma(h^*D)$ and $P_\sigma(h^*D)$ are rational divisors. On every finitely generated rational subcone of $\overline{\operatorname{Eff}}^1(Y)$, the full negative part is rational-linear on one finite rational polyhedral fan, including the nonbig boundary.

Using the unaffected smooth closed-movable theorem and the accepted numerical-semiampleness input, one further obtains:

* $D$ is rational-linearly equivalent to an effective rational divisor.
* There exists a finite choice of primitive $D$-negative divisorial contractions and canonical flops, with smooth projective crepant sources, ending at a nef semiample divisor.
* The rational section ring of $D$ is finitely generated.

No lower bound for $c_2(V)E$ on arbitrary primes is used in these assertions. In particular, a vertically nonnormal Type III endpoint is permitted without placing it in the smooth-centre conic class. The numerical step bounds in [the corrected canonical-program note](canonical-boundary-rationality.md#result) still require their stated Chern-floor hypothesis.

## Input that survives the source correction

Three geometric facts are used in their existing recorded scope.

First, the [threefold index argument](canonical-boundary-rationality.md#one-common-cartier-multiplier), using Han–Liu–Zhuang's Cartier-index theorem, makes $IA$ Cartier for every integral Weil divisor $A$ on any $\mathbf Q$-factorial canonical $K$-trivial model with a smooth crepant source obtained from $X$ by flops. The relevant discrepancy-zero primes occur on that source, and their number is at most $\rho-1$. Thus the same integer $I$ works for every model in any such finite program. This assertion depends on the index theorem and crepant source geometry, not on the prime Chern floor.

Second, [canonical small-flop lifting](canonical-small-flop-lifting.md) supplies a smooth projective crepant source after each lower small flop. A lower divisorial contraction uses composition with the preceding source. The smooth sources are related by smooth flops, so their Picard number is $\rho$ throughout. The compatible trivial canonical divisor remains the zero divisor on every lower model, which is therefore Gorenstein.

Third, the [repair identity](canonical-boundary-rationality.md#the-repair-identity) is an identity of actual pullbacks and asymptotic prime orders, independent of the later Chern estimate. With the notation of one lower step, it gives

$$
L_i=M_i+R_i,\qquad R_i\ge0,
\qquad
N_\sigma(M_i)=N_\sigma(L_i)-R_i.
\tag{4}
$$

Here $L_i=h_i^*D_i$ and $M_i$ is the trace on the current smooth source of the next smooth pullback. Strict transform under intervening smooth flops preserves the labelled $\sigma$ coefficients. The negativity lemma and section-space comparison establish (4); neither its sign nor its coefficient identity uses $c_2E\ge-6$.

These inputs are retained rather than re-proved. The new point is that they can first be applied only to a finite big-divisor program, whose existence is supplied independently, and then extended to boundary classes by convexity.

## The integral Weil lattice

Write $V=N^1(Y)_{\mathbf R}$ and let $\Lambda_Y\subset V$ be the lattice of integral Cartier numerical classes. Let $\Gamma_Y$ be the group of numerical classes of integral Weil divisors on $Y$. Since $Y$ is $\mathbf Q$-factorial, these classes belong to $N^1(Y)_{\mathbf Q}$, and the index statement gives

$$
\Lambda_Y\subset\Gamma_Y\subset I^{-1}\Lambda_Y.
\tag{5}
$$

Consequently $\Gamma_Y$ is itself a full lattice. Its use preserves the denominator $q_0I$ in (3): an integral Weil class, rather than only a Cartier class, is a lattice point for the convex argument.

For a fixed prime $E$ on $X$, define

$$
C=\overline{\operatorname{Eff}}^1(Y),\qquad
U=\operatorname{Big}(Y),\qquad
f_E(A)=\sigma_E(h^*A)\quad(A\in C).
\tag{6}
$$

The cone $C$ is closed, convex, pointed and full-dimensional, with interior $U$. The standard $\sigma$ properties already used in the repair and fan arguments say that $f_E$ is finite, nonnegative, convex and positively homogeneous, continuous on $U$, and radially continuous from $U$ at each point of $C$. An ample direction on $Y$ pulls back to a big direction on $X$; the [big-direction limit argument](pseudoeffective-chern-flop-bound.md#fixed-negative-part-under-a-small-map) identifies the same $\sigma$ limit. Thus the required radial continuity holds on the downstairs cone in (6).

## A denominator for every big lattice point

Let $A\in U\cap\Gamma_Y$, and choose an integral Weil divisor representing it. Since it is big and rational Cartier, choose $A_{\mathrm{eff}}\ge0$ with $A_{\mathrm{eff}}\sim_{\mathbf Q}A$. For sufficiently small positive rational $\epsilon$, the pair $(Y,\epsilon A_{\mathrm{eff}})$ is klt and its boundary is big. [Birkar–Cascini–Hacon–McKernan, Theorem 1.2 and Corollary 1.4.2](https://arxiv.org/html/math/0610203v2), supply a terminating choice of its minimal model program with scaling. Its numerical direction is $A$, and its final transform $A_N$ is nef and big. No boundary nonvanishing theorem or Chern floor is needed to start this big program.

Pushforward and strict transform preserve the integrality of each lower Weil transform $A_i$. By the first input above, $IA_i$ is Cartier. The smooth-source lifting gives a finite diagram to which (4) applies. Both $IL_i$ and $IM_i$ are integral Cartier divisors on the current smooth source, so

$$
IR_i\text{ is an integral effective divisor at every lower step.}
\tag{7}
$$

The final smooth pullback $L_N=h_N^*A_N$ is nef, and hence $N_\sigma(L_N)=0$. Apply (4) successively, transporting prime labels through the finitely many smooth flops. It expresses the original negative part as the sum of the finitely many effective repairs:

$$
N_\sigma(h^*A)=\sum_i \widetilde R_i,
\qquad
I\widetilde R_i\text{ integral and effective on the original prime labels.}
\tag{8}
$$

Therefore

$$
\boxed{f_E(A)\in I^{-1}\mathbf Z_{\ge0}
\qquad(A\in U\cap\Gamma_Y).}
\tag{9}
$$

The number of steps and the support of (8) may depend on $A$. The denominator does not: $I$ depends only on the fixed source Picard number. The proof needs finiteness for each big program, and makes no claim of a Chern-based uniform bound on those lengths.

## Interior arithmetic forces boundary arithmetic

Apply [the interior-lattice boundary lemma](interior-lattice-boundary-rationality.md#result) to $C$, $\Gamma_Y$, $f_E$ and $q=I$. Its hypotheses are the properties in (6) and the interior statement (9). It gives a set of rational supporting linear forms

$$
\mathscr S_E\subset I^{-1}\Gamma_Y^*,\qquad
\boxed{f_E(D)=\sup_{\ell\in\mathscr S_E}\ell(D)
\quad(D\in C).}
\tag{10}
$$

For clarity, no boundary denominator is assumed in obtaining (10). At an interior differentiability point, differences of values at neighboring rounded lattice points converge to the derivative. Each difference is in $I^{-1}\mathbf Z$, so every derivative lies in $I^{-1}\Gamma_Y^*$. Convexity gives global supporting forms, and radial continuity extends their supremum to the boundary.

If $D\in C\cap\Gamma_Y$, the set of values $\{\ell(D):\ell\in\mathscr S_E\}$ is nonempty, is contained in $I^{-1}\mathbf Z$, and has finite real supremum $f_E(D)$. That supremum is attained and belongs to the same discrete set. Hence

$$
\boxed{If_E(D)\in\mathbf Z_{\ge0}
\qquad(D\in C\cap\Gamma_Y).}
\tag{11}
$$

For the rational divisor in the result, $q_0D\in\Gamma_Y$. Homogeneity in (11) proves (3). The negative part has finite prime support, so its rationality makes the positive part rational as well.

The same lemma gives a finite maximum of supporting forms on each finitely generated rational subcone $K=\sum_j\mathbf R_{\ge0}v_j\subset C$, with $v_j\in\Gamma_Y$. Only finitely many primes occur there, because subadditivity gives

$$
\sigma_E\!\left(h^*\sum_j t_jv_j\right)
\le\sum_jt_j\sigma_E(h^*v_j),\qquad t_j\ge0.
\tag{12}
$$

Its support is thus contained in the finite union of the supports at the generators. Refining the finitely many coefficient fans proves the fan assertion for the entire negative part. This recovers the qualitative fan statement without extending a big-cone denominator by assumption.

## Nonvanishing on the rational boundary

Write

$$
h^*D=P+N,\qquad
P=P_\sigma(h^*D),\quad N=N_\sigma(h^*D).
\tag{13}
$$

By (3), both divisors are rational, $N\ge0$, and $P$ is closed movable on the smooth $X$. The [smooth closed-movable theorem](small-wall-nef-trace-production.md) applies to $P$ independently of any prime floor: its negative part is zero, and its termination argument uses the nonnegative Chern pairing on that closed movable cone. It gives a smooth projective flop model on which the transform $P'$ is nef.

The accepted [numerical-semiampleness input and its strictness conversion](accepted-semiampleness-branch-closure.md#exact-source-and-conversion) make $P'$ semiample. Indeed, numerical semiampleness becomes rational-linear semiampleness because the smooth strict model has $H^1(\mathcal O)=0$. If $P$ is numerically zero, the same argument makes it rational-linearly trivial. In either case $P\sim_{\mathbf Q}P_{\mathrm{eff}}\ge0$ after transporting a section back by the small map.

Consequently

$$
h^*D\sim_{\mathbf Q}P_{\mathrm{eff}}+N\ge0.
\tag{14}
$$

Pushing forward by $h$ gives an effective rational divisor rational-linearly equivalent to $D$. This proves nonvanishing, including for nonbig rational boundary classes. The passage to $P$ on a smooth source is essential: downstairs movability alone was not used to erase exceptional negative components of $h^*D$.

## A finite canonical program after nonvanishing

Choose $D_{\mathrm{eff}}\ge0$ with $D_{\mathrm{eff}}\sim_{\mathbf Q}D$. For sufficiently small positive rational $\epsilon$, the ordinary pair $(Y,\epsilon D_{\mathrm{eff}})$ is klt. Its adjoint is pseudoeffective. The accepted [ordinary-pair minimal-model input](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex), Corollary `cor:ordinary`, now applies to an actual effective boundary. Use its terminating choice of the threefold program in the usual $\mathbf Q$-factorial category.

Every step is numerically $D$-negative. Its underlying $K$-trivial transformation is a crepant divisorial contraction or a canonical flop, and the source-lifting input supplies smooth projective crepant sources as before. The final rational divisor $D_N$ is nef. The accepted numerical-semiampleness input, together with $H^1(\mathcal O_{Y_N})=0$ inherited from its smooth crepant source, makes it semiample.

Across small maps, normality preserves the rational section spaces. Across a divisorial step, the effective exceptional repair and pushforward preserve those spaces in every sufficiently divisible degree. Thus the rational section ring of $D$ agrees with that of $D_N$ and is finitely generated. This proves existence of the finite canonical program and finite generation without the disputed Chern floor.

This is existence of a terminating choice, not a numerical upper bound on its length. It does not claim that arbitrary unrelated sequences of flops terminate.

## Restored conclusion and remaining limit

The argument restores the qualitative conclusions that depended on boundary rationality: a rational negative part with the common denominator (3), a finite rational coefficient fan on each rational polyhedral subcone, rational nonvanishing, and existence of a nef semiample canonical model for each specified rational pseudoeffective divisor.

For example, suppose a canonical endpoint has the already-established property that every nonzero effective divisor is big. By (14), a nonzero rational pseudoeffective boundary class would have an effective representative and hence would be big, a contradiction. Its nonzero rational boundary is therefore empty. If its closed pseudoeffective cone is rational polyhedral, it must have Picard number one. This implication uses that explicit endpoint property; it does not create an endpoint with that property on an arbitrary model.

The repair does not prove $c_2(V)E\ge-6$ for arbitrary primes, the resulting exhaustive negative-prime list, or the Chern-only prime rank and cube bounds. It also does not restore the quantitative corrected-Chern program budget or the coefficient-free bound involving $c_2+8H^2$. Those assertions retain their separate endpoint or floor hypotheses.

The integer $I$ still depends on the source Picard number, the number of coefficient-fan cones is not bounded here, and divisorial negative-part data do not distinguish every small nef chamber. Consequently this repaired boundary mechanism supplies no absolute polarization or Hodge bound.
