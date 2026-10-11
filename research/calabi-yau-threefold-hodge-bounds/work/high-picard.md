# Large Picard rank and the residual alternative

Date: 2026-10-12. This note records an exact literature reduction and its elementary consequences. It does not establish an absolute Hodge bound.

## Source theorem

[Nikulin–Shokurov, arXiv:alg-geom/9401010v2, Theorem 0.1 and Theorem 4.3.1](https://arxiv.org/pdf/alg-geom/9401010v2) prove that a smooth projective Calabi–Yau threefold with $\rho>40$ has either a small extremal ray or a nonzero real nef class $\alpha$ with $\alpha^3=0$. Their Theorem 0.1′ supplies a rational class if the nef cone is finite polyhedral and there is no small extremal ray. The abstract landing page retains an earlier threshold of 93; the revised PDF explicitly gives 40.

The rationality hypothesis matters. A real cubic-zero class is not a line bundle. Even a rational class needs semiampleness before it defines a fibration. Likewise, a small contraction need not have a projective Calabi–Yau smoothing to which a transition formula can be applied.

We use the theorem only with these qualifications. Its singular-model extension has additional hypotheses and is not an unrestricted induction through contractions.

## An elementary bounded subclass

Let $\mathcal A$ consist of target threefolds satisfying:

* There is no small extremal ray.
* Every nonzero real nef class has positive cube.
* $e(X)\ge0$.

The source theorem gives $\rho(X)\le40$. Since

\[
s(X)=2\rho(X)-\frac{e(X)}2,
\]

we obtain

\[
\boxed{s(X)\le80\quad\text{on }\mathcal A.}
\]

This is an immediate consequence, not a novelty claim. It cannot remove the sign assumption on $e(X)$. The very existence of a uniform Picard bound for a subclass leaves its deformation dimension uncontrolled.

## A precise escape alternative

Suppose the unrestricted Hodge proposition fails. By the finite-cover and fibration reductions in [geometric-reduction.md](geometric-reduction.md), choose a simply connected sequence outside $\mathcal F^*$ with $s(X_i)\to\infty$. After passing to a subsequence, one of the following holds.

1. **Bounded rank and negative Euler growth:** $\rho(X_i)\le R$ for some $R$, and $e(X_i)\to-\infty$.
2. **Unbounded rank with a small contraction:** $\rho(X_i)\to\infty$, and every $X_i$ has a small extremal ray.
3. **Unbounded rank with a cubic-zero nef boundary:** $\rho(X_i)\to\infty$, no $X_i$ has a small extremal ray, and every $X_i$ has a nonzero real nef class $\alpha_i$ with $\alpha_i^3=0$.

To prove the assertion, either the integer ranks have an infinite bounded subsequence, or extract a subsequence tending to infinity. In the latter case discard the ranks at most 40 and apply the source theorem, then select one of its two alternatives on an infinite subsequence. A subsequence of a sequence with $s\to\infty$ still has $s\to\infty$.

In case 1, the derived numerical-dimension-two theorem in [exceptional-surface.md](exceptional-surface.md) excludes such a rational nef divisor on **every** smooth deformation and smooth Calabi–Yau birational model, after discarding finitely many terms. Indeed, those operations preserve $s,\rho,e$; a semiample divisor would put the variety in $\mathcal F^*$, while a nonsemiample one would force $e\ge0$.

In case 2, primitive conifold monotonicity would be useful only after proving smoothing and suitable endpoint coverage. A flop alone preserves both $\rho$ and $s$ and need not reduce the problem.

The later [four-node Schoen example](small-face-factorization-obstruction.md) shows that a smoothable simultaneous face can have every proper sub-contraction unsmoothable, even after flops over the same target. A [circuit-support estimate](small-face-circuit.md) isolates one possible additional rank input, without supplying a uniform geometric bound.

In case 3, finite polyhedrality would resolve rationality, but has not been established for arbitrary members. Numerical dimension, nef dimension, and semiampleness remain distinct. The nef-dimension results in [nef-dimension-one.md](nef-dimension-one.md) refine the last issue without producing the rational class.

The later [high-rank cubic analysis](high-rank-cubic-boundary.md) separates the arithmetic issue from the nef-cone issue. For $\rho\ge19$, rational zeros of the actual intersection cubic are dense near every nonzero smooth real zero. The remaining obstruction is keeping those rational zeros nef. More precisely, if $X$ has no proper algebraic fibre space structure and $0\ne\alpha\in\operatorname{Nef}(X)$ satisfies $\alpha^3=0$ and $c_2\alpha>0$, every neighbourhood of its ray must meet infinitely many distinct walls of primitive birational contractions. This last conclusion also covers singular points of the cubic.

Consequently, in case 3 with global strict Chern positivity, the absence of a proper fibration forces infinitely many primitive type-III contractions whose exceptional divisor is not both smooth and relatively minimal. If only finitely many exceptional divisors are singular, the smooth exceptional conic bundles must have unbounded second Betti numbers, equivalently unbounded numbers of singular fibres, on each fixed $X$. This is a necessary residual mechanism, not a bound on its complexity.

Even positive Chern pairing for the individual real class does not give numerical effectivity: [an actual simply connected example](simply-connected-real-nef.md) has an irrational nef $D$ with $D^3=0$, $\nu(D)=2$, and $c_2D=12$, but no effective real representative. Its Chern functional is not strictly positive on the full nonzero nef cone, so that stronger condition remains separate.

## Research implication

The theorem identifies where a large-rank sequence must go; it does not show that a large-rank sequence is fibered. Even eliminating cases 2 and 3 would leave case 1, including Picard rank one. A productive next input must therefore either address negative Euler growth at bounded rank or connect all three cases to a common geometric bound. Replacing the threshold 40 by a better constant would not address that obstruction.
