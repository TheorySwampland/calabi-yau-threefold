# A weighted Hodge potential for conic transition

Date: 2026-10-25. Status: a deduction from the established conic Euler and Picard-loss bounds, pending separate mathematical review. The quantity \(h^{1,1}+5h^{2,1}\) does not decrease under every normal Du Val conic smoothing of degree at most four. Consequently a finite chain of these transitions has a Hodge bound independent of its length. This does not construct the transitions or prove that a chain reaches a bounded endpoint.

## The normal conic inequality

Let \(X\to Z\rightsquigarrow T\) be an actual projective smoothing in the scope of [the normal conic theorem](normal-conic-free-smoothing.md). Thus the smooth strict Calabi–Yau source has one normal rational Du Val exceptional divisor, the morphism is the blowup of a reduced smooth rational curve, and the exceptional surface is a flat plane-conic bundle. Write

$$
d=E^3\le4,\qquad
\kappa=\sum_{x\in\operatorname{Sing}(E)}\operatorname{rank}(\mathrm{ADE}_x),
\qquad
\delta=h^{1,1}(X)-h^{1,1}(T).
\tag{1}
$$

Put \(S=h^{1,1}+h^{2,1}\), and define

$$
\Phi=5S-4h^{1,1}=h^{1,1}+5h^{2,1}.
\tag{2}
$$

The accepted [Euler formula and vertical-rank bound](nonprimitive-conic-smoothing-hodge-cost.md) give

$$
\Delta S=14-2d-2\delta,
\qquad
\delta\le\rho(X/Z)\le9-d-\kappa.
\tag{3}
$$

Therefore

$$
\begin{aligned}
\Delta\Phi
&=5\Delta S+4\delta\\
&=70-10d-6\delta\\
&\ge70-10d-6(9-d-\kappa)\\
&=\boxed{16-4d+6\kappa\ge0}.
\end{aligned}
\tag{4}
$$

This proof requires no equality between the Picard loss and the relative Picard rank. It does not even need a separate assertion \(\delta\ge0\). Every actual smoothing in the stated scope satisfies (4), including the degree-four all-even discriminant cases.

When \(\delta>0\), the same statement is the cost-per-Picard-loss estimate

$$
-\Delta S\le\frac45\delta.
\tag{5}
$$

The maximal possible ratio in the numerical bounds occurs at \(d=4,\kappa=0,\delta=5\). If \(\kappa=1\), the sharper ratio is at most \(1/2\); if \(\kappa\ge2\), the Hodge sum itself does not decrease.

## A chain requires no uniform length bound

Suppose a finite directed chain starts at \(X_0\) and ends at \(X_m\), and every step preserves or increases \(\Phi\). Flops and smooth deformation preserve \(\Phi\). Then

$$
S(X_0)\le\Phi(X_0)\le\Phi(X_m)\le5S(X_m).
\tag{6}
$$

Thus a uniform endpoint bound \(S(X_m)\le B\) gives \(S(X_0)\le5B\), independently of \(m\). More precisely, the endpoint controls \(h^{1,1}(X_0)+5h^{2,1}(X_0)\).

The conclusion assumes that a finite permitted chain actually reaches such an endpoint. It does not turn an infinite process into a finite one, produce a missing global contraction, or give an endpoint Hodge bound. In the present high-volume minimum-selector branch, the separate null-prime bound already gives at most five eligible removals; (6) is a reusable alternative, not a replacement for the unresolved eligibility argument.

## Other accepted step

The same potential is compatible with the following previously established operations.

* For a smooth degree-five conic target that actually smooths, the accepted exact formula gives \(\Delta S=4-2\delta\), with \(\delta\le3\). Hence \(\Delta\Phi=20-6\delta\ge2\). For a singular normal Du Val degree-five conic target, the bound \(\delta\le4-\kappa\le3\) gives the same conclusion whenever a smoothing exists. See [the degree-five theorem](degree-five-conic-discriminant-smoothing.md) and [the normal conic cost bound](nonprimitive-conic-smoothing-hodge-cost.md).
* The chosen [degree-six neutral smoothing](degree-six-conic-all-component-neutrality.md) has Hodge change \((-1,+1)\), so \(\Delta\Phi=4\). In the singular degree-six case this statement refers to the proved neutral choice, not an unproved all-component formula.
* Every primitive small smoothing allowed by [the small-transition theorem](small-transition-null-prime-decrease.md) has \(\delta=1\) and \(\Delta S\ge0\), hence \(\Delta\Phi\ge4\).
* The [conditional degree-seven node-attachment repair](degree-seven-node-attachment-neutral-repair.md) has total Hodge change \((-2,+2)\), hence \(\Delta\Phi=8\). Its actual common two-node contraction remains a hypothesis.
* The resonant degree-five alternative has Hodge loss at most one. If its actual nodal smoothing has negative Hodge change, its Picard loss is at least two, since a smoothable rank-one nodal contraction has at least two nodes and is nondecreasing. Thus it also increases \(\Phi\). Its projective-face and smoothing input are those of [the resonance argument](degree-five-conic-resonance-obstruction.md).

Primitive normal degree-seven and degree-eight divisorial contractions do not have actual full smoothings in the accepted classification. A formal substitution into an Euler formula is not an available transition with a bad potential ratio. The remaining task is to construct a permitted replacement for those residual divisors.

## The nodal circuit limitation

For a projective nodal small contraction with \(m\) nodes and curve rank \(\rho\), an actual smoothing has

$$
\Delta h^{1,1}=-\rho,\qquad
\Delta h^{2,1}=m-\rho,\qquad
\Delta\Phi=5m-6\rho.
\tag{7}
$$

In particular a circuit of \(m=\rho+1\) nodes gives

$$
\Delta\Phi=5-\rho.
\tag{8}
$$

The potential is nondecreasing for such circuits of rank at most five, but not for an arbitrarily long circuit. The abstract zero-labelled series-extension obstruction therefore remains visible: a bound on the number of nonzero divisor labels does not bound \(\rho\). No compact Calabi–Yau realization of arbitrary circuits is asserted here.

More generally, for any proposed family of transitions satisfying

$$
\Delta S\ge-\alpha\delta,\qquad 0\le\alpha<1,
\tag{9}
$$

the potential \(S-\alpha h^{1,1}\) is nondecreasing. A finite chain then gives \(S(X_0)\le S(X_m)/(1-\alpha)\). The normal degree-at-most-four conic estimate supplies the uniform value \(\alpha=4/5\); it does not establish such a value for every remaining geometric transition.
