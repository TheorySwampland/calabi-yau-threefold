# General cone endpoint reduction

Date: 2026-10-22. Scope: the exact smooth projective strict Calabi–Yau threefold class in the [input](../input/56-calabi-yau-threefold-deformation-finiteness.md). This is a general structural reduction, not a construction-format calculation. The new deductions below have not undergone independent review.

## Result

The accepted numerical semiampleness theorem closes the rational nef non-big case. It leaves two different cone problems, which should not be conflated:

* On a nonfibered threefold, a nonzero nef class of cube zero must span an irrational ray. If no such real class exists, the nef cone is rational polyhedral and the threefold contracts crepantly to a Picard-number-one canonical Calabi–Yau threefold.
* An infinite collection of smooth minimal models in one birational class must approach the non-big boundary of the closed movable cone. A boundary class need not be nef on any model. If it is rational and effective movable, it does become nef after finitely many flops and gives a fibration. A rational point of the closure is not automatically effective movable.

These statements leave both the uniform bound across distinct birational classes and the possible non-big accumulation within a birational class unresolved. In particular, the first alternative already includes every Picard-number-one example, whose primitive ample degree is still unbounded by any result obtained here.

## Source and convention

The numerical semiampleness theorem is used at the accepted local version of 2026-10-03, commit `1581d4c`, [Theorem 1.1 and its Calabi–Yau corollary](../input/openai/numerical-semiampleness/sections/introduction.tex). For the present class, numerical equivalence of rational divisors implies rational linear equivalence: the kernel of numerical equivalence in the Picard group is torsion because \(\operatorname{Pic}^0(X)=0\). Thus every nef rational divisor is semiample. This uses no uniform bound on the torsion exponent or on the multiple defining a morphism.

