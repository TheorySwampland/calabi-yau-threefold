# Accepted semiampleness, rank-one jets, and the polarization gap

Date: 2026-10-22. Status: complete deductions from the accepted numerical-semiampleness input and elementary intersection theory, pending independent review. The new positive deduction is a rank-one dichotomy between a scalar jet bound and a covering family of curves of bounded geometric genus. No uniform Hodge bound or unbounded-Hodge sequence is obtained.

Continuation update: [curve-center propagation](curve-center-multiplicity.md) now proves $\mu(L;x)\leq3e$ for every covering family of degree $e$, independently of genus, closing both the elliptic and genus-two high-jet alternatives. The optimized scalar bound is $\mu\leq\max\{v+6,rv\}$, with $v=(L^3)^{1/3}$ and $r(r-1)^2=108$, $r>1$. Independently, [the smooth-section Chern bound](smooth-section-chern-jet-exclusion.md) gives $c_2L\le36L^3+12$ for $L^3>1$, excluding all low-genus Riemann–Roch triggers below, including the formerly numerically compatible genus-two trigger. The earlier geometric implications and numerical derivations remain valid.

Further progress: [primitive birationality and divisible surface dual span](primitive-birationality-divisible-dual-span.md) combines the covering-degree bound with effective point separation to prove that an arbitrary primitive ample $L$ has birational $|L|$ whenever $L^3\ge730$; a separate published-source argument gives threshold $832$. For $L^3\ge28$, every base point lies on a curve of $L$-degree at most two. These conclusions do not establish global freeness or very ampleness. The same note handles divisibility conditionally on a smooth $S\in|nL|$ with $\operatorname{Pic}(S)=\mathbf Z[L|_S]$: a rank-two bundle $A$ generated outside a finite set, with $\det A=mL|_S$, $m\ge2$, and $H^0(A^*)=0$, satisfies $c_2(A)\ge(m-1)nL^3$, including possible subpencils.

## Input and scope

The authoritative convention in [input/README.md](../input/README.md) permits direct use of *Numerical Semiampleness of Nef Adjoint Divisors*, 2026-10-03, at source commit `1581d4cbdd69a0faf34b2089614fe2a814316a6a`. Its main theorem and Calabi–Yau corollary are in [the introduction](../input/openai/numerical-semiampleness/sections/introduction.tex), with LaTeX labels `thm:main` and `cor:cy`. Every nef rational Cartier divisor on a projective klt pair with numerically trivial log canonical class has a semiample numerical representative.

The deduction below uses the accepted moving-multiplicity and high-multiplicity-component lemmas, labels `j:moving-kernel` and `j:base-component`, in [the jet-tool section](../input/openai/numerical-semiampleness/sections/jet-tools.tex). These are stated there with references to Lemmas 7.2 and 7.3 of the accepted companion log-abundance paper. Their hypotheses and conclusions are applied as supplied; this note does not audit their proofs.

Let $X$ be a smooth projective threefold satisfying the original strict Calabi–Yau hypotheses, with $\rho(X)=1$. Choose an ample line bundle $L$ whose numerical class generates the free numerical divisor lattice, and put

\[
d=L^3,\qquad v=d^{1/3}.
\]

Thus $d$ is a positive integer. Torsion in the Picard group is allowed and does not affect the argument. At a very general point $x$, define the maximal normalized section multiplicity

\[
\mu(L;x)=\sup\left\{\frac{\operatorname{ord}_x(s)}k:
 k\geq1,\quad0\ne s\in H^0(X,kL)\right\}.
\tag{1}
\]

All assertions involving a very general point take the common complement of the countably many exceptional loci needed for these section spaces.

## Curve-covering dichotomy

**Proposition.** The following implications hold.

1. If $d>8$ and $\mu(L;x)>4v$, then $X$ has an algebraic covering family of integral curves $C$ satisfying

    \[
    1\leq g(\widetilde C)\leq9,
    \qquad L\cdot C\leq\lfloor4v\rfloor,
    \tag{2}
    \]

    where $\widetilde C$ is the normalization.
2. If $\mu(L;x)>7v$, then $X$ has an algebraic covering family of integral curves satisfying

    \[
    g(\widetilde C)=1,
    \qquad L\cdot C<v.
    \tag{3}
    \]

In particular, absence of a covering elliptic family implies $\mu(L;x)\leq7d^{1/3}$. For $d>8$, absence of the bounded-genus family in (2) gives the sharper bound $\mu(L;x)\leq4d^{1/3}$.

