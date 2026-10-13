# A Chern budget for null flops

Date: 2026-10-14. Status: new quantitative deduction, pending independent review.

## Result

Let \(X\) be a smooth projective complex threefold with \(K_X\sim0\), and let \(N\neq0\) be a rational nef Cartier class with \(c_2(X)N=0\). Let \(B\) be a prime divisor with \(N|_B\not\equiv0\).

Every sequence of \(N\)-trivial, \(B\)-directed flops has the weighted bound

\[
\boxed{
\sum_i(-B_i\eta_i)\sum_{d>0}d\,n_{i,d}
\leq\frac{c_2(X)B}{2}.}
\tag{1}
\]

Here \(B_i\) is the transform before the \(i\)-th flop, \(\eta_i\) is its positive primitive numerical curve class, and \(n_{i,d}\) are Wilson's nonnegative local deformation counts. In particular, the number of nontrivial steps is at most \(c_2(X)B/2\).

There is a geometric strengthening when

\[
N^3=0,
\qquad B\text{ is smooth}.
\tag{2}
\]

Then the entire set

\[
\mathscr C_B=\{C\subset X:C\text{ irreducible},\ NC=0,\ BC<0\}
\]

consists of finitely many pairwise disjoint smooth rational curves, each with

\[
\boxed{
C_B^2=BC=-1,
\qquad N_{C/X}\simeq\mathcal O_{\mathbf P^1}(-1)^{\oplus2},
\qquad
\#\mathscr C_B\leq\frac{c_2(X)B}{2}.}
\tag{3}
\]

All these curves can be removed by a finite sequence of actual projective ordinary flops. No simultaneous contraction is assumed, and the original curve classes need not be independent or initially extremal one by one.

## Weighted bound

The per-prime theorem in [a movable second Chern class](chern-null-movable-chern.md) gives \(c_2(X_i)B_i\geq0\) on every intermediate model. Its hypotheses persist: the models are smooth, \(N_i\) is nef and Chern-null, and its restriction to \(B_i\) remains nontrivial. The latter follows by restricting the equal pullbacks of \(N_i\) and \(N_{i+1}\) to a common resolution of the two birational surface models.

[Wilson, Proposition 2.1 and equation (2.1.2), printed pp. 3–4](https://arxiv.org/pdf/alg-geom/9707008#page=4), gives

\[
c_2(X_{i+1})B_{i+1}
=c_2(X_i)B_i
+2(B_i\eta_i)\sum_{d>0}d\,n_{i,d}.
\tag{4}
\]

The direction is \(B_i\eta_i<0\). Summing (4) and using the nonnegative final pairing proves (1). Each nontrivial flop has a nonzero local count, and \(-B_i\eta_i\) is a positive integer because \(B_i\) is Cartier on the smooth model. Hence every step consumes at least two units of the initial Chern pairing.

This is a numerical bound for the already justified directed program, not a replacement proof of the termination theorem used to establish the per-prime positivity input. It bounds one fixed effective direction. Different divisors can have arbitrarily different Chern pairings.

## Surface geometry

Assume (2) and put \(L=N|_B\), a nonzero nef rational divisor on the smooth surface \(B\). Adjunction gives \(K_B=B|_B\).

If \(L^2>0\), the surface Hodge index theorem makes the intersection form negative definite on \(L^\perp\). If \(L^2=0\), [Chern-null surface positivity](chern-null-surface-positivity.md) gives

\[
LK_B=NB^2\geq0.
\tag{5}
\]

In this second case, the form on \(L^\perp\) is negative semidefinite, with radical \(\mathbf RL\).

An irreducible curve \(C\in\mathscr C_B\) lies in \(B\), because an effective Cartier divisor is nonnegative on every curve outside its support. It satisfies \(LC=0\) and \(K_BC<0\). Hodge index gives \(C_B^2\leq0\). Equality is impossible: in the square-zero case it would make \(C\equiv aL\) with \(a>0\), contradicting \(K_BC<0\) and (5), while in the positive-square case it contradicts negative definiteness. Thus both \(C_B^2\) and \(K_BC\) are negative integers. Surface adjunction now gives

\[
2p_a(C)-2=C_B^2+K_BC\geq-2,
\]

so both integers are \(-1\) and \(p_a(C)=0\). Hence \(C\simeq\mathbf P^1\).

Two distinct such curves cannot meet. Indeed, if their intersection number is \(m>0\), then

\[
(C+C')_B^2=-2+2m\geq0,
\qquad
L(C+C')=0,
\qquad
K_B(C+C')=-2.
\]

Negative definiteness excludes this when \(L^2>0\). When \(L^2=0\), the only remaining possibility is \(m=1\) and \(C+C'\equiv aL\) with \(a>0\), again contradicting (5). The curves are therefore pairwise disjoint. Their classes on \(B\) have diagonal intersection matrix with entries \(-1\), so there are finitely many.

Finally the normal sequence is

\[
0\longrightarrow\mathcal O_{\mathbf P^1}(-1)
\longrightarrow N_{C/X}
\longrightarrow\mathcal O_{\mathbf P^1}(-1)
\longrightarrow0.
\]

It splits because \(H^1(\mathbf P^1,\mathcal O)=0\). This proves the local assertions in (3).

## Actual removal

Run the \(N\)-trivial, \(B\)-directed program of [the nef correction](chern-null-movable-chern.md#directed-nef-correction). A negative divisorial step is excluded by Chern-null restriction, and every small exceptional curve lies in \(\mathscr C_B\). Thus the first flop is an ordinary flop of a disjoint subset of these curves.

On the surface \(B\), this flop is the blowdown of the corresponding \((-1)\)-curves. In the common blowup of a \((-1,-1)\)-curve, the strict transform of \(B\) meets the exceptional quadric in the ruling contracted by the other blowdown. Its image is smooth. Consequently the new prime \(B'\) is the smooth surface obtained by these ordinary surface blowdowns, and all remaining curves in \(\mathscr C_B\) are unaffected at this step.

New negative null curves can appear. For a curve \(\Gamma\) on \(B\) different from the contracted curves, the surface blowdown formula is

\[
K_{B'}\Gamma'=K_B\Gamma-\sum_C(\Gamma C)_B.
\tag{6}
\]

For example, a null \((-2)\)-curve meeting a contracted \((-1)\)-curve once becomes a negative \((-1)\)-curve on the surface. Its \(N\)-degree is unchanged. What is preserved is the required disjointness: at every intermediate stage, the surface argument above applies to the smooth transformed prime and makes all its current negative null curves pairwise disjoint. Hence each unflopped member of the original \(\mathscr C_B\) is disjoint from the current flopping locus and stays a negative null curve until it is itself removed. Each step is again an ordinary flop and keeps the transformed prime smooth. The newly flopped curves in the threefold have positive degree against that prime and are not contained in it.

Every original curve must eventually be removed. At the terminal stage the cone theorem and Cartier integrality give a rational \(t>0\) for which \(N_s+tB_s\) is nef. A surviving curve with \(N_sC=0\) and \(B_sC=-1\) would contradict this nefness. This is the nef-interval argument from [Fujino, Theorem 1.1(4)–(5), pp. 728–729](https://ems.press/content/serial-article-files/41145#page=2), already spelled out in the cited nef correction.

Let \(M\) be the total number of ordinary curves flopped in this directed sequence, counted on the model where each step is performed. The preceding argument gives \(M\geq\#\mathscr C_B\). Each such curve has degree \(-1\) against the current prime, so Wilson's ordinary formula gives the exact identity

\[
c_2(X_s)B_s=c_2(X)B-2M,
\qquad M\geq\#\mathscr C_B.
\tag{7}
\]

The final term is nonnegative by per-prime Chern positivity, or by applying Chern nonnegativity to \(N_s+tB_s\). Thus \(\#\mathscr C_B\leq M\leq c_2(X)B/2\), proving (3). The count bounds the initial negative curves without claiming that no later negative curves arise.

## A rank consequence with explicit witness hypothesis

Suppose smooth primes \(B_1,\ldots,B_k\), each with \(N|_{B_j}\not\equiv0\), have the following property: for every actual small extremal ray \(R\subset N^\perp\), at least one \(B_j\) has \(B_jR<0\). Then

\[
\boxed{
\dim\operatorname{span}\{R:R\text{ is an actual small extremal ray},\ NR=0\}
\leq\#\{R\}
\leq\frac12\sum_{j=1}^k c_2(X)B_j.}
\tag{8}
\]

Indeed every irreducible curve contracted by a ray detected by \(B_j\) belongs to \(\mathscr C_{B_j}\). The union of these finite curve sets contains a representative of every ray. Double counting only weakens the bound.

Thus bounded total Chern pairing of smooth detecting primes controls the independent small-ray span. The existence of such a collection is an additional geometric hypothesis. In particular any null small contraction which has a nonordinary exceptional curve cannot be detected negatively by a smooth prime with nontrivial \(N\)-restriction. Its negative prime witnesses must be singular. The theorem does not manufacture smooth witnesses, bound their total Chern pairing, or control rays not detected by them.

## Zero Chern pairing

There is also a consequence for an arbitrary prime \(B\), without smoothness. If \(c_2(X)B=0\) and \(N|_B\not\equiv0\), (1) rules out every \(N\)-trivial, \(B\)-negative flop. The divisorial exclusion still applies. Therefore the nef correction already holds on \(X\):

\[
N+tB\text{ is nef for all sufficiently small rational }t>0.
\tag{9}
\]

Assume further that \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\) and that \(N\) is not semiample. The [abelian-model theorem](chern-null-nef-effectivity-on-abelian-model.md#result) then excludes every big Chern-null nef class on \(X\). All classes in (9) are Chern-null, so their cubes vanish throughout a rational interval. Comparing coefficients in \((N+tB)^3\) gives

\[
\boxed{N^2B=NB^2=B^3=0.}
\tag{10}
\]

This strengthens the vanishing forced by the individual intersection sign. For example, in the simply connected negative-Euler numerical-dimension-one residual, [strict surface positivity](chern-null-surface-positivity.md#strict-positivity-in-the-negative-euler-residual) makes \(NB^2>0\) on every prime with nontrivial restriction. Equation (10) therefore upgrades Chern nonnegativity to \(c_2(X)B>0\) for each such prime.

Neither this strict positivity on individual primes nor the conditional bound (8) supplies a uniform lower bound for normalized Chern pairings or a uniform bound on the total witness pairing. That is the remaining global issue.
