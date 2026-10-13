# Cubic probes of the remaining scroll attachment

## Result

The second-order obstruction in [flag-resonant-scroll-hull.md](flag-resonant-scroll-hull.md) leaves open cubic interactions of tangent characters. The new calculation tests every character triple that can contribute to one of the nine generic \(qz_0\)-node coefficients, with every assignment of the chosen tangent basis vectors to three independent parameter slots.

There are \(395\) unordered character triples and \(709\) polarized basis probes. Repeated characters produce eleven redundant probes under interchange of their parameter slots, leaving \(698\) distinct symmetric basis monomials. Of the \(709\) probes, \(113\) fail at least one mixed second-order lift. Each of the remaining \(596\) probes admits companions through cubic order with the equation \(qz_0=0\) unchanged.

Only one of those \(596\) cases has a nonzero cubic remainder before adding its cubic companion; that remainder has \(69\) coefficient entries and is removable without changing \(qz_0\). Every other compatible probe needs no cubic companion in the chosen normalization.

This is a complete enumeration of the stated independent-cube probes. It is **not** a universal third-order obstruction theorem. In particular, the calculation does not identify the full ideal of quadratic obstruction polynomials and then allow cancellations between obstructed tangent monomials on a singular deformation base.

## Artin cube

Use the complete \(291\)-dimensional homogeneous tangent space and its \(260\) characters computed in the hull note. The independent degree coordinates are
\[
(u,a,a_3,a_4,a_5,a_6,z_0,z_{18},p).
\]
For each of the nine possible generic node coefficients
\[
u^2,\ ua,\ uc,\ ux,\ a^2,\ ax,\ c^2,\ cx,\ x^2,
\tag{1}
\]
enumerate all unordered support triples whose sum equals the correction character of that coefficient in \(qz_0\).

Choose a basis modulo ambient derivations in each tangent character, using the normalized representatives from the second-order calculation. Their first-order \(qz_0\) equation is zero. Assign three such representatives to independent parameters \(r,s,t\) over
\[
B=\mathbf k[r,s,t]/(r^2,s^2,t^2).
\tag{2}
\]
Even when two tangent characters or basis vectors coincide, the parameter slots in (2) remain separate; this retains the polarized repeated-direction terms.

First solve for every possible quadratic companion of the appropriate character at \(rs,rt,st\). The solve uses the full shared-pair syzygy system and exact rational row reduction. It does not restrict companions to a prescribed family of equation replacements. If possible, normalize each companion to leave \(qz_0\) unchanged. Every pair-liftable probe permits this normalization.

Next substitute the linear terms and chosen pair companions into the full equations and reduce over (2). The only remaining parameter mask is \(rst\). Allow every quadratic equation companion of the total character at that order, again imposing the complete linear syzygy system. In every pair-liftable case, the resulting cubic companion can also leave \(qz_0\) unchanged.

All reductions use actual polynomial normal forms in the scroll fiber, including multi-term central relations. No monomial appearing inside a polynomial relation is independently discarded.

## Count

| Node coefficient | Character triple | Polarized basis probe | Pair obstruction | Lift through cubic order |
|---|---:|---:|---:|---:|
| \(u^2\) | 119 | 197 | 38 | 159 |
| \(ua\) | 68 | 197 | 39 | 158 |
| \(uc\) | 118 | 170 | 2 | 168 |
| \(ux\) | 7 | 17 | 4 | 13 |
| \(a^2\) | 3 | 11 | 8 | 3 |
| \(ax\) | 3 | 14 | 10 | 4 |
| \(c^2\) | 68 | 71 | 3 | 68 |
| \(cx\) | 7 | 15 | 4 | 11 |
| \(x^2\) | 2 | 17 | 5 | 12 |
| Total | 395 | 709 | 113 | 596 |

Every entry in the last column admits a lift with zero node coefficient. The sole nonzero cubic remainder occurs for the \(u^2\) coefficient and the characters
\[
\deg p-\deg u,\qquad
\alpha=\deg p-\deg z_0,\qquad
\deg u-\deg p.
\tag{3}
\]
In the script's basis order its indices are \((0,0,1)\). Its \(69\) remainder entries lie in the image of the companion system with the \(qz_0\) correction constrained to zero.

The original \(99\) triples summing to \(\alpha\) without containing \(\alpha\) are included in the first row. They give \(162\) basis probes: \(18\) fail a pair lift, while the other \(144\) have identically zero cubic remainder after choosing their pair companions. The already integrated three-parameter family in [flag-resonant-scroll-continuation.md](flag-resonant-scroll-continuation.md) is one example in this sector.

## Scope

For every compatible tested cube, the old standard monomials remain an Artin-flat basis through the displayed order, because all lifted shared-pair relations hold; coprime pairs satisfy the product criterion. The unchanged equation \(qz_0\), together with the unit \(uax\) at the generic point of the attachment, leaves that crossing unsmoothed in the constructed lift.

The result concerns the chosen individual tangent basis triples and their independent parameter cube. It does not follow just by trilinearity that every cubic arc remains unsmoothed: obstruction equations can impose relations between parameter monomials, and a combination of individually obstructed pairs can be allowed on a singular base. A universal cubic claim would require computing and quotienting by those quadratic obstruction polynomials, with all compatible higher corrections. That computation has not been supplied here.

No integral global family emerges from these probes. The geometric restriction in [flag-resonant-double-surface.md](flag-resonant-double-surface.md) supplies a separate explanation for the first-order vanishing. The [exact smoothing of the full coupled local chart](flag-coupled-local-smoothing.md) is a separate positive result whose global compatibility is examined in [flag-resonant-kustin-miller-global.md](flag-resonant-kustin-miller-global.md).

## Reproduction

The script uses the previously generated full-support data and produces a detailed JSON record in the unit's temporary section-ring directory:

~~~sh
uv run python research/calabi-yau-threefold-deformation-finiteness/work/flag-resonant-scroll-cubic-calculation.py
~~~

The first exploratory run tested the \(99\)-triple sector in about \(96\) seconds. The extension to the other cases reused that output and took about \(246\) seconds. The optional `--reuse-alpha-probe` flag performs that reuse when the preliminary record is present. No unchanged earlier flatness or tangent-image certificate was rerun.
