# A general birational counterexample criterion

Date: 2026-10-22. Status: new deductions from established primary results, with a shorter proof of boundedness of each deformation class, and an elementary refinement of the free-action bound. No infinite geometric family is constructed. The new derived arguments await independent review.

Throughout, a strict Calabi–Yau threefold means exactly a member of the [specified class](../input/56-calabi-yau-threefold-deformation-finiteness.md). The deformation relation is the relation in that input, with smooth projective families and no singular transitions. No simple-connectedness or Picard-rank restriction is imposed unless explicitly stated.

## Result

Fix a strict Calabi–Yau threefold \(X\), and let \(\mathcal B(X)\) be the collection of its smooth projective birational models. Define

\[
\delta(Y)=\min\{H^3:H\text{ is an ample integral line bundle on }Y\}.
\]

Also put

\[
\eta(Y)=\min\{L^3:L\text{ is a big and nef integral line bundle on }Y\}.
\]

**Proposition 1.** The following conditions are equivalent:

1. \(\mathcal B(X)\) has finitely many ordinary isomorphism classes.
2. \(\mathcal B(X)\) has finitely many smooth deformation classes.
3. \(\sup_{Y\in\mathcal B(X)}\delta(Y)<\infty\).
4. \(\sup_{Y\in\mathcal B(X)}\eta(Y)<\infty\).

More precisely, the map from ordinary isomorphism classes in \(\mathcal B(X)\) to smooth deformation classes has finite fibers.

This extends the equivalence previously recorded only with a simply connected, Picard-rank-two hypothesis in [the rank-two orbit note](rank-two-orbit.md). It is an equivalence for one fixed birational class; it does not assert that there are finitely many birational classes globally.

**Proposition 2.** Only finitely many ordinary isomorphism classes in \(\mathcal B(X)\) are smoothly deformation-equivalent to a strict Calabi–Yau threefold admitting a nontrivial fibration.

Consequently, any infinite collection of pairwise nonisomorphic models in one birational class has a subsequence in pairwise distinct deformation classes, none containing a fibered member. Under the accepted numerical semiampleness input, every member of each of those deformation classes has the following property:

\[
\boxed{L\in\operatorname{Nef}(Y)_{\mathbb Q},\quad L\not\equiv0
\quad\Longrightarrow\quad L^3>0.}
\tag{1}
\]

Thus a single infinite birational orbit would indeed disprove the original proposition, even with all Hodge numbers and the fundamental group fixed. Producing such an orbit is the missing geometric step.

## Proof of the birational criterion

