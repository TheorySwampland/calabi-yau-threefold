# Fixed second-Chern pairing

Research date: 2026-10-12. This follows [chern-energy.md](chern-energy.md) and asks whether a fixed positive second-Chern pairing with a very ample divisor bounds the Picard number independently of the divisor's cube.

The general Picard bound remains open in this investigation. A derived upper bound for the Euler characteristic complements the known lower bound and restricts both sides of the Hodge-number difference. It still permits the two Hodge numbers to grow together.

The strongest contraction restriction is now [reduced-type-ii-budget.md](reduced-type-ii-budget.md): when $c_2(X)\cdot H=12$, there are at most five primitive type-II exceptional divisors altogether, including every degree, normal singularities, and nonnormal divisors. Its torsion-free differential sheaf yields a pseudoeffective discriminant. The [smooth refinement](logarithmic-type-ii-budget.md) gives at most two degree-six divisors. These supersede the earlier high-degree correction and degree-six smoothing counts, whose proofs remain recorded as alternative mechanisms.

There is also a global result with a metric hypothesis: [near-flat-topology.md](near-flat-topology.md) proves that a bounded Chern pairing together with a bounded volume-normalized Ricci-flat diameter bounds the Hodge numbers. Thus an unbounded-Hodge sequence at fixed pairing must have unbounded normalized diameter. This does not contradict the fixed-topology, bounded-diameter Heisenberg examples.

Additional algebraic subclasses are controlled: [type-iii-chern-budget.md](type-iii-chern-budget.md) counts disjoint smooth elliptic ruled exceptional divisors; [toric-chern-rank.md](toric-chern-rank.md) proves $\rho\le c_2H$ for generic Batyrev MPCP hypersurfaces; and [semistable-abelian-budget.md](semistable-abelian-budget.md) proves $\rho\le5c_2H-3$ on an original semistable abelian-surface fibration, with very ample Chern degree at least sixteen. None supplies the missing unrestricted Picard bound.

The next batch removes the semistable-model restriction for the rank estimate: [critical-locus-budget.md](critical-locus-budget.md) gives $\rho\le5c+13$ for every original abelian-surface fibration. Type-III bounds now also cover [disjoint smooth bundles of arbitrary positive base genus](ruled-type-iii-budget.md), [specified intersecting elliptic ADE configurations](elliptic-ade-budget.md), and [rational or unramified elliptic nonnormal divisors](nonnormal-type-iii-budget.md). Arbitrary small rays cannot be counted: [a fixed polarized Schoen example](small-ray-chern-obstruction.md) has infinitely many, even individually contractible disjoint curves. Their independent numerical rank remains the relevant missing quantity.

The metric condition remains substantive. [Fixed-complex Beauville polarizations](abelian-diameter-escape.md) and [rank-one quintic degenerations](rank-one-diameter.md) have fixed Chern pairing and unbounded normalized diameter while retaining fixed Hodge numbers. Likewise, [integral collapse](integral-collapse-example.md) rules out a local positive energy cost for homology without noncollapse. The [stronger cubic lattice model](cubic-lattice-obstruction.md) shows that even full Riemann–Roch, divisor Hodge signature, and smooth almost-complex realization do not remove the uncontrolled cone index. None is a projective Calabi–Yau counterexample to Hodge boundedness.

## Euler bound

Let $X$ be a smooth projective complex threefold with $K_X\sim0$, and let $H$ be very ample. Put

\[
d=H^3,\qquad c=c_2(X)\cdot H,\qquad e=\int_Xc_3(X).
\]

**Derived proposition.** One has

\[
\boxed{e\leq540d\left[1-\left(1-\frac{c}{54d}\right)^{3/2}\right]\leq15c.}
\tag{1}
\]

If $c>0$, the second inequality is strict. The assumption $c\leq54d$ needed to interpret the square root follows within the proof; the sharper known inequality $c\leq10d$ also applies.

