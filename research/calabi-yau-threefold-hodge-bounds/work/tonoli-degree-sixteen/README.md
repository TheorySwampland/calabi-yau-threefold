# Tonoli degree-sixteen certificate

This directory supports [the cohomology and lifting proof](../tonoli-degree-sixteen-negative-tangent-vanishing.md). The exact arithmetic used Macaulay2 1.26.06 over `ZZ/101`, with construction seed `21016`.

## Reproduction

Run commands from the repository root. The decisive calculation reuses the retained ideal:

```sh
M2 --script research/calabi-yau-threefold-hodge-bounds/work/tonoli-degree-sixteen/normal-minus-one.m2
M2 --script research/calabi-yau-threefold-hodge-bounds/work/tonoli-degree-sixteen/lift.m2
```

The first script recomputes the canonical module from the ideal, including the extra sheaf sections of this non-projectively-normal embedding. It forms a `10799 × 2058` matrix and returns kernel dimension `7`. The recorded successful execution used a 180-CPU-second limit and observed less than 1.3 GiB resident memory. Run one Macaulay2 process at a time.

The second script verifies `rank B = 476`, `rank D = 252`, and `D*B == 0`. It also verifies that the quadratic minors of the bundle map span the full 28-dimensional quadratic space. This script completed in less than one second in the recorded run.

The previously executed construction is retained as `construct.m2`. It regenerates and overwrites `ideal.m2` from the seed and then stops; the unsuccessful full-normal-module computation was removed. Its scalar coefficient extraction is slower than that of `lift.m2`, so reuse the saved ideal for the cohomology phase.

## Artifact

* `ideal.m2`: exact saturated ideal, codimension three and degree sixteen; twenty-two quartic and one quintic minimal generators.
* `psi.m2`: exact bundle map, regenerated from the same seed by `lift.m2`.
* `normal-minus-one.m2` and `normal-minus-one.log`: successful finite normal-section calculation and its exact output.
* `lift.m2` and `lift.log`: successful rank and surjectivity calculation and its exact output.
* `canonical-presentation.m2`: computed presentation of `Ext^3(S^1/I,S^{-7})` before pruning.
* `canonical-pruned.m2`: presentation after pruning, with one degree-zero generator, two degree-two generators, and thirteen degree-three relations.
* `construct.m2`: the reproducible construction of the saved ideal.

The two canonical presentations are derived caches; the decisive script recomputes the module and does not rely on either cache. No failed untwisted-normal-section script or incomplete log is retained here. The untwisted dimension `79` and the Hodge numbers `(1,31)` are proved by the bundle-cohomology argument in the linked note.

The SHA-256 hashes are:

```text
40e9959391c17f7c395d9ac5828f7b4096b2e057f510c411f054db037fc9733e  ideal.m2
4b702ab9d980e153abf4c86f51876299990dc45d35ec7452a4d36624834d5877  psi.m2
```

These files certify an exact finite-field Hom-space computation and its characteristic-zero lifting conditions. Smoothness of the special fiber and its fundamental group were not computed.
