# A bounded source and its nodal contractions

Date: 2026-10-28. Status: a deformation reduction and an actual degree-escape example, awaiting independent review. No bound on all nodal contraction indices is proved from the source selector alone.

## Result

For a projective nodal small contraction

\[
f:Y\longrightarrow Z,
\qquad Y\in\mathcal C,
\]

there are two different numerical inputs:

\[
\eta(Y)=\min_{H\text{ integral nef-big}}H^3,
\qquad
v(f)=\min_{A\text{ integral ample on }Z}A^3.
\tag{1}
\]

One always has \(\eta(Y)\le v(f)\), by pulling back an ample target divisor. The [contraction-polarization note](conifold-polarization-index.md) bounds the local Cartier indices and integral exceptional-lattice types when \(v(f)\) is bounded. The inequality in (1) has the direction that prevents substituting a bound on \(\eta(Y)\) into that result.

This note gives a further reduction:

**Theorem.** Let \(\mathcal Y\to T\) be a smooth projective family of strict CY3s over a smooth irreducible complex algebraic base. There is a very general complex fiber \(Y_*\) such that every integral exceptional-curve configuration of every projective nodal small contraction from any fiber occurs, up to integral parallel transport, in a projective nodal small contraction from \(Y_*\).

Here a configuration includes the integral homology group of the source and the unordered list of exceptional curve classes. In particular it retains the number of nodes, the rank and saturation index of their span, the full homology quotient, and the individual local Cartier degree indices. The theorem does not assert transport of every smoothing family or identify its smooth deformation class.

Consequently, if a sequence of sources has bounded \(\eta\) but its nodal contractions have unbounded local indices or unbounded exceptional-lattice quotient torsion, the same unbounded invariant occurs among nodal contractions of one fixed smooth projective strict CY3. Such a fixed source cannot satisfy the contraction-finiteness consequence of the nef-cone conjecture.

## Source and index convention

For a node \(p\in Z\), write \(C=f^{-1}(p)\), and define

\[
\mu_p(f)=\gcd\{\deg(L|_C):L\in\operatorname{Pic}(Y\times_Z\operatorname{Spec}\mathcal O_{Z,p})\}.
\tag{2}
\]

The gcd is positive, since an ample divisor on the projective source has positive degree on \(C\). The [local algebraic construction](counterexample-mechanism.md) shows why this number need not be read off from the completed analytic node.

The local-to-global equality proved in the contraction-polarization note is useful here:

\[
\mu_p(f)=\gcd\{D C:D\in\operatorname{Pic}(Y)\}.
\tag{3}
\]

Indeed, a line bundle on the localization extends over a Zariski neighborhood of the fiber. Take a rational section there, close its divisor in the smooth \(Y\), and use smoothness to make that closure Cartier. Thus global restriction is surjective on the local Picard group. Since \(H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0\), the exponential sequence identifies \(\operatorname{Pic}(Y)\) with integral second cohomology. The universal coefficient theorem then identifies (3) with the divisibility of the nonzero free homology class of \(C\).

