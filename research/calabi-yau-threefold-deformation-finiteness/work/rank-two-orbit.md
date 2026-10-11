# Rank-two birational orbit

Later continuation: [algebraic boundedness of each strict CY deformation class](quotient-cone-action.md) upgrades the finite-class conclusions below to boundedness without simple connectedness. The model-finiteness hypotheses remain necessary inputs.

## Status

The unrestricted smooth projective birational orbit of a strict Calabi–Yau threefold of Picard rank two is not settled by the rank-two cone results checked here. There is a sharp proved case: **an infinite birational automorphism group gives finitely many smooth projective birational models up to isomorphism**. The unresolved direction in this approach is a finite birational automorphism group with potentially infinitely many distinct chambers.

[Lazić–Peternell, Theorem 1.4 and Theorem 4.5](https://arxiv.org/html/1207.3653) prove the full effective cone conjecture when \(\operatorname{Bir}(X)\) is infinite. Their Lemma 4.4 places the nonzero effective movable cone in the big cone. A projectivized fundamental domain is then compact inside the big cone; local finiteness of chambers leaves finitely many model orbits. The finite-group case gives only their weak cone conjecture, whose fundamental cone need not be rational. Their definition does not impose simple connectedness. Oguiso's finiteness theorem concerns \(\operatorname{Aut}(X)\), not \(\operatorname{Bir}(X)\), in odd dimension.

The distinction is also made in the introduction of [Ito–Lai–Wang, *The movable cone of Calabi–Yau threefolds in ruled Fano manifolds*](https://arxiv.org/abs/2205.15756): their results settle specified complete-intersection families, while the finite-birational-group cone case remains open. This is not a proof that model finiteness itself is logically equivalent to the full cone conjecture; it records exactly which known theorem supplies finiteness and where that theorem stops.

For a **fixed simply connected** rank-two threefold, the apparently weaker target does not circumvent the issue:

\[
\begin{aligned}
&\text{finitely many deformation classes in its smooth birational orbit}\\
&\quad\Longleftrightarrow
\text{finitely many isomorphism classes in that orbit}.
\end{aligned}
\tag{1}
\]

The reverse implication is immediate. For the forward implication, deformation preserves the integral cubic and \(c_2\) forms, so there are only finitely many pairs of such data. [Wilson, Theorem 0.3](https://arxiv.org/abs/1706.01268) bounds the threefolds with each pair. Their finite union has a uniform ample-volume bound, and [Szendrői, Corollary 4.4](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf) then gives finite isomorphism types in the fixed birational class. Simple connectedness is retained because it is part of Wilson's stated scope.

## Directed wall calculation

The following calculation makes the possible infinite-chain mechanism more specific. It uses neither simple connectedness nor a cone conjecture.

Consider a chain

\[
X_0\dashrightarrow X_1\dashrightarrow X_2\dashrightarrow\cdots
\]

of smooth projective rank-two strict Calabi–Yau threefolds obtained by successively crossing adjacent flop walls, without crossing back. Identify their free divisor lattices by strict transform. Their marked nef chambers are intervals in the projectivized movable cone, and the chain moves monotonically through those intervals.

Let \(\ell_i\) be the primitive integral curve functional for the flop from \(X_i\) to \(X_{i+1}\), oriented to be positive on the ample cone of \(X_i\). Let \(n_{i,d}\) be the nonnegative integral multiplicities of the local \((-1,-1)\)-curve classes \(d\ell_i\), and set

\[
M_i=\sum_{d>0}n_{i,d}d\geq1,
\qquad
N_i=\sum_{d>0}n_{i,d}d^3\geq1.
\]

Write \(F_i(D)=D^3_{X_i}\) and \(c_i(D)=c_2(X_i)\cdot D\). The standard flop formulas are

\[
F_{i+1}=F_i-N_i\ell_i^3,
\qquad
c_{i+1}=c_i+2M_i\ell_i.
\tag{2}
\]

They are recorded with their local-deformation interpretation in [Wilson, §1, equation (1)](https://arxiv.org/html/1706.01268v8#S1), following his earlier work on flops and Gromov–Witten invariants. The formulas hold on the free lattice; torsion does not affect the pairings.

### Integral endpoint

Suppose that a chain of \(m\) steps ends at \(X_m\), and that an integral nef class \(R\) on \(X_m\) lies strictly beyond every wall crossed. Thus \(\ell_i(R)\leq-1\) for \(0\leq i<m\). Nef \(c_2\)-positivity and (2) give

\[
0\leq c_m(R)
=c_0(R)-2\sum_{i<m}M_i|\ell_i(R)|.
\]

Consequently

\[
m\leq\sum_{i<m}M_i
\leq\sum_{i<m}M_i|\ell_i(R)|
\leq\frac{c_0(R)}2.
\tag{3}
\]

For an ample integral endpoint, all the strict inequalities against the crossed walls are automatic. This is the directed-flop length estimate already used in the proof of Wilson's Proposition 1.1. Its limitation is equally explicit: it requires control of the integral endpoint class, not merely control of the rank of the lattice.

### Infinite endpoint

For an infinite chain, choose ample classes \(A_n\) in the successive chambers on one fixed affine normalization of the movable cone. They converge to a nonzero boundary class \(R\). Every earlier wall strictly separates \(R\) from the initial chamber, so \(\ell_i(R)<0\).

Fix \(k\), and let \(n>k\). All terms \(\ell_i(A_n)\), for \(i<n\), are negative. Omitting the later negative terms from the \(c_2\) formula gives

\[
0\leq c_n(A_n)
\leq c_0(A_n)+2\sum_{i<k}M_i\ell_i(A_n).
\]

First let \(n\to\infty\), and then \(k\to\infty\). We obtain

\[
\boxed{\displaystyle
\sum_{i\geq0}M_i|\ell_i(R)|\leq\frac{c_0(R)}2.}
\tag{4}
\]

In particular, **the accumulation ray is irrational**. If it were rational, scaling \(R\) to a primitive integral vector would make every \(|\ell_i(R)|\) a positive integer, contradicting (4). This is a rank-two limiting consequence of the finite directed-flop estimate.

The ray is also non-big: the chamber decomposition is locally finite in the big cone, by [Kawamata, Theorem 2.6](https://arxiv.org/html/alg-geom/9701006). Thus \(\operatorname{vol}(R)=0\). Volume is invariant under small birational maps and continuous on the real divisor space; see [Ein–Lazarsfeld–Mustaţă–Nakamaye–Popa, Corollary 2.6](https://intlpress.com/site/pub/files/_fulltext/journals/pamq/2005/0001/0002/PAMQ-2005-0001-0002-a008.pdf). For fixed \(k<n\), equation (2) therefore gives

\[
\operatorname{vol}(A_n)=F_n(A_n)
\geq F_0(A_n)+\sum_{i<k}N_i|\ell_i(A_n)|^3.
\]

Taking the same two limits yields

\[
\boxed{\displaystyle
\sum_{i\geq0}N_i|\ell_i(R)|^3\leq-F_0(R),
\qquad F_0(R)<0.}
\tag{5}
\]

No equality with the infinite series is claimed. The argument only needs inequalities for fixed finite initial segments and continuity of volume.

Thus any infinite directed chain requires summably good integral approximations to an irrational non-big ray at which the **initial intersection cubic is negative**. This does not contradict positivity of volume: outside the initial nef chamber, intersection cube and volume are different functions. Two immediate sufficient conditions for finitely many marked chambers are that both movable boundary rays are rational, or that the initial cubic is nonnegative on both boundary rays. Every marked model is reached by a path in the chamber interval, and an infinite collection would give an infinite path in one direction.

If both boundary rays have primitive integral generators \(R_-\) and \(R_+\), (3) also gives the quantitative bound

\[
\#\{\text{marked nef chambers}\}
\leq1+\left\lfloor\frac{c_0(R_-)}2\right\rfloor
+\left\lfloor\frac{c_0(R_+)}2\right\rfloor.
\tag{6}
\]

Indeed, once finiteness is known, each terminal chamber contains the corresponding movable boundary ray in its nef closure. Apply (3) to the paths from the initial chamber in the two directions. A family-level bound from (6) still requires control of the primitive boundary generators; rationality alone gives no uniform control of their lattice height.

## Chern pairing as a sufficient bound

There is a further numerical target for a bounded rank-two source family. Choose source polarizations \(H\) with \(H^3\) and \(c_2(X)\cdot H\) ranging through finite sets. On a target model \(Y\), write \(D\) for the strict transform of \(H\).

Use the path of adjacent chambers from \(X\) to \(Y\) without backtracking. The source class lies on the positive side of every crossed wall, so \(a_i=\ell_i(H)\) is a positive integer. Put

\[
t=\frac{c_2(Y)\cdot D-c_2(X)\cdot H}{2}
=\sum_{i,d}n_{i,d}d a_i.
\]

The same wall formulas imply

\[
0\leq H^3-D_Y^3
=\sum_{i,d}n_{i,d}(d a_i)^3
\leq t^3.
\tag{7}
\]

The last inequality is the elementary inequality \(\sum b_j^3\leq(\sum b_j)^3\) for positive integers, counting multiplicities.

Therefore a uniform upper bound on the **marked pairing** \(c_2(Y)\cdot D\) gives only finitely many pairs \((D_Y^3,c_2(Y)\cdot D)\). The divisor \(D\) is big and movable. For simply connected threefolds, Wilson's Proposition 1.1 states that fixing these two numbers bounds the threefold. Hence such a Chern-pairing bound is sufficient for boundedness of the full saturation of the bounded source family.

This is a sufficient condition, not a necessary one: an infinite sequence of marked chambers can revisit finitely many unmarked varieties while the marked transforms of \(H\) become arbitrarily large. The known infinite-birational-group examples have exactly this kind of distinction. A bound on the number or local type of curves in one flop likewise does not bound (7) along the full chain.

## Formal obstruction

The inequalities above do not by themselves force eventual repetition of the integral cubic. The separate [formal rank-two fan construction](formal-rank-two-fan.md) gives an explicit bi-infinite integral chamber fan with fixed flop multiplicity twelve, integral Riemann–Roch, positive \(c_2\) on each chamber, Hodge-index signature, and a continuous piecewise-cubic volume vanishing at its two irrational boundary rays. Its cubic discriminants and minimum positive integral chamber cubes are nevertheless unbounded.

This is a numerical construction, not a sequence of projective Calabi–Yau threefolds. Its role is to exhibit a concrete mechanism left open by the listed numerical inputs. A fixed global cubic can be added to every chamber polynomial without changing any flop jump, while destroying the periodicity of the cubics up to integral change of basis. A successful finiteness argument must use a geometric condition that rules out such behavior for actual threefolds.

## Family consequence

The new [generic-model proposition](generic-orbit.md) proves that a smooth source family whose geometric generic fiber has finitely many smooth birational models has only finitely many deformation classes in its entire fiberwise birational saturation. In particular, this applies when the generic Picard-rank-two fiber has infinite birational automorphism group. It requires no simple connectedness. For simply connected rank-two source families, Wilson's fixed-form boundedness further upgrades that conclusion to boundedness of the saturation.

The remaining general problem is the actual geometry of finite-birational-group rank-two fibers. The special two-column Fano template already resolved in [the explicit orbit calculation](flop-volume.md) has a uniform bound and cannot realize the formal obstruction above.
