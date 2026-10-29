# A smaller adjoint frontier and new source operations

Date: 2026-10-28. Batch baseline: f74f431. **The unrestricted uniform Hodge bound remains unresolved.** The new global reduction leaves a normalized nef cube of one, or a non-effective nef divisor with cube between two and twenty-six. Further results control additional source-Chern sectors, every fixed-generator divisorial defect, and the full cost of certain actual contractions. All new deductions await separate mathematical review.

The official weekly quota reached 99% used, about 1% remaining, at 2026-10-29T01:52:27.494380Z. Owner requested completion of this natural batch followed by a pause and an all-agent check. No new research branch is opened; the goal pause remains a root action after final completion.

## Target and record

The target is one absolute bound for $s(X)=h^{1,1}(X)+h^{2,1}(X)$ on every smooth connected complex projective threefold with trivial canonical bundle and $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$. No polarization, fibration or degree bound is an input. No unbounded-Hodge family has been constructed.

[ENTRY.md](../ENTRY.md) and [input authority](../input/README.md) govern the work. The [current synthesis](../work/quota-frontier-route.md) contains the precise statements and fifteen-note manifest; [continuation.md](../work/continuation.md) records the stopping condition and remaining frontier. The preceding [residual-source batch](../work/residual-source-route.md) is committed at f74f431 and retains its earlier conclusions.

## The large-cube adjoint branch is closed

For the attained invariant
$$
\beta(X)=\min_{T,M}\operatorname{vol}_T(K_T+M),
$$
where $T$ is smooth projective birational to $X$ and $M$ is integral nef-big, choose a minimizer with smallest $M^3$.

[The pencil-wall theorem](../work/polarized-adjoint-wall.md) produces a point with Seshadri constant at least one whenever the earlier large-cube, low-degree pencil branch occurs. Its blowup replaces $M$ by $\pi^*M-E$, preserving the complete adjoint ring and lowering the nef cube. This proves $M^3\le26$ without requiring a nef subtraction by the pencil.

[The effectivity theorem](../work/small-nef-adjoint-volume.md) produces the same point from any effective nef-big divisor, including a unique, reducible or nonreduced representative. The final normalized frontier is therefore
$$
\boxed{M^3=1
\quad\text{or}\quad
2\le M^3\le26,\qquad H^0(T,M)=0.}
$$
At cube one the blowup has zero cube and cannot be used as a big competitor.

Small $M^3$ alone has not supplied a bound for $\beta$. Its canonical contribution remains open; no unbounded family at bounded nef cube is claimed. Bounded $\beta$ would still imply the desired source Hodge bound.

If a global minimizer is actually presented as a simultaneous distinct-point blowup of a smooth Calabi–Yau model, [the new contraction](../work/minimal-point-adjoint-geometry.md) removes all weights at most two and produces an admissible pair with the same complete adjoint ring. In that supplied scope,
$$
\beta(X)=\mu_{\rm adj}(X).
$$
The presentation itself is not universal, and the low-weight count and retained high-weight charge remain.

## Source-Chern control extends beyond the nodal core

For any actual smooth point/curve blowup tower, [canonical-discrepancy weighting](../work/source-chern-transfer.md)
$$
L\sim_{\mathbf Q}\pi^*H-\lambda K_T^\Omega,\qquad\lambda\ge0,
$$
with both final $L,L-K_T^\Omega$ integral nef-big, gives the exact comparison
$$
c_2(T)L=c_2(X)H+\sum_{\text{curve steps}}H_{i-1}C_i
\ge c_2(X)H.
$$
Intersecting and infinitely near centres are allowed. The full canonical divisor pairs to zero with $c_2(T)$; its individual components need not do so.

With the actual small terminal Gorenstein ample trace required by the carrier theorem, $\nu=L^3$ gives
$$
\boxed{s(X)\le4\,834\,228\,288\,\nu+93\,888-2r_L.}
$$
Other weights can have a genuinely negative Chern correction even when both final nef conditions hold, so this is not a universal sign theorem.

A separate [rational-leaf extension](../work/exceptional-chern-geometry.md) allows arbitrary positive leaf weights, including maxima, on the specified nodal all-crossing core. Each leaf is smooth rational, avoids the old planes, and meets exactly one core curve once; leaves are mutually disjoint. Its actual exceptional-surface budget gives
$$
c_2(X)H\le(37/3)\nu+36,
$$
and the same trace scope gives
$$
\boxed{s(X)\le4\,834\,228\,304\,\nu+93\,888-2r_L.}
$$
No bound for $\nu$ is produced. More general attachments and arbitrary weights remain separate.

## Every surface defect forces linear generator growth