**Proof.** Suppose first that a section has normalized multiplicity exceeding a number $T>v$. Choose levels

\[
 v<\tau_0<\tau_1<\tau_2<\tau_3<T,
 \qquad\tau_{i+1}-\tau_i=\delta>0.
\]

A high-multiplicity section can be raised to arbitrarily high powers. The algebraic rank conditions for the full jet evaluation maps show that, at a very general point, all four full jet kernels are nonzero for a common sufficiently large $k$, with $k\delta\geq4$.

The lowest kernel has a positive-dimensional base component through its marked point. Otherwise that point is an isolated base component of multiplicity at least $h=\lceil k\tau_0\rceil$, and the accepted zero-dimensional component estimate would give

\[
 1\leq(k/h)^3d\leq d/\tau_0^3<1.
\]

Apply the accepted moving-multiplicity lemma with $Z=X$ and $R=L$. It produces a covering family of integral subvarieties $V$, of dimension $f=1$ or $2$, whose resolutions satisfy

\[
 L^f\cdot V\leq(2/\delta)^{3-f}d,
 \qquad
 K_{V^*}\cdot L^{f-1}
 \leq\frac{2(3-f)}\delta L^f\cdot V.
\tag{4}
\]

Here the ambient canonical term vanishes. All assumptions hold: $X$ is smooth, hence factorial and klt; $L$ is ample, hence nef, big and semiample.

If $f=2$, then $V$ is an effective prime divisor, so $V\equiv bL$ for a positive integer $b$. The first inequality in (4) becomes

\[
 bd\leq2d/\delta,
 \qquad\text{hence}\qquad b\leq2/\delta.
\tag{5}
\]

Consequently $\delta>2$ excludes every surface center. When $f=1$, (4) gives

\[
 L\cdot C\leq\frac{4d}{\delta^2},
 \qquad
 2g(\widetilde C)-2\leq\frac{16d}{\delta^3}.
\tag{6}
\]

The general curve has positive genus: a covering family of rational normalizations would make $X$ uniruled, whereas its trivial canonical bundle excludes uniruledness. This is also the non-uniruledness input used in the accepted jet argument.

For the first implication take

\[
 \tau_0=(1+\epsilon)v,
 \qquad\delta=(1-\epsilon)v.
\]

Then $\tau_3=(4-2\epsilon)v<4v$, so all four levels lie below the violating multiplicity. Since $v>2$, choose $\epsilon>0$ sufficiently small that $\delta>2$. Choose it smaller if necessary so that

\[
 \frac{4v}{(1-\epsilon)^2}<\lfloor4v\rfloor+1,
 \qquad
 \frac{16}{(1-\epsilon)^3}<18.
\]

Equation (6), integrality of $L\cdot C$, and evenness of $2g-2$ prove (2).

For the second implication, choose $\eta>0$ sufficiently small that

\[
 \tau_0=v+\eta,\qquad\delta=2v+\eta,
 \qquad\tau_3=7v+4\eta
\]

still lies below the violating normalized multiplicity. Since $v\geq1$, one has $\delta>2$. Equation (6) now gives

\[
 L\cdot C<v,
 \qquad2g(\widetilde C)-2<2.
\]

Thus the positive integer genus is one, proving (3). $\square$

The curves in this proposition need not be smooth embedded curves. The conclusion concerns geometric genus. No assertion about the arithmetic genus of a singular image curve is made.

There is a useful general form of the same calculation. For an integer $G\geq1$, put

\[
 \alpha_G=1+\frac6{G^{1/3}}.
\]

If $d\geq G$ and $\mu(L;x)>\alpha_Gv$, then a covering family satisfies

\[
 1\leq g(\widetilde C)\leq G,
 \qquad L\cdot C<G^{2/3}v.
\tag{6a}
\]

Indeed, choose $\delta>2(d/G)^{1/3}$ and $\tau_0>v$ sufficiently close to these lower bounds that $\tau_0+3\delta$ remains below the violating multiplicity. The condition $d\geq G$ gives $\delta>2$, excluding surfaces. Equation (6) then gives $2g-2<2G$ and the asserted strict degree bound. The genus-two case has $\alpha_2=1+6/\sqrt[3]2$ and does not assume that its covering curves are fibers.

## Why a covering elliptic family is not yet a fibration

