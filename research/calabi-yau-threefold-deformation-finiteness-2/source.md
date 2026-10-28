# Source record

## Authority

The [input record](input/README.md) governs the source hierarchy. The [Atlas problem](input/56-calabi-yau-threefold-deformation-finiteness.md), pinned to `56822bf8fe13e9d92d914d7c75507fa7cf489705`, fixes the class, quantifiers, and exact smooth projective deformation relation.

The three supplied OpenAI manuscripts are copied at `1581d4cbdd69a0faf34b2089614fe2a814316a6a` and may be adopted under their original hypotheses:

| Manuscript | Use through the second batch |
| --- | --- |
| [Numerical Semiampleness of Nef Adjoint Divisors](input/openai/numerical-semiampleness/main.tex), 2026-10-03 | Theorem `thm:main` and Corollary `cor:cy` for rational nef divisors; rational null selectors give fibrations. The actual jet construction is explored for possible quantitative reuse. |
| [Log abundance in characteristic zero](input/openai/log-abundance/main.tex), 2026-09-24 | Rational log abundance on geometric generic minimal models. |
| [Minimal models and Mori fibre spaces for generalized log canonical Q-pairs](input/openai/generalized-lc-minimal-models/main.tex), 2026-09-24 | A terminating choice for the ordinary zero-boundary, zero-nef-part case on geometric generic fibers. No termination assertion for every real directed program is added. |

No additional OpenAI manuscript or external preprint is granted this special authority. No source theorem is strengthened by dropping rationality, effectivity, nefness, finite NQC presentation, a supplied volume bound, or a bounded-source hypothesis. New external inputs are cited at their actual statements and retain their ordinary source status.

## Retained research input

The old unit is referenced at `8fd695b4692cba500887221f9a827c61d0c0cb93`. Its [status](../calabi-yau-threefold-deformation-finiteness/status.md) records unresolved general finiteness and the withdrawn unrestricted negative-prime shortcut. The completed batches here do not depend on the disputed universal type-III Chern bound or consequences withdrawn with it.

