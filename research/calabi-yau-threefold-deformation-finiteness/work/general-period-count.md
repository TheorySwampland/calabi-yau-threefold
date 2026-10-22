# Uniform period count and global covering reduction

Date: 2026-10-22. Status: new deductions from algebraicity of period maps, infinitesimal Torelli, and the unit's general deformation/birational commutation theorem. Independent review remains pending. The original deformation-finiteness question remains unresolved.

All threefolds belong to the exact smooth projective strict Calabi–Yau class \(\mathcal C\) in the [input](../input/56-calabi-yau-threefold-deformation-finiteness.md). The integral Hodge structure below is on \(H^3(X,\mathbf Z)/\mathrm{torsion}\), with the alternating polarization from cup product. It is independent of an ample line bundle: \(H^1(X)=H^5(X)=0\), so the whole third cohomology is primitive.

## Uniform period count

**Theorem.** Let \(\mathcal T\subset\mathcal C\) be an algebraically bounded collection. There is an integer \(N_{\mathcal T}\) such that, for every polarized integral Hodge structure \(V\),

\[
\#\{X\in\mathcal T:H^3(X,\mathbf Z)/\mathrm{torsion}\simeq V\}/\simeq
\ \le N_{\mathcal T}.
\tag{1}
\]

Here the outside equivalence is ordinary isomorphism of threefolds, not a marking or polarization. In particular the same constant bounds the number of members of \(\mathcal T\) in any one smooth birational isomorphism orbit, independently of that orbit.

The extra conclusion over pointwise fixed-period finiteness is uniformity as the period varies within a bounded collection. It does not bound the number of periods or birational classes in that collection.

**Proof.** Place \(\mathcal T\) in finitely many smooth projective families \(\mathcal X_j\to S_j\) of strict threefolds with smooth connected quasi-projective bases. This follows by taking the smooth strict locus in bounding families and making a finite stratification. Every member of \(\mathcal T\) occurs, although the families may include additional strict threefolds.

Fix one such family. The polarized integral third-cohomology variation gives a period map

\[
\Phi:S^{\mathrm{an}}\longrightarrow\Gamma\backslash\Omega,
\]