This uses the symmetric-power volume method of [Kanazawa, *Chern Bounds and Tangent Geometry of Polarized Calabi–Yau Threefolds*, §5.2](https://arxiv.org/html/2609.17513v2#S5.SS2), applied to the twisted tangent bundle in place of the first jet bundle. The proposition is a deduction here, rather than a quoted statement from that paper.

### Bundle

Write the embedding defined by $H$ as $X\hookrightarrow\mathbf P^N$. The exterior Euler sequence makes $\Omega^2_{\mathbf P^N}(3)$ globally generated. The conormal sequence gives a surjection

\[
\Omega^2_{\mathbf P^N}(3)|_X\twoheadrightarrow\Omega_X^2(3H).
\]

Since $K_X\sim0$, contraction with a nowhere-zero three-form identifies $\Omega_X^2$ with $T_X$. Therefore the rank-three bundle

\[
E=T_X(3H)
\]

is globally generated. The Ricci-flat metric and the Hermitian–Einstein correspondence imply that all symmetric powers of $T_X$ are slope-polystable of slope zero. Thus $\operatorname{Sym}^mE$ is slope-semistable of slope $3md$ with respect to $H$.

Let $p:P\to X$ be the bundle of one-dimensional quotients of $E$, and put

\[
\xi=c_1(\mathcal O_P(1)),\qquad\eta=p^*H.
\]

Both classes are nef and $\dim P=5$. The Chern and projective-bundle formulas give

\[
\begin{aligned}
c_1(E)&=9H,\\
c_2(E)&=27H^2+c_2(X),\\
c_3(E)&=27H^3+3Hc_2(X)+c_3(X),
\end{aligned}
\]

and consequently

\[
\int_P\xi^4\eta=54d-c,\qquad
\int_P\xi^5=270d-15c+e.
\tag{2}
\]

The first intersection is nonnegative, proving $c\leq54d$; Miyaoka gives $c\geq0$.

### Volume

For rational $0\leq t\leq3$ and sufficiently divisible $m$, projection formula identifies

\[
H^0\bigl(P,\mathcal O_P(m)\otimes p^*\mathcal O_X(-mtH)\bigr)
=H^0\bigl(X,\operatorname{Sym}^mE\otimes\mathcal O_X(-mtH)\bigr).
\]

The bundle on the right is semistable of rank

\[
r_m=\binom{m+2}{2}=\frac{m^2}{2}+O(m)
\]

and slope $(3-t)md$. Langer's section estimate, recorded explicitly in [Sun, *Bogomolov Type Inequalities and Frobenius Semipositivity*, Theorem 2.5](https://arxiv.org/html/2504.16829v1#S2), gives

\[
h^0\leq r_md\binom{(3-t)m+3+f(r_m)}3
=\frac{d(3-t)^3}{12}m^5+O_t(m^4\log m),
\]

where $f(r)=-1+\sum_{j=1}^r1/j=O(\log r)$. Hence

\[
\operatorname{vol}_P(\xi-t\eta)\leq10(3-t)^3d.
\tag{3}
\]

At $t=0$, nefness of $\xi$ turns (3) and (2) directly into $e\leq15c$.

For the refinement, the algebraic Morse inequality gives

\[
\operatorname{vol}_P(\xi-t\eta)
\geq\int_P\xi^5-5t\int_P\xi^4\eta.
\]

Combining with (2)–(3), then extending from rational to real $t$ by continuity, gives

\[
e\leq15c-\bigl(5ct-90dt^2+10dt^3\bigr),\qquad0\leq t\leq3.
\tag{4}
\]

The parenthesized expression is maximized at

\[
t=3\left(1-\sqrt{1-\frac{c}{54d}}\right).
\]

Substitution proves (1). If $c>0$, the expression in parentheses in (4) is positive for every sufficiently small positive $t$, so $e<15c$.

## Small positive pairing

For a strict Calabi–Yau threefold, $e=2(h^{1,1}-h^{2,1})$. Kanazawa's Theorem 5.3 gives $e>-6c$ when $c>0$. Combining with (1) yields

\[
\boxed{-6c<e<15c.}
\tag{5}
\]

Thus a fixed positive $c$ allows only finitely many Euler characteristics, independently of $H^3$. At $c=12$, integrality gives

\[
\boxed{-70\leq e\leq178,\qquad
-35\leq h^{1,1}-h^{2,1}\leq89.}
\tag{6}
\]

In particular a rigid candidate with $c_2(X)\cdot H=12$ satisfies $\rho(X)\leq89$. More generally, bounding either Hodge number now bounds the other without any degree bound.

This does not bound either Hodge number separately for arbitrary $X$. An unbounded sequence at fixed $c$ could have both Hodge numbers tending to infinity while their difference stays in (5). The second-Chern pairing also need not bound the cube: [chern-energy.md](chern-energy.md) gives primitive very ample classes with fixed pairing $54$ and unbounded cube on a fixed threefold.

## Curve-class limitation

Miyaoka's nonnegativity puts $c_2(X)$ in the closure of the effective-curve cone. It does not supply an integral effective representative with uniformly controlled components. Even if one separately had

\[
c_2(X)=\sum_i a_i[C_i],\qquad a_i\in\mathbf Z_{>0},
\]

very ampleness would only imply $\sum_i a_i\leq c$ because $H\cdot C_i\geq1$. The classes $[C_i]$ are not known to span $N_1(X)$. A single curve class can lie in the interior of a cone of arbitrarily large dimension, so the component count alone would not bound $\rho(X)$.

The spanning issue occurs on an actual simply connected example. In the Beauville resolution recorded in [chern-energy.md](chern-energy.md), one has $\rho=36$ but $c_2=2\sum_{j=1}^{27}[\ell_j]$, supported on 27 exceptional planes. The big nef class $F$ satisfies $c_2\cdot F=0$, so every component of any positive effective representative of $c_2$ has $F$-degree zero and is contracted to the quotient. Such classes cannot span $N_1(X)$, since every pullback divisor from the quotient annihilates them. Thus a spanning assertion would require extra hypotheses even when an integral positive representative is explicitly available.

Even strict interior positivity has no abstract rank consequence. In the lattice $\mathbf Z^r$, let a curve cone be generated by $g_i^\pm=(1,\pm e_i)$ for $1\leq i\leq r-1$. The functional $H=(1,0,\ldots,0)$ is strictly positive on this cone, while $z=(12,0,\ldots,0)$ lies in its interior and satisfies

\[
z=6g_i^++6g_i^-,\qquad H\cdot z=12.
\]

This works for arbitrary $r$. It is not a Calabi–Yau construction; it identifies why integrality, positivity, and a fixed positive pairing alone cannot prove the required geometric rank bound.

The unresolved geometric input is therefore control of the whole divisor or curve lattice from the small second-Chern pairing, beyond positivity of that one linear functional.
