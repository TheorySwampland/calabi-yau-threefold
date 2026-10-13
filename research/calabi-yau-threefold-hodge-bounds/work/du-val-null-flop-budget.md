# A null-flop budget from a Du Val prime

Date: 2026-10-14. Status: new extension of the smooth-prime budget, pending independent review.

## Result

Let \(X\) be a smooth projective complex threefold with \(K_X\sim0\), and let \(N\neq0\) be a rational nef class with

\[
N^3=0,
\qquad c_2(X)N=0.
\]

Let \(B\subset X\) be a normal prime with at most Du Val singularities and with \(N|_B\not\equiv0\). Consider all irreducible curves satisfying

\[
NC=0,
\qquad BC<0.
\tag{1}
\]

These curves are finite in number and pairwise disjoint on \(B\), and every one has \(BC=-1\). A curve in (1) either avoids \(\operatorname{Sing}B\), or meets exactly one singular point, of type \(A_n\), with its strict transform meeting an end of the exceptional chain transversely once. No two curves in (1) pass through the same singular point. Define \(n(C)=0\) in the smooth case and use this \(A_n\)-index otherwise. Then

\[
\boxed{\sum_{C\text{ satisfying }(1)}\bigl(n(C)+1\bigr)
\leq\frac{c_2(X)B}{2}.}
\tag{2}
\]

All these curves are removed by an actual sequence of \(N\)-trivial, \(B\)-directed projective flops. The transformed prime stays normal with Du Val singularities. At each step its surface map is a morphism to the next prime, and a contracted curve with index \(n\) is replaced by a smooth surface point, consuming exactly \(2(n+1)\) units of Chern pairing.

This removes the smoothness hypothesis from the detecting-prime count in [the Chern flop budget](chern-null-flop-budget.md), but retains the Du Val hypothesis. It does not assume simultaneous contractibility of all the curves in (1).

## Intersection on the minimal resolution

Let \(p:\widetilde B\to B\) be the minimal resolution and put \(L=p^*(N|_B)\). It is nonzero and nef, and \(K_{\widetilde B}=p^*K_B\). If \(L^2>0\), the form on \(L^\perp\) is negative definite. If \(L^2=0\), [Chern-null surface positivity](chern-null-surface-positivity.md) gives

\[
LK_{\widetilde B}=NB^2\geq0,
\tag{3}
\]

and the form on \(L^\perp\) is negative semidefinite with radical \(\mathbf RL\).

For a curve \(C\) in (1), let \(\widetilde C\) be its strict transform. Then

\[
L\widetilde C=0,
\qquad
K_{\widetilde B}\widetilde C=K_BC=BC<0.
\]

Hodge index and (3) exclude \(\widetilde C^2=0\): in the square-zero case this would give \(\widetilde C\equiv aL\), \(a>0\), contrary to the negative canonical degree. Thus \(\widetilde C^2<0\). Both negative intersections are integers, so surface adjunction gives

\[
\widetilde C^2=K_{\widetilde B}\widetilde C=-1,
\qquad \widetilde C\simeq\mathbf P^1.
\tag{4}
\]

