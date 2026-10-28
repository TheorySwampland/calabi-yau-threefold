# Sublinear production and the remaining Hodge-bound gap

Date: 2026-10-28. Status: **the unrestricted Hodge-bound proposition remains unresolved**. The latest results produce sublinear generic-surface volume and actual RC-map degree from the source minimum, and bound a zero-irregularity cubic branch sector through global pluricanonical extension. New deductions await separate mathematical review. No counterexample to the stated proposition has been constructed.

## Target and authority

The target is one integer $B$ such that

$$
h^{1,1}(X)+h^{2,1}(X)\le B
$$

for every smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. No polarization, covering-degree, fibration, or fundamental-group bound is an input.

[ENTRY.md](../ENTRY.md) and [input/README.md](../input/README.md) govern the research. The supplied papers are adopted under their original hypotheses without independent audit. The [production record](../work/production-route.md) and [residual record](../work/residual-route.md) preserve prior valid results. The [current core record](../work/core-route.md) states the new scope and provenance.

## Actual sublinear production from the minimum

Let $X$ lie outside the fibred smooth flop class, and let $H$ be its actual integral nef-big minimum positive integral movable-volume selector. Set $V=H^3$. A uniform bound for $V$ would imply the Hodge bound, although movable-volume boundedness is a stronger target.

For $V\ge160000$, put

$$
m=\lfloor V^{1/4}\rfloor,\qquad
N_{\rm surf}=\left\lfloor\frac{V-12}{m(m+1)(m+2)}\right\rfloor,
\qquad
N_{\rm map}=\left\lfloor\frac{V-36}{m(m+1)(m+2)}\right\rfloor.
$$

[The selected-pencil theorem](../work/selector-volume-deficit.md) constructs an actual connected pencil with integral trace exactly $H$ and general-type generic surface of canonical volume $v$ satisfying

$$
\boxed{0<v\le V-mN_{\rm surf}(m-2)^2<10V^{3/4},
\qquad \tau\le2/m,}
$$

where $\tau$ is its actual canonical base threshold.

Independently, [the selected-map theorem](../work/minimum-degree-production.md) gives

$$
\boxed{
h^{1,1}(X)+h^{2,1}(X)\le42
\quad\text{or}\quad
\operatorname{irr}(X)\le V-N_{\rm map}(m-2)^3\le10V^{3/4}.
}
$$

The second alternative is an actual dominant rational map to $\mathbf P^3$. **Neither theorem assumes freeness of $|H|$.**

The constructions use the inherited covering-curve degree theorem and moving-surface floor to obtain simultaneous degree bounds at very general source points. Published Ein–Küchle–Lazarsfeld and finite-point Küchle positivity then make the required point-blowup divisor nef. Dimension counts produce actual high-jet sections without assuming their ideal is generated. Normalization-conductor corrections and old base curves are retained. The map argument uses the inherited arbitrary-six-section surface-image theorem, not a quadric relation.

These are tighter quantitative reductions, not a solution. The trace remains $H$, the selected degree still grows with $V$, and the new map's extraction and normalization are uncontrolled. A small generic-surface volume is not a smaller integral divisor volume on $X$. No iteration on the unchanged trace has been justified.

## A zero-irregularity cubic sector is bounded

[The rational-centre theorem](../work/zero-irregularity-cubic-centre.md) assumes a non-Galois cubic RC subfield $K\subset F=\mathbf C(X)$ and its $S_3$ normal closure $L$. Write the normalization over the original smooth source as

$$
q:Z\to X,\qquad q_*\mathcal O_Z=\mathcal O_X\oplus N^{-1},
\qquad B\in|2N|.
$$

Require disjoint smooth connected curves $C_i$ such that $B$ is smooth off their union and, after their simultaneous blowup, the strict branch $B_1$ is smooth and transverse to each exceptional $E_i$, with $B_1\cap E_i\to C_i$ finite étale of degree $m_i\ge2$. Assume every centre with $m_i\ge3$ is rational; multiplicity-two centres may have arbitrary genus.

Then all multiplicities are even, the normalized blowup $Z_1$ is smooth projective, and

$$
\boxed{R(Z,\omega_Z)=R(Z_1,K_{Z_1})=R(L).}
$$

The sources are uniformly birationally and Hodge bounded, and closure canonical volume is uniformly bounded. General-type closure and resolvent geometric genera are bounded as well. There is **no hypothesis on $q(L)$**, so this includes zero irregularity and original normalizations that are not klt. Multiplicities, centre count, and branch degree are not bounded inputs.

At a rational centre of multiplicity $2r\ge4$, the actual geometry forces
$N_{C/X}\simeq\mathcal O(-1)^{\oplus2}$ and $N|_C\simeq\mathcal O(-r)$. Every section of $N^a$ then vanishes to order at least $ar$, absorbing the entire pluricanonical correction. Stabilizer invariants give the section ring of $B$; a small klt multiple and the supplied MMP produce a nonextracting canonical $K$-trivial projective source model finite over the RC quotient.

The principal proof is entirely projective. It does not use Albanese geometry or assume that individual analytic flops are projective. Positive-genus high-multiplicity centres, collisions, nonordinary branches, and point-centred defects remain outside the theorem.

## Generic divisorial normalization is small in the free sector

[The free-selector structure theorem](../work/free-selector-production.md) assumes a free minimum in the nonfibred class, with

$$
0\le c=c_2(X)H\le2V,\qquad
n=h^0(X,H)-3\ge241.
$$

