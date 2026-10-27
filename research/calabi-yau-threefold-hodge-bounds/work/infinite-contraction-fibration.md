# A fibration from infinitely many conic contractions

Date: 2026-10-13. Scope updated: 2026-10-27. Status: a deduction for all primitive type-III families on a fixed smooth strict projective Calabi–Yau threefold, pending independent review. The complete numerical bridge verifies the required cube-growth condition. No strict Chern positivity assumption is used. The final semiampleness step applies to an explicitly effective integral nef divisor; it does not assume abundance for an arbitrary rational Chern-null nef class.

## Result

Let $X$ be a fixed smooth strict projective Calabi–Yau threefold. If $X$ has infinitely many primitive type-III contractions, then $X$ admits a proper algebraic fibration. Indeed, for any ample integral $H$, the [complete numerical bridge](complete-type-iii-numerical-bridge.md#fixed-source-cube-growth) verifies the [cube-growth condition (G)](type-iii-positive-sign-finiteness.md#result) on the whole collection $\mathcal F$: every member satisfies $(-E^3)_+\le(\frac{13}{2}C_0+18)H^2E$ for a fixed-source constant $C_0$.

A nonfibred fixed $X$ therefore has only finitely many primitive type-III contractions, including those with nonnormal exceptional divisor. Adding the independent type-II finiteness theorem gives finiteness of all primitive divisorial contractions on this smooth source. The nonfibred hypothesis is essential to this conclusion; it is not a finiteness statement for all contractions on an arbitrary fibred model, or for all smooth birational models at once.

An infinite family with $HE^2\le0$ for one fixed ample $H$ already forces a fibration without using (G): the proof starts directly with that family. The numerical bridge supplies the finite positive-sign discard for an arbitrary infinite type-III family. No unresolved unbounded-ratio alternative remains within the stated smooth-source setting.

The proof produces three exceptional primes $E_1,E_2,E_3$ such that

$$
\boxed{A=E_1+E_2+E_3\text{ is nef},\qquad
A^3=0,\qquad H^2A>0.}
\tag{1}
$$

Since $A$ is effective and integral, threefold log abundance makes it semiample. The associated morphism has image of dimension one or two.

## The square-zero limit

Use the ample integral $H$ from (G). By [positive-sign finiteness](type-iii-positive-sign-finiteness.md), only finitely many members of $\mathcal F$ have $HE^2>0$. Thus the infinite collection contains a sequence of distinct exceptional primes $E_i$ with $HE_i^2\le0$.

Write $m_i=H^2E_i$. The [independent tail correction](type-iii-positive-sign-finiteness.md#uniform-nef-correction-after-finite-discard) gives $E_i+2H$ nef after finite discard. Its compactness argument gives bounded-degree finiteness and, after taking a subsequence,

$$
m_i\to\infty,\qquad E_i/m_i\longrightarrow\alpha,
\qquad\alpha\text{ nef},\quad H^2\alpha=1.
$$

The nonpositive sign and nefness force $H\alpha^2=0$, hence $\alpha^2=0$. Every type-III intersection form has rank two, including for nonnormal exceptional divisors, so

$$
\operatorname{rank}q_\alpha\le2.
\tag{2}
$$

The positive curve factors from the same sign note satisfy

$$
q_{E_i}=\frac14(f_i\otimes\gamma_i+\gamma_i\otimes f_i),
\qquad f_i(E_i)=-2,\qquad \gamma_i(E_i)=-E_i^3,
\tag{3}
$$

with $f_i,\gamma_i\in\overline{\operatorname{NE}}(X)\setminus\{0\}$.

## The orthogonal case is finite

The relation $E_i\alpha^2=0$ splits the sequence into the three cases

$$
\begin{array}{ll}
\text{A:}&f_i(\alpha)=0<\gamma_i(\alpha),\\
\text{B:}&\gamma_i(\alpha)=0<f_i(\alpha),\\
\text{C:}&f_i(\alpha)=\gamma_i(\alpha)=0.
\end{array}
\tag{4}
$$

Case A contributes at most two contraction rays: (3) puts every $f_i$ in the at-most-two-dimensional image of $q_\alpha$, and the intersection of this space with the pointed Mori cone has at most two extremal rays.

Case C is finite as well, even without a restriction on $E_i^3$. In this case $q_\alpha(E_i,-)=0$, so $\alpha HE_i=0$ and $\alpha|_{E_i}\equiv0$.

Suppose there were infinitely many case-C divisors. [Uehara, Proposition 1.10](https://arxiv.org/pdf/math/0312498#page=9) supplies three of them whose sum $D$ is nef. Then $\alpha HD=0$. Since the ample form $q_H$ is negative semidefinite on $\alpha^{\perp_{q_H}}$ with radical $\mathbf R\alpha$, while nefness gives $HD^2\ge0$, one has

$$
D\in\mathbf R_{>0}\alpha.
$$

The divisor $D$ is effective, integral, and nef, so log abundance makes it semiample. Its numerical dimension is one. All case-C primes are vertical for the resulting morphism to a curve. Only finitely many fibres have more than one prime component, and an entire irreducible fibre is nef and cannot be exceptional. Thus only finitely many vertical prime divisors can be type-III exceptional, a contradiction.

This argument also explains why no unproved Chern-null abundance statement is hidden in the orthogonal case: the required effective nef divisor is the supplied sum of three actual exceptional primes.

## The remaining factors share one ray

After removing cases A and C, infinitely many case-B divisors remain. The case-B argument in [nonzero-cube-contraction-finiteness.md](nonzero-cube-contraction-finiteness.md) allows at most one distinct divisor with positive cube and at most one with negative cube. Hence an infinite tail has

$$
E_i^3=0,\qquad \gamma_i(E_i)=0.
\tag{5}
$$

Put $p_i=f_i(\alpha)>0$. Then

$$
q_\alpha(E_i,E_i)=0,\qquad
q_\alpha(H,E_i)=\frac{p_i\gamma_i(H)}4>0.
$$

The form $q_\alpha$ has at most one positive eigenvalue because $\alpha$ is nef. The displayed nonzero null vectors exclude rank one, so its nondegenerate quotient has signature $(1,1)$. All the $E_i$ project to the same future null cone.

For distinct $i,j$, let

$$
a=f_i(E_j)\ge0,\quad b=f_j(E_i)\ge0,\quad
u=\gamma_i(E_j),\quad v=\gamma_j(E_i).
$$

Future null vectors have nonnegative pairing. Equation (3) therefore gives

$$
p_i u=p_j v=4q_\alpha(E_i,E_j)\ge0,
$$

so $u,v\ge0$. Cubic symmetry and (5) give

$$
0=2u+2bv,\qquad0=2v+2au.
$$

Consequently $u=v=0$, and $q_\alpha(E_i,E_j)=0$. In a Lorentzian quotient, nonzero future null vectors with zero pairing are proportional. Hence all covectors $q_\alpha(E_i,-)$ lie on one positive ray. Since

$$
q_\alpha(E_i,-)=\frac{p_i}{4}\gamma_i,
$$

there is a fixed nonzero covector $\gamma$ with

$$
\gamma_i\in\mathbf R_{>0}\gamma,
\qquad\gamma(E_i)=0\quad\text{for every }i.
\tag{6}
$$

Substitute (6) into (3). For any three members of this tail,

$$
E_iE_jE_k
=\frac14\bigl(f_i(E_j)\gamma_i(E_k)
+\gamma_i(E_j)f_i(E_k)\bigr)=0.
\tag{7}
$$

Thus the cubic vanishes identically on their linear span.

## The effective nef sum

Apply Uehara's three-divisor nef-sum theorem once more, now to the infinite case-B tail. It produces $A=E_1+E_2+E_3$ nef. Equation (7) gives $A^3=0$, while effectivity gives $H^2A>0$.

The effective nef divisor $A$ is semiample by threefold log abundance: for sufficiently small rational $\delta>0$, the pair $(X,\delta A)$ is klt and $K_X+\delta A=\delta A$ is nef. This semiampleness fact is also recalled in [Uehara, Fact (iv)](https://arxiv.org/pdf/math/0312498#page=6). Since $A$ is nonzero and not big, the resulting morphism has positive-dimensional base of dimension less than three. This proves (1) and the theorem.

## Exact high-rank implication

The theorem gives finiteness of all primitive divisorial walls on a nonfibred fixed smooth strict projective $X$. With no small extremal contraction, all primitive birational walls are then finite. The complete numerical bridge supplies (G) for every type-III divisor, so there is no further nonnormal finite-wall hypothesis. Small contractions remain outside this finiteness assertion.

Under the nonfibred and no-small-contraction hypotheses, the wall-accumulation criterion in [high-rank-cubic-boundary.md](high-rank-cubic-boundary.md) excludes every nonzero real nef class with $\alpha^3=0$ and $c_2(X)\alpha>0$ in the rank range where that criterion applies. The [polyhedral reduction](chern-null-polyhedral-reduction.md) consequently applies without an extra finite-wall assumption. A Chern-null nef boundary can still remain. The theorem does not by itself make an arbitrary rational nef Chern-null divisor effective or semiample.

Accordingly, the statement $\rho>40$ and no small contraction implies a fibration is not asserted here without an additional argument for that Chern-null boundary. In particular, the effective divisor $A$ constructed in this proof depends on having infinitely many actual divisorial contractions; it is unavailable merely from the existence of a rational numerical-dimension-one nef class.
