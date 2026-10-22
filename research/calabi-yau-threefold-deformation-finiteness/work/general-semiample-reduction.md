# General reduction from numerical semiampleness

Date: 2026-10-22. Status: derived theorem using the accepted October 3, 2026 numerical-semiampleness input and the stated published geometric input; independent review remains pending. The unrestricted deformation-finiteness proposition remains unresolved.

## Result

Let \(\mathcal C\) be exactly the class in the [problem](../input/56-calabi-yau-threefold-deformation-finiteness.md), and let \(\mathcal F\subset\mathcal C\) consist of threefolds admitting a morphism with connected fibers onto a projective variety of dimension one or two. Under the accepted numerical-semiampleness theorem:

1. Every nef rational Cartier divisor on every \(X\in\mathcal C\) is semiample.
2. Membership in \(\mathcal F\) is invariant under the exact smooth projective deformation relation. Thus \(\mathcal F=\operatorname{Sat}_{\mathrm{def}}(\mathcal F)\), not merely an inclusion with deformation-finite right-hand side.
3. The fibered part is algebraically bounded. The entire unresolved problem is consequently deformation finiteness for the deformation-invariant class

\[
\mathcal N=\left\{X\in\mathcal C:\ D^3>0\text{ for every }0\ne D\in\operatorname{Nef}(X)\cap N^1(X)_{\mathbb Q}\right\}.
\tag{1}
\]

The new step is a finite descent for rational classes on the **non-big boundary** of the generic nef cone. It does not need an effective semiampleness exponent, a bound on Picard rank, simple connectedness, or the cone conjecture.

## Numerical equivalence and torsion

Apply [OpenAI, Numerical Semiampleness of Nef Adjoint Divisors, Theorem 1.1 and Corollary 1.2](../input/openai/numerical-semiampleness/sections/introduction.tex), dated October 3, 2026 and accepted at the version specified in [input/README.md](../input/README.md), with \(B=0\) and nef summand \(M=D\). Smoothness gives klt singularities, and \(K_X\sim0\) gives the required pseudoeffectivity. We obtain a semiample rational Cartier divisor \(L\equiv D\).

The exponential sequence and the two cohomology vanishings identify

\[
\operatorname{Pic}(X)\simeq H^2(X,\mathbb Z),
\qquad N^1(X)_{\mathbb Q}\simeq H^2(X,\mathbb Q).
\tag{2}
\]

A numerically trivial line bundle has torsion first Chern class. For completeness, its class pairs trivially with all curves; intersecting any divisor with an ample divisor gives curve classes, so the Hodge index theorem makes its real degree-two class zero. Since the Picard group in (2) has no connected part, the line bundle itself is torsion. Clear denominators in \(D-L\), then kill this torsion. It follows that \(D\sim_{\mathbb Q}L\), and hence \(D\) is semiample. No torsion-freeness of \(H^2(X,\mathbb Z)\) is assumed.

Consequently, for each individual \(X\),

\[
X\in\mathcal F
\quad\Longleftrightarrow\quad
\exists\,0\ne D\in\operatorname{Nef}(X)\cap N^1(X)_{\mathbb Q}
\text{ with }D^3=0.
\tag{3}
\]

Indeed, a pullback of an ample divisor from a lower-dimensional base supplies such a class. Conversely, the Stein factorization of the morphism defined by a sufficiently divisible multiple of a semiample \(D\) has image dimension equal to its numerical dimension. A nonzero nef class with cube zero has numerical dimension one or two.

The same argument shows that every strictly nef rational Cartier divisor on \(X\) is ample: its semiample morphism can contract no curve, so is finite, and the pullback of an ample divisor by a finite morphism is ample. This is an individual positivity statement, not a uniform volume bound.

## Rational boundary descent

Fix \(Y\in\mathcal C\), a sufficiently small full Kuranishi family, and the free integral lattice \(\Lambda=H^2(Y,\mathbb Z)/\mathrm{torsion}\). Write

\[
C=\operatorname{Nef}(Y^{\mathrm{gen}}),\qquad W=W_Y^{\mathrm{sm}}.
\]