where \(\Gamma\) is the full integral automorphism group of the fixed alternating lattice. Thus an isomorphism class of polarized integral Hodge structures corresponds to one point of this quotient. By [Bakker–Brunebarbe–Tsimerman, *o-minimal GAGA and a conjecture of Griffiths*, Theorem 1.1](https://benjamin-bakker.github.io/griffiths.pdf), the map factors through a finite-type algebraic morphism

\[
f:S\longrightarrow P
\]

to a quasi-projective variety, followed by an injective analytic map into the period quotient. Consequently the fibers of \(f\) and \(\Phi\) have the same underlying complex points.

Every connected component of a reduced fiber \(f^{-1}(p)\) parametrizes just one ordinary isomorphism class of threefold. To check this locally, map a neighborhood of any parameter point to the smooth Kuranishi germ of its fiber. The local period map on that germ is an immersion by infinitesimal Torelli: contraction with the holomorphic volume form identifies the relevant tangent map. This standard input is also recorded in [Szendrői, *Some finiteness results for Calabi–Yau threefolds*, §3, p. 695](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf). A constant period therefore makes the local deformation map constant. Passing to the arithmetic quotient causes no problem: its action is properly discontinuous with finite stabilizers, so a local lift of a connected constant-period locus is constant. The isomorphism class is locally constant on the fiber and hence constant on each connected component. Connectedness for a finite-type complex algebraic variety agrees with connectedness of its analytification.

The numbers of geometric connected components of the fibers of a fixed finite-type morphism \(f:S\to P\) are uniformly bounded. One way to see the required uniformity is [Stacks Project, Lemma 37.28.5 and Lemma 37.28.6](https://stacks.math.columbia.edu/tag/055I): the number is constant on a dense open part of each irreducible base, and Noetherian induction gives a finite stratification. Each value is finite. Let \(N_j\) be a bound for the family \(\mathcal X_j/S_j\). Then \(N_{\mathcal T}=\sum_jN_j\) proves (1).

Finally, smooth birational Calabi–Yau threefolds have isomorphic polarized integral third cohomology under flops. This is the input to Szendrői's Corollary 4.4. Applying (1) to that common Hodge structure proves the last assertion. ∎

## Volume-dependent consequence

For an individual threefold put

\[
\eta(X)=\min\{L^3:L\text{ is an integral nef and big line bundle on }X\}.
\]

The minimum exists in the positive integers. By [Martinelli–Schreieder–Tasin, Corollary 10](https://www.pure.ed.ac.uk/ws/portalfiles/portal/77051018/1610.08932.pd.pdf), the collection \(\{X\in\mathcal C:\eta(X)\le V\}\) is bounded for each fixed \(V\). The theorem therefore gives a function \(N(V)<\infty\), independent of any starting threefold, such that

\[
\#\{Y\text{ smooth and birational to }X:\eta(Y)\le V\}/\simeq
\le N(V)
\tag{2}
\]

for every \(X\in\mathcal C\). No effective value or growth estimate for \(N(V)\) is supplied.

Combining this with [bounded alternating closure](general-model-realization.md), a threefold with finitely many smooth models has a uniform bound on the number of models of **every** member of its full deformation/birational closure. The number itself need not be constant. The argument is: the closure is bounded, and then (1) supplies one bound for all its birational orbits.

This gives no universal model count without a universal volume or boundedness input. In particular, letting \(V\) increase in (2) does not prove that an entire orbit is finite.

## A birationally invariant volume

Define

\[
\beta(X)=\min\{\operatorname{vol}_X(D):D\text{ integral, big and movable}\}.
\tag{3}
\]

Here movable means that the numerical class lies in the closed movable cone; bigness is imposed separately. Directed flops make such a divisor nef on a smooth model, preserving its section ring and volume. Hence every value in (3) is a positive integer. Ample divisors make the set nonempty. Moreover,

\[
\beta(X)=\min_{Y\dashrightarrow X}\eta(Y),
\tag{4}
\]

where \(Y\) ranges over smooth projective birational models. Both sides are unchanged by replacing \(X\) with any such model. In contrast, \(\eta(X)\) generally depends on the model.

**Lemma.** A uniform bound \(\beta(X)\le V\) for a collection is equivalent to the existence of an algebraically bounded collection of smooth strict threefolds meeting all of its birational classes.

**Proof.** Given the bound, choose a minimizing divisor and its smooth nef model. Those models are bounded by Martinelli–Schreieder–Tasin. Conversely, a bounded collection has uniformly bounded ample volume after finite stratification and choice of relative ample line bundles. Its members bound \(\beta\) on every birational class that it meets. ∎

The lemma deliberately requires bounded **smooth strict representatives**. It does not silently replace this by a bounding family of arbitrary singular varieties and assume that taking smooth minimal models is a bounded operation.

## Exact separation of the global target

**Theorem.** The original unrestricted deformation-finiteness proposition is equivalent to the conjunction of the following two statements:

1. There exists \(V\) such that \(\beta(X)\le V\) for every \(X\in\mathcal C\).
2. Every fixed \(X\in\mathcal C\) has finitely many smooth projective birational models up to ordinary isomorphism.

**Proof.** If the target holds, the [direct class-boundedness lemma](general-birational-counterexample.md#proof-of-the-birational-criterion) bounds the whole collection \(\mathcal C\), so statement 1 follows. The same note's finite-fiber theorem within each birational class then gives statement 2.

Conversely, statement 1 and the preceding lemma give a bounded collection \(\mathcal F\) meeting every birational class. It meets finitely many deformation classes; choose representatives \(F_1,\ldots,F_s\). Statement 2 and the [general model realization theorem](general-model-realization.md) imply that every full alternating closure \(C(F_i)\) has finitely many deformation classes and is bounded. Every \(X\in\mathcal C\) is birational to a member of \(\mathcal F\), so belongs to some \(C(F_i)\). Their finite union proves the target. ∎

Statement 1 can hold identically on one birational orbit even if that orbit has infinitely many distinct models; \(\beta\) is a birational invariant. It therefore cannot substitute for statement 2. Statement 2 alone controls no list of birational classes and cannot substitute for statement 1. In Picard number one there is only one smooth birational model, and \(\beta\) is the primitive ample cube. That sector still isolates the first task.

The [new Chern descent criterion](general-flop-cohomology-bound.md) gives a sufficient condition for statement 2 at a seed. Neither that criterion nor the period-count theorem bounds \(\beta\) over the unrestricted class. The accepted semiampleness theorem likewise supplies no volume bound in (3).

## Scope of the recent constructibility result

The primary-source search also located [Serebrennikov, *Constructibility aspects of the cone conjecture*, arXiv:2604.27303v1](https://arxiv.org/html/2604.27303v1). Its Theorem B assumes bounded polarizations before concluding fixed-birational-class finiteness, and Theorem C concerns constructibility inside a given finite-type family. These results do not remove either missing global input above. The new uniform bound (1) is derived from period-map algebraicity and local Torelli, rather than inferred from constructibility of each separate isomorphism locus.
