# Integral movable selection and Chern-null recurrence

Date: 2026-10-22. Scope corrected: 2026-10-27. Status: deductions concerning the sufficient selection criterion of [small-wall-nef-trace-production.md](small-wall-nef-trace-production.md), pending independent review. The recurrence and closed-movable statements are unchanged. Only the extension from movable to all pseudoeffective divisors is now conditional on a prime Chern floor, following [the Type III source correction](pseudoeffective-chern-flop-bound.md#the-prime-divisor-chern-floor).

## Result

Write $\Lambda=N^1(X)_{\mathbf Z}$, $c(D)=c_2(X)D$, and $F(D)=D^3$ for a smooth strict projective Calabi–Yau threefold $X$. The sufficient Hodge-selection criterion under investigation is an integral nonzero class

$$
D\in\overline{\operatorname{Mov}}^1(X),\qquad
F(D)\le0,\qquad c(D)\le C,
\tag{1}
$$

with one constant $C$ for the collection being considered. The previous note proves that such a class reaches a nef model in at most $\lfloor C/2\rfloor$ negative flops and either gives a fibration or has positive integral movable volume at most $C^3/8$.

There are two different arithmetic difficulties near an irrational nef null direction, and denominator growth describes only the first.

* At a nef null direction $\alpha$ with $c(\alpha)>0$, any sequence of distinct integral classes whose directions approach $\alpha$ has unbounded Chern degree.
* At a nef null direction $\alpha$ with $c(\alpha)=0$, integral **ample** approximations with exactly constant Chern degree always exist. Their cubes grow positively at a precise rate. Thus even removing Chern-degree and integrality escape does not make these approximations satisfy the nonpositive-cube condition in (1).

The second statement holds on every fixed $X$ admitting the indicated real class and for every initial integral ample divisor. It is a general recurrence theorem, not an example computation.

There is also a separate divisibility obstruction. In the nonfibred residual class of Picard rank greater than $36$, all nonzero rational closed movable classes have strictly positive Chern degree. The divisibility of the integral functional $c$ is therefore a lower bound for every candidate in (1). If the additional prime-floor hypothesis $c(E)\ge-6$ holds for every prime on the chosen model, divisibility greater than six forces $c$ to be nonnegative on the **entire pseudoeffective divisor cone**. That all-prime hypothesis is not established in unrestricted Type III scope.

## The positive-Chern direction

Fix a norm on $N^1(X)_{\mathbf R}$ and normalize $\alpha$ by $\|\alpha\|=1$. If $c(\alpha)>0$, continuity gives a neighbourhood $U$ of its direction with

$$
c(v)\ge\tfrac12c(\alpha)\|v\|
\qquad\text{whenever }v/\|v\|\in U.
\tag{2}
$$

There are only finitely many lattice vectors of bounded norm. Consequently, every sequence of distinct integral vectors with directions tending to $\alpha$ has $c(D_j)\to\infty$ after taking a subsequence of increasing norm. More explicitly, the candidates in this neighbourhood with $c(D)\le C$ have

$$
\|D\|\le\frac{2C}{c(\alpha)},
\tag{3}
$$

so there are only finitely many of them on this fixed $X$. This statement does not require nefness or movability of the approximants.

Thus arbitrarily fine arithmetic approximation at a positive-Chern null ray cannot produce an unlimited supply of bounded-Chern candidates. A uniform theorem in that sector would have to select among finitely many lattice points in a model-dependent bounded region, with new control of that region and its movable intersection.

## Exact fixed-Chern recurrence

**Proposition.** Suppose

$$
0\ne\alpha\in\operatorname{Nef}(X),\qquad
\alpha^3=0,\qquad c(\alpha)=0.
\tag{4}
$$

For every integral ample divisor $H$ there are integers $q_j\to\infty$ and integral ample divisors $D_j$ such that

$$
\frac{D_j}{q_j}\longrightarrow\alpha,
\qquad c(D_j)=c(H),
\tag{5}
$$

and the following exact leading asymptotics hold:

$$
\begin{cases}
D_j^3/q_j^2\longrightarrow3\alpha^2H>0,
&\alpha^2\not\equiv0,\\[2mm]
D_j^3/q_j\longrightarrow3\alpha H^2>0,
&\alpha^2\equiv0.
\end{cases}
\tag{6}
$$

In particular, $D_j^3\to+\infty$ despite the exact fixed integral Chern degree.

**Proof.** Elementary simultaneous Diophantine approximation in a lattice gives $q_j\to\infty$ and $\lambda_j\in\Lambda$ with

$$
e_j:=\lambda_j-q_j\alpha\longrightarrow0.
\tag{7}
$$

For completeness, subdividing the compact torus $N^1(X)_{\mathbf R}/\Lambda$ into small boxes and comparing two of the points $0,\alpha,2\alpha,\ldots$ produces an integer multiple arbitrarily close to the origin. If the resulting integers stay bounded, one nonzero integer multiple already belongs to the lattice, and its increasing multiples give (7) exactly. Otherwise choose a subsequence tending to infinity.

Since $c$ is integral on $\Lambda$ and $c(\alpha)=0$, the integers $c(\lambda_j)=c(e_j)$ tend to zero. They are therefore exactly zero for all sufficiently large $j$.

Set $D_j=H+\lambda_j=q_j\alpha+(H+e_j)$. The class $H+e_j$ is ample for large $j$, because the ample cone is open. Adding the nef class $q_j\alpha$ preserves ampleness. Every lattice class has a Cartier representative, so the $D_j$ are integral ample divisors, and (5) follows.

Finally,

$$
D_j^3
=3q_j^2\alpha^2(H+e_j)
+3q_j\alpha(H+e_j)^2+(H+e_j)^3.
\tag{8}
$$

If $\alpha^2\not\equiv0$, its intersection with an ample divisor is strictly positive, and division by $q_j^2$ proves the first limit in (6). If $\alpha^2\equiv0$, division by $q_j$ proves the second. Nonzero nefness implies $\alpha H^2>0$. $\square$

The approximating divisors themselves are integral; their Chern degrees do not merely remain bounded after normalization. Hence this obstruction is stronger than saying that rational approximants require increasing denominators. It isolates the independent failure of the sign condition $D^3\le0$.

The construction uses an ample translate of recurrent lattice points. It does not rule out a different sequence of integral movable classes on the nonpositive side of the cubic, and it does not supply such a sequence.

## Necessary degeneration of a bounded offset

There is a restriction on every bounded-offset attempt, not only on the preceding ample translate. Keep (4), and suppose

$$
D_j=q_j\alpha+\beta_j\in\overline{\operatorname{Mov}}^1(X),
\qquad q_j\to\infty,
\qquad D_j^3\le0,
$$

where the $\beta_j$ lie in a bounded subset of $N^1(X)_{\mathbf R}$. Pass to a subsequence with $\beta_j\to\beta$. Then

$$
\boxed{
\alpha^2\not\equiv0\Longrightarrow\alpha^2\beta=0,
\qquad
\alpha^2\equiv0\Longrightarrow\alpha\beta^2=0.}
\tag{8a}
$$

For the first assertion, divide the cube expansion by $q_j^2$. Its limit is $3\alpha^2\beta\le0$. On the other hand, $\alpha^2D_j=\alpha^2\beta_j\ge0$, because $D_j$ is pseudoeffective and $\alpha$ is nef. Thus the limit is zero.

For the second assertion, divide by $q_j$. The limit is $3\alpha\beta^2\le0$. A closed movable divisor satisfies $\alpha D_j^2\ge0$: for a rational movable class, intersect two general divisors in a complete movable multiple to obtain an effective curve cycle, then pair it with the nef class $\alpha$; approximation proves the real closed-cone assertion. Since $\alpha^2\equiv0$, this pairing equals $\alpha\beta_j^2$, proving the reverse inequality in the limit.

In particular, no accumulation offset can be ample. Any bounded-offset method satisfying (1) must approach the indicated degenerate intersection locus, rather than remain inside a fixed compact subset of the ample cone. This is a necessary condition on such a method, not a proof that degenerate offsets cannot occur.

## No movable differences in the high-rank residual

Assume now $\rho(X)>36$ and that no smooth projective Calabi–Yau model birational to $X$ admits a fibration. Then

$$
\overline{\operatorname{Mov}}^1(X)\cap\Lambda\cap c^\perp=\{0\}.
\tag{9}
$$

Indeed, [small-wall-nef-trace-production.md](small-wall-nef-trace-production.md) proves that a real Chern-null movable class is already nef. A nonzero rational nef class is semiample under the accepted input. If it is nonbig, it supplies a fibration. If it is big, the birational $c_2$-contraction classification, in the precise scope recorded in [nef-lattice-budget.md](nef-lattice-budget.md#geometry-of-the-null-face), gives $\rho\le36$; the infinite-fundamental-group class has an even smaller bound. Both alternatives are excluded.

Therefore distinct integral ample classes with the same Chern degree are incomparable under the closed movable cone:

$$
D_i-D_j\notin\overline{\operatorname{Mov}}^1(X)
\quad\text{and}\quad
D_j-D_i\notin\overline{\operatorname{Mov}}^1(X).
\tag{10}
$$

This applies in particular to the fixed-Chern recurrent sequence above. Taking differences of its increasingly long integral approximants cannot recover a movable Chern-null direction. Failure of the difference to be movable is an actual geometric obstruction, even though its normalized direction can approach the nef ray.

## Divisibility and the prime floor

Suppose $c$ is not identically zero, and let

$$
m_X=\gcd\{c(D):D\in\Lambda\}>0.
$$

Riemann–Roch gives $2D^3+c(D)\in12\mathbf Z$, so $m_X$ is even. Under the residual assumptions of the previous section, every nonzero integral closed movable class has

$$
c(D)\ge m_X.
\tag{11}
$$

In particular, a uniform criterion (1) on prescribed starting models requires $m_X\le C$ on those models. This is a genuine lattice divisibility invariant and cannot be improved by selecting a more accurate rational approximation within that lattice.

The divisibility $m_X$ is not invariant under flops. If the selection is allowed on any smooth flop model, the corresponding necessary quantity is the minimum of $m_{X'}$ over those models, which exists because the values are positive integers. No bound for this minimum is asserted here.

For this section's extension to the effective cone, assume

$$
(\mathrm{PF}_X)\qquad c(E)\ge-6\quad\text{for every prime divisor }E\subset X.
$$

The [corrected prime-divisor Chern-floor proof](pseudoeffective-chern-flop-bound.md#the-prime-divisor-chern-floor) verifies this for primes with its specified endpoint geometry, but leaves arbitrary vertically nonnormal Type III endpoints untreated. Under this explicit assumption,

$$
\boxed{
(\mathrm{PF}_X)\ \text{and}\ m_X>6\quad\Longrightarrow\quad
c(E)\ge0\text{ for every prime }E
\quad\Longrightarrow\quad
c\ge0\text{ on }\overline{\operatorname{Eff}}^1(X).}
\tag{12}
$$

The first implication uses that $c(E)$ is a multiple of $m_X$; the second follows by positive linear combinations and closure. By the divisor–curve duality of [Boucksom–Demailly–Păun–Peternell, Theorems 2.2 and 2.4](https://arxiv.org/pdf/math/0405285#page=6), this places $c_2(X)$ in the closed movable **curve** cone.

Conversely, a negative-Chern prime for which the floor is known forces the divisibility on that model to be at most six. A negative prime outside the covered endpoint class does not give that bound by the present argument. Even a covered negative prime does not itself produce a small positive-Chern movable divisor: its movable positive part may vanish. Thus the conditional prime-floor split still leaves the movable selection problem intact.

If the minimum divisibility over the birational class exceeds six and $(\mathrm{PF}_{X'})$ holds on every smooth flop model $X'$, conclusion (12) holds on every such model. Numerical dual-cone membership alone does not supply an effective curve representative. Without the floor assumption, this all-model conclusion remains unproved here.

## What an actual small contraction does not supply

Let $f:X\to Y$ be a projective small contraction, let $A$ be ample Cartier on $Y$, and put $P=f^*A$. Every nonzero rational closed movable class $D$ satisfies

$$
P^2D>0.
\tag{13}
$$

The rational closed-movable realization theorem in [small-wall-nef-trace-production.md](small-wall-nef-trace-production.md) gives an effective nonzero multiple $mD$. Projection formula gives $mP^2D=A^2f_*(mD)>0$: a small map contracts no prime divisor, and a nonzero effective Weil divisor has strictly positive degree against $A^2$. This argument does not need the pushforward to be Cartier.

Consequently a class numerically supported only in a relative direction, with $P^2D=0$, cannot be a nonzero movable selection. Solving bounded integral intersection conditions against the exceptional small rays still requires a positive component measured on the contraction target. Neither the primitive curve functionals nor the prime-divisor Chern floor bounds the Chern degree of that additional component.

## Next geometric requirement

The two approximation regimes have different precise limitations. Positive-Chern null rays allow only finitely many bounded-Chern lattice candidates locally. Chern-null rays admit exact bounded-Chern ample recurrence, but its leading cubic is positive and unbounded; taking movable differences is excluded in the high-rank nonfibred residual. These conclusions require no prime floor. Large divisibility imposes the further all-prime nonnegativity branch (12) only under $(\mathrm{PF}_X)$.

There is now a sufficient symmetry mechanism: [birational-unipotent-fibration.md](birational-unipotent-fibration.md) proves that an infinite-order birational self-map of spectral radius one produces a nonzero integral closed movable class of volume zero, hence a fibred smooth flop model and the known Hodge bound. Arbitrary small-wall accumulation does not supply that self-map. The same note proves that a nonfibred model whose Chern-null nef face spans at most one dimension has finite regular automorphism group, further restricting symmetry-based selection in that sector.

Further face geometry is recorded in [chern-null-face-singular-quadric.md](chern-null-face-singular-quadric.md). If every class of the Chern-null nef face is nonbig and its span has dimension $d\ge2$, that span has rank-one pairwise multiplication and forces a singular quadric of dimension $d-2$. These identities do not assume a rational span or saturation by the Lorentz cone. In the nonfibred class they also yield finite regular automorphism group for $\rho\le3$; the alternative with a big Chern-null nef class belongs to the separately bounded classified branch.

A successful selection theorem must therefore supply integral classes on the nonpositive side of the **actual fixed-model cubic** inside the closed movable cone, with a bound on their positive Chern degree. The existence of small walls, high-rank weak approximation on the cubic, a negative-Chern prime, or a bounded-Chern ample recurrence does not by itself supply that simultaneous geometry. No uniform selection theorem or counterexample to the Hodge bound is obtained here.
