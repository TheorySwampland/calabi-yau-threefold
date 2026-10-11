# Absolute flop orbit and deformation finiteness

Status: focused literature investigation with subsequent geometric deductions, 2026-10-12. This note does not assume the cone conjecture in general; the sufficient seed hypothesis below is explicit. All threefolds below are smooth projective over \(\mathbb C\), with \(K_X\simeq\mathcal O_X\) and \(h^1(\mathcal O_X)=h^2(\mathcal O_X)=0\), unless stated otherwise.

## Question

For a fixed threefold \(X\), write \(\operatorname{Bir}_{\rm sm}(X)\) for its smooth projective Calabi–Yau birational models. For a collection \(\mathcal F\), write \(\operatorname{Bir}_{\rm sm}(\mathcal F)=\bigcup_{X\in\mathcal F}\operatorname{Bir}_{\rm sm}(X)\).

Two questions need to be separated:

* Does \(\operatorname{Bir}_{\rm sm}(X)\) have finitely many smooth deformation classes for each fixed \(X\)?
* If \(\mathcal F\) is a bounded family of fibered threefolds, does \(\operatorname{Bir}_{\rm sm}(\mathcal F)\) have finitely many smooth deformation classes?

No unconditional general theorem answering either question was identified in this investigation. This is a report on the checked sources, not a claim that a literature search proves a formal open-problem statement. The stronger finiteness of isomorphism classes of all absolute minimal models is a familiar conjectural consequence of the movable cone conjecture. Relative finiteness over a fixed positive-dimensional base does not establish either absolute assertion.

Even an affirmative answer to the first question would not alone answer the second: a union of finite sets indexed by the infinitely many fibers of a finite-type family need not be finite. A family-level argument is required.

## Precise known bound

For a smooth projective Calabi–Yau threefold \(Z\), define its smallest ample volume by

\[
v_{\rm amp}(Z)=\min\{L^3:L\in\operatorname{Pic}(Z)\text{ is ample}\}.
\]

The minimum exists because the set is a nonempty subset of the positive integers. Szendrői, *Some finiteness results for Calabi–Yau threefolds*, [author PDF](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf), proves:

* Lemma 4.1: an upper bound on \(L^3\) permits only finitely many Hilbert polynomials of polarized smooth Calabi–Yau threefolds.
* Theorem 4.2: a fixed polarized integral \(H^3\) period point together with such a volume bound gives finitely many polarized isomorphism classes.
* Corollary 4.4, p. 698: for fixed \(X\) and integer \(\kappa>0\), only finitely many minimal models of \(X\), up to ordinary isomorphism, admit an ample \(L\) with \(L^3\leq\kappa\).

The corollary uses invariance of smoothness and polarized integral third cohomology under threefold flops. Thus the following equivalence is an immediate deduction:

\[
\#\bigl(\operatorname{Bir}_{\rm sm}(X)/\simeq\bigr)<\infty
\quad\Longleftrightarrow\quad
\sup_{Z\in\operatorname{Bir}_{\rm sm}(X)}v_{\rm amp}(Z)<\infty.
\]

Consequently any hypothetical infinite sequence of pairwise nonisomorphic smooth minimal models in one birational class must have unbounded smallest ample volume. This gives a concrete quantitative formulation of the missing boundedness input.

For any collection of smooth strict Calabi–Yau threefolds, a uniform bound on \(v_{\rm amp}\) also gives finite-type boundedness, by the finite Hilbert-polynomial conclusion and the Hilbert scheme. Conversely, a projective finite-type bounding family supplies a uniform ample-volume bound after finite stratification. Therefore the family-level problem has the sufficient, concrete bridge

\[
\sup_{Z\in\operatorname{Bir}_{\rm sm}(\mathcal F)}v_{\rm amp}(Z)<\infty
\quad\Longrightarrow\quad
\operatorname{Bir}_{\rm sm}(\mathcal F)\text{ is bounded}
\quad\Longrightarrow\quad
\#\bigl(\operatorname{Bir}_{\rm sm}(\mathcal F)/\sim_{\rm def}\bigr)<\infty.
\]

