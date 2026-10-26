# Maximal nonbig support and canonical reduction

Date: 2026-10-22. Scope corrected and qualitative conclusion restored: 2026-10-27. Status: the maximal-support construction remains a general deduction from the accepted MMP and semiampleness input, pending independent review. Its effective boundary program does not use the prime Chern floor. The [independent boundary repair](big-divisor-boundary-rationality.md) now restores the exclusion of rational singular boundary classes and the rank-one consequence from mere rational polyhedrality without that floor. This continues [accepted-mmp-transition-reduction.md](accepted-mmp-transition-reduction.md). No isolated construction, universal Picard bound, or Hodge bound is asserted.

Current status: the old Chern-budget proof in [canonical-boundary-rationality.md](canonical-boundary-rationality.md) needs a floor hypothesis, but [big-divisor boundary rationality](big-divisor-boundary-rationality.md) supplies a separate qualitative proof. It gives rational exceptional $\sigma$ coefficients, rational nonvanishing and existence of a finite canonical program without that floor. Consequently nonzero rational pseudoeffective boundary classes are excluded at the endpoint, and rational polyhedrality of the original closed pseudoeffective cone again suffices for a rank-one canonical endpoint. The quantitative Chern-based program bound is not restored. Maximal-support production, optimality, the all-primes-big property and the effective-facet argument remain independent of either boundary proof.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold whose birational class contains no fibered smooth projective Calabi–Yau threefold. Define

$$
p(X)=\max\{\#\operatorname{Supp}E:
E\text{ is an effective rational nonbig divisor on }X\},
\tag{1}
$$