The additional primary deformation input is [Bakker–DeVleming–Filipazzi–Laza–Li–Svaldi–Wang–Zhao, *Deformations of fibered Calabi–Yau varieties*, arXiv:2604.14024, Theorems 1.1 and 1.2](https://benjamin-bakker.github.io/fibered_CY.pdf). Their fibration convention is a projective surjective morphism with connected fibers; it includes birational contractions. Under \(H^2(\mathcal O)=0\), such a morphism extends over every sufficiently small smooth projective deformation of its \(K\)-torsion source, with a flat projective target deformation. The algebraic version is included in Theorem 1.2. This is an additional primary research input, distinct from the three manuscripts explicitly authorized in the input record.

## Local persistence of a nodal contraction

**Lemma.** A projective nodal small contraction from a smooth strict CY3 persists over all sufficiently small deformations of its source, with the same number of ordinary double points and the same integral exceptional configuration.

**Proof.** Let \(C_1,\ldots,C_k\) be its exceptional curves. Their normal bundles are \(\mathcal O_{\mathbf P^1}(-1)^{\oplus2}\), so

\[
H^0(C_i,N_{C_i/Y})=H^1(C_i,N_{C_i/Y})=0.
\tag{4}
\]

The relative Hilbert scheme therefore deforms each \(C_i\) uniquely over the full small source deformation. After shrinking and an étale localization if needed, the curves remain disjoint smooth rational curves with the same normal bundles.

The cited deformation theorem extends \(f\) to a projective morphism \(\mathcal Y\to\mathcal Z\), where \(\mathcal Z\) is flat over the same base. Fix an ample divisor on \(Z\). It extends over the target deformation because the rational singularities give \(H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0\). Its pullback is the unique deformation of the corresponding line bundle on \(Y\). Its degree on each deformed \(C_i\) remains zero, so each curve is still contracted.

The morphism is an isomorphism off the original exceptional locus on the central fiber. Openness of this property, together with properness, confines the nearby exceptional locus to neighborhoods of the deformed curves. Smallness persists after shrinking: a family of exceptional divisors would specialize to an exceptional locus of dimension at least two on the central fiber. The nearby target fibers are normal. The extended morphisms have connected fibers and equal source and target dimension, so they are birational.

A deformation of an ordinary double point is either another node or smooth near that point. The latter alternative would leave a nontrivial small projective birational contraction onto a smooth threefold germ, which is impossible: a smooth target is locally factorial, and a relatively ample divisor cannot have positive degree on a contracted curve if its pushforward is Cartier and there is no exceptional divisor. Thus each node persists. There are no other singularities nearby by openness of smoothness away from the original finite singular set.

The families of source curves supply integral homology classes constant under parallel transport in the smooth source family. This preserves their entire subgroup inclusion and the indices in (3). ∎

The lemma uses actual \((-1,-1)\)-curves and an actual projective contraction. It does not assert persistence of an arbitrary marked curve class or turn a Friedman relation into a projective contraction.

## A common very general source

Work over one smooth irreducible source base \(T\). For a general finite-type base, finite smooth stratification supplies one common very general fiber per stratum, rather than a single fiber for the whole base. The data of a polarized projective nodal contraction and its ordered exceptional curves can be parameterized by a countable union of finite-type algebraic parameter spaces over \(T\).

One description uses relative Picard spaces for supporting line bundles, relative Hilbert schemes for the source curves and target embeddings, and graphs of the resulting morphisms. The embedding dimension, positive tensor power, Hilbert polynomial, and number of nodes range through countable sets. Smoothness of the rational curves, disjointness, the normal-bundle condition, and the required nodal morphism conditions can be retained on locally closed parameter loci. Alternatively, the algebraizable local families supplied by the lemma are spread in these Hilbert parameter spaces.

Every actual configuration lies on a connected parameter branch whose map to \(T\) has dominant image. Indeed, the preceding lemma extends that configuration in all small source directions, so this image contains an analytic open neighborhood. The image is constructible, and therefore contains a nonempty Zariski-open subset of the irreducible \(T\).

Choose one such dense open subset for each of the countably many relevant branches. Their intersection contains a very general complex point \(*\in T\). Every branch then has a point over \(*\). Connect the original parameter point to that point within the same connected branch. Proper smooth parallel transport of the source, together with the marked families of curves, identifies the two integral configurations. Ordering can be forgotten afterward. This proves the theorem.

Different configurations need not give the same marking on \(Y_*\). This causes no problem: the number of nodes, group inclusion up to isomorphism, saturation index, and local degrees are invariant under integral changes of marking. Nor does the argument claim that the parameter spaces themselves have a uniformly bounded degree or a finite number of components. Their countability is enough to choose one common very general fiber.

## Consequence for bounded source selectors

Assume \(\eta(Y_j)\le V\) for all sources in a proposed sequence. Martinelli–Schreieder–Tasin, Corollary 10, as used in [birational upgrade](birational-upgrade.md), places these sources in finitely many projective families. Restricting to their smooth strict CY3 strata gives finitely many smooth families as above. If the contraction indices or quotient torsion orders are unbounded, one such family contains an unbounded subsequence.

The theorem transfers that subsequence's discrete contraction data to one fixed \(Y_*\). The [preceding conifold note](conifold-torsion-realization.md#finiteness-from-contraction-orbits) shows that finite contraction orbits would permit only finitely many exceptional configurations up to source automorphisms. Hence \(Y_*\) has infinitely many such orbits. In particular:

\[
\begin{gathered}
\text{bounded source selector and unbounded nodal index data}\\
\Longrightarrow
\text{failure of nodal contraction-orbit finiteness on one fixed source}.
\end{gathered}
\tag{5}
\]

A useful conditional converse is therefore available: if the nef-cone conjecture holds on the very general fiber of each of the finitely many bounding families, then the nodal index data are uniformly bounded throughout the collection, including its special fibers. No uniform rational polyhedral fundamental domain over the family is assumed; finiteness on those finitely many fixed very general fibers suffices.

This does not prove that every bounded-source collection has bounded contraction indices. It isolates the cone-theoretic statement that would supply that conclusion.

## Necessary curve-degree escape

A bound on \(\eta\) also supplies finitely many bounded source presentations with relative ample divisors \(J\). Fix one such family. For every integer \(D\), only finitely many Hilbert polynomials

\[
P_C(m)=em+1,\qquad 1\le e=JC\le D,
\]

occur for smooth rational curves of that degree. Their relative Hilbert schemes are of finite type. On the open locus where the normal bundle is \(\mathcal O(-1)^{\oplus2}\), equation (4) makes the map to the source base étale, in particular quasi-finite. Thus the number of these curves on each source is uniformly bounded. Finite products of these parameter spaces then contain every collection of them; finite connected stratification gives only finitely many integral curve-subgroup inclusions up to parallel transport.

Consequently, if nodal contractions from a bounded source collection have unbounded saturation data, at least one exceptional curve must have unbounded degree in every selected bounded source presentation. Individual local indices satisfy the simpler direct inequality

\[
\mu_p(f)\le JC_p.
\tag{6}
\]

The converse fails: high exceptional degree can be entirely a marking phenomenon.

## An actual degree-escape example

The pinned cache's [Schoen marking construction](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/flop-schoen-obstruction.md) gives one fixed smooth projective strict CY3 \(Y\), a fixed integral divisor \(E\), and actual projectively contractible nodal curves \(C_n\) with

\[
EC_n=-1,\qquad
JC_n=an^2+bn+c,\quad a>0,
\tag{7}
\]

for a fixed ample \(J\). Every curve has normal bundle \(\mathcal O(-1)^{\oplus2}\). The section-translation automorphisms of the Schoen fiber product carry \(C_0\) to \(C_n\), and identify the contraction targets.

Equation (7) gives arbitrarily large exceptional degree on one source with constant \(\eta(Y)\). However, \(EC_n=-1\) forces every local degree index to be one. The supporting-polarization minimum \(v(f_n)\) is also constant because the targets are isomorphic. This directly disproves a bound on all exceptional degrees derived solely from the source selector, while supplying no counterexample to a bound on the intrinsic local indices.

The indicated individual-node contractions do not satisfy the full-support relation needed to smooth a projective CY node. They are used here only as actual projective nodal contractions that test the proposed source-degree inference.

## Remaining distinction

The source selector measures the cheapest nef-big class anywhere in the nef cone. The contraction selector measures the cheapest ample class on a specified nodal target, or equivalently the cheapest supporting class defining that contraction. Bounded source presentations control bounded-degree exceptional configurations, but their exceptional curves need not have bounded degree.

The generic-source reduction rules out explaining unbounded nodal index data merely by moving through special members of a bounded family: the same discrete escape would occur on one fixed very general source. To close the source-only bound, one still needs contraction-orbit finiteness or a new estimate controlling the supporting selector from the source selector. No actual compact CY counterexample to that stronger estimate is constructed here.