We first give a shorter proof of the boundedness assertion needed from [Theorem A of the generic-cone note](quotient-cone-action.md#result). This proof does not require constructing an ample class avoiding every reflection mirror.

**Lemma.** Each individual strict Calabi–Yau smooth deformation class is algebraically bounded.

**Proof.** The very-general nef cones of overlapping full Kuranishi neighborhoods agree under compatible markings: their common open neighborhood contains a point outside the two countable unions of proper closed analytic exceptional subsets. The Baire category theorem supplies such a point. Continuing along a finite deformation path gives a common marked generic nef cone \(C\), as in [the common-cone argument](general-semiample-reduction.md#deformation-invariance-of-fiberedness).

Choose one integral \(a\in\operatorname{int}C\); it is ample on a very general member. For any member \(Y\), [Lutz, arXiv:2410.05949v3, Theorem 1.4(1)](https://arxiv.org/html/2410.05949v3#S1) supplies a small Wilson element \(w\) with

\[
b_Y=w(a)\in\operatorname{Nef}(Y)\cap\operatorname{Big}(Y).
\]

The small Wilson action is integral and preserves the cubic. Since \(\operatorname{Pic}(Y)\simeq H^2(Y,\mathbf Z)\), lift \(b_Y\) to a line bundle \(L_Y\). Then \(L_Y\) is nef and big, and

\[
L_Y^3=a^3=d>0
\]

is independent of \(Y\). [Martinelli–Schreieder–Tasin, *On the number and boundedness of log minimal models of general type*, arXiv:1610.08932v5, Corollary 10, printed p. 4](https://www.pure.ed.ac.uk/ws/portalfiles/portal/77051018/1610.08932.pd.pdf) bounds complex projective klt varieties in fixed dimension with numerically trivial canonical class and a big and nef line bundle of bounded top self-intersection. Applying it with dimension three and bound \(d\) proves the lemma. Its hypothesis has no simple-connectedness or intermediate-cohomology restriction. \(\square\)

The lemma needs only Lutz's theorem inside the big cone. It is independent of the newly proved descent at the nonbig rational boundary and of the accepted numerical semiampleness theorem. The fixed ample-pair conclusion of the earlier theorem remains stronger than what is needed here.

The other input is [Szendrői, *Some finiteness results for Calabi–Yau threefolds*, Corollary 4.4, p. 698](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf): in one fixed smooth Calabi–Yau threefold birational class, only finitely many minimal models up to ordinary isomorphism admit an ample line bundle whose cube is at most a given positive integer. The paper's convention, on p. 689, is trivial canonical bundle and vanishing intermediate \(\mathcal O\)-cohomology; it has no simple-connectedness hypothesis. Its conclusion forgets both the birational marking and polarization. Its proof uses the fixed polarized integral third-cohomology Hodge structure, which flops preserve.

Fix a deformation class \(\mathcal D\). The lemma supplies an integer \(d_{\mathcal D}\) such that every member of \(\mathcal D\) admits an ample divisor of cube at most \(d_{\mathcal D}\): use relatively ample bundles in the finitely many bounding families, after finite stratification. Szendrői's corollary bounds the number of isomorphism classes in

\[
\mathcal B(X)\cap\mathcal D.
\]

This proves the finite-fiber assertion. A finite union of deformation classes has the ample-cube bound given by the maximum of its finitely many \(d_{\mathcal D}\), proving \(2\Rightarrow3\Rightarrow1\). Finally, \(1\Rightarrow2\) is immediate. Since \(\eta\le\delta\), condition 3 implies condition 4. Conversely, condition 4 and Martinelli–Schreieder–Tasin make the whole collection bounded, giving condition 3. This proves Proposition 1.

In particular, if \(Y_n\in\mathcal B(X)\) are pairwise nonisomorphic, then both \(\delta(Y_n)\to\infty\) and \(\eta(Y_n)\to\infty\): for each fixed threshold there are only finitely many terms below it. These minima are not asserted to be deformation invariants. The argument uses boundedness within each fixed deformation class.

## Exclusion of the deformation saturation of the fibered locus

Let \(\mathcal F\) denote the strict Calabi–Yau threefolds admitting a surjective morphism with connected fibers onto a positive-dimensional base of dimension less than three. The collection \(\mathcal F\) is bounded by [Engel–Filipazzi–Greer–Mauri–Svaldi, arXiv:2507.00973v1, Corollary 8.3](https://arxiv.org/html/2507.00973v1#S8). Hence it meets finitely many of the input's deformation classes. The lemma bounds the whole of each such class, so their deformation saturation \(\mathcal F_{\mathrm{def}}\) is also algebraically bounded. Applying Szendrői in the fixed birational class proves Proposition 2.

Here the saturation is by smooth deformation. It is not by arbitrary flops: [the existing 16-curve example](flop-volume.md) already shows that a flop can leave \(\mathcal F_{\mathrm{def}}\).

Now apply the accepted [*Numerical Semiampleness of Nef Adjoint Divisors*, 2026-10-03, Corollary `cor:cy`](../input/openai/numerical-semiampleness/sections/introduction.tex), at the version fixed in [the input manifest](../input/README.md). If \(L\) is nef and rational on a smooth strict threefold, there is a semiample rational divisor \(A\equiv L\). In fact \(L\) itself is semiample: after clearing denominators, the numerically trivial difference is torsion because \(\operatorname{Pic}^0(Y)=0\), and a further multiple removes this torsion.

If \(L\not\equiv0\) and \(L^3=0\), a sufficiently divisible globally generated multiple defines, after Stein factorization, a morphism whose image has dimension one or two. The image cannot have dimension zero because then \(L\equiv0\), and cannot have dimension three because then \(L\) is big. Thus \(Y\in\mathcal F\). Conversely a fibration supplies such an \(L\) by pulling back an ample divisor from its base. We have therefore proved the exact criterion

\[
Y\notin\mathcal F
\quad\Longleftrightarrow\quad
\text{every nonzero nef rational numerical class on }Y\text{ is big}.
\tag{2}
\]

Applying (2) to every deformation of a member outside \(\mathcal F_{\mathrm{def}}\) yields (1).

The parallel [general semiampleness reduction](general-semiample-reduction.md#deformation-invariance-of-fiberedness) proves the stronger equality \(\mathcal F=\mathcal F_{\mathrm{def}}\) under the accepted input, by an integral height descent for rational generic-nef classes. Thus the residual in Proposition 2 can now be stated directly as the nonfibered locus.

## What semiampleness does not exclude

The accepted theorem concerns rational nef classes on an actual model. It does not assert a rational point on every real nonbig boundary ray, an ample-cube bound, or finiteness of birational model orbits.

The existing [formal rank-two fan](formal-rank-two-fan.md) makes the remaining distinction precise. Each assigned closed chamber has strictly positive cubic away from zero; all its rational nef classes are therefore formally big. The two nonbig limiting rays are irrational and belong to the boundary of the entire movable fan, not to the nef cone of one of its assigned models. Consequently (1) is already satisfied at the numerical level. Semiampleness supplies no additional fibration from either limiting ray.

On any hypothetical geometric realization of that fan, the semiampleness of its rational nef classes would already follow from the ordinary basepoint-free theorem for nef and big divisors on a smooth \(K\)-trivial variety. The new accepted semiampleness input therefore does not by itself contradict this particular numerical mechanism.

The formal fan has pairwise distinct cubic discriminants and minimum interior integral cubes

\[
66+30\left(\lambda^n+\lambda^{-n}\right),
\qquad \lambda=\frac{3+\sqrt5}{2}.
\]

Its minimum positive nef integral cube also diverges:

\[
\eta_n^{\mathrm{formal}}
=6\bigl(1+\min(A_n,B_n)\bigr)\longrightarrow\infty.
\]

Indeed, the chamber generators form an integral basis, all cubic coefficients in that basis are positive, and the least nonzero lattice value in the closed chamber is the smaller of the two primitive boundary values \(6(1+A_n)\) and \(6(1+B_n)\). Thus the stronger bounded-nef-volume test does not eliminate the formal fan either.

These are a numerical certificate that a geometric realization would work, not a realization. No actual smooth projective threefold with the required infinite flop sequence is known from this construction. Positivity, integral Riemann–Roch and a repeated local flop pattern do not supply the missing global geometry.

## A restriction on a quotient counterexample

The independent finite-quotient mechanism cannot obtain unbounded free deck order from finitely many covering deformation classes. The existing [free-action theorem](finite-quotient.md) gives, for a simply connected strict cover \(Y\),

\[
|G|\mid\iota_\chi(Y)^2\,|\operatorname{GL}_{b_2(Y)}(\mathbf F_3)|,
\qquad
\iota_\chi(Y)=\gcd_{L\in\operatorname{Pic}(Y)}\chi(Y,L)>0.
\tag{3}
\]

The right side depends only on the covering deformation class. [Lemma 6 of the generic-cone note](quotient-cone-action.md#the-free-action-order-with-picard-torsion) extends this to arbitrary strict covering classes by taking a fixed power of line bundles that removes Picard torsion. These statements include Euler characteristic zero.

There are two useful additional refinements.

**Automatic volume preservation.** A free finite holomorphic action on a strict Calabi–Yau threefold automatically preserves the holomorphic volume form. For every nonidentity \(g\), holomorphic Lefschetz gives

\[
0=\sum_{q=0}^3(-1)^q\operatorname{Tr}\bigl(g^*|H^q(Y,\mathcal O_Y)\bigr)
=1-\operatorname{Tr}\bigl(g^*|H^3(Y,\mathcal O_Y)\bigr).
\]

Thus the quotient is again strict: its volume form descends, and its intermediate \(\mathcal O\)-cohomology vanishes by trace. This also appears in [Favale, Lemma 1.2](https://boa.unimib.it/retrieve/handle/10281/230003/333970/PreprintDef%20-%20CYquotients.pdf). Volume preservation need not be added as a separate hypothesis when the cover is strict and the action is free.

**Exponent refinement.** Suppose \(Y\) is simply connected, and set

\[
K=\ker\bigl(G\longrightarrow\operatorname{GL}(H^2(Y,\mathbf Z))\bigr).
\]

Then

\[
\boxed{\exp K\mid\iota_\chi(Y).}
\tag{4}
\]

Indeed, if \(g\in K\) has order \(m\), every line bundle \(L\) is \(g\)-invariant because \(\operatorname{Pic}(Y)\simeq H^2(Y,\mathbf Z)\). Choose an isomorphism \(g^*L\simeq L\). Its \(m\)-fold composition is multiplication by a nonzero scalar, since \(Y\) is connected and projective. Rescaling the isomorphism by an \(m\)-th root makes that composition the identity, giving a genuine \(\langle g\rangle\)-linearization. The line bundle descends to the free quotient \(Y/\langle g\rangle\); étale Riemann–Roch gives

\[
m\mid\chi(Y,L).
\]

This holds for every \(L\), hence \(m\mid\iota_\chi(Y)\). Taking the least common multiple of element orders proves (4). In particular a cyclic cohomologically trivial deck group has order dividing \(\iota_\chi\), not merely its square. The same proof bounds the exponent of the kernel on the free lattice by \(\iota_N\) in the notation of Lemma 6 when Picard torsion is present.

Also, every free quotient satisfies \(|G|\mid e(Y)/2\), because the quotient is strict and has even Euler characteristic. This sharpens an Euler-order test when \(e(Y)\ne0\), but provides no restriction at \(e(Y)=0\).

## Numerical limit of the quotient argument

The index in (3) cannot be bounded from Riemann–Roch integrality and the basic positivity conditions alone. For every \(n>0\), formal rank-one data

\[
\operatorname{Pic}_{\mathrm{free}}=\mathbf ZH,
\qquad H^3=n,
\qquad c_2H=10n,
\qquad e=0,
\qquad h^{1,1}=h^{2,1}=1
\]

give

\[
\chi(kH)=n\frac{k^3+5k}{6},\qquad \iota_\chi=n.
\]

The displayed polynomial is integer-valued because \(k^3+5k=(k^3-k)+6k\). Positivity holds on the positive ray, and the spin congruence is compatible:

\[
p_1\cdot H=-20n\equiv4H^3\pmod{24}.
\]

A formal cohomologically trivial free cyclic action of order \(n\) would descend \(H\) to a class of cube \(1\) and Chern pairing \(10\). These numerical statements are compatible for arbitrarily large \(n\); no such geometric sequence is constructed. A universal deck-order bound therefore requires additional geometry, or a bound on the deformation data of the covers.

In fact this particular formal pattern is ruled out geometrically if the proposed covers are simply connected and \(H\) is nef and big. Cyclic linearization makes \(H\) descend to a nef and big divisor of cube \(1\) downstairs. Those quotients are bounded by Martinelli–Schreieder–Tasin, hence have finitely many differentiable types and fundamental groups. But their fundamental groups would be \(\mathbf Z/n\), a contradiction for unbounded \(n\). More generally, an unbounded sequence of simply connected covers with cohomologically trivial cyclic free actions of orders \(m_i\) must satisfy

\[
\frac{\eta(Y_i)}{m_i}\longrightarrow\infty,
\qquad\text{hence also}\qquad
\frac{\delta(Y_i)}{m_i}\longrightarrow\infty
\]

after passage to any subsequence on which \(m_i\to\infty\). Otherwise the minimum nef and big line bundles, which are invariant and cyclically linearizable, would descend to bounded-volume nef and big line bundles on quotients with unbounded finite fundamental groups. This gives a geometric filter beyond the Riemann–Roch restrictions.

The exact remaining gap is geometric in both directions: construct infinitely many nonisomorphic smooth models of one strict Calabi–Yau birational class, or control the infinite irrational-boundary mechanism; for unbounded finite fundamental groups, construct suitable strict covers whose deformation data themselves escape every finite collection. Neither gap is closed here.
