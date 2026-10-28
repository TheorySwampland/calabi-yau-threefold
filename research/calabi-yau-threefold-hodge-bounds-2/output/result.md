# Hodge boundedness and the remaining residual class

Date: 2026-10-28. Status: **the unrestricted Hodge-bound proposition remains unresolved**. The latest continuation bounds additional irregular-cover, numerical-surface, and dynamic sectors, and gives actual divisor and model constructions. All new deductions await separate mathematical review. No counterexample to the stated proposition has been constructed.

## Target and established reduction

The target is one integer $B$ such that

$$
h^{1,1}(X)+h^{2,1}(X)\le B
$$

for every smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. No polarization, covering degree, fibration, or fundamental-group bound is an input.

[ENTRY.md](../ENTRY.md) and [input/README.md](../input/README.md) govern the research. The three supplied papers are adopted under their original hypotheses without independent audit. Prior research retains its recorded evidence status. The [preceding production record](../work/production-route.md) preserves the earlier completed deductions; the [current residual record](../work/residual-route.md) gives the new route scope.

For $F=\mathbf C(X)$, a finite subfield $K\subset F$ of degree $e$, and its normal closure $L/K$, the source support identities remain

$$
\boxed{\kappa_{\mathrm{exc}}(X/K)=\kappa(X,D_{\mathrm{mix}})
\le\kappa(L)=\kappa(X,B_L).}
$$

Here $D_{\mathrm{mix}}$ is the reduced source divisor sharing restricted valuations with exceptional sheets, and $B_L$ is the reduced branch support of the normalization of the original smooth $X$ in $L$. Finite target saturation attains the intrinsic extraction minimum; changing a target model does not change the field.

| Established sufficient input | Conclusion |
| --- | --- |
| RC target, $e\le M$, and nonbig $D_{\mathrm{mix}}$ | Uniform integral movable-volume and Hodge bound. |
| A finite Galois $L/F$ with $\kappa(L)=1$ or $2$ | Fibred smooth CY flop model, without a degree bound. |
| RC target, $e\le M$, and canonical $\operatorname{Norm}_L(X)$ | Source birational/Hodge bound and bounded closure canonical volume, including general type. |
| Actual nonfibred minimum selector of volume $V\ge730$, with residual $\lambda$ | $V\le160\max\{\lambda,0\}+1624$. |
| Actual rational pencil with generic surface canonical volume $v>0$ | Birational fifth-relative-canonical image of degree at most $750v$ in dimension at most $105v+30$. |

The selector residue is $\lambda=\delta-2q_4(R)-a_L-\gamma_L$, with $\delta=(2V-c_2(X)H)/4$ and the actual nonnegative weighted-adjoint fixed/base corrections. No freeness or projection-degree assumption is required. Bounded normalized volume of a freely selected general-type Galois cover remains equivalent to the stronger condition of birational boundedness, not to the Hodge target itself.

## Irregular ordinary-curve branches give a fibration

[The ordinary-curve theorem](../work/cubic-curve-centre-untwisting.md) reaches noncanonical and even non-log-canonical double covers. Let $L/F$ be connected quadratic, with smooth-model irregularity $q_L>0$ and reduced branch $B$.

Require disjoint smooth connected curves $C_i$ such that $B$ is smooth off their union and, after their blowup, its strict transform $B_1$ is smooth, transverse to the exceptional divisors $E_i$, and $B_1\cap E_i\to C_i$ is finite étale of degree equal to the transverse multiplicity $m_i\ge2$. Under these full ordinary-curve hypotheses:

| Irregularity | Allowed even multiplicity | Critical-centre condition |
| --- | --- | --- |
| $q_L=1$ | Every even $m_i\le4$ | $g(C_i)\le1$ if $m_i=4$ |
| $q_L\ge2$ | Every even $m_i\le2q_L+2$ | $g(C_i)\le1$ if $m_i=2q_L+2$ |

Either row produces a fibred smooth CY flop model of $X$, hence a uniform Hodge bound independent of $q_L$, the number of centres, and all odd multiplicities. Other centre genera need no bound. For cubic normal closures, the inherited $q_L\le2$ gives the concrete thresholds four and six.

