# Obstruction to realizing an infinite model orbit

Date: 2026-10-22. Status: new deductions using the earlier general commutation theorem, the new boundedness criterion, and the primary geometric inputs cited below. The new deductions await independent review. No actual infinite family of strict Calabi–Yau threefolds is constructed.

## Result

Let \(X\) be any member of the [specified strict Calabi–Yau threefold class](../input/56-calabi-yau-threefold-deformation-finiteness.md). Write \(B(X)\) for its smooth projective birational saturation, \(D(X)\) for its smooth deformation class, and \(C(X)\) for the closure under arbitrary finite alternation of these operations.

**Theorem.** The following are equivalent:

1. \(X\) has finitely many smooth projective birational models up to ordinary isomorphism.
2. \(C(X)\) has finitely many of the input's smooth deformation classes.
3. \(C(X)\) is algebraically bounded.

Consequently, the property in condition 1 is invariant under the exact smooth projective deformation relation, and under arbitrary finite alternation of smooth deformation and smooth projective birational modification. No Picard-rank, simple-connectedness, cone-conjecture, or semiampleness hypothesis is needed for this theorem.

This rules out a general proposed realization strategy: start with a known infinite sequence of marked flops having finitely many unmarked target models, deform to destroy its visible symmetries, and repeat. This process cannot produce infinitely many deformation classes or an infinite unmarked orbit. The symmetry group itself need not stay unchanged; the conclusion is about the geometric models.

There is also a separate obstruction to lifting infinitely many Cremona chambers to cyclic Calabi–Yau covers: all the standard cyclic covers with smooth rational nef-anticanonical bases described below form a bounded collection after taking their smooth projective crepant resolutions. This includes singular reduced branch divisors whenever the stipulated crepant resolution exists.

## Proof of the closure theorem

The earlier [deformation and birational closure theorem](rank-two-closure.md#result) is already general despite its filename. It proves

\[
\mathscr R(X)=\{[Z]_{\mathrm{def}}:Z\in B(X)\},
\qquad
X\sim_{\mathrm{def}}X'\Longrightarrow\mathscr R(X)=\mathscr R(X'),
\]

and

\[
B(D(X))=D(B(X))=C(X).
\tag{1}
\]

Its proof uses relative deformation of flops and the intermediate MMP in Lutz's argument, together with an algebraic parameter-space comparison. Its proposition explicitly has no rank or fundamental-group restriction. We use that established unit result rather than repeat its proof.

