# Conductor of a null rational ruling

Date: 2026-10-14. Status: a new geometric consequence of the established Chern-null surface-positivity theorem, pending independent review. It constrains an actual curve family; it does not prove that such a family exists.

## Result

Let $g:X\to Y$ be a projective smooth crepant resolution of a projective $\mathbf Q$-factorial canonical threefold with $K_Y\sim0$. Let $D$ be a nef rational Cartier divisor satisfying

$$
\nu(D)=2,\qquad c_2(X)g^*D=0.
\tag{1}
$$

Suppose a nonconstant algebraic one-parameter family of generically irreducible rational curves $C_t$ sweeps a prime divisor $S\subset Y$, with

$$
DC_t=0,\qquad D|_S\not\equiv0.
\tag{2}
$$

The curves here are distinct cycles, rather than different parametrizations of one curve. In particular the hypotheses apply to a one-dimensional Chow family with general member an integral rational curve. Let $S_X$ be the strict transform of $S$, let $h:T\to S_X$ be a resolution of its normalization, and put

$$
N=g^*D,\qquad L=h^*(N|_{S_X}).
$$

Then the following hold.

* There is a morphism $f:T\to B$ to a smooth projective curve, with general fibre $F\simeq\mathbf P^1$, such that $L\equiv aF$ for a positive rational number $a$.
* The divisor $S_X$ is nonnormal. If $C_T$ is the strict transform of its normalization conductor, then

    $$
    \boxed{C_TF=2.}
    \tag{3}
    $$

* A general $F$ avoids the inverse image of $\operatorname{Exc}(g)$. Every horizontal conductor component descends to a curve in the nonnormal locus of $S$ whose generic point lies in $Y_{\mathrm{reg}}$ and whose $D$-degree is positive.

Consequently $S$ itself is nonnormal. An actual one-parameter family as in (2) cannot have a normal swept surface. No extremality or contraction of its initial curve class is assumed.

The absence of all $D$-trivial primes on the reduced model supplies the second hypothesis in (2). Neither failure of semiampleness nor finiteness of $\pi_1(Y_{\mathrm{reg}})$ is needed for this conditional result.

## Ruling on the normalization

The general $C_t$ is not contained in the exceptional image of $g$, since the family sweeps a divisor. Its strict transform is rational and sweeps $S_X$. Taking strict transforms again gives a moving family of rational curves $F_t$ on the smooth surface $T$ with

$$
LF_t=0.
$$

The class $L$ is nef and nonzero. Nonvanishing follows from $D|_S\not\equiv0$ and the projection formula for the proper birational map $T\to S$.

The moving class $[F_t]$ is nef: for any fixed curve on $T$, choose another family member and use nonnegative intersection of distinct effective curves. In particular $F_t^2\ge0$. If $L^2>0$, the Hodge index theorem would give $F_t^2<0$, a contradiction. Thus $L^2=0$. Applying the same theorem to the nonzero null class $L$ gives

$$
F_t^2=0,\qquad L\equiv aF_t\quad(a>0).
\tag{4}
$$

Distinct general members consequently have zero intersection and are disjoint. They define a ruling $f:T\to B$. One can construct it from the normalized universal family over the compactified Chow parameter: evaluation is birational, and a curve contracted by evaluation cannot dominate the parameter, since that would make all general members pass through one point. Thus the parameter map descends to $T$. After Stein factorization, $B$ is a smooth projective curve and the general fibre is the general rational member, hence is a smooth $\mathbf P^1$. This proves the first conclusion.

## Zero normal degree

