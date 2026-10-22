# Derived moduli as a counterexample mechanism

Date: 2026-10-22. Status: a general finiteness obstruction and a precise remaining construction target. The new deductions await independent review. No infinite family satisfying the original proposition's hypotheses has been constructed.

## Result

Fix a strict smooth projective Calabi–Yau threefold \(X\), and write

\[
\mathrm{FM}(X)=
\{Y\text{ smooth connected projective}:
D^b_{\mathrm{coh}}(Y)\simeq D^b_{\mathrm{coh}}(X)\}/\simeq.
\]

The equivalence is \(\mathbf C\)-linear and exact, and the quotient forgets the chosen equivalence. Every such \(Y\) is again a strict Calabi–Yau threefold, as recalled below.

**Proposition.** Each smooth deformation class contains only finitely many members of \(\mathrm{FM}(X)\). Consequently,

\[
\#\mathrm{FM}(X)<\infty
\quad\Longleftrightarrow\quad
\mathrm{FM}(X)\text{ meets finitely many smooth deformation classes}.
\tag{1}
\]

Only finitely many members of \(\mathrm{FM}(X)\) admit a nontrivial fibration. Thus an infinite collection of pairwise nonisomorphic geometric Fourier–Mukai partners would disprove the original proposition, and all but finitely many of those partners would be nonfibered.

This extends the [single-birational-class counterexample criterion](general-birational-counterexample.md) to a genuinely larger geometric relation. Derived-equivalent Calabi–Yau threefolds need not be birational. The extension does not prove that infinitely many partners exist.

## The integral period input