The normalized blowup permits Albanese descent. On its complete generic surface, the full allowed pole support consists of disjoint curves of genus at most one and equals the canonical divisor; its intersection matrix is nonpositive. The resulting small pole field produces the source fibration. No individual local flop is assumed projective, no lower-degree RC field is constructed, and degree minimality is unused.

## A bounded elliptic cubic-cover sector

[The elliptic cover-volume theorem](../work/cubic-conductor-production.md) assumes a general-type non-Galois cubic RC normal closure $L$, with $q(L)=1$ and nontrivial $A_3$ action on its Albanese elliptic curve. If $L$ has a Gorenstein terminal minimal model, then

$$
\boxed{\operatorname{vol}(L)\le192,\qquad
\operatorname{vol}(L)/[L:F]\le96.}
$$

The selected-cover criterion therefore bounds the source Hodge sum. A Gorenstein canonical model also suffices; canonicality of the finite normalization of the original $X$ is not assumed.

For a general terminal minimal model, Reid basket mass $\sigma=\sum_Q(r_Q-1/r_Q)$ gives
$\operatorname{vol}(L)\le192+\frac83\sigma$. The proof uses the inherited $\chi(\mathcal O_L)=-3$, terminal Riemann–Roch, and Q-Miyaoka–Yau. The automatically Gorenstein finite double normalization must not be confused with a Gorenstein minimal model.

For an elliptic connected standard canonical-pencil base, the complete canonical map has plane-cubic image and the unitary summand of the relative canonical bundle contributes no cohomology. This does not bound the remaining nonunitary conductor without further input.

## Surface numerics produce a quotient or a degree decrease

[The numerical surface theorem](../work/relative-surface-image-descent.md) starts with an actual rational general-type surface fibration. On its geometric minimal generic surface write $v=K^2$ and $p=p_g$. If

$$
\boxed{v<3p-7\quad\text{or}\quad(p,v)=(3,2),}
$$

the complete canonical map is quadratic onto a ruled surface. It is defined over the generic base field, so it produces an actual birational involution of $X$ and the inherited uniform quotient bound. The entire Noether line $v=2p-4$, $p\ge3$, is included. The classical surface inequalities supply the image geometry previously left as a hypothesis.

There is also a [bounded optimized sector](../work/relative-maximal-singularity-descent.md). Suppose an RC subfield has minimum degree $e\ge10$, its canonical-orbit representation is projectively faithful, the connected orbit base is a curve, and the generic complete canonical map has two-dimensional image and degree at least five. Then

$$
\boxed{\chi(\mathcal O_S)\le30,\qquad v\le270.}
$$

Otherwise surface inequalities force a ruled canonical image of degree five through nine, and the actual relative-field replacement contradicts degree minimality. The established generic-surface theorem bounds this sector independently of $e$. No general bad-branch valuation has been shown to force these numerical hypotheses.

## Dynamic boundedness beyond rank four

[The new dynamic theorem](../work/dynamic-chern-escape.md) gives a bounded class in every Picard rank: an actual biregular automorphism whose characteristic polynomial on $N^1(X)_{\mathbf Q}$ has exactly one irreducible noncyclotomic factor, occurring once and nonreciprocal, with all other factors cyclotomic, produces a rational nef big $c_2$-null divisor.

A concrete consequence is

$$
\boxed{\rho(X)\le6,\quad d_1(g)\ne d_2(g)
\quad\Longrightarrow\quad h^{1,1}(X)+h^{2,1}(X)\le B_0.}
$$

The prior $\rho\le4$ infinite-automorphism theorem remains stronger in its rank range because it also covers equal dynamical degrees.

Unequal dynamical degrees alone produce a negative-$c_2$ prime in any rank, using an exact orbit-volume identity and a source-versus-surface section-growth gap. The inherited short path to a divisorial contraction does not itself give a universal Hodge budget. Multiple interacting factors, reciprocal/equal-degree dynamics, and finite automorphism groups retain their stated gaps.

## Actual parity half-branch descent

The prior cubic field swap produces the reduced integral movable parity pole divisor $D=((t_1t_2)^2)_\infty$. Its relative-projection hypothesis remains necessary. On a smooth flop model where big $D$ is nef, write the actual zero divisor as $(f)_0=B_0+2E$.

