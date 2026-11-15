# The birational boundedness upgrade and its chamber obstruction

Date: 2026-10-28. Status: exploratory deduction, awaiting independent review. The accepted minimal-model and log-abundance inputs are used under their stated hypotheses. The unrestricted deformation-finiteness problem remains open in this note.

## Result

Let \(\mathcal A\) be a birationally bounded collection of smooth connected projective threefolds with \(K_X\simeq\mathcal O_X\) and \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\).

**Proposition 1.** There is a bounded collection \(\mathcal M\) of normal projective terminal threefolds with trivial canonical sheaf such that every \(X\in\mathcal A\) is isomorphic in codimension one to a member of \(\mathcal M\). Consequently every \(X\) has a big movable Cartier divisor \(D_X\) whose section ring is isomorphic to the section ring of a polarization in one of finitely many projective families. In particular,

\[
\operatorname{vol}_X(D_X)\le V
\tag{B1}
\]

for one finite \(V\) depending on the birational bounding family.

The divisor in (B1) is not asserted to be nef on \(X\), and its ordinary cubic intersection need not equal its volume. The conclusion concerns the original smooth source, rather than only an unspecified birational representative.

**Proposition 2.** If in addition every \(X\in\mathcal A\) has Picard number one, then \(\mathcal A\) is algebraically bounded and meets only finitely many of the exact smooth projective deformation classes in the question. Its full smooth deformation saturation is bounded by the retained [deformation-spectrum theorem][spectrum].

More generally the same conclusion holds for a subcollection in which every member has no distinct projective terminal minimal model. No uniform numerical count of minimal models and no relative MMP that simultaneously follows every special fiber are required for these propositions.

## Construction of a bounded terminal model

Here is the spreading argument, including the boundary of its scope.

Start with finitely many projective families of integral varieties witnessing birational boundedness. Resolving the geometric generic fiber, spreading that resolution after a finite extension of the base function field, and shrinking the base gives a smooth projective family of resolutions over a smooth integral base. The complement has smaller dimension. Noetherian induction, with a finite decomposition into irreducible locally closed strata at each stage, therefore gives finitely many smooth projective families

\[
\mathcal Z_j\longrightarrow T_j
\tag{B2}
\]

such that each original \(X\) is birational to one fiber. The fibers in (B2) need not themselves be minimal or Calabi–Yau.

