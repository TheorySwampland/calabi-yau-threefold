# Source record

## Authority

The [input record](input/README.md) governs the source hierarchy. The [Atlas problem](input/56-calabi-yau-threefold-deformation-finiteness.md), pinned to `56822bf8fe13e9d92d914d7c75507fa7cf489705`, fixes the class, quantifiers, and exact smooth projective deformation relation.

The three supplied OpenAI manuscripts are copied at `1581d4cbdd69a0faf34b2089614fe2a814316a6a` and may be adopted under their original hypotheses:

| Manuscript | Use in this batch |
| --- | --- |
| [Numerical Semiampleness of Nef Adjoint Divisors](input/openai/numerical-semiampleness/main.tex), 2026-10-03 | Theorem `thm:main` and Corollary `cor:cy` for rational nef divisors; the actual jet construction is explored for possible quantitative reuse. |
| [Log abundance in characteristic zero](input/openai/log-abundance/main.tex), 2026-09-24 | Rational log abundance on geometric generic minimal models. |
| [Minimal models and Mori fibre spaces for generalized log canonical Q-pairs](input/openai/generalized-lc-minimal-models/main.tex), 2026-09-24 | A terminating choice for the ordinary zero-boundary, zero-nef-part case on geometric generic fibers; no termination assertion for every real directed program is added. |

No additional OpenAI manuscript is granted this authority in the current batch. No source theorem is strengthened by silently dropping rationality, effectivity, nefness, or finite NQC presentation.

## Retained research input

The old unit is referenced at `8fd695b4692cba500887221f9a827c61d0c0cb93`. Its [status](../calabi-yau-threefold-deformation-finiteness/status.md) records unresolved general finiteness and the withdrawn unrestricted negative-prime shortcut. The present batch does not depend on the disputed universal type-III Chern bound or on consequences withdrawn with it.

The cache attempt is referenced at `3849a09b2b61bb6bf30c028093dedc8b27f6e213`, and was read through `git show` at that commit in the local read-only cache. Its [entry](https://github.com/ACACIA0047/research-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/ATTEMPT.md) supplies these retained conclusions:

* [The nef-big spectrum](https://github.com/ACACIA0047/research-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/deformation-nef-spectrum.md), Theorems A and B: deformation invariance of \((L^3,c_2L,\operatorname{div}c_1L)\), and equivalence of the uniform minimum-cube bound with exact deformation finiteness and boundedness.
* [The source presentation](https://github.com/ACACIA0047/research-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/tangent-source-birational.md): birational boundedness only for the actual common-point ideal-kernel sources with supplied bounded parameter volume. No universal kernel existence or bound on every smooth completion is included.

These remain research deductions awaiting independent review. The new spectral formula and its quantitative comparison with \(\eta\) are proved directly; their deformation invariance uses the retained spectrum theorem. The new generic-model construction applies to any birationally bounded collection; its application to the inherited sources uses the retained presentation theorem. The new real-nef equivalence and finite-cover estimates do not require the old disputed contraction claims.

## Additional primary source

Exact theorem locations and links are recorded in the individual proof notes. The principal additional inputs are:

| Source | Use |
| --- | --- |
| Fujino, *Effective base point free theorem for log canonical pairs—Kollár type theorem*, 2008-11-30, Theorem 1.1 and Remark 1.2 | One absolute free multiple of every integral nef-big line bundle; [numerical twist](work/numerical-twist.md). |
| Han–Liu, *On Numerical Nonvanishing for Generalized Log Canonical Pairs*, Documenta Mathematica 25 (2020), Proposition 2.6 | Finite rational nef decomposition of an NQC generalized adjoint; [real nef boundary](work/real-nef-boundary.md). |
| Siu, invariance of plurigenera; Kawamata, *Flops connect minimal models*, Theorem 1 | Geometric generic-fiber construction and codimension-one comparison; [birational upgrade](work/birational-upgrade.md). |
| Hashimoto–Kanazawa, arXiv:1409.7601v3, Theorem 6.4 | The known finite classification of the infinite-fundamental-group sector; [finite-cover descent](work/finite-cover-descent.md). |
| Prokhorov–Shramov, arXiv:1307.1784v4, Theorem 1.8 and §9 | The finite-group mechanism, made uniform over a bounded family in the cover note. |
| Martinelli–Schreieder–Tasin, Corollary 10 | Boundedness from a bounded integral nef-big volume. |
| Fan, arXiv:1704.06957v2, Theorem 3.1 and Remark 4.3 | The separate ample categorical-entropy interpretation; not required for the numerical determinant theorem. |
| Borisov–Căldăraru, arXiv:math/0608404v3, Theorem 0.3 and §0.5; Chen–Yang–Yui, arXiv:math/0605675v3, §2 Example 2 | The actual Pfaffian–Grassmannian obstruction to derived-invariant geometric selection and universal positive-twist quasi-unipotence. |

The source searches support these specific statements. They are not presented as a new exhaustive literature certification of the unrestricted problem's open status.

## Verification boundary

New proofs carry their own hypotheses and distinguish deductions from retained inputs. Exact algebra checks support polynomial signs and the stated explicit models; they do not certify the general geometric arguments. No new independent review task was used. The [status](status.md) reports the strongest current conclusions and the missing universal step.
