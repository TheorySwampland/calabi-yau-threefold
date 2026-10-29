# Focused source frontier

Date: 2026-10-28. Batch baseline: f74f431. **The unrestricted Hodge-bound proposition remains unresolved.** This focused batch closes the large-nef-cube branch of the polarized-adjoint minimum, strengthens its effectivity restriction, extends direct source-Chern transfer, and produces further source contractions and field operations with their exact remaining hypotheses. All new deductions await separate mathematical review.

The official quota monitor reached 99% weekly use, about 1% remaining, at 2026-10-29T01:52:27.494380Z and exited successfully. Owner requested that this natural batch be finished, followed by a goal pause and an all-agent check. No new research branch is opened. The pause is a root action after final batch completion; it is not claimed already applied here.

[ENTRY.md](../ENTRY.md) and the [input authority](../input/README.md) govern the work. The target remains an absolute bound for $s(X)=h^{1,1}(X)+h^{2,1}(X)$ on all smooth strict projective Calabi–Yau threefolds. A bounded volume minimum is a sufficient route, not a replacement target. [residual-source-route.md](residual-source-route.md) preserves the preceding seventeen-note batch, including the attained invariant and all earlier source scopes.

## The normalized adjoint minimum has bounded nef cube

Retain
$$
\beta(X)=\min_{\substack{T\text{ smooth projective birational to }X\\
M\text{ integral nef-big}}}\operatorname{vol}_T(K_T+M),
$$
and minimize $a=M^3$ among its actual minimizers. The adjoint need not be nef. The [point-production theorem](polarized-adjoint-wall.md) closes the preceding alternative of $a\ge27$ with a moving prime-surface pencil of degree $1\le d=M^2S\le3$.

The new argument does not require $M-S$ to be nef. Telescoping the actual restriction sequences gives
$$
\operatorname{vol}(M-S)\ge a-3d.
$$
When $a>3d$, choose an effective rational $D\equiv M-S$ and then a prime pencil member outside its support. On a resolution of that surface, the integral nef-big restriction has Seshadri constant at least one at a suitable smooth point. Curves not contained in the surface are controlled by the actual effective residual. Thus the ambient threefold has a point $x$ with $\epsilon(M;x)\ge1$.

