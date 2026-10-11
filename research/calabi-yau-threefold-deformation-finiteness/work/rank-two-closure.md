# Deformation and birational closure

Later continuation: [boundedness of each strict CY deformation class](quotient-cone-action.md) upgrades every finite-class closure established below to algebraic boundedness without simple connectedness. A [finite-cover criterion](finite-cover.md) supplies additional two-chamber seeds and bounded full source closures.

## Result

The one-step conclusion of [the rank-two geometric note](rank-two-geometry.md#deformation-saturation) can be closed under arbitrary finite alternation of smooth deformation and smooth projective birational modification. The mechanism is an invariance of the **set of deformation classes represented in one birational orbit**, rather than a sequence of increasing degree bounds.

For a smooth projective strict Calabi–Yau threefold \(X\), let

\[
\mathscr R(X)
=\{[Z]_{\mathrm{def}}:\ Z\text{ is smooth projective and birational to }X\}.
\tag{1}
\]

Here smooth deformation equivalence permits finite chains of smooth projective families over connected smooth complex algebraic bases. Let \(B\) and \(D\) denote the corresponding birational and deformation saturation operators on sets of threefolds, and let \(C(X)\) be the closure of \(X\) under arbitrary finite compositions of these operations.

**Proposition.** For smooth projective strict Calabi–Yau threefolds,

\[
X\sim_{\mathrm{def}}X'
\quad\Longrightarrow\quad
\mathscr R(X)=\mathscr R(X').
\tag{2}
\]

Consequently

\[
\boxed{B(D(X))=D(B(X))=C(X).}
\tag{3}
\]

The deformation classes in this closure are exactly \(\mathscr R(X)\). This assertion does not require Picard rank two, simple connectedness, or a cone conjecture. It is a deduction from the intermediate relative MMP in Lutz's proof, together with the parameter-space argument below; it is not quoted as a separately stated theorem of that paper.

**Rank-two consequence.** If \(\rho(X)=2\) and \(X\) satisfies the \(\operatorname{Mov}^{+}\) cone conjecture, then \(C(X)\) has finitely many smooth deformation classes. If \(X\) is also simply connected, \(C(X)\) is bounded. More precisely, if \(X\) has \(m\) smooth projective birational models up to isomorphism, then \(C(X)\) has at most \(m\) deformation classes. Its integral cubic and \(c_2\) forms occur among those of these original models.

The unrestricted global finiteness problem remains: this gives no finite list of such closures covering all strict Calabi–Yau threefolds, and does not prove finite model orbits for the remaining rank-two finite-\(\operatorname{Bir}\) classes with irrational non-big boundary.

## Reverse extension from a general model

The previously proved [algebraic extension lemma](generic-orbit.md#algebraic-extension-lemma) goes from a special-fiber smooth model to a family of models on nearby fibers. The additional input is the reverse direction, after replacing a parameter family by a suitable dominating family.

Let \(\mathcal Y\to(S,0)\) be a smooth projective **very general deformation** of a smooth strict Calabi–Yau threefold \(Y\), over a smooth complex germ. Let \(D\) be a rational divisor class which is big and movable on a very general fiber. In [Lutz, Theorem 4.15(2), proof](https://arxiv.org/html/2410.05949v3#S4.SS4), a relative \(D\)-MMP first produces

\[
\Psi_D:\mathcal Y\dashrightarrow\mathcal Y'
\tag{4}
\]

with the transformed divisor \(D'\) relatively nef. Its steps have the following central-fiber behavior:

* Type A restricts to a flop of the central smooth threefold.
* Type B is associated with a disappearing divisorial face. Proposition 4.11 makes the new central fiber isomorphic to the old one and gives another smooth deformation family.

Thus \(\mathcal Y'\to S\), after shrinking the germ, is a smooth projective family and \(Y'_0\) is birational to \(Y\). This is the intermediate output immediately before the inverse SQM \(\Theta_D\) in that proof. Applying that final correction would restore the original central model, but would lose the nefness needed here. We stop before it.

The construction is stated for a very general deformation over a **smooth germ**, not only for the Kuranishi base itself or for an unramified base change. In the application below we verify this hypothesis at the prescribed central point. We run the construction on the new germ; we do not assert that a pre-existing relative flop commutes with an arbitrary base change.

The smooth-family conclusion is used before making any factoriality argument. For type A one uses deformation of the central threefold flop, as in the cited proof; for type B it is Proposition 4.11. Thus the subsequent identification concerns smooth individual fibers. No inference from fiberwise factoriality to factoriality of a possibly singular total target is required.

Suppose now that, on a dense open part of the parameter germ, a prescribed smooth target \(Z_t\) is birational to \(Y_t\), and \(D_t\) is the strict transform of an ample divisor \(A_t\) on \(Z_t\). Choose an ordinary complex point \(t\) where these data are defined and the finitely many maps in (4) restrict to SQMs. Such points form a dense open part of the germ. Smallness identifies the full section rings, so

\[
\operatorname{Proj}R(Y'_t,D'_t)
\cong\operatorname{Proj}R(Z_t,A_t)
\cong Z_t.
\tag{5}
\]

The nef and big divisor \(D'_t\) is semiample by basepoint freeness, giving a projective birational morphism \(Y'_t\to Z_t\). It is small because both fibers are smooth minimal models. A small projective birational morphism to a \(\mathbb Q\)-factorial target is an isomorphism: a relatively ample divisor on the source would otherwise be the pullback of the \(\mathbb Q\)-Cartier divisor obtained by pushing it forward, contradicting relative ampleness on a contracted curve. Hence

\[
Y'_t\cong Z_t,
\qquad Y'_0\dashrightarrow Y.
\tag{6}
\]

The target's deformation class is therefore represented by a smooth birational model of the central source. The next section supplies a dense open set meeting the shrunken germ for every prescribed target family; it removes the ambiguity of fixing a particular “very general fiber” before shrinking.

## A common parameter set

Choose a smooth irreducible complex algebraic variety \(S\) and a smooth projective strict Calabi–Yau family \(\mathcal X\to S\) which is locally versal at every point. Such charts exist near any chosen threefold. Indeed, strictness lets an ample line bundle extend uniquely through local deformations, and its sections extend after taking a sufficiently large power. The Bogomolov–Tian–Todorov theorem makes the abstract deformation germ smooth; adjoining a choice of projective coordinates realizes a smooth local Hilbert chart. Versality is open, so the chart can be shrunk to have the stated property at every point. Lutz recalls the projectivity and smoothness of these Kuranishi germs in [§3.1](https://arxiv.org/html/2410.05949v3#S3.SS1).

Define \(G(S)\) to be the set of deformation classes represented by the following data:

* a smooth irreducible finite-type variety \(T\) with a dominant morphism \(T\to S\);
* a smooth projective strict Calabi–Yau family \(\mathcal Z\to T\);
* a birational map \(\mathcal Z\dashrightarrow\mathcal X_T\) over the generic point of \(T\).

Every fiber of \(\mathcal Z/T\) has the same deformation class. Shrinking \(T\) or replacing it by a smooth dominating cover does not change that class. No finite list of such families, common exceptional locus, or choice of an abstract field isomorphism is used.

We claim that for **every** \(s\in S(\mathbb C)\),

\[
\mathscr R(X_s)=G(S).
\tag{7}
\]

### Forward inclusion

Let \(Z\) be a smooth projective birational model of \(X_s\). The existing algebraic extension lemma gives a smooth projective family of \(Z\) over a pointed étale neighborhood \(U\to S\), with generic fiber birational to \(\mathcal X_U\). Take \(U\) irreducible. Its map to \(S\) is dominant, so this is one of the families defining \(G(S)\). Therefore \(\mathscr R(X_s)\subset G(S)\).

### Reverse inclusion at a prescribed point

Fix any family defining a class in \(G(S)\), and fix any \(s\in S\). We retain the prescribed \(s\) throughout this argument; it need not be general.

Take a generically finite dominant slice of \(T\to S\). Concretely, choose a closed point of the generic fiber over \(\mathbb C(S)\) and take its closure in \(T\). Restrict to a smooth dense open part of this slice. The pulled-back target family still represents the same deformation class. Compactify the slice over \(S\) and resolve it to obtain a smooth irreducible variety \(\bar T\) with a proper generically finite dominant morphism

\[
q:\bar T\longrightarrow S.
\]

The image of \(q\) is closed and dense, hence all of \(S\). Choose a point \(p\in q^{-1}(s)\). The target family and its birational map are defined over a dense Zariski open set \(U\subset\bar T\). The source family \(\mathcal X_{\bar T}\to\bar T\) is smooth and projective everywhere, with central fiber at \(p\) equal to \(X_s\).

**Very general deformation at this point.** Although \(q\) may be ramified or have an exceptional fiber at \(p\), its analytic germ at \(p\) is dominant. A holomorphic function vanishing on its local image vanishes on an open subset of \(S\), hence identically as a germ. Equivalently, the generic rank of the germ is \(\dim S\). Since the original family is locally versal at \(s\), the composite germ to \(\operatorname{Def}(X_s)\) is dominant as well. Every proper analytic exceptional subset of that deformation germ pulls back to a proper analytic subset. Thus the pulled-back source is a very general deformation of \(X_s\) in exactly the sense needed for the construction (4). Surjectivity of the differential at \(p\) is not needed.

Choose a relatively ample divisor \(A\) on the target over \(U\). After taking a multiple and shrinking \(U\), choose an effective divisor in its generic linear system. Transform it to the generic source and take its closure in \(\mathcal X_{\bar T}\). The total source is smooth because both the family and \(\bar T\) are smooth, so this closure is Cartier. It gives a divisor \(D\) whose generic class is the required strict transform of \(A\); it is big and movable on a very general fiber. Its horizontal representative is suitable for the relative \(D\)-MMP used above.

Apply (4) on an analytic neighborhood \(V\) of \(p\), shrinking as required by that single MMP. Its central output \(Y'_p\) is smooth and birational to \(X_s\). Choose an ordinary complex point \(t\in U\cap V\) where the birational maps restrict to SQMs. Such a point exists: \(U\) is Zariski dense, \(V\) is an analytic neighborhood, and the finitely many additional good-locus conditions hold generically. Equation (6) gives

\[
Z_t\cong Y'_t\sim_{\mathrm{def}}Y'_p,
\qquad Y'_p\dashrightarrow X_s.
\tag{8}
\]

Since \(Z_t\) represents the original class in \(G(S)\), this proves \(G(S)\subset\mathscr R(X_s)\).

### Algebraic meaning of the analytic segment

The analytic family in (8) supplies the deformation relation used here. To see this without changing the definition, choose a relative ample line bundle, take a power which embeds the fibers, and trivialize its direct image after shrinking. This gives a holomorphic map from the connected parameter neighborhood to the open locus of smooth strict Calabi–Yau fibers in a fixed Hilbert scheme. Strictness is open near each such fiber by the canonical-bundle and cohomology argument in the existing extension lemma. The image lies in one connected component of that locus. Points of a connected complex algebraic parameter space can be joined by a finite chain of algebraic curves, passing between its irreducible components through intersection points. Normalizing the curves and pulling back the universal smooth family gives the allowed chain of smooth projective algebraic families. Thus an analytic smooth projective segment does imply the stated algebraic smooth deformation equivalence.

This completes the proof of (7). The neighborhoods \(V\), slices, compactifications and MMPs may all depend on the chosen target class and on \(s\). Equality (7) does not require simultaneous choices or finitely many targets.

## Passage through a deformation class

Equation (7) makes \(\mathscr R\) constant on every locally versal chart. Any smooth family is locally induced from such charts in the analytic topology. Along a path in a connected smooth parameter base, a finite collection of chart neighborhoods covers the compact path. Hence \(\mathscr R\) has the same value at its two endpoints. Apply this along each family in a deformation chain to obtain (2).

Birational invariance of \(\mathscr R\) is immediate because birational varieties have the same smooth birational orbit. Therefore both allowed operations preserve the set (1).

For completeness, the equality of sets in (3) is stronger than merely equality of their deformation-class sets, but follows using symmetry. If \(Y\) is birational to some \(X'\sim_{\mathrm{def}}X\), then

\[
[Y]_{\mathrm{def}}\in\mathscr R(X')=\mathscr R(X),
\]

so \(Y\) is deformation-equivalent to a birational model of \(X\). This proves \(B(D(X))\subset D(B(X))\). Conversely, if \(Y\sim_{\mathrm{def}}Z\) with \(Z\) birational to \(X\), then

\[
[X]_{\mathrm{def}}\in\mathscr R(Z)=\mathscr R(Y).
\]

Thus some model birational to \(Y\) is deformation-equivalent to \(X\), proving \(Y\in B(D(X))\). The two saturation operators commute. Since each is idempotent, their common composite is closed under both, and equals \(C(X)\).

Equivalently, the relation “some representatives are birational” on smooth deformation classes is already transitive. Every class in its connected component is represented inside the single birational orbit of any fixed starting threefold. The apparent branching through successively changing cubics does not produce new classes beyond that orbit.

## Finite rank-two closure

The [rank-two rational-hull bridge](rank-two-geometry.md#rational-hull-bridge) proves that a strict rank-two threefold satisfying the \(\operatorname{Mov}^{+}\) cone conjecture has finitely many smooth projective birational models. Choose representatives \(Z_1,\ldots,Z_m\). Equation (3) gives

\[
C(X)=\bigcup_{j=1}^{m}D(Z_j).
\tag{9}
\]

This is the finite list controlling every alternating sequence; there is no need to apply a fresh boundedness theorem at every step. The number of distinct deformation classes may be smaller than \(m\).

If \(X\) is simply connected, so are all these models and their deformations. Picard rank is also preserved. Let \((F_j,c_j)\) be the integral cubic and \(c_2\) forms of \(Z_j\). Every member of \(C(X)\) has one of the finitely many pairs

\[
[(F_1,c_1)],\ldots,[(F_m,c_m)]
\]

up to integral lattice isomorphism. [Wilson, Theorem 0.3](https://arxiv.org/abs/1706.01268) bounds each fixed pair in the simply connected rank-two scope. Their finite union bounds \(C(X)\), and in particular supplies a uniform minimum ample-volume bound on the entire alternating closure.

The result applies to the two-rigid-divisor seeds and the specified sectioned elliptic seeds of [the geometric note](rank-two-geometry.md), as well as to the known infinite-\(\operatorname{Bir}\) rank-two cases. A seed whose smooth birational orbit consists of one model has a single deformation class in its alternating closure. A seed with two models has at most two. The explicit numerical ample-volume bound for a particular construction does not automatically remain the same throughout these deformation classes; boundedness here follows from the finite form list and Wilson's theorem.

## Scope of the remaining problem

The continuation [rank-two-fibration.md](rank-two-fibration.md) applies this commutation to the bounded actual-fibration class. Its entire rank-two alternating closure reduces to finitely many fixed absolute birational orbits. The missing input is finiteness on those fixed orbits, without an additional family-uniform requirement.

The commutation argument controls the relation between deformation and birational operations; it does not establish finiteness of \(\mathscr R(X)\) for an arbitrary starting threefold. In rank two, the still-unresolved input from this exploration is the actual geometry of finite-\(\operatorname{Bir}\) classes with a possible irrational non-big movable boundary and no established cone theorem.

For the main global problem, even finiteness of each individual alternating closure would leave the number of such closures uncontrolled. The result proves that alternating the two operations is not an additional source of infinitely many classes once one seed's birational orbit has finite deformation image. A global finiteness proof still needs finitely many seeds or an independent uniform bound covering all components.