Projection formula and $L^2=0$ give $D^2S=0$. [Chern-null surface positivity, the numerical-dimension-two conclusion](chern-null-surface-positivity.md#numerical-dimension-two) therefore gives

$$
DS^2=0.
\tag{5}
$$

For every $g$-exceptional prime $E$, [canonical Chern-null restriction](canonical-null-restriction.md#restriction-to-the-exceptional-prime) gives $N|_E\equiv0$. Hence $q_N(E,-)=0$, where $q_N(A,B)=NAB$. Writing the rational Cartier pullback as

$$
g^*S=S_X+\sum_j b_jE_j
$$

shows that

$$
N^2S_X=0,\qquad NS_X^2=DS^2=0.
\tag{6}
$$

Let $M=h^*(S_X|_{S_X})$. Combining (4) and (6),

$$
0=LM=a\,FM,
\qquad\text{so}\qquad MF=0.
\tag{7}
$$

This equality is stronger than saying merely that the ruling is $D$-null: its general curve has zero normal degree in the smooth threefold.

## Conductor degree

The divisor $S_X$ is Cartier in the smooth $X$, so it is Gorenstein and adjunction gives $K_{S_X}\sim S_X|_{S_X}$. Write $\eta:\overline S_X\to S_X$ for the normalization. Finite duality gives an effective conductor divisor $C$ with

$$
\eta^*K_{S_X}=K_{\overline S_X}+C.
\tag{8}
$$

The normalization and finite-duality calculation is recorded in [the surface normalization argument](singular-invariant-surface.md#导子与极小解消), using the [Stacks Project duality input](https://stacks.math.columbia.edu/tag/0BUK).

Every curve exceptional for $T\to\overline S_X$ has $L$-degree zero. By $L\equiv aF$, it is vertical for $f$. A general $F$ therefore avoids the entire exceptional locus of this surface resolution. Near $F$, formula (8) becomes

$$
M=K_T+C_T.
$$

Adjunction on the smooth ruled surface gives $K_TF=-2$. Equation (7) now yields

$$
0=MF=-2+C_TF,
$$

proving (3). In particular $C$ is nonzero, so $S_X$ is nonnormal.

If $C_{T,\mathrm{hor}}=\sum_j m_j\Gamma_j$ is its horizontal part, the precise degree condition is

$$
\sum_j m_j\deg(\Gamma_j\to B)=2.
\tag{9}
$$

It permits two sections, a bisection, or a section with coefficient two, with additional vertical conductor components allowed. This degree statement does not identify the analytic singularity type of the surface or assert that the conductor gluing respects the ruling.

## Descent to the canonical model

Let $Z\subset T$ be the inverse image of $\operatorname{Exc}(g)$ under $T\to S_X\hookrightarrow X$. It is a proper closed subset because $S_X$ is not $g$-exceptional. It has finitely many curve components and finitely many remaining points.

Every curve component $\Gamma\subset Z$ has $L\Gamma=0$. Indeed its image in $X$ is either a point, a curve contained in a $g$-exceptional prime $E$, or a one-dimensional exceptional component of $g$. The first case is immediate; the second follows from $N|_E\equiv0$; in the third case the image curve is contracted to a point by the proper birational morphism to normal $Y$, so the projection formula applies. These cases exhaust the exceptional locus without a purity assumption.

Thus every curve component of $Z$ is vertical for $f$, and the finitely many remaining points can also be avoided by a general fibre. It follows that

$$
F\cap Z=\varnothing
\quad\text{for general }F.
\tag{10}
$$

For a horizontal conductor component $\Gamma_j$, one has

$$
L\Gamma_j=a\,F\Gamma_j>0.
$$

It is therefore contracted by neither $h$ nor $g$, and its generic point lies outside $Z$. The local isomorphism supplied by $g$ there carries nonnormality of $S_X$ to nonnormality of $S$ inside $Y_{\mathrm{reg}}$. For its image curve $A_j\subset S$,

$$
\deg(\Gamma_j/A_j)\,DA_j=L\Gamma_j>0.
\tag{11}
$$

This proves the final assertion. The calculation uses Cartier adjunction only on smooth $X$; no adjunction formula without a different is asserted for the possibly non-Cartier divisor $S\subset Y$.

## Remaining geometric question

The [two-parameter theorem of Lazić–Oguiso–Peternell, Theorem 2.7](https://arxiv.org/pdf/1601.01273#page=7) concerns a compact irreducible two-dimensional family of generically irreducible null curves. Its surface case forces numerically trivial restriction, while its covering case forces semiampleness in numerical dimension two. A one-parameter ruling does not meet that hypothesis.

The present argument controls that one-parameter possibility: after removing $D$-trivial primes, a moving rational null curve must sweep a nonnormal surface with the degree-two conductor above. This produces a specific $D$-positive curve in the surface singular locus, even though the ruling curves are $D$-null.

The argument does not force a second curve family, a covering family on $Y$, or a fibration. In particular it supplies no additional consequence from finite $\pi_1(Y_{\mathrm{reg}})$ alone. Excluding this conductor configuration, or constructing an actual moving null family in the first place, remains a global problem.