The same argument applied to \(\widetilde C+\widetilde C'\) shows that two such strict transforms are disjoint. If their intersection were positive, their sum would have nonnegative square and negative canonical degree, contradicting the appropriate Hodge statement. Their diagonal negative intersection matrix also makes their number finite.

We need the stronger fact that their images on \(B\) are disjoint. To obtain it, include the exceptional \((-2)\)-curves of \(p\). Every connected configuration consisting of these exceptional curves and at least one curve from (4) has negative definite intersection matrix. Indeed, it is negative semidefinite by Hodge index. If it were singular, the connected matrix, with nonnegative off-diagonal entries, would have a kernel vector with strictly positive coefficients by the elementary Perron–Frobenius theorem. Its effective curve class \(Z\) would have square zero, positive ample degree, and

\[
K_{\widetilde B}Z<0,
\]

because only the \((-1)\)-curves contribute to this canonical degree. When \(L^2>0\) this already contradicts Hodge index. When \(L^2=0\), the class would be \(Z\equiv aL\) for \(a>0\), contradicting (3). Hence the matrix is negative definite.

## Cartan calculation

Let \(A\) be the positive ADE Cartan matrix over a singular point of \(B\), and let \(v\) record the nonnegative integral intersection multiplicities of \(\widetilde C\) with its exceptional curves. Negative definiteness of the combined matrix

\[
\begin{pmatrix}-1&v^{\mathsf T}\\v&-A\end{pmatrix}
\]

requires the strict Schur-complement inequality

\[
v^{\mathsf T}A^{-1}v<1.
\tag{5}
\]

For \(A_n\),

\[
(A_n^{-1})_{ij}
=\frac{\min(i,j)\,[n+1-\max(i,j)]}{n+1}.
\tag{6}
\]

The diagonal entries below one occur precisely at the two ends, with value \(n/(n+1)\). All entries are positive. Thus a nonzero integral \(v\) satisfying (5) has a single entry equal to one, at an end. Two nonzero entries, or an entry at least two, make the value at least one.

For the other types the minimum diagonal entries of the inverse Cartan matrix are

| Type | Minimum diagonal entry |
| --- | ---: |
| \(D_n\), \(n\geq4\) | \(1\) |
| \(E_6\) | \(4/3\) |
| \(E_7\) | \(3/2\) |
| \(E_8\) | \(2\) |

These follow directly by inverting the simply laced Cartan matrices; for \(D_n\) the diagonal entries are \(1,2,\ldots,n-2,n/4,n/4\), up to ordering. Their inverse entries are nonnegative, so none permits a nonzero \(v\) in (5).

If \(\widetilde C\) meets exceptional configurations over two different singular points, the corresponding Schur terms add. Each nonzero term is at least \(1/2\), contradicting the strict inequality. Thus it meets at most one singular point, necessarily as described for \(A_n\).

Finally suppose two different \((-1)\)-curves meet the same \(A_n\)-chain. They attach at its ends. If they attach at opposite ends, their Schur complement has diagonal entries \(-1/(n+1)\) and off-diagonal entry \(1/(n+1)\), hence has a zero eigenvalue. If they attach at the same end, its largest eigenvalue is \((n-1)/(n+1)\geq0\). Both contradict negative definiteness. Their images on \(B\) are therefore disjoint, even at singular points.

This calculation controls the actual prime's singularity incidence. It uses neither a bound on the Picard rank of \(\widetilde B\) nor an assumed ambient contraction of every curve in (1).

## The induced surface morphism

Run the \(N\)-trivial, \(B\)-directed program supplied by [Chern-null nef correction](chern-null-movable-chern.md#directed-nef-correction). Chern-null restriction excludes a divisorial step. For one of its small steps write

\[
X\xrightarrow{q}W\xleftarrow{q^+}X^+.
\]

The transformed prime \(B^+\) is normal Du Val by [the Du Val flop lemma](du-val-star-flop.md#normality-lemma). This uses inversion of adjunction and preservation of the boundary pair under the \((K_X+B)\)-flip; it does not assume that the flop is ordinary.

Let \(T\) be the normalization of the common surface image \(q(B)=q^+(B^+)\). Both normal surfaces map properly and birationally to \(T\). Each fibre of \(B\to T\) which contains a contracted curve has, on \(\widetilde B\), exactly the configuration

\[
[-1,-2,\ldots,-2],
\tag{7}
\]

where the \((-2)\)-chain has length \(n(C)\). The preceding disjointness separates distinct curves. Successively blowing down the \((-1)\)-curve and then the newly created \((-1)\)-curves contracts (7) to a smooth surface point. The resulting surface is finite birational over the normal \(T\) near that point, hence equals \(T\). Thus \(T\) is smooth at the image of every curve contracted in this step.

We claim that \(B^+\to T\) is an isomorphism there. Every curve it could contract has positive \(K_{B^+}\)-degree, because \(K_{B^+}=B^+|_{B^+}\) and \(B^+\) is relatively ample for \(q^+\). But a birational morphism from a canonical surface to a smooth surface has

\[
K_{B^+}=f^*K_T+E,
\]

where \(E\) is effective exceptional with strictly positive coefficients on its exceptional divisors. If \(K_{B^+}\) were relatively nef, the negativity lemma would force \(E\leq0\); hence no exceptional curve can be present. This proves the claim.

Consequently the rational map \(B\dashrightarrow B^+\) is the actual surface morphism \(B\to T=B^+\), locally contracting (7) to a smooth point. This conclusion replaces the anticanonical-ampleness assumption in the older star-flop surface argument by the null-intersection and Cartan calculation above.

## Exact cost and iteration

Contracting (7) increases the square of the surface canonical class by \(n(C)+1\). Both Du Val resolution and ordinary surface blowdown preserve \(\chi(\mathcal O)\). The divisor exact sequence and threefold Riemann–Roch give, for any Cartier prime in a smooth \(K\)-trivial threefold,

\[
c_2(X)B=12\chi(\mathcal O_B)-2B^3,
\qquad B^3=K_B^2.
\tag{8}
\]

Thus a step contracting a disjoint set \(\mathscr S\) of current negative null curves has the exact Chern change

\[
c_2(X^+)B^+
=c_2(X)B-2\sum_{C\in\mathscr S}\bigl(n(C)+1\bigr).
\tag{9}
\]

This also identifies Wilson's local deformation count. Since \(BC=-1\), each actual contracted curve is primitive for Cartier intersection. His cubic and Chern formulas give equal sums \(\sum_d d^3n_d=\sum_d dn_d\), so \(n_d=0\) for \(d\geq2\); the total \(n_1\) of the step is \(\sum_{C\in\mathscr S}(n(C)+1)\). This is a deformation count, not a claim that the original nonordinary curves are already a disjoint collection of that many ordinary curves. The source is [Wilson, Proposition 2.1, equations (2.1.1)–(2.1.2), pp. 3–4](https://arxiv.org/pdf/alg-geom/9707008#page=4).

The hypotheses persist after the step, so the surface and Cartan arguments apply again. New negative null curves may appear under a surface blowdown. Nevertheless every unflopped member of the original set remains disjoint from each current negative null curve, including at singular points. It is therefore unchanged, with the same value of \(n(C)\), until it is flopped. The final nef correction \(N_s+tB_s\) excludes every surviving negative null curve. Summing (9) and using the nonnegative final pairing from [per-prime Chern positivity](chern-null-movable-chern.md#result) proves (2); the total cost of all steps is at least the cost of the original set.

## Detecting-prime consequence

Suppose finitely many normal Du Val primes \(B_j\), with \(N|_{B_j}\not\equiv0\), detect every actual small extremal ray in \(N^\perp\): for each such ray \(R\), some \(B_jR<0\). Then

\[
\boxed{
\dim\operatorname{span}\{R:R\text{ is an actual small extremal ray in }N^\perp\}
\leq\#\{R\}
\leq\frac12\sum_j c_2(X)B_j.}
\tag{10}
\]

Each detected ray contains one of the finitely many curves in the corresponding budget (2), so the count is immediate. A bound on the total witness pairing would therefore control the independent null small-ray span with Du Val witnesses.

The restriction \(BC=-1\) also gives an obstruction: a curve in an actual null small contraction whose numerical Cartier functional is divisible by an integer greater than one cannot have a negative normal Du Val prime witness with nontrivial \(N\)-restriction. A general effective negative divisor supplied by the contraction theorem need not have Du Val singularities. The existence and bounded total Chern pairing of suitable detecting primes remain additional global requirements.