Discard a connected family that contains no fiber relevant to \(\mathcal A\). On each retained family, birational invariance and [Siu's invariance of plurigenera, Theorem (0.2)][siu] give

\[
h^0(Z_t,mK_{Z_t})=1\qquad(m\ge1)
\tag{B3}
\]

on every fiber. Hodge theory also gives \(h^1(\mathcal O_{Z_t})=h^2(\mathcal O_{Z_t})=0\), although these vanishings are not needed to construct the terminal model. Applying cohomology and base change separately for every \(m\) gives (B3) on the geometric generic fiber. There is no assertion that a countable intersection of Zariski open subsets is one open set: the generic point lies in each of the required open sets, which is all this step uses.

Over the algebraic closure of \(\mathbf C(T_j)\), apply the supplied minimal-model theorem with zero boundary and zero nef b-divisor. Its original smooth source has effective canonical divisor by (B3), so the pseudo-effective alternative applies and gives a projective minimal model \(M_{\bar\eta}\). This endpoint is terminal. Indeed, the theorem extracts no divisors and increases log discrepancies; a divisor exceptional already over the smooth source has log discrepancy greater than one, while a prime on the source contracted by the map has its log discrepancy increased strictly from one. This checks terminality directly from the stated discrepancy conclusion; Q-factoriality of the endpoint is unnecessary here.

The supplied log-abundance theorem makes \(K_{M_{\bar\eta}}\) semiample. Plurigenera are preserved under the birational minimal-model map, so (B3) implies \(\kappa(K_{M_{\bar\eta}})=0\). Therefore \(K_{M_{\bar\eta}}\sim_{\mathbf Q}0\). There is also a nonzero canonical section, since its first plurigenus is one. Its effective zero divisor has numerical class zero and hence is empty: a nonzero effective divisor has positive intersection with an ample square. It follows that

\[
\omega_{M_{\bar\eta}}\simeq\mathcal O_{M_{\bar\eta}}.
\tag{B4}
\]

All this geometric generic-fiber data descend to a finite extension of \(\mathbf C(T_j)\). Spread the projective model, a birational correspondence with \(Z_{\bar\eta}\), a canonical trivialization, and a log resolution over the normalization of an open subset of \(T_j\) in that extension. Shrink so that the fibers are normal and geometrically integral, the log resolution restricts to a resolution on every fiber, and its exceptional divisor has relative simple normal crossings with unchanged discrepancies. Its positive discrepancies prove terminality on every remaining fiber. The canonical trivialization also spreads, giving (B4) fiberwise. Birationality of the spread correspondence holds after the same kind of shrinking, by spreading inverse maps on dense open subsets.

The complement in the original base is again closed of smaller dimension. Repeat there. A finite number of iterations yields a finite-type projective family of terminal \(K\)-trivial models birational to every original source. This uses only a minimal model over the geometric generic point of each stratum and the finite data needed to spread it. It does not infer that a prescribed MMP commutes with arbitrary specialization.

The two accepted inputs used here are [*Minimal models and Mori fibre spaces for generalized log canonical Q-pairs*, Theorem 1.1 and its ordinary-pair corollary](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex), and [*Log abundance in characteristic zero*, Theorem 1.1](../input/openai/log-abundance/sections/introduction.tex), both at input commit `1581d4c`, dated 2026-09-24. Their applicability over arbitrary algebraically closed characteristic-zero fields is relevant to the geometric generic fiber.

## Passage to codimension one and the section ring

Let \(X\) be a smooth source and \(M\) one of the terminal \(K\)-trivial models just obtained. Their birational map is an isomorphism in codimension one. One can use the usual minimal-model comparison, whose discrepancy argument is recalled at the start of [Kawamata's proof of Theorem 1][kawamata]. In this \(K\)-trivial case there is also a direct description: identify their one-dimensional spaces of rational canonical forms through the common function field. A nonzero canonical form has no divisorial zero on either model. On a common smooth resolution its zero divisor consequently records precisely the exceptional divisors for either projection, with strictly positive coefficients by terminality. Thus the two projections have the same exceptional divisorial valuations. Neither birational direction can contract a divisor on its source.

Choose relatively very ample bundles \(A\) on the finitely many model families, and let \(D_X\) be the strict transform of \(A|_M\). Smoothness of \(X\) makes it Cartier. On normal varieties, sections of a divisorial sheaf are exactly the rational functions satisfying the codimension-one divisor inequalities. The codimension-one identification therefore gives, compatibly with multiplication,

\[
H^0(X,mD_X)=H^0(M,mA)\qquad(m\ge0),
\qquad
R(X,D_X)\simeq R(M,A).
\tag{B5}
\]

There is no fixed divisor in \(|D_X|\), because \(|A|\) is free and the map is an isomorphism in codimension one. Equation (B5) also proves bigness and

\[
\operatorname{vol}_X(D_X)=A^3.
\tag{B6}
\]

After finite flat stratification of the model families, these degrees take finitely many values. This proves Proposition 1. In particular, even boundedness of the entire movable section ring is weaker than a bound on an integral nef-big selector on the original model.

## The rank-one upgrade

Suppose \(\rho(X)=1\). A nonzero effective divisor on \(X\) has positive intersection with an ample square. Its numerical class is therefore a positive multiple of the ample generator of \(N^1(X)_{\mathbf R}\), and hence is ample. Apply this to the big movable \(D_X\) from (B5). Thus \(D_X\) is ample, and

\[
X\simeq\operatorname{Proj}R(X,D_X)
\simeq\operatorname{Proj}R(M,A)
\simeq M.
\tag{B7}
\]

This establishes boundedness directly. It also proves that a smooth projective rank-one \(K\)-trivial threefold has no different projective terminal \(K\)-trivial birational model, including an endpoint that was not assumed Q-factorial.

To obtain the exact deformation statement, stratify the finite projective bounding families into smooth quasi-projective bases over which the relevant smooth fibers form smooth projective families. On each connected such stratum containing a strict Calabi–Yau fiber, the Hodge numbers and canonical Chern class are constant. The canonical section has no effective zero divisor, as above. Thus all fibers belong to the class in the question, and each stratum contributes at most one allowed deformation class. There are finitely many strata. The retained spectrum theorem then bounds the full deformation saturation, without enlarging the minimum-nef-big-volume bound.

This argument gives the useful implication

\[
\boxed{\text{birational boundedness at }\rho=1
\Longrightarrow\text{the required deformation finiteness}.}
\tag{B8}
\]

It supplies no birational boundedness theorem for the unrestricted rank-one collection.

## Consequence for the retained source sector

The pinned [source-presentation theorem][source] proves birational boundedness of the actual common-point ideal-kernel sources when the supplied parameter invariant satisfies \(b\le49\). Proposition 1 upgrades that conclusion to boundedness in codimension one and supplies bounded movable section rings on the original sources.

Proposition 2 does not yield a nonempty rank-one subcase of that sector. Its parameter \(Y\) has a nef-big nonample class defining a nontrivial birational contraction, so \(\rho(Y)\ge2\). The retained derived-invariance result for strict CY threefolds gives \(\rho(X)=\rho(Y)\). Thus all sources in that actual common-point sector have Picard number at least two.

The general missing implication is exactly the passage from the movable divisor in (B5) to a nef-big Cartier divisor of uniformly bounded cube on the same smooth model. The bounded terminal model has ample \(A\), but the transform \(D_X\) can cross arbitrarily many small birational chambers before it is nef. The accepted numerical-semiampleness theorem applies to nef rational divisors and does not remove this issue for a movable class.

The relative boundedness theorem of [Engel–Filipazzi–Greer–Mauri–Svaldi, Theorem 8.2][efgms] retains a geometric movable-cone hypothesis. It cannot be applied to \(X\to\mathrm{pt}\) merely by calling birational boundedness “generic boundedness”: over a point its generic-fiber boundedness hypothesis already bounds the whole \(X\). The supplied MMP gives an endpoint for each chosen program; neither it nor log abundance counts all terminal minimal models in one birational class.

A second possible upgrade remains the whole point-object bound in the pinned source theorem. Its generic ideal sheaves and one distinguished common-point object are bounded, while divisorial-torsion sheaves on a source locus of dimension at most one and two-term objects at other common points remain uncontrolled. The present argument does not bound those objects. It shows why a bounded generic Hilbert presentation by itself cannot avoid the chamber problem.

## Next target

The source-sector question can now be phrased without referring to any particular K3 gluing format or degeneration: prove that the bounded terminal models constructed above admit only a bounded collection of the actual smooth source completions, or prove a uniformly bounded nef-big selector on those completions. For rank one, either a new birational boundedness construction or a uniform movable-volume construction would already suffice. For higher rank, full semiampleness still leaves the small-modification choice unresolved.

[source]: https://github.com/ACACIA0047/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/tangent-source-birational.md
[spectrum]: https://github.com/ACACIA0047/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/deformation-nef-spectrum.md
[siu]: https://people.math.harvard.edu/~siu/siu_reprints/siu_hanoi_talk2001.pdf
[kawamata]: https://arxiv.org/pdf/0704.1013
[efgms]: https://arxiv.org/html/2507.00973v1#S8
