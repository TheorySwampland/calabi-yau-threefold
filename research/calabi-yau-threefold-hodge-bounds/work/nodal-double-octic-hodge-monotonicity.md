# Hodge monotonicity for a nodal double octic

Date: 2026-10-14. Status: a new deduction with full derivation, pending independent review. The inputs are the Clemens–Cynk defect formula and Dimca's node-postulation theorem.

## Result

Let $Z\to\mathbf P^3$ be the double cover branched along an octic surface having exactly $N>0$ ordinary double points and no other singularities. Suppose $X\to Z$ is a projective small resolution, and let $k=\rho(X/Z)$ be its exceptional numerical rank. Then

$$
\boxed{N>4k,\qquad 1\le k\le37.}
\tag{1}
$$

Smoothing the branch surface gives a smooth double octic $Y$, whose Hodge pair is $(1,149)$. The source has

$$
h^{1,1}(X)=1+k,\qquad
h^{2,1}(X)=149-N+k.
\tag{2}
$$

Consequently, with $S(T)=h^{1,1}(T)+h^{2,1}(T)$,

$$
\boxed{S(X)=150-N+2k\le149-2k<150=S(Y).}
\tag{3}
$$

Thus every nontrivial transition in this entire presentation class increases the Hodge sum by at least $2k+1$. The source satisfies $h^{1,1}(X)\le38$. Neither the rank bound nor the increase bound is asserted to be optimal or attained.

## Defect and postulation

The argument works more generally when the branch surface has degree $2d$, with $d\ge2$. Let $\Sigma\subset\mathbf P^3$ be its reduced node set and write

$$
R=\mathbf C[x_0,x_1,x_2,x_3],\qquad
B=R/I_\Sigma,\qquad
\delta_q=N-\dim B_q.
$$

The threefold $Z$ has the same number of nodes: locally its equation is the sum of a nondegenerate quadratic form in three variables and the square of the covering coordinate.

The double-solid defect formula gives

$$
\delta=b_4(Z)-b_2(Z)=\delta_{3d-4}.
\tag{4}
$$

For a projective small resolution, $k=\delta$. One direct reference for the formula and its derivation is [Cynk–Rams, *Invariants of hypersurfaces and logarithmic differential forms*, §7, Theorem 7.1 and the big/small-resolution comparison, PDF pp. 10–12](https://www.impan.pl/~pragacz/cynk1.pdf#page=10). Their general double-cover theorem assumes an ample nodal branch $D=2L$ on a smooth threefold and $H^2(\Omega^1\otimes L^{-1})=0$. For $\mathbf P^3$ and $L=\mathcal O(d)$, the Euler sequence verifies this vanishing. It yields

$$
h^{1,1}(X)=1+\delta,\qquad
h^{2,1}(X)=\binom{3d-1}{3}-4\binom d3-N+\delta.
\tag{5}
$$

For clarity, the rank identification does require the assumed projectivity. The double solid has $b_2(Z)=1$; collapsing the exceptional curves preserves $H_4$, and Poincaré duality gives $b_2(X)=b_4(Z)$. The kernel of $H_2(X,\mathbf Q)\to H_2(Z,\mathbf Q)$ is the exceptional-curve span. Since $H^2(X,\mathcal O_X)=0$, its homological and numerical ranks agree. Positive defect alone is not an existence theorem for a projective small resolution.

The needed stabilization is stronger than the older bound $2\deg D-5$. [Dimca, *On the syzygies and Hodge theory of nodal hypersurfaces*, Corollary 1.3, PDF p. 2, with proof on p. 11](https://arxiv.org/pdf/1310.5344#page=2), proves that the nodes of a degree-$D>2$ surface in $\mathbf P^3$ impose independent conditions in degree

$$
D+\left\lfloor\frac D2\right\rfloor-3.
$$

Substitute $D=2d$ and put $e=3d-3$. Independence persists in all higher degrees, by multiplying interpolating sections by a linear form nonzero at every node. Therefore

$$
\delta_q=0\quad(q\ge e),\qquad
k=\delta_{e-1}.
\tag{6}
$$

## Hilbert estimate

Choose a general linear form $\ell$ whose plane misses $\Sigma$ and meets the branch surface transversely. Multiplication by $\ell$ is injective on the reduced point ring $B$. The Artinian quotient

$$
Q=B/\ell B,
\qquad h_i=\dim Q_i,
$$

is a standard graded quotient of a polynomial ring in three variables. Equations (6) give

$$
N=\sum_{i=0}^{e}h_i,\qquad
h_i=0\ (i>e),\qquad
k=h_e.
\tag{7}
$$

The [normalized Hilbert-function lemma](nodal-quintic-hodge-monotonicity.md) states that $h_i/\binom{i+2}{2}$ is nonincreasing. It follows that

$$
N\ge
\frac{h_e}{\binom{e+2}{2}}
\sum_{i=0}^{e}\binom{i+2}{2}
=\frac{e+3}{3}h_e
=dk.
\tag{8}
$$

For completeness, the lemma follows by passing to a monomial initial ideal. Delete a variable from a uniformly chosen degree-$(i+1)$ monomial with probability proportional to its exponent. The result is a uniformly chosen degree-$i$ monomial. A divisor of a standard monomial is standard, proving the normalized inequality.

If $k>0$, equality in (8) forces equality in every summand, and the term $h_0=1$ then gives $h_i=\binom{i+2}{2}$ for all $i\le e$. However, the restricted partial derivatives of the branch equation belong to the ideal of $Q$. Some are nonzero, since their common zero set on the chosen plane is empty. Their degree is $2d-1\le3d-3=e$. This contradicts the asserted full Hilbert function through degree $e$. Hence

$$
\boxed{N>dk\qquad(d\ge2,\ k>0).}
\tag{9}
$$

This deduction does not require a complete-intersection or Gorenstein condition on $I_\Sigma$.

## Rank estimate

The same plane gives a bound on $h_e$. The restricted partial derivatives have no common projective zero. Three general linear combinations form a regular sequence of degree $a=2d-1$ in three variables, and their ideal is contained in the defining ideal of $Q$. Thus $Q$ is a quotient of an Artinian complete intersection of type $(a,a,a)$, and

$$
\begin{aligned}
k=h_{3d-3}
&\le[t^{3d-3}](1+t+\cdots+t^{2d-2})^3\\
&=\binom{3d-1}{2}-3\binom d2\\
&=3d^2-3d+1.
\end{aligned}
\tag{10}
$$

The coefficient formula has no higher inclusion–exclusion terms because $3d-3<2(2d-1)$. At $d=4$, (9) and (10) give $N>4k$ and $k\le37$. Equation (5) gives (2), and integrality gives $N\ge4k+1$, proving (3).

## Scope

The proof covers every nodal branch octic in $\mathbf P^3$ for which a projective small resolution of the double cover exists. In particular, it places no restrictions on the number of exceptional relations or on individual circuit supports. It does not apply directly to double octics branched along plane arrangements: those branch divisors have nonisolated singularities, and the smooth models obtained by their resolution need not be small resolutions of nodal double solids.

The same argument proves (9)–(10) for nodal double solids of arbitrary even branch degree, although only degree eight is Calabi–Yau. The finite degree-six anticanonical cover constructed in [the cover note](anticanonical-degree-six-cover.md) has neither this double-cover presentation nor the verified postulation input (6). No node-versus-rank inequality for that family is inferred here.