The elliptic family in (3) cannot simply be assigned to the already bounded fibered class. Lazić–Peternell, [*Maps from K-trivial varieties and connectedness problems*, Annales Henri Lebesgue 3 (2020), 473–500](https://www.numdam.org/articles/10.5802/ahl.38/), obtain uniruled divisors and rational-curve consequences from elliptic covering under their hypotheses. The subsequent [chain argument](jet-center-incidence.md) instead excludes this particular high-jet family by propagating multiplicity along three links. Other elliptic covering families remain possible; no fibration is inferred from covering alone.

There is also a separate multiplicity gap. Riemann–Roch and Kodaira vanishing give

\[
 h^0(X,kL)=\frac d6k^3+O(k).
\]

Using only the leading asymptotic term as $k\to\infty$ proves

\[
 \mu(L;x)\geq d^{1/3}.
\tag{7}
\]

Thus large $d$ alone does not supply the factor four or seven needed in the proposition. A scalar jet bound proportional to $d^{1/3}$ remains compatible with arbitrarily large primitive volume. The proposition isolates a new possible geometric route; it does not complete that route.

## A Riemann–Roch trigger

Write $c=c_2(X)\cdot L$. The full Riemann–Roch expression retains information that the preceding leading-term comparison loses:

\[
 h^0(X,kL)=\frac{dk^3}{6}+\frac{ck}{12}
 \qquad(k\geq1).
\tag{7a}
\]

Here $L$ is only assumed ample. Kodaira vanishing is enough for (7a); very ampleness is not an assumption. For a real $\alpha>1$, define

\[
 m_{\alpha,k}=\lfloor\alpha k d^{1/3}\rfloor+1,
 \qquad
 T_{\alpha,k}(d)
 =\frac2k m_{\alpha,k}(m_{\alpha,k}+1)(m_{\alpha,k}+2)-2dk^2.
\tag{7b}
\]

The jet algebra $\mathcal O_{X,x}/\mathfrak m_x^{m_{\alpha,k}}$ has length $\binom{m_{\alpha,k}+2}{3}$. Consequently

\[
 \boxed{c>T_{\alpha,k}(d)\quad\Longrightarrow\quad
 \mu(L;x)>\alpha d^{1/3}.}
\tag{7c}
\]

Indeed, (7a) makes the source dimension of the jet-evaluation map strictly larger than its target dimension, so its kernel is nonzero at every point. A kernel section has order at least $m_{\alpha,k}>\alpha kv$. This argument neither assumes nor proves surjectivity of jet evaluation. The strict inequality in (7c) is intentional; equality of the two dimensions alone does not force a kernel.

For $k=1$, put $m_\alpha=\lfloor\alpha v\rfloor+1$. The exact sufficient condition is thus

\[
 \boxed{c>2m_\alpha(m_\alpha+1)(m_\alpha+2)-2d.}
\tag{7d}
\]

Taking $\alpha=4$ in (7d), with $d>8$, forces the genus-at-most-nine family in (2). Taking $\alpha=7$ forces the elliptic family in (3). More generally, $\alpha=\alpha_G$ and $d\geq G$ give the genus-at-most-$G$ family in (6a), with exact integer rounding supplied by (7d).

### The strongest power for these thresholds

For every $\alpha\geq4$, every $d\geq1$, and every integer $k\geq2$,

\[
 \boxed{T_{\alpha,k}(d)>T_{\alpha,1}(d).}
\tag{7e}
\]

Thus passing to a higher power cannot strengthen this dimension-count trigger for the constants $4$, $7$, or $\alpha_2=1+6/\sqrt[3]2$. If some power meets its sufficient inequality, $L$ already meets the sufficient inequality at $k=1$.

To prove (7e), use $m_{\alpha,k}>\alpha kv$ and $m_{\alpha,1}\leq\alpha v+1$. Expanding the cubic gives

\[
\begin{aligned}
 T_{\alpha,k}(d)
 &>2\bigl[(\alpha^3-1)dk^2+3\alpha^2v^2k+2\alpha v\bigr],\\
 T_{\alpha,1}(d)
 &\leq2\bigl[(\alpha^3-1)d+6\alpha^2v^2+11\alpha v+6\bigr].
\end{aligned}
\]

The difference of these right-hand sides is smallest for $k=2$, where half the difference is

\[
 3(\alpha^3-1)v^3-9\alpha v-6>0
 \qquad(\alpha\geq4,\ v\geq1).
\]

This proves the claim. No optimality assertion for every $\alpha>1$ is needed. In particular, the general genus-$G$ formula is valid independently of this optimization statement.

### Numerical range and limitation

The exact threshold at $k=1$ has the asymptotic form

\[
 T_{\alpha,1}(d)=2(\alpha^3-1)d+O_\alpha(d^{2/3}),
\]

and the following explicit upper bound provides a trigger without a floor:

\[
 T_{\alpha,1}(d)
 \leq2(\alpha^3-1)d+12\alpha^2d^{2/3}
       +22\alpha d^{1/3}+12.
\tag{7f}
\]

For the genus-nine trigger $\alpha=4$, its leading ratio is $126$, and (7f) is

\[
 T_{4,1}(d)\leq126d+192d^{2/3}+88d^{1/3}+12.
\]

For the genus-two trigger, the leading ratio is

\[
 2(\alpha_2^3-1)
 =216+\frac{36}{\sqrt[3]2}+\frac{216}{\sqrt[3]4}
 \approx380.645.
\tag{7g}
\]

Thus, for primitive ample $L$ with $d\geq2$, (7d) with $\alpha=\alpha_2$ formally forces a covering family of geometric genus one or two and degree $L\cdot C<2^{2/3}d^{1/3}$. It was numerically compatible with the weaker inequality (7h) used in this batch. The subsequent [smooth-section estimate](smooth-section-chern-jet-exclusion.md) gives $c\le36d+12$ and excludes this trigger, as well as every genus-$G$ trigger with $G\le46$ in its stated range. No realization is possible under these stronger constraints.

That universal inequality follows immediately from the existing [polarized jet-Chern estimate](polarized-bound.md), which gives $c_2(X)\cdot H\leq10H^3$ for a very ample $H$. Since $8L$ is very ample by the input recorded in [integral-small-transition.md](integral-small-transition.md),

\[
 \boxed{c\leq640d.}
\tag{7h}
\]

In contrast, $T_{7,1}(d)>684d$. Therefore the elliptic trigger obtained from (7d) is vacuous in the target class; higher powers do not repair it by (7e). This does not make the geometric elliptic alternative (3) vacuous: an actual section may have unexpectedly large multiplicity without its existence being forced by this dimension count.

If $L$ itself is very ample, the bound $c\leq10d$ already makes the genus-nine trigger vacuous, since $T_{4,1}(d)>126d$. The subsequent smooth-section estimate excludes it even for an ample generator that is not very ample. The exact formulas (7a)–(7g) remain correct sufficient conditions; the stated low-genus conditions cannot actually hold on the target class.

## The bounded-curve mechanism and its scale

The accepted bounded-curve lemma, label `lemma:bounded-curves`, states that for a smooth projective $f$-fold $Y$, reduced simple-normal-crossing boundary $D_0$, and nef integral Cartier divisor $L_0$ of full nef dimension, there is an integer $m_f$ depending only on $f$ such that

\[
\begin{gathered}
0<P_0^f\leq C_0,\qquad P_0-rL_0\text{ nef},\\
A_0=K_Y+D_0+L_0\text{ big},\qquad
A_0P_0^{f-1}\leq C_1P_0^f
\end{gathered}
\]

imply

\[
 r\leq(m_fC_1)^{f-1}C_0.
\tag{8}
\]

Its effective-birationality input is [Birkar–Zhang, *Effectivity of Iitaka fibrations and pluricanonical systems of polarized pairs*, Theorem 1.3, published page 285](https://numdam.org/item/10.1007/s10240-016-0080-x.pdf#page=3). The birational multiple depends on dimension, the boundary coefficient set, and the Cartier index of the nef summand. In (8) the last index is one. This gives a uniformly bounded multiple of a chosen adjoint; its volume is not bounded by that theorem.

The normalization in the accepted [geometry section](../input/openai/numerical-semiampleness/sections/geometry.tex), labels `eq:scaling` and `j:volume-window`, is

\[
 P_t=r(t)(L+tA),\qquad r(t)\longrightarrow\infty,
 \qquad P_t^n\longrightarrow\epsilon^n.
\tag{9}
\]

It is applied under the contradiction hypothesis $L^n=0$. The source explicitly defines uniformity in this argument as independence of $t$, with parameters fixed before $t$ tends to zero. This is enough to prove bigness of a nef divisor of full nef dimension. It does not assert uniformity across all polarized threefolds.

For a big nef Cartier divisor, (9) cannot have the same asymptotics. More generally, if $P-rL$ is nef and $P^3\leq C_0$, mixed nef positivity gives

\[
 r^3L^3\leq P^3\leq C_0,
 \qquad r\leq(C_0/L^3)^{1/3}.
\tag{10}
\]

In rank one, set $P=aL$, $D_0=0$, $A_0=L$. Taking the exact constants $C_0=a^3d$, $C_1=1/a$, $r=a$ in (8) gives

\[
 a\leq(m_3/a)^2a^3d
 \quad\Longleftrightarrow\quad
 1\leq m_3^2d.
\tag{11}
\]

Thus this direct specialization provides a lower volume condition, already weaker than $d\geq1$. The failure is an exact scaling calculation; it is not a challenge to the accepted theorem.

## A precise denominator reformulation

For an arbitrary smooth projective threefold define

\[
 a(X)=\min\{A^3:A\text{ is an ample Cartier divisor on }X\},
\]

and define the least normalized Cartier denominator

\[
 q(X)=\min\left\{q\in\mathbf Z_{>0}:\exists\text{ ample rational Cartier }P,
 \ 0<P^3\leq1,\ qP\text{ Cartier}\right\}.
\]

Both minima exist. There is the exact identity

\[
 \boxed{q(X)=\left\lceil a(X)^{1/3}\right\rceil.}
\tag{12}
\]

Indeed, an eligible $P,q$ gives the ample Cartier divisor $qP$ with cube at most $q^3$, so $a(X)\leq q^3$. Conversely, choose $A$ with $A^3=a(X)$ and set $q=\lceil a(X)^{1/3}\rceil$, $P=A/q$. Then $P^3\leq1$ and $qP=A$.

For the rank-one class above, $a(X)=d$. Thus normalizing the polarization volume and then seeking a uniform Cartier denominator is exactly the primitive-volume problem, up to taking a cube root. The accepted semiampleness theorem contains no such denominator bound. Rescaling the nef summand in Birkar–Zhang accordingly transfers the missing uniformity into a parameter on which its birationality integer is allowed to depend.

A bound $q(X)\leq Q$ would nevertheless suffice for the original Hodge target. The existing [integral-polarization note](integral-small-transition.md) records that $8A$ is very ample for every ample $A$ on the target class. Combining that input with the elementary estimate in [polarized-bound.md](polarized-bound.md) gives

\[
 h^{1,1}(X)+h^{2,1}(X)
 \leq38(8A)^3
 \leq19456Q^3.
\tag{13}
\]

This sufficient hypothesis is stronger than Hodge boundedness; no equivalence with the original target is claimed.

## Next geometric input

The accepted result supplies semiampleness, and [the covering-degree follow-up](curve-center-multiplicity.md) closes the genus-two exceptional incidence problem. The remaining uniform input is one of the following:

* A geometric production mechanism for useful lower-threshold jet centers; the Riemann–Roch coefficient alone cannot meet the low-genus thresholds, and both the elliptic and genus-two high-jet alternatives are now excluded.
* A uniformly bounded degree for some covering family, which would give $L^3\leq27e^3$ by [the covering-degree estimate](curve-center-multiplicity.md), or a direct Hodge bound independent of that degree.
* A uniformly bounded normalized Cartier denominator, or a direct upper bound for a small positive second-Chern pairing as discussed in [rank-one-energy.md](rank-one-energy.md).

The second route is now complete for [actual Galois normalized evaluations](galois-covering-genus-bound.md) that are quasi-finite along complete general fibres of bounded genus $2\leq g\leq G$: $e\leq4(g-1)$ and $L^3\leq1728(g-1)^3$. An arbitrary family still requires control of unramified-sheet intersections or exceptional evaluation; taking a Galois closure does not preserve the required genus and quasi-finiteness hypotheses.

For the separate nonfibred residual with $\rho>36$, [minimal-chern-section-reduction.md](minimal-chern-section-reduction.md) gives bounded-volume branches for an actual global intrinsic-Chern minimizer: one section yields volume at most five, and a complete pencil without fixed divisors yields volume at most eleven. With at least two sections, a fixed part forces an actual negative-Chern prime. A system without fixed divisors whose image has dimension at least two remains untreated; this reduction supplies neither the general polarization bound nor the rank-one bound sought here.

These are separate inputs. Effective birationality, actual semiampleness of a chosen ample divisor, and Picard rank one do not supply them through the bounded-curve inequality alone.