The last implication follows after finite flat stratification and restriction to smooth Calabi–Yau fibers, followed by a finite stratification of the entire remaining parameter space into connected smooth locally closed strata. The resulting families realize exactly the allowed deformation relation; singular parameter points are retained in lower-dimensional strata. See the Calabi–Yau locus construction in [Numerical route to deformation finiteness](numerical-route.md#bounded-volume-lemma). The later [generic-cone theorem](quotient-cone-action.md) identifies algebraic boundedness with deformation finiteness for strict CY collections. Neither conclusion is established here for unrestricted birational saturation.

## Deformation is not boundedness

Finitely many unpolarized smooth deformation classes must not silently be replaced by finite-type boundedness. A deformation relation allows a chain of families and need not supply one polarization or a uniform degree across the entire class. The exact weaker numerical target is the class minimum \(\nu([X])=\min_{Y\sim_{\rm def}X}v_{\rm amp}(Y)\), derived in the [numerical reduction](numerical-route.md#exact-global-reduction). Bounding \(\nu\) on classes meeting absolute birational saturation is enough; bounding \(v_{\rm amp}\) on every member of that saturation is stronger.

Szendrői Corollary 4.3 has an extra geometric hypothesis: no deformation of the threefold contains an elliptic quasi-ruled surface. Under that hypothesis Wilson's ample-cone deformation argument gives a uniform ample class and the fixed period point has finitely many isomorphism classes within the deformation class. The hypothesis is essential to that argument as stated.

In the special scope of simply connected threefolds with \(\rho=2\), Wilson's [*Boundedness questions for Calabi–Yau threefolds*, Theorem 0.3](https://arxiv.org/abs/1706.01268) gives boundedness from the integral cubic form and \(c_2\) form. These forms are smooth deformation invariants. Hence finitely many deformation types among models in this special scope imply boundedness and then, by Szendrői, finitely many isomorphism types. The [completed rank-two deduction](rank-two-geometry.md#deformation-saturation) supplies the deformation-finiteness premise whenever a deformation-equivalent seed satisfies the \(\operatorname{Mov}^{+}\) cone conjecture; it also bounds the birational saturation of that seed's entire smooth deformation class. Without such input, Wilson's theorem alone does not prove orbit finiteness.

That deduction establishes a one-step birational saturation. The subsequent [closure argument](rank-two-closure.md) adds reverse extension of general-fiber models and proves that deformation saturation and smooth birational saturation commute. It therefore extends the conclusion to the entire closure under arbitrary finite alternation: for a simply connected rank-two \(\operatorname{Mov}^{+}\) seed, this closure has finitely many deformation classes and is bounded. The unrestricted finite-\(\operatorname{Bir}\) irrational-boundary case remains outside this conclusion.

## Why fibered boundedness does not close the gap

Filipazzi–Hacon–Svaldi, [*Boundedness of elliptic Calabi–Yau threefolds*](https://ems.press/content/serial-article-files/47769), JEMS, online 2024, proves boundedness of actual elliptic threefolds in Theorem 1.1. The proof uses minimal-model finiteness over the base and lifts flops preserving that base to the bounding family. Theorem 6.18 requires relatively minimal elliptic fibrations, cohomological vanishing, boundedness in codimension one, and bounded bases. Remark 6.19 describes the general strategy beyond this case: a suitable cone conjecture plus extension of fiber flops would give an analogous boundedness result.

Engel–Filipazzi–Greer–Mauri–Svaldi, [*Boundedness of some fibered K-trivial varieties*, arXiv:2507.00973v1](https://arxiv.org/html/2507.00973v1), Theorem 8.2 and Corollary 8.3 extend the fibered result. Their mechanism still concerns maps preserving the base. Definition 2.27 distinguishes generic isomorphism from generic birational equivalence; Theorem 8.2 assumes generic boundedness with bounded base and geometric movable-cone finiteness for the relevant fibrations. Definition 2.10 requires a positive-dimensional base. Thus substituting \(X\to\operatorname{Spec}\mathbb C\) is not an application of their theorem; even if one enlarged the definition, generic boundedness over a point would already be ordinary boundedness.

A rational map obtained by transporting a fibration across an arbitrary flop need not remain a morphism. Therefore absolute birational saturation is a larger target for these methods. The separately investigated complete-intersection example in this research unit gives a sharper obstruction: one flop leaves every deformation class admitting any nontrivial fibration. That example refutes the inclusion of absolute birational saturation in deformation saturation of the fibered locus, but it does not refute finiteness of the larger set.

## Conditional family reduction

The following remains a sufficient condition for boundedness. For deformation finiteness alone, the later [generic-model proposition](generic-orbit.md) gives a sharper criterion: finiteness of the smooth models of the geometric generic fiber suffices, and the needed individual algebraic extension is proved there. No finite relative list is required for that weaker conclusion.

Let \(\mathcal X\to T\) be a finite-type projective family of smooth strict Calabi–Yau threefolds. Suppose that after a finite stratification of \(T\) and suitable finite-type base changes:

1. Every smooth birational model \(Z\) of a fiber \(\mathcal X_t\) occurs as a fiber of a relative minimal model \(\mathcal X\dashrightarrow\mathcal X'\) over that stratum.
2. There are only finitely many such total-space minimal models, up to isomorphism over the stratum.

Then \(\operatorname{Bir}_{\rm sm}(\mathcal X/T)\) is bounded, hence has finitely many smooth deformation classes: take the union of those finitely many total-space families, retain the smooth Calabi–Yau fibers after flat stratification, and stratify their entire parameter locus into finitely many connected smooth locally closed strata. This proof follows from the two explicit hypotheses and the exact bounded-volume lemma linked above; it does not use any unproved implication about arbitrary deformations.

The FHS argument provides the model for hypothesis 1 via extension of divisor classes and movable divisors; its Theorem 4.2 and Remark 4.3 are relevant. Hypothesis 2, for \(\mathcal X\to T\) of relative dimension three, is the additional cone/minimal-model finiteness input. Applying relative finiteness only to \(\mathcal X\to\mathcal Y\) from a fibration \(\mathcal X\to\mathcal Y\to T\) controls fewer models.

For a precise general result supporting the conditional route, Höring–Pacienza–Xie, [arXiv:2410.11987v1, Theorem 1.7](https://arxiv.org/html/2410.11987v1), proves an equivalence between the relative effective movable cone conjecture and the conjunction of relative nef cone conjectures and finiteness of small modifications over the base, under their klt \(K\)-trivial setup, vanishing irregularity of a very general fiber, a \(\mathbb Q\)-factorial base, and existence of good minimal models for effective klt pairs on the fiber. This is a conditional criterion here, not an unconditional theorem for arbitrary families of Calabi–Yau threefolds.

Lutz, [*The Morrison cone conjecture under deformation*, arXiv:2410.05949v3, Theorem 1.1](https://arxiv.org/html/2410.05949v3), proves deformation invariance of the nef and movable cone conjectures for smooth strict Calabi–Yau threefolds, formulated for the rational hull cones \(\operatorname{Nef}^+\), \(\operatorname{Mov}^+\). The [rank-two rational-hull bridge](rank-two-geometry.md#rational-hull-bridge) now handles the relevant distinction: infinite \(\operatorname{Bir}\) gives finite model orbits by Lazić–Peternell, while finite \(\operatorname{Bir}\) and a rational polyhedral fundamental domain force the closed movable cone to have rational boundary, excluding an infinite directed chamber chain. Therefore a known \(\operatorname{Mov}^+\) seed in a rank-two deformation class supplies geometric-generic model finiteness for its finite-type source families, and the generic-model proposition gives finite deformation saturation. This argument does not identify rational-hull and effective cones in general or require a relative automorphism-group identification. The missing starting proof for arbitrary deformation classes remains explicit.

## Concrete obstruction to a shortcut

A bounded family provides relatively ample divisors of bounded volume. Under a flop, their strict transforms remain big and movable, and their section-theoretic volumes are unchanged. They need not remain nef or ample. Thus absolute flop saturation automatically retains a useful bounded *movable* volume, but the Szendrői argument requires a bounded *ample* volume. Replacing one by the other would assume precisely the missing birational control.

This explains why fixed Hodge numbers, a fixed birational \(H^3\) period point, or birational boundedness alone do not complete the proof. The [generic-model proposition](generic-orbit.md) supplies a directly weaker finite-deformation version of the family reduction. Its absolute generic-model input is established under the [rank-two geometric and deformation-seed hypotheses](rank-two-geometry.md), but remains unresolved for arbitrary finite-birational-group classes with a possible irrational non-big accumulation boundary. The [rank-two analysis](rank-two-orbit.md) gives the necessary wall constraints; the [formal fan](formal-rank-two-fan.md) separates numerical feasibility from geometric realization.

## Solved construction

The [complete orbit calculation](flop-volume.md) resolves the explicit 16-curve example and its admissible two-column variants over smooth Picard-number-one Fano fourfolds. It gives exactly two models in the original example, with minimum ample cubes \(17\) and \(341\), while both have minimum big-movable volume \(5\). More generally every model in the absolute birational saturation of that specified Fano template has minimum ample cube at most \(341\). Thus this subclass has finitely many deformation classes.

The later [geometric result](rank-two-geometry.md) goes beyond that template. Two distinct prime divisors of Iitaka dimension zero force the whole nonzero closed movable cone into the big cone and give finitely many marked chambers. The note supplies a concrete Lai–Wang example with two divisorial ends, and separately proves uniqueness of the smooth model for the specified sectioned elliptic case. These yield \(\operatorname{Mov}^{+}\) seeds, so the deformation-saturation conclusions above apply even when the original divisors do not persist. The unrestricted orbit and family questions remain unresolved; in rank two the remaining mechanism is finite \(\operatorname{Bir}\) with irrational non-big boundary and no available seed theorem.