Let $\nu:Y=\operatorname{Proj}R\to T=\operatorname{Proj}\mathbf C[R_1]$ be the finite normalization of the actual complete first image. For its generic divisorial defect lengths $\ell_i$ and corresponding generic scheme-fibre lengths $m_i$,

$$
\boxed{\sum_i\ell_i\le9,\qquad
m_i\le\ell_i+1\le10,\qquad
\sum_i(m_i-1)\le9.}
$$

Nilpotents and residue degrees are included. Also $7c>10V+180$ gives codimension-one normality, and total defect nine forces $c\le28$.

These are lengths in a birational normalization, not degrees of RC maps. Support degrees, curve and point defects, and the already normal endpoint remain uncontrolled. No Cohen–Macaulay or canonical hypothesis on $T$ is assumed.

## What zero irregularity does and does not control

[The exact trace theorem](../work/zero-irregularity-trace.md) shows that the uncontrolled $\mathcal O(1)$ terms in the closure's relative canonical bundle survive trace to the actual source orbit pencil:

$$
g_*\omega_{W/\mathbf P^1}
\simeq\mathcal O(2)\oplus
\mathcal O(1)^{\oplus(p_g(F_{\rm gen})-1)}.
$$

They are genuine generic-surface canonical forms, rather than removable resolution noise. No separate ordinary-$H^3(X)$ contribution is inferred from this equality.

The anti-invariant canonical sheaf is $N\otimes\mathcal J(X,B/2)$, and the source orbit ratio is exactly $g_0^2/b$, coming from an actual pencil in $|2N|$ after common divisors are removed. No controlled relation between this trace and the minimum $H$ is proved. In particular, a general free birational $H$-section already has birational canonical map and cannot be substituted for a cubic or quartic orbit surface.

There is another bounded $q(L)=0$ sector for **general-type** $L$, retaining two extra hypotheses: its **complete** canonical image is a curve, and a terminal minimal model is Gorenstein. Then

| $p_g(L)$ | Closure canonical volume | Actual generic source-surface canonical volume |
| --- | --- | --- |
| $2$ | $\le64$ | $\le256$ |
| $3$ | $\le128$ | $\le144$ |

These imply a uniform source Hodge bound. The standard pencil alone is not the complete-image hypothesis; the finite double normalization's automatic Gorenstein property is not Gorensteinness of a minimal model.

For ample $N$, zero-dimensional non-klt defects already have $q(L)=0$. Thus the Picard-one isolated-defect condition gives no missing branch-response surjectivity or singularity bound.

## New obstructions to the proposed bridges

The [core record](../work/core-route.md) gives the exact hypotheses and proofs behind these restrictions.

* For a fixed quadratic cover in the reduced-zero atomic minimum tie, every square-equivalent reduced-pole representative is $cf$ or $c/f$. Extra anti-invariant forms give only the old class or its double, whose half-branch operation returns the old class. This does not exclude a genuinely new extension or cubic field.
* For a supplied generic-curve quotient, the degree of a section-ratio field is its full horizontal pole sum. Removing common contact can increase degree; it is not automatically an untwisting operation.
* A normal projective Q-Gorenstein family with reduced integral intermediate central source and smooth $K$-trivial generic source forces the central source already to be canonical and nonextracting. This obstructs the specified coefficient-smoothing proposal, not arbitrary deformation of the upper general-type closure.
* In Picard rank one, precisely when a divisor subtraction would have negative Chern degree, the restriction map on sections is an isomorphism. The dynamic section-surplus mechanism does not transfer to a single numerical ray.
* The stated generalized log-CY birational endpoint and scalar trace-algebra interpolation operations cannot produce a new primitive endpoint. Arbitrary source-changing gluing or tensor deformation remains a different problem.

## Universal SNC Kulikov production is false

[The boundary obstruction](../work/non-toroidal-completion.md) proves that a punctured CY3 family with top-Hodge logarithmic exponent $\beta_{\rm top}=0$ and nonzero BCOV slope has no potential smooth projective semistable SNC Kulikov model, even after arbitrary finite base change and generic birational replacement.

Every nontrivial smooth-total-space nodal degeneration has
$\beta_{\rm top}=0$ and $\kappa_{\rm BCOV}=N/6>0$. These already have reduced plt/dlt relatively $K$-trivial models. Therefore a universal conversion of such dlt models into smooth SNC Kulikov or reduced full-toroidal models is impossible.

The prior strict-toroidal production theorem remains valid under its stronger hypotheses. Positive nodal BCOV charge and the existing mixed nodal/potential-Kulikov completion class are unaffected. Uniform completion complexity and control of general non-toroidal boundary charge remain open.

## Remaining general step

The new sublinear constructions suggest a concrete next test: convert the selected relative-canonical image or RC-map degree into a genuinely smaller integral source volume, or control the new map's actual extraction or normalization. Qualitative boundedness in $v$, or iteration on unchanged $H$, does not accomplish this.

The central residual includes ample branch on Picard-one sources with point or nonordinary defects, the free/no-Francia normal endpoint with $\lambda=\delta$, uncontrolled relative canonical ranks, and the fixed-cover parity tie. The rational-curve extension theorem and the minimum-selector constructions have not yet been connected by a controlled cubic source presentation.

Earlier nonbig-support, canonical-normalization, weighted-residue, irregular-cover, numerical-surface, and dynamic bounds remain in force in their stated scope. Direct Hodge routes remain relevant because birational and movable-volume boundedness are stronger than the original target. The [continuation record](../work/continuation.md) preserves the active handoff.
