# A bounded integral Weil class from the three-generator conductor

Date: 2026-10-28. Assigned baseline: `bd9e8da`. Status: new bounded-sector theorem from the actual conductor contraction and an integral Weil divisor on its target; pending separate mathematical review. It closes the constant-kernel-rank-one three-generator sector in the precise scope below. No universal incidence classification or unrestricted Hodge bound is asserted.

## Result

Retain exactly the hypotheses of [higher-conductor-production.md](higher-conductor-production.md#source-and-incidence-condition): a smooth strict projective Calabi–Yau threefold with actual minimum positive integral movable-volume selector $H$, with

$$
V=H^3\ge730,\qquad
0\le c_2(X)H\le2V,\qquad |H|\text{ free},
$$

three primitive quadratic generators in the actual section-ring normalization module, and its coefficient incidence having constant kernel rank one on all of $\mathbf P^2$ with surface image. Assume, as in that theorem, either that $H$ is ample, or that its ample model is small with isolated terminal Gorenstein singularities.

Let $m_0=m(3,1)$ be the dimension-three canonical constant in [Birkar, *Geometry of polarised varieties*, Theorem 1.1](https://arxiv.org/pdf/2006.11238v2#page=3). It is universal and does not depend on a Cartier index.

**Theorem.** The actual conductor construction supplies an integer $d\ge3$ and an integral big movable divisor $M$ on its smooth Calabi–Yau flop model with

$$
\boxed{
0<\operatorname{vol}(M)\le\frac{64m_0^3}{d-2},
\qquad
V\le\frac{64m_0^3}{d-2}\le64m_0^3.
}
\tag{1}
$$

Consequently this entire specified incidence sector is birationally and Hodge bounded. In particular,

$$
\boxed{d\le2+\frac{64m_0^3}{V}\le2+\frac{64m_0^3}{730}.}
\tag{2}
$$

The class $M$ is constructed on the same source function field. No source-cover transfer, smoothing of the contracted point, topological injection from its fibre, or bound for the coefficients of an exceptional rational divisor is needed.

## The retained actual contraction

The cited conductor theorem gives an $H$-trivial smooth flop model $X^+$, an effective integral nef-big Cartier divisor $D$, and its projective crepant ample contraction

$$
\beta:X^+\longrightarrow W.
\tag{3}
$$

Here $W$ is normal projective Gorenstein canonical with $K_W\simeq\mathcal O_W$. The original $H$ remains nef on $X^+$, and its actual minimum volume remains $V$. The exact conductor identities include

$$
D^3=8(d-2)^2.
\tag{4}
$$

The [exceptional-charge synthesis lemma](model-production-route.md#a-three-generator-conductor-forces-positive-exceptional-charge) supplies, on this same smooth model,

$$
\boxed{
H\equiv\alpha D-A,
\qquad
\alpha=\frac{d}{2(d-2)},
\qquad
A=\sum_i a_iE_i\ge0,
}
\tag{5}
$$

where every $a_i$ is rational and each $E_i$ is an actual prime contracted by $\beta$ to a point. The coefficients have no stated common denominator bound. Their sign and the local topology of the $E_i$ will not be used in the divisor construction below; what matters is that $A$ is a rational exceptional divisor in the established numerical relation.

## Numerical equivalence becomes rational linear equivalence upstairs

First work on $X^+$, before pushing any numerical relation to $W$. Choose an integer $n$ clearing the denominator of $\alpha$ and every coefficient of $A$. Then

$$
T=n(H+A-\alpha D)
$$

is an integral Cartier divisor and is numerically trivial by (5). On a smooth projective variety, numerically trivial line bundles form $\operatorname{Pic}^{\tau}$, whose quotient by $\operatorname{Pic}^0$ is finite. The strict Calabi–Yau condition and birational invariance give $\operatorname{Pic}^0(X^+)=0$. Hence $T$ is torsion, and therefore

$$
\boxed{H+A\sim_{\mathbf Q}\alpha D.}
\tag{6}
$$

The integer needed to make $T$ trivial need not be bounded. Equation (6) is used only to prove rational Cartierness and the ample numerical class on the target.

Define actual integral Weil divisors

$$
B=\beta_*H,\qquad D_W=\beta_*D.
\tag{7}
$$

Because $\beta$ is a normal birational morphism, pushing a principal divisor gives the principal divisor of the same rational function. Also $\beta_*A=0$. Pushing (6) therefore gives

$$
\boxed{B\sim_{\mathbf Q}\alpha D_W.}
\tag{8}
$$

Semiampleness defining (3) supplies an integer $k>0$ and an ample Cartier divisor $L$ on $W$ with $kD\sim\beta^*L$. After pushforward, $kD_W\sim L$. Thus $D_W$ is rational Cartier and ample, and its pullback is rationally linearly equivalent to $D$. Equation (8) then proves that $B$ is rational Cartier as well. This conclusion follows from the upstairs rational linear equivalence, not from an unlicensed numerical pushforward.

## An actual integral cancellation

Form the integral Weil divisor

$$
\boxed{C=2B-D_W.}
\tag{9}
$$

It is an integer combination of two actual integral Weil divisors. Equation (8) gives

$$
\boxed{
C\sim_{\mathbf Q}(2\alpha-1)D_W
=\frac2{d-2}D_W.
}
\tag{10}
$$

Since $d\ge3$, $C$ is rational Cartier and ample. By (4),

$$
\boxed{
\operatorname{vol}_W(C)=C^3
=\left(\frac2{d-2}\right)^3D^3
=\frac{64}{d-2}\le64.
}
\tag{11}
$$

The integrality in (9) is essential. Arbitrarily rescaling a polarization by $2/(d-2)$ would not furnish an integral divisor to which a uniform Weil-divisor theorem applies. Here that small rational class is represented by the actual integer combination $2\beta_*H-\beta_*D$.

Neither effectiveness of $C$ nor Cartierness of $B$ or $D_W$ is asserted. The available rational Cartierness and ampleness suffice.

## Extracting a source movable divisor without an index bound

Apply the [index-free movable-extraction lemma](transition-denominator-repair.md#original-field-movable-extraction) to the actual crepant morphism (3) and the integral ample Weil divisor $C$. Its external input is Birkar's Theorem 1.1 cited above: a projective canonical threefold is $1$-lc, $C$ is nef-big and integral, and $C-K_W$ is ample. Thus $|m_0C|$ is birational, with the same universal $m_0=m(3,1)$.

The lemma takes the round-down of the rational pullback of $m_0C$ to the smooth source and removes its fixed divisor. Its comparison of the actual rational-function section spaces produces an integral big movable $M$ satisfying

$$
\operatorname{vol}_{X^+}(M)
\le\operatorname{vol}_{X^+}(m_0\beta^*C)
=m_0^3C^3.
\tag{12}
$$

This step does not clear the unknown Cartier index by increasing $m_0$. The birational sections already exist for the integral Weil system; rounding their pullback retains those sections.

The actual minimum is invariant under the preceding smooth flops. Since $M$ is an integral big movable source divisor, its defining minimality gives

$$
V\le\operatorname{vol}_{X^+}(M).
$$

Together with (11)–(12), this proves (1) and then (2). The inherited [bounded minimum movable-volume theorem](../../calabi-yau-threefold-hodge-bounds/work/movable-volume-saturation.md) gives the asserted birational and Hodge boundedness.

## The closed sector and the remaining incidence

The previously produced point contraction and exceptional numerical relation now lead to an actual bounded integral Weil polarization on its target, then to a bounded integral movable class on the same smooth Calabi–Yau field. This closes the stated constant-kernel-rank-one three-generator conductor sector, including its established high-volume small-model version at arbitrary Picard rank.

The new full-Hodge estimate $s(X)=O(V^{3/4})$ is compatible with this conclusion but is not needed to obtain the volume bound: the integral target cancellation provides a stronger direct selection mechanism. No general inequality bounding volume by Hodge numbers is claimed.

A rank-jumping incidence, an incidence over a proper locus of the parameter plane, or a remaining lower-dimensional normalization defect need not produce (5) with the specific coefficient $\alpha=d/[2(d-2)]$. Those cases remain outside this theorem. The unrestricted Calabi–Yau Hodge-bound proposition remains unresolved.
