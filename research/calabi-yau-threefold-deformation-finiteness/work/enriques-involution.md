# Generic Enriques involution and a finite flop bound

## Result

Let \(X\) be a smooth projective strict Calabi–Yau threefold with \(\rho(X)=2\), and let \(f:X\to\mathbb P^1\) be a K3 fibration with connected fibers. Suppose that its generic K3 has a fixed-point-free involution defined over \(K=\mathbb C(\mathbb P^1)\).

As in [nonfree-involution.md](nonfree-involution.md#fiber-and-numerical-action), the generic involution extends to a regular involution \(\iota\) of \(X\), acting trivially on \(N^1(X)\). It is anti-symplectic on the three-form. Let \(e\) be the number of two-dimensional components of its fixed locus.

**Theorem.** If \(e>0\), then the entire absolute smooth birational orbit has finitely many marked nef chambers. More precisely,

\[
\#\{\text{marked nef chambers}\}
\leq1+\left\lfloor\frac{16}{e}-4\right\rfloor.
\tag{1}
\]

The same bound holds for the number of smooth projective birational models up to isomorphism. Every non-backtracking projective flop chain starting at \(X\) has length at most the right side of (1) minus one.

| Fixed surface count \(e\) | Maximum chain length | Maximum chamber count |
|---:|---:|---:|
| 1 | 12 | 13 |
| 2 | 4 | 5 |
| 3 | 1 | 2 |
| 4 | 0 | 1 |

The fixed surfaces are smooth Enriques supports of double fibers. The theorem permits arbitrary other singular or multiple fibers and has an actual \(e=2\) family, constructed below.

The full alternating deformation/birational closure of the \(e>0\) class has finitely many deformation classes and is bounded.

The case \(e=0\) remains outside this argument. It is nonempty even for simply connected rank-two examples: a construction below has exactly sixteen isolated fixed points and no fixed divisor. Its quotient is terminal with torsion canonical class, so the weak Fano quotient argument does not apply.

The theorem asserts finite chamber count. It does not establish that the remaining outer nef boundary is rational and semiample, and therefore does not by itself assert the Mori dream property.

## Initial fixed locus

The regularity argument uses only the rank-two lattice. If \(F=f^*(p)\) and \(A\) is ample, a generic fiber automorphism of order two satisfies

\[
\iota^*F=F,\qquad \iota^*A\equiv A+bF.
\]

The coefficient of \(A\) is one because its positive generic square is preserved; the involution relation gives \(b=0\). A small birational map preserving an ample class is regular by the section-ring Proj argument.

The involution on the generic K3 is anti-symplectic: a free involution has Enriques quotient. Hence \(\iota\) acts by \(-1\) on the holomorphic three-form. Its fixed locus consists of disjoint smooth surfaces and isolated points.

There is no horizontal fixed surface, because the generic involution is free. As proved in the preceding note, every fiber has irreducible support and is \(mS\) with \(m=1\) or \(2\).

A vertical fixed surface \(S\) cannot be a reduced fiber. At a general smooth point of a reduced fiber, the invariant base parameter gives transverse eigenvalue \(+1\); fixing \(S\) pointwise would then make every tangent eigenvalue \(+1\), contradicting the nontrivial involution. Thus \(2S\sim F\).

Such a fixed surface is smooth and satisfies

\[
2K_S\sim0,\qquad
\chi(\mathcal O_S)=1,\qquad
S^3=0.
\]

The first equality is adjunction and \(2S\sim F\); the second is threefold Riemann–Roch with \(c_2F=24\). The surface classification identifies \(S\) as an Enriques surface.

Write these fixed surfaces as \(S_1,\ldots,S_e\), and let \(N\) be the number of isolated fixed points. In particular,

\[
2S_i\sim F
\quad\text{for every }i.
\tag{2}
\]

The number \(e\) counts fixed surfaces, not all double fibers. A double fiber not fixed pointwise is not included.

## Lefschetz bound on every model

For an anti-symplectic involution on a strict Calabi–Yau threefold,

\[
\Lambda(\iota,\mathcal O_X)=2.
\]

The holomorphic fixed-point formula is [Atiyah–Singer III, equation (4.4), printed page 565](https://math.uchicago.edu/~shmuel/tom-readings/AS%20III.pdf#page=21). A fixed surface \(S\), with normal eigenvalue \(-1\), contributes

\[
\frac{c_2(X)S-S^3}{24},
\tag{3}
\]

and an isolated point contributes \(1/8\). The expansion yielding (3) is recorded in [degree-two-orbit.md](degree-two-orbit.md#lefschetz-calculation).

Initially \(S_i^3=0\) and \(c_2S_i=12\), so

\[
N+4e=16.
\tag{4}
\]

In particular \(e\leq4\).

Now let \(Y\) be any smooth projective marked birational model of \(X\). Conjugate the involution through the marking. Its numerical action is still the identity, so it is again regular. Smallness identifies the divisorial fixed loci with the strict transforms \(S_{i,Y}\); no new fixed divisor appears.

Each \(S_{i,Y}\) is a smooth surface birational to an Enriques surface. It is therefore the blowup of its minimal Enriques model at some number \(n_i\geq0\) of points, including possibly infinitely near points. Thus

\[
\chi(\mathcal O_{S_{i,Y}})=1,\qquad
K_{S_{i,Y}}^2=-n_i.
\]

Relation (2) persists under strict transform. All the \(S_{i,Y}\) are numerically equal, so their cubes, and hence all the \(n_i\), are equal. Denote their common value by \(n(Y)\). Adjunction and Noether's formula give

\[
S_{i,Y}^3=-n(Y),\qquad
c_2(Y)S_{i,Y}=12+2n(Y).
\tag{5}
\]

Let \(N(Y)\) be the number of isolated fixed points on \(Y\). Substituting (5) in (3) gives the identity

\[
\boxed{N(Y)+e\,n(Y)+4e=16.}
\tag{6}
\]

Consequently

\[
0\leq n(Y)\leq
\left\lfloor\frac{16}{e}-4\right\rfloor
\qquad(e>0).
\tag{7}
\]

This bound holds on every smooth marked model, including models on which the original fiber class is no longer nef.

## Monotonicity along the absolute fan

The original fiber ray \(F\) is a boundary ray of the movable cone and of the initial nef chamber. In rank two, chambers are angular intervals. After cancelling backtracking, a flop chain starting at this chamber moves monotonically away from \(F\).

At every wall in such a chain, orient the primitive contracted numerical curve class \(\eta\) positively on the chamber before the flop. Since \(F\) lies strictly on the earlier side of every wall,

\[
F\eta>0,\qquad S_i\eta>0.
\tag{8}
\]

The latter is a positive integer, because \(S_i\) remains Cartier on each smooth model.

Use the local threefold flop formula [Wilson, §1, equation (1)](https://arxiv.org/html/1706.01268v8#S1). For a divisor \(D\) and its transform \(D^+\),

\[
(D^+)^3=D^3-\sum_{d>0}n_d(dD\eta)^3,
\qquad
c_2(Y^+)D^+=c_2(Y)D+2\sum_{d>0}n_d(dD\eta),
\tag{9}
\]

where the integers \(n_d\) are nonnegative and at least one is positive for a nontrivial flop. Only this local transformation formula is used; it does not require the simple-connectedness assumption of Wilson's separate boundedness theorem.

Apply (9) to \(S_i\). Equations (5) and (8) show

\[
n(Y^+)-n(Y)
=\sum_{d>0}n_d(dS_i\eta)^3
\geq1.
\tag{10}
\]

Thus every new chamber consumes at least one unit of the finite bound (7), proving the chain-length bound in (1).

There is also a stronger restriction on each wall. The constant identity

\[
2S_i^3+c_2S_i=12
\]

on both sides of the flop gives, by (9),

\[
\sum_{d>0}n_d
\bigl((dS_i\eta)^3-dS_i\eta\bigr)=0.
\]

Each summand is nonnegative by (8), so every contributing value satisfies

\[
dS_i\eta=1.
\tag{11}
\]

In particular only \(d=1\) contributes, \(S_i\eta=1\), and the increase of \(n(Y)\) is the corresponding \(n_1\). This is a statement about the local deformation multiplicities in the flop formula; it is not an assertion that every actual flop consists of disjoint ordinary curves.

Every smooth projective birational model is reached by a projective flop sequence, and these flops remain smooth in dimension three; the latter is also recalled immediately before (9) in Wilson's §1. Rank two and the endpoint \(F\) make the full chamber graph an interval starting at the original chamber. Cancelling backtracking therefore reaches every chamber by a chain counted above. This proves the bound on the entire absolute orbit.

## An actual class with two fixed surfaces

The \(e>0\) class is nonempty. The following construction is direct.

Let \(\theta\) act on \(\mathbb P^5\), with coordinates \(u_1,u_2,u_3,v_1,v_2,v_3\), by

\[
\theta(u,v)=(u,-v).
\]

Choose two general invariant quadrics whose common zero locus

\[
V\subset\mathbb P^5
\]

is smooth. Then \(V\) is the degree-four index-two Fano threefold. Its fixed locus consists of four points in each of the two fixed planes \(\mathbb P^2_u,\mathbb P^2_v\), hence eight points in total.

Choose general invariant quadratic sections \(A,C\) on \(V\), nonzero at all these eight points, and define

\[
Z=\{s^2A(x)+t^2C(x)=0\}
\subset\mathbb P^1_{[s:t]}\times V.
\tag{12}
\]

The invariant quadratic system on \(V\) is basepoint free, since it includes all coordinate squares. The system in (12) is consequently basepoint free as well. Bertini gives a smooth \(Z\), and the two fibers \(s=0\), \(t=0\) are smooth K3 surfaces. They contain no \(\theta\)-fixed point.

Adjunction gives \(K_Z=0\). The hypersurface has ample class \((2,2)\), so Lefschetz gives

\[
\pi_1(Z)=1,\qquad \rho(Z)=2.
\]

The same cohomology comparison gives strictness. The involution \(\theta\) has exactly sixteen isolated fixed points on \(Z\): above each of the eight fixed points of \(V\), equation (12) has two distinct solutions with \(st\ne0\).

There is also the base involution

\[
\alpha([s:t],x)=([s:-t],x).
\]

Both \(\theta\) and \(\alpha\) act by \(-1\) on the three-form. For \(\theta\), this follows at one of its isolated fixed points; for \(\alpha\), it follows along either fixed K3 fiber. They commute, and their product \(\tau=\theta\alpha\) acts freely: a fixed point would lie in one of the two base-fixed fibers and also be fixed by \(\theta\), which was excluded.

Therefore

\[
X=Z/\langle\tau\rangle
\]

is a smooth strict Calabi–Yau threefold. The action on the two numerical divisor generators is trivial, so \(\rho(X)=2\), and \(\pi_1(X)\cong\mathbb Z/2\).

The map to \(\mathbb P^1/\langle\alpha\rangle\) is a K3 fibration with two double Enriques fibers. The induced involution \(\iota\) from \(\theta\) fixes both reduced Enriques fibers pointwise. Its remaining fixed locus consists of the sixteen \(\theta\)-fixed points paired by \(\tau\), giving eight isolated points. The generic involution is free and is defined over the original quotient base field.

Thus this family has \(e=2,N=8\), and is covered by the five-chamber bound. No claim that the bound is sharp is made.

## The zero-divisor case is real

For \(e=0\), equation (6) says only

\[
N(Y)=16
\]

on every smooth model. It provides no growing quantity to bound a chain.

An explicit rank-two example has this behavior. Keep \(\theta(u,v)=(u,-v)\), choose one smooth invariant quadric \(Q^4\subset\mathbb P^5\), and take two general invariant divisors of class \((1,2)\) on \(\mathbb P^1\times Q^4\). Their complete intersection \(X\) is smooth by basepoint freeness and Bertini. Adjunction and the ample complete-intersection Lefschetz theorem give a simply connected strict Calabi–Yau threefold with \(\rho(X)=2\).

The fixed locus of the ambient involution consists of two surfaces \(\mathbb P^1\times C\), where each \(C\) is a smooth conic. Each defining divisor restricts to class \((1,4)\) on such a surface. Two general restrictions meet transversely in eight points, hence

\[
\operatorname{Fix}(\iota)=16\text{ isolated points}.
\]

The generic K3 fiber is a complete intersection of three quadrics and avoids both fixed planes; its involution is therefore free. This supplies an actual \(e=0\) example over the original generic field, with no extra Picard rank and no nontrivial finite étale cover of the total space.

For such an involution, the quotient has sixteen terminal singularities of type \(\frac12(1,1,1)\), as in [Favale, Proposition 2.2](https://arxiv.org/html/1306.3555#S2.SS1) and [Lee, Theorem 2.5](https://arxiv.org/html/2111.11125#S2). The quotient has Picard number two and

\[
2K_Y\sim0,\qquad K_Y\not\sim0.
\]

The canonical index is two, and \(-K_Y\) is not big. Thus the finite quotient exists with the right Picard number, but it is a terminal variety with torsion canonical class rather than a Fano-type target. The finite-cover criterion transfers a Mori dream property if the quotient has it; it does not establish that property here.

The explicit example above is not proposed as an infinite-orbit example. Its presentation lies in an already controlled complete-intersection class. It establishes that the residual geometric case itself cannot be excluded by the rank or fundamental-group hypotheses.

## Symplectic comparison

A generic symplectic involution also becomes a regular numerically trivial automorphism of the rank-two total space. It acts trivially on the three-form, and its fixed locus consists of smooth curves; see [Favale, Proposition 2.1](https://arxiv.org/html/1306.3555#S2.SS1).

The structure-sheaf Lefschetz formula now gives no analogous finite quantity. For a fixed curve \(C\), write \(x,y\) for the normal Chern roots. Adjunction gives \(x+y=K_C\), and the normal eigenvalues are both \(-1\). To degree one,

\[
\operatorname{Td}(C)=1-\frac{K_C}{2},
\qquad
\frac1{(1+e^{-x})(1+e^{-y})}
=\frac14+\frac{x+y}{8}.
\]

Their degree-one product vanishes. Each fixed curve contributes zero, consistent with

\[
\Lambda(\iota,\mathcal O_X)=0.
\]

The quotient has transverse \(A_1\) singularities along the fixed curves and a smooth crepant resolution. If there are \(k\) connected fixed curves, its Picard number is \(2+k\), since each curve supplies an exceptional divisor. This leaves the rank-two setting of the present argument. The original finite quotient still has Picard number two, but has numerically trivial canonical class, not a weak Fano class.

This case is also nonempty in rank two. A general invariant \((2,4)\) hypersurface in \(\mathbb P^1\times\mathbb P^3\), under \(\operatorname{diag}(+,+,-,-)\) on \(\mathbb P^3\), is smooth and strict with \(\rho=2\) by Bertini and Lefschetz. Its fixed locus consists of two smooth \((2,4)\) curves on the two fixed copies of \(\mathbb P^1\times\mathbb P^1\), each of genus three. The generic quartic K3 involution has eight fixed points and is symplectic.

No general absolute orbit-finiteness claim for the symplectic class follows from these observations.

## Full closure

Let \(\mathcal E_2\) be the class in the theorem with \(e>0\). It is a bounded source class by the actual-fibration theorem [EFGMS, Corollary 8.3](https://arxiv.org/html/2507.00973v1#S8), as used in [rank-two-fibration.md](rank-two-fibration.md#finite-seed-reduction). Choose actual representatives \(X_1,\ldots,X_s\) of the deformation classes meeting \(\mathcal E_2\).

Each fixed orbit has at most thirteen marked chambers by (1), hence at most thirteen deformation classes. The deformation/birational commutation of [rank-two-closure.md](rank-two-closure.md) gives

\[
\mathcal C(\mathcal E_2)
=\bigcup_{i=1}^s D(B(X_i)).
\]

Thus this full alternating closure has at most \(13s\) deformation classes. The stronger bound for a source subcollection with fixed \(e\) is obtained from the corresponding row of the table. The unit-level theorem bounding each strict Calabi–Yau deformation class, [quotient-cone-action.md, Theorem A](quotient-cone-action.md#result), then bounds the whole closure without a simple-connectedness assumption.

The unresolved part of the generic free-Enriques route is now the class with only sixteen isolated fixed points and no divisorial fixed locus. The symplectic route instead produces fixed curves and a higher-rank crepant resolution. Neither remaining case is removed by assuming the generic involution extends regularly; that extension already holds.