[The parity descent theorem](../work/parity-selector-descent.md) constructs the integral big class

$$
\boxed{A=D-E\sim B_0+E,\qquad 2A\sim D+B_0.}
$$

If $E>0$ and $A$ belongs to the movable cone, then $0<\operatorname{vol}(A)<D^3$. Movability is automatic in Picard rank one. This is an actual integral-class decrease, without a canonical-normalization hypothesis.

At the minimum, the remaining alternative is an exact reduced-zero tie $E=0,\ A=D$, or a nonzero fractional fixed part $0<N_\sigma(A)\le B_0/2$. Only the tie survives in Picard rank one. In the separate subcase where $D$ is section-atomic, $E>0$, and $A$ is nef, one obtains $\mu_{\rm mov}(X)\le6$. Aligning both original pole divisors with one atomic minimum system gives parity volume $V$ or $8V$, not an automatic decrease.

## The bad-normalization locus is sharper

[Finite smooth cubic maps](../work/cubic-finite-germ-canonical.md) have canonical normal closure over the original smooth source automatically. Their half-branch pair is $1/2$-lc. Thus all remaining cubic bad valuations lie outside the full finite smooth region.

[Finite enlargement cannot repair](../work/noncanonical-branch-centre.md) a non-klt normalization over fixed $X$. Every noncanonical cubic normalization is Gorenstein and non-klt, so adding any upper field containing its closure cannot make that normalization canonical. Changing the source model, lower field, or actual map family is a different operation.

The extended normalizer test does produce a smaller RC quotient when
$c=[I\cap N_G(H):I\cap H]>A_X(v)$ at a source valuation. But $c\le e/2$ prevents this operation at exceptional valuations for non-Galois degree at most five; the cubic stabilizer is self-normalizing.

[Actual branch-response deformation](../work/canonical-cover-deformation.md) supplies another mechanism: in a genuine degree-three map family with normal flat double normalizations, parameter derivatives generating the branch line along the non-klt locus force nearby canonical normalizations. The criterion does not assert that arbitrary branch perturbations are realized by cubic maps.

## Supporting production and obstruction

[The residual synthesis](../work/residual-route.md) records the remaining exact hypotheses and provenance.

* A reduced, relatively $K$-trivial strict toroidal model produces a smooth Kulikov model after finite base change and projective toroidal modification. Arbitrary dlt models and uniform logarithmic base complexity remain uncontrolled.
* A regular Galois action on a smooth $K$-trivial common cover gives a Hodge bound retaining fixed-curve and fixed-point corrections, controlled by rational and mod-$p$ Betti numbers. Picard-one source and Picard-one common-cover cases have separate conclusions; no common cover is produced universally.
* For an actual big pencil trace, its canonical base threshold $\tau$ gives $D^3\le3v/(\tau^2(3-\tau))$ and an explicit strict-decrease test. No pencil satisfying the test is produced automatically. One Du Val member of a selector pencil instead forces $v=H^3$, relative canonical volume $4H^3$, and $\tau=1$; bad special members supply no hidden torsion deficit.
* Projective cone smoothing, projective-bundle deformation, and specified del Pezzo transition paths have new topological or cohomological obstructions. None produces an unrestricted primitive endpoint.

Local defect ideals and raw resolution conductors can grow even at isolated centres with fixed multiplicity or threshold. Their invariant contributions can vanish under source trace. These local constructions are not global optimized CY counterfamilies and do not prove source Hodge growth.

## Remaining priority

The central task is still to produce controlled data for every source. The newly bounded irregular and dynamic sectors do not settle finite-automorphism sources, especially nonfibred Picard number one.

The leading uncovered cases are $q(L)=0$, nonordinary or point-centred branch defects, excessive even multiplicity or higher-genus critical centres, and the free/no-Francia selector with $\lambda=\delta$. No universal degree bound, actual maximal-centre degree reduction, reduced-zero parity escape, or bounded generic-surface selection is known. A fixed-degree arbitrary-closure counterfamily still prevents replacing optimized selection by a bound for every rational-map closure.

Further extensions of already bounded sectors remain possible, but should not displace these central selection gaps. This is a research priority, not a restriction on routes. The [continuation record](../work/continuation.md) preserves the active handoff.