We use three inputs from [Lutz, The Morrison cone conjecture under deformation, version 3, September 14, 2026](https://arxiv.org/html/2410.05949v3): Proposition 3.10 describes the actual nef cone by the inequalities \(D\cdot\ell_E\ge0\) inside \(C\); Corollary 4.14 says the integral reflections \(s_E(D)=D+(D\cdot\ell_E)[E]\) preserve \(C\); their small-Wilson geometric realization preserves the cup-product cubic and \(c_2\). Here \(E\) runs through elliptic quasi-ruled surfaces and \(\ell_E\) is the integral ruling class. These statements apply to the precise cohomological class \(\mathcal C\), without simple connectedness.

**Lemma.** Every rational class \(D\in C\) has a translate \(wD\in\operatorname{Nef}(Y)\) for some \(w\in W\). If \(D\ne0\), one may find \(w\) by a finite sequence of reflections with strictly decreasing positive integral height after clearing denominators.

**Proof.** The zero case is immediate. Scale \(D\) to a nonzero integral class. Fix an integral ample divisor \(H\) on \(Y\); after shrinking, its extension is ample on the Kuranishi fibers, in particular on a very general fiber. Define

\[
h(D)=H^2\cdot D.
\tag{4}
\]

For every nonzero integral \(D\in C\), this is a positive integer. Nonnegativity is nefness. If it were zero, the Hodge index form on the very general fiber would be negative definite on the primitive class \(D\), giving \(H\cdot D^2<0\) unless \(D=0\); nefness gives \(H\cdot D^2\ge0\). Thus equality is impossible.

If \(D\) is not nef on \(Y\), Proposition 3.10 supplies a surface \(E\) with \(D\cdot\ell_E<0\). Replace \(D\) by \(s_E(D)\). This remains a nonzero integral point of \(C\), while

\[
h(s_E(D))=h(D)+(D\cdot\ell_E)(H^2\cdot E)<h(D),
\tag{5}
\]

since \(E\) is an effective nonzero divisor on \(Y\), so \(H^2\cdot E\) is a positive integer. The height stays a positive integer. There can therefore be at most \(h(D)-1\) steps. At termination all the ruling inequalities are nonnegative, and Proposition 3.10 places the final class in \(\operatorname{Nef}(Y)\). Rescale to recover the original rational class. \(\square\)

This lemma is not obtained by extending Lutz's big-cone theorem by continuity. The positive integral height is the additional argument. For irrational classes the height need not have a discrete set of values, and the same descent does not establish termination.

The cubic preservation used below also follows directly from the geometric realization: for small Wilson reflections, the comparison on very general fibers is through isomorphisms and parallel transport, so it preserves the integral cubic. Arbitrary threefold flops do not have this property.

## Deformation invariance of fiberedness

**Theorem.** If \(X,Y\in\mathcal C\) are equivalent under the deformation relation in the problem, then \(X\) admits a fibration if and only if \(Y\) admits a fibration.

**Proof.** Work first in a sufficiently small full Kuranishi neighborhood. These families are smooth and locally projective, and remain versal at nearby fibers after shrinking. Their generic nef cones agree after parallel transport: both are realized on the complement of a countable union of proper closed analytic subsets of a common neighborhood. This complement is nonempty by the Baire category theorem. Thus there is one common cone \(C\) for this local comparison. The actual nef cone of each fiber lies in \(C\).

Suppose one fiber admits a fibration. By (3), its nef cone contains a nonzero rational class \(D\) with \(D^3=0\). Transport it to any other fiber \(Y\) in this neighborhood. It lies in \(C\). Apply the rational boundary descent relative to \(Y\) to obtain a nonzero rational nef class \(D_Y=wD\). Small Wilson reflections preserve the cubic, so \(D_Y^3=0\). By (3), \(Y\) admits a fibration.

The existence of a fibration is therefore locally constant in a full Kuranishi family. Any smooth projective family in the stated equivalence relation is locally induced from such deformation families; the property is consequently locally constant on its connected smooth base, hence constant. A finite chain of the allowed families preserves it as well. \(\square\)

This argument proves closedness as well as openness for the existence of **some** fibration. The original marked divisor can cease to be nef; the theorem replaces it by its Wilson translate. It does not assert that one fixed morphism or one fixed polarization extends over the entire family.

There is also a type refinement. Small Wilson transformations preserve the whole polarized cubic and the second-Chern linear form. In particular, they preserve whether \(D^2=0\) in rational degree-four cohomology. Thus existence of a fibration with one-dimensional base, or with two-dimensional base, is separately invariant. In the first case, the sign distinction \(c_2\cdot D>0\) versus \(c_2\cdot D=0\) distinguishes a K3 general fiber from an abelian-surface general fiber, and is preserved. This asserts existence of each type, not a global identification of their bases or moduli.

## Bounded part and exact residual

[Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 8.3](https://arxiv.org/html/2507.00973v1#S8) proves algebraic boundedness of the fibered Calabi–Yau threefolds. Restricting a bounding family to the smooth strict locus and stratifying its finite-type base into finitely many smooth connected strata yields finiteness for exactly the smooth projective relation in the problem. Together with the theorem, the fibered locus is a bounded union of entire deformation classes.

Equation (3) identifies its complement with (1). Thus the original proposition is equivalent to finiteness of \(\mathcal N/\!\sim_{\mathrm{def}}\). Equivalently, using the already proved [bounded-volume reduction](numerical-route.md#exact-global-reduction), it is enough and necessary to bound

\[
\min\{A^3:\ A\text{ ample on some }Y\sim_{\mathrm{def}}X\}
\tag{6}
\]

uniformly for \(X\in\mathcal N\). Numerical semiampleness supplies no such bound.

This replaces two earlier unresolved issues in [Fibered boundary](fibered-boundary.md): the semiampleness of available rational nef cube-zero classes is now settled under the accepted input, including the \(c_2\)-null case; and the possible failure of fiberedness under smooth specialization is removed by the descent theorem. The remaining obstacle is the existence and quantitative geometry of rational nef classes, not their semiampleness.

## Birational boundary

For \(X\in\mathcal N\), every nonzero rational nef boundary class is big and semiample. Its Stein-factor morphism is therefore birational. If the divisor is nonample, this morphism contracts curves; it may be divisorial or small. Numerical semiampleness does not turn a small contraction into a fibration.

More generally, on any smooth projective birational model \(X'\in\mathcal C\), equation (3) remains valid for that model's nef cone and cubic. A flop can change both. For example, the [existing sixteen-curve flop](fibered-boundary.md#explicit-flop-obstruction) has a K3-fibered side with cubic \(12ab^2+5b^3\), while the other side has cubic \(-16a^3+12ab^2+5b^3\), whose only rational zero is the origin. The latter side belongs to \(\mathcal N\), together with its entire smooth deformation class. Thus

\[
\operatorname{Bir}(\mathcal F)\not\subset\mathcal F
=\operatorname{Sat}_{\mathrm{def}}(\mathcal F).
\tag{7}
\]

The reflection descent uses only small Wilson reflections arising from deformation; replacing them by arbitrary flops would invalidate cubic preservation. Finiteness of arbitrary birational saturations still needs separate control of minimal models. A later [Chern-height descent](general-exceptional-selection.md#rational-boundary-descent) proves that every rational closed movable class reaches a nef class on a smooth model, without first assuming effectivity. Accepted semiampleness then supplies a moving multiple. This removes the rational nonvanishing gap, but neither preserves the original cubic across flops nor bounds the number of smooth models.

Rank one remains wholly in \(\mathcal N\), because every nonzero nef class is ample and has positive cube. The previously established [rank-one reduction](numerical-route.md#rank-one-reduction) therefore remains an unavoidable test: one must bound the primitive ample cube, or construct actual examples with unbounded primitive cube. Semiampleness holds there automatically and contributes no numerical upper bound.

## Real boundary

The accepted theorem applies to rational Cartier divisors. A nonzero real nef class with cube zero need not yield a rational one. Approximating it by rational ample classes generally makes the cube positive, so density of rational classes in the ample cone does not solve this problem.

More sharply, on \(X\in\mathcal N\) every nonzero real nef cube-zero class lies outside the rational hull \(\operatorname{Nef}^{+}(X)\). Indeed, if \(h=\sum_i a_iD_i\), where \(a_i>0\) and the \(D_i\) are nonzero rational nef classes, all mixed intersections are nonnegative and \(h^3\ge a_i^3D_i^3>0\). Thus even containing a real null class in a rational nef subcone would suffice to reach the bounded fibered part; the unresolved real null locus has no such representation.

There is a useful precise high-rank restriction. The revised [Nikulin, The diagram method for 3-folds and its application to the Kähler cone and Picard number of Calabi–Yau 3-folds, version 2](https://arxiv.org/pdf/alg-geom/9401010v2), Theorem 0.1 and Theorem 4.3.1, printed p. 43, has threshold \(\rho>40\). It forces a small extremal ray or a nonzero real nef cube-zero class. The older arXiv abstract still displays 93; the revised theorem is the source of 40. In \(\mathcal N\), the second alternative has no nonzero rational point. With the additional hypotheses of rational polyhedrality and no small extremal ray, Theorem 4.3.1′, printed pp. 43–44, gives a rational nef cube-zero class when \(\rho>40\), hence a fibration by (3). Neither rational polyhedrality nor absence of small contractions is automatic.

The present general reduction therefore leaves three genuine sources of difficulty: big rational boundary contractions and their birational models, irrational non-big boundary, and the size of ample integral classes even when no non-big boundary exists. None is resolved by changing the semiampleness exponent, and none is a question about a particular construction format.