The [general birational criterion](general-birational-counterexample.md#proof-of-the-birational-criterion) proves that each single strict deformation class is algebraically bounded. The proof folds one integral generic ample class into a nef and big class of fixed cube on each member, then applies Martinelli–Schreieder–Tasin. It also proves that a bounded collection inside one fixed birational class has only finitely many ordinary isomorphism classes, by Szendrői's fixed-period finiteness.

Suppose condition 1 holds, with representatives \(Z_1,\ldots,Z_m\). Equation (1) gives

\[
C(X)=\bigcup_{j=1}^{m}D(Z_j).
\tag{2}
\]

Each term is bounded, so the finite union is bounded. This gives \(1\Rightarrow3\), and boundedness gives \(3\Rightarrow2\) by finite stratification into smooth connected algebraic parameter strata. Conversely, condition 2 makes the right side of (1) a finite union of bounded deformation classes. Hence \(B(X)\) is bounded, and the fixed-birational-class criterion gives condition 1. This proves the equivalence.

If \(Y\in C(X)\), symmetry and transitivity of the two operations give \(C(Y)=C(X)\). Applying the equivalence to \(X\) and \(Y\) proves invariance of model finiteness. The number of unmarked models itself is not asserted to be constant.

There is a more concrete conclusion from (2). The number of deformation classes in \(C(X)\) is at most \(m\), and every integral cubic and second-Chern form appearing in \(C(X)\), up to an integral change of basis, occurs on one of the finitely many original models \(Z_j\). In particular, arbitrary repetition of the two operations cannot create the unbounded cubic discriminants of the formal infinite fan from such a seed.

## Consequence for a symmetry-breaking construction

Known infinite pseudoautomorphism actions provide infinitely many markings, so they are natural places to look for a counterexample. The theorem identifies what must change in such a plan.

For example, a very general smooth hypersurface of multidegree \((2,2,2,2)\) in \((\mathbf P^1)^4\) has infinitely many marked small modifications but only one target variety up to isomorphism. This exact distinction is recalled in [Gachet–Lin–Stenger–Wang, arXiv:2406.07307, Example 2.1](https://arxiv.org/html/2406.07307#S2.SS2.SSS1). Equation (2) therefore puts its entire alternating closure in one smooth deformation class. Special fibers can have different automorphism groups or additional individual models; all such models still belong to that one bounded deformation class.

The same conclusion, with finitely many possible deformation classes instead of one, holds for any seed whose finite unmarked model list is known. It applies even when no cone theorem is available for that seed. Thus deformation of a finite-model seed is not a way to turn a periodic or symmetry-identified infinite chamber system into the desired counterexample.

Lutz's independent geometric explanation is compatible with this conclusion: [arXiv:2410.05949v3, Theorem 5.10 and Proposition 5.11](https://arxiv.org/html/2410.05949v3#S5.SS4) construct the big Wilson and pseudoautomorphism action on the Kuranishi family and show that its action on the deformation base has finite image. The closure theorem above does not require a new argument transferring a fundamental domain between effective and rational-hull cones.

It follows that an infinite-model counterexample would have to occupy an entire alternating component containing no finite-model representative. Finding a special fiber with finitely many models would exclude such a proposed component, even if the generic automorphism group appears much smaller.

## Finite seed reduction for the fibered part

Let \(\mathcal F\) denote the actual fibered strict threefolds. Their boundedness supplies representatives \(X_1,\ldots,X_s\) of the finitely many smooth deformation classes meeting \(\mathcal F\). The accepted semiampleness input and [the rational-boundary descent theorem](general-semiample-reduction.md#deformation-invariance-of-fiberedness) show that each of those full deformation classes remains fibered, although that strengthening is unnecessary for the following equality:

\[
C(\mathcal F)=\bigcup_{i=1}^{s}C(X_i).
\tag{3}
\]

Hence

\[
C(\mathcal F)\text{ is bounded}
\quad\Longleftrightarrow\quad
\text{each }X_i\text{ has finitely many smooth birational models}.
\tag{4}
\]

This extends the earlier rank-two finite-seed reduction to every Picard rank. No family-uniform model-count theorem is required: there are only finitely many fixed seed varieties in (4). Finiteness of all models relative to the original fibration is insufficient, because an absolute flop can destroy that morphism.

The finite seed list is existential. Its existence neither proves that every seed has finitely many absolute models nor places every strict threefold in the alternating closure of \(\mathcal F\).

## A general cyclic-cover obstruction

Consider the following prospective source of actual chamber systems. Let \(Y\) be a smooth rational projective threefold with \(-K_Y\) nef. Let \(M\) be a line bundle, \(r\ge2\), and let \(p:Z\to Y\) be a connected normal standard cyclic cover with reduced branch divisor

\[
B\in|rM|,
\qquad
(r-1)M\sim-K_Y.
\tag{5}
\]

Assume \(Z\) admits a smooth projective crepant resolution \(q:X\to Z\), and that \(X\) satisfies the strict conditions of the original problem. These are genuine geometric hypotheses; existence of the cover alone is not a claim that the resolution exists or is strict.

**Proposition.** The collection of all such \(X\), allowing \(Y,M,r,B\) to vary, is algebraically bounded.

**Proof.** Set

\[
\Delta=\left(1-\frac1r\right)B\sim_{\mathbf Q}-K_Y.
\]

Since \(X\to Z\) is crepant and \(X\) is smooth, \(Z\) is canonical. The finite-cover discrepancy formula makes \((Y,\Delta)\) klt: for a divisorial valuation upstairs with ramification index \(e\), its log discrepancy is \(e\) times that of the corresponding valuation for \((Y,\Delta)\). Choose sufficiently small rational \(\epsilon>0\) so that \((Y,(1+\epsilon)\Delta)\) remains klt. Then

\[
K_Y+(1+\epsilon)\Delta
\sim_{\mathbf Q}\epsilon(-K_Y)
\]

is nef. Three-dimensional log abundance makes this divisor semiample, and hence makes \(-K_Y\) semiample. This is already a classical threefold abundance application; it is also covered by the accepted log-abundance input.

Its numerical dimension cannot be zero. Otherwise semiampleness would give \(-K_Y\sim_{\mathbf Q}0\), contradicting the vanishing of all positive pluricanonical systems on a smooth rational variety.

If its numerical dimension is one or two, composing \(X\to Y\) with its semiample morphism and taking Stein factorization gives a nontrivial fibration on \(X\). All these \(X\) belong to the bounded fibered collection.

If its numerical dimension is three, \(Y\) is weak Fano. The bound

\[
(-K_Y)^3\le72
\]

holds by [Jiang–Zhang–Zou, arXiv:2510.06856v1, Theorem 1.1](https://arxiv.org/html/2510.06856v1#S1), whose statement applies to canonical weak Fano threefolds and therefore to smooth \(Y\). Since \(M\) is integral, nef and big,

\[
1\le M^3=\frac{(-K_Y)^3}{(r-1)^3}.
\]

In particular \(r\le5\). The integral line bundle \(L=q^*p^*M\) is nef and big on \(X\), and

\[
L^3=rM^3
\le\frac{72r}{(r-1)^3}
\le144.
\tag{6}
\]

[Martinelli–Schreieder–Tasin, Corollary 10](https://www.pure.ed.ac.uk/ws/portalfiles/portal/77051018/1610.08932.pd.pdf) therefore bounds this remaining collection. Combining the two collections proves the proposition. \(\square\)

In particular, a single birational class contains only finitely many isomorphism classes which retain a presentation (5) with a smooth nef-anticanonical rational base. An infinite sequence of genuinely distinct models obtained from a cyclic cover must eventually leave this entire presentation class, not merely change the branch equation or the chosen base chamber.

## The Cremona temptation

Blowing up \(\mathbf P^3\) at eight points illustrates why a Weyl action on markings does not immediately lift to the required Calabi–Yau counterexample.

For eight very general points, [Gachet, arXiv:2509.12977v1, Corollary 1.3](https://arxiv.org/html/2509.12977v1) states that every Calabi–Yau boundary on the blowup is non-klt. Therefore a standard double cover branched in \(|-2K_Y|\) cannot be canonical: the associated boundary \(B/2\) would have to be klt by the discrepancy comparison above. A smooth projective crepant strict resolution is excluded. Genericity removes the candidate itself.

For the special eight-point configuration arising as the base of a net of quadrics, the blowup instead has an elliptic fibration \(f:Y\to\mathbf P^2\) with

\[
-K_Y=2f^*\mathcal O_{\mathbf P^2}(1).
\]

Every branch divisor in \(|-2K_Y|\) is pulled back from a plane quartic. Relative Mordell–Weil translations preserve every such branch and lift to the double cover, so making the quartic generic does not destroy these symmetries. This preservation is established in [Prendergast–Smith, arXiv:0910.5888v1, §2](https://arxiv.org/html/0910.5888v1#S2). The resulting cover remains fibered and falls within the bounded proposition.

These two observations test a general symmetry-breaking mechanism. They do not assert that arbitrary flops upstairs continue to admit a morphism to the same rational base. Loss of all bounded cyclic-cover presentations remains a possible escape, but would require new geometry.

## Remaining realization gap

No actual construction examined here supplies an infinite set of smooth projective unmarked models with distinguishable cubics. The strengthened obstruction is that any such example must belong to an alternating component having no finite-model seed. It cannot arise by deforming and flopping a known finite-model seed, even when its original infinite chamber system has conspicuous symmetries.

The proposed lift from nef-anticanonical Cremona bases is also excluded as a whole. A successful realization would have to escape its klt-boundary and fibration consequences, or leave the cyclic-cover presentation after flops. The formal rank-two fan still records compatible numerical chamber data, but these results give no geometric source realizing it.
