# Infinite derived partners and the canonical-cover obstruction

Date: 2026-11-01. Status: an application of ordinary source theorems and a deformation-family observation, awaiting independent review. No infinite family in the strict CY threefold class is constructed.

## Result

The known three-dimensional counterexample to finiteness of Fourier–Mukai partners does not yield infinitely many smooth deformation classes, and it cannot be repaired by a proper generically finite Calabi–Yau cover.

More precisely, let \(X_{\mathbf p}=\operatorname{Bl}_{p_1,\ldots,p_8}\mathbf P^3\) be the varieties in [Lesieutre, *Derived-equivalent rational threefolds*, arXiv:1311.0056v1](https://arxiv.org/pdf/1311.0056v1). His theorem gives infinitely many pairwise nonisomorphic such varieties with equivalent derived categories. The following two conclusions apply to that construction.

* All of its members occur in one smooth projective family over a connected smooth quasi-projective base.
* No member in the stated very-general configuration sector is the target of a proper generically finite surjective morphism from a normal klt variety \(Y\) with \(K_Y\sim_{\mathbf Q}0\).

The second conclusion includes finite non-Galois covers and covers with canonical singularities admitting crepant resolutions. It does not exclude arbitrary rational maps.

## One deformation family already contains the infinite orbit

Put

\[
B=(\mathbf P^3)^8\setminus\bigcup_{i<j}\{p_i=p_j\}.
\]

This is smooth, irreducible and quasi-projective. On \(\mathbf P^3\times B\), the eight tautological sections are pairwise disjoint smooth relative centres. Blowing up their union gives a smooth projective morphism

\[
\mathcal X\longrightarrow B,
\qquad \mathcal X_{\mathbf p}=X_{\mathbf p}.
\tag{1}
\]

Smoothness follows locally from the relative blowup of a smooth three-dimensional coordinate chart along its zero section. Consequently the infinite Cremona orbit in Lesieutre's theorem lies in one ordinary smooth projective deformation class, even though its isomorphism classes are distinct.

These fibres are rational and do not satisfy the strict CY hypotheses. Equation (1) does not identify objects of the problem by an inadmissible family; it shows why the source's infinite **isomorphism** count is not itself evidence of infinite **deformation** count.

## Descent through a proper generically finite morphism

**Proposition 1.** Let \(Y\) and \(X\) be normal projective varieties over \(\mathbf C\), with \(Y\) klt and \(K_Y\sim_{\mathbf Q}0\). If

\[
f:Y\longrightarrow X
\]

is proper, generically finite and surjective, then there is an effective \(\mathbf Q\)-divisor \(\Gamma\) on \(X\) such that

\[
(X,\Gamma)\text{ is klt},
\qquad K_X+\Gamma\sim_{\mathbf Q}0.
\tag{2}
\]

**Proof.** Apply [Fujino–Gongyo, *On canonical bundle formulae and subadjunctions*, arXiv:1009.3996v1, Lemma 1.1, printed pp. 1–2](https://arxiv.org/pdf/1009.3996v1#page=1), with zero boundary on \(Y\). Their proof in §2, printed pp. 3–4, starts with a divisor \(D\) on the target satisfying \(K_Y\sim_{\mathbf Q}f^*D\) and constructs the effective klt boundary with \(K_X+\Gamma\sim_{\mathbf Q}D\). Take \(D=0\). The lemma allows the stated generically finite proper morphism; neither finiteness nor Galoisness is an added hypothesis. ∎

For this application it would already suffice to obtain numerical triviality in (2). The stronger linear statement follows from the indicated choice in the source proof. Fujino–Gongyo is an ordinary published-source input here, separate from the three specially authorized input manuscripts.

## Application to the rational derived orbit

[Lesieutre, printed p. 2](https://arxiv.org/pdf/1311.0056v1#page=2) records that for eight general points, the quadrics through them form a pencil with an elliptic base curve. He proves that no effective boundary \(\Delta\) with \(K_{X_{\mathbf p}}+\Delta\equiv0\) makes the pair klt: the valuation from blowing up the base curve has log discrepancy zero. His further specialization to a net of quadrics changes this issue, but also leaves the general-configuration mechanism used for the infinite orbit.

**Corollary 2.** No variety in this general-configuration sector admits a proper generically finite surjective morphism from a klt \(\mathbf Q\)-Calabi–Yau variety.

**Proof.** Proposition 1 would provide the klt numerically trivial boundary excluded by the preceding source statement. ∎

Thus cyclic branched covers are not the only excluded repair. Any proper generically finite morphism with a klt \(\mathbf Q\)-trivial source is excluded, including a singular cover that would subsequently admit a crepant smooth CY resolution. The argument does not require an explicit description of its branch divisor.

Properness and the morphism condition matter. A smooth projective CY threefold has a generically finite rational map to \(\mathbf P^3\), by a linear projection of a projective embedding. Composing with the inverse of the blowup map gives a generically finite rational map to \(X_{\mathbf p}\). Resolving that rational map generally introduces positive canonical discrepancies on the source. It therefore does not meet Proposition 1. The conclusion is not a ban on rational domination or on unrelated birational modifications of the target.

## What derived equivalence can change inside the CY class

There are actual derived-equivalent strict CY threefolds in different smooth deformation classes. In [Borisov–Căldăraru, *The Pfaffian–Grassmannian derived equivalence*, Theorem 0.3 and §0.5](https://sites.math.rutgers.edu/~borisov/pubs/pdf/0608404.pdf#page=2), both Picard groups have rank one, and the primitive ample generators have cubes

\[
H_X^3=42,\qquad H_Y^3=14.
\tag{3}
\]

In rank one, \(\eta\) equals this primitive cube. A smooth projective deformation chain within the strict CY class preserves \(b_2=1\) and the integral cubic cup product, so (3) separates the two deformation classes. In particular, \(\eta\) is not a derived invariant. This is a finite pair; no iterative construction producing unbounded primitive cubes follows from the equivalence.

Conversely, derived and birational distinctions can disappear under deformation: [Borisov–Căldăraru–Perry, *Intersections of two Grassmannians in \(\mathbf P^9\)*, arXiv:1707.00534v3](https://arxiv.org/abs/1707.00534v3) gives derived-equivalent, deformation-equivalent, generically nonbirational threefolds. Thus neither birational inequivalence nor a nontrivial Fourier–Mukai partner is a deformation-separation criterion.

The general derived-equivalence count available from [Anel–Toën, as formulated in Stacks Project Theorem 57.18.2](https://stacks.math.columbia.edu/tag/0G0Z), is countability of isomorphism classes of partners, not finiteness of deformation classes. Genus-one torsor constructions remain inside the already retained bounded fibered CY sector. A new counterexample mechanism would have to produce actual strict CY targets with unbounded deformation invariants outside that sector; a positive categorical route still needs geometric bounds on its point-object realizations or ample selectors. Neither is supplied by the results above.
