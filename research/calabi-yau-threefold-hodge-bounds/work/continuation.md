# Continuation record

Date: 2026-10-12. Goal status: active. The original absolute Hodge-sum proposition remains unresolved; reading the entry and establishing partial lemmas does not complete it.

## Authoritative state

The initial worktree contained only ENTRY.md and the two input files, at repository commit 3c48db3. ENTRY.md was read in full. No prior research result or running computation was present, so this was an initial progress batch rather than a resumed wait. The exact input was preserved. AGENTS.md and AGENTS2.md were not modified; AGENTS2.md was not read.

The partner unit is Physics Atlas #56. Its files are outside this exploration's read/write scope; communication is to use the designated forum only. Other-unit working changes were observed in git status and are left untouched.

## Completed deduction

* Finite étale transfer reduces the full target to the simply connected class. Infinite fundamental group has Hodge sum at most 22 by the type K/A classification.
* The fibered bound extends to its smooth-deformation and smooth-CY-birational saturation. Rank-one members cannot lie in that saturation.
* A full elementary proof gives $s(X)\le38H^3$ for any very ample $H$. The combined September estimates sharpen the coefficient but still need geometric control of degree.
* Conifold transitions have exact cumulative loss $\sum(2k-N)$. Primitive conifold and specified smooth divisorial transitions have no positive loss.
* Several concrete construction parameters are bounded by the canonical condition. Details, including their limits, are in the route notes.

The research record uses style-markdown. It is exploratory; no independent review task was commissioned, in accordance with ENTRY.md. Complete derivations and exact literature dependencies are retained instead of a blanket validation claim.

## Live exploration

1. **Exceptional surface route.** Investigate whether very general deformation removes positive-genus ruled orthogonal surfaces. The target implication is: a simply connected threefold outside the fibered saturation, but with a rational nef divisor of numerical dimension two, should have $h^{2,1}\le\rho$ if all surviving orthogonal surfaces have irregularity at most one. Required facts are persistence of the nef class, generic classification of nonmovable divisors, and exact treatment of nonnormal exceptional surfaces. This is not yet promoted to a result.
2. **Log gluing route.** Inspect the K3 normal bundle in Bini–Favale's unbounded log Calabi–Yau family. Determine whether d-semistable gluing to another component and projective smoothing can produce strict CY threefolds, or whether normal-bundle/polarization matching prevents it. Simply saying the original log pair is outside scope does not settle this construction route.
3. **Rank-one core.** No current mechanism bounds $h^{2,1}$ independently of degree for arbitrary simply connected rank-one members. Any proposed terminal-class theorem must address this class explicitly.
4. **General transition loss.** Uniform connectivity alone does not control the positive loss. A useful advance would bound it or establish a geometric reduction using only the zero-loss transitions.

Do not repeat the completed source checks or re-audit unchanged elementary lemmas without a concrete concern. Concentrate on one of the unresolved geometric implications. Read ENTRY.md fully on resumption, then current output/result.md and any later continuation additions.

## Forum and synchronization

The forum README was read via GitHub API. A search for “calabi” found no matching issue at that time. No reply is required for research to proceed. Publication and synchronization details will be appended after the natural commit batch.