The cone input is [Kawamata, *On the cone of divisors of Calabi–Yau fiber spaces*, arXiv:alg-geom/9701006v1](https://arxiv.org/html/alg-geom/9701006), Theorems 1.9, 2.3 and 2.6. These give local rational polyhedrality on the big locus, a nef endpoint for effective movable divisors, and local finiteness of marked nef chambers on the big locus, respectively. Their absolute case applies with base a point.

Write \(\overline{\operatorname{Mov}}(X)\) for the closed movable cone and \(\operatorname{Mov}^{e}(X)\) for its intersection with the cone of effective real divisor classes, following that source. The closure and its effective part are distinct inputs to the relevant theorems. The volume \(\operatorname{vol}_X(D)\) is not identified with \(D^3\) unless \(D\) is nef.

## Rational null class

For a nonzero rational nef class \(D\), a sufficiently divisible multiple defines a morphism with connected fibers after Stein factorization. Its image has dimension \(\nu(D)\). Therefore

\[
X\text{ admits a fibration to a positive-dimensional smaller base}
\quad\Longleftrightarrow\quad
\exists D\in N^1(X)_{\mathbf Q}\setminus\{0\}: D\text{ nef},\ D^3=0.
\]

The forward implication is pullback of an ample base class. For the reverse implication, semiampleness excludes image dimension zero because \(D\ne0\), and the cube excludes image dimension three. No prescribed \(c_2\)-pairing is required. This equivalence applies to every member of the class, without a Picard-rank or fundamental-group restriction.

Consequently, on a nonfibered \(X\), every nonzero real nef null class spans an irrational ray: otherwise a positive rational multiple on that ray would contradict the equivalence. This conclusion does not assert that the real null locus is empty.

## Compact nef slice

**Proposition.** Suppose \(D^3>0\) for every nonzero real nef class on \(X\). Then \(\operatorname{Nef}(X)\) is rational polyhedral. Every extremal ray gives a crepant birational contraction to a normal projective threefold \(Y\) with

\[
\rho(Y)=1,\qquad \omega_Y\simeq\mathcal O_Y,
\qquad H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0,
\]

and canonical singularities.

**Proof.** Fix an ample integral class \(H\). The linear functional \(D\mapsto H^2D\) is strictly positive on nonzero nef classes. Indeed, if a nef \(D\) were orthogonal to \(H^2\), the Hodge index theorem for \((D,E)\mapsto HDE\) would give \(HD^2<0\) unless \(D=0\), whereas nefness gives \(HD^2\ge0\). Hence the slice

\[
K=\{D\in\operatorname{Nef}(X):H^2D=1\}
\]

is compact. The hypothesis places every point of \(K\) in the big cone. Theorem 1.9 makes the cone locally rational polyhedral near each point. A finite cover of the compact slice yields finitely many supporting rational hyperplanes; convexity then makes the whole slice a polytope. Thus the cone is rational polyhedral.

Choose the integral generator \(L\) of an extremal ray. It is nef and big, so basepoint freeness gives a birational contraction \(f:X\to Y\). The face–contraction correspondence of Theorem 1.9 identifies that ray with the pullback of the nef cone of \(Y\) on the big locus. This forces \(\rho(Y)=1\). The same contraction theorem gives canonical singularities and crepancy. In particular the singularities are rational. Therefore \(R^if_*\mathcal O_X=0\) for \(i>0\) and \(f_*\mathcal O_X=\mathcal O_Y\), proving the two cohomology vanishings. Duality for rational singularities gives \(\omega_Y=f_*\omega_X\simeq\mathcal O_Y\). ∎

For \(\rho(X)=1\), this contraction is the identity. For higher rank the target need not be smooth or \(\mathbf Q\)-factorial. No boundedness of these canonical targets or of their crepant resolutions follows from the proposition. Their singularities and polarization degrees have not been bounded.

There is also no claim that these contractions preserve the smooth deformation class. A contraction to a singular target is not an allowed step in the equivalence relation of the problem.

## Movable accumulation

**Proposition.** If

\[
\overline{\operatorname{Mov}}(X)\setminus\{0\}
\subset\operatorname{Big}(X),
\]

then \(X\) has finitely many marked nef chambers and, in particular, finitely many isomorphism classes of smooth minimal models.

**Proof.** Apply Theorem 2.6 to the closed convex cone \(\Sigma=\overline{\operatorname{Mov}}(X)\). Its hypothesis is exactly the displayed inclusion, with the origin adjoined. Every smooth minimal model has an ample class whose strict transform lies in this cone, so all its chambers meet \(\Sigma\) on the big locus. The theorem gives the asserted finiteness. ∎

More concretely, from infinitely many distinct chambers choose one ample ray in each and normalize in a compact slice of the pseudoeffective cone. A subsequence converges to a nonzero movable class \(\alpha\). Local finiteness prevents \(\alpha\) from being big. Thus an infinite-model mechanism must have

\[
0\ne\alpha\in
\overline{\operatorname{Mov}}(X)\cap\partial\overline{\operatorname{Eff}}(X),
\qquad \operatorname{vol}_X(\alpha)=0.
\]

It is incorrect to replace the last condition by \(\alpha^3=0\) on the initial model. Across a flop the strict-transform cubic changes, even though volume is preserved.

If this \(\alpha\) is rational and belongs to \(\operatorname{Mov}^{e}(X)\), Theorem 2.3 produces a finite sequence of directed flops to a model \(X'\) where \(\alpha'\) is nef. Flops from a smooth Calabi–Yau threefold in dimension three preserve smoothness; see [Wilson, §1](https://arxiv.org/html/1706.01268v8#S1). An effective real representation of the rational class uses finitely many integral prime-divisor classes, so its coefficients can be chosen rational by rational linear algebra. Numerical effectivity can then be replaced by rational linear effectivity because \(\operatorname{Pic}^0=0\) and the numerical kernel is torsion. Semiampleness of \(\alpha'\) gives a fibration on \(X'\), since \(\operatorname{vol}_{X'}(\alpha')=0\).

Accordingly, in a birational class containing no fibered smooth model, every nonzero non-big movable boundary class must either span an irrational ray or fail to lie in the effective movable cone. The latter is an actual nonvanishing gap: rationality alone does not permit applying either the directed-flop theorem or the accepted semiampleness theorem to a class that is not known nef on a model.

## Remaining global task

This reduction supplies no dimension-only lower bound for the normalized cubic on compact nef slices and no dimension-only upper bound on primitive ample cubes. The compactness constants depend on \(X\). Likewise, finiteness of chambers for each of many birational classes is not finiteness of those birational classes.

Two general directions remain distinct: bound a polarization on at least one representative of every deformation class, as in the [numerical route](numerical-route.md), or construct an actual infinite set of smooth models in one birational class. The cone analysis locates where the second mechanism must escape the known local finiteness theorem. It supplies neither a geometric realization of that escape nor an exclusion of it.