[Ottem–Rennemo, Proposition 2.1, printed p. 4](https://www.mn.uio.no/math/personer/vit/johnco/papers/mainrevised.pdf) proves that derived-equivalent smooth projective threefolds with \(H^1(X,\mathbf Q)=0\) have isometric polarized integral Hodge structures

\[
H^3(X,\mathbf Z)/\mathrm{tors}
\simeq
H^3(Y,\mathbf Z)/\mathrm{tors}.
\tag{2}
\]

This includes nontrivial fundamental groups. In particular, the odd-cohomology hypothesis in their general-dimensional statement causes no problem: \(H^1(X,\mathbf Z)=0\) follows from \(b_1(X)=0\), even when \(H_1(X,\mathbf Z)\) has torsion. The precise torsion-free formulation is also stated in [Addington–Tighe, arXiv:2407.11176v3, Introduction](https://arxiv.org/html/2407.11176v3). The full group \(H^3(X,\mathbf Z)\), including its torsion, need not be preserved.

For completeness, the strict hypotheses persist under derived equivalence. Compatibility of Serre functors with an equivalence gives

\[
(-)\otimes K_Y[\dim Y]\simeq[3].
\]

Evaluation on a skyscraper sheaf forces \(\dim Y=3\), and evaluation on \(\mathcal O_Y\) then gives \(K_Y\simeq\mathcal O_Y\). The Hochschild–Kostant–Rosenberg decomposition gives

\[
\mathrm{HH}_2(Y)
\simeq H^0(Y,\Omega_Y^2)\oplus H^1(Y,\Omega_Y^3).
\]

This group vanishes for \(X\) and is preserved by an equivalence. Both summands on \(Y\) therefore vanish. Since \(\Omega_Y^3\simeq\mathcal O_Y\) and Hodge symmetry identifies \(h^{2,0}\) with \(h^{0,2}\), this is exactly \(H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0\).

The remaining Hodge numbers are fixed as well: (2) fixes \(h^{2,1}\), while

\[
\dim\mathrm{HH}_0(Y)=2+2h^{1,1}(Y)
\]

fixes \(h^{1,1}\). Thus this mechanism cannot be certified by growing Hodge numbers.

## Proof of the finiteness obstruction

Fix one allowed deformation class \(\mathcal D\). The [boundedness lemma for an individual strict deformation class](general-birational-counterexample.md#proof-of-the-birational-criterion) supplies a uniform upper bound on the cube of some ample line bundle on each \(Y\in\mathcal D\).

Every \(Y\in\mathcal D\cap\mathrm{FM}(X)\) has the same polarized integral third-cohomology period by (2). [Szendrői, Theorem 4.2](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf) gives finitely many polarized isomorphism classes with that period and the ample-volume bound. Forgetting the polarization proves finiteness of \(\mathcal D\cap\mathrm{FM}(X)\), and then (1).

The fibered strict threefolds form an algebraically bounded collection by [Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 8.3](https://arxiv.org/html/2507.00973v1#S8). The same argument, with their uniform ample-volume bound and the fixed period (2), gives finitely many fibered partners up to ordinary isomorphism.

Under the accepted numerical semiampleness input, [fiberedness is invariant under the exact smooth deformation relation](general-semiample-reduction.md#deformation-invariance-of-fiberedness). Therefore the finite list just obtained also exhausts the partners whose deformation class contains any fibered representative.

This has a direct construction consequence. Relative moduli spaces of stable sheaves on the fibers of a K3, abelian-surface or genus-one fibration cannot supply infinitely many partners if each resulting smooth projective moduli threefold retains a morphism to a positive-dimensional smaller base. The conclusion is uniform over ranks, degrees and Mukai vectors. It does not require classifying those vectors or proving that distinct moduli presentations are isomorphic one at a time.

## A restriction on changing the fundamental group

Derived equivalence can change the fundamental group, so finite free quotient constructions are not automatically excluded. The relevant invariant is subtler.

For a strict Calabi–Yau threefold, write

\[
T_X=\mathrm{tors}\,K^1_{\mathrm{top}}(X).
\]

[Addington, arXiv:1306.6538v4, Proposition](https://arxiv.org/html/1306.6538v4) gives the derived-invariant finite abelian group \(T_X\), with an exact sequence

\[
0\longrightarrow H_1(X,\mathbf Z)
\longrightarrow T_X
\longrightarrow\operatorname{Br}(X)
\longrightarrow0.
\tag{3}
\]

The cohomological Brauer group here is \(\operatorname{Br}(X)=\mathrm{tors}\,H^3(X,\mathbf Z)\). The corrected version does not assert a splitting of (3).

For every \(Y\in\mathrm{FM}(X)\), it follows that

\[
|H_1(Y,\mathbf Z)|\,|\operatorname{Br}(Y)|=|T_X|.
\tag{4}
\]

There are only finitely many isomorphism possibilities for these two finite abelian groups: the first is isomorphic to a subgroup of a fixed finite group, and the second to the corresponding quotient.

In particular, an infinite sequence of partners cannot be distinguished by an unbounded cyclic or abelian fundamental-group order, or by an unbounded Brauer-group order. This rules out using the known exchange between fundamental-group torsion and Brauer torsion as an indefinitely repeatable growth mechanism inside one fixed derived category.

For nonabelian fundamental groups, (4) controls only the abelianization. It does not bound the order of a finite perfect subgroup or of a finite group with small abelianization. No such stronger conclusion is asserted.

## What a moduli construction would have to provide

A concrete candidate would require one fixed smooth projective strict \(X\) and infinitely many smooth projective three-dimensional moduli spaces \(Y_n\) of objects of \(D^b(X)\), with universal kernels giving equivalences

\[
D^b(Y_n)\simeq D^b(X),
\]

and a proof that the \(Y_n\) are pairwise nonisomorphic. Equation (1) would then supply an infinite subsequence of pairwise distinct allowed deformation classes. A growing integral cubic discriminant would be one sufficient certificate in rank two, but an arbitrary numerical list does not provide the required moduli spaces or equivalences.

Several tempting ways of obtaining this sequence are now excluded:

* If the moduli spaces are all fibered, there are only finitely many isomorphism types by the preceding proposition.
* If they remain in finitely many smooth deformation classes, there are again only finitely many isomorphism types.
* If the proposed distinction is unbounded abelian fundamental group or Brauer torsion, (4) prevents it.
* Transporting both an object class and its stability condition by an autoequivalence produces isomorphic moduli problems. More explicitly, whenever the relevant moduli spaces exist, an autoequivalence \(\Phi\) identifies the functor of \(\sigma\)-stable objects of class \(v\) with that of \(\Phi_*\sigma\)-stable objects of class \(\Phi_*v\). Hence \(M_\sigma(v)\simeq M_{\Phi_*\sigma}(\Phi_*v)\). Unbounded object coordinates alone do not imply new varieties.

Keeping stability fixed while varying the object class can be a different problem; smoothness, properness, three-dimensionality and the Fourier–Mukai equivalence would then each need proof. No construction meeting all those requirements for an infinite sequence is supplied here.

## Deformation of the equivalence

There is a local deformation theorem available, but it should not be substituted for global persistence.

[Morimura, arXiv:2203.04901v1, Theorem 1.1 and Proposition 3.3](https://arxiv.org/html/2203.04901v1) extends a Fourier–Mukai kernel for a strict Calabi–Yau pair of dimension greater than two to common smooth projective versal families and proves derived equivalence on general fibers. This gives an actual algebraic way to deform known pairs.

The underlying tangent-space simplification is

\[
\mathrm{HH}^2(X)
\simeq H^2(\mathcal O_X)\oplus H^1(T_X)\oplus H^0(\wedge^2T_X)
\simeq H^1(T_X),
\]

because contraction with the volume form identifies \(\wedge^2T_X\) with \(\Omega_X^1\). Thus the noncommutative and gerby first-order directions vanish in the strict threefold setting.

The theorem does not prove that every partner can be transported along an arbitrary global smooth deformation path while its target remains smooth and projective. Nor does it prove that a partner of a generic fiber admits a smooth projective specialization above every prescribed source fiber. Therefore the earlier commutation theorem for deformation and birational saturation cannot simply be reused with derived equivalence in place of birational equivalence.

That global extension problem is a precise new gap. The present obstruction gives finite fibers of the map from partner isomorphism classes to deformation classes, but no bound on how many target deformation classes one category admits.

## Current outcome

The derived-moduli route is genuinely broader than the already studied birational route, and any actual infinite partner collection would resolve the original problem negatively. The known relative-fibration construction mechanism and the proposed unbounded abelian-quotient mechanism are excluded in a fixed derived class by the results above.

The unresolved construction must produce nonfibered smooth projective moduli threefolds in infinitely many deformation classes, with one fixed polarized integral \(H^3/\mathrm{tors}\) and bounded first-homology and Brauer possibilities. No such actual sequence has been obtained. The accepted semiampleness theorem supplies fibrations from available rational nef null classes; it does not produce or exclude these required moduli components.