The cache attempt is referenced at `3849a09b2b61bb6bf30c028093dedc8b27f6e213`, read through `git show` at that commit in the local read-only cache. Its [entry](https://github.com/ACACIA0047/research-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/ATTEMPT.md) supplies these retained conclusions:

* [The nef-big spectrum](https://github.com/ACACIA0047/research-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/deformation-nef-spectrum.md), Theorems A and B: deformation invariance of \((L^3,c_2L,\operatorname{div}c_1L)\), and equivalence of a uniform minimum-cube bound with exact deformation finiteness and boundedness.
* [The source presentation](https://github.com/ACACIA0047/research-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/tangent-source-birational.md): birational boundedness of actual common-point ideal-kernel sources with supplied bounded parameter volume, the opposite incidence geometry, and its special point-object locus. No universal kernel existence or bound on every smooth completion is included.
* The old unit's pinned [common-point theorem](https://github.com/ACACIA0047/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-curve-kernel-common-point.md), [spherical source constraint](https://github.com/ACACIA0047/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-source-constraint.md), and [relative generator finiteness](https://github.com/ACACIA0047/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-relative-generator-finiteness.md) are retained only within the complete actual-kernel hypotheses used in [source point object](work/source-point-object.md).

These remain research deductions awaiting independent review. The spectral formula and quantitative comparison with \(\eta\) are proved directly; their deformation invariance uses the retained spectrum theorem. The generic-model construction applies to any birationally bounded collection; its application to inherited sources uses the retained presentation theorem. The conditional point-object completion also retains its simultaneous-polarization hypothesis. The new orbit and quotient arguments do not use the withdrawn contraction claims.

## General primary source

Exact theorem locations and uses are recorded in the proof notes. The main inputs through the second batch are:

| Source | Exact use |
| --- | --- |
| Fujino, *Effective base point free theorem for log canonical pairs—Kollár type theorem*, 2008-11-30, Theorem 1.1 and Remark 1.2 | A uniform free multiple of every integral nef-big line bundle; [numerical twist](work/numerical-twist.md) and the bounded-pair construction. |
| Martinelli–Schreieder–Tasin, *On the number and boundedness of log minimal models of general type*, Theorem 6 and Corollary 10 | Theorem 6 bounds the pairs with fixed coefficient set and nef-adjoint volume, supplying controlled ample completions of a given nef-big divisor. Corollary 10 bounds underlying varieties from a bounded integral nef-big cube. These two uses are distinguished in [integral boundary selection](work/integral-boundary-selection.md). |
| Szendrői, arXiv:alg-geom/9708011v3, Theorems 2.2 and 4.2, Corollary 4.5 | Finite-type polarized moduli covers, discrete period fibers, and finite ample-class orbits on a fixed CY3. |
| Bakker–Brunebarbe–Tsimerman, *o-minimal GAGA and a conjecture of Griffiths*, Inventiones Mathematicae 232 (2023), Theorem 1.1 and Corollary 6.1 | Algebraic period-image factorization. The orbit-count deduction uses a common arithmetic symplectic quotient, or a fixed finite level cover, and infinitesimal Torelli to obtain uniformly finite fibers. |
| Borel's finite-subgroup theorem, in Platonov–Rapinchuk, *Algebraic Groups and Number Theory*, Theorem 4.3; also stated in Ohashi, *On the Number of Enriques Quotients of a K3 Surface*, §1 before Lemma 1.4 | Finite conjugacy classes of finite subgroups of the full arithmetic cubic–Chern stabilizer; [quotient numerical data](work/quotient-numerical-data.md). The actual automorphism image is not assumed arithmetic. |
| Oguiso, arXiv:1206.1649; Lazić–Oguiso–Peternell, arXiv:1310.8151v1, Propositions 3.2 and 4.3 | Context for rank-two automorphism finiteness and rank-three factorization. [Equivariant cubic selection](work/equivariant-cubic-selection.md) proves its larger full-stabilizer criteria directly. |
| Han–Liu, Documenta Mathematica 25 (2020), Proposition 2.6 | Finite rational nef decomposition of an NQC generalized adjoint; [real nef boundary](work/real-nef-boundary.md). |
| Siu, invariance of plurigenera; Kawamata, *Flops connect minimal models*, Theorem 1 | Geometric generic-fiber construction and codimension-one comparison; [birational upgrade](work/birational-upgrade.md). |
| Hashimoto–Kanazawa, arXiv:1409.7601v3, Theorem 6.4; Prokhorov–Shramov, arXiv:1307.1784v4, Theorem 1.8 and §9 | Known finite classification of the infinite-fundamental-group sector and the finite-subgroup mechanism made uniform over bounded families in [finite-cover descent](work/finite-cover-descent.md). |
| Cantat–Oguiso, arXiv:1107.5862v3, Theorem 5.1 | Actual realization of the generic Enriques level-two lattice action, used to identify the Pell subsequences with automorphism orbits. |

The quotient argument does not apply Wilson's simply-connected fixed-cubic-and-Chern theorem to nontrivial free quotients. Extending that theorem's hypotheses is a separate question.

## Section and stability source

| Source | Exact use |
| --- | --- |
| Gallego–Purnaprajna, arXiv:alg-geom/9703036v3, Part 2, Corollaries A.1 and A.3 | Uniform very-ampleness and normal generation of \(10H\), and property \(N_2\) for \(20H\); [section extension](work/section-extension.md). |
| Brevik–Nollet, *Moishezon's theorem and degeneration*, Journal of Algebra 544 (2020), Theorem 1 | Picard restriction for a very general divisor in the tensor product of the two supplied very ample bundles. |
| Wahl, arXiv:math/0104172v1, Theorems 1.9 and 2.8, Corollary 3.12 and Remark 3.13; Bangere–Mukherjee, arXiv:2409.03960v3, Lemma 2.4 | Hyperplane-extension and deformation criteria with their actual normal-bundle hypotheses. No construction-family classification is used. |
| Bayer–Macrì–Stellari, arXiv:1410.1585v2, Conjecture 4.1 and Example 4.4 | The uncorrected BMT convention and the primitive-first-Chern stability input for the actual sheaves in [stability selector](work/stability-selector.md). The conjectural inequality is kept separate. |
| Li–Liu–Perry–Zhao, *Generalized Bogomolov–Gieseker inequalities via Frobenius*, arXiv:2610.18595v1, 2026-10-13, Theorem 1.1 and Remark 5.4 | The corrected inequality with its explicit square-root discriminant term. This external preprint is an additional primary source, without the special authority assigned to the three supplied manuscripts. |
| Fan, arXiv:1704.06957v2, Theorem 3.1 and Remark 4.3 | The separate ample categorical-entropy interpretation, not required for the numerical determinant theorem. |
| Borisov–Căldăraru, arXiv:math/0608404v3, Theorem 0.3 and §0.5; Chen–Yang–Yui, arXiv:math/0605675v3, §2 Example 2 | The actual Pfaffian–Grassmannian obstruction to derived-invariant geometric selection and universal positive-twist quasi-unipotence. |

The Hartshorne–Serre curve criterion is derived directly using local duality, vanishing, and ordinary Bogomolov–Gieseker. It does not use BMT. The logarithmic-sheaf bound using the external 2026 preprint retains the correction term; the stronger uncorrected inequality is conditional. Its linear Hodge estimate in terms of \(\eta\) is not used in reverse to bound \(\eta\).

## Verification boundary

New proofs state their hypotheses and distinguish direct deductions, retained research input, standard source theorems, and the external corrected preprint. Focused algebra and source-statement checks do not certify the general geometric arguments. No new independent review task was used, and this record is a synthesis rather than an audit.

The completed second-batch result is summarized in [status](status.md). Expanded third-batch exploration is ongoing under Owner's instruction to use up to 32 concurrent agents and at most three levels including the root. Its unfinished notes are not evidence for the completed results recorded here. The searches support the specific cited statements, not a fresh exhaustive certification of the unrestricted problem's open status.