where the zero divisor is allowed and has empty support. The previous [ordinary nonbig-boundary theorem](accepted-mmp-transition-reduction.md#ordinary-nonbig-boundary) gives

$$
0\le p(X)\le\rho(X)-1.
\tag{2}
$$

**Maximal-support reduction.** There are a smooth projective Calabi–Yau threefold $Z$ obtained from $X$ by finitely many smooth flops, a projective $\mathbf Q$-factorial canonical threefold $Y$ with $K_Y\sim0$, and a crepant projective birational morphism

$$
h:Z\longrightarrow Y
$$

such that

$$
\boxed{\rho(Y)=\rho(X)-p(X),}
\tag{3}
$$

and every nonzero effective real divisor on $Y$ is big. The number in (3) is the smallest Picard number of any $\mathbf Q$-factorial canonical Calabi–Yau model admitting a smooth projective crepant resolution birational to $X$.

Every $\mathbf Q$-factorial canonical model obtained from $Y$ by a finite sequence of projective small crepant modifications still has this absence of nonbig primes. Thus it admits no crepant divisorial contraction, even after changing its small model. Rank reduction has ended for a geometric reason, rather than just because a chosen boundary vanished.

The following cone consequences record the reduction. The independent qualitative boundary theorem now excludes the rational-boundary alternatives:

* Its actual effective cone and actual movable cone coincide with the big cone together with zero. Their closures agree, but their nonzero boundary is not effective.
* If this common closed cone has a nonzero rational boundary class, infinitely many distinct **marked nef chambers** are needed to cover its big rational classes near that boundary. In particular, when $\rho(Y)\ge2$ and its closed pseudoeffective cone is rational polyhedral, a finite marked chamber cover is impossible.
* The [smooth rational movable saturation theorem](small-wall-nef-trace-production.md) makes such a rational boundary class impossible when the endpoint is smooth. The argument below forces an irrational exceptional coefficient on a hypothetical singular rational boundary. The independent big-divisor denominator and boundary-rationality theorem excludes that possibility as well, without a prime-floor assumption.

## Construction and optimality

Choose $E$ attaining (1). Its support can be contracted by the finite crepant program of the preceding note: $E$ is already effective, so a small rational multiple is an ordinary klt boundary and the accepted terminating boundary MMP applies directly. This does not invoke rationality or termination for an arbitrary pseudoeffective class, nor the prime Chern floor. The [canonical-small-flop lifting theorem](canonical-small-flop-lifting.md) maintains a smooth projective crepant source through every small step; a divisorial step is handled by composing its current smooth resolution with the contraction. The final diagram has $Z$ smoothly flop-equivalent to $X$, and the exceptional primes of $h$ are precisely the strict transforms of the $p(X)$ original components. This gives (3).

Suppose $Y$ had a nonbig prime divisor $G$. Since $Y$ is $\mathbf Q$-factorial, $G$ is rational Cartier. Let $F$ be the reduced sum of all $h$-exceptional primes. Then

$$
h^*G+F
\tag{4}
$$

is effective and has at least $p(X)+1$ distinct prime components. It is not big: for every sufficiently divisible positive $m$, normality of $Y$ gives

$$
h_*\mathcal O_Z(mF)=\mathcal O_Y,
\qquad
H^0\bigl(Z,m(h^*G+F)\bigr)=H^0(Y,mG).
\tag{5}
$$

Here the first equality uses that $F$ is effective and exceptional; a rational function allowed poles only over a codimension-at-least-two subset extends across that subset on a normal variety. Transporting (4) back through the small map $X\dashrightarrow Z$ preserves its support cardinality, effectivity and section dimensions. This contradicts the definition of $p(X)$.

Every prime on $Y$ is therefore big. A nonzero effective real divisor is a finite positive combination of primes; one big summand and the remaining pseudoeffective summands make the whole divisor big. This proves the endpoint assertion.

The invariant $p(X)$ is unchanged by any smooth Calabi–Yau birational replacement: such replacements are small in codimension one, preserve prime divisors, and identify the complete section spaces of corresponding divisors. Now consider any other projective crepant resolution

$$
g:V\longrightarrow T,
$$

where $V$ is a smooth projective Calabi–Yau birational to $X$, and $T$ is projective, $\mathbf Q$-factorial and canonical. If $g$ has $q$ exceptional primes, their reduced sum has section space of dimension one in every positive degree, by the first part of (5). It is consequently nonbig, so $q\le p(V)=p(X)$. The relative Picard-number formula for a projective birational morphism to a $\mathbf Q$-factorial target gives

$$
\rho(T)=\rho(V)-q\ge\rho(X)-p(X).
\tag{6}
$$

This proves the claimed minimality of (3). No bound independent of $X$ has been introduced.

## The actual cone at the endpoint

Let $\operatorname{Eff}_{\mathrm{fin}}(Y)$ denote the cone of numerical classes of finite effective real divisors. Let $\operatorname{Mov}_{\mathrm{fin}}(Y)$ be the cone generated by rational divisors that have a positive Cartier multiple with nonempty complete system and no fixed prime. These are the actual cones before taking closure.

For a prime divisor $G$ on $Y$, bigness implies that $h^0(Y,mG)>1$ for some sufficiently divisible $m$. Choose an effective member $G_m\ne mG$ of that complete system, and write

$$
G_m=aG+R,
\qquad G\not\subseteq\operatorname{Supp}R.
$$

Necessarily $a<m$. If $a\ge m$, the effective divisor $G_m-mG$ would be rational-linearly trivial and hence zero, by intersection with an ample complete-intersection curve. Therefore

$$
R\sim_{\mathbf Q}(m-a)G
\tag{7}
$$

is an effective representative avoiding $G$. After clearing denominators, the associated complete system also contains the multiple of $G$ itself; the two members have no common prime. Thus a positive multiple of **every prime divisor** on $Y$ has a movable complete system.

It follows that

$$
\boxed{
\operatorname{Eff}_{\mathrm{fin}}(Y)
=\operatorname{Mov}_{\mathrm{fin}}(Y)
=\operatorname{Big}(Y)\cup\{0\}.}
\tag{8}
$$

For the last equality, every nonzero effective real divisor is big by the reduction. Conversely, every real big numerical class is a finite positive combination of rational big classes chosen in a small rational simplex around it; each rational big class has an effective multiple. Thus it belongs to the finite effective cone.

Taking closures gives

$$
\boxed{\overline{\operatorname{Eff}}(Y)
=\overline{\operatorname{Mov}}(Y).}
\tag{9}
$$

The rational points on the nonzero boundary of (9), if any, have no effective rational representative and no nef trace on a finite higher model. For the latter assertion, repeat the nef-trace proof of the preceding note on the $\mathbf Q$-factorial canonical model: a small coefficient gives a generalized klt pair, movable traces rule out divisorial steps, and the accepted MMP provides a nef endpoint. Canonical-small-flop lifting retains a smooth crepant source, while [accepted semiampleness on canonical models](accepted-semiampleness-branch-closure.md#fibration-and-transfer) makes the rational nef endpoint semiample. A nonzero nonbig trace would therefore give a fibration of that smooth source, contradicting the original hypothesis.

Equation (9) is a closed-cone equality, not a realization theorem for its rational boundary. Equation (8) identifies exactly the missing boundary realization.

## Persistence on a small model

A projective small birational map identifies prime divisors and complete section spaces on the normal source and target. Hence bigness of each prime persists on every projective $\mathbf Q$-factorial canonical small model of $Y$; so do (8) and (9).

If one such model had a crepant divisorial contraction, its exceptional prime would have a one-dimensional section space in all positive degrees, by (5) applied to the contraction. It would be nonbig, contradicting persistence. Thus no further crepant divisorial rank drop is available after any finite small modification.

This also shows why merely selecting another boundary cannot force the endpoint rank down to one. Every nonzero effective boundary is now big. Its minimal-model program changes only the small model, and its semiample endpoint is birational rather than a lower-dimensional fibration.

## Chamber accumulation at a rational boundary

This section proves the conditional accumulation argument without the prime Chern floor. The [independent boundary theorem](big-divisor-boundary-rationality.md#restored-conclusion-and-remaining-limit) now excludes its hypothesized nonzero rational boundary class. The argument is retained to identify the chamber obstruction that rational nonvanishing resolves; it is no longer a surviving boundary branch under the accepted input.

Consider the nef cones of the projective $\mathbf Q$-factorial canonical small models of $Y$, transported to $N^1(Y)_{\mathbf R}$ by their markings. Every rational big class belongs to at least one such transported nef cone. Indeed, (8) gives an effective movable multiple, and its ordinary boundary MMP is small and terminates with a nef model. This uses exactly the chosen terminating MMP from the accepted input.

Let

$$
0\ne D\in\partial\overline{\operatorname{Eff}}(Y)
\cap N^1(Y)_{\mathbf Q}.
$$

Fix an ample rational class $A$, choose rational $\epsilon_n\downarrow0$, and choose a nef endpoint for each big class $D+\epsilon_nA$. These endpoints cannot occupy only finitely many distinct transported nef cones. Otherwise one cone contains infinitely many of the classes; closedness puts $D$ in that cone. On that model, $D$ is rational nef, nonzero and nonbig. Accepted semiampleness and its smooth crepant resolution would then yield a fibered smooth Calabi–Yau model, a contradiction.

Therefore every neighborhood of $D$ requires infinitely many marked nef chambers to cover its rational big classes. No assertion about unbounded flop length is made: infinitely many chambers can be reached by different choices, and the argument bounds neither the number of choices at one stage nor the length of a shortest path.

In particular,

$$
\begin{gathered}
\rho(Y)\ge2,\qquad
\overline{\operatorname{Eff}}(Y)\text{ rational polyhedral}
\\[2pt]
\Longrightarrow\quad
\text{no finite marked nef-chamber cover of the big rational cone}.
\end{gathered}
\tag{10}
$$

A full-dimensional pointed rational polyhedral cone of dimension at least two has a nonzero rational proper-boundary ray, which supplies $D$.

Without the rational-boundary hypothesis, a finite chamber cover is not excluded by this argument. A real nonbig nef boundary class may have an irrational ray, and the accepted numerical-semiampleness input concerns rational divisors. The exact necessary condition for a finite marked chamber cover is therefore

$$
\partial\overline{\operatorname{Eff}}(Y)
\cap N^1(Y)_{\mathbf Q}=\{0\}.
\tag{11}
$$

Marked cones must be counted here. Finiteness of models only up to unmarked isomorphism is weaker: distinct markings, including those induced by birational self-maps, can produce distinct transported nef cones.

## An effective facet gives rank one

There is a useful sufficient condition on the original $X$. Suppose a proper face $F$ of $\overline{\operatorname{Eff}}(X)$ has dimension $\rho(X)-1$ and is spanned by numerical classes of effective rational divisors. Choose finitely many such divisors whose classes span $F$, and add them. Their sum is nonbig because it belongs to a proper boundary face. If its prime support has size $q$, that support spans $F$, so $q\ge\rho(X)-1$. The nonbig-support theorem gives the reverse inequality. Hence

$$
p(X)=\rho(X)-1,
\qquad \rho(Y)=1.
\tag{12}
$$

More generally, within any proper face, the prime divisors whose classes lie on that face are numerically independent and number at most its dimension: any finite selection has nonbig sum, so the preceding independence theorem applies. In particular, the effective divisors on an effective facet in (12) are supported on precisely its $\rho(X)-1$ independent primes; an additional prime would contradict that bound.

A closed effective cone generated by finitely many effective rational classes satisfies the facet hypothesis. This facet argument needs effective representatives of the rational extremal rays; rational polyhedrality of the closure does not supply those representatives by convex geometry. The [independent rational nonvanishing theorem](big-divisor-boundary-rationality.md#nonvanishing-on-the-rational-boundary) supplies them without the prime Chern floor. Its endpoint consequence proves rank-one reduction from rational polyhedrality of the original closed pseudoeffective cone without separately assuming effective representatives. The effective-facet argument (12) itself does not need this additional boundary theorem.

Even (12) yields a canonical rank-one model, not a bounded family of such models. A uniform polarization, bounded endpoint degree, or a separate canonical degeneration bound is still required to turn this reduction into a universal Hodge bound.

## Irrational exceptional multiplicity at a rational boundary

Current status: the [independent boundary-denominator theorem](big-divisor-boundary-rationality.md#interior-arithmetic-forces-boundary-arithmetic) proves rationality of every coefficient considered here without a Chern-floor hypothesis. Together with (15), that excludes the assumed rational boundary. The conditional implication (15) remains useful as the exact obstruction resolved by the new proof.

The concurrent [Chern descent theorem](small-wall-nef-trace-production.md) proves that every rational closed movable class on a **smooth** strict projective Calabi–Yau threefold reaches a nef, hence semiample, model by finitely many smooth flops. It does not automatically apply to the singular $Y$, because pullback of a movable class can acquire exceptional fixed part.

The earlier obstruction can be identified as follows. Let $0\ne D$ be a rational class on the boundary of (9). On the smooth crepant source take the divisorial Zariski decomposition

$$
h^*D=P_\sigma(h^*D)+N_\sigma(h^*D).
\tag{13}
$$

The positive part is a real closed movable class and the negative part is effective with finite support, using the standard properties already recorded in [closed-divisor-null-face.md](closed-divisor-null-face.md#divisorial-zariski-decomposition).

Every component of $N_\sigma(h^*D)$ must be $h$-exceptional. Otherwise its prime image on $Y$ would be big, and pushing forward (13) would express $D$ as a positive multiple of a big prime plus a pseudoeffective class. This would make $D$ big, a contradiction. Therefore

$$
N_\sigma(h^*D)=\sum_{i=1}^{p(X)}a_iF_i,
\qquad a_i\ge0,
\qquad h_*P_\sigma(h^*D)=D.
\tag{14}
$$

The positive part is nonzero and nonbig. If all $a_i$ were rational, it would be rational as well. Smooth rational movable saturation would then provide an effective rational representative on $Z$; pushing it forward gives an effective rational representative of $D$ on $Y$, contradicting (8). Hence

$$
\boxed{D\in\partial\overline{\operatorname{Eff}}(Y)_{\mathbf Q}\setminus\{0\}
\quad\Longrightarrow\quad
\text{at least one }a_i\text{ in (14) is irrational}.}
\tag{15}
$$

This has two immediate consequences. If $p(X)=0$, the source itself has no nonbig primes, and its closed pseudoeffective cone has no nonzero rational boundary point. More generally, a rationality theorem for the exceptional coefficients in (14) would exclude every nonzero rational boundary point on the reduced canonical endpoint. In particular, rational polyhedrality of that closed cone together with such coefficient rationality forces $\rho(Y)=1$.

The smooth theorem alone therefore forces both marked-chamber accumulation and the irrational exceptional multiplicity (15). The independent big-divisor argument supplies the missing boundary rationality and excludes such a rational singular boundary without the floor. The present conditional argument did not assume coefficient rationality and is unchanged by that repair.

## The terminal singularity barrier

Canonical rank reduction cannot generally be upgraded to rank reduction among terminal models. If a $\mathbf Q$-factorial terminal $K$-trivial threefold $T$ is crepant birational to the smooth $X$, the birational map extracts and contracts no divisors. For example, a prime on $X$ has log discrepancy one; if it were exceptional over terminal $T$, its log discrepancy there would be strictly greater than one, contradicting crepancy. The reverse direction uses the same argument for a prime on $T$ exceptional over smooth $X$.

Thus the map is an isomorphism in codimension one and

$$
\rho(T)=\rho(X).
\tag{16}
$$

In dimension three such minimal models are connected by flops; terminal flops from a smooth source preserve smoothness. Equivalently, a projective crepant resolution of a $\mathbf Q$-factorial terminal target cannot contain exceptional primes, and a nontrivial projective small resolution to a $\mathbf Q$-factorial target is impossible. The divisorial decrease in (3) necessarily uses canonical nonterminal singularities.

The remaining general task is to control canonical endpoints satisfying (8)–(9), whose nonzero boundary is entirely irrational by the repaired qualitative theorem, and to bound the geometry of rank-one endpoints obtained in the rational-polyhedral case. The exceptional multiplicity obstruction (15) is closed without a prime-floor assumption. Maximal support and qualitative finite-program existence still supply no uniform source-rank, polarization-volume or Hodge bound; the numerical Chern-based program budget retains its separate hypothesis.
