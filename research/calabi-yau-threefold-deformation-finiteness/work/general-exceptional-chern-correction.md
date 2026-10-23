# Exceptional Chern correction and rational selection

Date: 2026-10-23. Status: new rational-selection theorem obtained by retaining a small exceptional fixed part and using integral curve degrees. It closes the transverse numerical-dimension-two branch and removes the negative-prime hypothesis from the earlier positive-quadratic numerical-dimension-one criterion. These deductions await independent mathematical review. General deformation finiteness remains unresolved.

Subsequent update: actual [square-zero](general-square-zero-envelope-selection.md) and [numerical-dimension-two tangent](general-tangent-envelope-geometry.md) classes on a smooth strict Calabi–Yau threefold have no nonzero rational pseudoeffective class in their minimal rational envelope. Thus the effective-approximation hypothesis below cannot hold universally. Both examples have rational nef big Chern-zero classes elsewhere in the full face; general selection must allow leaving the original envelope.

The later [pseudoeffective extension](general-rank-two-null-selection.md#small-fixed-part-for-a-pseudoeffective-integral-class) removes rational effectivity from the small-fixed-part lemma while retaining its numerical inequality. In a two-dimensional minimal envelope, one nonzero rational pseudoeffective class then suffices for rational nef selection. The [full-face theorem](general-full-chern-face-selection.md) treats negative-Chern primes and the remaining global square-ray geometry directly.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, let \(0\ne\alpha\) be nef with \(c_2(X)\alpha=0\), and let \(W\subset N^1(X)_{\mathbb R}\) be the smallest rational linear space containing \(\alpha\). Define

\[
\mathcal E_W
=\operatorname{Cone}\{[G]\in W:\ G\ge0
\text{ is a rational divisor}\}.
\tag{1}
\]

The cone here consists of actual finite nonnegative combinations, before taking its closure.

**Rational-selection theorem.** If \(\alpha\in\overline{\mathcal E_W}\), then \(W\) contains a nonzero rational nef Chern-zero class. If \(W\) meets the big cone, such a class can be chosen big.

Two general consequences are:

* If \(\nu(\alpha)=2\) and \(\alpha^2|_W\ne0\), there is a rational nef **big** Chern-zero class. No hypothesis on null prime divisors or on a canonical target is needed.
* If \(\alpha^2=0\) and some \(w\in W\) satisfies \(\alpha w^2>0\), there is a rational nef **big** Chern-zero class. The additional negative-prime condition in [the preceding square-zero approximation criterion](general-null-face-realization.md#a-square-zero-approximation-criterion) is unnecessary.

The key point is that a fixed exceptional coefficient tending to zero cannot cancel an integral negative curve degree. This uses the actual fixed part; it does not assert movable pullback across a crepant resolution. The [isolated-point example with coefficient \(1/2\)](general-canonical-annihilator-selection.md#exact-exceptional-asymptotic-multiplicity) remains valid.

## A uniform intersection bound for fixed prime support

Fix prime divisors \(E_1,\ldots,E_r\) on \(X\). For each \(i\), choose a positive rational number \(\delta_i\) small enough that \((X,\delta_iE_i)\) is klt, and put

\[
q_i=\frac6{\delta_i},\qquad
c_i=c_2(X)E_i,\qquad
c_i^- =\max\{-c_i,0\}.
\tag{2}
\]

Consider an absolute rational extremal ray \(R\subset\overline{\operatorname{NE}}(X)\), and let \(\eta\) be its positive primitive integral numerical generator. Then

\[
E_i\eta<0\quad\Longrightarrow\quad
-E_i\eta\le q_i.
\tag{3}
\]

Indeed, \(R\) is then negative for \(K_X+\delta_iE_i\). The cone length theorem gives a rational curve \(C\) spanning \(R\) with

\[
0<-\delta_iE_iC\le6.
\]

Its numerical class is \(m\eta\) for an integer \(m\ge1\), proving (3). The curve selected for one \(E_i\) need not be the curve selected for another; dividing by its positive integral multiplicity gives the same bound for the primitive generator. The source is [Fujino, *Fundamental theorems for the log minimal model program*, arXiv:0909.4445v3, Theorem 1.1(5)](https://arxiv.org/pdf/0909.4445#page=2).

The lattice normalization is relevant. On a strict Calabi–Yau threefold, \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\) identifies the free divisor lattice with \(H^2(X,\mathbb Z)\) modulo torsion. Its dual is the free numerical curve lattice. Integral divisors therefore have integral pairing with \(\eta\). The same primitive lattice is used in the local flop transformation law.

## An integral divisor with a small fixed part

**Lemma.** Let \(L\) be an integral divisor class with a rational effective representative up to rational linear equivalence, and suppose

\[
c_2(X)L=0,
\qquad
L=P+\sum_{i=1}^r a_iE_i,
\qquad P\in\overline{\operatorname{Mov}}(X),
\qquad a_i\ge0.
\tag{4}
\]

The class \(P\) and the coefficients \(a_i\) are allowed to be real. If

\[
\boxed{\sum_i a_i\left(q_i+\frac{c_i^-}{2}\right)<1,}
\tag{5}
\]

then \(L\) is nef.

Suppose instead that \(L\) is not nef. Choose an effective rational divisor \(G\sim_{\mathbb Q}L\), and choose a sufficiently small positive rational \(\lambda\) such that \((X,\lambda G)\) is klt. The cone theorem supplies an \(L\)-negative absolute extremal ray \(R\), with a projective contraction. Its primitive generator satisfies

\[
L\eta\le-1.
\tag{6}
\]

Using (3) only on the indices with \(E_i\eta<0\),

\[
P\eta
=L\eta-\sum_i a_iE_i\eta
\le-1+\sum_i a_iq_i<0.
\tag{7}
\]

A movable class has nonnegative intersection with curves moving to cover a divisor, and with curves covering \(X\). Consequently the contraction of \(R\) cannot be divisorial or of fiber type. It is small. Its smooth threefold flop exists; call the flopped model \(X'\), and the strict transform of \(P\) by \(P'\). Smooth flops preserve the closed movable cone, so \(P'\) is movable.

The established [smooth movable Chern inequality and local flop formula](general-chern-null-boundary.md#a-movable-chern-zero-class-is-nef) give

\[
c_2(X)P-c_2(X')P'
=-2(P\eta)\sum_{d>0}d\,n_d,
\qquad
c_2(X')P'\ge0.
\tag{8}
\]

Here the local multiplicities \(n_d\) are nonnegative integers, not all zero. In particular, their weighted sum is at least one. The formula is linear in \(P\), so real coefficients in (4) cause no problem. Combining (7) and (8) yields

\[
c_2(X)P\ge2\left(1-\sum_i a_iq_i\right).
\tag{9}
\]

On the other hand, (4) and \(c_2(X)L=0\) give

\[
c_2(X)P=-\sum_i a_ic_i
\le\sum_i a_ic_i^-.
\tag{10}
\]

Equations (9) and (10) contradict (5). Thus \(L\) is nef.

This lemma needs neither bigness nor semiampleness of \(L\). Its effectivity hypothesis is used to extract a negative extremal contraction when \(L\) is not nef. The constants in (2) depend on the finitely many selected primes; no uniform log-canonical-threshold bound over all threefolds is asserted.

### Application to the divisorial Zariski decomposition

Suppose that \(L_j\) are integral rationally effective classes with \(c_2(X)L_j=0\), and

\[
N_\sigma(L_j)=\sum_{i=1}^r a_{i,j}E_i,
\qquad a_{i,j}\longrightarrow0
\quad\text{for every }i.
\tag{11}
\]

The positive part \(P_\sigma(L_j)\) belongs to the closed movable cone. Applying the lemma shows that every sufficiently large \(L_j\) is nef. In particular, the negative part actually vanishes eventually.

The fixed support in (11) is essential to the argument, and will be constructed below. It is not inferred from a bound on the total numerical norm of the negative part. The properties of \(\sigma\), including subadditivity, homogeneity, vanishing on nef classes, and movability of \(P_\sigma\), are those of the divisorial Zariski decomposition; see [Lehmann, *The movable cone via intersections*, §2.1 and Proposition 2.3](https://sites.bc.edu/lehmann/wp-content/uploads/sites/36/2019/12/movcone.pdf).

## Effective approximation in the rational envelope

Because the Chern functional is rational and vanishes on \(\alpha\), minimality of \(W\) implies

\[
c_2(X)|_W=0.
\tag{12}
\]

Assume \(\alpha\in\overline{\mathcal E_W}\). The real span of \(\mathcal E_W\) is a rational subspace, since the cone is generated by rational classes. It contains \(\alpha\), hence equals \(W\). We can therefore choose linearly independent effective rational divisor classes

\[
[G_1],\ldots,[G_s]\in W,
\qquad s=\dim W,
\]

which form a real basis of \(W\). Choose actual effective rational representatives \(G_i\), and take a bounded open set \(U\subset W\) of positive combinations

\[
u=\sum_{i=1}^s b_i[G_i],
\qquad \frac12<b_i<\frac32.
\tag{13}
\]

For every \(u\in U\), an effective representative is bounded coefficientwise by the fixed effective divisor

\[
B=2\sum_iG_i.
\tag{14}
\]

In particular \(\sigma_E(u)\le\operatorname{mult}_E B\) for every prime \(E\), and \(\sigma_E(u)=0\) outside \(\operatorname{Supp}B\).

Write \(\Lambda=W\cap N^1(X)_{\mathbb Z}\). The continuous flow \(t\alpha\) is dense in \(W/\Lambda\): an integral character vanishing on the flow would be a nonzero rational linear form vanishing on \(\alpha\), contrary to minimality of \(W\). Positive tails are dense as well. For arbitrary \(\epsilon_j\downarrow0\), this gives

\[
L_j=t_j\alpha+\epsilon_j u_j\in\Lambda,
\qquad u_j\in U,
\qquad t_j\longrightarrow\infty.
\tag{15}
\]

The sign is obtained by asking \(t_j\alpha\) modulo \(\Lambda\) to enter the image of \(-\epsilon_jU\).

### Effectivity of the integral approximant

Every \(u\in U\) is an interior point of the full-dimensional convex cone \(\mathcal E_W\), while \(\alpha\) belongs to its closure. For any full-dimensional convex cone \(C\),

\[
\operatorname{int}C+\overline C\subseteq\operatorname{int}C.
\tag{16}
\]

For example, approximate the closure point by points of \(C\), and absorb the sufficiently small error in an open ball around the interior point contained in \(C\). Thus every \(L_j\) in (15) belongs to \(\mathcal E_W\).

Since \(L_j\) is rational, its finite real nonnegative representation by rational effective classes can be replaced by a rational nonnegative representation. This is a finite system of rational linear equations and inequalities with a real solution; its nonempty rational polyhedron has a rational point. Hence \(L_j\) is numerically equivalent to an effective rational divisor. On a strict Calabi–Yau threefold, numerical and rational linear equivalence differ only by torsion for integral divisor classes, as recalled in [the numerical-equivalence reduction](general-semiample-reduction.md#numerical-equivalence-and-torsion). After clearing denominators and torsion, \(L_j\) has the rational linear effectivity required in (4).

### Control of the fixed part

Nefness of \(\alpha\), subadditivity of \(\sigma\), and (14) give, for every prime \(E\),

\[
0\le\sigma_E(L_j)
\le t_j\sigma_E(\alpha)+\epsilon_j\sigma_E(u_j)
\le\epsilon_j\operatorname{mult}_E B.
\tag{17}
\]

Thus all negative parts are supported on the same finite set \(\operatorname{Supp}B\), and their coefficients tend to zero. Equation (12) gives \(c_2(X)L_j=0\) exactly. The preceding lemma now makes \(L_j\) nef for all sufficiently large \(j\). They are nonzero because \(t_j\alpha\) is unbounded and the error tends to zero. This proves the rational-selection theorem under \(\alpha\in\overline{\mathcal E_W}\).

The construction also produces nef integral Chern-zero classes whose projective directions approach \(\alpha\). It does not use a rational approximation of the nef cone itself; effectivity and the small fixed part are established first.

## Selection from a big direction

Assume that \(W\) meets \(\operatorname{Big}(X)\). Choose a big rational class \(u_0\in W\), and a Kodaira decomposition

\[
u_0=A+B,
\qquad A\text{ ample},\quad B\ge0\text{ rational}.
\tag{18}
\]

Shrink a bounded open neighborhood \(U\subset W\) of \(u_0\) so that

\[
u=A_u+B,\qquad A_u\text{ ample}
\quad(u\in U).
\]

The same lattice approximation (15) gives integral classes that are big, since they are sums of a nef class and a positive multiple of a big class. Big rational classes have rational effective representatives. Moreover,

\[
\sigma_E(L_j)\le\epsilon_j\operatorname{mult}_E B
\]

for every prime, by the same argument. The lemma again makes \(L_j\) nef. This proves the stronger conclusion: \(W\) contains a rational nef **big** Chern-zero class.

This proof does not need to pass through (1). In particular, it avoids any ambiguity between the closure of the effective cone intersected with \(W\) and the closure of actual effective classes lying in \(W\).

## The transverse numerical-dimension-two branch

Suppose \(\nu(\alpha)=2\) and \(\alpha^2|_W\ne0\). Choose \(v\in W\) with \(\alpha^2v>0\), an ample class \(H\), and \(C>0\) such that \(v+CH\) is ample. For \(s>0\), put

\[
A_s=\alpha+s(v+CH),\qquad B_s=CsH.
\]

Both classes are nef, and \(A_s-B_s=\alpha+sv\in W\). The algebraic Morse inequality for nef real divisor classes gives

\[
\begin{aligned}
\operatorname{vol}(\alpha+sv)
&\ge A_s^3-3A_s^2B_s\\
&=(\alpha+sv)^3
 -3C^2s^2(\alpha+sv)H^2-2C^3s^3H^3\\
&=3s\alpha^2v+O(s^2)>0
\end{aligned}
\tag{19}
\]

for sufficiently small \(s>0\). The nef real-divisor form follows from the rational case and continuity; see [Demailly, *Holomorphic Morse inequalities and entire curves on projective varieties*, March 2012, Chapter II, Lemma 7.2](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/entire_curves_gagc.pdf#page=61). Therefore \(W\) meets the big cone, and the preceding theorem produces a rational nef big Chern-zero class on \(X\).

This closes the transverse alternative previously left at [a short divisorial reduction](general-null-face-realization.md#a-short-divisorial-reduction). Fully null negative-Chern divisors no longer obstruct this case. No Chern positivity statement on the resulting canonical targets is needed.

Conversely, if \(\nu(\alpha)=2\) and \(\alpha^2|_W=0\), then \(W\) cannot contain a big class. Indeed, for any big class \(u=A+G\) with \(A\) ample and \(G\ge0\), nefness and numerical dimension two give

\[
\alpha^2u=\alpha^2A+\alpha^2G>0.
\tag{20}
\]

Thus the tangent condition is the precise remaining failure of the big-envelope route in numerical dimension two.

## The square-zero positive-quadratic branch

Suppose \(\alpha^2=0\), and some \(w\in W\) has \(\alpha w^2>0\). If the ray of \(\alpha\) is rational, rational nef selection is immediate. Otherwise the construction in [the preceding square-zero approximation criterion](general-null-face-realization.md#a-square-zero-approximation-criterion), before its negative-prime exclusion, provides integral classes

\[
D_j=t_j\alpha+\epsilon_j u_j\in W,
\qquad
\frac{D_j}{t_j}\longrightarrow\alpha,
\qquad H^2(X,D_j)=0,
\]

with \(H^3(X,D_j)=0\) and

\[
D_j^3
=3t_j\epsilon_j^2\alpha u_j^2+O(\epsilon_j^3)
\longrightarrow+\infty.
\tag{21}
\]

Its surface-restriction construction chooses \(\alpha u_j^2\) bounded below by a positive constant and \(t_j\epsilon_j^2\to\infty\). Riemann–Roch and \(c_2(X)D_j=0\) yield \(h^0(X,D_j)\ge D_j^3/6>0\) eventually. Thus \(\alpha\in\overline{\mathcal E_W}\), and the new rational-selection theorem applies.

Only the first condition of that preceding criterion is used. Negative-Chern fixed primes can occur in the initial effective sequence; the new approximation in (15) puts all remaining fixed coefficients on a chosen finite support and sends them to zero before integral Chern descent is applied.

The selected class can also be made big. Choose one of the effective approximants \(D_0\) above; it satisfies \(\alpha D_0^2>0\). The full-dimensional effective cone \(\mathcal E_W\) has interior points arbitrarily close to \(D_0\): add a sufficiently small positive combination of a spanning effective basis. Thus one can choose the bounded error neighborhood \(U\) used in (15) inside a finite effective cone and with \(\alpha u^2\) bounded below by a positive constant. Include \(D_0\) in its finite set of generators if necessary; their effective representatives still provide one fixed support in (17). Since the positive flow tails are dense, \(t_j\) can be chosen arbitrarily large. The new classes satisfy

\[
L_j^3=3t_j\epsilon_j^2\alpha u_j^2+\epsilon_j^3u_j^3>0
\]

for large \(j\), as well as the nefness already proved. They are therefore nef and big. Both displayed geometric corollaries reach the birational \(c_2\)-contraction endpoint; the general effective-approximation theorem can also yield a non-big rational class and hence a fibration.

## Remaining obstruction

The new theorem replaces the transverse canonical-target induction by a direct argument on the original smooth threefold. It also handles any future construction that approximates \(\alpha\) by effective rational classes within its minimal rational envelope.

It does not prove that every nef Chern-zero class admits such an effective approximation. In particular, the numerical-dimension-two tangent case \(\alpha^2|_W=0\) has no big direction in \(W\). The square-zero case with no positive direction for \(w\mapsto\alpha w^2\) also lies outside the stated corollary. General orbifold movable Chern positivity on canonical targets remains unproved, and the earlier actual obstruction to movable crepant pullback is unchanged.

The selected rational nef classes reach the fibration or birational Chern-zero alternatives already recorded in [the Chern-null boundary reduction](general-chern-null-boundary.md#a-movable-chern-zero-class-is-nef). This is a general selection advance, not a uniform primitive-volume bound or a proof of the full deformation-finiteness proposition.