In the retained smooth Picard-one minimum scope, [the new module theorem](../work/growing-generator-geometry.md) treats every generic surface-defect rank and every inverse prime class. If $r=h^0(H)$ and $g$ is the primitive quadratic-generator count, any projective normalization surface defect forces
$$
\boxed{r\le8g-5,\qquad2H^3+c_2(X)H\le96g-60.}
$$
It no longer assumes a primitive inverse divisor or a supplied parameter curve.

Thus $r>8g-5$ makes the first image normal in codimension one, and $g\le15$ is surface-free in the retained $r\ge122$ range. At fixed $g$, the divisorial sector has
$$
s(X)\le288g-179,
$$
with the separate infinite-fundamental-group alternative bounded by $42$. No upper bound for $g$, $S_2$ property or control of curve, point and vertex defects follows.

In the one-generator smooth elliptic line-conductor sector, [an actual smooth double-cover ambient](../work/primitive-quadratic-normal-bundle.md) now contains the unchanged source. Its twisted normal bundle has top tautological intersection $-18H^3-c_3(X)$. When this is negative, it produces a negative quotient curve outside the conductor. No degree bound or useful field/model operation has yet been extracted from that curve.

## Actual contraction costs are now bounded in two sectors

For the supplied clean cubic-contact contraction $X\to Y$ with exceptional prime $D$, [the complete comparison](../work/collision-minimalization.md) gives
$$
\boxed{s(X)\le\rho(Y)+ih^{2,1}(Y)+9,}
$$
including class-group defect at most eight. The cost improves to two outside the rational Du Val del Pezzo point case. Geometric irregularity is retained even when the singular surface has arithmetic irregularity zero.

In the elliptic-contact point case with rational resolution, the raw discriminant has degree at most $216$ and the actual nonminimal Weierstrass correction has degree at most $18$. A smoothing of the same $Y$, when supplied, gives $s(X)\le s(X_\eta)+9$. The endpoint, existence of a smoothing, number of contractions and nonclean defect remain open.

For a primitive source with an actual disjoint smooth del Pezzo point inventory and remote small fibres, [minimal-face selection](../work/primitive-inventory-selection.md) produces the necessary contraction together with its forced node curves. The full-support relation gives a global smoothing for every surface degree at most four, contradicting primitivity. Hence every degree is at least five. With $t$ surface fibres and $u$ remote small fibres,
$$
\rho(X)-\rho(Z)\le5t+u,\qquad
\operatorname{def}_{\rm Cl}(Z)\le4t+u.
$$
No uniform bound for $t,u$ or the primitive endpoint is proved.

## Further source and target operations retain explicit hypotheses

[The canonical-support theorem](../work/conductor-canonical-support.md) confines the actual canonical modification to the visible source-volume-form support. In the source-prime-preserving remainder it bounds the entire curve-centred exceptional inventory by $18\Delta+9\Delta^2$. Point-centred divisors retain positive rational weighted costs; their count, the index and target middle cohomology are not controlled.

[The critical polar-cycle theorem](../work/critical-polar-cycle-geometry.md) constructs an actual represented elliptic companion when the full generic quartic tangent is squarefree. If that companion is normal with rational singularities, a directed source program yields either a bounded fibred sector or a crepant divisorial contraction. The remaining ruled residue has base $\mathbf P^1$ and minimal discriminant degree at most twelve. Generic squarefreeness and normal-rational companion geometry are additional hypotheses, and the complete higher-centre trace remains.

[One nef quartic Frobenius root](../work/quartic-target-selection.md) on an exact smooth rational target now produces a compatible Hirzebruch target through only polarization-null contractions. The original coefficient vanishes, giving an original-field quadratic intermediate and $H^3<256^4$ in the retained jet scope. Root nefness, exact smooth-target production from a singular image, and positive intrinsic fixed part remain open.

[The universal-curve operation](../work/universal-curve-contraction.md), with its [intrinsic proof](../work/universal-curve-germ.md), produces a projective equivariant blowdown of a disjoint universally exceptional unbalanced ruled orbit with a nonnegative larger normal summand. All four source maps, the complete canonical moving volume bound and the original source divisor survive. Negative total normal degree is allowed. No uniform bound for the remaining transfer threshold is proved.

[The even-involution construction](../work/finite-target-selection.md) produces a proper field of even degree at most twelve from the supplied smooth very-ample even-index endpoint. Its exact base is sixteen reduced points. It does not produce the initial endpoint, prove a finite morphism from the original source, or bound the new target volume.

## Remaining mathematical frontier

The strongest general reduction is the small-cube, mostly non-effective normalized $\beta$ frontier. Its canonical adjoint volume still needs control. At the same time, growing quadratic-generator count, lower-dimensional conductor defects, point-centred canonical extraction, and the remaining full-trace or quartic target hypotheses have not been uniformly resolved.

The new bounded contraction costs do not yet bound every endpoint or the number of required operations. The optional October middle-Hodge premise remains unadopted and unused. The proposition has neither been proved nor refuted; this focused batch is closing under Owner's requested quota pause.