The point blowup with $M'=\pi^*M-E$ is nef-big for $a>1$ and preserves the complete adjoint ring:
$$
K_{T'}+M'=\pi^*(K_T+M)+E,\qquad
R(T',K_{T'}+M')=R(T,K_T+M).
$$
It lowers the secondary cube by one, contradicting its normalization. Therefore
$$
\boxed{1\le M^3\le26.}
$$

The [effectivity theorem](small-nef-adjoint-volume.md) goes further. Any effective integral nef-big divisor on a smooth projective threefold has such an ambient point. Choose a prime component with positive $M^2$-degree in an actual effective representative; the surface estimate controls curves inside it, and its multiplicity together with the effective remainder controls every other curve through the chosen point. Reducible, nonreduced and uniquely effective divisors are included.

The same neutral point operation consequently gives the final normalized frontier
$$
\boxed{M^3=1\quad\text{or}\quad
2\le M^3\le26,\qquad H^0(T,M)=0.}
$$
The earlier bound $h^0(M)\le1$ is superseded in the $a>1$ branch. For $a=1$, the point operation has cube zero and is not a big competitor.

Small $M^3$ alone has not supplied a bound for $\beta$. Its canonical contribution remains the open parameter. No family proving unbounded $\beta$ at bounded nef cube is constructed, and no general equality with $\mu_{\rm adj}$ is inferred.

## A point presentation gives an exact admissible repair

The [point-presentation operation](minimal-point-adjoint-geometry.md) starts with a simultaneous blowup of distinct points of a smooth Calabi–Yau model and an actual nef-big divisor
$$
M=\pi^*H-\sum_i s_iE_i,\qquad s_i\in\mathbf Z_{\ge0}.
$$
Contract precisely the planes with $s_i\le2$. The produced smooth model has
$$
M_0=\pi_0^*H-\sum_{s_i\ge3}s_iE_i^0,\qquad
L_0=M_0+K_{T_0},
$$
and both $M_0,L_0$ are integral nef-big. The exact identity
$$
K_T+M=f^*L_0+\sum_{s_i\le2}(2-s_i)E_i
$$
preserves the complete adjoint ring, so the original adjoint volume equals the positive integer $L_0^3$.

Thus every such point-presented polarized-adjoint value is an actual admissible objective. If a global $\beta$-minimizer has this presentation, then
$$
\boxed{\beta(X)=\mu_{\rm adj}(X).}
$$
The presentation has not been produced for every minimizer, and a point presentation minimizing only the older invariant need not minimize $\beta$.

The secondary cube increases by $N_1+8N_2$ after the contraction, and the repaired objective retains
$$
\operatorname{vol}(K_T+M)
=a+N_1+8N_2+
\sum_{s_i\ge3}\bigl(s_i^3-(s_i-2)^3\bigr).
$$
Neither the counts nor the high-weight charge is bounded by the small secondary cube in the current argument. The existing direct Hodge consequence additionally requires the actual small terminal Gorenstein ample trace.

## Canonical weighting controls arbitrary smooth blowup towers

The [source-Chern theorem](source-chern-transfer.md) permits arbitrary actual smooth point and curve blowup towers, including overlapping and infinitely near centres. It requires the final weighting
$$
L\sim_{\mathbf Q}\pi^*H-\lambda K_T^\Omega,\qquad\lambda\ge0,
$$
and both $L$ and $L-K_T^\Omega$ integral nef-big. The full discrepancy divisor is used, not its reduced support; intermediate moving divisors need not be nef.

With $H_i$ the actual source pullback at each stage,
$$
\boxed{c_2(T)L=c_2(X)H+
\sum_{\text{curve steps}}H_{i-1}C_i\ge c_2(X)H.}
$$
The pullback formula pays each curve degree, and the entire canonical term cancels because $c_2(T)K_T=0$. If all centres map to source points, the sum is zero regardless of tower depth.

Writing $\nu=L^3$, the existing admissible estimate gives $c_2(X)H\le12\nu+36$. With the same actual small terminal Gorenstein ample trace as the general carrier theorem,
$$
\boxed{s(X)\le4\,834\,228\,288\,\nu+93\,888-2r_L.}
$$
No general presentation of a minimizer by this weighting is asserted.

The weighting is substantive. An actual point blowup followed by a line in its exceptional plane gives, for other weights, a Chern correction $a-2b$. The choice $a=b>0$ is realized with both final nef-big conditions and has negative correction. It is a varying-polarization construction, not an unbounded-Hodge family or a statement about a minimizing trace. It rules out treating the general correction as automatically nonnegative.

## Arbitrarily weighted rational leaves have their own Chern budget

The [leaf theorem](exceptional-chern-geometry.md) extends the frozen unequal-weight nodal all-crossing core by any number of mutually disjoint smooth rational curves. Each new curve avoids the old planes, meets exactly one core curve once transversely, and creates no triple point. The final two nef-big conditions remain explicit. Leaf weights can be arbitrary positive integers, including strict maxima.

The negative allocation of a lower-weight leaf is paid by the intersection of the actual final nef pair on its own exceptional surface. With $\delta=L^3-(L-K_Y)^3$,
$$
\boxed{c_2(X)H\le c_2(Y)L+\delta/3
\le(37/3)\nu+36.}
$$
The unchanged small-trace carrier consequently gives
$$
\boxed{s(X)\le4\,834\,228\,304\,\nu+93\,888-2r_L.}
$$
Its exact middle-intersection-cohomology decomposition keeps every core genus. Rational leaves contribute no extra $H^1$, including when their exceptional surfaces collapse.

This is a Chern and Hodge extension, not a new canonical-gap constant. Nonleaf attachments, intersecting leaves, triple or nonnodal intersections and unrestricted infinitely near weights remain outside this calculation.

## Every surface defect forces linear generator growth

The [actual-module theorem](growing-generator-geometry.md) retains the smooth strict Picard-one source with ample free primitive minimum, $V\ge730$, $0\le c=c_2H\le2V$, and the actual normalization module. Let
$$
r=h^0(H),\qquad g=\dim Q_2.
$$
If the projective normalization defect has any surface component, then, outside the inherited infinite-fundamental-group Hodge-$42$ alternative,
$$
\boxed{r\le8g-5,\qquad2V+c\le96g-60.}
$$
No primitive inverse divisor, generic rank-one defect, or parameter curve is assumed.

For generic defect rank at least two, independent actual quadratic generators give direct copies of the true restriction space inside $Q_3$, yielding $r\le4g-2$. For rank one, their actual ratios automatically produce a nonconstant parameter and the true $W+tW$ budget. The fractional-pencil construction treats every inverse prime $D\equiv aH$: it gives $r\le8g-5$ for $a=1$, $r\le4g-2$ for $a=2$, and $r\le4g-3$ for $a\ge3$.

Consequently $r>8g-5$ makes the first image normal in codimension one; every $g\le15$ is surface-free in the retained $r\ge122$ range. In the divisorial sector the exact Hodge consequence is
$$
\boxed{s(X)\le288g-179,}
$$
with the maximum with $42$ when including the separate infinite-fundamental-group case.

No upper bound for $g$ is proved. A source sequence with a surface defect and growing $r$ must have $g\ge(r+5)/8$. Curve, point and affine-vertex defects remain; normality in codimension one does not imply $S_2$ or normality of the complete first image.

## The one-generator smooth conductor has a controlled ambient construction

The [weighted-normal construction](primitive-quadratic-normal-bundle.md) keeps the exact one-quadratic-generator ring, line conductor and smooth elliptic full inverse curve $D$. Actual elimination makes the first-image ideal generated through degree four. A general quartic representative defines a smooth double-cover ambient
$$
Z_F=\{q^2=F\}\subset\mathbf P(1^r,2)
$$
containing the unchanged source.

For $\mathcal E=N_{X/Z_F}(-H)$, $c=c_2(X)H$ and $e=c_3(X)$, the calculation gives
$$
c_1(\mathcal E)=2H,\quad
c_2(\mathcal E)=8H^2-c_2(X),\quad
c_3(\mathcal E)=6H^3-4Hc_2(X)-c_3(X),
$$
and the top tautological intersection is $-18V-e$. Therefore $e>-18V$ forces nonnefness. On the retained sublinear-Hodge source scope this applies eventually at high volume.

The actual restriction $\mathcal E|_D$ is generated. A negative quotient curve consequently lies over a source curve outside $D$. Its degree is not bounded here; no proper field, contraction or smaller admissible class is obtained. Singular or nonreduced conductor and point/vertex defects are not included.

The separate positive-adjoint attempt produced no new note. Its retained limitation is that a positive complete canonical adjoint on the produced birational target keeps the original function field and every source prime already retained by the projection. Multiplication by the canonical section retains the old section ratios, while its source divisor trace is a positive multiple $maH$. Thus that operation alone neither selects a proper subfield nor changes the source class in the required way. A quadratic algebra extending the source field is not a subfield of it.

## The canonical modification has bounded curve-centred support

The [canonical-support theorem](conductor-canonical-support.md) keeps the actual finite conductor image $Z$, its canonical modification $h:Y\to Z$, and $P=h^*A_Z$. Put
$$
q=P^3>0,\qquad d=K_YP^2\le3\Delta.
$$
The modification is an isomorphism outside the visible support of $K_Z^\Omega$. Separate the full canonical divisor into visible, curve-centred and point-centred components.

For the curve-centred part $F_1=\sum_i a_iE_i$,
$$
\boxed{\sum_i a_i\deg_{A_Z}h(E_i)
\le K_YPF_1\le6d+d^2/q.}
$$
The middle charge is integral. Canonical threefolds are Gorenstein at the relevant codimension-two points, so each actual generic fibre contributes a positive integer, including nonnormal exceptional surfaces and geometric fibre splitting.

In the residual case where the actual source map contracts no genuine source prime, this counts the whole curve-centred exceptional inventory:
$$
\boxed{\#\{E:h(E)\text{ is a curve}\}\le18\Delta+9\Delta^2.}
$$
Source primes with zero volume-form coefficient are not silently counted if that residual condition is absent.

For the ample integral Weil class $N=K_Y+7P$,
$$
0\le N^2K_Y\le91d+21d^2/q+d^3/q^2.
$$
The point-centred terms retain their positive rational squared degrees. No uniform positive lower bound for those degrees, point-divisor count, Cartier index or target middle intersection cohomology is proved. The polarization still has volume $V-\delta$; no global minimum descent follows.

## Clean contact has uniformly bounded full source cost

The [clean-contact comparison](collision-minimalization.md) uses the preceding actual cubic-contact contraction $f:X\to Y$ with exceptional locus exactly the normal prime $D$. Its hypotheses remain: ample half-branch class, a smooth projective generically ordinary quadruple curve, smoothness of $D$ along the entire curve, and restricted section divisor locally exactly $2C$.

For a smooth resolution of $D$, put $q_D=q_{\rm geom}(D)$ and $r=\rho(X)-\rho(Y)$. The whole source satisfies
$$
\boxed{h^{1,1}(X)=\rho(Y)+r,\qquad
h^{2,1}(X)=ih^{2,1}(Y)+q_D,\qquad r+q_D\le9.}
$$
The exact class-group cost is $\operatorname{def}_{\rm Cl}(Y)=r-1\le8$. Outside the rational Du Val del Pezzo point case the total cost is at most two, and $q_D=1$ forces exact cost two. Arithmetic $q(D)=0$ is not substituted for geometric irregularity one.

In the elliptic-contact point case with rational resolution,
$$
1\le C^2=K_D^2\le9,\qquad
\deg\Delta\le216,\qquad\deg Z_{\rm nm}\le18.
$$
These are raw collision bounds in that particular sector. No universal raw bound outside it is inferred, although the full source comparison constant remains nine throughout the clean scope.

If the same actual $Y$ has an actual canonical Calabi–Yau smoothing to $X_\eta$, the retained central comparison gives $s(X)\le s(X_\eta)+9$. It does not produce that smoothing or bound the endpoint or number of contractions. Nonclean jet defects, nonample half-branch classes and the full higher-centre trace remain.

## A critical polar cycle has an actual elliptic companion

The [critical-companion theorem](critical-polar-cycle-geometry.md) begins with the lc moving-polar boundary and a surviving critical identity-cycle valuation with smooth curve centre. Its exact values force one simple cancelled branch component, order one for $s$, and total full-branch multiplicity four.

If the full generic quartic tangent is squarefree, the residue is an elliptic surface with section over that curve. The unique residue-degree-two cubic normalization prime is a represented source divisor $P$, birational to that surface. The full trace is still
$$
T_D=P+T_D^{\rm higher}.
$$

Under the additional actual hypothesis that $P$ is normal with rational singularities, its restriction-ring growth proves it is not big. If its Kodaira dimension is zero or one, a directed source program produces a smooth Calabi–Yau flop model with a nontrivial fibration, giving the inherited bounded source sector. In negative Kodaira dimension it produces smooth flops followed by a projective crepant contraction of $P$.

Outside the fibred sector, the residue base is $\mathbf P^1$, its holomorphic Euler characteristic is at most one, and its minimal elliptic discriminant degree is at most twelve. Picard number one excludes this normal-rational companion. Neither generic squarefreeness nor the companion's normal-rational property is inferred from lc alone. Contracting $P$ need not erase $T_D^{\rm higher}$ or the target negative cycle, and raw collision multiplicity is not bounded here.

## A primitive point inventory can select its own smoothable block

The [inventory-selection theorem](primitive-inventory-selection.md) assumes an actual projective crepant contraction whose exceptional locus consists of disjoint smooth del Pezzo whole point fibres and finitely many remote one-dimensional fibres. There are no attached components or curve-centred exceptional surfaces in this sector.

On a primitive source, an actual supporting divisor first selects the purely small part; the inherited transition theorem makes it independent ordinary-node fibres. For a chosen del Pezzo surface, the minimal relative Mori face then produces a projective contraction of that surface together with exactly the forced node subset. The same numerical obstruction gives a full-support relation after collapsing the surface.

A surface of degree at most four therefore gives an actual projective smoothing with lower $b_2$, contradicting primitivity. Degree four uses the explicit partial LCI smoothing, transported node relation, and unobstructed polarized Hilbert germ; it is not folded into a hypersurface theorem. Thus every surface degree is at least five.

If there are $t$ such surfaces and $u$ remote small fibres,
$$
\boxed{\rho(X)-\rho(Z)\le5t+u,\qquad
\operatorname{def}_{\rm Cl}(Z)\le4t+u.}
$$
When this same $Z$ occurs in the actual degeneration to $B$, the direct comparison is $s(X)\le s(B)+5t+u$. No uniform bound for $t$, $u$ or $B$ is proved. This removes a projective isolation assumption in the stated disjoint inventory; it does not control arbitrary exceptional geometry.

The independent general endpoint route completed no further bound. Its preceding same-degeneration inequality and remaining class-group, rational-prime and irregularity costs are unchanged.

## One nef quartic root produces the compatible ruled target

The [quartic target theorem](quartic-target-selection.md) assumes an exact complete degree-four canonical algebra on an actual smooth geometrically rational target, with generated nef-big $L$, irregularity zero upstairs, $p\ge30$, and zero pushed fixed part on that actual target. One of the two actual geometric Frobenius roots is additionally assumed nef.

If both original cross coefficients were nonzero, the nef root would produce a rational ruling with $LF=1$. Every reducible fibre has an $L$-null $(-1)$-curve. Contracting only those curves gives an actual Hirzebruch target while preserving $L$, the complete section frame, the source field and the crepant finite canonical source. The intrinsic trace and isotropic directions identify the resulting zero coefficient with one in the original algebra.

Thus an original-field quadratic intermediate is produced, and the retained jet bound gives $V<256^4$. No weak-del-Pezzo assumption is needed in this theorem. It is a different supplied sector from the preceding weak-del-Pezzo theorem: root nefness remains an input, and intrinsic $P_0=0$ on a singular image does not automatically produce the exact smooth target. Positive $P_0$ remains.

## An unbalanced universal curve orbit admits a projective blowdown

The [global operation](universal-curve-contraction.md) and [intrinsic companion](universal-curve-germ.md) retain a smooth common quartic cover with all four source maps. Assume a disjoint full group orbit is universally exceptional and has
$$
E\simeq\mathbb F_e,\qquad e>0,\qquad
E|_E=-S+bf,\qquad a=e+b\ge0.
$$
These intrinsic data produce a projective equivariant smooth blowdown along rational curves with normal bundle $\mathcal O(a)\oplus\mathcal O(b)$. The unique ruling gives descent of every source map.

For the complete nef canonical moving divisor, with $w=Mf$ and $d=M_UC$, its actual negative section gives
$$
d\ge wa\ge0.
$$
Thus the unscaled pushforward is nef even when $a+b<0$. A finite-base or generation hypothesis is unnecessary. The exact increase satisfies
$$
M_U^3-M^3=\sum_E\bigl(3w_E^2d_E-w_E^3(a_E+b_E)\bigr)
\ge\sum_Ew_E^3(a_E+e_E),
$$
while $M_U^3\le m_3^3\operatorname{vol}(\mathscr L)$ remains unchanged. Finite iterations pay a cumulative charge rather than a multiplicative stage factor.

Cartier norm descent and the original pushed source class $D_X$ survive. No uniform lower bound for the remaining compatibility number follows. Overlapping orbits, balanced or positive-genus rulings, both normal summands negative, and singular remaining rays are not covered.

## A supplied even involution yields a bounded-degree proper field

The [finite-field construction](finite-target-selection.md) assumes the original smooth source, a very ample $H$, and a supplied regular small anti-symplectic involution with trivial action on the fixed-point fibres of its linearization. An already supplied smooth even-index cyclic canonical cover with faithful volume character and actual Cartier descent gives these data; its existence is not proved here.

The full anti-invariant subsystem has dimension $r/2-1$ and exact reduced base ideal consisting of sixteen fixed points. Blowing up precisely them makes its moving divisor generated, with cube $V-16$. Its ratios give an actual field contained in the involution-fixed field and proper in the source field, and
$$
\boxed{2\le e\le12,\qquad e\text{ even}\quad(V>432).}
$$
The intermediate inclusion may be equality with the full fixed field. The map is only proved generically finite after the blowup. No finite morphism from the original source, bounded target volume or new Hodge transfer is concluded. Its growing section codimension prevents direct use of a fixed-codimension theorem.

## Frontier after this focused batch

The normalized $\beta$ problem now lies entirely at nef cube one, or at a non-effective nef divisor of cube two through twenty-six. The unresolved quantity is its canonical adjoint volume, not the closed large-cube pencil wall.

At the source level, fixed generator count now controls every divisorial normalization defect, while growing $g$ and lower-dimensional defects remain. New Chern estimates cover canonical-discrepancy weighting and arbitrary rational leaves, but not every possible weighting. The canonical modification's curve-centred inventory is controlled in the residual case; its point-centred inventory still lacks an integral count.

The clean-contact cost is uniformly bounded, and a disjoint primitive inventory has a produced smoothing selector. Their endpoint and multiplicity counts are still required for a general argument. The critical polar and quartic operations retain actual source maps and fields, with the displayed generic, normality, root-nefness or orbit hypotheses; those hypotheses have not been produced universally.

No unrestricted Hodge bound or actual unbounded-Hodge family is obtained. The optional October middle-Hodge premise remains unadopted and unused. This record closes the current natural batch at Owner's quota threshold; further exploration waits for the requested pause and a subsequent Owner instruction.

## Frozen mathematical manifest

| Route | New mathematical path |
| --- | --- |
| Polarized-adjoint normalization | [polarized-adjoint-wall.md](polarized-adjoint-wall.md), [small-nef-adjoint-volume.md](small-nef-adjoint-volume.md) |
| Point-presentation repair | [minimal-point-adjoint-geometry.md](minimal-point-adjoint-geometry.md) |
| Source Chern transfer | [source-chern-transfer.md](source-chern-transfer.md), [exceptional-chern-geometry.md](exceptional-chern-geometry.md) |
| Generator growth and weighted normal geometry | [growing-generator-geometry.md](growing-generator-geometry.md), [primitive-quadratic-normal-bundle.md](primitive-quadratic-normal-bundle.md) |
| Canonical-support inventory | [conductor-canonical-support.md](conductor-canonical-support.md) |
| Cubic contact and critical cycle | [collision-minimalization.md](collision-minimalization.md), [critical-polar-cycle-geometry.md](critical-polar-cycle-geometry.md) |
| Primitive inventory selection | [primitive-inventory-selection.md](primitive-inventory-selection.md) |
| Quartic target selection | [quartic-target-selection.md](quartic-target-selection.md) |
| Universal curve contraction | [universal-curve-contraction.md](universal-curve-contraction.md), [universal-curve-germ.md](universal-curve-germ.md) |
| Supplied even-index field | [finite-target-selection.md](finite-target-selection.md) |

These are fifteen new mathematical paths. With this route, [result.md](../output/result.md), and [continuation.md](continuation.md), the exact scoped batch has eighteen paths. The negative selector permanence mechanism is retained above without a new note; the independent general endpoint route has no new artifact. No old mathematical file is edited.

Root owns the single aggregate structural pass, scoped commit, synchronization, all-agent check and goal pause. Synthesis makes no commit and spawns no children. Structural checks do not certify the new mathematical deductions.
